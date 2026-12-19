# PROMPT G1 — Governança para dois agentes: AGENTS.md, conferência após o merge e Notion

- [ ] Feito

```txt
Escopo: dar ao Codex as mesmas regras que o Claude Code lê, com um `AGENTS.md` idêntico ao `CLAUDE.md` e uma ferramenta que os mantém iguais (no pre-commit, na CI e com teste); escrever no `CLAUDE.md` a regra de conferência após o merge; atualizar o Notion do Syllabook (decisão 8 do dono), só com autorização. Sem mudar a skill nem os scripts dela. Fica para depois: o texto da skill sem trechos presos ao Claude e o `agents/openai.yaml` (S1); o pacote de plugin do Codex (Horizonte, depois da v1.0); a verificação das linhas novas e o Codecov (Q1).

Contexto: Projeto Syllabook, 0.4.3-dev na main. Origem: a descoberta de 18/12/2026 (prompts/planejamento/contexto/descoberta-2026-12-18.md), feita na sessão aberta no SkillHNotes, com as decisões 2, 7 e 8 do dono. Não há `AGENTS.md`: o Codex, que lê o `AGENTS.md` da raiz (developers.openai.com/codex/concepts/customization), não recebe as regras do projeto. O PR #9 pôs no contrato (prompts/README.md, item 10) que, com PR, o comando da próxima sessão só vem depois do merge conferido; falta a regra completa no "Fluxo de trabalho" do `CLAUDE.md`, como no SkillHNotes. O `.githooks/pre-commit` roda `ruff check .` e `python tools/translation.py check`; a CI (.github/workflows/tests.yml) tem os jobs "Lint and skill validation", "Tests (…)" e "Dependency review", e o codeql.yml tem "CodeQL (…)", todos exigidos pela regra "Proteger a main". A cobertura mede `tools/` (pyproject.toml, `source`), com mínimo de 97%. O Notion está parado em 13/12: a lista de conferência pede o merge do PR #4 e a decisão do 03 (já feitos), o link do 03 está quebrado (o arquivo foi para prompts/feitos/) e o "próximo prompt" da página principal está errado. Padrão de referência: projeto-palavras, scripts/instructions.js (`--sync`, `--check`, `--staged`), tests/instructions.test.js, .husky/pre-commit e a seção "Fluxo de trabalho" do CLAUDE.md de lá ("Conferência após o merge").

Tarefa: Fazer o Claude Code e o Codex lerem as mesmas regras, sempre iguais, e deixar a conferência após o merge e o Notion no estado real do projeto.

## 1. Pré-condições
- O PR #9 está mesclado na main (contrato, item 10, com o merge conferido); `pytest --cov` passa.
- Este é o primeiro prompt depois do PR #9: não há ciclo 05 anterior a exigir.

## 2. Levantamento antes de editar
- CLAUDE.md inteiro; prompts/README.md (contrato); a descoberta de 18/12/2026.
- tools/translation.py e tests/test_tools.py: o padrão das ferramentas do kit (saída curta, código de saída, testes com repositório temporário) e se `translation.py` exige versão pt-BR de um `.md` novo na raiz (o `AGENTS.md` não pode cair nessa regra).
- .githooks/pre-commit, .github/workflows/tests.yml (job "Lint and skill validation"), tests/test_repo.py (o que ele confere nos arquivos da raiz e nos caminhos citados).
- No projeto-palavras: scripts/instructions.js, tests/instructions.test.js, .husky/pre-commit e as regras "Ao encerrar qualquer prompt" e "Conferência após o merge" do CLAUDE.md.
- Notion: a página do Syllabook (endereço em prompts/planejamento/README.md) e as páginas "Momento atual do projeto" e "O que cada prompt decidiu e implementou" do SkillHNotes, como modelo. Só leitura até a autorização.

## 3. O que muda
- **Decidido:** `AGENTS.md` na raiz, cópia byte a byte do `CLAUDE.md`. A fonte é o `CLAUDE.md`: quem muda as regras muda só ele e roda o `--sync`.
- **Decidido:** `tools/instructions.py` com três modos: `--sync` grava o `AGENTS.md` a partir do `CLAUDE.md`; `--check` falha (código diferente de zero, mensagem curta dizendo o comando que corrige) se os dois diferirem na árvore de trabalho; `--staged` compara as versões que vão no commit (`git show :CLAUDE.md` e `:AGENTS.md`), para o pre-commit pegar quem adicionou só um dos dois. Toda constante com o porquê (CLAUDE.md, "Convenções").
- **Decidido:** `.githooks/pre-commit` roda `python tools/instructions.py --staged`; o job "Lint and skill validation" roda `python tools/instructions.py --check`, sem mudar o nome do job (a regra "Proteger a main" depende dele); um teste em tests/ confere o repositório real (como `test_the_real_repository_translations_are_up_to_date`).
- **Decidido:** no `CLAUDE.md`, seção "Fluxo de trabalho", a regra de conferência após o merge: atualizar a main local e confirmar o commit do merge; `gh pr view <PR> --json state,mergeCommit,statusCheckRollup`; `gh run list --branch main --commit <SHA> --json workflowName,status,conclusion,databaseId`; com as verificações aprovadas, encerrar sem repetir os testes locais; acompanhar só as pendentes; investigar um por um os jobs com falha; se faltar um resultado esperado, descobrir por quê antes de confirmar. Vale só para o pós-merge: as validações antes do commit e do PR continuam. O item 10 do contrato aponta para ela em vez de repetir os comandos (um lugar só para a regra).
- **Decidido:** `CLAUDE.md`, "Comandos": o `--sync` e o `--check`; "Regras que todo PR precisa respeitar": mudança no `CLAUDE.md` vem com o `AGENTS.md` sincronizado.
- **Decidido (só com autorização, mostrando o texto antes de gravar):** no Notion do Syllabook, corrigir a lista de conferência (tirar o que já foi feito, consertar o link do 03 para prompts/feitos/), corrigir o "próximo prompt" da página principal e criar "Momento atual do projeto" e "O que cada prompt decidiu e implementou", no modelo do SkillHNotes. Sem autorização, o relatório lista o que o Notion deixou de refletir.
- **Analisar e propor no plano:** se o `AGENTS.md` precisa de uma linha no topo dizendo que é gerado (o que quebraria a cópia byte a byte) ou se basta o teste; se o `translation.py` e o `test_repo.py` precisam de exceção para o `AGENTS.md`.

## 4. Testes
- superpowers:test-driven-development: cada modo do `instructions.py` com o teste escrito antes e visto falhar, em repositório temporário (git init): iguais passam; diferentes falham com a mensagem; `AGENTS.md` ausente falha; `--sync` cria e corrige; `--staged` falha quando só um dos dois foi adicionado e passa quando os dois foram; final de linha (CRLF e LF) não cria diferença falsa no Windows, ou a regra fica explícita.
- `tools/instructions.py` com 100% de linhas e ramos (código novo, os dois lados de cada condição). A cobertura total não cai.
- Sem avaliação paga: o prompt não mexe nas instruções da skill.

## 5. Critérios de aceitação
- `python tools/instructions.py --check` passa no repositório; mudar uma linha só do `CLAUDE.md` faz o `--check`, o pre-commit e o teste do repositório real falharem (mostrar localmente e desfazer).
- O job "Lint and skill validation" tem o passo novo e continua com o mesmo nome.
- O "Fluxo de trabalho" do `CLAUDE.md` tem a conferência após o merge, e o item 10 do contrato aponta para ela.
- Notion: o dono aprovou o texto e as páginas estão gravadas, ou o relatório lista o que ficou desatualizado.

## 6. Parar e perguntar
- Escrita no Notion (autorização e aprovação do texto).
- Se a cópia byte a byte não for possível por causa de um texto que só um dos agentes deve ler.

## 7. Documentação
CONTRIBUTING.md e pt-BR (`stamp`): o `AGENTS.md` é gerado, como sincronizar; docs/testing.md e pt-BR se a lista de verificações mudar; CHANGELOG, uma linha em [Unreleased] → "Development", sem subir a versão.

## Validação
`pytest --cov` (mostrar testes, pulados e cobertura, total e de `tools/instructions.py`), `ruff check .`, `actionlint .github/workflows/*.yml skills/syllabook/assets/library/.github/workflows/*.yml`, `python tools/translation.py check` e `python tools/instructions.py --check`. No Windows, o teste do zensical pode falhar por bloqueio do Controle de Aplicativos (visto em 18/12/2026): registrar e conferir na CI.

## Git
- Branch: `docs/governanca-dois-agentes`.
- Commit: `docs: keep AGENTS.md identical to CLAUDE.md and check the merge before the next prompt`.

## Relatório final (além do contrato)
O que o Codex passa a ler, como o dono sincroniza depois de mudar o `CLAUDE.md`, o estado do Notion (atualizado ou o que ficou desatualizado) e o que o P01 precisa saber. Última linha: o comando da próxima sessão, que só vem depois do merge conferido (contrato, item 10).
```
