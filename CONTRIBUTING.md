# Contributing

**English** | [Português](CONTRIBUTING.pt-BR.md)

Thank you for helping. This project is made for people who study on their own, and every fix makes the books better for the next reader.

## Contents

- [I found an error in a book](#i-found-an-error-in-a-book)
- [I want to suggest a topic](#i-want-to-suggest-a-topic)
- [I want to change the skill or the scripts](#i-want-to-change-the-skill-or-the-scripts)
- [Tests](#tests)
- [Translations](#translations)
- [Releases](#releases)
- [General rules](#general-rules)

## I found an error in a book

Open an issue with the **Report an error** form. Give the book, the chapter, the passage and what is wrong. If you know the fix, include it, with a source when it is a fact.

## I want to suggest a topic

Open an issue with the **Suggest a topic** form. Tell us what you want to learn and why.

## I want to change the skill or the scripts

1. Open an issue first, describing the change, so we can agree on the approach.
2. Fork the repository and create a branch with a short name (e.g. `fix-audit-tables`).
3. Follow the project style: the skill and code in English, short sentences, one term per concept.
4. Run the checks before sending (see [Tests](#tests)). The "Kit tests" Action runs the same on every pull request, on Windows and Linux, and also checks the sample book's EPUB with EPUBCheck.
5. Open the pull request and fill in the checklist that appears.

Design decisions are recorded in [`docs/decisions/`](docs/decisions/README.md), one short record each. If your change goes against one of them, explain why in the pull request.

## Tests

```bash
pip install -r requirements-dev.txt
ruff check .              # lint
ruff format --check .     # the code format (`ruff format .` fixes it)
git config core.hooksPath .githooks   # once per clone: lint, format, translations and AGENTS.md before each commit
git config blame.ignoreRevsFile .git-blame-ignore-revs   # once per clone: git blame skips the reformatting
pytest --cov              # all tests, with coverage (minimum in pyproject.toml; 100% in the rule scripts)
python tools/patch_coverage.py   # after pytest --cov: every line you added or changed runs in a test
pytest tests/test_build.py   # only one part
pytest -m "not slow"      # skip the tests that build a real EPUB or website
```

There is one test file per part of the kit. [How the tests work](docs/testing.md) explains each file, the shared fixtures, what the tests do not cover and how to add a test.

`ruff check .` also has a partner for the GitHub workflows: `actionlint .github/workflows/*.yml skills/syllabook/assets/library/.github/workflows/*.yml`. The real release and GitHub Pages deploy run in a real public library, [biblioteca-syllabook](https://github.com/Joshpcbrrj/biblioteca-syllabook).

**Behavior evals:** besides these tests, [`evals/`](evals/README.md) has cases for `claude plugin eval`, which check what the skill does in a real conversation. They run on your own Claude account, never in CI.

**Adding a rule to a script?** Add one test case for it: most files have a table of cases (`ERRORS`, `WARNINGS`) where a new rule is one more line. The sample book in `tests/fixtures/sample-book/` passes every check; tests copy it and break one thing at a time.

## Rules for the agents

`CLAUDE.md` holds the rules for the people and AI agents developing the kit. Claude Code reads it; Codex reads `AGENTS.md`, a byte-for-byte copy generated from it. Change only `CLAUDE.md`, then run `python tools/instructions.py --sync` and commit both files together. The pre-commit hook (`--staged`), the CI (`--check`) and a test refuse a commit where the two differ.

Two project skills put the steps around a pull request in order: `preparar-pr` (from a finished change to the pull request) and `conferir-merge` (the check after the merge). They live in `.claude/skills/` and, with the same text, in `.agents/skills/` for Codex; a test compares the copies. They are for developing the kit and do not ship with the Syllabook skill.

## Translations

The documentation is written in English, with a Portuguese version next to each page (`page.md` and `page.pt-BR.md`). When you change an English page, update the Portuguese one too, then run `python tools/translation.py stamp <page>.pt-BR.md` to record which English version it translates. If you cannot translate it, say so in the pull request: the tests will flag the page as outdated until someone does.

## Releases

1. Move the `[Unreleased]` notes in `CHANGELOG.md` to a new version, and set the same version in three places: `.claude-plugin/plugin.json`, `VERSION` in `skills/syllabook/scripts/common.py` and `metadata.version` in `skills/syllabook/SKILL.md`. Between releases, while `[Unreleased]` has notes, the last two end in `-dev` (for example `0.4.3-dev`); the tests check this.
2. Push to `main` and wait for the tests; then create an annotated tag and push it (`git tag -a vX.Y.Z -m vX.Y.Z && git push origin vX.Y.Z`). The "Skill release" Action creates the GitHub release and attaches `syllabook.zip`. Do not create the release by hand: the Action fails when the release already exists.
3. If `skills/syllabook/assets/library/` changed, update the [library template](https://github.com/Joshpcbrrj/syllabook-library): clone it, run `python tools/sync_template.py <clone>`, then commit and push the clone.

## General rules

- Follow the [Code of Conduct](CODE_OF_CONDUCT.md).
- Do not submit passages copied from books, courses or third-party documentation, beyond short quotations with their source.
- Do not submit personal data (yours or anyone else's) in issues, commits or files.
- By contributing, you agree that content is licensed under [CC BY-SA 4.0](LICENSE) and code under [MIT](LICENSE-CODIGO).
