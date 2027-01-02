# PROMPT S2 — Entrega principal no GitHub Pages, EPUB e Notion opcionais

```txt
Escopo: mudar o fim da publicação para a entrega principal da decisão 9 (livro na biblioteca do GitHub, com o site no GitHub Pages), com o EPUB e a cópia no Notion como escolhas opcionais e o "só EPUB, sem biblioteca" como uma das escolhas; a sugestão de nome de trilha e de livro no fim (parte compatível da ideia 3); e o campo opcional `skill_version` no book.yaml. Fica para depois: o formato da cópia no Notion (com ou sem questões, ideias 1 e 5) e a cópia pela API (Horizonte); pastas por tema (2.0, registro 13); "conceitos primeiro" e "só conceitual" (Horizonte).

Contexto: Projeto Syllabook. Hoje o modes/PUBLISH.md §3 pergunta "Publish the book to GitHub and create the copy in Notion?" com padrão sim para os dois, e a description do SKILL.md diz "Delivers Markdown, EPUB and a searchable website, publishes to GitHub and copies to Notion". O "só EPUB" existe só como saída de quem não conecta o GitHub (PUBLISH.md §3, opção 3). O book.yaml não registra a versão da skill (VERSION em scripts/common.py); a versão de cada livro da biblioteca real só se infere pelas datas (diagnóstico de 19/12/2026, seção 7: `git show b4acc49:prompts/planejamento/saidas/01-diagnostico.md`). O `track` (nome e ordem) já existe no book.yaml e o book.py o valida (`track_rules`). Decisões: registro 13 (pastas por modo na 1.x), Decisão 1 (Markdown é a fonte), Decisão 10. Origem: decisão 9 do dono (18/12/2026, contexto/descoberta-2026-12-18.md), ideias 2, 3 e 6 do Notion e as perguntas 1, 4, 7 e 8 do planejamento 02 (saidas/02-decisoes.md). Antes do S2 vêm o R1 (que tira o syllabook-library do PUBLISH.md §2) e o S1 (texto neutro), que mexem no mesmo arquivo.

Tarefa: O fim de um livro oferece a biblioteca com o site como caminho principal e o resto como escolha, sugere trilha e título, e o book.yaml guarda a versão da skill.

## 1. Pré-condições
- S1 mesclado e o ciclo 05 dele feito; `pytest --cov` passa.
- Autorização do dono para o custo das avaliações (mostrar a conta antes).

## 2. Levantamento antes de editar
- skills/syllabook/SKILL.md (description e o fluxo do fim), modes/CREATE.md (o que ele diz da publicação), modes/PUBLISH.md §1 (conexões: hoje a falta do Notion é perguntada no começo), §3 e §4, references/BOOK.md (campos do book.yaml, `track`, `next_steps`), modes/CREATE.md §7 (próximo livro da trilha).
- scripts/book.py (`validate`, `track_rules`, `edition`, `done`), scripts/build.py (lists por trilha), scripts/notion.py.
- Testes: tests/test_book.py, tests/test_track.py, tests/test_compat.py, tests/test_notion.py. Avaliações: evals/08-publicar-sem-conexoes, 14-publicar-livro-pronto, 09-proximo-livro-direcoes e 01-acionamento (a description muda).

## 3. O que muda
- **Decidido (decisão 9):** a pergunta do fim passa a ter a biblioteca com o site como caminho principal; o EPUB baixado e a cópia no Notion são opcionais; "só o EPUB, sem biblioteca" é uma das escolhas (ideia 6). A description deixa de prometer a cópia no Notion como parte do caminho padrão.
- **Decidido (decisão 9):** se a pessoa escolher o Notion, a skill confere antes de começar se há acesso de escrita (conector ou integração com permissão) e pede o link da página raiz onde criar a página do livro (o `notion_page` do library.yaml).
- **Decidido (ideia 3, parte compatível):** no fim, a skill sugere um nome de trilha e um título de livro (gravados no `track` e no `title` do book.yaml); se a pessoa não quiser, segue com o nome dela e lembra, em uma linha, que a página inicial lista os livros por trilha. Sem mudar pastas (registro 13).
- **Decidido:** `skill_version` opcional no book.yaml, com a versão do `common.VERSION`, gravado por script. Um book.yaml sem o campo continua válido (tests/test_compat.py).
- **Analisar e propor no plano:** (a) qual subcomando grava o `skill_version` (`book.py done`, `edition` ou um novo) e quando ele é atualizado (cada capítulo, cada edição); (b) se a pergunta sobre o Notion sai do começo (PUBLISH.md §1) e fica só no fim; (c) o texto exato da pergunta do fim, com as opções numeradas.

## 4. Testes
- book.py: `skill_version` aceito, gravado e mantido; book.yaml antigo sem o campo continua válido; valor que não é texto vira erro (os dois lados de cada condição, linha a mais na tabela de casos).
- Avaliações antes e depois da mudança (superpowers:writing-skills): 08, 14, 09 e 01, com Sonnet, juiz Opus, `--max-cost-usd`, só com autorização; resultado no evals/RESULTADOS.md. Se o caso 08 não cobrir a pergunta nova do fim, propor um caso novo no plano.

## 5. Critérios de aceitação
- `grep` do PUBLISH.md e do SKILL.md: nenhuma pergunta do fim com padrão "sim" para o Notion; a description sem a cópia no Notion como entrega padrão.
- tests/test_compat.py passa com as fixtures antigas; `book.py validate` aceita o `skill_version`.
- Avaliações da parte mudada registradas, com antes e depois.

## 6. Parar e perguntar
- O texto da pergunta do fim e da sugestão de trilha (mostrar antes de gravar).
- Avaliação que só passa enfraquecendo uma regra existente.

## 7. Documentação
- Registro de decisão novo (próximo número livre), nos dois idiomas com o `stamp`: a entrega principal no GitHub Pages, com EPUB e Notion opcionais; entra nas tabelas dos dois README de decisões e, como princípio, no CLAUDE.md (com o AGENTS.md sincronizado).
- docs/ que descrevem a publicação e o book.yaml (tutorial, FAQ, referência), nos dois idiomas. CHANGELOG em [Unreleased] ("Changed" e "Added"); versão com `-dev` nos três lugares.

## Validação
`pytest --cov`, `ruff check .`, `actionlint .github/workflows/*.yml skills/syllabook/assets/library/.github/workflows/*.yml`, `python tools/translation.py check`, `python tools/instructions.py --check`.

## Git
- Branch: `feat/entrega-principal-github-pages`.
- Commit: `feat: make the library website the main delivery, with EPUB and Notion optional`.

## Relatório final (além do contrato)
O texto novo da pergunta do fim, o subcomando que grava o `skill_version` e o resultado das avaliações antes e depois. Última linha: o comando da próxima sessão, que, se a sessão abriu um PR, só vem depois do merge conferido (contrato, item 10).
```
