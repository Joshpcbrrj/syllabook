# 12. Development by prompts kept in the repository

**English** | [Português](0012-development-by-prompts.pt-BR.md)

**Status:** accepted · **Source:** `prompts/README.md`, owner's request of 2026-12-13

## Context

The rebuild of November 2026 was driven by one long plan (`plano/`, no longer in the repository) and by notes for resuming a conversation. Work for an AI agent needs the right context in each session, a verifiable goal, limits and a way to prove it is done; a plan that lives in chat history or in Notion loses that between sessions. The owner's other project, SkillHNotes (`Joshpcbrrj/projeto-palavras`), already works this way.

## Decision

The repository is the only source of planned work. `CLAUDE.md` holds the rules every change follows. Each piece of work is a prompt file in `prompts/`, small enough for one reviewable pull request, run in a fresh session (`Execute o prompt prompts/NN-name.md`), with a shared execution contract and a fixed template. A planning round (`prompts/planejamento/`: audit, owner's decisions, and a cycle after each prompt) keeps only the next prompts detailed. Notion keeps only the summary and the owner's checklist. These files are internal and written in Portuguese, like `plano/` was, so they have no English version (exception to decision 8).

## Consequences

Any session can resume the work from the files alone. Each prompt's pull request checks it in the queue, deletes its file and links to the file in the commit where it still existed; a test checks that the queue and the files agree. A report or a context file leaves in the pull request of the last prompt that uses it, after any rule still in force moves to its place. Until January 2027 the prompts that were run stayed in `prompts/feitos/`; fewer files means less for an agent to read, and git keeps them. The roadmap to 1.0 in `plano/V1.md` became prompts 01 to 08.
