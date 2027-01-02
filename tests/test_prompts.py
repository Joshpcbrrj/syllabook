"""The prompt queue (decision 12): the "Ordem" list in prompts/README.md and the prompt files agree."""

import glob
import os
import re

import pytest
from conftest import ROOT, read

PROMPTS = os.path.join(ROOT, 'prompts')
PLANNING = os.path.join(PROMPTS, 'planejamento')
ITEM = re.compile(r'^- \[([ x])\] \[[^\]]+\]\(([^)]+)\)', re.M)
# a prompt that was run is deleted: its item links to the file as it was in a commit, with the whole SHA
PINNED = re.compile(r'https://github\.com/Joshpcbrrj/syllabook/blob/[0-9a-f]{40}/(prompts/\S+\.md)')


def queue(text):
    """(done, target) for each item with a box in the "Ordem" section."""
    return [(mark == 'x', target) for mark, target in ITEM.findall(text.split('\n## Ordem\n', 1)[1])]


def queue_problems(text, files):
    """What is wrong between the queue and the prompt files (paths relative to prompts/)."""
    problems, open_prompts = [], []
    for done, target in queue(text):
        if done and not PINNED.fullmatch(target):
            problems.append(f'{target}: done, but not a link to the file in a commit')
        elif not done:
            open_prompts.append(target)
    problems += [f'{t}: listed twice' for t in sorted(set(open_prompts)) if open_prompts.count(t) > 1]
    problems += [f'{t}: in the queue, but there is no file' for t in open_prompts if t not in files]
    problems += [
        f'{f}: done prompts are deleted, and open ones are in the queue' for f in files if f not in open_prompts
    ]
    return problems


def prompt_files(folder):
    return sorted(
        p for p in glob.glob(os.path.join(folder, '*.md')) if not os.path.basename(p).startswith(('_', 'README'))
    )


def open_files():
    """Every prompt file but the cycle 05, which runs again after each prompt and never leaves."""
    files = [
        p for p in prompt_files(PROMPTS) + prompt_files(PLANNING) if not p.endswith('05-ciclo-validar-e-replanejar.md')
    ]
    return [os.path.relpath(p, PROMPTS).replace(os.sep, '/') for p in files]


def test_the_queue_and_the_prompt_files_agree():
    assert queue_problems(read(os.path.join(PROMPTS, 'README.md')), open_files()) == []


SHA = 'b4acc49f011b22821c985740b45662cb1c5a047d'


@pytest.mark.parametrize(
    'items, files, problem',
    [
        ('- [x] [A](A.md)', [], 'not a link to the file in a commit'),
        ('- [x] [A](https://github.com/Joshpcbrrj/syllabook/blob/main/prompts/A.md)', [], 'in a commit'),
        (f'- [x] [A](https://github.com/Joshpcbrrj/syllabook/blob/{SHA}/prompts/A.md)', ['A.md'], 'deleted'),
        ('- [ ] [A](A.md)', [], 'there is no file'),
        ('- [ ] [A](A.md)\n- [ ] [B](A.md)', ['A.md'], 'listed twice'),
    ],
)
def test_each_queue_problem(items, files, problem):
    found = queue_problems(f'# P\n\n## Ordem\n\n{items}\n', files)
    assert len(found) == 1 and problem in found[0]


def test_queue_numbers_are_unique():
    targets = [t for _, t in queue(read(os.path.join(PROMPTS, 'README.md'))) if 'planejamento/' not in t]
    numbers = [os.path.basename(t).split('-', 1)[0] for t in targets]
    assert numbers and len(numbers) == len(set(numbers)), numbers


def test_every_prompt_follows_the_template():
    sections = ('Escopo:', 'Contexto:', 'Tarefa:', '## Validação', '## Git')
    missing = [
        f'{os.path.relpath(p, ROOT)}: {s}'
        for p in prompt_files(PROMPTS) + prompt_files(PLANNING)
        for s in sections
        if s not in read(p)
    ]
    assert missing == []


def test_each_session_ends_with_the_command_for_the_next_one():
    """One prompt per session (contract item 10): the report names the next session's command."""
    contract = read(os.path.join(PROMPTS, 'README.md'))
    assert '10. **Uma sessão por prompt' in contract and 'Execute o prompt prompts/' in contract
    assert 'contrato, item 10' in read(os.path.join(PROMPTS, '_modelo.md'))
    assert 'Uma sessão por prompt' in read(os.path.join(ROOT, 'CLAUDE.md'))


def test_with_a_pull_request_the_next_command_waits_for_the_checked_merge():
    """Owner's decision 7 (18/12/2026): after a PR, the next command comes only once the merge is checked."""
    contract = read(os.path.join(PROMPTS, 'README.md'))
    rules = read(os.path.join(ROOT, 'CLAUDE.md'))
    # the commands live in one place, CLAUDE.md ("Conferência após o merge"); the contract points there
    checks = ('gh pr view <PR> --json state,mergeCommit,statusCheckRollup', 'gh run list --branch main --commit <SHA>')
    for check in checks:
        assert check in rules and check not in contract
    assert '**Conferência após o merge**' in rules and '"Conferência após o merge" do `CLAUDE.md`' in contract
    assert 'depois do merge conferido' in contract
    assert 'depois do merge conferido' in read(os.path.join(PROMPTS, '_modelo.md'))
    assert 'depois do merge conferido' in read(os.path.join(ROOT, 'CLAUDE.md'))
