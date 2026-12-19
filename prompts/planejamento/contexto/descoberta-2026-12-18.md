# Descoberta de 18/12/2026: revisão da skill e ideias do SkillHNotes

Feita numa sessão do Claude Code aberta no `projeto-palavras` (SkillHNotes), só com leitura: nenhum commit, PR ou escrita no Notion. É insumo do Planejamento 01 (decisão 1) e dos prompts novos G1, Q1 e S1. Não é requisito além das 8 decisões do dono registradas abaixo.

Este arquivo entrou no repositório pelo PR que escreveu o prompt G1 (branch `docs/prompt-g1`), fora do PR #9.

## Estado medido (18/12/2026, Windows, Python 3.12)

- Branch `docs/um-prompt-por-sessao`; PR #9 aberto desde 13/12, com a CI verde. Release mais recente: v0.4.2; na `main`, 0.4.3-dev.
- `pytest --cov`: 673 testes, 6 pulados (zensical, shellcheck e 4 de workflow, que precisam de bash). Cobertura total de 97,94% (`fail_under` = 97).
- Cobertura abaixo de 100%: `diagram.py` 92%, `images.py` 95%, `projects.py` 95%, `report.py` 95% (linhas 51–52, 113, 115), `build.py` 97%, `ingest.py` 97%.
- `SKILL.md`: 132 linhas, 2.526 palavras. Descrição: 752 caracteres, sem `<` nem `>`, com o que faz, quando usar e quando não usar. Sem README na pasta da skill; nome em kebab-case.
- O Planejamento 01 está com números antigos no "Contexto" (648 testes, 96,26%, mínimo de 95%).

## Problemas e melhorias

Skill, comparada aos guias da Anthropic e da OpenAI:

1. Acionamento testado por um caso só (`evals/01-acionamento`). Os guias pedem de 10 a 20 pedidos que devem acionar (com paráfrases) e pedidos parecidos que não devem.
2. Falta o campo `compatibility` no frontmatter (até 500 caracteres): web, Python 3.10+ e execução de código.
3. Falta uma referência de problemas comuns (erro, causa e solução); as falhas conhecidas estão espalhadas (sem pandoc, área de trabalho só de leitura, sem execução de código).
4. Cerca de 20 trechos presos ao Claude em `SKILL.md` e `modes/PUBLISH.md` (`claude.ai`, `/mnt/user-data/outputs`, "Opus até a ementa, Sonnet nos capítulos"). A dica de modelo envelhece a cada modelo novo.
5. `report.py` (tira dados pessoais do relato) fora da lista dos 100% de cobertura.
6. Mudanças de instrução sem registro de antes e depois: o `evals/RESULTADOS.md` ainda não existe (o prompt 04 o cria).

Processo e prompts:

7. O contrato (item 10, PR #9) entrega o comando da próxima sessão no relatório, antes do merge. O SkillHNotes só entrega depois do merge conferido (`gh pr view <PR> --json state,mergeCommit,statusCheckRollup` e `gh run list --branch main --commit <SHA>`).
8. Não há `AGENTS.md`: o Codex não recebe as regras do projeto.
9. Não há verificação das linhas novas: o Codecov ficou pendente desde o prompt 03.

Notion do Syllabook (parado em 13/12):

10. A lista de conferência ainda pede o merge do PR #4 e a decisão do 03 (já feitos); o link do 03 está quebrado (o arquivo foi para `prompts/feitos/`); o "próximo prompt" da página principal está errado.
11. Faltam as páginas que o SkillHNotes tem: "Momento atual do projeto" e "O que cada prompt decidiu e implementou".

## O que trazer do SkillHNotes (`D:\01 - DEV\Github\projeto-palavras`)

- `scripts/instructions.js` (`--sync`, `--check`, `--staged`), chamado no `.husky/pre-commit` e no `npm run check`, com `tests/instructions.test.js`: mantém `CLAUDE.md` e `AGENTS.md` idênticos. Aqui vira `tools/instructions.py`.
- `scripts/patch-coverage.js` (`npm run test:patch`): linhas novas desde a `origin/main` sem execução ou com ramo não percorrido. Aqui vira `tools/patch_coverage.py` (a partir do `coverage json` e do `git diff -U0 origin/main`). Lá ele existe porque o `codecov/patch` falhou em vários PRs (o #113, por exemplo), e o problema só aparecia depois do push.
- `codecov.yml`: total sem cair mais de 0,5 ponto e 100% nas linhas novas.
- A regra de conferência após o merge, na seção "Fluxo de trabalho" do `CLAUDE.md`.
- A tabela de rastreabilidade de `prompts/estabilizacao/README.md` (achado → decisão → arquivo responsável → documentação).
- `prompts/decisoes/`, com um arquivo por pergunta ao dono, se o Planejamento 02 crescer.
- O procedimento do Cartographer em `CONTRIBUTING.md` (mapas fora do repositório, recorte e achados confirmados no PR, auditoria ampla só com escopo e custo aprovados).

## Porte para o Codex (verificado em 18/12/2026)

- O Codex lê o `AGENTS.md` da raiz e de pastas internas ([Customization](https://developers.openai.com/codex/concepts/customization)).
- Skills no mesmo formato aberto (`SKILL.md`, `scripts/`, `references/`, `assets/`), em `.agents/skills`, `$HOME/.agents/skills` ou instaladas por plugin; metadados opcionais em `agents/openai.yaml` (`display_name`, `short_description`, `default_prompt`, `allow_implicit_invocation`) ([Build skills](https://learn.chatgpt.com/docs/build-skills)).
- Desde o Codex CLI 0.176.0, a lista inicial de skills omite as descrições: o nome "syllabook" quase não aciona sozinho; chamada explícita com `$syllabook`.
- Manifesto de plugin em transição: `plugin.json` na raiz (formato portátil) ou `.codex-plugin/plugin.json` (continua aceito) ([Package your plugin](https://developers.openai.com/plugins/build/plugins), [changelog](https://developers.openai.com/codex/changelog/)). **Conferir na hora de implementar.**
- Não é preciso script conversor (ideia do Notion): a mesma pasta serve aos dois se o texto ficar neutro (item 4).
- Sem equivalente: o `claude plugin eval`. No Codex, o acionamento seria testado à mão.

## Guias de skills consultados

- Anthropic, "The Complete Guide to Building Skills for Claude": https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf. Pontos usados: descrição com o que faz e quando usar, menos de 1.024 caracteres, sem `< >`; `compatibility` de 1 a 500 caracteres; `SKILL.md` com menos de 5.000 palavras; seção de exemplos e de problemas comuns; testes de acionamento (meta de 90% em 10 a 20 pedidos), funcionais e de comparação com e sem a skill; versão em `metadata`.
- OpenAI, "Build skills": https://learn.chatgpt.com/docs/build-skills. Pontos usados: uma tarefa por skill, passos imperativos com entradas e saídas, descrição que diz quando usar e quando não usar, testes com pedidos parecidos que não devem acionar.
- superpowers:writing-skills: medir o comportamento sem a mudança (falha esperada) antes de escrever a instrução, e depois com ela; testar o texto contra um controle sem a orientação, com 5 repetições ou mais.

## Ferramentas confirmadas

- Cartographer (plugin): `cartographer:map` (sem custo; grava em `~/.cartographer/`), `cartographer:audit` e revisores como `test-suite-reviewer`, `devops-config-reviewer` e `generalist-reviewer`. Ainda não rodado neste repositório.
- Superpowers: `writing-skills`, `test-driven-development`, `verification-before-completion`, `writing-plans`.

## Decisões do dono (18/12/2026)

1. **Planejamento 01:** esta descoberta vira insumo; o 01 atualiza os números, roda o `cartographer:map --readonly` e grava `saidas/01-diagnostico.md`.
2. **AGENTS.md:** cópia idêntica do `CLAUDE.md`, mantida por `tools/instructions.py` (`--sync`, `--check`, `--staged`), no `.githooks/pre-commit`, na CI e com teste.
3. **Codex:** o texto da skill fica sem trechos presos ao Claude e ganha `agents/openai.yaml` antes do congelamento (prompt S1, com avaliação); o pacote de plugin do Codex fica no Horizonte, depois da v1.0.
4. **Guia de skills:** campo `compatibility` e `references/TROUBLESHOOTING.md`, no S1, com medição antes e depois.
5. **Acionamento:** de 10 a 20 casos no prompt 04 (pedidos diretos, paráfrases em pt, en e es, e pedidos parecidos que não devem acionar), com autorização e teto de custo.
6. **Linhas novas:** os dois no Q1: `tools/patch_coverage.py` (local e na CI) e o Codecov (o dono instala o app). O `report.py` entra na lista dos 100%.
7. **PR #9:** ajustar antes de mesclar: com PR, o comando do próximo prompt só vem depois do merge conferido.
8. **Notion:** atualizar no G1, com autorização: corrigir a lista de conferência e a página principal e criar "Momento atual do projeto" e "O que cada prompt decidiu e implementou".
9. **Entrega principal da skill (pedido do dono na mesma data):** o objetivo principal passa a ser entregar o livro no GitHub, com o site no GitHub Pages. As perguntas de criação do conteúdo feitas ao final ficam opcionais: o EPUB e a cópia no Notion viram perguntas opcionais, não etapas do caminho padrão. Se o usuário pedir o Notion, a skill (a) confere se ele tem acesso ao Notion (conector ou integração disponível e com permissão de escrita) antes de começar, e (b) pede o link da página raiz onde ele quer criar a página do livro. É mudança nas instruções da skill (`SKILL.md`, `modes/CREATE.md`, `modes/PUBLISH.md`, provavelmente `build.py` e `notion.py`) e na descrição ("Delivers Markdown, EPUB and a searchable website"): precisa de avaliação antes e depois, registro de decisão novo nos dois idiomas e entra antes do prompt 04 (skill congelada). O P02 decide se cabe no S1 ou vira prompt próprio.

## Ordem proposta

| Ordem | Prompt | Ferramentas |
| --- | --- | --- |
| 0 | Ajustar e mesclar o PR #9 (decisão 7) | — |
| G1 | Governança para dois agentes: `AGENTS.md`, `tools/instructions.py` com teste, pre-commit e CI; conferência após o merge; Notion (decisão 8) | superpowers TDD e verification |
| P01 | Planejamento 01 com esta descoberta como insumo | cartographer:map |
| P02 | Planejamento 02: decisões sobre as ideias do Notion | — |
| Q1 | Qualidade dos testes: `tools/patch_coverage.py`, Codecov, `report.py` nos 100%, revisão do `tests/` | cartographer `test-suite-reviewer` |
| S1 | Skill no padrão dos guias: `compatibility`, `TROUBLESHOOTING.md`, texto neutro, `agents/openai.yaml`; GitHub Pages como entrega principal, EPUB e Notion opcionais (decisão 9, se o P02 não a separar) | superpowers `writing-skills`, evals com teto de custo |
| 04 | Avaliações finais (já na fila) com os casos de acionamento e o `RESULTADOS.md` | evals pagas, com autorização |
| 05–08 | Fila atual (vídeo, documentação, v1.0) | — |
| Horizonte | Pacote de plugin do Codex e teste manual de acionamento | — |

Pendências do dono: instalar o app do Codecov (Q1) e autorizar o custo das avaliações (S1 e 04).
