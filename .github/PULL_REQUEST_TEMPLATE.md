## What changes

<!-- One or two sentences. Link the issue: "Closes #123". If it runs a prompt of the queue, name it: "Prompt 03". -->

## Why

<!-- The problem the change solves. -->

## How I checked it

<!-- The commands and their numbers: tests passed and skipped, coverage, a sample book built, image previews, evals run (case, model, cost, result). -->

## Before sending

**Tests and CI**

- [ ] `pytest --cov -rs` passes, with coverage at the minimum in `pyproject.toml` or more and no test skipped for a missing tool of `requirements-dev.txt`.
- [ ] `audit.py`, `book.py`, `facts.py` and `common.py` still at 100% (`coverage report --include=...` as in the CI).
- [ ] `ruff check .` and `actionlint` pass; `python tools/translation.py check` reports nothing.
- [ ] A new rule in a script came with its test case (a line in `ERRORS` or `WARNINGS`), written first and seen failing.

**The skill**

- [ ] If I changed the skill's instructions (`SKILL.md`, `modes/`, `references/`), I ran the eval that covers that part (`evals/README.md`) with a cost cap, and recorded it in `evals/RESULTADOS.md`; or I said here why not.
- [ ] Skill and code in English; short sentences; one term per concept.
- [ ] If `skills/syllabook/assets/library/` changed, I said here that `syllabook-library` needs `tools/sync_template.py` after the merge.

**Docs, version and queue**

- [ ] If I changed an English documentation page, I updated the `.pt-BR.md` version and ran `stamp` (or said here that it needs translating).
- [ ] `CHANGELOG.md` updated under "Unreleased" ("Development" for prompts, CI and `CLAUDE.md`); while it has notes, the version ends in `-dev` in `common.py` and `SKILL.md`.
- [ ] If this PR runs a prompt, its "Feito" box is checked, the file moved to `prompts/feitos/` and the links updated.
- [ ] If it goes against a decision in `docs/decisions/`, I explained why above.

**Safety**

- [ ] Nothing copied from third parties beyond short quotations with their source.
- [ ] No personal data, passwords or tokens.
