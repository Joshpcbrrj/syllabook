# CLAUDE.md — Syllabook

Syllabook é uma skill do Claude (e um plugin do Claude Code) para quem estuda sozinho. Ela cria livros-curso sobre qualquer tema a partir de uma ementa aprovada, aprimora materiais de estudo, traduz livros e publica tudo como Markdown, EPUB, site com busca (GitHub Pages) e cópia no Notion. Este arquivo é para quem desenvolve o kit (pessoas e agentes), não para quem usa a skill. O Claude Code lê este arquivo e o Codex lê o `AGENTS.md`, cópia idêntica gerada dele: mudar só o `CLAUDE.md` e rodar `python tools/instructions.py --sync`. Documentação completa: `README.md`, `CONTRIBUTING.md`, `docs/` (com `docs/testing.md` e `docs/decisions/`), `evals/README.md` e `prompts/README.md`.

## Os três repositórios

| Repositório | O que guarda | Onde fica na máquina do dono |
| --- | --- | --- |
| `Joshpcbrrj/syllabook` (este) | a skill, os scripts, os testes, as avaliações, a documentação e os prompts | `D:\01 - DEV\Github\syllabook` |
| `Joshpcbrrj/biblioteca-syllabook` | a biblioteca real do dono: os livros, o site e a release `epubs` | `D:\01 - DEV\Github\biblioteca-syllabook` |
| `Joshpcbrrj/syllabook-library` | o modelo de biblioteca ("Use this template"), espelho de `skills/syllabook/assets/library/` | clonado só quando preciso (`tools/sync_template.py`) |

Este repositório nunca guarda livros (um teste confere). Os livros de teste e os pilotos ficam na biblioteca real.

## Princípios (registros em `docs/decisions/`)

- **O Markdown é a fonte da verdade** (1). EPUB, site e Notion são gerados dele.
- **Uma skill, quatro perfis de área** (2): exatas e programação, idiomas, habilidades práticas, conhecimento geral.
- **Um capítulo por vez, sem agentes** (3); **scripts fazem o trabalho mecânico** (4); **tudo o que o leitor reproduz fica em texto** (5); **todo comando roda de verdade** (6); **imagens sem geração** (7).
- **A skill é em inglês; a documentação, em inglês e português** (8). Os prompts, este arquivo e `plano/` são internos e ficam em português.
- **Relato de problema só com o "sim" do usuário** (10); **sem flashcards** (11); **desenvolvimento por prompts no repositório** (12); **a biblioteca mantém uma pasta por modo em toda a 1.x**, com os livros agrupados pela `track` (13).

Na dúvida entre duas soluções, escolher a que deixa o livro mais correto e o leitor mais autônomo. Correção vem antes de economia de tokens (`SKILL.md`, "Priorities").

## Comandos

Python 3.10 ou mais novo (a CI usa 3.10 e 3.12 no Windows e no Linux, e 3.13 e 3.14 no Linux). As ferramentas têm versão exata no `requirements-dev.txt` (com a última versão que ainda roda no 3.10, quando a atual não roda); o Dependabot propõe as atualizações uma vez por mês.

- `pip install -r requirements-dev.txt`: ferramentas de desenvolvimento.
- `pytest --cov`: todos os testes com cobertura. **É a validação padrão antes de qualquer commit ou PR.** A CI falha abaixo do mínimo (`pyproject.toml`, `fail_under`, hoje 97,8%) e se `audit.py`, `book.py`, `facts.py` ou `common.py` saírem de 100% de linhas e ramos.
- `pytest -m "not slow"`: pula os testes que geram EPUB ou site de verdade (precisam de pandoc e Zensical).
- `python tools/patch_coverage.py` (depois do `pytest --cov`): lista as linhas novas ou mudadas desde a `origin/main` que nenhum teste roda e sai com 1 se houver alguma. A CI roda o mesmo no job "Coverage of the new lines", com a cobertura de todos os sistemas juntada, e envia ao Codecov (`codecov.yml`).
- `ruff check .`: lint do Python. `ruff format --check .`: o formato (aspas simples); `ruff format .` corrige.
- `actionlint .github/workflows/*.yml skills/syllabook/assets/library/.github/workflows/*.yml`: lint dos workflows.
- `python tools/translation.py check`: páginas pt-BR desatualizadas; `python tools/translation.py stamp <pagina>.pt-BR.md` depois de traduzir.
- `python tools/instructions.py --sync`: grava o `AGENTS.md` a partir do `CLAUDE.md`; `--check` confere que os dois são iguais (CI) e `--staged` confere o que vai no commit (pre-commit).
- `python tools/package_skill.py --out dist`: gera o `syllabook.zip` (a release faz isso sozinha pela tag).
- `git config core.hooksPath .githooks` (uma vez por clone): o pre-commit roda o `ruff check`, o `ruff format --check`, o `translation.py check` e o `instructions.py --staged`.
- Avaliações de comportamento: `claude plugin eval .` com as opções do `evals/README.md`. Custam dinheiro na conta do dono (US$ 0,10 a 0,60 por caso e rodada) e **nunca rodam na CI nem sem autorização**, com `--max-cost-usd` sempre.
- No Windows, os testes de workflow são pulados (precisam de bash): rodá-los no WSL quando o PR mexe nos workflows da biblioteca.

## Convenções

- Scripts em `skills/syllabook/scripts/`, sem pacote instalável: o Claude roda cada um direto (`python scripts/book.py ...`). Toda saída para o Claude é JSON ou texto curto.
- Toda constante de limite diz por que tem aquele valor (guia de skills da Anthropic: nada de constante sem explicação).
- `SKILL.md` com no máximo 500 linhas; cada modo em `modes/`, cada referência em `references/`, lidos só no passo indicado. Todo caminho, script, comando e opção citado nas instruções existe (`tests/test_repo.py` confere).
- Testes sem rede: o que fala com a internet ou com programa externo é trocado por uma função falsa. O livro de exemplo (`tests/fixtures/sample-book/`) passa em todas as checagens; um teste copia, quebra uma coisa e confere a mensagem.

## Regras que todo PR precisa respeitar

- **Regra nova num script:** ganha um caso de teste, em geral uma linha a mais na tabela de casos (`ERRORS`, `WARNINGS`). Escrever o teste antes e vê-lo falhar.
- **Mudança nas instruções da skill** (`SKILL.md`, `modes/`, `references/`): rodar de novo a avaliação que cobre a parte mudada (tabela do `evals/README.md`), com autorização e teto de custo, e registrar o resultado em `evals/RESULTADOS.md`. Cada regra da skill nasceu de uma falha real de piloto (o CHANGELOG conta qual): não enxugar nem "simplificar" uma regra sem a avaliação dela.
- **Cobertura:** não cai. Código novo vem com teste dos dois lados de cada condição: toda linha nova ou mudada roda num teste (`tools/patch_coverage.py`, 100%; a CI cobra). `audit.py`, `book.py`, `facts.py` e `common.py` ficam em 100% (a CI cobra). O `fail_under` só sobe: quando a cobertura medida passar dele em mais de um ponto, o PR o sobe para o valor medido menos meio ponto.
- **Documentação em dois idiomas:** quem muda uma página em inglês muda a `.pt-BR.md` e roda o `stamp`. Páginas novas de usuário nascem nos dois idiomas.
- **Versão (CONTRIBUTING.md, "Versions"):** a mesma em `.claude-plugin/plugin.json`, `VERSION` de `skills/syllabook/scripts/common.py` e `metadata.version` do `SKILL.md`. Enquanto `[Unreleased]` do CHANGELOG tiver notas, os dois últimos terminam em `-dev`; os testes cobram. Funcionalidade sobe o segundo número, correção o terceiro; a 1.0 promete `book.yaml` e `library.yaml` compatíveis em toda a 1.x (campos novos só opcionais, `tests/test_compat.py`).
- **CHANGELOG:** só em inglês. Mudança que afeta quem usa a skill entra em `[Unreleased]`. PR só de desenvolvimento (prompts, CLAUDE.md, CI) entra numa linha em `[Unreleased]` → "Development".
- **Modelo de biblioteca:** se `skills/syllabook/assets/library/` mudar, o PR avisa que o `syllabook-library` precisa do `tools/sync_template.py` depois do merge.
- **Decisões:** mudança que contraria um registro de `docs/decisions/` explica por quê no PR; se for aceita, o registro é atualizado ou substituído por um novo, nos dois idiomas.
- **Regras dos agentes:** mudança no `CLAUDE.md` vem com o `AGENTS.md` sincronizado (`python tools/instructions.py --sync`) no mesmo commit; nunca editar o `AGENTS.md` à mão.
- **Dados pessoais:** nada de senha, token ou e-mail pessoal em arquivo, commit ou issue. O e-mail de commit da biblioteca é o `noreply` do GitHub.

## Fluxo de trabalho

- Branch a partir da `main` (`feat/...`, `fix/...`, `docs/...`, `test/...`, `ci/...`). Nunca commitar direto na `main`.
- Commits curtos no padrão `tipo: descrição` (`feat`, `fix`, `docs`, `test`, `refactor`, `ci`, `chore`).
- **Commits e PRs em inglês** (título e descrição), como a skill e o CHANGELOG.
- PR com o `.github/PULL_REQUEST_TEMPLATE.md`, preenchido, no modelo do SkillHNotes (`projeto-palavras`): título `tipo: descrição (Prompt NN · versão)`, com "What changes", "How to test" (com "Local evidence": comandos e números) e "Checklist".
- **`main` protegida (regra "Proteger a main"):** não aceita push direto, force-push nem ser apagada; toda mudança entra por PR, com as verificações exigidas verdes: "Lint and skill validation", "Tests (…)" de cada combinação da matriz, "Coverage of the new lines", "Dependency review" e "CodeQL (python)" e "CodeQL (actions)". Mudar o nome de um job (`.github/workflows/`) exige atualizar a regra no mesmo dia, senão nenhum PR passa.
- **Não fazer push, criar tag, publicar release, escrever no Notion nem rodar avaliações pagas sem autorização explícita do dono.**
- Antes de considerar uma tarefa concluída: `pytest --cov`, `python tools/patch_coverage.py`, `ruff check .` e `ruff format --check .` passam, `translation.py check` e `instructions.py --check` não acusam nada, há testes para o comportamento novo e o resultado foi conferido (superpowers:verification-before-completion).
- **Conferência após o merge** (contrato dos prompts, item 10): atualizar a `main` local (`git checkout main` e `git pull`) e confirmar que ela contém o commit do merge. Consultar pelo GitHub CLI as verificações do PR (`gh pr view <PR> --json state,mergeCommit,statusCheckRollup`) e os workflows desse commit na `main` (`gh run list --branch main --commit <SHA> --json workflowName,status,conclusion,databaseId`). Com as verificações aplicáveis aprovadas, encerrar a conferência sem repetir os testes locais. Acompanhar só as execuções pendentes e investigar um por um os jobs com falha (`gh run view <databaseId> --log-failed`). Se faltar um resultado esperado (um workflow que não rodou, uma verificação ausente), descobrir por quê antes de confirmar. A regra vale só para o pós-merge: as validações antes do commit e do PR continuam.
- **Skills do projeto** (`.claude/skills/`, com a mesma cópia em `.agents/skills/` para o Codex; `tests/test_project_skills.py` confere): `preparar-pr` leva uma mudança pronta até o PR, e `conferir-merge` confere um merge e diz o próximo passo. Elas só põem os passos em ordem: se divergirem deste arquivo ou do contrato dos prompts, valem os documentos.
- **Revisão em contexto limpo** antes de abrir PR que cria ou muda uma regra de script ou as instruções da skill (contrato dos prompts, item 7).
- Antes de editar arquivos, apresentar um plano curto e aguardar aprovação, salvo instrução contrária explícita.

## Plano de trabalho (Decisão 12)

- **Prompts:** o repositório é a única fonte. Cada prompt é um arquivo em `prompts/`; a ordem é a posição na lista "Ordem" do `prompts/README.md`, que traz também o contrato de execução e o padrão dos prompts. Para executar: `Execute o prompt prompts/NN-nome.md`, numa sessão nova. **Uma sessão por prompt:** a sessão que termina um prompt não começa o próximo, e a última linha do relatório final é o comando da próxima sessão (`Execute o prompt prompts/...md`), tirado da lista "Ordem" (contrato, item 10). Se a sessão abriu um PR, o comando só vem depois do merge conferido (`main` com o commit do merge e as verificações do PR e da `main` aprovadas); antes, o relatório diz só o que falta. O PR de cada prompt marca a caixa "Feito" do próprio arquivo e o move para `prompts/feitos/`, atualizando os links.
- **Planejamento:** `prompts/planejamento/` tem a auditoria (01), as decisões do dono (02) e o ciclo que se repete depois de cada prompt da fila (05). Os relatórios ficam em `prompts/planejamento/saidas/`; as cópias do Notion, em `prompts/planejamento/contexto/` (propostas, não requisitos).
- **Notion:** guarda só a visão resumida e a lista de conferência do dono. Atualizado só com autorização.
- **`plano/`:** histórico da reconstrução (nov/2026). O roteiro até a v1.0 (`plano/V1.md`) foi levado para `prompts/`; a pasta sai do git no prompt de documentação (antiga fase D1).
- Marcar `[x]` só o que foi comprovado por teste ou verificação.
