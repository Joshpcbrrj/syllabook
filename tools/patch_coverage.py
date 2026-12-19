#!/usr/bin/env python3
"""Coverage of the new lines: every line a change adds to the kit's code must run in a test.

Compares the coverage of the last `pytest --cov` with the lines added or changed since the
base (default `origin/main`): commits, changes not yet committed and new files not yet added.
Only the folders measured by coverage count (`[tool.coverage.run] source` in pyproject.toml).
A new line that no test ran, or a branch on it that no test took, fails with the file, the line
and the reason. The CI runs it on the coverage of every system combined, so a line that only
runs on Windows or only on Linux still counts as covered.

Usage:
  pytest --cov && python tools/patch_coverage.py
  python tools/patch_coverage.py --base <commit> --json coverage.json

Exit code 1 when a new line has no test, 2 when it cannot check (no base, no coverage data).
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUNK = re.compile(r'^@@ -\S+ \+(\d+)(?:,(\d+))? @@')
NOT_RUN, BRANCH, NOT_MEASURED = 'not run', 'branch not taken', 'file not measured'


def run(root, *cmd):
    """Runs a command in the repository; the tests replace it with a fake."""
    return subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding='utf-8')


def sources(root):
    """The folders coverage measures, as pyproject.toml sets them."""
    import coverage

    config = coverage.Coverage(config_file=os.path.join(root, 'pyproject.toml')).config
    return [os.path.relpath(os.path.join(root, s), root).replace(os.sep, '/') for s in config.source]


def added_lines(diff):
    """The lines added or changed in each Python file, from a `git diff -U0`."""
    added, file = {}, None
    for line in diff.splitlines():
        if line.startswith('+++ '):
            # a deleted file has `+++ /dev/null`: nothing of it is new
            file = line[6:].strip() if line.startswith('+++ b/') and line.rstrip().endswith('.py') else None
            continue
        hunk = HUNK.match(line)
        if hunk and file:
            start, count = int(hunk.group(1)), int(hunk.group(2) or 1)
            added.setdefault(file, set()).update(range(start, start + count))
    return added


def uncovered(report, added):
    """The new lines without a test: [(file, line, reason)], in file and line order."""
    files = {name.replace('\\', '/'): data for name, data in report['files'].items()}
    found = []
    for name, lines in sorted(added.items()):
        if not lines:
            continue
        data = files.get(name)
        if data is None:
            found.append((name, min(lines), NOT_MEASURED))
            continue
        missing = set(data['missing_lines'])
        partial = {start for start, _ in data.get('missing_branches', [])}
        for line in sorted(lines):
            if line in missing:
                found.append((name, line, NOT_RUN))
            elif line in partial:
                found.append((name, line, BRANCH))
    return found


def load_report(root, json_path):
    """The coverage JSON report: the given file, or one written now from the .coverage data."""
    if json_path:
        with open(json_path, encoding='utf-8') as f:
            return json.load(f)
    if not os.path.exists(os.path.join(root, '.coverage')):
        return None
    with tempfile.TemporaryDirectory() as folder:
        out = os.path.join(folder, 'coverage.json')
        # the kit's minimum (fail_under) is pytest's check; a partial run below it still has data
        done = run(root, sys.executable, '-m', 'coverage', 'json', '-q', '--fail-under=0', '-o', out)
        if done.returncode != 0:
            print(done.stdout + done.stderr)
            return None
        with open(out, encoding='utf-8') as f:
            return json.load(f)


def changed(root, base, folders):
    """The lines added since the merge base with `base`, or None when git does not know `base`."""
    done = run(root, 'git', 'merge-base', base, 'HEAD')
    if done.returncode != 0:
        return None
    added = added_lines(run(root, 'git', 'diff', '-U0', '--no-color', done.stdout.strip(), '--', *folders).stdout)
    untracked = run(root, 'git', 'ls-files', '--others', '--exclude-standard', '--', *folders).stdout
    for name in untracked.splitlines():
        if name.endswith('.py'):
            with open(os.path.join(root, name), encoding='utf-8') as f:
                added[name] = set(range(1, len(f.read().splitlines()) + 1))
    return added


def main(argv=None, root=ROOT):
    p = argparse.ArgumentParser(description='Lists the new lines of the kit that no test runs.')
    p.add_argument('--base', default='origin/main', help='commit or branch to compare with (default: origin/main)')
    p.add_argument('--json', help='a coverage JSON report (default: written from .coverage)')
    args = p.parse_args(argv)
    folders = sources(root)
    added = changed(root, args.base, folders)
    if added is None:
        print(f'patch_coverage: git does not know {args.base} (git fetch origin main, or pass --base)')
        return 2
    report = load_report(root, args.json)
    if report is None:
        print('patch_coverage: no coverage data: run pytest --cov first')
        return 2
    misses = uncovered(report, added)
    checked = sum(len(lines) for lines in added.values())
    if not misses:
        print(f'patch_coverage: every new line of {", ".join(folders)} is covered ({checked} lines changed)')
        return 0
    print(f'patch_coverage: new lines without a test, since {args.base}:')
    for name, line, reason in misses:
        print(f'  {name}:{line} {reason}')
    return 1


if __name__ == '__main__':
    sys.exit(main())
