# Book sessions

**English** | [Português](book-sessions.pt-BR.md)

The tests and the evals do not show how the skill behaves over a whole book. A **book session** does: Claude writes a real book with the skill, and someone who develops the kit reviews what happened. Many rules of the skill came from these sessions. This page is for that person.

## Before a session

- One book at a time. While a session runs, do not change `skills/` in the same clone (use a git worktree) and do not run evals: they share the same usage limit.
- A defect of the skill found in a book is fixed, with a test, **before** the next session.
- Keep the books outside this repository: in your library or in a folder for trials.

## Run and resume

1. Write the message to a file inside the working folder first: `claude -p` does not read files outside it.
2. In the message, ask for the Syllabook skill of the plugin by name, and say what the session must not touch: other books, and the containers and ports of other projects.
3. Use Opus until the syllabus (or the glossary of a translation) is approved, then Sonnet for the chapters, about three per new session.
4. To continue, resume the session by its id, with the same model. In a new session, start from the book's own files: `python scripts/book.py status` and the `handoff` in `book.yaml`.
5. Write down the cost of each turn. It is how the cost of a whole book becomes known.

To check a page copied to Notion without downloading it, run the `checks` printed by `notion.py all`: each one is an update whose old text and new text are the same, and it fails when the text is not there.

## Review a session

1. Read the reply and its cost.
2. Check the rereads in the transcript: each `done` must use the code from a `reread` output that was read whole. A shortcut that was tried (`grep`, `cut`, a range of lines) and then redone properly is fine.
3. Check the order of the work: each source was opened before it got a date, and `facts.py`, `audit.py` and `done` ran in every chapter.
4. Read at least one whole chapter: the area profile was applied, the language sounds native, nothing is made up, images have credits, and dates follow the format of the language.
5. In the fixed parts, read all of chapter 0 and the glossary (alphabetical order included), and check the numbers of the mock exam against the chapters.

Claude Code saves the transcript as a `.jsonl` file in `~/.claude/projects/`, in a folder named after the working folder. The newest file is the last session.

What you find becomes a fix with a test, a case in [`evals/`](../evals/README.md) or a note for the next edition of the book. The first five trials are in [`evals/pilotos/`](../evals/pilotos/) (in Portuguese).
