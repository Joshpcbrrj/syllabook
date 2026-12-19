"""audit.py: every check, per chapter and for the whole book, in both reading profiles."""

import datetime
import os
import shutil

import pytest
import audit as audit_module
from conftest import edit, load, save

TODAY_AS_WRITTEN = audit_module.today  # before the fixture swaps it for the sample date

CHAPTER = os.path.join('chapters', '01-listas.md')
BLOCK = (
    '```python\nnotas = [7.5, 8.0, 6.5]\nmaior = max(notas)\nmenor = min(notas)\n'
    'print(maior, menor)\n```\n\n## 🏋️ Pratique'
)


def audit(cli, book, *args):
    return cli('audit', *args, '--book', book)


@pytest.mark.parametrize(
    'file, old, new, message',
    [
        ('README.md', '## 📇 O livro numa página', '## Resumo', 'no "O livro numa página" section'),
        (
            os.path.join('chapters', '00-como-estudar-este-livro.md'),
            '(../img/c00-o-livro-numa-pagina.svg)',
            '(../img/c01-lista.svg)',
            'chapter 0: "O livro numa página"',
        ),
        (
            os.path.join('img', '_source', 'c00-o-livro-numa-pagina.yaml'),
            'type: cards',
            'type: boxes',
            'must be drawn by diagram.py from a cards spec',
        ),
    ],
)
def test_the_book_on_one_page_is_required_in_the_readme_and_chapter_0(cli, book, file, old, new, message):
    edit(book / file, old, new)
    code, r = audit(cli, book)
    assert code == 1 and any(message in e for e in r['errors']), r['errors']


def test_the_sample_book_is_ready(cli, book):
    code, r = audit(cli, book)
    assert code == 0 and r['ready'] and not r['errors'] and not r['warnings'], r
    code, r = audit(cli, book, 1)
    assert code == 0 and r['scope'] == 'chapter 1'


ERRORS = [
    ('placeholder', '## Listas', '## Listas\n\n<!-- TODO: explain -->', 'TODO placeholder'),
    ('missing section', '## 🧠 Revisão rápida', '## Revisão', 'missing section "Revisão rápida"'),
    ('code without comment', '## 🏋️ Pratique', BLOCK, 'no comment explaining why'),
    ('long code line', 'quantidade = len(notas)', 'quantidade = len(notas)' + ' + 0' * 25, 'limit 80'),
    (
        'image without alt',
        '![A lista notas com os índices 0, 1 e 2 e os valores 7,5, 8,0 e 6,5]',
        '![]',
        'image without alt text',
    ),
    ('missing image', '../img/c01-lista.svg', '../img/nao-existe.svg', 'image not found'),
    (
        'missing image, alt with brackets',
        '![A lista notas com os índices 0, 1 e 2 e os valores 7,5, 8,0 e 6,5](../img/c01-lista.svg)',
        '![A lista notas = [7.5, 8.0, 6.5]](../img/nao-existe.svg)',
        'image not found',
    ),
    ('broken link', '## 📚 Fontes', 'Veja o [capítulo 5](05-nao-existe.md).\n\n## 📚 Fontes', 'missing file'),
    (
        'no blank line after summary',
        '<summary>Ver resposta</summary>\n\n4.',
        '<summary>Ver resposta</summary>\n4.',
        'after <summary>',
    ),
    ('no blank line before /details', 'maior valor.\n\n</details>', 'maior valor.\n</details>', 'before </details>'),
    ('unclosed code block', '```text\n3\n```', '```text\n3\n', 'never closed'),
    (
        'placeholder read as a tag',
        '## 📚 Fontes',
        'Cole aqui: <sua resposta>.\n\n## 📚 Fontes',
        '"<sua resposta>" outside code',
    ),
    (
        'encyclopedia as a source',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), conferido em 2026',
        '- Wikipedia, [Python](https://en.wikipedia.org/wiki/Python_(programming_language)), consultado em 2026',
        'wikipedia.org listed as an encyclopedia',
    ),
    (
        'Britannica as a source',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), conferido em 2026-11-20.',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), conferido em 2026-11-20.\n'
        '- [Britannica](https://www.britannica.com/technology/Python-computer-language), 2026-11-20.',
        'britannica.com',
    ),
]


def test_the_optional_mark_only_starts_a_heading(cli, book):
    """🔎 tells the reader "skip me if in a hurry": a box of essential content must not start with it."""
    edit(book / CHAPTER, '## 📚 Fontes', '> 🔎 **Fato × interpretação.** A data é fato.\n\n## 📚 Fontes')
    code, r = audit(cli, book, 1)
    assert code == 1 and any('🔎' in e and 'Para ir além' in e for e in r['errors']), r['errors']


@pytest.mark.parametrize(
    'text',
    [
        '### 🔎 Para ir além\n\nUm detalhe opcional.',
        '> 🔎 **Para ir além:** um detalhe opcional.',
        'As seções que começam com 🔎 são opcionais.',
    ],
)
def test_optional_parts_and_mentions_of_the_mark_are_fine(cli, book, text):
    edit(book / CHAPTER, '## 📚 Fontes', text + '\n\n## 📚 Fontes')
    code, r = audit(cli, book, 1)
    assert code == 0, r['errors']


COVER = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 2560"><text>Python do zero</text>{}</svg>'


@pytest.mark.parametrize('byline, ok', [('', False), ('<text>por Teste</text>', True)])
def test_the_cover_carries_the_library_author(cli, library, byline, ok):
    """A book made in another library and published here: its cover must say who wrote it (COVER.md)."""
    book = library / 'created-books' / 'python-do-zero-teste'
    (book / 'cover.svg').write_text(COVER.format(byline), encoding='utf-8')
    code, r = audit(cli, book)
    missing = [e for e in r['errors'] if 'cover.svg' in e]
    assert (not missing) == ok, r['errors']
    if not ok:
        assert 'Teste' in missing[0] and 'library.yaml' in missing[0]


def test_a_library_with_no_author_warns_before_the_cover_goes_without_one(cli, library):
    """The history and English pilots, made in a test library with no author, went out with no name."""
    settings = load(library / 'library.yaml')
    settings['author'] = ''
    save(library / 'library.yaml', settings)
    book = library / 'created-books' / 'python-do-zero-teste'
    (book / 'cover.svg').write_text(COVER.format(''), encoding='utf-8')
    code, r = audit(cli, book)
    assert any('no author' in w and 'ask the user' in w for w in r['warnings']), r


def test_a_png_named_svg_is_an_error_not_a_crash(cli, book):
    (book / 'img' / 'c01-foto.svg').write_bytes(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\xff\xfe')
    edit(book / CHAPTER, '## 📚 Fontes', '![Uma foto](../img/c01-foto.svg)\n\n## 📚 Fontes')
    code, r = audit(cli, book, 1)
    assert code == 1 and any('c01-foto.svg' in e and 'not an SVG' in e for e in r['errors']), r


def test_an_encyclopedia_named_in_the_text_as_a_map_is_fine(cli, book):
    edit(
        book / CHAPTER,
        '## 📚 Fontes',
        'A [Wikipédia](https://pt.wikipedia.org/wiki/Python), usada só como mapa, '
        'aponta o tutorial oficial.\n\n## 📚 Fontes',
    )
    code, r = audit(cli, book, 1)
    assert code == 0, r['errors']


def test_the_mock_exam_is_not_audited_as_a_chapter(cli, book):
    # 03-simulado-final.md has a number, but it is a fixed part: the whole-book audit checks it
    code, r = audit(cli, book, 3)
    assert code == 1 and 'not a chapter' in r['error'] and 'whole book' in r['error'], r


def test_a_python_docstring_explains_the_block_like_a_comment(cli, book):
    edit(book / CHAPTER, '## 🏋️ Pratique', BLOCK.replace('```python\n', '```python\n"""O maior e o menor."""\n'))
    code, r = audit(cli, book, 1)
    assert code == 0, r['errors']


@pytest.mark.parametrize('case, old, new, message', ERRORS, ids=[e[0] for e in ERRORS])
def test_each_chapter_error(cli, book, case, old, new, message):
    edit(book / CHAPTER, old, new)
    code, r = audit(cli, book, 1)
    assert code == 1 and not r['ready'] and any(message in e for e in r['errors']), r['errors']


WARNINGS = [
    ('long output line', '```text\n3\n```', '```text\n' + 'x ' * 50 + '\n```', 'characters (limit 80)'),
    (
        'long URL in code',
        'quantidade = len(notas)',
        'quantidade = len(notas)  # https://docs.python.org/3/tutorial/datastructures.html#more-on-lists',
        'limit 80',
    ),
    (
        'wide table',
        '| Item | Em uma frase |\n| --- | --- |',
        '| a | b | c | d | e | f | g |\n| --- | --- | --- | --- | --- | --- | --- |',
        'table with 7 columns',
    ),
    ('filler word', 'Guardar 40 notas', 'Basicamente, guardar 40 notas', 'filler word'),
    (
        'sources without link',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), conferido em 2026-11-20.',
        '- The Python Tutorial',
        'has no link',
    ),
]


@pytest.mark.parametrize('case, old, new, message', WARNINGS, ids=[w[0] for w in WARNINGS])
def test_each_chapter_warning(cli, book, case, old, new, message):
    edit(book / CHAPTER, old, new)
    code, r = audit(cli, book, 1)
    assert code == 0 and r['ready'] and any(message in w for w in r['warnings']), r


def test_small_reading_profile_has_stricter_limits(cli, book):
    data = load(book / 'book.yaml')
    data['choices']['reading'] = 'small'
    save(book / 'book.yaml', data)
    # 70 characters: fine on large screens, too long on a 6-inch e-reader
    edit(book / CHAPTER, 'quantidade = len(notas)', 'quantidade = len(notas)' + ' + 0' * 12)
    code, r = audit(cli, book, 1)
    assert code == 1 and any('limit 60' in e for e in r['errors'])


def test_where_we_left_off_is_required_from_chapter_two(cli, book):
    edit(book / 'chapters' / '02-o-laco-for.md', '## De onde paramos', '## Antes')
    code, r = audit(cli, book, 2)
    assert code == 1 and any('De onde paramos' in e for e in r['errors'])


@pytest.mark.parametrize(
    'setup, message',
    [
        (lambda b: os.remove(b / 'chapters' / 'glossario.md'), 'fixed part missing: Glossário'),
        (lambda b: os.remove(b / 'chapters' / '03-simulado-final.md'), 'fixed part missing: Simulado final'),
        (lambda b: os.remove(b / 'chapters' / '00-como-estudar-este-livro.md'), 'fixed part missing: chapter 0'),
        (lambda b: os.remove(b / 'README.md'), 'README.md missing'),
        (lambda b: os.remove(b / 'chapters' / '02-o-laco-for.md'), 'chapter 2: file missing'),
        (lambda b: edit(b / 'chapters' / 'glossario.md', '# Glossário', '# Glossário\n\n<!-- TODO -->'), 'TODO'),
    ],
)
def test_whole_book_errors(cli, book, setup, message):
    setup(book)
    code, r = audit(cli, book)
    assert code == 1 and any(message in e for e in r['errors']), r['errors']


def test_whole_book_warns_about_unused_images_but_ignores_sources_and_credits(cli, book):
    shutil.copy(book / 'img' / 'c01-lista.svg', book / 'img' / 'sobrando.svg')
    os.makedirs(book / 'img' / '_source', exist_ok=True)
    (book / 'img' / '_source' / 'c01-lista.yaml').write_text('type: blocks\n')
    (book / 'img' / 'CREDITS.md').write_text('# Credits\n')
    code, r = audit(cli, book)
    assert code == 0 and r['warnings'] == ['image not used in any chapter: img/sobrando.svg']


def test_improved_book_chapters_must_say_where_they_come_from(cli, book):
    data = load(book / 'book.yaml')
    data['origin'] = 'improved'
    save(book / 'book.yaml', data)
    code, r = audit(cli, book, 1)
    assert code == 1 and any('sources_original' in e for e in r['errors'])


def test_a_chapter_without_its_research_dossier_is_a_warning(cli, book):
    os.remove(book / 'research' / 'c01.md')
    code, r = audit(cli, book, 1)
    assert code == 0 and any('research/c01.md' in w for w in r['warnings']), r


def test_a_translation_needs_no_research_dossier(cli, book):
    os.remove(book / 'research' / 'c01.md')
    data = load(book / 'book.yaml')
    data['translation_of'] = 'python-do-zero-en'
    save(book / 'book.yaml', data)
    code, r = audit(cli, book, 1)
    assert not any('research/' in w for w in r['warnings']), r


def faithful(book):
    """A translation of a file the user sent (TRANSLATE.md §1): the text as the author wrote it, nothing added."""
    data = load(book / 'book.yaml')
    data.update(
        translation_of='python-from-scratch',
        glossary=[{'source': 'lista', 'target': 'list'}],
        original={'title': 'Python from scratch', 'where': 'original', 'rights': 'domínio público'},
    )
    save(book / 'book.yaml', data)
    for path in (book / 'chapters').glob('*.md'):
        os.remove(path)
    (book / 'chapters' / '01-listas.md').write_text('# 1. Listas\n\nUm capítulo de romance.\n', encoding='utf-8')
    # the author's own words: a filler word here is not the translator's to remove
    (book / 'chapters' / '02-o-laco-for.md').write_text(
        '# 2. O laço for\n\nBasicamente, outro capítulo.\n', encoding='utf-8'
    )


def test_a_faithful_translation_needs_no_study_sections_nor_fixed_parts(cli, book):
    faithful(book)
    code, r = audit(cli, book, 2)
    assert code == 0 and not r['warnings'], r
    code, r = audit(cli, book)
    assert code == 0 and not any('analogy' in w for w in r['warnings']), r


def english(book, text):
    """A faithful translation into English (no study sections to write) whose chapter 1 says `text`."""
    faithful(book)
    data = load(book / 'book.yaml')
    data['language'] = 'en'
    save(book / 'book.yaml', data)
    (book / 'chapters' / '01-listas.md').write_text(f'# 1. Lists\n\n{text}\n', encoding='utf-8')


# the English history book copied the Portuguese day-first dates (chapters 5 and 6): 06/05/1949 reads June 5
EDSAC = 'The EDSAC ran a program on 06/05/1949 (IEEE).'


@pytest.mark.parametrize(
    'text, date',
    [
        (EDSAC, '06/05/1949'),
        ('The Baby ran a stored program on 21/06/1948.', '21/06/1948'),
        ('The iPhone was announced on 1/9/2007.', '1/9/2007'),
    ],
    ids=['the EDSAC case, ambiguous', 'day first', 'ambiguous, one digit'],
)
def test_a_numeric_date_an_english_reader_may_misread_is_a_warning(cli, book, text, date):
    english(book, text)
    code, r = audit(cli, book, 1)
    assert code == 0 and any(date in w and 'month in words' in w for w in r['warnings']), r


@pytest.mark.parametrize(
    'text',
    [
        'The EDSAC ran a program on May 6, 1949 (IEEE).',
        'Checked on 11/28/2026.',
        'It started on 05/05/1949.',
        'Not a date: 31/02/1949.',
        'The command `date +%d/%m/%Y` prints `06/05/1949`.',
        'See https://example.org/archive/06/05/1949/edsac for the page.',
        'Three quarters is 3/4, and version 1.2/3 is not a date.',
    ],
    ids=[
        'month in words',
        'month first only',
        'day equals month',
        'impossible date',
        'inline code',
        'url',
        'fractions',
    ],
)
def test_a_date_an_english_reader_cannot_misread_is_fine(cli, book, text):
    english(book, text)
    code, r = audit(cli, book, 1)
    assert code == 0 and not any('month in words' in w for w in r['warnings']), r


def test_a_day_first_date_in_a_portuguese_book_is_fine(cli, book):
    edit(book / CHAPTER, 'Guardar 40 notas', 'Em 06/05/1949, guardar 40 notas')
    code, r = audit(cli, book, 1)
    assert code == 0 and not r['warnings'], r


# chapter 2 of the English history book: Lovelace's words, quoted, are not the author's filler
LOVELACE = (
    'For her, the Analytical Engine "weaves algebraic patterns just as the Jacquard loom weaves flowers and leaves".'
)


@pytest.mark.parametrize(
    'language, text',
    [
        ('en', LOVELACE),
        ('pt-BR', 'O tutorial diz que “basicamente tudo é objeto”.'),
        ('pt-BR', 'Ele escreveu «é só abrir o arquivo».'),
    ],
    ids=['the Lovelace case', 'curly quotes', 'guillemets'],
)
def test_a_filler_word_inside_quotes_is_fine(cli, book, language, text):
    data = load(book / 'book.yaml')
    data['language'] = language
    save(book / 'book.yaml', data)
    edit(book / CHAPTER, 'Guardar 40 notas', text + '\n\nGuardar 40 notas')
    code, r = audit(cli, book, 1)
    assert not any('filler word' in w for w in r['warnings']), r['warnings']


def test_a_filler_word_outside_quotes_still_warns(cli, book):
    edit(book / CHAPTER, 'Guardar 40 notas', 'O tutorial diz "tudo é objeto", e basicamente é.\n\nGuardar 40 notas')
    code, r = audit(cli, book, 1)
    fillers = [w for w in r['warnings'] if 'filler word' in w]
    assert len(fillers) == 1 and fillers[0].endswith('filler word "basicamente"'), r['warnings']


def test_a_book_without_any_analogy_is_a_warning(cli, book):
    for path in (book / 'chapters').glob('*.md'):
        text = path.read_text(encoding='utf-8')
        path.write_text(text.replace('💡 **Analogia:**', '💡 **Dica:**'), encoding='utf-8')
    code, r = audit(cli, book)
    assert code == 0 and any('analogy' in w for w in r['warnings']), r


def test_a_photo_without_credit_is_an_error(cli, book):
    (book / 'img' / 'c01-foto.jpg').write_bytes(b'fake')
    edit(book / CHAPTER, 'Guardar 40 notas', '![Uma foto](../img/c01-foto.jpg)\n\nGuardar 40 notas')
    code, r = audit(cli, book, 1)
    assert code == 1 and any('c01-foto.jpg' in e and 'CREDITS.md' in e for e in r['errors']), r
    (book / 'img' / 'CREDITS.md').write_text('# Créditos\n\n- c01-foto.jpg: foto, domínio público\n', encoding='utf-8')
    code, r = audit(cli, book, 1)
    assert code == 0, r


def test_an_image_over_1_mb_is_a_warning(cli, book):
    (book / 'img' / 'c01-tela.png').write_bytes(b'x' * (1024 * 1024 + 1))
    (book / 'img' / 'CREDITS.md').write_text('# Créditos\n\n- c01-tela.png: tela, CC BY 4.0\n', encoding='utf-8')
    edit(book / CHAPTER, 'Guardar 40 notas', '![Uma tela](../img/c01-tela.png)\n\nGuardar 40 notas')
    code, r = audit(cli, book, 1)
    assert code == 0 and any('c01-tela.png has 1.0 MB' in w for w in r['warnings']), r


OPEN_PORT = [
    ('compose short syntax', '```yaml\n# a API na porta 8080\nports:\n  - "8080:80"\n```', '8080:80'),
    ('compose without quotes', '```yaml\n# a API\nports:\n  - 8080:80\n```', '8080:80'),
    ('docker run -p', '```bash\n# sobe o nginx\ndocker run -d -p 8080:80 nginx\n```', '8080:80'),
    ('docker run --publish', '```bash\n# sobe o nginx\ndocker run -d --publish=5432:5432 postgres\n```', '5432:5432'),
]


@pytest.mark.parametrize('case, block, port', OPEN_PORT, ids=[o[0] for o in OPEN_PORT])
def test_a_port_open_on_every_interface_is_a_warning(cli, book, case, block, port):
    edit(book / CHAPTER, '## 🏋️ Pratique', block + '\n\n## 🏋️ Pratique')
    code, r = audit(cli, book, 1)
    assert code == 0 and any(port in w and '127.0.0.1' in w for w in r['warnings']), r


@pytest.mark.parametrize(
    'block',
    [
        '```yaml\n# só nesta máquina\nports:\n  - "127.0.0.1:8080:80"\n```',
        '```bash\n# só nesta máquina\ndocker run -d -p 127.0.0.1:8080:80 nginx\n```',
        '```bash\n# aberta de propósito: o servidor recebe acessos da rede\ndocker run -d -p 0.0.0.0:80:80 nginx\n```',
        '```text\n0.0.0.0:8080->80/tcp\n```',
        '```bash\n# mapeia a porta\nssh -p 2222 ana@servidor\n```',
    ],
    ids=['compose local', 'run local', 'explicit 0.0.0.0', 'output', 'ssh -p'],
)
def test_local_explicit_or_unrelated_ports_are_fine(cli, book, block):
    edit(book / CHAPTER, '## 🏋️ Pratique', block + '\n\n## 🏋️ Pratique')
    code, r = audit(cli, book, 1)
    assert not any('127.0.0.1' in w for w in r['warnings']), r


SOURCE = '- [The Python Tutorial](https://docs.python.org/3/tutorial/), conferido em 2026-11-20.'


@pytest.mark.parametrize(
    'line',
    [
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/) (conferido em 2026-11-19)',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), 22/11/2021, consultado em 19/11/2026.',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/) (checked on 2026-11-27)',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), checked on November 19, 2026.',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), conferido em 19 de novembro de 2026.',
    ],
    ids=[
        'iso, earlier session',
        'day first, after a publication date',
        'in the future',
        'month in english',
        'month in portuguese',
    ],
)
def test_a_checked_date_from_another_session_is_an_error(cli, book, line):
    """SOURCES.md §1: a checked date means the page was opened in this session. The English book's chapters
    copied their dossier's dates (from a search, a day before) without opening anything."""
    edit(book / CHAPTER, SOURCE, line)
    code, r = audit(cli, book, 1)
    assert code == 1 and any('opened in this session' in e and '2026-11-20' in e for e in r['errors']), r['errors']


@pytest.mark.parametrize(
    'line',
    [
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), 22/11/2021, consultado em 20/11/2026.',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/) (checked on 2026-11-20)',
        '- Saída real: Python 3.14, Windows 11, em 12/11/2026.',
        '- [The Python Tutorial](https://docs.python.org/3/tutorial/), dez. 2022, sem data de conferência.',
    ],
    ids=['publication date is not a check', 'english', 'a run date is not a source check', 'no date'],
)
def test_todays_checked_date_or_none_is_fine(cli, book, line):
    edit(book / CHAPTER, SOURCE, line)
    code, r = audit(cli, book, 1)
    assert code == 0, r['errors']


def test_a_chapter_already_done_keeps_the_dates_it_had(cli, book):
    """A done chapter fixed later (a reread, an errata) keeps the dates checked when it was written."""
    edit(book / CHAPTER, SOURCE, SOURCE.replace('2026-11-20', '2026-11-12'))
    data = load(book / 'book.yaml')
    data['progress'] = [{'n': 1, 'done': '2026-11-15', 'reread': '2026-11-15', 'summary': 'listas'}]
    save(book / 'book.yaml', data)
    code, r = audit(cli, book, 1)
    assert code == 0, r['errors']
    edit(book / CHAPTER, '2026-11-12', '2026-11-18')  # added after it was done, in another session
    code, r = audit(cli, book, 1)
    assert code == 1 and any('2026-11-18' in e for e in r['errors']), r['errors']


def test_a_translation_keeps_the_dates_its_original_checked(cli, book):
    """TRANSLATE.md §4: the sources and their checked dates are the original's (the translation of the history
    book kept "November 27, 2026" from the Portuguese edition)."""
    edit(book / CHAPTER, SOURCE, SOURCE.replace('2026-11-20', '2026-11-12'))
    data = load(book / 'book.yaml')
    data.update(translation_of='python-do-zero', glossary=[{'source': 'lista', 'target': 'list'}])
    save(book / 'book.yaml', data)
    code, r = audit(cli, book, 1)
    assert not any('checked date' in e for e in r['errors']), r['errors']


def test_the_whole_book_audit_does_not_check_the_dates_again(cli, book):
    edit(book / CHAPTER, SOURCE, SOURCE.replace('2026-11-20', '2026-11-12'))
    code, r = audit(cli, book)
    assert code == 0, r['errors']


def test_an_image_used_only_in_the_readme_is_not_an_orphan(cli, book):
    shutil.copy(book / 'img' / 'c01-lista.svg', book / 'img' / 'c00-cola.svg')
    readme = book / 'README.md'
    readme.write_text(readme.read_text(encoding='utf-8') + '\n![A cola do livro](img/c00-cola.svg)\n', encoding='utf-8')
    code, r = audit(cli, book)
    assert not any('c00-cola.svg' in w for w in r['warnings']), r


def test_today_is_the_computers_date():
    assert TODAY_AS_WRITTEN() == datetime.date.today()


@pytest.mark.parametrize(
    'language, date',
    [
        ('en', datetime.date(2026, 6, 5)),
        ('en-US', datetime.date(2026, 6, 5)),
        ('en-us', datetime.date(2026, 6, 5)),
        ('en-GB', datetime.date(2026, 5, 6)),
        ('en-AU', datetime.date(2026, 5, 6)),
        ('pt-BR', datetime.date(2026, 5, 6)),
    ],
)
def test_a_numeric_checked_date_is_read_as_the_book_language_writes_it(language, date):
    """Only the US writes the month first: a British book's 06/05/2026 is May 6, not June 5."""
    assert list(audit_module.checked_dates('checked on 06/05/2026', language)) == [('06/05/2026', date)]


@pytest.mark.parametrize(
    'language, stale, fresh',
    [
        ('en-GB', '19/11/2026', '20/11/2026'),
        ('en-US', '11/19/2026', '11/20/2026'),
    ],
)
def test_an_english_book_checks_the_dates_in_its_own_order(cli, book, language, stale, fresh):
    data = load(book / 'book.yaml')
    data['language'] = language
    save(book / 'book.yaml', data)
    edit(book / CHAPTER, '## 📚 Fontes', '## 📚 Sources')  # the section is found by the book language's label
    edit(book / CHAPTER, SOURCE, SOURCE.replace('conferido em 2026-11-20', f'checked on {stale}'))
    code, r = audit(cli, book, 1)
    assert any('opened in this session' in e and stale in e for e in r['errors']), r['errors']
    edit(book / CHAPTER, stale, fresh)  # only possible one way round: today in this book's order
    code, r = audit(cli, book, 1)
    assert not any('opened in this session' in e for e in r['errors']), r['errors']


def test_a_date_that_does_not_exist_is_not_a_checked_date(cli, book):
    edit(book / CHAPTER, SOURCE, SOURCE.replace('2026-11-20', '31/02/2026'))
    code, r = audit(cli, book, 1)
    assert not any('opened in this session' in e for e in r['errors']), r['errors']


def test_a_link_to_another_chapter_that_exists_is_fine(cli, book):
    edit(book / CHAPTER, '## Listas', '## Listas\n\nVeja o [laço for](02-o-laco-for.md).')
    code, r = audit(cli, book, 1)
    assert not any('missing file' in e for e in r['errors']), r['errors']


def test_a_book_without_its_images_folder(cli, book):
    shutil.rmtree(book / 'img')
    code, r = audit(cli, book)
    assert code == 1 and any('img/c00-o-livro-numa-pagina.svg' in e and 'not found' in e for e in r['errors'])
    assert not any('image not used' in w for w in r['warnings'])
