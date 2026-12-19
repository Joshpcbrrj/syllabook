"""notion.py: the conversion to Notion's Markdown, the uploads and the index page."""

import notion
import pytest
from conftest import edit, load, save


def convert(text, book):
    return notion.convert(text, str(book))


def test_a_chapter_becomes_a_notion_page(cli, book):
    code, r = cli('notion', 1, '--book', book)
    assert code == 0 and r['title'] == '1. Listas'
    content = r['content']
    assert not content.startswith('# '), 'the title is the page title, not a heading in the page'
    assert '<callout icon="🗺️" color="gray_bg">\n**Neste capítulo:**' in content
    assert '<callout icon="⚠️" color="yellow_bg">' in content
    assert '<toggle>\nVer resposta\n\n4\\. `len` conta os itens' in content
    assert '<details>' not in content and '<summary>' not in content and '\n>' not in content
    assert '<image source="UPLOAD:c01-lista.svg">A lista notas' in content
    assert r['uploads'][0]['placeholder'] == 'UPLOAD:c01-lista.svg' and r['uploads'][0]['kind'] == 'svg'


def test_the_whole_book_goes_to_files_and_only_the_list_is_printed(cli, book, tmp_path):
    code, r = cli('notion', 'all', '--out', tmp_path / 'notion', '--book', book)
    assert code == 0 and 'content' not in str(r['parts'][0].keys())
    titles = [p['title'] for p in r['parts']]
    assert titles[0] == r['parent_first'] and titles[2] == '1. Listas' and len(titles) >= 5
    first = (tmp_path / 'notion' / '02-01-listas.md').read_text(encoding='utf-8')
    assert '<toggle>' in first and r['parts'][2]['chars'] == len(first)
    assert r['parts'][2]['uploads'][0]['placeholder'] == 'UPLOAD:c01-lista.svg'


def test_all_needs_a_folder(cli, book):
    code, r = cli('notion', 'all', '--book', book)
    assert code == 1 and '--out' in r['error']


def test_code_passes_through_untouched(book):
    text = '````markdown\n> não é callout\n<details>\n```python\nx = 1\n```\n````\n'
    content, uploads, _ = convert(text, book)
    assert content == text and uploads == []


def test_a_quote_with_an_answer_keeps_the_answer_as_a_toggle(book):
    text = (
        '> 🔥 **Aquecimento:** quanto é 2 + 2?\n>\n> <details>\n> <summary>Ver resposta</summary>\n>\n> 4\n>\n'
        '> </details>\n'
    )
    content, _, _ = convert(text, book)
    assert content.startswith('<callout icon="🔥" color="orange_bg">\n**Aquecimento:** quanto é 2 + 2?\n</callout>')
    assert '<toggle>\nVer resposta\n\n4\n</toggle>' in content


@pytest.mark.parametrize(
    'quote, icon, color',
    [
        ('> 💡 **Analogia:** um quadro branco.', '💡', 'blue_bg'),
        ('> ➡️ **Próximo passo:** laços.', '➡️', 'gray_bg'),
        ('> Uma nota sem emoji.', '💬', 'gray_bg'),
    ],
)
def test_each_note_becomes_a_callout_with_its_emoji(book, quote, icon, color):
    content, _, _ = convert(quote, book)
    assert content.startswith(f'<callout icon="{icon}" color="{color}">')


def test_notion_gets_only_svg_diagrams(book):
    # photos, screenshots and illustrations stay in the EPUB and the site; Notion keeps the SVG standard
    (book / 'img' / '_source').mkdir(exist_ok=True)
    (book / 'img' / '_source' / 'c01-cena.yaml').write_text('type: x\n')
    text = (
        '![Uma cena](../img/c01-cena.png)\n\n![O Mark II](../img/c01-mark2.jpg)\n\n![A lista](../img/c01-lista.svg)\n'
    )
    content, uploads, left_out = convert(text, book)
    assert left_out == ['c01-cena.png', 'c01-mark2.jpg'] and 'c01-mark2' not in content
    assert [u['kind'] for u in uploads] == ['svg'] and '<image source="UPLOAD:c01-lista.svg">A lista</image>' in content


@pytest.mark.parametrize(
    'title, shown',
    [
        ('**README.md**', '**`README.md`**'),
        ('**exemplos/tarefas/src/tarefas/db.py**', '**`exemplos/tarefas/src/tarefas/db.py`**'),
        ('**`exemplos/tarefas/src/tarefas/__init__.py`**', '**`exemplos/tarefas/src/tarefas/__init__.py`**'),
        ('**tests/test\\_tarefas.py**', '**`tests/test_tarefas.py`**'),
    ],
)
def test_a_file_title_is_code_so_notion_does_not_link_it(book, title, shown):
    # Notion turns README.md, db.py and verificar.sh into links to http://README.md (.md, .py, .sh are domains)
    content, _, _ = convert(f'{title}\n\n```python\nx = 1\n```\n', book)
    assert content.startswith(shown + '\n'), content


@pytest.mark.parametrize(
    'text, shown',
    [
        ('Rode o bootstrap.sh e depois o verificar.sh.', 'Rode o `bootstrap.sh` e depois o `verificar.sh`.'),
        ('Abra o README.md da pasta.', 'Abra o `README.md` da pasta.'),
        ('Já em código: `db.py`.', 'Já em código: `db.py`.'),
        ('Veja [o guia](https://exemplo.com/setup.sh).', 'Veja [o guia](https://exemplo.com/setup.sh).'),
        ('Em https://docs.python.org/a.py não muda.', 'Em https://docs.python.org/a.py não muda.'),
        ('Uma frase.Outra frase sem espaço.', 'Uma frase.Outra frase sem espaço.'),
    ],
    ids=['prose', 'readme', 'inline code', 'link target', 'bare url', 'not a file'],
)
def test_a_file_name_in_the_text_is_code_so_notion_does_not_link_it(book, text, shown):
    """The WSL book's captions had bootstrap.sh and verificar.sh as links to http://bootstrap.sh."""
    content, _, _ = convert(text + '\n', book)
    assert content.strip() == shown, content


def test_a_file_name_in_an_image_caption_is_code(book):
    content, _, _ = convert('![O script bootstrap.sh cria a distro](../img/c01-lista.svg)\n', book)
    assert 'O script `bootstrap.sh` cria a distro' in content, content


def test_checks_are_the_last_line_of_each_code_block_and_the_last_source():
    content = (
        'Texto.\n\n```bash\n# atualiza a lista\nsudo apt update\n}\n```\n\n```txt\nok\n```\n\n'
        '## 📚 Fontes\n\n'
        '- [Comandos do WSL](https://learn.microsoft.com/windows/wsl/basic-commands) (27/11/2026)\n'
        '- [Usar o systemd](https://learn.microsoft.com/windows/wsl/systemd)\n'
    )
    assert notion.checks(content) == [
        'sudo apt update',
        '- [Usar o systemd](https://learn.microsoft.com/windows/wsl/systemd)',
    ]


def test_a_bold_line_that_is_not_a_file_title_stays_as_it_is(book):
    content, _, _ = convert('**Passo 2. Atualizar a lista.**\n\n```bash\nsudo apt update\n```\n', book)
    assert content.startswith('**Passo 2. Atualizar a lista.**\n'), content


def test_a_chapter_link_inside_a_callout_is_removed(book):
    content, _, _ = convert('> ➡️ **Próximo passo:** o [Glossário](glossario.md) reúne os termos.\n', book)
    assert 'o Glossário reúne' in content and 'glossario.md' not in content


def test_an_image_whose_alt_text_has_brackets_is_uploaded(book):
    # the book on one page lists chapters, and one said "[user] default= no wsl.conf"
    text = '![O livro: 8. Backup: [user] default= no wsl.conf.](../img/c01-lista.svg)\n'
    content, uploads, _ = convert(text, book)
    assert [u['placeholder'] for u in uploads] == ['UPLOAD:c01-lista.svg'] and '../img/' not in content


def test_links_comments_and_generated_blocks_are_removed(book):
    text = (
        'Veja o [capítulo 2](02-o-laco-for.md#o-laco-for) e a [doc](https://docs.python.org).\n\n'
        '<!-- project: x | run: y -->\n\n<!-- nav:start -->\n---\n[◀ anterior](00.md)\n<!-- nav:end -->\n'
    )
    content, _, _ = convert(text, book)
    assert 'Veja o capítulo 2 e a [doc](https://docs.python.org).' in content
    assert '<!--' not in content and 'anterior' not in content


def test_the_glossary_by_file_name_and_chapter_zero_by_number(cli, book):
    code, r = cli('notion', 'glossario.md', '--book', book)
    assert code == 0 and r['title'] == 'Glossário'
    code, r = cli('notion', 0, '--book', book)
    assert code == 0 and r['title'] == '0. Como estudar este livro'


@pytest.mark.parametrize(
    'target, message',
    [
        (9, 'has no file yet'),
        ('nada.md', 'not found'),
        ('capitulo', 'give a chapter number'),
    ],
)
def test_targets_that_do_not_exist(cli, book, target, message):
    code, r = cli('notion', target, '--book', book)
    assert code == 1 and message in r['error']


def test_index_page_with_links_from_the_library(cli, library):
    code, r = cli('notion', 'index', '--book', library / 'created-books' / 'python-do-zero-teste')
    assert code == 0 and r['title'] == 'Python do zero (exemplo de teste)'
    content = r['content']
    assert '<callout icon="📚" color="blue_bg">' in content
    assert 'https://exemplo.github.io/minha-biblioteca/created-books/python-do-zero-teste/' in content
    assert 'https://github.com/exemplo/minha-biblioteca/tree/main/created-books/python-do-zero-teste' in content
    assert 'releases/download/epubs/python-do-zero-teste.epub' in content
    # "- 0. x" would be a numbered list inside the bullet, renumbered from 1 by Notion
    assert '- 0\\. Como estudar este livro' in content and '- 2\\. O laço for' in content and '- Glossário' in content
    # Notion's Markdown wants a blank line between blocks
    assert '</callout>\n\n## ' in content


def test_index_page_without_a_library_has_no_links(cli, book):
    data = load(book / 'book.yaml')
    data['subtitle'] = 'Um subtítulo'
    save(book / 'book.yaml', data)
    code, r = cli('notion', 'index', '--book', book)
    assert r['content'].startswith('Um subtítulo') and '📚' not in r['content']


def test_site_url():
    assert notion.site_url('Joshpcbrrj/biblioteca-syllabook') == 'https://joshpcbrrj.github.io/biblioteca-syllabook/'
    assert notion.site_url('') == ''


def test_a_chapter_without_a_title(book):
    edit(book / 'chapters' / '01-listas.md', '# 1. Listas', 'Listas')
    assert notion.title_of(open(book / 'chapters' / '01-listas.md', encoding='utf-8').read()) == ''


@pytest.mark.parametrize(
    'line, expected',
    [
        (
            r'termine a linha com uma barra (`\`) ou com dois espaços',
            r'termine a linha com uma barra (\\) ou com dois espaços',
        ),
        (r'a pasta `C:\estudos\` do Windows', r'a pasta C:\\estudos\\ do Windows'),
    ],
)
def test_inline_code_ending_in_a_backslash_becomes_plain_text(book, line, expected):
    # Notion reads "\`" as an escaped backtick and the code never closes (it refused chapter 10 of the Git book)
    content, _, _ = convert(line, book)
    assert content.strip() == expected


def test_other_inline_code_and_code_blocks_keep_their_backslashes(book):
    text = 'o `\\n` quebra a linha\n\n```text\nC:\\estudos\\\n```\n'
    content, _, _ = convert(text, book)
    assert content == text


def test_a_screenshot_left_out_points_to_the_website(cli, library):
    book = library / 'created-books' / 'python-do-zero-teste'
    (book / 'img' / 'c01-tela.png').write_bytes(b'png')
    edit(book / 'chapters' / '01-listas.md', '## Listas', '## Listas\n\n![A tela do editor](../img/c01-tela.png)')
    code, r = cli('notion', 1, '--book', book)
    assert r['left_out'] == ['c01-tela.png']
    assert (
        '🖼️ *A tela do editor* · [Ver a imagem no site](https://exemplo.github.io/minha-biblioteca/'
        'created-books/python-do-zero-teste/chapters/01-listas/)'
    ) in r['content']
