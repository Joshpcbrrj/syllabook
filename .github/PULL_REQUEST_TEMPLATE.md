<!-- Title: `type: description (Prompt NN · version)`, for example `fix: translation links (Prompt 01 · 0.4.3)`. Without a prompt or a new version, keep only the part that exists. Pull requests and commits are written in English. -->

## What changes

<!-- One item per change, with its reason. Link the issue ("Closes #123"), the prompt and the decisions (docs/decisions/, the owner's decisions). If it goes against a record in docs/decisions/, say why. -->

## How to test

<!-- Steps the reviewer can repeat: commands, a sample book, the website or EPUB built. -->

### Local evidence

<!-- The numbers: tests passed and skipped (and why), total coverage and coverage of the files changed, lint, actionlint, translations, AGENTS.md, tests seen failing before the fix, evals (case, model, votes, cost). Say here what only CI or a real book session can check. -->

## Checklist

- [ ] `pytest --cov -rs` passes, with coverage at the minimum in `pyproject.toml` or more, and no test skipped for a missing tool of `requirements-dev.txt`
- [ ] `audit.py`, `book.py`, `facts.py` and `common.py` still at 100% (`coverage report --include=...`, as in CI)
- [ ] `python tools/patch_coverage.py` passes: every new or changed line runs in a test
- [ ] `ruff check .`, `ruff format --check .` and `actionlint` pass; `python tools/translation.py check` and `python tools/instructions.py --check` report nothing
- [ ] A new rule in a script came with its test case (a line in `ERRORS` or `WARNINGS`), written first and seen failing
- [ ] A change to the skill's instructions (`SKILL.md`, `modes/`, `references/`) ran the eval of that part, with a cost cap, recorded in `evals/RESULTADOS.md`; or I said above why not
- [ ] A changed English page has its `.pt-BR.md` updated and stamped
- [ ] `CHANGELOG.md` updated under "Unreleased" ("Development" for prompts, CI and `CLAUDE.md`); while it has notes, the version ends in `-dev` in `common.py` and `SKILL.md`
- [ ] A change to `CLAUDE.md` came with `AGENTS.md` synced (`python tools/instructions.py --sync`)
- [ ] If `skills/syllabook/assets/library/` changed, I said above that `syllabook-library` needs `tools/sync_template.py` after the merge
- [ ] If it runs a prompt, its item is checked in the queue, the file is deleted and the links point to it in a commit; material no other prompt uses left too
- [ ] Nothing copied from third parties beyond short quotations with their source; no personal data, passwords or tokens
