# Planejamento 01 — Diagnóstico (19/12/2026)

Auditoria só de leitura do repositório, da skill, dos testes e da biblioteca, cruzada com o Notion. Insumo do [Planejamento 02](../02-decisoes-do-dono.md). Parte da [descoberta de 18/12](../contexto/descoberta-2026-12-18.md) (itens 1 a 11, não redescobertos) e da [decisão dos dois repositórios de 19/12](../contexto/repositorios-2026-12-19.md).

Marcas: **[F]** fato conferido nesta sessão (comando ou arquivo citado) · **[I]** inferência · **[R]** recomendação.

## 1. Estado do repositório e números dos testes

- **[F]** Branch `docs/planejamento-diagnostico-e-decisoes`, criada da `main` local em `738fc3c` (merge do PR #12), igual à `origin/main`, sem `fetch` nem `pull` (decisão do dono nesta sessão). Antes de criar a branch não havia alterações locais. Únicas mudanças: este relatório e o prompt 01, que recebeu o ajuste de 18/12 no corpo (contrato, item 3; aprovado pelo dono).
- **[F]** Versão 0.4.3-dev na `main`; última release v0.4.2 (27/11/2026). Releases: v0.1.0 a v0.4.2, todas entre 20 e 27/11.
- **[F]** GitHub: nenhum PR e nenhuma issue abertos. Últimas execuções na `main` (merge do #12, 19/12): "Kit tests" e "CodeQL" verdes. Dependabot: 30 alertas, nenhum aberto. Os PRs #5 a #8 (CI e Dependabot) estão mesclados, mas os branches remotos `ci/base-de-qualidade` e `dependabot/*` continuam no GitHub, além de quatro `reformulacao-*`/`revisao-*` antigos.
- **[F] Windows, Python 3.12.15:** `pytest --cov -rs` com 688 testes: 684 passam e 4 são pulados (`tests/test_workflows.py`: os passos dos workflows são bash). Cobertura total de **97,96%** (`fail_under` = 97, ramos ligados). `ruff check .` sem achados. `translation.py check`: tudo em dia. `instructions.py --check`: `CLAUDE.md` e `AGENTS.md` idênticos.
- **[F]** A descoberta de 18/12 contou 673 testes e 6 pulados. Hoje são 688 (+15, do G1: `test_instructions.py`), e o zensical e o shellcheck já estão no ambiente Windows (não são mais pulados).
- **[F] WSL 2 (Ubuntu 26.04, Python 3.14.4):** 688 testes, 687 passam e 1 é pulado (`tests/test_install.py:82`: PowerShell ausente). Os 4 testes de workflow **passam**. Cobertura total de **97,98%**; `ruff check .` sem achados. Os números por arquivo batem com os do Windows, salvo os caminhos de cada sistema: `projects.py` cobre 121-122 (encerrar o processo no Linux) e deixa a 119 (`taskkill`, Windows); `add_docling_to_claude.py` cai para 85% (28-34, 36).
- **[F] Ambiente do WSL, preparado nesta sessão com o "sim" do dono:** `python3.14-venv`, `shellcheck` 0.11.0 e `pandoc` 3.7.0.2 (apt), mais o venv `~/.venvs/syllabook` com o `requirements-dev.txt`. Uso: `source ~/.venvs/syllabook/bin/activate` e `pytest --cov -rs`. O Python do WSL é o 3.14, fora da matriz da CI (3.10, 3.12 e 3.13); nele a suíte passa.

**Cobertura por arquivo (Windows), só os abaixo de 100%** (os outros 9 arquivos medidos estão em 100%, entre eles `audit.py`, `book.py`, `facts.py` e `common.py`, que a CI exige):

| Arquivo | Cobertura | Linhas e ramos sem cobertura |
| --- | --- | --- |
| `install/add_docling_to_claude.py` | 89% | 35-37 |
| `scripts/diagram.py` | 92% | 157→159, 188, 196-202, 207-210, 236 |
| `scripts/images.py` | 95% | 226, 248, 261, 277-280, 286, 290-291, 342, 419-420, 439 e ramos |
| `scripts/projects.py` | 95% (96% no WSL) | 121-124, 127-128, 210 e ramos (no WSL: 119, 123-124, 127-128, 210) |
| `scripts/report.py` | 95% | 51-52, 61→64, 113, 115 |
| `scripts/build.py` | 97% | 120, 138, 319, 507, 570 e 6 ramos |
| `scripts/ingest.py` | 97% | 180-182, 198, 277 e ramos |
| `tools/sync_template.py` | 96% | 49 |
| `tools/build_icons.py` | 97% | ramo 64→exit |
| `scripts/illustration.py` | 98% | 46 |
| `scripts/diagram_layouts.py`, `diagram_music.py`, `notion.py` | 99% | 1 linha ou 2 ramos cada |

## 2. Fontes consultadas e limitações de acesso

**Lidas:** `CLAUDE.md`; `prompts/README.md`; `prompts/planejamento/README.md`; a tabela de `docs/decisions/README.md` (os 12 registros não foram lidos um por um: os princípios estão no `CLAUDE.md`); `docs/testing.md`; `evals/README.md`; títulos do `CONTRIBUTING.md`; `plano/V1.md` inteiro; as seções 2, 17, 19 e 22 do `plano/PLANO.md`; `contexto/` inteiro (cópia do Notion, títulos dos originais, descoberta, repositórios); `SKILL.md` inteiro; títulos de todos os `modes/` e `references/`; `modes/PUBLISH.md` inteiro (para o passo 6); os workflows do kit e do SkillHNotes (`ci.yml`, `codecov.yml`, `vitest.config.js`); a biblioteca real (clone local, release `epubs`, site, CI); o piloto do violão (`book.yaml`).

**Notion (só leitura):** a página principal do Syllabook e "Ideias para avaliar" abriram (editadas em 19/12 e 13/12). As outras subpáginas não foram abertas: o resumo delas está no repositório.

**Codex (fonte oficial, aberta nesta sessão):** os endereços `developers.openai.com/codex/...` redirecionam para `learn.chatgpt.com`. A página de plugins foi lida na íntegra; as de AGENTS.md e de skills, por resumo do leitor de páginas, que pode ter perdido detalhes. Nenhuma página traz data.

**Limitações:**

- **WSL:** não havia ambiente Python. Os pacotes do sistema foram instalados com `wsl -u root`, e o dono criou o venv no próprio usuário; depois disso a suíte rodou (seção 1).
- Os 12 registros de decisão e os modos, salvo o `PUBLISH.md`, não foram lidos inteiros (o prompt pede só o índice).
- Avaliações de comportamento: nenhum resultado local (`evals/results/` não existe nesta máquina); o histórico vem do `plano/V1.md`.

## 3. Mapa (cartographer)

**[F]** `cartographer:map --readonly` (Phases 1 a 3.5, sem a 4 nem custo), gravado em `C:\Users\joshp\.cartographer\26ee2e72ad65\`: `project-map.json`, `project-map.mmd` (grafo de imports), `pipelines.mmd`, `class_diagram.mmd`, `segments.mmd`, `wave_plan.json` e `specialist_gaps.json`. Nada foi gravado no repositório.

- **Segmentos:** 6 (`pytest/tests` com 24 arquivos, `pytest/skills` 16, `pytest/tools` 3, `pytest` 2, `argparse` 2, `pytest/install` 1). Nenhum revisor especialista casou (pontuação 0): numa auditoria, todos iriam para o `generalist-reviewer`, salvo o `test-suite-reviewer`, que o Q1 já planeja usar nos testes.
- **Grafo dos scripts [F]:** `common.py` é a base de todos. `audit.py` importa `diagram.py` e `illustration.py` (checa imagens). `illustration.py` importa `diagram.py`, e este importa `diagram_draw`, `diagram_layouts`, `diagram_music` e `icons`. `notion.py` importa `build.py` e `projects.py`. Não há ciclo.
- **[I]** O cartographer marcou as integrações `anthropic` e `openai` nos testes. Parece falso positivo (nomes que aparecem em texto, como `agents/openai.yaml` nos prompts); não há SDK no código.

## 4. Diagnóstico das instruções da skill

**Tamanhos [F]** (linhas, KB, palavras):

| Arquivo | Linhas | KB | Palavras |
| --- | --- | --- | --- |
| `SKILL.md` | 132 | 15,2 | 2.526 |
| `modes/CREATE.md` | 162 | 11,8 | 2.049 |
| `modes/PUBLISH.md` | 76 | 10,7 | 1.833 |
| `modes/TRANSLATE.md` | 69 | 7,5 | 1.265 |
| `modes/IMPROVE.md` | 99 | 5,7 | 1.007 |
| `modes/REVIEW.md` | 69 | 4,6 | 805 |
| `references/VISUALS.md` | 117 | 10,2 | 1.833 |
| `references/TEACHING.md` | 134 | 9,9 | 1.708 |
| `references/SOURCES.md` | 90 | 8,6 | 1.463 |
| `references/EXAMPLES.md` | 163 | 6,6 | 1.175 |
| `references/SYLLABUS.md` | 93 | 6,6 | 994 |
| `references/BOOK.md` | 85 | 6,5 | 1.152 |
| `references/COVER.md` | 26 | 2,0 | 355 |
| `references/areas/*` (4) | 27–29 | 1,7–2,9 | 279–493 |
| `references/style/en.md`, `pt-BR.md` | 68, 71 | 2,1, 3,1 | 446, 587 |

**O que cada passo lê [I, pelas regras de "Files" do `SKILL.md`]:**

- **Até a ementa:** `SKILL.md` + `CREATE.md` + `SYLLABUS.md` + `SOURCES.md` + 1 ou 2 perfis, cerca de 45 KB.
- **Antes do capítulo 1:** somam-se `TEACHING.md`, o estilo, uma seção do `EXAMPLES.md` e o `VISUALS.md` (na primeira imagem), cerca de 55 a 60 KB, de 14 a 15 mil tokens.

O maior risco de contexto não está nas instruções: está na releitura (`book.py reread`, de propósito, cerca de um capítulo) e na cópia para o Notion (já isolada numa conversa própria, `PUBLISH.md` §4). `SKILL.md` está dentro dos limites (500 linhas, 5.000 palavras).

**Repetições (todas propositais, a regra está no passo em que é usada) [I]:**

1. O `handoff` aparece no "Token economy" (gravar antes de sugerir conversa nova) e no "Mode 7" (ler ao continuar). São dois momentos diferentes: manter.
2. "Nunca pedir tokens no chat" aparece no "Never" do `SKILL.md` e no `PUBLISH.md` §1. O segundo está no passo em que a conexão falha: manter.
3. O zip sem GitHub aparece no `SKILL.md` (linha 26, resumo) e no `PUBLISH.md` §2 (detalhe). Manter.
4. A dica de modelo aparece no `SKILL.md` (linha 53: "Opus até a ementa, Sonnet nos capítulos") e no `PUBLISH.md` §4 ("Sonnet is enough"). Presa ao Claude: o S1 tira as duas (decisão 3 da descoberta).

**Contradições e regras que vão mudar [F, entre arquivo e decisão do dono]:**

- `PUBLISH.md` §3 ("Publish the book to GitHub and create the copy in Notion?", padrão sim para os dois) e a `description` ("Delivers Markdown, EPUB and a searchable website, publishes to GitHub and copies to Notion") × **decisão 9** do dono (GitHub Pages como entrega principal, EPUB e Notion opcionais). A regra ainda vale: a decisão espera o prompt que a implementa.
- `PUBLISH.md` §2 manda criar a biblioteca pelo modelo `syllabook-library` × **decisão de 19/12** (dois repositórios; prompt R1).
- Trechos presos ao Claude: 14 linhas em 5 arquivos (`SKILL.md` 4, `PUBLISH.md` 7, `BOOK.md` 1, `style/en.md` 1, `style/pt-BR.md` 1), por `grep` de `claude.ai|Claude|Opus|Sonnet|Haiku|/mnt/user-data`. A descoberta fala em "cerca de 20 trechos": a diferença é de método (linhas × trechos), não de estado.

**[I]** Não achei contradição entre regras em vigor; o `tests/test_repo.py` já confere que todo caminho e script citado existe. A conferência de coerência foi por amostra (títulos + `SKILL.md` + `PUBLISH.md`), não linha a linha.

## 5. Cobertura por script

| Script | Linhas | Quem chama (instruções) | Testes | Cobertura | O que falta |
| --- | --- | --- | --- | --- | --- |
| `book.py` | 654 | SKILL, os 5 modos, BOOK, SOURCES, SYLLABUS, TEACHING | `test_book`, `test_review`, `test_track`, `test_library_index` | 100% | — |
| `audit.py` | 401 | SKILL, IMPROVE, PUBLISH, REVIEW, TRANSLATE, SOURCES, TEACHING, VISUALS, stem | `test_audit` | 100% | — |
| `facts.py` | 145 | SKILL, BOOK, EXAMPLES, SOURCES, TEACHING, TRANSLATE, knowledge | `test_facts` | 100% | — |
| `common.py` | 273 | (todos os scripts) | `test_common` | 100% | — |
| `build.py` | 581 | SKILL, CREATE, PUBLISH, REVIEW, TRANSLATE, BOOK, SYLLABUS | `test_build` | 97% | 5 linhas e 6 ramos, **não inspecionados** nesta sessão |
| `ingest.py` | 337 | SKILL, CREATE, IMPROVE, TRANSLATE, SOURCES | `test_ingest` | 97% | 180-182, 198, 277, **não inspecionados** |
| `projects.py` | 255 | SKILL, REVIEW, TRANSLATE, BOOK, TEACHING, stem | `test_projects` | 95% | **erro raro/plataforma:** 121-128 (encerrar o processo no Linux ao estourar o tempo; medido no Windows); 210 (bloco sem arquivo) |
| `images.py` | 574 | SKILL, SOURCES, VISUALS | `test_images` | 95% | **regra sem teste:** 286 (repositório com nome inválido) e **290-291 (repositório sem licença: as imagens não podem ser usadas)**. Caminho de rede: 277-280 (`github_api`, trocado por função falsa nos testes). Detalhes: 248, 261 |
| `report.py` | 164 | SKILL ("Problems in the skill") | `test_report` | 95% | **regra sem teste:** 113 e 115 (relato longo demais para um link: encurta e depois recusa). **Erro raro:** 51-52 (sandbox sem banco de usuários) |
| `diagram.py` (+ `_draw`, `_layouts`, `_music`, `icons`) | 259 (+773) | SKILL, BOOK, COVER, TEACHING, TRANSLATE, VISUALS, knowledge | `test_diagram`, `test_icons` | 92% (os outros, de 99 a 100%) | **ambiente:** 188, 196-210 (sem `resvg-py`, instalar ou cair no `rsvg-convert`); **CLI:** 236 (sem argumento) |
| `illustration.py` | 97 | SKILL, TRANSLATE, VISUALS | `test_illustration` | 98% | 46, **não inspecionada** |
| `notion.py` | 306 | SKILL, PUBLISH, VISUALS | `test_notion` | 99% | 2 ramos |
| `tools/*`, `install/*` | 39–105 | desenvolvimento | `test_tools`, `test_sync_template`, `test_instructions`, `test_install`, `test_build_icons` | 89–100% | `add_docling_to_claude.py` 35-37 |

**[R]** O Q1 já prevê levar o `report.py` aos 100%. Pôr no mesmo prompt as duas regras de licença do `images.py` (286, 290-291): uma regra que protege direitos autorais (Decisão 7) e não tem teste.

## 6. Lacunas de qualidade (régua: SkillHNotes)

| Tema | Syllabook hoje [F] | SkillHNotes [F] | Lacuna | Risco | Custo | Prompt |
| --- | --- | --- | --- | --- | --- | --- |
| Governança | `CLAUDE.md` = `AGENTS.md` (`tools/instructions.py`, pre-commit, CI), 12 decisões bilíngues, contrato de prompts, conferência após o merge | o mesmo modelo (`scripts/instructions.js`) | nenhuma | — | — | G1 (feito) |
| Lint e CI | job "Lint and skill validation": ruff, actionlint, `instructions.py --check`, manifestos JSON, `agentskills validate`. Matriz Windows/Linux × 3.10/3.12 + Linux 3.13. CodeQL (python, actions), dependency review, Dependabot mensal, versões exatas no `requirements-dev.txt` | ci.yml: lint, format:check, cobertura, Playwright, **epubcheck**, dependency review; CodeQL | **o EPUB gerado não é validado** (o SkillHNotes roda `epubcheck`); sem checagem de formatação (`ruff format`) | **médio** (EPUB inválido só aparece no leitor); baixo | médio (Java na CI); baixo | **nenhum** |
| Cobertura total | 97,96%, `fail_under` 97 (ramos) | limites de 97 a 98 no `vitest.config.js` | nenhuma | — | — | — |
| Cobertura por módulo | 4 scripts em 100% na CI | `js/study`, `js/contracts` em 100% | `report.py` fora; regras sem teste no `images.py` | médio | baixo | Q1 (`report.py`); `images.py` sem prompt |
| Linhas novas | nada | Codecov `patch` 100% + `project` −0,5 e `patch-coverage.js` local | **falta** | médio (linha nova sem teste passa se o total aguentar) | baixo; o dono instala o app | Q1 |
| Avaliações | 18 casos; última rodada (fim de nov/2026, `plano/V1.md`): suíte curta com Sonnet 14/14, completa 2/2, Haiku 8/14, juiz Opus. **O caso 18 nunca rodou.** Sem `RESULTADOS.md`; versão do modelo e custo não registrados | — (app, não skill) | acionamento com 1 caso; sem registro de antes e depois | alto para o 04 (congelamento) | US$ 0,10–0,60 por caso e rodada | 04 (+ decisão 5) e S1 |
| Documentação bilíngue | 25 páginas EN + 25 pt-BR em `docs/`, `translation.py check` limpo | — | nenhuma | — | — | 06, 07 |
| Compatibilidade 1.x | `tests/test_compat.py` (2 testes) com `book-0.4.0-sample`, `book-0.4.1-wsl-do-zero`, `library-0.4.0` | — | faltam as fixtures do *Das engrenagens à IA* e do *From Gears to AI* (D8) | médio | baixo | 06/07 |

**[F] A CI nova (prompt 03) cumpre o que prometia.** Fica faltando: linhas novas e Codecov (Q1), `report.py` em 100% (Q1) e o EPUB validado (sem prompt). **[I]** As ações estão fixadas por versão maior (`@v7`), não por SHA, como no SkillHNotes; com o Dependabot, o risco é baixo.

Nada aqui contraria as Decisões 3 (sem agentes) ou 11 (sem flashcards).

## 7. Biblioteca real e livros

**[F]** A `biblioteca-syllabook` está limpa e igual à `origin/main` (último merge `b07ed21`, 28/11). Os 8 livros estão no site (página inicial com os 8 títulos, `search.json` com 3 MB) e os 8 EPUBs estão na release `epubs` (28/11, 17:30). Os workflows "Website" e "Build EPUBs" estão verdes. `library.yaml`: trilhas `devops` e `ferramentas-do-dev`; `notion_page` preenchido.

**[F]** O `book.yaml` **não registra a versão da skill** que fez o livro. A coluna abaixo é uma **[I]**, tirada das datas dos commits na biblioteca comparadas às releases (0.3.0 em 21/11, 0.4.0 em 26/11, 0.4.1 e 0.4.2 em 27/11, 0.4.3-dev depois).

| Livro | Pasta | Perfil | Modo | Edição | Datas (git) | Versão da skill [I] | Notion | Situação | Falta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Docker Compose na prática | `created-books/docker-compose-na-pratica` (17 arquivos) | stem | criado | 1.3.2 | 22→26/11 | 0.3.x → 0.4.0 | não | publicado | meta fraca no cap. 7; Compose 5.8 (Horizonte) |
| Das engrenagens à IA | `created-books/historia-da-computacao` (15) | knowledge | criado | 1.0 | 28/11 | 0.4.3-dev | não | publicado | fixture de compatibilidade (D8) |
| Inglês do zero ao intermediário | `created-books/ingles-do-zero-ao-intermediario` (14) | languages | criado | 1.0 | 28/11 | 0.4.3-dev | não | publicado | — |
| Git e GitHub essencial | `improved-materials/git-e-github-essencial` (13) | stem | aprimorado | 1.0.1 | 21→27/11 | 0.3.x → 0.4.1 | sim | publicado | 10 avisos de linha longa |
| Docker do zero | `improved-materials/docker-do-zero` (15) | stem | aprimorado | 2.0 | 26/11 | 0.4.0 | não | publicado | 71 avisos de linha longa; meta fraca no cap. 5; nota "âncora de título com emoji difere entre GitHub e Zensical (problema da skill a investigar)" |
| WSL do zero | `improved-materials/wsl-do-zero` (13) | stem | aprimorado | **2.0** | 27/11 | 0.4.1/0.4.2 | sim | publicado | — |
| From Gears to AI | `translated-books/historia-da-computacao-en` (15) | knowledge | traduzido | 1.0 | 28/11 | 0.4.3-dev | não | publicado | fixture de compatibilidade (D8) |
| The Hand and the Glove | `translated-books/a-mao-e-a-luva-en` (19) | knowledge | tradução fiel (`original.rights`) | 1.0 | 28/11 | 0.4.3-dev | não | publicado | — |
| Violão do zero | `syllabook-pilotos/violao-skill/created-books/violao-do-zero` (caps. 0–3) | skills | criado | 1.0 | 26/11 | 0.4.0 | — | **em andamento** (depois da 1.0) | caps. 4–11, partes fixas, capa, EPUB, publicação; `handoff` com 8 itens (fonte da levada de bossa no cap. 8, F simplificado no cap. 5, fonte PMC5553926 não aberta) |

- **[F] Divergências com o `plano/V1.md`:** o WSL do zero está na edição **2.0** no `book.yaml`; a tabela do V1 diz 1.0. Os "Achados para o modo 5" do V1 (Docker do zero, Git, Compose) continuam valendo como ponto de partida do prompt 02 da fila. O `book.py review` não foi rodado (é o 02).
- **[F]** A nota do Docker do zero sobre a âncora com emoji é um possível defeito da skill ainda sem issue nem prompt. **[R]** Levar para o prompt 02 da fila (B2: defeito da skill).

## 8. Ideias do Notion

**[F]** A página viva (editada em 19/12) já mostra o "Momento atual do projeto", "O que cada prompt decidiu e implementou", o próximo prompt certo (este) e o aviso do R1: o G1 corrigiu os itens 10 e 11 da descoberta. "Ideias para avaliar" (13/12) tem 10 itens, 2 a mais que a cópia em `contexto/`.

| # | Ideia | Situação | Detalhe | Impacto na 1.x | Decidir antes do 04? |
| --- | --- | --- | --- | --- | --- |
| 1 | Notion sem as questões (só o livro e o site têm) | **Conflita** em parte com a 5; parcial com a decisão 9 | hoje o `notion.py` converte tudo, respostas em toggles | nenhum (`notion.py`, não o formato) | não, se o Notion virar opcional pela decisão 9 e o formato da cópia ficar para depois |
| 2 | Pergunta final: EPUB + biblioteca + Notion, ou só biblioteca | **Parcial**: virou a decisão 9 (18/12) | muda o `PUBLISH.md` §3 e a `description` | nenhum | **sim** (mexe nas instruções) |
| 3 | Biblioteca por temas (pastas) e trilha no título | **Nova**; conflita com a estrutura atual | muda `created-books/`…, `library.yaml` (`tracks`), workflows e `build.py lists` | **alto**: estrutura e `library.yaml` | **sim**: entrar na 1.0 ou esperar a 2.0 |
| 4 | Conceitos primeiro e projeto testado no fim (padrão), com opção só conceitual | **Conflita** com a regra do projeto contínuo (`TEACHING.md`, avaliação 12) | muda a didática do perfil stem | baixo (no máximo um campo opcional no `book.yaml`) | sim, se mudar o padrão; não, se for opção depois da 1.0 |
| 5 | Notion com as questões num módulo final, em subpáginas | **Nova**; conflita com a 1 | `notion.py` e `PUBLISH.md` §4 | nenhum | não (cabe no Horizonte, com a cópia pela API) |
| 6 | Só EPUB, sem biblioteca; e trazer um livro antigo para a biblioteca | **Parcial**: o zip/EPUB sem GitHub (`PUBLISH.md` §3, opção 3) e o modo 6 já existem | falta dizer que "só EPUB" é uma escolha, não só falta de conexão | nenhum | entra na decisão 9 |
| 7 | Converter a skill para o Codex | **Implementada em parte / decidida**: decisão 3 (texto neutro + `agents/openai.yaml` no S1; plugin do Codex no Horizonte) | ver abaixo | nenhum | já decidido (S1) |
| 8 | Evolução por prompts (SkillHNotes) | **Implementada e testada** (`prompts/`, Decisão 12, `tests/test_prompts.py`) | — | — | — |
| 9 | Vídeo de uso com o reshoot (**só no Notion**) | **Na fila** (prompt 05) | — | nenhum | não |
| 10 | PRs no padrão do SkillHNotes, `main` protegida, CI que mede qualidade (**só no Notion**) | **Implementada e testada** (prompt 03, PRs #5 a #12, regra "Proteger a main") | o Notion ainda a marca 🟡 | — | — |

**Codex, com fonte oficial [F]:**

- **AGENTS.md** ([agents-md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)): lê `~/.codex` e depois cada pasta da raiz do git até a pasta atual (`AGENTS.override.md` antes de `AGENTS.md`), até 32 KiB somados (`project_doc_max_bytes`). O nosso tem 11.313 bytes: cabe.
- **Skills** ([build-skills](https://learn.chatgpt.com/docs/build-skills)):
  - Procura em `.agents/skills` (da pasta atual até a raiz), `$HOME/.agents/skills`, `/etc/codex/skills` e plugins. Frontmatter obrigatório: `name` e `description`.
  - O `agents/openai.yaml` é opcional, com `interface` (`display_name`, `short_description`, `default_prompt`…), `policy.allow_implicit_invocation` e `dependencies.tools`.
  - Desde o CLI 0.176.0, a lista inicial traz só nomes e locais. A página de customização ainda fala em escolher pela descrição: as duas páginas divergem, e a mais específica (0.176.0) é a de skills.
- **Plugin** ([plugins](https://developers.openai.com/plugins/build/plugins)): `plugin.json` na raiz é o formato portátil (skills em `skills/<nome>/SKILL.md`, que é a nossa estrutura), e `.codex-plugin/plugin.json` é o fallback de compatibilidade. Hoje o kit não tem nenhum dos dois, nem `agents/openai.yaml`.
- **[I]** A descoberta de 18/12 se confirma. **[R]** O S1 deve tratar o acionamento no Codex como explícito (`$syllabook`) e não contar com a descrição.

## 9. Processo

**A fila cobre o `plano/V1.md`? [F]** Sim, com quatro pontos soltos:

- A1–A4 → 01; B1–B3 → 02; C1–C3 → 04; D1–D9 → 06 e 07 (D6 virou "registro 13", porque o 12 foi para a Decisão 12); E1–E6 → 08. O "Depois da v1.0" está no Horizonte.
- **E4** (`sync_template.py`, prompt 08) e as menções ao `syllabook-library` nos prompts 02, 05, 08 e no planejamento perdem o sentido com o R1. A decisão de 19/12 já manda revê-las.
- O **prompt 04** ainda não tem a decisão 5 (de 10 a 20 casos de acionamento), nem as avaliações das mudanças do S1, do R1 e da decisão 9. O ciclo 05 que prepara o 04 precisa incorporá-las.
- "**Como revisar uma sessão de livro**" e "**Como retomar**" (`plano/V1.md`, "Referência") e as ferramentas dos pilotos (`reread_check.py`, `tools_log.py`, `session_dump.py`…, em `C:\Users\joshp\syllabook-pilotos\`, **fora do git**) **não têm destino** quando o `plano/` sair do git no prompt 06. Esse procedimento é o que confere livros de verdade (o que os testes não cobrem, `docs/testing.md`).

**Critérios verificáveis [I]:** os prompts da fila usam o `_modelo.md`, que tem a seção "Critérios de aceitação", e o `test_prompts.py` confere essa estrutura. O único critério que depende de julgamento é o do 04 ("os `completo` passam ou têm a explicação aceita"), e ele já aponta a regra do `evals/README.md`.

**Riscos de continuidade entre sessões [F]:**

1. A memória "**retomada**" está em `C:\Users\joshp\.claude\projects\d--01---DEV-Github-biblioteca-de-estudos\memory\` (nome antigo do repositório), de 28/11, e ainda manda seguir o `plano/V1.md`, que já foi substituído. A pasta de memória deste projeto (`d--01---DEV-Github-syllabook`) não tem memória. Uma sessão aberta pelo caminho antigo seguiria o roteiro velho.
2. O `handoff` do violão e o histórico dos pilotos estão só em `syllabook-pilotos` (sem git, sem cópia).
3. Os branches remotos que sobraram de PRs mesclados e de revisões antigas (`reformulacao-*`, `revisao-*`) confundem quem lê o repositório.

## 10. Riscos (resumo)

| Risco | Prob. | Impacto | Onde trata |
| --- | --- | --- | --- |
| A decisão 9, o R1 e o S1 mexem no `PUBLISH.md` ao mesmo tempo e se atropelam | alta | médio | P02 (ordem) |
| Mudança de estrutura da biblioteca (ideia 3) depois da 1.0 quebra a promessa da 1.x | média | alto | P02 |
| Congelar a skill (04) sem o acionamento amplo nem a avaliação das mudanças novas | média | alto | ciclo 05 antes do 04 |
| EPUB inválido não detectado pela CI | baixa | médio | sem prompt |
| Procedimento de revisão de pilotos perdido quando o `plano/` sair do git | média | médio | 06 |
| Memória "retomada" velha levando a sessão ao roteiro antigo | baixa | médio | ação do dono |
| Python 3.14 (WSL) fora da matriz da CI (a suíte passa nele hoje) | baixa | baixo | Q1 |

## 11. Perguntas para o dono (insumo do 02)

1. **Decisão 9 (GitHub Pages como entrega principal, EPUB e Notion opcionais): no S1 ou num prompt próprio?**
   - (a) No S1.
   - (b) **Prompt próprio, S2, depois do S1.**
   - (c) Junto com o R1.

   **Recomendação: (b).** Ela muda a `description`, o `CREATE.md`, o `PUBLISH.md` e talvez o `build.py` e o `notion.py`, ganha um registro de decisão e pede avaliação antes e depois. Somada ao S1, passa de um PR revisável (contrato, item 5).
2. **Ordem do R1, S1 e S2 antes do 04.**
   - (a) **Q1 → R1 → S1 → S2 → 04.**
   - (b) Q1 → S1 → S2 → R1 → 04.

   **Recomendação: (a).** O R1 é o menor e tira o modelo do `PUBLISH.md` §2 antes de os outros dois mexerem no mesmo arquivo.
3. **Ideia 3 (biblioteca por temas e trilha no título).**
   - (a) Mudar as pastas antes da 1.0.
   - (b) Deixar para uma 2.0.
   - (c) **Só a parte compatível na 1.x:** a skill sugere o nome da trilha e do livro (o `track` já existe no `book.yaml`), sem mudar as pastas.

   **Recomendação: (c).** Mudar as pastas obrigaria a migrar os 8 livros, os workflows e o `build.py lists`, logo antes da promessa de compatibilidade.
4. **Ideia 4 (conceitos primeiro, projeto no fim).**
   - (a) Trocar o padrão agora.
   - (b) **Manter o projeto contínuo como padrão e oferecer "só conceitual" depois da 1.0.**
   - (c) Descartar.

   **Recomendação: (b).** A regra atual veio de piloto e é cobrada pela avaliação 12. Trocar o padrão pede avaliação nova antes do congelamento.
5. **Ideias 1 e 5 (formato da cópia no Notion).**
   - (a) Sem questões.
   - (b) Questões num módulo final.
   - (c) **A pessoa escolhe, no Horizonte, junto com a cópia pela API.**

   **Recomendação: (c).** Com a decisão 9, o Notion vira opcional; o formato pode esperar sem afetar a 1.x.
6. **Ideia 6 ("só EPUB").**
   - (a) **Entra na decisão 9 como uma das escolhas do fim (S2).**
   - (b) Modo novo.

   **Recomendação: (a).** O modo 6 e o zip já existem.
7. **Registrar a versão da skill no livro.**
   - (a) **Campo opcional `skill_version` no `book.yaml`, gravado pelo `book.py`.**
   - (b) Não registrar.

   **Recomendação: (a), antes da 1.0.** Campo opcional não quebra a 1.x, e o modo 5 e a revisão dos livros antigos precisam saber com que regras cada livro foi feito. Hoje só se infere pelas datas.
8. **Validar o EPUB na CI (`epubcheck`, como o SkillHNotes).**
   - (a) **No Q1.**
   - (b) Prompt próprio.
   - (c) Não.

   **Recomendação: (a).** É só validar o EPUB do livro de exemplo; custa um passo com Java na CI.
9. **Regras sem teste no `images.py` (repositório inválido ou sem licença).**
   - (a) **No Q1, com o `report.py`.**
   - (b) PR `fix/...` próprio.

   **Recomendação: (a).**
10. **Procedimento de revisão de pilotos e ferramentas de `syllabook-pilotos`.**
    - (a) **Levar o procedimento para o repositório (em `CONTRIBUTING.md` ou `docs/`, nos dois idiomas) no prompt 06 e deixar os scripts fora**, porque têm caminhos pessoais.
    - (b) Versionar os scripts limpos em `tools/pilots/`.
    - (c) Deixar como está.

    **Recomendação: (a).**
11. **Memória "retomada" velha.**
    - (a) **Apagar e criar uma memória neste projeto que aponte para a "Ordem" do `prompts/README.md`.**
    - (b) Só apagar.

    **Recomendação: (a)**, feita pela IA, com o seu "sim".
12. **Python 3.14 na matriz da CI.**
    - (a) **Pôr no Linux, no Q1, atualizando a regra "Proteger a main" no mesmo dia (nome novo de job).**
    - (b) Não.

    **Recomendação: (a).** É a versão do Ubuntu atual e do WSL do dono.
13. **Branches remotos que sobraram** (`ci/base-de-qualidade`, `dependabot/*`, `docs/*` mesclados, `reformulacao-*`, `revisao-*`).
    - (a) **Você os apaga no GitHub** (a IA não apaga sem autorização).
    - (b) Deixar.

    **Recomendação: (a)**, depois de conferir que os `reformulacao-*`/`revisao-*` não guardam trabalho.
14. **Notion:** marcar 🟢 as ideias 8 e 10 (feitas) e levar as decisões do 02 para a página "Ideias para avaliar", com autorização, no fim do 02.
