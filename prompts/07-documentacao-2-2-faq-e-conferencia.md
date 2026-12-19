# PROMPT 07 — Documentação (2/2): FAQ, explicação, registro 13 e conferência (antiga fase D)

- [ ] Feito

> **Ajuste (19/12/2026, [planejamento 02](planejamento/saidas/02-decisoes.md), pergunta 18):** o "registro 13" (D6) passa a ser **o próximo número livre** em `docs/decisions/`: o 13 é a estrutura da biblioteca na 1.x, e o R1, o S1 e o S2 criam os seguintes. Trocar "registro 13" no título, no escopo e no item D6, e a linha do prompts/README.md. Incorporar este bloco ao corpo antes de executar (contrato, item 3).

```txt
Escopo: os itens D4 a D9 do plano/V1.md (o D6 vira o registro 13, porque o 12 é o desenvolvimento por prompts). Fica para depois: o lançamento (prompt 08).

Contexto: Projeto Syllabook, skill congelada. Prompt 06 mesclado: plano/ fora do git (os pilotos estão em evals/pilotos/). Origem: plano/V1.md, D4 a D9, com os custos reais anotados pelo dono em 28/11/2026.

Tarefa: Deixar a documentação descrevendo a skill congelada, sem link quebrado e com as fixtures que garantem a promessa da 1.x.

## 1. Pré-condições
- Prompt 06 mesclado.

## 2. Levantamento antes de editar
- docs/faq.md, docs/tutorial.md, docs/reference.md, docs/README.md e as versões pt-BR; tests/test_compat.py e tests/fixtures/.

## 3. O que muda
- **Decidido (D4):** FAQ com os modelos; os custos reais (Docker do zero US$ 15,31; WSL do zero US$ 17,33; história US$ 12,78; inglês US$ 8,96; tradução da história US$ 7,20; tradução fiel do Machado US$ 6,60; cópia no Notion US$ 4,70); e que a cópia no Notion passa pelo modelo, é conferida pelos `checks` e pode ter erro de digitação no texto corrido.
- **Decidido (D5):** página "Explicação", curta: como a skill funciona e por que os passos de qualidade são cobrados por script, com links para os registros. Entra no docs/README no lugar de "a escrever".
- **Decidido (D6):** registro 13, "passos de qualidade cobrados por script": a releitura com código, os dossiês antes do capítulo 1 e o `facts.py --fixed`. A página "Explicação" aponta para ele.
- **Decidido (D7):** tutorial, referência e FAQ descrevem o fluxo atual (releitura com código, dossiês, `facts.py --fixed`, tradução fiel, formato de datas do prompt 01); os links funcionam; o actionlint passa.
- **Decidido (D8):** fixtures de compatibilidade em tests/fixtures/compat/: o book.yaml publicado do Das engrenagens à IA e o do From Gears to AI (tradução), cobertos por tests/test_compat.py.

## 4. Testes
- tests/test_compat.py com as fixtures novas; o teste de links.

## 5. Critérios de aceitação
- `python tools/translation.py check` sem nada; todas as páginas novas nos dois idiomas.
- A fixture da tradução valida com o `book.py validate` de hoje.

## 6. Parar e perguntar
- Algum custo ou número que o dono queira atualizar antes de publicar.

## 7. Documentação
É o próprio prompt. CHANGELOG.

## Validação
`pytest --cov`, `ruff check .`, `actionlint ...`, `python tools/translation.py check` (D9).

## Git
- Branch: `docs/faq-e-conferencia`.
- Commit: `docs: FAQ costs, explanation page, decision 13 and compatibility fixtures`.

## Relatório final (além do contrato)
O que o lançamento (prompt 08) precisa conferir.
```
