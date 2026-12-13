# PROMPT 04 — Avaliações finais e skill congelada (antiga fase C)

- [ ] Feito

```txt
Escopo: rodar a suíte de avaliações de comportamento com a skill como vai sair na v1.0, corrigir o que falhar (com teste e nova rodada só dos casos que falharam) e congelar a skill. Fica para depois: a documentação, que descreve a skill congelada (prompts 06 e 07).

Contexto: Projeto Syllabook. 18 casos em evals/ (evals/README.md). Juiz Opus (o Sonnet e o Haiku reprovaram respostas certas em 26/11/2026). Casos com scaffold e Bash rodam só no WSL, com evals/wsl-eval.sh. Cada rodada custa de US$ 0,10 a 0,60 por caso na conta do dono, e as avaliações dividem o limite de 5 horas com as sessões de livro: nunca rodar as duas juntas. Origem: plano/V1.md, itens C1 a C3.

Tarefa: Provar que a skill faz o que as instruções dizem, com o modelo que as pessoas usam, e travá-la para a v1.0.

## 1. Pré-condições
- Prompt 03 mesclado (feito em 13/12/2026); nenhuma sessão de livro rodando; autorização do dono para o custo estimado (mostrar a conta antes: casos × runs × preço médio).

## 2. Levantamento antes de editar
- evals/README.md (comandos, tags, `--ablation none`), os casos 13 (traduzir) e 18 (traduzir para a língua ensinada, que nunca rodou).
- O que mudou nas instruções desde a última rodada (CHANGELOG e `git log -- skills/syllabook/*.md skills/syllabook/modes skills/syllabook/references`).

## 3. O que muda
- **Decidido (C1):** suíte curta com Sonnet (`--model sonnet`), juiz Opus, `--ablation none`, incluindo os casos 13 e 18; os casos `completo` no WSL com `evals/wsl-eval.sh`.
- **Decidido (C2):** cada caso que falhar: ler a última mensagem da rodada (o README explica falhas que são do sandbox), corrigir a skill com teste e rodar de novo só os que falharam, até passar.
- **Decidido:** evals/RESULTADOS.md (novo): data, versão da skill, modelo, juiz, caso, votos, custo e observação. Uma linha por caso e rodada.
- **Decidido (C3):** congelar a skill: a partir daqui, `skills/` só muda se um prompt seguinte achar um defeito, com teste e a avaliação da parte mudada de novo. Registrar no CLAUDE.md.

## 4. Testes
Para cada correção: teste do script, se for script; o caso de avaliação que falhou, se for instrução.

## 5. Critérios de aceitação
- Todos os casos da suíte curta passam com Sonnet; os `completo` passam no WSL ou têm a explicação aceita pelo evals/README.md.
- evals/RESULTADOS.md com a rodada final e o custo total.

## 6. Parar e perguntar
- Antes de cada rodada, o custo estimado.
- Caso que só passa enfraquecendo a regra.

## 7. Documentação
evals/README.md (o RESULTADOS.md e a regra do congelamento), CLAUDE.md, CHANGELOG.

## Validação
`pytest --cov`, `ruff check .`, o relatório das avaliações (evals/results/report.html, fora do git) resumido no RESULTADOS.md.

## Git
- Branch: `test/avaliacoes-finais`.
- Commit: `test: final behavior evals before 1.0 and freeze the skill`.

## Relatório final (além do contrato)
Tabela de casos com votos e custo; o que foi corrigido; a data do congelamento.
```
