<!-- translation-of: 0013-library-layout-fixed-in-1x.md sha256:ce1b2bba2aaf -->
# 13. A biblioteca mantém uma pasta por modo na 1.x

[English](0013-library-layout-fixed-in-1x.md) | **Português**

**Situação:** aceita · **Origem:** decisão do dono em 19/12/2026 (`prompts/planejamento/saidas/02-decisoes.md`, pergunta 1)

## Contexto

A biblioteca guarda cada livro na pasta do modo que o fez: `created-books/`, `improved-materials/` e `translated-books/` (`assets/library/SKELETON.md`). O dono propôs pastas por tema, em ordem alfabética, com a trilha no título de cada livro ("Trilha DevOps 1 — Docker", "Trilha DevOps 2 — Compose"), porque uma lista longa de livros é difícil de percorrer. A versão 1.0 promete que todo `book.yaml` e `library.yaml` escrito na 1.x continua válido (`tests/test_compat.py`). Passar para pastas por tema obrigaria a mover todos os livros e a mudar os workflows do site e do EPUB e o `build.py lists`, logo antes de essa promessa começar.

## Decisão

Em toda a 1.x a biblioteca mantém uma pasta por modo. Os livros se agrupam pelo campo `track` do `book.yaml` (nome e ordem), que já existe: a página inicial lista os livros por trilha. Antes da 1.0, a skill sugere um nome de trilha e um título de livro no fim de um livro, e a pessoa pode manter os dela (prompt S2). Pastas por tema esperam uma 2.0, como mudança incompatível, com migração própria.

## Consequências

Bibliotecas feitas com qualquer versão 1.x mantêm a mesma estrutura, e os workflows e o `build.py lists` continuam achando os livros onde estão. A trilha mostra a ordem de uma série sem renomear pastas. Uma 2.0 que traga pastas por tema precisa mover os livros que existem e dizer isso no CHANGELOG.
