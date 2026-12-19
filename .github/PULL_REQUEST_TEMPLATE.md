<!-- Título: `tipo: descrição (Prompt NN · versão)`, por exemplo `fix: links das traduções (Prompt 01 · 0.4.3)`. Sem prompt ou sem versão nova, só a parte que existe. -->

## O que muda

<!-- Um item por mudança, com o motivo. Cite a issue ("Fecha #123"), o prompt e as decisões (docs/decisions/, decisões do dono). Se contraria um registro de docs/decisions/, explique por quê. -->

## Como testar

<!-- Passos que o revisor repete: comandos, um livro de exemplo, o site ou o EPUB gerado. -->

### Evidências locais

<!-- Os números: testes aprovados e pulados (e por quê), cobertura total e dos arquivos mexidos, lint, actionlint, traduções, AGENTS.md, testes vistos falhando antes da correção, avaliações (caso, modelo, votos, custo). O que só se confere na CI ou numa sessão de livro de verdade fica dito aqui. -->

## Checklist

- [ ] `pytest --cov -rs` passa, com a cobertura no mínimo do `pyproject.toml` ou acima, e nenhum teste pulado por falta de uma ferramenta do `requirements-dev.txt`
- [ ] `audit.py`, `book.py`, `facts.py` e `common.py` continuam em 100% (`coverage report --include=...`, como na CI)
- [ ] `ruff check .` e `actionlint` passam; `python tools/translation.py check` e `python tools/instructions.py --check` não acusam nada
- [ ] Regra nova num script veio com o caso de teste (uma linha em `ERRORS` ou `WARNINGS`), escrito antes e visto falhando
- [ ] Mudança nas instruções da skill (`SKILL.md`, `modes/`, `references/`) rodou a avaliação da parte mudada, com teto de custo, registrada em `evals/RESULTADOS.md`; ou está dito acima por que não
- [ ] Página em inglês mudada tem a `.pt-BR.md` atualizada e o `stamp`
- [ ] `CHANGELOG.md` atualizado em "Unreleased" ("Development" para prompts, CI e `CLAUDE.md`); com notas lá, a versão termina em `-dev` em `common.py` e no `SKILL.md`
- [ ] Mudança no `CLAUDE.md` veio com o `AGENTS.md` sincronizado (`python tools/instructions.py --sync`)
- [ ] Se mudou `skills/syllabook/assets/library/`, está dito acima que o `syllabook-library` precisa do `tools/sync_template.py` depois do merge
- [ ] Se executa um prompt, a caixa "Feito" está marcada, o arquivo foi para `prompts/feitos/` e os links foram atualizados
- [ ] Nada copiado de terceiros além de citações curtas com a fonte; nenhum dado pessoal, senha ou token
