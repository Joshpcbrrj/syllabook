# Prompts do Syllabook

Fonte única do trabalho planejado desde a Decisão 12 ([docs/decisions/0012-development-by-prompts.md](../docs/decisions/0012-development-by-prompts.md)). Um arquivo por prompt; o número é a ordem de execução. Os prompts executados ficam em [feitos/](feitos/), como foram executados: o PR de cada prompt marca a caixa "Feito" e move o arquivo para lá (contrato, item 8). Antes da fila vem a rodada de [planejamento](planejamento/README.md): a auditoria (01) e as decisões do dono (02); depois de cada prompt da fila, o ciclo 05.

Este padrão veio do SkillHNotes (`Joshpcbrrj/projeto-palavras`, `prompts/README.md`), adaptado a uma skill: aqui "testar de verdade" inclui as avaliações de comportamento (`evals/`), que custam dinheiro e rodam só com autorização.

## Como executar, passo a passo

1. Atualizar a `main` local (`git checkout main` e `git pull`) e conferir que `pytest --cov` e `ruff check .` passam.
2. Abrir **uma sessão nova** do Claude Code na raiz do repositório e pedir: `Execute o prompt prompts/NN-nome.md`. Uma sessão por prompt: o estado fica nos arquivos, não na conversa.
3. A IA lê este README (contrato abaixo), o `CLAUDE.md` e o prompt, faz o levantamento e apresenta um plano. Aprovar ou ajustar.
4. A IA implementa, valida, marca `- [x] Feito` no próprio arquivo do prompt, move o arquivo para [feitos/](feitos/) (com o link da lista "Ordem" e as outras referências atualizadas) e prepara o PR. Push só com autorização.
5. Revisar o PR, esperar a CI ("Kit tests") e mesclar. Avisar a IA, que confere o merge e só então entrega o comando da próxima sessão (contrato, item 10). Depois, marcar a caixa do prompt na lista de conferência do Notion.
6. Executar o [ciclo 05](planejamento/05-ciclo-validar-e-replanejar.md), que valida o prompt mesclado e deixa pronto o próximo, numa sessão nova. Não pular prompts.

## Contrato de execução (vale para todos os prompts)

Se o prompt e este contrato divergirem, vale o mais restritivo; se o prompt divergir do código ou de um registro de `docs/decisions/`, parar e perguntar.

1. **Ler antes:** `CLAUDE.md`, os registros de decisão que o prompt cita e os arquivos do "Levantamento". Não ler a skill inteira nem os livros da biblioteca sem necessidade: cada modo e referência é lido só quando o prompt mexe nele.
2. **Pré-condições:** o prompt anterior da lista está com "Feito" marcado e mesclado na `main`, o ciclo 05 dele foi feito, e `pytest --cov` passa. Se algo falhar, parar e relatar.
3. **Ajustes:** um prompt com blocos "Ajuste…" no topo é reescrito antes de executar (no ciclo 05 que o prepara ou no plano do próprio prompt, com aprovação): os ajustes entram no corpo e os blocos saem, para o prompt não dizer duas coisas.
4. **Plano antes de editar:** plano curto (arquivos, riscos, testes, avaliações a rodar com o custo estimado, versão) e aguardar aprovação. "Aguardar aprovação" e "decidir com o dono" são paradas obrigatórias. **Mudança pequena:** defeito reproduzido na `main` com um teste que falha, sem mudança nas instruções da skill, no `book.yaml`, no `library.yaml` nem no formato dos livros, e sem escolha em aberto. O plano traz causa, correção, testes e risco em poucas linhas e pode pedir, junto, a autorização do push e do PR. Se surgir uma escolha, um risco novo ou um teste que não passa, vira mudança comum: parar e perguntar antes do push. Na dúvida, vale a comum.
5. **Escopo:** fazer só o que o prompt pede. Melhorias fora do escopo vão para o relatório. Um prompt cabe num PR revisável; se o plano passar disso, parar e propor a divisão (cada parte vira um prompt `NN-nome-1-2.md`, `NN-nome-2-2.md`).
6. **Regras de todo PR** (`CLAUDE.md`): branch nova a partir da `main`; teste para cada regra nova de script; avaliação da parte mudada quando o PR mexe nas instruções da skill; documentação nos dois idiomas com o `stamp`; versão nos três lugares com `-dev` e entrada no CHANGELOG quando a mudança afeta quem usa a skill; aviso do `sync_template.py` quando o esqueleto da biblioteca muda; nada de dado pessoal.
7. **Testes:** os dois lados de cada condição; a cobertura não cai; defeito antigo encontrado vira PR `fix/...` próprio, salvo se bloquear o prompt. **Revisão em contexto limpo:** antes de abrir um PR que cria ou muda uma regra de script ou as instruções da skill (`SKILL.md`, `modes/`, `references/`), com o commit feito e as verificações passando, uma revisão que não viu a conversa: `/code-review high` no Claude Code; no Codex, uma sessão nova só para revisar. Conta como real só o achado reproduzido ou provado no código, e cada um é corrigido com um teste que falha antes. O PR diz quantos foram reais, falsos e fora do escopo. Ficam de fora a mudança pequena (item 4) e o PR só de documentação.
8. **Pronto quando:** `pytest --cov`, `ruff check .`, `actionlint` e `python tools/translation.py check` passam; as avaliações pedidas passaram ou ficaram registradas como pendentes; o que só se confere numa sessão de livro de verdade ficou listado; a caixa "Feito" do prompt está marcada e o arquivo foi movido para `prompts/feitos/` no mesmo PR, com os links atualizados. Não fazer push, tag, release, escrita no Notion nem avaliação paga sem autorização.
9. **Relatório final:** o que foi feito, arquivos, testes (com números: quantos passaram, cobertura total e dos arquivos mexidos), avaliações (casos, votos e custo), pendências, decisões, riscos e o que o próximo prompt precisa saber.
10. **Uma sessão por prompt, e ela indica a próxima:** cada sessão do Claude Code executa um prompt só (ou um ciclo 05) e não começa o seguinte, mesmo que sobre contexto. A última linha do relatório final é o comando exato da próxima sessão, tirado da lista "Ordem": depois de um prompt da fila, `Execute o prompt prompts/planejamento/05-ciclo-validar-e-replanejar.md`; depois do ciclo 05 (ou do planejamento), `Execute o prompt prompts/<o primeiro sem a caixa marcada>.md`. **Quando a sessão abre um PR, o comando só vem depois do merge conferido** (decisão 7 do dono, 18/12/2026): a IA prepara o PR (push só com autorização), o dono revisa e mescla, e a IA confere o merge pela regra "Conferência após o merge" do `CLAUDE.md` ("Fluxo de trabalho"), que traz os comandos. As skills `preparar-pr` e `conferir-merge` põem esses passos em ordem. Antes disso, o relatório termina dizendo só o que falta (autorizar o push, revisar, mesclar), sem o comando. Se o próximo depender de outra coisa do dono (decisão, avaliação paga), dizer o quê antes do comando.

## Padrão dos prompts

Todo prompt segue o modelo [\_modelo.md](_modelo.md): **Escopo** (o que entra e o que fica para depois), **Contexto** (decisões e estado atual, com caminhos reais), **Tarefa** (uma frase), **Levantamento**, **O que muda** (itens "Decidido" e "Analisar e propor no plano"), **Testes**, **Critérios de aceitação** verificáveis, **Parar e perguntar**, **Validação**, **Git** (branch e commit) e **Relatório final**. O prompt escreve só o que for diferente do contrato e do `CLAUDE.md`, sem repetir as regras de lá. Antes de enviar um prompt novo, conferir a lista "9. Checklist antes de enviar um prompt" da página de estudo de engenharia de prompts no Notion (endereço em [planejamento/README.md](planejamento/README.md)).

## Ordem

**Antes de tudo:** a governança (G1) e a rodada de [planejamento](planejamento/README.md). A fila abaixo vem do roteiro até a v1.0 (`plano/V1.md`, fases A a E, decididas com o dono em 28/11/2026), reescrito como prompts em 13/12/2026, com dois prompts novos: a base de qualidade da CI (03) e o vídeo demonstrativo (05). A [descoberta de 18/12/2026](planejamento/contexto/descoberta-2026-12-18.md) acrescentou G1, Q1 e S1, e o [planejamento 02](planejamento/saidas/02-decisoes.md) (19/12/2026) dividiu o Q1 em Q1 e Q2, encaixou o R1 e criou o S2: PR #9 → G1 → P01 → P02 → 01 → 02 → Q1 → Q2 → R1 → S1 → S2 → 04 → 05 a 08. Itens sem caixa ainda não têm arquivo: o ciclo 05 que os precede os escreve no padrão, com o escopo da linha, e eles ganham caixa e link.

### Bloco G: governança

- PR #9 — uma sessão por prompt, com o comando da próxima só depois do merge conferido (ajustado pela decisão 7; mesclar antes do G1)
- [x] [G1 — Governança para dois agentes: AGENTS.md, conferência após o merge e Notion](feitos/G1-governanca-para-dois-agentes.md)
- Skills do projeto (`preparar-pr` e `conferir-merge`), mudança pequena e revisão em contexto limpo, trazidas do SkillHNotes em 31/12/2026, fora da fila ([comparação](planejamento/contexto/skillhnotes-2026-12-31.md), com o que ficou como proposta para o ciclo 05)

### Bloco P: planejamento

- [x] [Planejamento 01 — Auditoria e diagnóstico (só leitura)](planejamento/01-auditoria-e-diagnostico.md)
- [x] [Planejamento 02 — Decisões do dono do projeto](planejamento/02-decisoes-do-dono.md)

### Bloco A: até a v1.0

- [x] [01 — Defeitos que as traduções revelaram (antiga fase A)](feitos/01-defeitos-das-traducoes.md)
- [x] [02 — Conferir a biblioteca real (antiga fase B)](feitos/02-conferir-a-biblioteca-real.md) (preparado pelo ciclo 01 em 19/12/2026, [diário](planejamento/saidas/diario.md); inclui a âncora com emoji e as datas de livro en-GB; PRs #16 e #17, validados pelo ciclo 02)
- [x] [03 — Base de qualidade da CI: versões fixas, cobertura por módulo e segurança](feitos/03-base-de-qualidade-da-ci.md) (adiantado: feito antes do planejamento)
- [x] [Q1 — Qualidade (1/2): a CI confere as linhas novas, o EPUB, o Python 3.14 e a formatação](feitos/Q1-qualidade-1-2-ci.md) (preparado pelo ciclo 02 em 19/12/2026, [diário](planejamento/saidas/diario.md); o dono instala o app do Codecov e põe "Tests (ubuntu-latest, 3.14)" e "Coverage of the new lines" na regra "Proteger a main" no dia do merge)
- Q2 — Qualidade (2/2), testes: `report.py` nos 100% e na lista da CI, as regras do `images.py` sem teste (286, 290-291: repositório inválido ou sem licença) e revisão do `tests/` com o `test-suite-reviewer` (decisão 6 da descoberta; perguntas 10 e 17 do P02; a escrever)
- R1 — Dois repositórios: a biblioteca nasce de `assets/library/` (ou do zip da release), sem o `syllabook-library`; registro de decisão novo (decisão do dono de 19/12/2026, [contexto/repositorios-2026-12-19.md](planejamento/contexto/repositorios-2026-12-19.md); a escrever)
- S1 — Skill no padrão dos guias: `compatibility`, `references/TROUBLESHOOTING.md`, texto neutro e `agents/openai.yaml`, com o acionamento no Codex tratado como explícito (`$syllabook`), sem conversor; registro de decisão novo (uma pasta serve ao Claude e ao Codex) (decisões 3 e 4 da descoberta; pergunta 6 do P02; a escrever)
- [ ] [S2 — Entrega principal no GitHub Pages, EPUB e Notion opcionais](S2-entrega-principal-no-github-pages.md) (decisão 9; com a sugestão de trilha e o `skill_version`)
- [ ] [04 — Avaliações finais e skill congelada (antiga fase C)](04-avaliacoes-finais-e-skill-congelada.md)
- [ ] [05 — Vídeo demonstrativo com o reshoot](05-video-demonstrativo-com-reshoot.md)
- [ ] [06 — Documentação (1/2): `plano/` fora do git, README e mapa do repositório (antiga fase D)](06-documentacao-1-2-readme-e-mapa.md)
- [ ] [07 — Documentação (2/2): FAQ, explicação, registro 13 e conferência (antiga fase D)](07-documentacao-2-2-faq-e-conferencia.md)
- [ ] [08 — Lançar a v1.0 (antiga fase E)](08-lancar-a-v1-0.md)

### Horizonte (sem prompt pronto)

Depois da v1.0, na ordem do `plano/V1.md` ("Depois da v1.0"), com as ideias aprovadas no planejamento 02 encaixadas pelo ciclo 05: refazer os livros antigos com o modo 5 (o que cada um precisa: [planejamento/saidas/02-achados-para-o-modo-5.md](planejamento/saidas/02-achados-para-o-modo-5.md)); Violão do zero; Docker Compose na prática para o Compose 5.8; cópia no Notion pela API; livros sugeridos. Situação de cada ideia do Notion: [planejamento/saidas/02-decisoes.md](planejamento/saidas/02-decisoes.md).

- Cópia no Notion: a pessoa escolhe o formato (sem as questões, ideia 1, ou com as questões num módulo final em subpáginas, ideia 5), junto com a cópia pela API.
- "Conceitos primeiro, projeto testado no fim" e "só conceitual" como opções da ementa; o projeto contínuo continua o padrão (ideia 4; avaliação 12).
- Pacote de plugin do Codex (`plugin.json`) e teste manual do acionamento no Codex (ideia 7; decisão 3 da descoberta).
- Pastas por tema na biblioteca, só numa 2.0, com migração dos livros (ideia 3; registro 13).
