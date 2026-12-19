"""The prompt queue (decision 12): the "Ordem" list in prompts/README.md and the prompt files agree."""

import glob
import os
import re

from conftest import ROOT, read

PROMPTS = os.path.join(ROOT, 'prompts')
DONE = os.path.join(PROMPTS, 'feitos')
PLANNING = os.path.join(PROMPTS, 'planejamento')
ITEM = re.compile(r'^- \[([ x])\] \[[^\]]+\]\(([^)]+)\)', re.M)


def queue(readme):
    """(checked, path) for each item of the "Ordem" section, paths relative to the README's folder."""
    text = read(readme)
    order = text.split('\n## Ordem\n', 1)[1]
    return [
        (mark == 'x', os.path.normpath(os.path.join(os.path.dirname(readme), target)))
        for mark, target in ITEM.findall(order)
    ]


def prompt_files(folder):
    return sorted(
        p for p in glob.glob(os.path.join(folder, '*.md')) if not os.path.basename(p).startswith(('_', 'README'))
    )


def test_every_prompt_in_the_queue_exists_and_every_prompt_file_is_in_the_queue():
    listed = [path for _, path in queue(os.path.join(PROMPTS, 'README.md'))]
    assert len(listed) == len(set(listed)), 'a prompt is listed twice'
    assert [p for p in listed if not os.path.exists(p)] == []
    files = prompt_files(PROMPTS) + prompt_files(DONE)
    files += [p for p in prompt_files(PLANNING) if not p.endswith('05-ciclo-validar-e-replanejar.md')]
    assert sorted(set(files) - set(listed)) == []


def test_queue_numbers_are_unique():
    numbers = [os.path.basename(p).split('-', 1)[0] for p in prompt_files(PROMPTS) + prompt_files(DONE)]
    assert len(numbers) == len(set(numbers)), numbers


def test_the_done_mark_matches_the_folder_and_the_list():
    wrong = []
    for checked, path in queue(os.path.join(PROMPTS, 'README.md')):
        box = re.search(r'^- \[([ x])\] Feito$', read(path), re.M)
        if not box:
            wrong.append(f'{path}: no "Feito" box')
            continue
        done = box.group(1) == 'x'
        if done != checked:
            wrong.append(f'{path}: box and list disagree')
        if done and os.path.dirname(path) == PROMPTS:
            wrong.append(f'{path}: done but not moved to prompts/feitos/')
        if not done and os.path.dirname(path) == DONE:
            wrong.append(f'{path}: in prompts/feitos/ but not done')
    assert wrong == []


def test_every_prompt_follows_the_template():
    sections = ('Escopo:', 'Contexto:', 'Tarefa:', '## Validação', '## Git')
    missing = [
        f'{os.path.relpath(p, ROOT)}: {s}'
        for p in prompt_files(PROMPTS) + prompt_files(DONE) + prompt_files(PLANNING)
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
