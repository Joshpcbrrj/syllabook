# PLANEJAMENTO 05 — Ciclo: validar e replanejar

Prompt que se repete: executar depois do merge de cada prompt da fila. Não tem caixa "Feito"; cada execução fica registrada no "Diário" de prompts/planejamento/saidas/diario.md.

```txt
Escopo: validar o prompt que acabou de ser mesclado, registrar o aprendizado e deixar pronto só o próximo prompt da fila. Sem mudar a skill nem os scripts. Arquivos que este prompt grava: saidas/diario.md, o próximo prompt da fila (ajuste), prompts/README.md, docs/decisions/ se o dono decidir algo, CLAUDE.md se uma regra mudou e, só com autorização, a página do Syllabook no Notion.

Contexto: Projeto Syllabook, desenvolvimento por prompts (Decisão 12). A última entrada de saidas/diario.md e a lista "Ordem" dizem qual prompt acabou.

Tarefa: Fechar o ciclo do último prompt e preparar o seguinte.

## 1. Validar o resultado
- main atualizada; `pytest --cov -rs`, `ruff check .`, `actionlint ...` e `python tools/translation.py check` passam (rodar e mostrar os números: testes, pulados, cobertura).
- Comparar o PR do prompt (`gh pr list --state merged`, `gh pr view <número>`) com o prompt: o que ficou de fora, o que foi além, pendências (avaliações não rodadas, conferências que só uma sessão de livro faz).
- Se o prompt mudou as instruções da skill: as avaliações da parte mudada estão em evals/RESULTADOS.md, com data, modelo, votos e custo.
- Nada de "pronto" sem evidência (superpowers:verification-before-completion).

## 2. Registrar o aprendizado
Uma entrada em saidas/diario.md: data, prompt, versão, números dos testes, o que funcionou, o que surpreendeu, o que a skill ou o processo precisa ajustar e as pendências.

## 3. Replanejar
- Conferir o próximo prompt da fila com o código de hoje (nomes, arquivos, comandos e opções citados existem?), com as decisões novas e com o aprendizado. Incorporar os blocos "Ajuste…", se houver (contrato, item 3).
- Mudança de escopo, de ordem ou de prioridade é decisão do dono: perguntar antes.
- Antes do prompt 04 (skill congelada) e antes do 08 (lançamento): em vez de olhar só o próximo, conferir se alguma decisão do 02 ainda precisa entrar antes.
- Atualizar a lista "Ordem" do prompts/README.md.

## 4. Notion (só com autorização)
Se o dono pedir, atualizar a página do Syllabook com o estado: prompts feitos, decisões novas, próximo prompt. Mostrar o texto antes de gravar. Sem autorização, registrar no relatório o que o Notion deixou de refletir.

## Validação
Os mesmos comandos do passo 1. O diário tem a entrada nova e o próximo prompt está pronto, com caminhos reais.

## Git
- Branch: `docs/ciclo-<NN>` (por exemplo, `docs/ciclo-01`).
- Commit: `docs: close the prompt NN cycle and prepare the next one`. Entrada "Development" em [Unreleased] do CHANGELOG, sem subir a versão.
- PR com o template. Não fazer push sem autorização.

## Relatório final
Resultado da validação (com números), aprendizado em três linhas, o que mudou no próximo prompt, se o Notion foi atualizado (ou o que ficou desatualizado nele) e qual prompt executar em seguida. O comando dele só vem depois do merge conferido do PR do ciclo (contrato, item 10).
```
