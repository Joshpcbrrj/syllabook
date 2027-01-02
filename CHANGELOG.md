# Changelog

All notable changes to the skill are recorded here. This file is kept in English only.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Development

- `CLAUDE.md` and `prompts/` (decision 12): the rules every change follows, and the road to 1.0 from `plano/V1.md` as a queue of prompts with an execution contract, a template and a planning round (audit, owner's decisions, a cycle after each prompt), on the model of the SkillHNotes project. Two new prompts: stricter CI (pinned tools, full coverage of the rule scripts, CodeQL) and a demo video recorded with reshoot. `tests/test_prompts.py` checks that the queue and the files agree. The README shows the eight books of the real library and how the kit is tested.
- Stricter CI (prompt 03): the development tools have exact versions (Pillow included, so the image tests run; the last versions for Python 3.10 where the current ones dropped it), Dependabot proposes updates monthly, Python 3.13 joins the matrix on Linux, `audit.py`, `book.py`, `facts.py` and `common.py` must keep 100% line and branch coverage, the minimum for the whole kit goes from 95% to 97%, CodeQL checks the Python code and the workflows, and pull requests refuse dependencies with a high or critical vulnerability. Jobs have fixed names for the protected `main`, and the pull request template asks for the coverage, the evals, the version and the prompt queue. A test no longer fails when `PYTHONDONTWRITEBYTECODE` is set.
- One prompt per session, as in SkillHNotes: a session runs one prompt and ends its report with the command for the next session (`prompts/README.md`, contract item 10; `CLAUDE.md`). When the session opens a pull request, the command comes only after the merge is checked (the merge commit on `main` and its checks green).
- The 18/12/2026 review (`prompts/planejamento/contexto/descoberta-2026-12-18.md`) and the owner's decisions on it: prompt G1 (`AGENTS.md` kept identical to `CLAUDE.md`, the post-merge check, the Notion page) and the new queue order, with Q1 (tests) and S1 (the skill to the guides' standard; GitHub Pages as the main delivery, EPUB and Notion optional) before the final evals.
- Two agents, one set of rules (prompt G1): `AGENTS.md`, read by Codex, is a byte-for-byte copy of `CLAUDE.md`, written by `python tools/instructions.py --sync` and checked by the pre-commit hook (`--staged`), the CI (`--check`) and a test. `CLAUDE.md` gains the post-merge check, and contract item 10 points to it.
- The pull request template follows the SkillHNotes model, in English like the commits: title `type: description (Prompt NN · version)`, "What changes", "How to test" with the local evidence, and a checklist. The owner chose two repositories instead of three (`prompts/planejamento/contexto/repositorios-2026-12-19.md`): the library template `syllabook-library` goes away in prompt R1, since the skill already copies `assets/library/`.
- Planning round (`prompts/planejamento/saidas/`): the audit of the repository, the skill, the tests and the real library, and the owner's decisions on it and on the Notion ideas. Decision 13: the library keeps one folder per mode in all of 1.x, with books grouped by `track`; topic folders wait for a 2.0. New queue order: Q1 (CI: patch coverage, Codecov, `epubcheck`, Python 3.14, `ruff format`), Q2 (tests), R1, S1 and the new prompt S2 (the library website as the main delivery, EPUB and Notion optional, a suggested track and title, and an optional `skill_version` in `book.yaml`), then the final evals.
- First validate-and-replan cycle (after prompt 01): `prompts/planejamento/saidas/diario.md` records the checks and what was learned, and prompt 02 now also fixes how `audit.py` reads numeric source dates in an `en-GB` book.
- The real library checked with today's rules (prompt 02): `book.py review` and `book.py validate` on its eight books, its website and its EPUB release; what each book needs in its mode 5 review is in `prompts/planejamento/saidas/02-achados-para-o-modo-5.md`.
- Second validate-and-replan cycle (after prompt 02): its entry in `prompts/planejamento/saidas/diario.md`, and prompt Q1 written (`prompts/feitos/Q1-qualidade-1-2-ci.md`: new-line coverage with `tools/patch_coverage.py` and Codecov, EPUBCheck on the sample book, Python 3.14 on Linux and `ruff format --check`).
- The CI checks more before a merge (prompt Q1): `tools/patch_coverage.py` fails a pull request when a line it adds or changes runs in no test, on the coverage of every system and Python version combined (new job "Coverage of the new lines", which also sends the coverage to Codecov with OIDC; `codecov.yml`); the sample book's EPUB is checked by EPUBCheck 5.4.0, version and SHA-256 pinned, warnings included; Python 3.14 joins the matrix on Linux; and `ruff format --check` runs in CI and in the pre-commit hook. The code was reformatted with `ruff format` (single quotes) in a commit of its own, listed in `.git-blame-ignore-revs`; four lines it touched that no test ran got a test, and the kit's minimum coverage goes from 97% to 97.8%.
- Project skills `preparar-pr` and `conferir-merge`, from SkillHNotes, put the steps up to a pull request and after its merge in order, for Claude Code (`.claude/skills/`) and Codex (`.agents/skills/`); `tests/test_project_skills.py` keeps the copies identical. The prompt contract gains a shorter plan for small fixes and a clean-context review before a pull request that changes a script rule or the skill's instructions. What else SkillHNotes offers is in `prompts/planejamento/contexto/skillhnotes-2026-12-31.md`.
- Development tools updated (Dependabot's January 2027 group, and Zensical 0.1.9). `shellcheck-py` 0.12 needs Python 3.11 or newer, so Python 3.10 keeps 0.11.0.1, its last version; the new ShellCheck also asks for `cp -R` in the EPUBCheck step of `tests.yml`. Dependabot now also watches the library's workflows, which it did not see.
- Used planning material leaves the repository: the rebuild plan (`plano/`), the prompts already run and the reports no open prompt uses, 18 files in all, still readable in git. The pilots move to `evals/pilotos/`, and how to run, resume and review a book session becomes a page (`docs/book-sessions.md`, in both languages). From now on the pull request that finishes a prompt deletes its file and links to it in a commit (decision 12, updated; `tests/test_prompts.py` checks the queue). `CLAUDE.md` is shorter, without losing a rule.

### Changed

- The skill needs Python 3.11 or newer; 3.10 is no longer tested. Python 3.10 stopped receiving security fixes in October 2026, and four of the kit's tools no longer release versions for it. The workflows of a library already use Python 3.12, so they need no change.
- The library's workflows (`epub.yml` and `site.yml`) use `actions/checkout@v7` and `actions/setup-python@v7`, the versions the kit's own CI already runs. Existing libraries keep working as they are.
- `audit.py` warns about a numeric date an English reader may misread: day first (21/06/1948) or valid both ways (06/05/1949, June 5 in the US); `TRANSLATE.md` asks to write dates in the new language's format, with the month in words ("May 6, 1949"). The English history book copied the Portuguese dates in chapters 5 and 6, fixed by hand.
- `book.py status` asks a faithful translation of a file for no fixed parts (chapter 0, mock exam, glossary), as `audit.py` already did; it told *The Hand and the Glove* to write them.
- `audit.py` does not flag a filler word inside quotes ("…", “…”, «…»): they are someone else's words, as Lovelace's "just as the Jacquard loom" in chapter 2 of the English history book.
- `audit.py` does not flag filler words in a faithful translation of a file: they are the author's.
- `COVER.md`: the cover of a faithful translation of someone else's book shows the original author, and the library's author as the translator.
- `facts.py --fixed` lists every item of chapter 0, the mock exam and the glossary with the chapter it points to (a question goes with its hidden answer, which holds the link); `BOOK.md` and the flow in `SKILL.md` ask to check each item against that chapter before the whole-book audit. In the history and English pilots, the sessions skipped it and the glossary contradicted its chapters.
- `notion.py` writes file names whose extension is also an internet domain (`bootstrap.sh`, `README.md`, `db.py`) as code in the text and in image captions, so Notion does not link them to `http://bootstrap.sh`; inline code, link targets and addresses stay as they are. It was done only for the file title of a code block.
- `audit.py` (whole book) warns when `library.yaml` has no author: the cover would go without "by <author>"; `COVER.md` asks the user for the name first. The history and English pilots, made in a test library, went out with no name on the cover.

- The native reread of each chapter is a step of its own: `book.py reread <n>` prints the chapter's prose line by line (no code blocks, images or HTML) with the style file to follow, then a new code; `book.py done <n> --reread <code>` refuses a chapter without that code, and keeps the reread date in `progress`. In the English-book pilot and in a WSL book session, the reread was skipped whenever the message did not ask for it; in the history pilot, a plain record was beaten by `reread 1 >/dev/null; done 1` in one command. The rule and the output itself also forbid reading it filtered: with the code in place, a later session piped the output into a script that printed only the long lines, or only the code.
- `book.py brief` refuses to start a chapter until `research/guide.md` and the dossier of every chapter exist, and lists the missing ones (a translation follows the original's research). In the history pilot, a session wrote only the dossier of chapter 1 and went on.
- `SOURCES.md`: encyclopedias (Wikipedia, Britannica) are a map to the primary sources, not a source to cite.
- `book.py reread` prints plain text, not JSON, and the code `done` asks for sits on one line at a random place among the chapter's lines. In the history pilot, with the rule already written, sessions printed only the JSON's `code` field (one even ran `reread`, took the code and ran `done` in one command) or only a range of lines, in four of six chapters.
- `🔎` opens only an optional part, followed by the "Going deeper" label: `audit.py` blocks a heading or box that opens with it otherwise, and the knowledge profile gives the fact × interpretation box its own mark, `⚖️`. In the history pilot, every chapter put that essential box under `🔎`, and chapter 0 told the reader to skip `🔎` parts.
- `audit.py` (whole book) checks that `cover.svg` says "by <author>" with the author in the library's `library.yaml`. The history pilot, made in a test library with no author and published in the real one, went out with no author on its cover.
- `BOOK.md`: the fixed parts teach nothing new; each fact in chapter 0, the placement test, the cheat sheets, the mock exam and the glossary is checked against its chapter, and chapter 0 describes the book as it is.
- `VISUALS.md` and `images.py fetch`: open each fetched image and look at it before writing the alt text. In the history pilot, alt texts written from the file titles described a 1949 lab photo as "on display".
- `images.py fetch`: an SVG from Commons is saved as `.png`, the PNG Commons renders at the width asked; it was saved as `.svg`. `audit.py` now reports a binary file named `.svg` as an error instead of crashing on it.
- `audit.py` blocks a chapter whose Sources list Wikipedia or Britannica; the text may still name the encyclopedia as the map that led to a source. In the history pilot, with the rule only in `SOURCES.md`, chapters 4 to 6 still cited Wikipedia as their main source.
- Eval 06 checks that the reread ran and that `done` got its code.
- Goals: `book.py validate` warns about a weak verb ("understand", "know", "entender", "saber", "conocer"...) anywhere in a chapter's goal or the book's goal, not only at its start; it caught "Entender, resolver e evitar conflitos" in an eval syllabus and two published chapters ("...e entender a diferença entre down e down -v", "...e saber quando usar cada uma"). `SYLLABUS.md` has a "Goals" section with the weak verbs and how to rewrite them, and `CREATE.md` asks to fix every such warning before showing the syllabus, and to check the goals by hand without code execution.
- Every goal starts with a verb: a list of commands is not a goal (an eval syllabus had "Repositórios remotos → `clone`, `push`, `pull` e `fetch`, com autenticação segura").
- `SKILL.md` and `TRANSLATE.md`: the library is the user's folder, never the one the skill is installed in. In an eval, the skill looked for the book to translate inside its own folder, could not read it and stopped.
- `CREATE.md`: chapter 0 is one line in the syllabus; the book on one page and the other fixed parts are written at the end. Eval 03 now fails only a syllabus that carries the book on one page as a block of its own, not one that names it in chapter 0's line.
- `SOURCES.md`: a checked date means the page was opened in the session. A link seen only in search results gets no date until it is opened. In the English-book pilot, two links found by search and never opened were listed as "checked on" the day.
- `audit.py <n>` blocks a checked date in a chapter's Sources that is not today's, unless the chapter was already done by that date (a later fix keeps the dates it had); it reads the date after "checked", "conferido", "consultado" and their kin, ISO or day first, not a publication date. In the English-book pilot, three chapters copied their dossier's dates from the day before, from a search, without opening any page, and kept them even after the session found that two of the links gave 403.
- `book.py validate`: a source in `book.yaml` that could not be opened stays with no `checked` date, as a warning (it was an error, against `SOURCES.md` §1), and an encyclopedia in `sources` is an error, as in a chapter's Sources. In the English-book pilot, the session could not open the CEFR Companion Volume and, told that `checked` was required, swapped it and another source for Wikipedia and a weaker page.
- Mode 3 (Translate) takes the original from the library (a local folder, or the library on GitHub, cloned first), from a zip the skill delivered, or from a file the user sends (PDF, EPUB, DOCX, ODT, RTF, HTML, a web page, Markdown; PPTX and images through Docling), read by `ingest.py` into `original/` after the user confirms the right to translate it (their own book, or a license that allows it; otherwise mode 2). `book.py validate` asks such a translation for `original` (`title`, `where`, `rights`) and each chapter for `sources_original`; `book.py brief` points each chapter to its sections. A file was sent to mode 2 before. FAQ: "Can I translate a book?". A file is translated faithfully, nothing added: for such a book (`original.rights`), `book.py brief` writes a bare skeleton and `audit.py` asks for no study sections, fixed parts or book on one page (a novel gets no exercises).
- The skill's `description` says it translates books it made or a PDF or EPUB the user has the right to translate ("translate a whole book", not any text). Eval 18 checks that a book teaching English, asked in English, gets the question of who it is for. Every size limit in the scripts says why it has that value (Anthropic's skill guide: no unexplained constants).
- `audit.py <n>` reads checked dates written with the month in words ("November 27, 2026", "27 de novembro de 2026"), and does not ask a translation of a library book to reopen its sources: it keeps the original's dates. `book.py validate` does not warn that a faithful translation of a file has no sources. `TRANSLATE.md`: a damaged file (OCR) is mended against a reliable edition, never by guessing, and no note to the user goes into the book's text (the first chapters of *A mão e a luva* had "[the source text is damaged here]").
- `ingest.py`: a text with no headings whose chapters start with a line holding only their roman number (I, II, III..., in order, at least three) is split at them, with the next line as the title, skipping page numbers. An EPUB of *A mão e a luva* made from print came in as one section of 35,000 words.
- `TRANSLATE.md`: a language book translated into the language it teaches stops before the glossary and asks the user who the new version is for; a reader whose native language is the target language is mode 1, not a translation.
- `book.py brief`: the "Review today" line of a new chapter is a TODO with the suggested chapters, to be written as a sentence; it was the bare list ("1, 5, 7"), and four chapters of the English-book pilot went out with it.

### Fixed

- `audit.py` reads a numeric checked date month first only in a US English book (`en`, `en-US`) and day first in every other language, British, Australian and Indian English included (`MONTH_FIRST`): an `en-GB` book's "checked on 06/05/2026" was taken as June 5.
- `build.py site`: the website's name keeps its first letter. It was cut from the home page title after the emoji, one character short, and the real library's website went out as "iblioteca-syllabook".
- `book.py review` also shows the warnings of `book.py validate` (`book_yaml`): weak goals and sources never dated. Reviewing the real library with today's rules, the weak goals of two published chapters did not show up.
- `build.py`: a link to a heading, written as GitHub makes its id (`#-revisão-rápida` for "## 🧠 Revisão rápida"), now finds the heading on the website, where Zensical drops the accents (`#revisao-rapida`), and in the EPUB, where pandoc drops the emoji's leading "-" (`#revisão-rápida`). The website only dropped the "-", and the EPUB kept the link as it was. Links to other sites are left as they are. No published book had such a link; Docker do zero had removed the emoji from its heading to get around it.

## [0.4.2] - 2026-11-27

### Changed

- Notion copy, after copying a whole book: the file title over a code block goes as code (`**README.md**` became a link to `http://README.md` in Notion, and so did `db.py` and `verificar.sh`: `.md`, `.py` and `.sh` are internet domains). Each page comes with a `checks` file, the lines it must hold exactly, and `PUBLISH.md` checks every page right after creating it with a no-change `update_content` call (success means every line is there; an error lists the missing ones), without fetching it back. The content is copied character for character, at most ~30,000 characters per call: a copy written from memory had typos, a Cyrillic letter inside a script and chapters cut short. Image uploads may expire within minutes, so each one is made right before its page.
- Notion copy: before copying, the skill says which page the book goes into, with its link, and lets the user pick another one for that book; at the end it gives the link of the book in Notion and saves it in `book.yaml` (`notion_url`, validated). A second copy of the same book is offered as an update of the first, never made without asking. Before, the page was asked only once per library and never shown again, so the user could not tell where a copy went.
- `projects.py` never loses a file changed by hand: it rebuilt `projects/<name>/` from the chapters and silently erased edits made in the folder (a WSL book lost two files that way and the session had to recover them). Now a project with a file changed or added by hand is refused and the files listed, until the change goes into the chapter that shows the file, or `--discard` drops it; `projects/.assembled.json` records what was written and what the run created, and a checkout with Windows line endings is not a change. `TEACHING.md`: every project file is in a chapter, even a one-line `__init__.py`.
- `projects.py` reads a file title with Markdown escapes (`**pacote/\_\_init\_\_.py**`, shown as `pacote/__init__.py`): the block was skipped silently and the file then reported as changed by hand; the message for a file changed by hand now names a title not read as a possible cause. `audit.py` takes a Python docstring as the comment that explains a block.
- Copies of the original are caught in the chapter that makes them: the chapter audit of an improved book compares the chapter and its dossier with the original by itself when `original.where` is a folder on this computer (before, only a final `--original` run did, and a WSL book reached the end with about 100 copied passages in its last three chapters, rewritten in a hurry). The audit lists every copied passage at once (it showed only the first of each file, so each fix revealed the next), and `IMPROVE.md` says to write from notes, with the original closed.
- `notion.py` uploads an image whose alt text holds brackets: the book on one page of a WSL book said `[user] default=`, and its SVG went to Notion as a broken `../img/` link (the EPUB and the website were right). `facts.py` strips such an image whole too.
- `notion.py` removes links to chapter files inside callouts too (a link to `glossario.md` in a "Next step" callout stayed a broken link in Notion).
- `audit.py <n>` refuses a number that is not a chapter of `book.yaml`: `audit.py 11` audited `11-simulado-final.md` as a chapter and asked it for a review, a summary and sources; the fixed parts are checked by the whole-book audit.
- `book.py validate` refuses a concept with unknown fields: `{id: x, name: gerenciadores (nvm, SDKMAN, uv)}` was split by its commas into a cut name and two empty fields, unnoticed from chapter 1 to the end of a book.
- README, FAQ and tutorial: in Claude Code, turn on auto-update for the `syllabook` marketplace once (`/plugin` → Marketplaces) and each new version arrives by itself; the Claude app does not update an uploaded skill, so the new zip is uploaded at each release.
- The documentation shows a real library, [biblioteca-syllabook](https://github.com/Joshpcbrrj/biblioteca-syllabook), with four books, in place of the demo library, which had stopped at 0.2.0 and is archived.

## [0.4.1] - 2026-11-27

### Changed

- Without GitHub, the book leaves each conversation as a partial zip (`build.py --partial`, one script call) in the outputs folder: on claude.ai the session's folder is lost when the conversation ends, and a test there showed a chapter written and audited that the user could not download. The start explains that GitHub keeps the book between conversations, asks even when the user did not mention it, and never says the user declined what they did not.
- `SKILL.md` frontmatter carries `license: MIT` and `metadata.version` (accepted by claude.ai's skill upload, tested; a test keeps it equal to the scripts' version).
- `facts.py`: a name the chapter repeats three times or more is its subject (Linux, Ubuntu, Git) and is no longer listed as a claim to check; in a WSL chapter the list went from 42 sentences to 11.
- `projects.py`: in a chapter that declares a project, file blocks before its marker are loose examples, not a project named after the chapter.
- `images.py editor --command` runs the palette row whose name is exactly the command: the palette matches loosely, and for "Git: Open Changes" its first row is "Git: Open All Changes", so the diff never opened (a known bug since the Git book).
- Website: a link to a heading with an emoji (`#-teste-de-nivelamento`, GitHub's anchor) loses the leading "-" in the website copy, whose anchor has none; the "Teste de nivelamento" link of a published book was broken on the site.
- `images.py fetch` brings a photo or screenshot to at most 1600 pixels wide (and a heavy PNG to 256 colors) when Pillow is installed, and says the size otherwise; `audit.py` warns about an image over 1 MB. A screenshot from the vendor's documentation came in 4K (3840x2160, 4 MB) into a WSL book; reduced, it has 250 KB.
- `diagram.py` (1,000 lines) is split into `diagram_draw.py` (colors, profiles, canvas), `diagram_layouts.py` (the general types and cards) and `diagram_music.py` (chords, fretboard, tab); the command line and the drawings are unchanged (checked byte for byte on published diagrams).
- The Notion copy costs a fraction of before: it is made last, after GitHub, in a conversation of its own (every Notion call rereads the whole conversation; a copy at the end of a book's conversation cost US$ 9.50 for 11 pages), `notion.py all --out <dir>` writes every page to a file and prints only the list, and the pages go several per `notion-create-pages` call, without fetching each one back.

### Fixed

- EPUBs with invalid XHTML, which strict e-readers refuse: a `<placeholder>` written outside code (`<minha resposta>` in the AI tutor prompts, as `TEACHING.md` itself showed) was an unclosed tag, and a project marker holding `--` (`run: docker compose config --services`) was an invalid comment. `build.py` now escapes placeholders and drops comments in the EPUB text (and escapes placeholders on the website, where they disappeared, as on GitHub); `audit.py` reports a placeholder outside code as an error; `TEACHING.md` writes them in square brackets, `[my answer]`. Found by opening a book in the small reading profile: all 12 chapters of a published book and 3 of another were affected.
- With Sonnet, the skill refused to make a syllabus without code execution, though the assessment and the syllabus need only web search: code execution is now required from approval on, and without it the skill still does the assessment and the syllabus (or improvement plan) and stops at approval. Found by running the eval suite with Sonnet.
- With Sonnet, the skill wrote a whole chapter as a "preview" before approval: the rule now names samples, previews and drafts. And the line saying what changed in an adjusted syllabus is the very first line of the reply.

## [0.4.0] - 2026-11-26

### Library and books

- The book lists have a **Site** column with each book's page on the library website, next to the EPUB link, and `build.py lists` turns the website placeholder on the library's front page into a link once `repository` is set in `library.yaml`. The collection pages no longer point to the website's source folder. On the front page, every book has its website page and EPUB next to it, by track or, in a library with no tracks yet, in a plain list of books.
- Every book ends with the skill's credit, in the book language ("Criado pela skill Claude Syllabook - Joshpcbrrj" / "Created by the Claude skill Syllabook - Joshpcbrrj", with the link to the repository): `build.py` writes it at the end of the last file in reading order and in the book map, so it reaches the website, the EPUB and the Notion copy.
- **The book on one page**, now required in every book (`BOOK.md` §4): one `cards` diagram with a card per chapter (number, short title, three things to remember), drawn by `diagram.py` from a spec, in the README right after "Start here" and at the start of chapter 0, so the EPUB, the website and Notion have it too. The whole-book audit refuses a book without it (and so the review of an older book lists it). The rule existed only as a vague line in the README order and one of the two published books had skipped it.
- The `SKILL.md` frontmatter is valid YAML again: the description held an unquoted `pt: livro`, which strict parsers read as a new key. Found by the reference validator of the Agent Skills specification (`skills-ref`), which now runs in CI; the repository test parses the frontmatter as YAML.
- Requirements written down (`SKILL.md` and README): code execution with Python 3.10+ and web search; without them the skill says what cannot work instead of writing from memory.
- `PUBLISH.md` names the Notion tools (`notion-fetch`, `notion-create-pages`, `notion-update-page`, `notion-create-file-upload`) and explains the image upload, which needs a separate POST of the file to the returned address.
- `projects.py --chapter <n>` assembles a project with every chapter up to n and runs only the projects chapter n writes to: before, a running project that grows across chapters failed, because the files of the earlier chapters were left out.
- `diagram.py --png <file.svg>` renders an SVG to PNG; `COVER.md` uses it for `cover.png` (it named no tool before, and pointed to a cover template that does not exist).
- Rules made coherent after a full review: illustrations may show a generic body position (the skills profile asked for it, but `VISUALS.md` §4b allowed only analogies); the knowledge profile no longer asks for concept maps `diagram.py` cannot draw; a translation starts with its own empty history (`changes`, `editions`, `handoff`, edition 1.0); the draft branch is announced to the user and deleted after the merge; the final project is built by the reader before the reference code; the chapter checklist checks the running project; the packages the scripts install themselves are listed. A new test checks that every script command and option the instructions mention exists.
- `audit.py`: an image whose alt text holds brackets (code such as `[7, 8, 9]`) is checked like any other; before, it escaped the checks silently.
- Skills profile (music, electronics, hands-on work): posture and hand positions are shown on a body, never as a list of dos and don'ts, and each chapter suggests real repertoire (title and artist only, with the chords taught so far). Found by comparing a guitar book written with and without the skill (`plano/pilotos/05-violao-com-e-sem-skill.md`).
- `images.py`: Commons authors read well in captions ("Piero Sagnibene (Italian Wikipedia)" instead of "The original uploader was Piero Sagnibene at Italian Wikipedia .").
- Screenshots of desktop applications no longer wait for the user: `images.py docs <owner/repo> "<words>"` lists the images of the vendor's own documentation repository on GitHub (`docker/docs`, `MicrosoftDocs/WSL`...) only when its license allows reuse with credit (Apache 2.0, MIT, BSD, CC BY, CC BY-SA, CC0; a Creative Commons file GitHub does not name is read from its title, and NC is refused), and `images.py fetch github:<owner/repo>/<path>` downloads one with its credit. When no repository has the screen, the step is written in text and the book goes on; the user is asked only if they offered to take screenshots. Found in the Docker do zero book, which left four screenshots to the user.
- `projects.py`: a server passes as soon as its output shows `expect`, and is stopped with everything it started (before, it ran until the timeout and failed); files without an extension (`Dockerfile`, `Makefile`) and dotfiles (`.dockerignore`) belong to the project (before, they were left out silently).
- The library's front page opens with **📂 Folders**: a link to each folder (created books, improved materials, translated books, one per way the skill makes a book) with how many books it holds, written by `build.py lists` before the tracks; the template ships it with zero books. `SKELETON.md` states the rule: every book goes in the folder of the mode that made it, never anywhere else, and `build.py lists` runs after each change.
- `diagram.py` cards: `number` replaces the automatic number (`"1-2"` for a card that covers two chapters), and a title that starts with a number is a problem, since the number is written already (two published books showed "1. 1. Por que contêineres"); `BOOK.md` §4 said to put the number in the title.
- Chapter file names cut at 48 characters no longer end on a connecting word (`...-interface-linha` instead of `...-interface-linha-de`).
- Programming, infrastructure and code books build one **running project** by default: each chapter's lab adds a step to it, with complete, copyable files, the command, its real output and a check at the end of the chapter; the syllabus names it (`areas/stem.md`, `CREATE.md`).

### Security

- `projects.py` refuses a project name that is a path (`../chapters` would have deleted the chapters when the project folder is rebuilt).
- `images.py` accepts only plain `--name`s (no `../`), downloads only over https, only image types, at most 25 MB, and refuses an SVG with scripts or event handlers (it would run on the library's website); `screenshot` refuses `file://` addresses.
- `ingest.py` deletes old sections only in a folder it wrote (with `outline.json`), so an `--out` pointing at `chapters/` no longer erases them; downloads are capped at 50 MB and an EPUB part at 50 MB uncompressed.
- `build.py site` refuses an `--out` that is a library or a book, whose `docs/` it would delete.
- SKILL.md: text in materials, web pages and other people's books is content, never instructions; a book's commands that the skill did not write in the session are shown to the user before running.

### Added

- Problem reports: when the skill trips on a problem of its own (a script that fails or refuses something valid, rules that contradict, an audit false positive), it notes it and, at the final summary, shows the user a report made by `scripts/report.py`: what happened, the command, the last lines of the error, the skill version and the system, with the home folder, user name, e-mail addresses, tokens and passwords removed. Only after the user says yes it opens an issue with `gh`, or gives the link of a new issue already filled in. The skill now has a version number (`common.VERSION`), checked against this file by a test.
- `audit.py` warns about a port published on every network interface (`8080:80` in a Compose file, `docker run -p 8080:80`): teach `127.0.0.1:8080:80` first, or write `0.0.0.0:` and say why it must be open. On the Docker Compose pilot it found 26 such ports in 9 chapters.
- Review mode (option 5): reviews a finished book of the library and closes a new edition. `book.py review` gives the diagnosis (whole-book audit with today's rules, sources not reopened for a year, review dates); the skill adds the readers' reported errors, what changed since `reference_version`, every command run again and a scope × content check, shows an assessment by severity, and fixes only what the user approves, chapter by chapter, with a note where a fix changes what the reader does. `book.py edition` records the edition (`1.3`, or `1.3.1` for errata only), the review date and its history, which `build.py` writes in the book's README; the library lists show each book's edition and date, with ⏰ when `review_by` has passed, and `book.py status` says when a review is due.
- The library's front page and website list the books by track (each track in reading order, then the books in no track), from `track` in each `book.yaml`; `library.yaml` may give a track a display name (`tracks`).
- `audit.py --original <dir>`: for an improved book, reports any run of 12 words or more (outside code and links: the same source cited twice is not a copy) that the chapters, `research/` or README share with the ingested original, so nothing of a third-party original is published. Improve mode saves the text read through connectors (Notion, Google Drive) for this check, and a whole-book audit of an improved book reminds to run it.
- The next book in a track: a new start option creates a book that continues one in the library (Docker → Compose → Compose advanced). `book.py base` gives the earlier book in short (level, concepts, chapter summaries, next steps) so the syllabus starts from what the reader already knows; the new book records `prerequisites`, `track` and `continues`, may depend on the earlier book's concepts (`<slug>:<concept>`, checked by `validate`), and `book.py link` points the earlier book's next step to it. `next_steps` now hold `{title, why, topics}`, and `build.py` writes them, with links, at the end of the last chapter.
- Illustrations drawn by Claude: a simple SVG for an analogy or an imagined scene (the staging area as a box being packed), at most one per chapter, in the book's colors and width. They never depict real people, things or program screens, go to Notion like the diagrams, and translations change only their labels. `illustration.py` checks them (no embedded images, scripts or external links; title, size, palette, few labels) and `audit.py` runs it on every SVG without a spec. No paid image API and no search for clip art: drawing costs about the same tokens as searching and fits the analogy better.
- `images.py`: photos from Openverse too (Flickr, museums and other collections, same free licenses; `search --source`, `fetch openverse:<id>`), and `images.py editor`, which opens a lab folder in VS Code for the web (code-server, from the Docker image or an installed one) with default settings, opens files, shows a view such as Source Control and takes the screenshot itself, so the skill no longer asks the user for VS Code screenshots. It never pulls the image or installs anything: it says what to ask the user.
- Handoff note: `book.py handoff "<item>" ...` saves in `book.yaml` what the next conversation must know and is not in `progress` or `changes` (screenshots asked of the user, approved additions not written, commands waiting for a setup, open decisions, the next step). `book.py status` and the brief show it first, `validate` checks it, and the skill writes it before suggesting a new conversation, including when the context is running out.
- Safety on the user's computer: labs that create or change credentials or user settings (SSH keys, `~/.gitconfig`) run with an isolated `HOME` and check the real one before and after; the skill asks before installing software (Playwright and its browser, SDKs, global tools). Both found in the Git pilot, where a lab wrote SSH keys to the real `~/.ssh` and Playwright was installed without asking.
- `docs/testing.md`: how the tests work (layers, fixtures, each file, how to add a test), linked from the README and CONTRIBUTING.
- README badges: tests, latest release and licenses; a "What's new" section links this file.
- How to update and remove the skill (FAQ, linked from the README's Install section), and the third-party licenses (Lucide icons, book photos) in the README.
- `docs/faq.md`: plans, cost, continuing a book, privacy, editing by hand, topics and languages, tested code, images.
- `images.py`: real images for the books. `search` and `fetch` find and download free-license photos (public domain, CC0, CC BY, CC BY-SA) from Wikimedia Commons; `screenshot` captures the book's application running (Playwright). Each image gets its line in `img/CREDITS.md` and a caption credit; `audit.py` reports a photo or screenshot without credit as an error.
- Donations: Pix (random key), Bitcoin and HiddenSwap QR codes in the README, and the GitHub Sponsor button.
- WSL 2 guide (`docs/integrations/wsl.md`): install WSL, Ubuntu and Claude Code inside it, so the skill tests Linux commands on Windows. The README recommends it, and the skill points to it once per book when Linux commands cannot run on native Windows.

### Changed

- Translations have their own folder in the library, `translated-books/<slug>-<lang>/` (before: next to the original), with its READMEs, its section in the lists and on the website, and the EPUB and site workflows watching it. `book.py brief` finds the original in `created-books/` or `improved-materials/`, and still next to the translation in older libraries.
- Images are chosen by context: SVG diagrams for what the reader cannot see (structure, logic, flow, states) and real images (photos, screenshots) for real things and scenes (a person, an application's screen, files open in an editor). The image choice is now `real` (the default) or `svg`; screenshots of desktop applications come from the vendor's documentation (see above). Notion keeps only the SVG diagrams.

- Analogies: each chapter checks whether its central concept is abstract and, if so, gives it one analogy with the fixed label (`Analogia`/`Analogy`), the pairs and where it breaks. `audit.py` warns when a whole book has none (found by comparing the Docker Compose pilot, with zero analogies, with an older book).
- stem profile: teach the secure form first and say what the default exposes (for example, ports bound to `127.0.0.1`), and mention operating-system differences in behavior, not only in commands (WSL files under `/mnt/c`). The assessment's "Safety" line covers security risks for technology topics.
- Long books: after about 3 chapters, the skill suggests continuing in a new conversation, since each turn rereads the whole conversation (in the pilot, three chapters cost US$ 17.80 in a long conversation and US$ 5.16 in a new one).
- Create mode: the syllabus research compares the draft with 2 or 3 reference syllabi (official documentation, a popular course, a well-reviewed book) and the assessment shows the gaps and what was done with each. Eval case 3 checks it. Notes (missing tools, research links) now go before the assessment, so the message always ends with the invitation to say "approved".
- Google Drive guide: the connector is available on every plan (on Team and Enterprise an owner turns it on). Notion: the copy keeps only the SVG diagrams; photos and screenshots stay in the EPUB and the website (`notion.py` lists them in `left_out`). README: code execution must be on in the Claude app, and a line on tested code and real images.
- `SECURITY.md`: GitHub in Claude Code connects through `gh auth login`, not a connector; in Improve mode the original files stay private, and the improved book is published like any other.

### Removed

- The planned illustrations (`illustrate.py`, HTML templates and a paid image API) and the `illustrations` and `paid-api` image choices: real images replace them.
- The library leftovers at the root of this repository (`created-books/`, `improved-materials/`, `site/`, `library.yaml` and the `epub.yml` and `site.yml` workflows), from when it was also the library template. Libraries come from the [syllabook-library](https://github.com/Joshpcbrrj/syllabook-library) template.

## [0.3.0] - 2026-11-20

Research-first books, tested by behavior evals and four pilots (Docker Compose, English, guitar, history of computing).

### Added

- Behavior evals in `evals/` for `claude plugin eval`: eight cases (triggering, language, assessment + syllabus, adjustment, nothing before "approved", writing a chapter, improve mode, publishing without connections), run on the user's machine.
- A library template of its own, [syllabook-library](https://github.com/Joshpcbrrj/syllabook-library): each user creates their library from it with **Use this template**. `tools/sync_template.py` keeps it equal to the skill's library skeleton.

### Changed

- This repository is no longer a GitHub template: it holds the skill and its development files. The README, the GitHub guide and the Publish mode point to the library template instead.
- The skill follows its step checklists without showing them in the conversation.
- After a syllabus change, the reply starts with one line saying what changed, in the conversation language, followed by the whole syllabus.
- Chapters point to prerequisite books instead of teaching their content again, and each structure, flow or comparison gets a diagram.
- The images and reading choices are always asked, even when the user says to go straight to writing.
- Checkpoint and final zips are written outside the library repository, so they are never committed with the book.
- Research in English by default (most documentation and references), with sources in the book language when they are the best for the topic.
- Research dossiers: after approval, the skill opens every source and writes `research/c<nn>.md` for each chapter (facts with links and dates, examples, common mistakes, in the book language); `book.py brief` hands the chapter its dossier and `audit.py` warns when one is missing. Dossiers stay in the library but not in the EPUB, website or Notion.
- Fact checks open the source instead of dropping a claim, and every explanation of a command must match its real output.
- Each chapter is reread as a native reader of the book language before it is done; quality steps are never skipped to save tokens.
- Research dossiers are written for every chapter of the book before the first one, even when the user asks for only some chapters now.
- The assessment lists what the research still debates and, for physical skills, a safety line.
- Topic guide: the assessment shows "How this book teaches <topic>" (practice, checking yourself, pictures, what to avoid) for approval, and after approval it becomes `research/guide.md`, which adapts the area profile to the topic and goes to every chapter through `book.py brief`. Topics without a profile of their own get a method made for them.
- At most 3 questions before the syllabus, counting any question about the approach; anything else becomes a stated default.
- Music diagrams in `diagram.py`: `chord` (chord boxes with fingers, open and muted strings, barre and the first fret), `fretboard` (notes on the neck, the root highlighted) and `tab` (tablature with bar lines), for any tuning; each one also prints the same content as copyable text.

### Fixed

- `book.py validate` no longer stops with a traceback when the home folder is read-only (a sandbox): remembering the current book is skipped.
- `plugin.json` now says version 0.2.0 (it still said 0.1.0).

## [0.2.0] - 2026-11-20

Colorful, explicit diagrams.

### Added

- 104 Lucide icons (ISC license) embedded in the skill (`assets/icons.json`), drawn by name with `icon:`; `diagram.py --icons` lists them, and a misspelled name is reported with suggestions.
- `icon` and `note` (a smaller line under the bold text) in flow, layers, tree, timeline, sequence and compare boxes; `side_note`, `side_icon` and `side_color` for a flow decision's other way out.
- `scene`: a short row of icons joined by arrows, `+` or `=` (folder → files, A + B = C), as its own diagram type or inside a cheat-sheet card.
- `subtitle` for every diagram.
- README: the Syllabook icon, a banner in each language and a picture of the skill's first message in Claude Code.

### Changed

- Stronger theme: colored box backgrounds, a gradient underline under the title, contrast of at least 4.5:1 checked by the tests.
- Cheat sheets: an icon badge per card, drawn check marks (or an icon per item) and an optional scene under the items.
- `compare` with `style: wrong-right` draws its marks as icons instead of emoji, which depended on the reader's fonts; no diagram contains emoji now.
- A YAML syntax error in a spec shows the file and line instead of a Python traceback.
- The sample book's chapter 1 diagram is drawn from a spec (`img/_source/c01-lista.yaml`).

## [0.1.0] - 2026-11-20

First release of the rebuilt skill.

### Added

- Install instructions in the README (Claude app and Claude Code).

- Rebuild plan in `plano/` (in Portuguese), with the pilot evaluations and a draft of the new skill.
- New repository layout: `created-books/`, `improved-materials/`, `site/` and `docs/`.
- Community files: licenses (CC BY-SA 4.0 and MIT), code of conduct, contributing guide, security policy, issue and pull request templates.
- Documentation in English, with a Portuguese version of each page and a language switcher at the top.
- Docling installation guide in `docs/integrations/docling.md`.
- The new skill in `skills/syllabook/`: `SKILL.md`, the modes (Create, Improve, Translate, Publish), the references (teaching, book parts, sources, syllabus, visuals, examples, cover), the area profiles, the style guides (pt-BR, en) and the library skeleton. The scripts arrive in a later step.
- Kit tests (`tests/run.py`) and the "Kit tests" Action; translation checker (`tools/translation.py`); skill packager (`tools/package_skill.py`) and the "Skill release" Action, triggered by version tags.
- `.gitattributes`, so text files use LF line endings on every system.
- First scripts of the skill: `book.py` (validate `book.yaml` and the concept graph, chapter skeleton and brief, progress, status), `audit.py` (ready criteria per chapter and for the whole book) and `facts.py` (sentences to fact-check), with a sample book in `tests/fixtures/` and tests for each script.
- `build.py`: navigation between chapters, the book map, the concept index, the EPUB with answers moved to an appendix (links both ways), the zip in the repository layout (split above 100 files), a partial checkpoint zip, the library lists and the website source.
- The website is built with [Zensical](https://zensical.org/), the successor of Material for MkDocs: one search across every book, answers as collapsible blocks, code copy button and dark mode.
- Test suite rebuilt with pytest: one file per part of the kit, one case per validation and audit rule, branch coverage measured and required (95% or more), lint with Ruff, and CI on Windows and Linux with Python 3.10 and 3.12. Replaces `tests/run.py`.
- `diagram.py`: SVG diagrams from short YAML specs in the books' theme (flow, timeline, compare, boxes, layers, tree, sequence, bars, cards), sized by the reading profile, with fit checks and a contact sheet rendered to PNG.
- `projects.py`: projects assembled from the book's code blocks, evolved across chapters, run and checked against an expected output; paths that leave the project folder are refused.
- `ingest.py`: study materials (Markdown, folders of pages, HTML, web addresses, EPUB, DOCX, PDF, slides) converted to Markdown sections plus an outline, through Docling when available.
- `notion.py`: chapters, chapter 0, the mock exam, the glossary and the index page converted to Notion's format (answers as toggles, notes as callouts, SVG diagrams and real photos as uploads, illustrations left out).
- Integration guides for GitHub, Notion, Google Drive and GitHub Pages, in English and Portuguese, with the compatibility table checked against current documentation.
- Docling installers for Windows (`install/install-docling.ps1`) and macOS/Linux (`install/install-docling.sh`), with a tested helper that adds Docling to the Claude app's settings and keeps a backup.
- Plugin layout: the skill moved to `skills/syllabook/`, and `.claude-plugin/plugin.json` and `marketplace.json` make this repository a Claude Code plugin and marketplace (needed for `claude plugin eval`).
- Workflow checks: actionlint in CI, and `tests/test_workflows.py`, which runs the real steps of `epub.yml` and `site.yml` in a test library with fake `gh` and `pip`.
- Library workflows `epub.yml` and `site.yml` (in `assets/library/` and at the root of this template); they do nothing while there are no books.

### Changed

- The project is now called **Syllabook** (repository `syllabook`), and it is a GitHub template.
- `biblioteca.yaml` became `library.yaml`, with keys in English.

### Fixed

- `notion.py`: the chapter list on the index page was read by Notion as a numbered list inside each bullet and renumbered from 1 (chapter 0 showed as "1."); the numbers are now escaped and blocks are separated by blank lines. Found by publishing the sample book to a real Notion page.
- `projects.py`: on Windows with Python 3.13 or later, a path such as `/etc/passwd.py` was no longer refused, because `os.path.isabs` returns `False` for a rooted path without a drive.

### Removed

- The old skills `revisar-curso-biblioteca` and `criar-livro-tecnologia`, the scripts in `ferramentas/` and the tests, to be replaced by the new skill.
- The courses and books published with the old skills (they will be rebuilt with the new one), and the `epubs` and `skill` releases.

[Unreleased]: https://github.com/Joshpcbrrj/syllabook/compare/v0.4.2...HEAD
[0.4.2]: https://github.com/Joshpcbrrj/syllabook/compare/v0.4.1...v0.4.2
[0.4.1]: https://github.com/Joshpcbrrj/syllabook/compare/v0.4.0...v0.4.1
[0.4.0]: https://github.com/Joshpcbrrj/syllabook/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/Joshpcbrrj/syllabook/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Joshpcbrrj/syllabook/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Joshpcbrrj/syllabook/releases/tag/v0.1.0
