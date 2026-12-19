# Achados da biblioteca real para o modo 5 (prompt 02)

Conferência de 19/12/2026, com as regras da 0.4.3-dev (as do prompt 01 e as três correções do prompt 02). `book.py review` e `book.py validate` rodaram em cada livro, numa cópia da biblioteca `biblioteca-syllabook` (commit `b07ed21`) fora dos dois repositórios; a biblioteca não mudou. Decisão do dono, 28/11/2026: os livros publicados não recebem errata agora; o que está aqui entra na revisão de cada um pelo modo 5, depois da v1.0 (Horizonte do [prompts/README.md](../../README.md)).

## Tabela

"Antigo" é o que já se sabia (`plano/V1.md`, "Achados para o modo 5", e a linha de base do prompt 01); "novo" é o que só as regras de hoje mostram.

| Livro | Pasta | Erros | Avisos | Antigo | Novo |
| --- | --- | --- | --- | --- | --- |
| Docker Compose na prática | `created-books` | 0 | 1: meta fraca no cap. 7 | meta fraca no cap. 7 | — |
| Das engrenagens à IA | `created-books` | 0 | 0 | — | — |
| Inglês do zero ao intermediário | `created-books` | 0 | 2: fontes do `book.yaml` sem data de conferência | — | as 2 fontes sem data |
| Docker do zero | `improved-materials` | 0 | 72: 71 linhas longas e meta fraca no cap. 5 | os mesmos 71 e o cap. 5 | — |
| Git e GitHub essencial | `improved-materials` | 0 | 10: 9 linhas longas e "rodar `audit.py --original`" | 10 linhas longas | uma linha longa a menos; o aviso do `--original` |
| WSL do zero | `improved-materials` | 0 | 0 | — | — |
| The Hand and the Glove | `translated-books` | 0 | 0 | 0 e 0 (prompt 01) | — |
| From Gears to AI | `translated-books` | 0 | 3: datas numéricas ambíguas | as mesmas 3 (prompt 01) | — |

Nenhum livro tem fonte velha (mais de um ano sem conferir) nem revisão vencida (`review_by` entre 2027-05 e 2027-11).

## Problemas dos livros (para o modo 5)

- **Docker do zero:** 71 linhas de código com mais de 80 caracteres (caps. 1 a 12; o cap. 4 tem 12, o cap. 6 tem 15). Meta do cap. 5 com verbo que não se confere: "Fazer as mesmas tarefas pela interface e pela CLI e saber quando usar cada uma".
- **Docker Compose na prática:** meta do cap. 7 com verbo que não se confere: "Declarar volume nomeado e entender a diferença entre down e down -v".
- **Git e GitHub essencial:** 9 linhas longas (caps. 2, 4, 5, 6, 7 e 9). O original é uma página do Notion, então o `audit.py --original` não roda sozinho: para conferir a cópia, baixar o original com o `ingest.py` e rodar o `audit.py --original <pasta>`.
- **Inglês do zero ao intermediário:** duas fontes do `book.yaml` sem `checked` (Nation, 1996, "The four strands"; Conselho da Europa, CEFR Companion Volume, 2020): abrir as duas e datar, ou dizer no resumo que não abriram.
- **From Gears to AI:** três datas numéricas que um leitor britânico leria errado: `1/9/2007` (cap. 10, linha 245, anúncio do iPhone) e `8/1/2024` (cap. 11, linhas 214 e 228, AI Act em vigor). Estão certas na leitura americana (9 de janeiro de 2007; 1º de agosto de 2024, como dizem as URLs das fontes), e o livro é `en`, com grafia americana. Decisão do dono, 19/12/2026: sem errata agora; no modo 5, escrever o mês por extenso ("January 9, 2007", "August 1, 2024").
- **Docker do zero, âncora com emoji:** a nota "âncora de título com emoji difere entre GitHub e Zensical" é de 26/11/2026, quando o livro foi publicado sem o emoji no título "Teste de nivelamento". A skill passou a tirar o hífen do GitHub no site em 27/11/2026 (`build.py`, `site_anchors`), e o link do README funciona no GitHub e no site. Nada a fazer no livro; o título pode voltar a ter o 🎯 dos outros livros na revisão.

## Site e release

- Página inicial com os 8 livros, nas três seções; trilhas certas (DevOps: Docker do zero → Docker Compose na prática; Ferramentas do dev: WSL do zero → Git e GitHub essencial; os outros dois em "Outros livros").
- Busca: "Jacquard" dá 54 resultados, nos dois livros de história.
- Release `epubs`: os 8 EPUBs, de 28/11/2026.
- Divergência: a aba do site dizia "iblioteca-syllabook". Era defeito da skill (`build.py site`), corrigido neste prompt; o site muda na próxima publicação da biblioteca.

## Defeitos da skill (corrigidos com teste)

- `audit.py`: data numérica de conferência num livro `en-GB` lida com o mês primeiro (`MONTH_FIRST`).
- `build.py site`: o nome do site perdia a primeira letra.
- `book.py review`: não mostrava os avisos do `book.py validate` (metas fracas, fontes sem data), que passam a vir em `book_yaml`.
- Âncoras de títulos (PR `fix/` próprio): no EPUB, um link com o hífen do GitHub (`#-teste-de-nivelamento`) não achava o título; no site, um link com acento (`#revisão-rápida`, como o GitHub escreve) não achava o id do Zensical (`revisao-rapida`). Nenhum livro publicado tinha esses links.
