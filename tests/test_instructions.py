"""tools/instructions.py: AGENTS.md (read by Codex) stays a byte-for-byte copy of CLAUDE.md."""

import os
import subprocess

import instructions
import pytest


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A git repository with CLAUDE.md and its copy AGENTS.md, both committed."""
    for key in list(os.environ):
        if key.startswith('GIT_'):  # a pre-commit hook sets GIT_INDEX_FILE: never use the real index
            monkeypatch.delenv(key)
    git(tmp_path, 'init', '-q')
    (tmp_path / 'CLAUDE.md').write_bytes(b'# Rules\n')
    instructions.sync(str(tmp_path))
    git(tmp_path, 'add', '.')
    git(tmp_path, '-c', 'user.name=Test', '-c', 'user.email=test@example.org', 'commit', '-qm', 'base')
    return tmp_path


def git(cwd, *args):
    return subprocess.run(['git', *args], cwd=cwd, capture_output=True, check=True).stdout


def test_identical_files_pass(repo):
    assert instructions.check(str(repo)) == []
    assert instructions.staged(str(repo)) == []


def test_sync_creates_an_exact_copy(repo):
    os.remove(repo / 'AGENTS.md')
    (repo / 'CLAUDE.md').write_bytes(b'# Rules\n\nNew rule\n')
    instructions.sync(str(repo))
    assert (repo / 'AGENTS.md').read_bytes() == b'# Rules\n\nNew rule\n'


def test_a_changed_rule_fails_the_check_with_the_fix(repo):
    (repo / 'CLAUDE.md').write_bytes(b'# Rules\n\nNew rule\n')
    problems = instructions.check(str(repo))
    assert problems and 'tools/instructions.py --sync' in problems[0]
    instructions.sync(str(repo))
    assert instructions.check(str(repo)) == []


def test_a_missing_copy_fails_the_check(repo):
    os.remove(repo / 'AGENTS.md')
    assert 'AGENTS.md is missing' in instructions.check(str(repo))[0]


def test_line_endings_make_no_false_difference(repo):
    # with core.autocrlf a Windows checkout may hold CRLF; git stores LF anyway (.gitattributes)
    (repo / 'AGENTS.md').write_bytes(b'# Rules\r\n')
    assert instructions.check(str(repo)) == []


def test_staged_fails_when_only_claude_md_was_added(repo):
    (repo / 'CLAUDE.md').write_bytes(b'# Rules\n\nNew rule\n')
    instructions.sync(str(repo))
    git(repo, 'add', 'CLAUDE.md')
    problems = instructions.staged(str(repo))
    assert problems and 'git add CLAUDE.md AGENTS.md' in problems[0]
    git(repo, 'add', 'AGENTS.md')
    assert instructions.staged(str(repo)) == []


def test_staged_fails_when_only_agents_md_was_added(repo):
    (repo / 'AGENTS.md').write_bytes(b'# Edited by hand\n')
    git(repo, 'add', 'AGENTS.md')
    assert instructions.staged(str(repo))


def test_staged_fails_when_agents_md_was_never_added(repo):
    git(repo, 'rm', '-q', '--cached', 'AGENTS.md')
    assert 'not staged' in instructions.staged(str(repo))[0]


def test_staged_fails_when_claude_md_was_removed_from_the_commit(repo):
    git(repo, 'rm', '-q', '--cached', 'CLAUDE.md')
    assert 'differs' in instructions.staged(str(repo))[0]


def test_staged_looks_at_the_index_not_the_working_tree(repo):
    # what goes in the commit counts: an unstaged edit of both files is not checked here
    (repo / 'CLAUDE.md').write_bytes(b'# Rules\n\nNot staged\n')
    assert instructions.staged(str(repo)) == []


def test_command_line(repo, capsys):
    assert instructions.main(['--check'], str(repo)) == 0
    assert 'identical' in capsys.readouterr().out
    (repo / 'CLAUDE.md').write_bytes(b'# Rules\n\nNew rule\n')
    assert instructions.main(['--check'], str(repo)) == 1
    assert '--sync' in capsys.readouterr().out
    assert instructions.main(['--staged'], str(repo)) == 0
    assert instructions.main(['--sync'], str(repo)) == 0
    assert 'AGENTS.md written' in capsys.readouterr().out
    assert instructions.main(['--check'], str(repo)) == 0
    git(repo, 'add', 'CLAUDE.md')
    assert instructions.main(['--staged'], str(repo)) == 1
    assert instructions.main([], str(repo)) == 2
    assert 'Usage' in capsys.readouterr().out
    assert instructions.main(['--bogus'], str(repo)) == 2


def test_run_as_a_script(monkeypatch, capsys):
    import runpy
    import sys

    monkeypatch.setattr(sys, 'argv', ['instructions.py', '--check'])
    with pytest.raises(SystemExit) as e:
        runpy.run_path(instructions.__file__, run_name='__main__')
    assert e.value.code == 0


def test_the_real_repository_agents_md_matches_claude_md():
    assert instructions.check() == []
