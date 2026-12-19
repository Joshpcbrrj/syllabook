# PROMPT Q1 — Qualidade (1/2): a CI confere as linhas novas, o EPUB, o Python 3.14 e a formatação

- [ ] Feito

```txt
Escopo: quatro conferências novas na CI do kit: as linhas novas de cada PR cobertas por teste (`tools/patch_coverage.py`, local e na CI, e o Codecov), o EPUB do livro de exemplo validado pelo `epubcheck`, o Python 3.14 no Linux e o `ruff format --check` (na CI e no pre-commit), com a reformatação do código num commit separado. Fica para depois: o `report.py` nos 100%, as regras sem teste do `images.py` e a revisão do `tests/` (prompt Q2); o `epubcheck` nos workflows da biblioteca (`assets/library/`), que não entra aqui.

Contexto: Projeto Syllabook, 0.4.3-dev. CI em .github/workflows/tests.yml ("Kit tests"): jobs "Lint and skill validation" (ruff check, actionlint, `instructions.py --check`, manifestos, `agentskills validate`), "Tests (os, python)" (matriz ubuntu-latest e windows-latest com 3.10 e 3.12, mais ubuntu-latest 3.13; `pytest --cov -rs` e os 100% de `audit.py`, `book.py`, `facts.py` e `common.py`) e "Dependency review"; CodeQL em .github/workflows/codeql.yml. Os nomes dos jobs são as verificações exigidas pela regra "Proteger a main" (CLAUDE.md, "Fluxo de trabalho"). Pre-commit em .githooks/pre-commit (ruff check, `translation.py check`, `instructions.py --staged`). Cobertura: pyproject.toml, `[tool.coverage.run]` (source `skills/syllabook/scripts`, `tools`, `install`; `branch = true`) e `fail_under = 97`; a main em `afca2a6` mede 97,97%. Ferramentas com versão exata em requirements-dev.txt (`ruff==0.17.7`, `pypandoc_binary` para o EPUB nos testes).
- Origem: decisão 6 da descoberta de 18/12/2026 (prompts/planejamento/contexto/descoberta-2026-12-18.md: "os dois no Q1", e o dono instala o app do Codecov) e as perguntas 9, 11, 16 e 17 do planejamento 02 (prompts/planejamento/saidas/02-decisoes.md). O Q1 original foi dividido em Q1 (CI) e Q2 (testes) pela pergunta 17.
- Modelo (SkillHNotes, D:\01 - DEV\Github\projeto-palavras): scripts/patch-coverage.js (`npm run test:patch`: linhas novas desde a `origin/main` sem execução ou com ramo não percorrido; existe porque o `codecov/patch` falhou em vários PRs e só se via depois do push), codecov.yml (total sem cair mais de 0,5 ponto, `patch` com 100%) e .github/workflows/ci.yml (passo "Enviar cobertura ao Codecov" com `codecov/codecov-action@v7`; job "EPUBCheck" com a versão e o hash fixos).
- Medido no ciclo 05 do prompt 02 (19/12/2026): `ruff format --check .` reformataria 51 arquivos (49 com `quote-style` `single` ou `preserve`; o código usa aspas simples); `ruff format --diff` com aspas simples dá cerca de 7.100 linhas. A suíte passa no Python 3.14 (WSL do dono, planejamento 01).

Tarefa: Um PR que quebra antes do merge quando uma linha nova não tem teste, quando o EPUB do livro de exemplo é inválido, quando algo falha no 3.14 ou quando o código sai do formato.

## 1. Pré-condições
- Prompt 02 mesclado e o ciclo 05 dele feito; `pytest --cov` passa.
- **Do dono, antes do passo do Codecov:** o app do Codecov instalado no repositório `Joshpcbrrj/syllabook` (e o token como segredo `CODECOV_TOKEN`, se o plano escolher o envio com token). Sem isso, o Codecov fica pronto no workflow e registrado como pendente; o resto segue.

## 2. Levantamento antes de editar
- .github/workflows/tests.yml e codeql.yml; .githooks/pre-commit; pyproject.toml (`[tool.ruff]`, `[tool.coverage.*]`); requirements-dev.txt.
- tools/instructions.py e tests/test_instructions.py (formato de uma ferramenta de `tools/` com teste); tests/test_tools.py.
- Os três arquivos do SkillHNotes citados no contexto, só como modelo.
- skills/syllabook/scripts/build.py (`--book`, `--out`, `--no-zip`) e tests/fixtures/sample-book/: o comando que gera o EPUB do livro de exemplo na CI.
- tests/test_workflows.py (o que já confere nos workflows; pulado no Windows).
- docs/testing.md e CONTRIBUTING.md (e as `.pt-BR.md`): onde se explica a validação antes do PR.

## 3. O que muda
- **Decidido (`tools/patch_coverage.py`):** lê o `coverage json` e o `git diff -U0` contra a base (padrão `origin/main`) e lista, por arquivo, as linhas novas ou alteradas de `[tool.coverage.run] source` sem execução ou com ramo não percorrido; sai com código 1 se houver alguma. Teste em tests/ sem rede e sem git de verdade onde der (diff e JSON falsos), com os dois lados: linha nova coberta, não coberta, ramo parcial, arquivo fora do `source`, diff vazio. Roda na CI (num job de teste, depois do `pytest --cov`) e localmente (comando no CLAUDE.md, "Comandos", e no docs/testing.md).
- **Decidido (Codecov):** `codecov.yml` na raiz, como o do SkillHNotes (projeto: `target: auto`, `threshold: 0.5%`; patch: `target: 100%`), e o envio do `coverage.xml` com a `codecov/codecov-action` em versão fixa. O `codecov/patch` e o `codecov/project` não entram nas verificações exigidas da `main` neste PR (o `patch_coverage.py` já cobra); o dono decide depois de vê-los rodar.
- **Decidido (`epubcheck`):** um passo que gera o EPUB do livro de exemplo com o `build.py` e o valida com o EPUBCheck em versão e hash SHA-256 fixos (o jar da release oficial; Java já vem no ubuntu-latest), falhando com qualquer erro. Se o EPUB de hoje tiver erros, corrigir o `build.py` com teste, num commit `fix:` (o EPUB é o que o leitor abre).
- **Decidido (3.14):** `ubuntu-latest` com `'3.14'` no `include` da matriz. Conferir que cada versão do requirements-dev.txt instala no 3.14 (ou separar por `python_version`, com o porquê, como as linhas do 3.10). O job novo, "Tests (ubuntu-latest, 3.14)", entra na regra "Proteger a main" no dia do merge: é o dono quem muda a regra; o PR avisa.
- **Decidido (formato):** `ruff format --check .` no job "Lint and skill validation" e no .githooks/pre-commit (com o mesmo fallback `python -m ruff` do `ruff check`). A reformatação vai num commit só dela (`style: format the code with ruff format`), sem outra mudança, e o hash desse commit entra num `.git-blame-ignore-revs`.
- **Analisar e propor no plano:**
  - Estilo do `ruff format`: `quote-style = "single"` (o código já usa aspas simples; menos diff) ou o padrão do ruff (aspas duplas). Recomendação: `single`.
  - Onde ficam o EPUBCheck e o `patch_coverage.py`: passo num job que já existe (sem nome novo, sem mexer na regra) ou job próprio ("EPUBCheck", como o SkillHNotes, que precisaria entrar na regra). Recomendação: passos nos jobs atuais, só o do 3.14 é nome novo.
  - De qual combinação da matriz sai o envio ao Codecov e o `patch_coverage.py`: há linhas que só um sistema cobre (`projects.py` 119 no Windows, 121-122 no Linux; planejamento 01). Opções: enviar de todas as combinações (o Codecov junta) e rodar o `patch_coverage.py` com `coverage combine` dos dois sistemas; ou rodar só no Linux e marcar as linhas só de Windows com `# pragma: no cover` com o porquê. Propor a que não deixe linha sem conferência.
  - Envio ao Codecov com token (`CODECOV_TOKEN`) ou sem (OIDC, `use_oidc: true`, como o SkillHNotes): depende de como o dono instalou o app.

## 4. Testes
- `tools/patch_coverage.py` com testes dos dois lados de cada condição (lista no passo 3); `tools/` não perde cobertura.
- tests/test_workflows.py (ou o teste do repositório que já confere os workflows): o `ruff format --check` está no job de lint e no pre-commit, o 3.14 está na matriz, o EPUBCheck tem versão e hash fixos. Ver o teste falhar antes de mudar o workflow.
- Sem avaliação: nenhuma instrução da skill muda. Se o `fix:` do EPUB mudar só o `build.py`, também não.

## 5. Critérios de aceitação
- No PR, a CI mostra: o `patch_coverage.py` aprovado, o EPUBCheck sem erros, "Tests (ubuntu-latest, 3.14)" verde e o `ruff format --check` limpo. Prova local de que cada um quebra: uma linha nova sem teste (o `patch_coverage.py` sai com 1), um EPUB estragado (o EPUBCheck acusa), um arquivo fora do formato (o `ruff format --check` acusa); a prova sai do PR.
- O commit de reformatação só muda formato: `ruff check .` e `pytest --cov` passam nele, com o mesmo número de testes, e `git diff -w` dele não mexe em lógica (conferir por amostra e pelo `ruff format`, que é determinístico).
- `codecov.yml` existe; o envio está no workflow; o primeiro relatório aparece no PR, ou o relatório final diz que falta o app.
- CLAUDE.md ("Comandos") cita o `python tools/patch_coverage.py` e o `ruff format`, com o AGENTS.md sincronizado; docs/testing.md e a `.pt-BR.md` explicam os dois, com `stamp`.

## 6. Parar e perguntar
- O EPUBCheck acusa erro que só se corrige mudando o livro de exemplo ou uma regra da skill (não só o `build.py`).
- Alguma versão do requirements-dev.txt não instala no 3.14 e não há versão que instale.
- O `ruff format` muda o comportamento de algum teste ou de alguma saída (não deveria).
- O app do Codecov não foi instalado: perguntar se o PR sai sem o envio (com o passo pronto e desligado) ou espera.

## 7. Documentação
CLAUDE.md ("Comandos" e, se mudar, "Regras que todo PR precisa respeitar": linhas novas com 100%) com o AGENTS.md sincronizado; docs/testing.md e CONTRIBUTING.md (e as `.pt-BR.md`, com `stamp`); CHANGELOG em [Unreleased] → "Development" (CI e ferramentas, sem subir a versão), e em "Fixed" se o EPUBCheck revelar defeito do `build.py`.

## Validação
`pytest --cov -rs`, `ruff check .`, `ruff format --check .`, `python tools/patch_coverage.py`, `actionlint .github/workflows/*.yml skills/syllabook/assets/library/.github/workflows/*.yml`, `python tools/translation.py check` e `python tools/instructions.py --check`. No WSL (venv `~/.venvs/syllabook`, Python 3.14): `pytest --cov -rs`, que roda também os testes de workflow.

## Git
- Branch: `ci/qualidade-1-2`.
- Commits: `style: format the code with ruff format` (só a reformatação), `ci: check the format with ruff format`, `ci: check the new lines' coverage with tools/patch_coverage.py and Codecov`, `ci: validate the sample book's EPUB with EPUBCheck`, `ci: test on Python 3.14 on Linux` e um `fix:` por defeito do EPUB, se houver.

## Relatório final (além do contrato)
O que o dono faz no dia do merge: a regra "Proteger a main" com "Tests (ubuntu-latest, 3.14)" (e com qualquer outro nome novo de job), e se quer o `codecov/patch` entre as verificações exigidas. A cobertura das linhas novas deste PR (saída do `patch_coverage.py`), para o Q2 partir dela.
```
