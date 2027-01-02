# Planejamento 02 — Decisões do dono (19/12/2026)

Perguntas do [diagnóstico](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/prompts/planejamento/saidas/01-diagnostico.md) (seção 11) e das ideias do Notion ([cópia de 13/12](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/prompts/planejamento/contexto/notion-syllabook-2026-12-13.md), mais os itens 9 e 10, que estão só na página viva), levadas ao dono uma por vez nesta sessão. Para cada pergunta: a resposta, o registro criado (ou "sem registro, só fila") e onde ela entra na [fila](../../README.md).

## Decisões

| # | Pergunta | Resposta do dono | Registro | Fila |
| --- | --- | --- | --- | --- |
| 1 | Ideia 3: pastas por tema e trilha no título | Só a parte compatível na 1.x: a skill sugere um nome de trilha e de livro, sem mudar as pastas; pastas por tema numa 2.0 | [Registro 13](../../../docs/decisions/0013-library-layout-fixed-in-1x.md) (EN e pt-BR) e princípio no `CLAUDE.md` | S2 (sugestão); Horizonte (pastas por tema, 2.0) |
| 2 | Ideia 4: conceitos primeiro e projeto no fim | Manter o projeto contínuo como padrão na 1.0; "conceitos primeiro" e "só conceitual" como opções depois da 1.0 | sem registro (a regra atual continua: `references/TEACHING.md`, avaliação 12) | Horizonte |
| 3 | Ideias 1 e 5: formato da cópia no Notion | A pessoa escolhe (sem questões ou com as questões num módulo final em subpáginas), no Horizonte, junto com a cópia pela API; na 1.0 o formato atual fica | sem registro, só fila | Horizonte |
| 4 | Decisão 9 e ideias 2 e 6: entrega principal no GitHub Pages, EPUB e Notion opcionais, "só EPUB" como escolha | Prompt próprio, S2, depois do S1; o "só EPUB" entra como uma das escolhas do fim | o registro nasce no S2 (pergunta 18) | [S2](../../S2-entrega-principal-no-github-pages.md) (escrito) |
| 5 | Ordem dos prompts novos antes do 04 | 01 → 02 → Q1 → Q2 → R1 → S1 → S2 → 04 → 05 a 08 (o R1 tira o modelo do `PUBLISH.md` §2 antes de o S1 e o S2 mexerem no mesmo arquivo) | sem registro, só fila | `prompts/README.md`; ajustes no 04 e no 08 |
| 6 | Ideia 7: Codex | Confirmada a decisão 3 da descoberta: uma pasta só serve ao Claude e ao Codex, sem script conversor; texto neutro e `agents/openai.yaml` no S1, com o acionamento no Codex tratado como explícito (`$syllabook`); plugin do Codex depois da 1.0 | o registro nasce no S1 (pergunta 18) | S1 (linha da fila); Horizonte (plugin e teste manual) |
| 7 | Versão da skill no livro | Campo opcional `skill_version` no `book.yaml`, gravado por script, antes da 1.0, no S2 | sem registro (campo opcional: cabe na promessa da 1.x) | S2 |
| 8 | Em que prompt entra a sugestão de trilha e de livro | No S2 (é uma pergunta do fim da publicação, com a mesma avaliação) | registro 13 | S2 |
| 9 | Validar o EPUB na CI (`epubcheck`) | No Q1 | sem registro, só fila | Q1 |
| 10 | Regras sem teste do `images.py` (286, 290-291) | Com o `report.py`, no prompt de testes (depois da pergunta 17, o Q2) | sem registro, só fila | Q2 |
| 11 | Python 3.14 na matriz da CI | Linux 3.14 no Q1, com a regra "Proteger a main" atualizada pelo dono no dia do merge | sem registro, só fila | Q1 |
| 12 | Procedimento de revisão de pilotos | Levar "Como revisar uma sessão de livro" e "Como retomar" para o repositório, nos dois idiomas, no prompt 06; os scripts ficam fora (caminhos pessoais) | sem registro, só fila | ajuste no 06 |
| 13 | Memória "retomada" velha | A IA apaga e cria uma memória neste projeto que aponta para a "Ordem" do `prompts/README.md` | — (ação fora do git) | feito nesta sessão |
| 14 | Branches remotos que sobraram | A IA confere (só leitura) e apaga, com o "sim" do dono depois da conferência | — (ação no GitHub) | ver "Ações fora do git" |
| 15 | Âncora com emoji no *Docker do zero* | Investigar no prompt 02 da fila; se for defeito, PR `fix/...` próprio | sem registro, só fila | ajuste no 02 |
| 16 | `ruff format --check` na CI e no pre-commit | No Q1, com a reformatação num commit separado | sem registro, só fila | Q1 |
| 17 | O Q1 passa de um PR revisável? | Dividir: Q1 (CI: `patch_coverage.py`, Codecov, `epubcheck`, 3.14, `ruff format`) e Q2 (testes: `report.py`, `images.py`, revisão do `tests/`). O nome é Q2, não `Q1-…-1-2`, porque o `tests/test_prompts.py` exige um prefixo único por prompt | sem registro, só fila | `prompts/README.md` |
| 18 | Quando escrever os registros em `docs/decisions/` | Agora, só o que já vale (registro 13); os registros de Codex (S1), entrega principal (S2) e dois repositórios (R1) nascem no PR que os implementa, para a página pública não descrever o que a skill ainda não faz | registro 13 | ajuste no 07 (o "registro 13" do D6 vira o próximo número livre) |
| 19 | Há registro de um vídeo do reshoot com a skill funcionando no README? (pergunta do dono ao aprovar o plano) | Sim, já registrado: o [prompt 05](../../05-video-demonstrativo-com-reshoot.md) grava o MP4 (10 a 30 s), o GIF (menos de 5 MB) e as legendas EN e pt-BR em `docs/demo/`, com o roteiro em `demo/`; o [prompt 06](../../06-documentacao-1-2-readme-e-mapa.md) põe o GIF no início dos dois README, no lugar da imagem parada | sem registro, já na fila | 05 e 06 (sem mudança) |
| 20 | Notion: marcar as ideias 8 e 10 como feitas e levar as decisões | Ver "Notion" abaixo | — | — |

## Situação de cada ideia do Notion

| # | Ideia | Situação em 19/12/2026 |
| --- | --- | --- |
| 1 | Notion sem as questões | Adiada para o Horizonte, como escolha da pessoa (pergunta 3) |
| 2 | Pergunta final: EPUB + biblioteca + Notion, ou só biblioteca | Aceita, no S2 (pergunta 4) |
| 3 | Biblioteca por temas e trilha no título | Parte compatível aceita no S2; pastas por tema numa 2.0 (perguntas 1 e 8; registro 13) |
| 4 | Conceitos primeiro, projeto no fim | Projeto contínuo fica o padrão; opções no Horizonte (pergunta 2) |
| 5 | Questões num módulo final no Notion | Adiada para o Horizonte, como escolha da pessoa (pergunta 3) |
| 6 | Só EPUB; trazer livro antigo para a biblioteca | "Só EPUB" no S2; trazer livro antigo já existe (modo 6, avaliação 14) |
| 7 | Skill para o Codex | Texto neutro e `openai.yaml` no S1; plugin no Horizonte; sem conversor (pergunta 6) |
| 8 | Evolução por prompts | Feita (Decisão 12) |
| 9 | Vídeo de uso com o reshoot | Na fila: prompts 05 e 06 (pergunta 19) |
| 10 | PRs no padrão do SkillHNotes, `main` protegida, CI | Feita (prompt 03, PRs #5 a #12) |

## Adiado (com o gatilho que reabre)

- **Pastas por tema (ideia 3):** reabre ao planejar uma 2.0, ou se a lista de livros por trilha não bastar numa biblioteca grande.
- **Formato do Notion (ideias 1 e 5):** reabre com a cópia pela API, no Horizonte.
- **Conceitos primeiro e só conceitual (ideia 4):** reabre depois da 1.0, com avaliação nova (a 12 cobre o padrão atual).
- **Plugin do Codex:** reabre depois da 1.0, conferindo de novo o formato do manifesto (`plugin.json` na raiz ou `.codex-plugin/`), que estava em transição em 18/12.

## Conferência da fila

- **Nenhum prompt da fila contradiz uma decisão nova**, com os ajustes gravados: 02 (âncora), 04 (pré-condição no S2, de 10 a 20 casos de acionamento, avaliações de R1, S1 e S2), 06 (procedimento dos pilotos), 07 (número do registro), 08 (E4 sai com o R1).
- O prompt 06 (D2) põe no README a dica de modelo ("Opus até a ementa, Sonnet nos capítulos"). Não contradiz o S1, que tira a dica do texto da skill (decisão 3 da descoberta), não da documentação; o ciclo 05 antes do 06 confere se o resultado das avaliações do 04 mantém a dica.
- Q1, Q2, R1 e S1 continuam sem arquivo: a linha de cada um na "Ordem" traz o escopo decidido, e o ciclo 05 que os precede os escreve no padrão.

## Ações fora do git

- **Memória:** a memória "retomada" do caminho antigo (`d--01---DEV-Github-biblioteca-de-estudos`) foi apagada, e a memória deste projeto ganhou uma nota que aponta para a "Ordem" do `prompts/README.md` (pergunta 13).
- **Branches remotos:** ver o relatório final da sessão (pergunta 14).

## Notion

Ver o relatório final da sessão: o texto proposto foi mostrado ao dono, e a página só é gravada com a aprovação dele (passo 5).
