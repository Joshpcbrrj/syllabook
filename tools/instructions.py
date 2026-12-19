#!/usr/bin/env python3
"""Keeps AGENTS.md, the file Codex reads, a byte-for-byte copy of CLAUDE.md.

CLAUDE.md is the source: change the rules there, then run `--sync`.

Usage:
  python tools/instructions.py --sync     # write AGENTS.md from CLAUDE.md
  python tools/instructions.py --check    # the two files differ in the working tree (CI)
  python tools/instructions.py --staged   # the two files differ in what goes in the commit (pre-commit)

Exit code 1 when `--check` or `--staged` finds a difference, 2 on a wrong call.
"""

import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = 'CLAUDE.md'  # read by Claude Code
COPY = 'AGENTS.md'  # read by Codex (developers.openai.com/codex/concepts/customization)
FIX = f'run python tools/instructions.py --sync and commit {SOURCE} and {COPY} together'


def same(a, b):
    # .gitattributes stores LF on every system: a CRLF checkout is not a real difference
    return a.replace(b'\r\n', b'\n') == b.replace(b'\r\n', b'\n')


def sync(root=ROOT):
    data = open(os.path.join(root, SOURCE), 'rb').read()
    open(os.path.join(root, COPY), 'wb').write(data)


def check(root=ROOT):
    copy = os.path.join(root, COPY)
    if not os.path.exists(copy):
        return [f'{COPY} is missing: {FIX}']
    if not same(open(os.path.join(root, SOURCE), 'rb').read(), open(copy, 'rb').read()):
        return [f'{COPY} differs from {SOURCE}: {FIX}']
    return []


def staged(root=ROOT):
    """Compares the versions in the index, so a commit that adds only one of the two fails."""

    def indexed(name):
        done = subprocess.run(['git', 'show', f':{name}'], cwd=root, capture_output=True)
        return done.stdout if done.returncode == 0 else None

    source, copy = indexed(SOURCE), indexed(COPY)
    if copy is None:
        return [f'{COPY} is not staged: {FIX}']
    if source is None or not same(source, copy):
        return [f'the staged {COPY} differs from the staged {SOURCE}: {FIX} (git add {SOURCE} {COPY})']
    return []


def main(argv=None, root=ROOT):
    argv = sys.argv[1:] if argv is None else argv
    if argv == ['--sync']:
        sync(root)
        print(f'{COPY} written from {SOURCE}')
        return 0
    if argv in (['--check'], ['--staged']):
        found = check(root) if argv == ['--check'] else staged(root)
        print('\n'.join(found) if found else f'{SOURCE} and {COPY}: identical')
        return 1 if found else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main())
