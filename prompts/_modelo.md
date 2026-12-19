# PROMPT NN — Título curto do resultado

- [ ] Feito

```txt
Escopo: o que este prompt entrega, em uma ou duas frases. Fica para depois: o que parece parte dele, mas não é (com o prompt que vai tratar).

Contexto: Projeto Syllabook. Estado atual do que vai mudar, com caminhos reais (arquivo e função). Decisões que valem aqui (docs/decisions/NNNN). Origem: quem pediu, quando, e o piloto ou avaliação que mostrou o problema.

Tarefa: uma frase com o resultado esperado.

## 1. Pré-condições
- O prompt anterior da lista "Ordem" está mesclado e o ciclo 05 dele foi feito; `pytest --cov` passa.
- (O que mais precisa existir antes: uma decisão, uma avaliação, um livro publicado.)

## 2. Levantamento antes de editar
- Arquivos e funções a ler, e por quê.
- Testes que já cobrem a parte (tests/test_<script>.py) e a avaliação que cobre o comportamento (evals/NN-*).

## 3. O que muda
- **Decidido:** cada item já decidido, verificável.
- **Analisar e propor no plano:** o que depende de escolha, com as opções.

## 4. Testes
- Os dois lados de cada condição; o caso que mostrou o defeito vira teste.
- Avaliações a rodar de novo (casos, modelo, `--runs`, `--max-cost-usd`), só com autorização.

## 5. Critérios de aceitação
- Critérios que dá para conferir com um comando ou uma leitura.

## 6. Parar e perguntar
- O que exige decisão do dono antes de seguir.

## 7. Documentação
- Páginas a atualizar (EN e pt-BR, com `stamp`), registro de decisão, CHANGELOG.

## Validação
`pytest --cov`, `ruff check .`, `actionlint ...`, `python tools/translation.py check` e o roteiro manual, se houver (uma sessão de livro, um build da biblioteca).

## Git
- Branch: `tipo/nome-curto`.
- Commit: `tipo: descrição em inglês`.

## Relatório final (além do contrato)
O que o próximo prompt precisa saber. Última linha: o comando da próxima sessão, que, se a sessão abriu um PR, só vem depois do merge conferido (contrato, item 10).
```
