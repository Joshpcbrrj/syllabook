# PROMPT 03 — Base de qualidade da CI: versões fixas, cobertura por módulo e segurança

- [x] Feito

> Adiantado e feito em 13/12/2026, antes do planejamento 01, a pedido do dono (main protegida e CI no padrão do SkillHNotes). Ficou de fora: o Codecov (precisa do app no repositório, ação do dono) e o macOS na matriz (decidir no planejamento 02).

```txt
Escopo: levar para a CI do kit o que o SkillHNotes já cobra em cada PR e o Syllabook ainda não: ferramentas em versão fixa, testes que hoje nunca rodam, cobertura mínima mais alta e 100% nos scripts que decidem se um livro passa, e as verificações de segurança. Sem mudar o comportamento da skill. Fica para depois: as avaliações na CI (não entram: custam dinheiro na conta do dono, Decisão 12 e evals/README.md).

Contexto: Projeto Syllabook. Medição de 13/12/2026 (WSL, Python 3.12, e a CI de 28/11): 648 testes; Linux 646 passam e 2 são pulados, Windows 642 e 6; cobertura de ramos 96,26% (Linux) e 96,06% (Windows), com mínimo de 95% (pyproject.toml). Os 2 pulados no Linux são de tests/test_images.py (472 e 483): precisam do Pillow, que não está no requirements-dev.txt, então nunca rodam em lugar nenhum. requirements-dev.txt não fixa nenhuma versão (o SkillHNotes fixa versão exata de toda ferramenta). Cobertura por arquivo: audit.py 98%, book.py 97%, facts.py 97%, common.py 96%, build.py 97%, images.py 91%, diagram.py 92%, report.py 94%, install/add_docling_to_claude.py 83%. A CI (.github/workflows/tests.yml) roda ruff, actionlint, a validação Agent Skills e pytest no Windows e no Linux com Python 3.10 e 3.12. Padrão de referência: projeto-palavras, codecov.yml, vitest.config.js (100% em js/study/), .github/workflows/codeql.yml e ci.yml (revisão de dependências).

Tarefa: Fazer a CI falhar em qualquer regressão de qualidade que hoje passa em silêncio.

## 1. Pré-condições
- Prompt 02 mesclado.

## 2. Levantamento antes de editar
- .github/workflows/tests.yml e skill-release.yml; pyproject.toml; requirements-dev.txt; .githooks/pre-commit.
- tests/test_repo.py (`test_workflows_that_publish_run_only_in_the_kit_repository`) e tests/test_workflows.py.
- No projeto-palavras: codecov.yml, .github/workflows/codeql.yml e o job de revisão de dependências do ci.yml.
- As linhas sem cobertura de audit.py, book.py, facts.py e common.py (`pytest --cov` com `show_missing`).

## 3. O que muda
- **Decidido:** requirements-dev.txt com versão exata em cada ferramenta (as que a CI de hoje instala) e o Pillow incluído; Dependabot (`.github/dependabot.yml`) para pip e GitHub Actions, semanal, agrupado.
- **Decidido:** os 4 scripts que decidem se um livro passa (`audit.py`, `book.py`, `facts.py`, `common.py`) com 100% de linhas e ramos: testes novos para as linhas que faltam, e um passo na CI que roda `coverage report --include=<os 4> --fail-under=100`. O `fail_under` total sobe para o valor medido depois disso, menos meio ponto (o comentário do pyproject já diz "raise it as coverage grows, never lower it").
- **Decidido:** CodeQL (Python e Actions) em workflow próprio e revisão de dependências em cada PR (falha em vulnerabilidade alta ou crítica), como no projeto-palavras.
- **Decidido:** Python 3.13 entra na matriz, só no Linux (os usuários rodam 3.10 ou mais novo).
- **Decidido:** `tests/test_projects.py::test_what_the_run_creates_is_cleaned_without_asking` depende do ambiente: com `PYTHONDONTWRITEBYTECODE=1` (comum em terminais de agentes), o Python não cria o `__pycache__` que o teste espera e ele falha, inclusive na main (visto em 13/12/2026). O teste tira a variável do ambiente (`monkeypatch.delenv`) ou cria a sobra por conta própria, e os outros testes que rodam Python são conferidos pelo mesmo risco.
- **Decidido:** um teste em tests/test_repo.py confere que o README dos testes (docs/testing.md e pt-BR) não cita número de testes nem de cobertura que a CI possa desmentir, ou que cita só os da medição registrada (escolher no plano o que for mais simples de manter).
- **Analisar e propor no plano:** Codecov com 100% das linhas novas e o total sem cair mais que 0,5 ponto (precisa do app do Codecov no repositório, ação do dono); macOS na matriz (os testes de workflow rodam lá).

## 4. Testes
- Os testes novos de cobertura seguem a regra das tabelas de casos (`ERRORS`, `WARNINGS`) onde couber.
- tests/test_repo.py: os workflows novos também rodam só no repositório do kit (`github.repository == 'Joshpcbrrj/syllabook'`), e o actionlint passa neles.

## 5. Critérios de aceitação
- Nenhum teste pulado no Linux por falta de ferramenta do requirements-dev.txt (`pytest -rs`).
- A CI falha se um dos 4 scripts perder uma linha de cobertura (mostrar com um commit de teste local, desfeito depois).
- CodeQL e revisão de dependências aparecem nas verificações de um PR.

## 6. Parar e perguntar
- Codecov (conta e app são do dono).
- Versão fixa que quebra a CI do Windows ou do Python 3.10.

## 7. Documentação
docs/testing.md e pt-BR (`stamp`): as camadas, os números novos e a cobertura por módulo; CONTRIBUTING.md e pt-BR se o comando de teste mudar; CLAUDE.md ("Comandos"); CHANGELOG, "Development".

## Validação
`pytest --cov -rs` no Windows e no WSL; `ruff check .`; `actionlint` com os workflows novos; `python tools/translation.py check`.

## Git
- Branch: `ci/base-de-qualidade`.
- Commit: `ci: pin the dev tools, require full coverage of the rule scripts and add security checks`.

## Relatório final (além do contrato)
Cobertura antes e depois (total e dos 4 scripts), testes pulados antes e depois, e as verificações que passaram a aparecer no PR.
```
