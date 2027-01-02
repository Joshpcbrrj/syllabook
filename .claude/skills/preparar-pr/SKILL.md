---
name: preparar-pr
description: Use when code, skill or document changes in this repository are ready to become a pull request, when the owner asks to open, prepare or push a PR, or when a prompt is finished.
---

# Preparar PR

Ordem dos passos para levar uma mudança pronta até o PR. As regras ficam no [CLAUDE.md](../../../CLAUDE.md#regras-que-todo-pr-precisa-respeitar) e no [contrato dos prompts](../../../prompts/README.md#contrato-de-execução-vale-para-todos-os-prompts). Se esta skill divergir deles, valem os documentos.

## 1. Conhecer a mudança

- `git fetch origin main`, `git status` e `git diff --stat origin/main`. A branch não é a `main`, e tudo o que está nela pertence a este PR.
- Branch feita em cima de outra ainda sem merge: esperar o merge e refazer a base na `main`.
- `git config user.email`: o e-mail do commit é o `noreply` do GitHub.

## 2. Fechar o conteúdo

| Se a mudança… | Fazer |
| --- | --- |
| afeta quem usa a skill | CHANGELOG em `[Unreleased]`, com `-dev` na versão do `common.py` e do `SKILL.md` |
| é só de desenvolvimento (prompts, `CLAUDE.md`, CI, testes) | uma linha no CHANGELOG, em `[Unreleased]` → "Development" |
| cria ou muda uma regra num script | um caso na tabela de testes (`ERRORS`, `WARNINGS`), visto falhar antes |
| mexe no `SKILL.md`, em `modes/` ou em `references/` da skill | dizer qual avaliação cobre a parte ([evals/README.md](../../../evals/README.md)) e quanto custa. Rodar só com autorização e `--max-cost-usd`. Sem autorização, registrar como pendente no PR |
| muda uma página em inglês | a `.pt-BR.md` correspondente e `python tools/translation.py stamp <página>.pt-BR.md` |
| muda o `CLAUDE.md` | `python tools/instructions.py --sync` |
| muda uma skill do projeto | copiar o mesmo texto para `.claude/skills/` e `.agents/skills/` |
| muda `skills/syllabook/assets/library/` | avisar no PR que o `syllabook-library` precisa do `tools/sync_template.py` depois do merge |
| contraria um registro de `docs/decisions/` | explicar no PR e atualizar ou substituir o registro, nos dois idiomas |
| conclui um prompt | marcar `[x]` na lista "Ordem", [apagar o arquivo e trocar os links](../../../prompts/README.md#prompt-executado-e-material-usado-saem) e tirar o material que nenhum outro prompt usa |

## 3. Verificar

1. Ao mesmo tempo, porque não dependem entre si: `ruff check .`, `ruff format --check .`, `python tools/translation.py check`, `python tools/instructions.py --check`, o `actionlint` com os caminhos do [CLAUDE.md](../../../CLAUDE.md#comandos) e `pytest --cov -rs`. Cada um termina com código 0.
2. Depois da cobertura: `python tools/patch_coverage.py`, e os quatro scripts de regra em 100%.
3. Ler os testes pulados. No Windows, os de workflow são pulados por falta de bash: se o PR mexe nos workflows da biblioteca, rodá-los no WSL.
4. Depois do commit, a revisão em contexto limpo, quando o [contrato, item 7](../../../prompts/README.md#contrato-de-execução-vale-para-todos-os-prompts), pede. Corrigir os achados reais com teste, repetir as verificações afetadas e guardar a contagem.

Falhou: parar, achar a causa e só seguir com a verificação passando.

## 4. Commit e texto do PR

- Commit e título em inglês, `tipo: descrição`; no título, o prompt e a versão quando houver.
- Corpo em inglês, com todas as seções do [modelo](../../../.github/PULL_REQUEST_TEMPLATE.md), num arquivo fora do repositório.
- "Local evidence" só tem o que rodou nesta versão do código, com os números. O que não rodou aparece como não feito, com o motivo. Item da lista que não se aplica fica desmarcado, com o motivo.

## 5. Push e PR

- **Sem autorização para o push desta mudança:** parar aqui, mostrar o resumo e pedir.
- **Com autorização:** `git push -u origin <branch>` e `gh pr create --base main --body-file <arquivo>`.
- Acompanhar as verificações do PR até o fim. Uma falha se investiga pelo job (`gh run view <id> --log-failed`).
- Terminar com o link, os números e o que falta: o dono revisar e mesclar. O comando da próxima sessão só vem depois do merge, pela skill `conferir-merge`.
