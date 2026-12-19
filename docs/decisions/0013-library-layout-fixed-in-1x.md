# 13. The library keeps one folder per mode in 1.x

**English** | [Português](0013-library-layout-fixed-in-1x.pt-BR.md)

**Status:** accepted · **Source:** owner's decision of 2026-12-19 (`prompts/planejamento/saidas/02-decisoes.md`, question 1)

## Context

A library keeps every book in the folder of the mode that made it: `created-books/`, `improved-materials/` and `translated-books/` (`assets/library/SKELETON.md`). The owner proposed folders by topic, in alphabetical order, with the track in each title ("DevOps track 1 — Docker", "DevOps track 2 — Compose"), because a long list of books is hard to browse. Version 1.0 promises that every `book.yaml` and `library.yaml` written in 1.x stays valid (`tests/test_compat.py`). Moving to topic folders would mean moving every book, changing the website and EPUB workflows and `build.py lists`, just before that promise starts.

## Decision

In all of 1.x the library keeps one folder per mode. Books are grouped through the `track` field of `book.yaml` (name and order), which already exists: the front page lists books by track. Before 1.0, the skill suggests a track name and a book title at the end of a book, and the person can keep their own (prompt S2). Topic folders wait for a 2.0, as a breaking change with its own migration.

## Consequences

Libraries made with any 1.x version keep the same layout, and the workflows and `build.py lists` keep finding books where they are. A track shows the order of a series without renaming folders. A 2.0 that brings topic folders must move existing books and say so in the CHANGELOG.
