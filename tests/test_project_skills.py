"""The project skills (.claude/skills for Claude Code, .agents/skills for Codex): same text, nothing stale."""

import os
import re

import pytest
from conftest import ROOT, read

CLAUDE = os.path.join(ROOT, '.claude', 'skills')
CODEX = os.path.join(ROOT, '.agents', 'skills')
NAMES = ('conferir-merge', 'preparar-pr')


def tree(folder):
    return sorted(
        os.path.relpath(os.path.join(base, name), folder).replace(os.sep, '/')
        for base, _, names in os.walk(folder)
        for name in names
    )


def test_claude_and_codex_get_the_same_skills():
    assert tree(CLAUDE) == [f'{name}/SKILL.md' for name in NAMES]
    assert tree(CODEX) == tree(CLAUDE)
    assert [f for f in tree(CLAUDE) if read(os.path.join(CLAUDE, f)) != read(os.path.join(CODEX, f))] == []


@pytest.mark.parametrize('name', NAMES)
def test_the_frontmatter_names_the_folder_and_says_when_to_use_it(name):
    text = read(os.path.join(CLAUDE, name, 'SKILL.md'))
    assert re.match(rf'---\nname: {name}\ndescription: Use when [^\n]+\n---\n', text)


@pytest.mark.parametrize('name', NAMES)
def test_every_link_and_tool_cited_exists(name):
    folder = os.path.join(CLAUDE, name)
    text = read(os.path.join(folder, 'SKILL.md'))
    links = [t for t in re.findall(r'\]\(([^)#\s]+)(?:#[^)]*)?\)', text) if not t.startswith('https://')]
    tools = re.findall(r'python (tools/\w+\.py)', text)
    assert links and [t for t in links if not os.path.exists(os.path.join(folder, t))] == []
    assert [t for t in tools if not os.path.exists(os.path.join(ROOT, t))] == []


@pytest.mark.parametrize('name', NAMES)
def test_the_documents_win_over_the_skill(name):
    # the skill only orders the steps: the rules stay in CLAUDE.md and in the contract
    assert 'valem os documentos' in read(os.path.join(CLAUDE, name, 'SKILL.md'))
    assert f'`{name}`' in read(os.path.join(ROOT, 'CLAUDE.md'))
