---
name: conferir-merge
description: Use when the owner says a pull request of this repository was merged, or when a prompt is being closed and the next step or the command for the next session is needed.
---

# Conferir merge e encerrar

Confere um merge e diz o próximo passo. As regras ficam no [CLAUDE.md, "Conferência após o merge"](../../../CLAUDE.md#fluxo-de-trabalho), e no [contrato dos prompts, item 10](../../../prompts/README.md#contrato-de-execução-vale-para-todos-os-prompts). Se esta skill divergir deles, valem os documentos.

## 1. Conferir

1. `git status`: com mudanças sem commit, parar e avisar antes de trocar de branch.
2. `gh pr view <PR> --json state,mergeCommit,statusCheckRollup`: o estado é `MERGED` e as verificações passaram.
3. `git checkout main`, `git pull --ff-only` e `git merge-base --is-ancestor <SHA do merge> HEAD`: a `main` local contém o merge.
4. `gh run list --branch main --commit <SHA do merge> --json workflowName,status,conclusion,databaseId`: "Kit tests" e "CodeQL" aprovados. Acompanhar só os pendentes.

Não repetir os testes locais. Uma verificação que falhou ou não apareceu se investiga antes de confirmar.

## 2. Ver o que o merge deixou para fazer

- Mudou `skills/syllabook/assets/library/`: o `syllabook-library` precisa do `tools/sync_template.py`.
- Mudou o nome de um job em `.github/workflows/`: o dono atualiza a regra "Proteger a main" no mesmo dia.
- O PR registrou uma avaliação pendente: dizer qual, e em que prompt ela roda.

Push em outro repositório, mudança de regra e avaliação paga continuam dependendo do dono.

## 3. Achar o próximo passo

Conferir na ordem; o primeiro que se aplica é o próximo passo:

1. Trabalho já aprovado que esperava este merge, como um segundo PR do mesmo prompt.
2. O merge fechou um prompt da fila: o [ciclo 05](../../../prompts/planejamento/05-ciclo-validar-e-replanejar.md). Se ele já foi feito, o [diário](../../../prompts/planejamento/saidas/diario.md) tem a entrada desse prompt.
3. O primeiro item ainda não feito da lista ["Ordem"](../../../prompts/README.md#ordem), inclusive os que não têm caixa nem arquivo. Sem arquivo, não há comando: o ciclo 05 anterior precisa escrevê-lo.

## 4. Encerrar

A resposta tem, nesta ordem:

- O merge: PR, commit e verificações, com o que ainda está pendente.
- O que o dono ainda precisa fazer ou decidir, se houver.
- O próximo passo e, por último, o comando para copiar:

```txt
Execute o prompt prompts/NN-nome.md
```

O caminho do comando precisa existir na `main`. Parar aqui: o próximo prompt roda numa sessão nova, aberta pelo dono.
