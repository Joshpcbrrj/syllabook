# <img src="docs/img/syllabook-icon.svg" alt="" height="40"> Syllabook

**English** | [Português](README.pt-BR.md)

[![Kit tests](https://github.com/Joshpcbrrj/syllabook/actions/workflows/tests.yml/badge.svg)](https://github.com/Joshpcbrrj/syllabook/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/Joshpcbrrj/syllabook)](https://github.com/Joshpcbrrj/syllabook/releases/latest) [![Content: CC BY-SA 4.0](https://img.shields.io/badge/content-CC%20BY--SA%204.0-lightgrey)](LICENSE) [![Code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE-CODIGO)

![Syllabook: create your course on any topic. An open book whose pages show the course structure and the dynamic content structure](docs/img/syllabook-banner.jpg)

**Turn any topic or study material into a book you can actually learn from.**

![Syllabook's first message in Claude Code: it confirms the language and offers to create a book, improve a study material, translate a book, create the next book from one in the library, review and update one, publish one or continue one in progress](docs/img/syllabook-start.svg)

Syllabook is a Claude skill for self-learners. It writes course-books on any topic and improves the study materials you already have. Everything it produces is yours: Markdown in your GitHub repository, an EPUB for any e-reader, a searchable website and, if you want, a copy in Notion.

> 🧪 **Early version (0.x).** It works end to end, and it keeps improving in small releases until 1.0. The design decisions are in [`docs/decisions/`](docs/decisions/README.md); changes are in the [CHANGELOG](CHANGELOG.md).

## Install

- **Claude app (claude.ai, desktop):** download `syllabook.zip` from the [latest release](https://github.com/Joshpcbrrj/syllabook/releases/latest) and upload it in the Skills section of Claude's settings. Code execution must be on (**Settings → Capabilities**).
- **Claude Code:** `claude plugin marketplace add Joshpcbrrj/syllabook`, then `claude plugin install syllabook@syllabook`. To get each new version by itself, turn on auto-update once: run `/plugin`, open the **Marketplaces** tab, pick `syllabook` and turn **auto-update** on (it is off by default for marketplaces outside Anthropic's). Claude Code then checks for a new version a few minutes into each session and loads it the next time it starts.
- **On Windows, add WSL 2** ([installation guide](docs/integrations/wsl.md)): with Claude Code running inside Ubuntu, the skill tests every Linux command and code example and puts the real output in the book.

**Requirements:** code execution (Python 3.10 or later) and web search, which the skill uses to research and check every fact. It does not work through the Claude API without network access: there it can neither research nor install the small Python packages its scripts need.

To update or remove it, see the [FAQ](docs/faq.md#how-do-i-update-or-remove-syllabook).

👀 **See it working:** a [real library](https://github.com/Joshpcbrrj/biblioteca-syllabook) with eight books: three created from a topic (Docker Compose, the history of computing, English from zero), three improved from study notes (Docker, WSL, Git and GitHub) and two translations into English (the history of computing, and Machado de Assis's novel *A mão e a luva*). It has its [searchable website](https://joshpcbrrj.github.io/biblioteca-syllabook/) and the EPUBs, built by the same workflows every library gets.

### 🔌 Integrations

None is required, and each one has a step-by-step installation guide:

- **[GitHub](docs/integrations/github.md)**, Claude connector: keeps the books in your repository, saves progress and publishes.
- **[Notion](docs/integrations/notion.md)**, Claude connector: reads a material of yours to improve and creates a copy of the book for your notes.
- **[Google Drive](docs/integrations/google-drive.md)**, Claude connector: finds your documents and files to use as sources.
- **[Docling](docs/integrations/docling.md)**: converts PDF, DOCX, PPTX and other documents to text, keeping tables and structure.
- **[WSL 2](docs/integrations/wsl.md)**: a real Linux on Windows, so the skill tests the books' commands and code.

All of them, plus GitHub Pages (searchable website), are on the [integrations page](docs/integrations/README.md).

## What it does

- **Creates a book from a topic.** Tell it what you want to learn. It researches, shows a short assessment and a syllabus, and you adjust until you approve. Then it writes the whole book, from beginner to intermediate.
- **Improves your study material.** Notion, PDF, EPUB, DOCX, Google Drive, plain text or a link. It keeps the purpose of the original, fixes errors, fills gaps and rewrites it for study, review and research.
- **Translates a book** into another language, adapting examples and terms to the new readers.
- **Writes the next book** of a track: it starts where an earlier book of your library ended (Git → GitHub Actions), without reteaching it, and links the two.
- **Reviews a finished book:** it checks it with today's rules, what changed in the tool or the facts, and the errors readers reported, then fixes only what you approve and records a new edition.
- **Works across fields:** programming and math, languages, practical skills (music, electronics...) and general knowledge (such as the history of computing).
- **Tests what it teaches:** it runs every command and piece of code and shows the real output. Images are diagrams drawn from the content, simple illustrations for analogies, photos with a free license and screenshots of the real application.
- **Speaks your language:** it detects or asks the language of the conversation and of the book.

Every book includes a map with links, a placement test, exercises with commented answers, spaced reviews, a final mock exam and a glossary.

❓ **Questions** about plans, cost, privacy or languages? See the [FAQ](docs/faq.md).

## What's new

Every version and what changed in it, newest first, is in the **[CHANGELOG](CHANGELOG.md)**. The files of each version are in the [releases](https://github.com/Joshpcbrrj/syllabook/releases).

**Next:** version 1.0. The road there is a queue of small, reviewable steps in [`prompts/`](prompts/README.md) (in Portuguese): fixes found in the translations, a review of the real library, stricter CI, final behavior evals, a demo video and the documentation.

## How it is built and tested

- **Script tests:** every rule of every script has a test case, about 650 `pytest` tests with about 96% branch coverage, run by the CI on Windows and Linux with Python 3.10 and 3.12 ([how the tests work](docs/testing.md)).
- **Behavior evals:** [18 cases](evals/README.md) check what the skill does in a real conversation with Claude. They run on the maintainer's account, never in CI.
- **Real books:** each rule of the skill came from a failure seen in a pilot book; the [CHANGELOG](CHANGELOG.md) says which.
- **Decisions and rules:** why the project is the way it is, in [`docs/decisions/`](docs/decisions/README.md); the rules every change follows, in [`CLAUDE.md`](CLAUDE.md) (in Portuguese).

## Repository layout

| Folder | Contents |
| --- | --- |
| [`skills/syllabook/`](skills/syllabook/) | The skill: instructions, modes, references, scripts and the library skeleton |
| [`docs/`](docs/) | Documentation: how to use, integrations (GitHub, Notion, Google Drive, Docling, WSL 2), reference |
| [`install/`](install/) | Docling installers for Windows, macOS and Linux |
| [`evals/`](evals/README.md) | Behavior evals (`claude plugin eval`) |
| [`tests/`](docs/testing.md), [`tools/`](tools/) | Tests of the scripts ([how they work](docs/testing.md)) and the maintenance tools (translations, packaging, template sync) |
| [`prompts/`](prompts/README.md), [`CLAUDE.md`](CLAUDE.md) | How the project is developed: the queue of work, its execution contract and the planning round, and the rules every change follows (in Portuguese) |
| [`plano/`](plano/) | History of the November 2026 rebuild (in Portuguese); it leaves git before 1.0 |

**Your own library:** every user keeps their books in a repository of their own. Create yours from the [library template](https://github.com/Joshpcbrrj/syllabook-library) (**Use this template → Create a new repository**, public), or start with an empty repository and let Syllabook set it up on the first book. This repository holds the skill and its development files, not books.

## Support Syllabook

Syllabook is free and open. If it helps you learn, you can support its development:

| Pix (random key) | Bitcoin (BlueWallet) | Other cryptocurrencies (HiddenSwap) |
| :---: | :---: | :---: |
| <a href="https://nubank.com.br/cobrar/1i7whc/6b00f69e-18fc-4ede-8251-9aa5ab30882a"><img src="docs/img/donate-pix.png" alt="Pix QR code" width="180"></a> | <img src="docs/img/donate-bitcoin.png" alt="Bitcoin QR code" width="180"> | <a href="https://hiddenswap.com/pay/U5SUjiUR"><img src="docs/img/donate-hiddenswap.png" alt="HiddenSwap QR code" width="180"></a> |
| [Pay with Pix (Brazil)](https://nubank.com.br/cobrar/1i7whc/6b00f69e-18fc-4ede-8251-9aa5ab30882a) | `bc1qpavyz63u90f5y8mawj0lydn55hr3f9l9kum7mq` | [Pay with HiddenSwap](https://hiddenswap.com/pay/U5SUjiUR) |

## Contributing

Found an error or want to suggest a topic? Open an [issue](../../issues/new/choose). To contribute to the skill, see [CONTRIBUTING.md](CONTRIBUTING.md) and [how the tests work](docs/testing.md). This project follows a [Code of Conduct](CODE_OF_CONDUCT.md).

## License

- Content (books and documentation): [CC BY-SA 4.0](LICENSE).
- Code (skill and scripts): [MIT](LICENSE-CODIGO).
- Third parties: the diagram icons come from [Lucide](https://lucide.dev) (ISC license, [notice](skills/syllabook/assets/ICONS-LICENSE.txt)); the photos in each book keep their own free license, listed in the book's `img/CREDITS.md`.
