# PROMPT 08 — Lançar a v1.0 (antiga fase E)

> **Ajuste (19/12/2026, [planejamento 02](planejamento/saidas/02-decisoes.md), pergunta 5):** com o R1, o `syllabook-library` e o `tools/sync_template.py` saem. O E4 deixa de existir (ou vira conferir que a release anexa o `library-skeleton.zip`), e o "sync do modelo de biblioteca" sai do "Parar e perguntar". Incorporar este bloco ao corpo antes de executar (contrato, item 3).

```txt
Escopo: passar o CHANGELOG para 1.0.0, a versão nos três lugares, a tag e a release, e conferir a instalação no Claude Code e no app do Claude. Fica para depois: o Horizonte do prompts/README.md (refazer livros com o modo 5 e o resto).

Contexto: Projeto Syllabook. A release é feita pela Action "Skill release" quando uma tag `vX.Y.Z` anotada chega ao GitHub (CONTRIBUTING.md, "Versions"); não criar a release à mão. Origem: o antigo roteiro até a v1.0, E1 a E6.

Tarefa: Publicar a v1.0 e conferir que ela chega a quem usa.

## 1. Pré-condições
- Prompt 07 mesclado; CI verde na main; ciclo 05 do 07 confirmou que nenhuma decisão do planejamento 02 precisa entrar antes.

## 2. Levantamento antes de editar
- CHANGELOG.md, .claude-plugin/plugin.json, `VERSION` em skills/syllabook/scripts/common.py, `metadata.version` no SKILL.md; .github/workflows/skill-release.yml; tools/package_skill.py.
- Se skills/syllabook/assets/library/ mudou desde a v0.4.2 (`git diff v0.4.2 -- skills/syllabook/assets/library`).

## 3. O que muda
- **Decidido (E1):** `[Unreleased]` vira `[1.0.0] - <data>`, com um parágrafo do que a 1.0 promete.
- **Decidido (E2):** os três números em 1.0.0. Commit, PR, CI verde, merge.
- **Decidido (E3, com autorização):** `git tag -a v1.0.0 -m v1.0.0` e push da tag. Baixar o syllabook.zip da release e conferir o conteúdo.
- **Decidido (E4):** `tools/sync_template.py` no syllabook-library só se o esqueleto mudou.
- **Decidido (E5):** numa sessão nova do Claude Code com o marketplace, a 1.0 chega sozinha.
- **Decidido (E6):** lembrar o dono de subir o zip no app do Claude e fazer um teste rápido.

## 4. Testes
Os testes de versão (os três números iguais, sem `-dev` depois do `[1.0.0]`).

## 5. Critérios de aceitação
- Release v1.0.0 com o syllabook.zip; o marketplace mostra 1.0.0; o zip abre e tem a skill inteira.

## 6. Parar e perguntar
- Antes do push da tag e antes do sync do modelo de biblioteca.

## 7. Documentação
CHANGELOG; página do Syllabook no Notion (só com autorização).

## Validação
`pytest --cov`, `ruff check .`; a Action "Skill release" verde; `gh release view v1.0.0`.

## Git
- Branch: `release/1.0.0`.
- Commit: `chore: release 1.0.0`.

## Relatório final (além do contrato)
O link da release, o que foi conferido no Claude Code e no app, e o primeiro item do Horizonte para o ciclo 05 transformar em prompt.
```
