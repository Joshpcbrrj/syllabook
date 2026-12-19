"""tools/patch_coverage.py: every new line of the kit's code runs in a test.

Git and coverage are fakes: a diff and a JSON report written here.
"""

import json
import os
from types import SimpleNamespace

import patch_coverage
import pytest

DIFF = """diff --git a/tools/new.py b/tools/new.py
--- a/tools/new.py
+++ b/tools/new.py
@@ -3,0 +4,3 @@ def old():
+    if x:
+        y()
+    z()
@@ -20 +23 @@ def other():
+    changed()
diff --git a/tools/gone.py b/tools/gone.py
--- a/tools/gone.py
+++ /dev/null
@@ -1,2 +0,0 @@
-a
-b
diff --git a/tools/notes.txt b/tools/notes.txt
--- a/tools/notes.txt
+++ b/tools/notes.txt
@@ -1 +1 @@
+text
"""


def report(**files):
    """A coverage JSON report: name -> (missing lines, missing branches)."""
    return {
        'files': {
            name: {'executed_lines': [], 'missing_lines': missing, 'missing_branches': branches}
            for name, (missing, branches) in files.items()
        }
    }


def test_added_lines_reads_the_hunks_of_python_files_only():
    # a hunk without a count is one line; a deleted file and a text file add nothing
    assert patch_coverage.added_lines(DIFF) == {'tools/new.py': {4, 5, 6, 23}}


def test_a_pure_deletion_adds_no_line():
    diff = '+++ b/tools/new.py\n@@ -4,2 +3,0 @@\n'
    assert patch_coverage.added_lines(diff) == {'tools/new.py': set()}
    assert patch_coverage.uncovered(report(), patch_coverage.added_lines(diff)) == []


def test_an_empty_diff_has_nothing_to_check():
    assert patch_coverage.added_lines('') == {}
    assert patch_coverage.uncovered(report(), {}) == []


def test_covered_new_lines_pass():
    added = {'tools/new.py': {4, 5, 6}}
    assert patch_coverage.uncovered(report(**{'tools/new.py': ([10], [[11, 12]])}), added) == []


def test_a_new_line_that_never_ran_fails():
    added = {'tools/new.py': {4, 5, 6}}
    found = patch_coverage.uncovered(report(**{'tools/new.py': ([5], [])}), added)
    assert found == [('tools/new.py', 5, 'not run')]


def test_a_new_line_with_a_branch_no_test_took_fails():
    added = {'tools/new.py': {4, 5, 6}}
    found = patch_coverage.uncovered(report(**{'tools/new.py': ([], [[4, 6]])}), added)
    assert found == [('tools/new.py', 4, 'branch not taken')]


def test_a_line_not_run_is_reported_once_even_with_a_missing_branch():
    found = patch_coverage.uncovered(report(**{'a.py': ([4], [[4, 6]])}), {'a.py': {4}})
    assert found == [('a.py', 4, 'not run')]


def test_windows_paths_in_the_report_match_the_diff():
    found = patch_coverage.uncovered(report(**{'tools\\new.py': ([4], [])}), {'tools/new.py': {4}})
    assert found == [('tools/new.py', 4, 'not run')]


def test_a_new_file_in_the_measured_folders_that_coverage_never_saw_fails():
    found = patch_coverage.uncovered(report(), {'tools/brand_new.py': {3, 1, 2}})
    assert found == [('tools/brand_new.py', 1, 'file not measured')]


def test_sources_come_from_pyproject(tmp_path):
    (tmp_path / 'pyproject.toml').write_text('[tool.coverage.run]\nsource = ["skills/x/scripts", "tools"]\n')
    assert patch_coverage.sources(str(tmp_path)) == ['skills/x/scripts', 'tools']


def test_the_real_sources_are_the_kit_code():
    assert patch_coverage.sources(patch_coverage.ROOT) == ['skills/syllabook/scripts', 'tools', 'install']


class FakeRepo:
    """Answers the git and coverage commands patch_coverage runs."""

    def __init__(self, tmp_path, diff=DIFF, base_known=True, untracked='', coverage_ok=True, cov_report=None):
        self.root = tmp_path
        self.diff, self.base_known, self.untracked = diff, base_known, untracked
        self.coverage_ok, self.report = coverage_ok, cov_report or report(**{'tools/new.py': ([], [])})
        self.calls = []
        (tmp_path / 'pyproject.toml').write_text('[tool.coverage.run]\nsource = ["tools"]\n')

    def __call__(self, root, *cmd):
        self.calls.append(cmd)
        if cmd[:2] == ('git', 'merge-base'):
            return SimpleNamespace(returncode=0 if self.base_known else 128, stdout='abc123\n')
        if cmd[:2] == ('git', 'diff'):
            return SimpleNamespace(returncode=0, stdout=self.diff)
        if cmd[:2] == ('git', 'ls-files'):
            return SimpleNamespace(returncode=0, stdout=self.untracked)
        if self.coverage_ok:
            with open(cmd[-1], 'w', encoding='utf-8') as f:
                json.dump(self.report, f)
            return SimpleNamespace(returncode=0, stdout='', stderr='')
        return SimpleNamespace(returncode=1, stdout='No data to report.\n', stderr='')


@pytest.fixture
def fake(tmp_path, monkeypatch):
    def make(**options):
        repo = FakeRepo(tmp_path, **options)
        (tmp_path / '.coverage').write_text('')
        monkeypatch.setattr(patch_coverage, 'run', repo)
        return repo

    return make


def test_command_line_passes_when_every_new_line_is_covered(fake, capsys):
    repo = fake()
    assert patch_coverage.main([], str(repo.root)) == 0
    assert 'every new line of tools is covered (4 lines changed)' in capsys.readouterr().out
    assert ('git', 'merge-base', 'origin/main', 'HEAD') in repo.calls
    assert ('git', 'diff', '-U0', '--no-color', 'abc123', '--', 'tools') in repo.calls


def test_command_line_lists_the_lines_without_a_test(fake, capsys):
    repo = fake(cov_report=report(**{'tools/new.py': ([5, 23], [[4, 6]])}))
    assert patch_coverage.main(['--base', 'feature-base'], str(repo.root)) == 1
    out = capsys.readouterr().out
    assert 'since feature-base' in out
    assert '  tools/new.py:4 branch not taken\n  tools/new.py:5 not run\n  tools/new.py:23 not run' in out


def test_new_untracked_files_count_whole(fake, capsys):
    repo = fake(diff='', untracked='tools/fresh.py\ntools/data.json\n')
    (repo.root / 'tools').mkdir()
    (repo.root / 'tools' / 'fresh.py').write_text('a = 1\nb = 2\n')
    assert patch_coverage.main([], str(repo.root)) == 1
    assert 'tools/fresh.py:1 file not measured' in capsys.readouterr().out
    repo.report = report(**{'tools/fresh.py': ([2], [])})
    assert patch_coverage.main([], str(repo.root)) == 1
    assert 'tools/fresh.py:2 not run' in capsys.readouterr().out


def test_command_line_reads_a_given_json_report(fake, tmp_path, capsys):
    repo = fake(coverage_ok=False)
    given = tmp_path / 'given.json'
    given.write_text(json.dumps(report(**{'tools/new.py': ([6], [])})))
    assert patch_coverage.main(['--json', str(given)], str(repo.root)) == 1
    assert 'tools/new.py:6 not run' in capsys.readouterr().out


def test_without_the_base_it_cannot_check(fake, capsys):
    repo = fake(base_known=False)
    assert patch_coverage.main([], str(repo.root)) == 2
    assert 'git fetch origin main' in capsys.readouterr().out


def test_without_coverage_data_it_cannot_check(fake, capsys):
    repo = fake()
    os.remove(repo.root / '.coverage')
    assert patch_coverage.main([], str(repo.root)) == 2
    assert 'run pytest --cov first' in capsys.readouterr().out


def test_a_failing_coverage_report_means_no_data(fake, capsys):
    repo = fake(coverage_ok=False)
    assert patch_coverage.main([], str(repo.root)) == 2
    out = capsys.readouterr().out
    assert 'No data to report.' in out and 'run pytest --cov first' in out


def test_a_partial_run_below_the_kit_minimum_is_still_checked(fake):
    # coverage json applies fail_under from pyproject.toml unless told not to
    repo = fake()
    patch_coverage.main([], str(repo.root))
    report = next(c for c in repo.calls if 'json' in c)
    assert '--fail-under=0' in report


def test_the_real_coverage_report_ignores_the_kit_minimum(tmp_path):
    # a real run: one file measured at 50%, far below fail_under
    import subprocess
    import sys

    (tmp_path / 'pyproject.toml').write_text(
        '[tool.coverage.run]\nsource = ["."]\n[tool.coverage.report]\nfail_under = 99\n'
    )
    (tmp_path / 'm.py').write_text('def f(x):\n    if x:\n        return 1\n    return 2\n\n\nf(1)\n')
    subprocess.run([sys.executable, '-m', 'coverage', 'run', 'm.py'], cwd=tmp_path, check=True)
    report = patch_coverage.load_report(str(tmp_path), None)
    assert report['files']['m.py']['missing_lines'] == [4]


def test_run_calls_the_real_program(tmp_path):
    done = patch_coverage.run(str(tmp_path), 'git', '--version')
    assert done.returncode == 0 and done.stdout.startswith('git version')


def test_run_as_a_script(monkeypatch):
    import runpy
    import sys

    monkeypatch.setattr(sys, 'argv', ['patch_coverage.py', '--help'])
    with pytest.raises(SystemExit) as e:
        runpy.run_path(patch_coverage.__file__, run_name='__main__')
    assert e.value.code == 0
