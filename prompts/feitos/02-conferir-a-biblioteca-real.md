# PROMPT 02 — Conferir a biblioteca real (antiga fase B)

- [x] Feito

```txt
Escopo: rodar a revisão da skill nos 8 livros da biblioteca real, com as regras de hoje, e separar o que é defeito da skill (corrigido aqui, com teste) do que é problema do livro (anotado para o modo 5, depois da v1.0). Entram também dois defeitos da skill já conhecidos: a âncora de título com emoji (planejamento 02, pergunta 15) e as datas numéricas de um livro en-GB (sobra do prompt 01). Os livros não são alterados. Fica para depois: refazer os livros com o modo 5 (Horizonte do prompts/README.md) e a avaliação das instruções que mudarem (prompt 04).

Contexto: Projeto Syllabook, 0.4.3-dev. Biblioteca real `biblioteca-syllabook` (D:\01 - DEV\Github\biblioteca-syllabook): 3 livros criados (created-books/), 3 aprimorados (improved-materials/), 2 traduzidos (translated-books/), com site e os 8 EPUBs na release `epubs`. Decisão do dono, 28/11/2026: os livros antigos não recebem errata agora; um erro de fato que engana o leitor (data, nome) é levado ao dono.
- Achados que já existiam (plano/V1.md, "Achados para o modo 5"): Docker do zero com 71 avisos antigos de linha longa e meta fraca no cap. 5; Git e GitHub essencial com 10 avisos de linha longa; Docker Compose na prática com meta fraca no cap. 7.
- Linha de base do prompt 01 (PR #14, `audit.py` com as regras novas): From Gears to AI (historia-da-computacao-en) com 0 erros e 3 avisos de data ambígua ainda no texto (`1/9/2007` no cap. 10, linha 245; `8/1/2024` no cap. 11, linhas 214 e 228); The Hand and the Glove (a-mao-e-a-luva-en) com 0 erros e 0 avisos.
- Âncora com emoji: o Docker do zero tem a nota "âncora de título com emoji difere entre GitHub e Zensical (problema da skill a investigar)" (planejamento 01, diagnóstico; planejamento 02, pergunta 15).
- Datas en-GB: `checked_dates` (skills/syllabook/scripts/audit.py) lê as datas numéricas de "Sources" com o mês primeiro em todo livro `en*`, então num livro `en-GB` "06/05/1949" vira 5 de junho. Fica de fora do `misread_dates`, que já vale para toda variante `en*` (PR #14). Nenhum livro da biblioteca é en-GB hoje. Decisão do dono, 19/12/2026 (ciclo 05 do prompt 01): corrigir neste prompt.

Tarefa: Saber, com as regras corrigidas no prompt 01, o que cada livro publicado precisa e se a skill ainda tem defeitos, e corrigir os dois defeitos já conhecidos.

## 1. Pré-condições
- Prompt 01 mesclado e o ciclo 05 dele feito; a biblioteca local atualizada (`git pull` lá, sem alterar nada).

## 2. Levantamento antes de editar
- skills/syllabook/modes/REVIEW.md e `book.py review` (`cmd_review`: o que ele roda e o formato da saída).
- library.yaml e os book.yaml dos 8 livros.
- skills/syllabook/scripts/audit.py, `checked_dates` e `misread_dates`; tests/test_audit.py (tabelas ERRORS e WARNINGS).
- Âncora: como o `build.py` e o Zensical geram o id de um título com emoji, como o GitHub o gera e onde a skill escreve links para títulos (sumário, "Próximos passos", referências cruzadas); tests/test_build.py.

## 3. O que muda
- **Decidido:** `book.py review` em cada livro, numa cópia temporária fora dos dois repositórios. Tabela: livro, erros, avisos por tipo, o que é antigo (já conhecido, inclusive a linha de base do prompt 01) e o que é novo.
- **Decidido:** cada achado vai para uma de três listas: defeito da skill (corrigir com teste, como no prompt 01, neste PR ou num `fix/` próprio se for grande); problema do livro (prompts/planejamento/saidas/02-achados-para-o-modo-5.md); erro de fato que engana o leitor (perguntar ao dono se vale errata já).
- **Decidido:** no site publicado (endereço em prompts/planejamento/README.md), os 8 livros na página inicial, as trilhas certas, a busca funcionando (abrir o site no navegador e buscar um termo de um livro) e os 8 EPUBs na release `epubs`. Anotar o que divergir.
- **Decidido (âncora):** reproduzir com um título com emoji numa cópia do livro de exemplo (tests/fixtures/sample-book/). Se for defeito da skill, corrigir num PR `fix/...` próprio, com teste (contrato, item 7); se não for, explicar o porquê no relatório e anotar o caso do Docker do zero na lista do modo 5.
- **Decidido (en-GB):** `checked_dates` lê o dia primeiro quando o `language` do livro é `en-GB` (e as outras variantes de dia primeiro que o levantamento achar), e o mês primeiro em `en` e `en-US`. Teste dos dois lados: a mesma data em `en-US` e em `en-GB` dá dias diferentes; uma data só possível com o dia primeiro, num livro en-GB, não vira erro. Linha no CHANGELOG.
- **Analisar e propor no plano:** se a lista de variantes de dia primeiro fica numa constante do `audit.py` (com o porquê, CLAUDE.md "Convenções") ou se basta `en-GB`.

## 4. Testes
- Para cada defeito da skill: o teste que falha antes da correção (en-GB e, se for defeito, a âncora).
- `audit.py` e `build.py` não perdem cobertura (o `audit.py` fica em 100%).

## 5. Critérios de aceitação
- Os 8 livros têm linha na tabela; nenhum arquivo da biblioteca mudou (`git status` limpo lá).
- saidas/02-achados-para-o-modo-5.md existe e o "Horizonte" do prompts/README.md aponta para ele.
- O defeito en-GB tem teste e linha no CHANGELOG; a âncora tem conclusão (defeito corrigido num `fix/` com teste, ou explicação).

## 6. Parar e perguntar
- Erro de fato que engana o leitor. Já há um candidato: as 3 datas ambíguas do From Gears to AI (caps. 10 e 11). Levar ao dono com o trecho e a data certa da fonte.
- Defeito da skill que muda uma regra das instruções (vai para avaliação no prompt 04).

## 7. Documentação
CHANGELOG, para cada correção na skill. docs/reference.md (e pt-BR, com `stamp`) só se descrever a regra das datas.

## Validação
`pytest --cov`, `ruff check .`, `actionlint ...`, `python tools/translation.py check`. Mostrar a tabela e o `git status` da biblioteca.

## Git
- Branch: `fix/conferir-biblioteca-real`.
- Commits: `docs: review the published library with the current rules` e um `fix:` por defeito corrigido (por exemplo, `fix: read numeric source dates day first in en-GB books`). A âncora, se for defeito, vai num PR `fix/...` próprio.

## Relatório final (além do contrato)
A tabela dos livros e os defeitos corrigidos, para o prompt 04 saber quais avaliações rodar.
```
