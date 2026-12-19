"""facts.py: which sentences need a fact check, and which do not."""

import facts
import pytest


def kinds(line):
    found = [s for _, s in facts.sentences(line)]
    assert found, f'no sentence extracted from: {line}'
    return {k for k, rx in facts.PATTERNS.items() if rx.search(found[0])}


@pytest.mark.parametrize(
    'line, kind',
    [
        ('A mariposa foi encontrada em setembro de 1947 no relé.', 'date'),
        ('O prazo vence em 15/03/2027 para todos.', 'date'),
        ('O circuito usa uma fonte de 5 V e consome pouco.', 'number'),
        ('A taxa de acerto subiu para 30% no segundo teste.', 'number'),
        ('A anotação dizia “primeiro caso real de bug encontrado” no caderno.', 'quote'),
        ('A linguagem foi criada por Guido na Holanda.', 'name'),
    ],
)
def test_each_kind_of_fact_is_detected(line, kind):
    assert kind in kinds(line)


@pytest.mark.parametrize(
    'text',
    [
        '```python\nprint("Lançado em 1991 por Guido")\n```',
        '## O que aconteceu em 1947',
        '| --- | --- |',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), conferido em 2026-11-20.',
        'Curto.',
    ],
)
def test_code_headings_separators_source_lists_and_short_lines_are_skipped(text):
    assert list(facts.sentences(text)) == []


def test_a_table_cell_is_not_taken_for_a_name():
    assert all('name' not in kinds(c) for c in ['| Item | Em uma frase longa aqui |'])


def test_the_command_lists_the_dated_sentence(cli, book):
    code, r = cli('facts', 2, '--book', book)
    assert code == 0 and r['to_check'] >= 1
    assert any('1991' in s['sentence'] and 'date' in s['kinds'] for s in r['sentences'])


def test_a_name_the_chapter_repeats_is_its_subject_not_a_claim(cli, book):
    from conftest import edit

    edit(
        book / 'chapters' / '02-o-laco-for.md',
        '## 📚 Fontes',
        'No terminal do Ubuntu, rode o teste.\n\nO pacote do Ubuntu atualiza sozinho.\n\n'
        'Depois, no Ubuntu, confira a versão.\n\nO laço foi descrito por Dijkstra num artigo.\n\n## 📚 Fontes',
    )
    code, r = cli('facts', 2, '--book', book)
    named = [s['sentence'] for s in r['sentences'] if 'name' in s['kinds']]
    assert any('Dijkstra' in s for s in named) and not any('Ubuntu' in s and 'Dijkstra' not in s for s in named)


def test_the_fixed_parts_are_listed_item_by_item_with_the_chapter_each_points_to(cli, book):
    """The history and English pilots: chapter 0, the glossary and the mock exam stated what no chapter said, and
    the sessions did not check them until asked. Each item comes with the chapter to check it against."""
    code, r = cli('facts', '--fixed', '--book', book)
    assert code == 0 and r['to_check'] == sum(len(p['items']) for p in r['parts'])
    glossary = next(p for p in r['parts'] if p['file'] == 'chapters/glossario.md')
    assert [(i['chapter'], i['text'].split()[0]) for i in glossary['items']] == [(1, 'Lista'), (2, 'Laço')]
    exam = next(p for p in r['parts'] if 'simulado' in p['file'])
    # the question and its hidden answer are one item: the answer holds the link
    assert exam['items'][0]['chapter'] == 2 and 'média' in exam['items'][0]['text'], exam
    assert 'chapter' in r['note']


def test_a_chapter_number_or_fixed_is_required(cli, book):
    code, r = cli('facts', '--book', book)
    assert code == 1 and '--fixed' in r['error']


def test_the_command_reports_a_chapter_without_a_file(cli, book):
    code, r = cli('facts', 9, '--book', book)
    assert code == 1 and 'no file yet' in r['error']


def test_a_question_right_above_its_answer_is_one_item():
    found = facts.items('Quanto vale 2 + 2?\n<details>\n\nQuatro ([cap. 1](01-soma.md)).\n</details>\n')
    assert len(found) == 1 and 'Quatro' in found[0][1] and found[0][2] == 1


def test_a_paragraph_over_two_lines_is_one_item():
    found = facts.items('A soma junta dois números\ne dá um terceiro.\n')
    assert len(found) == 1 and 'terceiro' in found[0][1]
