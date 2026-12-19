#!/usr/bin/env python3
"""Assembles the book's projects from its code blocks and runs them.

Usage:  python scripts/projects.py [--book B] [--chapter N] [--no-run] [--timeout SECONDS]

How a chapter declares a project (references/TEACHING.md §5):
  <!-- project: todo-api | run: python main.py | expect: Servidor pronto -->
  **app/main.py**
  ```python
  ...
  ```
A file block is a line with the file path in bold, followed by a code block. Blocks after a
`project:` marker belong to that project until the next marker; in a chapter with no marker they
belong to a project named after the chapter, and in a chapter with one, the blocks before it are
left out (loose examples). A later block with the same path replaces the earlier
one, so a project can evolve across chapters. Files go to projects/<name>/.

`--chapter N` checks the projects chapter N writes to, assembled with every chapter up to N (the
state the reader has at that point of the book).

The chapters are the source: a project folder is rebuilt from them each time. A file changed or added
by hand in projects/<name>/ is never lost: the project is refused and the file listed, until the change
is carried into the chapter that shows the file, or `--discard` drops it. projects/.assembled.json
records what was written and what the run created, so neither counts as a change by hand.

`run` is executed in the project folder; `expect` is a text its output must contain. A server, which
never ends by itself, passes as soon as its output shows `expect`, and is then stopped. A project
without `run` is only assembled ("not run"), e.g. when it needs a service the session lacks.
A file path may also be a name without an extension (Dockerfile, Makefile) or a dotfile (.dockerignore).
Prints JSON; exit code 1 when a project fails or a path tries to leave the project folder.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import chapter_numbers, chapter_path, fail, find_book, load_yaml, out

MARKER = re.compile(r'<!--\s*project:\s*(.+?)\s*-->')
# ':' is accepted here only so that a drive path (C:/...) is seen and refused, not silently ignored
FILE_LINE = re.compile(
    r'^\*\*`?([\w./:-]+\.[\w]+|[\w./:-]*/[\w.-]+|\.[\w.-]+|'
    r'(?:Docker|Container|Make|Proc|Gem|Rake|Jenkins|Vagrant)file)`?\*\*\s*$'
)
QUOTE = re.compile(r'^(?:>\s?)+')
# **pacote/\_\_init\_\_.py** shows as pacote/__init__.py: read the title as the reader sees it
ESCAPED = re.compile(r'\\([_*.\-])')
PROJECT_NAME = re.compile(r'^(?!\.+$)[\w.-]+$')


def parse_marker(text):
    """'todo | run: python main.py | expect: ok' -> {'name': 'todo', 'run': ..., 'expect': ...}"""
    parts = [p.strip() for p in text.split('|')]
    spec = {'name': parts[0]}
    for part in parts[1:]:
        key, _, value = part.partition(':')
        if key.strip() in ('run', 'expect'):
            spec[key.strip()] = value.strip()
    return spec


def safe_path(path):
    """A file path must stay inside the project folder."""
    normal = os.path.normpath(path)
    # since Python 3.13, isabs('/x') is False on Windows: a rooted path without a drive
    return not (os.path.isabs(path) or path.startswith(('/', '\\')) or normal.startswith('..') or ':' in normal)


def collect(text, default_name, projects, errors, chapter):
    """Reads one chapter: markers and file blocks, in order."""
    lines = [QUOTE.sub('', line) for line in text.splitlines()]
    # in a chapter that declares a project, file blocks before its marker are loose examples, not a project
    current = None if MARKER.search(text) else default_name
    i = 0
    while i < len(lines):
        marker = MARKER.search(lines[i])
        if marker:
            spec = parse_marker(marker.group(1))
            if not PROJECT_NAME.match(spec['name']):
                # the name becomes a folder that is deleted and rebuilt: "../chapters" would erase the book
                errors.append(
                    f'chapter {chapter}: project name "{spec["name"]}" must be letters, digits, '
                    '"-", "_" or "." (no folders)'
                )
                current = None  # its files are left out until the next valid marker
                i += 1
                continue
            current = spec['name']
            project = projects.setdefault(current, {'files': {}, 'chapters': []})
            project.update({k: v for k, v in spec.items() if k != 'name'})
        m = FILE_LINE.match(ESCAPED.sub(r'\1', lines[i].strip()))
        if m:
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].strip().startswith('```'):
                end = j + 1
                while end < len(lines) and not lines[end].strip().startswith('```'):
                    end += 1
                path = m.group(1)
                if not safe_path(path):
                    errors.append(f'chapter {chapter}: path "{path}" leaves the project folder')
                elif current is not None:
                    project = projects.setdefault(current, {'files': {}, 'chapters': []})
                    project['files'][path] = '\n'.join(lines[j + 1 : end]) + '\n'
                    if chapter not in project['chapters']:
                        project['chapters'].append(chapter)
                i = end
        i += 1


def stop(process):
    """Stops the command and everything it started (the shell, then the server it runs)."""
    if os.name == 'nt':
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(process.pid)], capture_output=True)
    else:
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    try:
        process.wait(10)
    except subprocess.TimeoutExpired:
        process.kill()


def run_project(folder, spec, timeout):
    """Runs the project's command. A server never ends by itself: once its output shows `expect`, it is
    stopped and passes."""
    group = {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt' else {'start_new_session': True}
    process = subprocess.Popen(
        spec['run'],
        shell=True,
        cwd=folder,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding='utf-8',
        errors='replace',
        **group,
    )
    lines = []

    def read():
        for line in process.stdout:
            lines.append(line)

    reader = threading.Thread(target=read, daemon=True)
    reader.start()
    expect, deadline = spec.get('expect'), time.monotonic() + timeout
    while process.poll() is None:
        if expect and expect in ''.join(lines):
            stop(process)
            return True, ''.join(lines).strip()[-600:]
        if time.monotonic() > deadline:
            stop(process)
            return False, f'timed out after {timeout} s: {"".join(lines).strip()[-600:]}'
        time.sleep(0.2)
    reader.join(10)
    output = ''.join(lines).strip()
    tail = output[-600:]
    if process.returncode != 0:
        return False, f'exit code {process.returncode}: {tail}'
    if expect and expect not in output:
        return False, f'output does not contain "{expect}": {tail}'
    return True, tail


RECORD = '.assembled.json'


def digest(data):
    """A file's fingerprint; a checkout with Windows line endings (core.autocrlf) is the same file."""
    return hashlib.sha256(data.replace(b'\r\n', b'\n')).hexdigest()[:16]


def on_disk(folder):
    for root, _, names in os.walk(folder):
        for name in names:
            yield os.path.relpath(os.path.join(root, name), folder).replace(os.sep, '/')


def by_hand(folder, files, record):
    """Files in the folder that are neither the book's (now or when last written) nor made by the run."""
    written, made = record.get('files', {}), set(record.get('generated', []))
    changed = []
    for rel in on_disk(folder):
        if rel in made:
            continue
        with open(os.path.join(folder, rel), 'rb') as f:
            mark = digest(f.read())
        if mark == written.get(rel) or (rel in files and mark == digest(files[rel].encode('utf-8'))):
            continue
        changed.append(rel)
    return sorted(changed)


def main():
    p = argparse.ArgumentParser(description='Assemble the projects from the code blocks and run them.')
    p.add_argument('--book')
    p.add_argument('--chapter', type=int)
    p.add_argument('--discard', action='store_true', help='drop the files changed by hand in projects/')
    p.add_argument('--no-run', action='store_true')
    p.add_argument('--timeout', type=int, default=120, help='seconds per project run (default 120)')
    args = p.parse_args()
    book_dir, path = find_book(args.book)
    data = load_yaml(path)
    # a project grows across chapters: chapter n is checked with everything written up to it
    numbers = [n for n in chapter_numbers(data) if not args.chapter or n <= args.chapter]
    if args.chapter and not chapter_path(book_dir, args.chapter):
        fail(f'chapter {args.chapter} has no file yet')
    projects, errors = {}, []
    for n in numbers:
        file = chapter_path(book_dir, n)
        if not file:
            continue
        default = os.path.splitext(os.path.basename(file))[0]
        collect(open(file, encoding='utf-8').read(), default, projects, errors, n)
    results = []
    record_path = os.path.join(book_dir, 'projects', RECORD)
    record = json.load(open(record_path, encoding='utf-8')) if os.path.exists(record_path) else {}
    for name, spec in projects.items():
        if not spec['files'] or (args.chapter and args.chapter not in spec['chapters']):
            continue  # with --chapter, only the projects that chapter writes to
        folder = os.path.join(book_dir, 'projects', name)
        if os.path.isdir(folder):
            changed = [] if args.discard else by_hand(folder, spec['files'], record.get(name, {}))
            if changed:
                errors.append(
                    f'{name}: files changed by hand in projects/{name}/: {", ".join(changed)}. '
                    'The chapters are the source: carry each change into the chapter that shows '
                    'the file (or add the file to it), then run again; --discard drops them. If a '
                    'chapter already shows one of them, its title is not read: write the path alone '
                    'in bold, **folder/file.ext**, on the line before the code block'
                )
                continue
            shutil.rmtree(folder)  # rebuilt from the book every time, so it never drifts from the text
        for rel, content in spec['files'].items():
            target = os.path.join(folder, rel)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, 'w', encoding='utf-8', newline='\n') as f:
                f.write(content)
        result = {'name': name, 'chapters': spec['chapters'], 'files': sorted(spec['files'])}
        if not spec.get('run'):
            result['status'] = 'not run (no run: command in the project marker)'
        elif args.no_run:
            result['status'] = 'not run (--no-run)'
        else:
            ok, output = run_project(folder, spec, args.timeout)
            result.update({'status': 'ok' if ok else 'failed', 'output': output})
        results.append(result)
        record[name] = {
            'files': {rel: digest(c.encode('utf-8')) for rel, c in sorted(spec['files'].items())},
            'generated': sorted(set(on_disk(folder)) - set(spec['files'])),
        }
        with open(record_path, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(record, f, indent=1, sort_keys=True)
            f.write('\n')
    failed = [r['name'] for r in results if r['status'] == 'failed']
    out({'projects': results, 'errors': errors, 'ok': not failed and not errors}, 1 if failed or errors else 0)


if __name__ == '__main__':
    main()
