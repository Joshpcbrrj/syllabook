# PROMPT 01 — Defeitos que as traduções revelaram (antiga fase A)

- [ ] Feito

```txt
Escopo: corrigir na skill e nos scripts os três defeitos que as traduções da biblioteca revelaram (plano/V1.md, fase A): datas no formato errado para a língua, `book.py status` numa tradução fiel e palavra de enchimento dentro de citação. Fica para depois: rodar `book.py review` nos livros (prompt 02) e as avaliações finais (prompt 04). Os livros publicados não recebem errata (decisão do dono, 28/11/2026).

Contexto: Projeto Syllabook, 0.4.3-dev. Traduções publicadas na biblioteca real: From Gears to AI (historia-da-computacao-en) e The Hand and the Glove (a-mao-e-a-luva-en, tradução fiel, `original.rights`). Decisões 4 (scripts fazem o trabalho mecânico) e 8 (skill em inglês). Origem: plano/V1.md, itens A1 a A3, escritos em 28/11/2026 depois das traduções.

Tarefa: Fazer os scripts pegarem esses três casos sozinhos, com teste, para que a fase de conferência (prompt 02) use as regras corrigidas.

## 1. Pré-condições
- Planejamento 02 mesclado (as decisões dele podem mudar este prompt; o ciclo 05 confere).

## 2. Levantamento antes de editar
- skills/syllabook/scripts/audit.py: a checagem de datas de fonte (`checked`), a de palavras de enchimento e como ela pula a tradução fiel; tests/test_audit.py (tabelas ERRORS e WARNINGS).
- skills/syllabook/scripts/book.py: `status` e o que ele cobra (capítulo 0, simulado, glossário); como o audit dispensa essas partes quando há `original.rights`; tests/test_book.py.
- skills/syllabook/modes/TRANSLATE.md e references/style/en.md e pt-BR.md (formato de datas).

## 3. O que muda
- **Decidido (A1):** `audit.py` avisa sobre data no formato dd/mm/aaaa num livro em inglês ("06/05/1949" se lê 5 de junho em inglês; o caso real foi nos caps. 5 e 6 do From Gears to AI). `TRANSLATE.md` manda converter as datas para o formato da língua nova, por extenso ("May 6, 1949").
- **Decidido (A2):** `book.py status` numa tradução fiel (`original.rights`) não cobra capítulo 0, simulado nem glossário, como o audit já não cobra.
- **Decidido (A3):** `audit.py` não acusa palavra de enchimento dentro de aspas (o caso foi "just as the Jacquard loom...", fala de Lovelace no cap. 2 do From Gears to AI).
- **Analisar e propor no plano:** se o aviso de A1 vale também para outras línguas com dia e mês em ordem diferente (en-US × en-GB), e como o book.yaml diz a variante.

## 4. Testes
- Um caso de tabela para cada regra, dos dois lados: data dd/mm em livro inglês avisa, por extenso não avisa, em livro pt-BR não avisa; status de tradução fiel sem as partes fixas passa e de livro comum sem elas continua cobrando; enchimento dentro de aspas não avisa e fora continua avisando.
- Avaliação: `TRANSLATE.md` muda, então o caso 13 (traduzir) roda de novo no prompt 04, junto com a suíte; aqui, só se o dono autorizar.

## 5. Critérios de aceitação
- Os três casos reais, copiados para testes, dão o resultado certo.
- CHANGELOG [Unreleased] com uma linha por regra.

## 6. Parar e perguntar
- Se a regra de A1 pegar datas que não são datas (versões "1.2/3", frações) no livro de exemplo ou nos livros da biblioteca.

## 7. Documentação
CHANGELOG. docs/reference.md (e pt-BR, com `stamp`) só se descrever as checagens do audit.

## Validação
`pytest --cov`, `ruff check .`, `python tools/translation.py check`. Rodar `audit.py` nos dois livros traduzidos da biblioteca (clone local, sem alterar) e mostrar que os avisos de A1 aparecem onde o erro foi corrigido à mão (no histórico) e A3 não aparece.

## Git
- Branch: `fix/defeitos-das-traducoes`.
- Commit: `fix: catch translation defects in dates, fixed parts and quoted filler words`.

## Relatório final (além do contrato)
Os números do audit nos dois livros traduzidos, para o prompt 02 comparar.
```
