# PROMPT 05 — Vídeo demonstrativo com o reshoot

- [ ] Feito

```txt
Escopo: um vídeo curto e um GIF do Syllabook para o README (inglês e português), gravados com o reshoot a partir de um roteiro versionado em demo/, que qualquer pessoa regrava com um comando. Sem mudar a skill (está congelada desde o prompt 04). Fica para depois: pôr o vídeo no README (prompt 06).

Contexto: Projeto Syllabook. O README mostra hoje uma imagem parada da primeira mensagem (docs/img/syllabook-start.svg). O projeto-palavras já tem uma demo assim (demo/BRIEF.md, demo/reshoot.toml, demo/storyboard.toml, docs/demo/), feita com as skills do reshoot (https://github.com/mumit/reshoot: reshoot-demo, reshoot-refresh, reshoot-review, em .claude/skills/ daquele repositório). O reshoot grava uma página num navegador sem interface ou um terminal com o VHS (inclusive um agente como o Claude Code), nunca a tela inteira; lá, o `reshoot.exe` foi bloqueado pelo controle de aplicativos do Windows e a gravação roda no WSL. A Decisão 11 tira áudio e vídeo gerados dos livros; este vídeo é do projeto, não de um livro, e não contraria a decisão (dizer isso no registro se o dono quiser). Origem: pedido do dono, 13/12/2026.

Tarefa: Mostrar em até 30 segundos o que o Syllabook entrega, com interface real e sem simular nada.

## 1. Pré-condições
- Prompt 04 mesclado (o vídeo mostra a skill como vai sair na v1.0).
- reshoot instalado no WSL (`reshoot --version`, 0.3.16 ou mais novo; `reshoot doctor --probe`). As skills do reshoot instaladas no repositório (.claude/skills/), como no projeto-palavras, ou pelo plugin.

## 2. Levantamento antes de editar
- No projeto-palavras: demo/BRIEF.md, demo/reshoot.toml, demo/storyboard.toml, demo/edit.toml e a seção do README que mostra o GIF.
- A biblioteca real: o site (https://joshpcbrrj.github.io/biblioteca-syllabook/), um livro com respostas em `<details>`, a busca e a release `epubs`.
- `reshoot web --help`, `reshoot run --help` e, para terminal, a skill record-terminal.

## 3. O que muda
- **Decidido:** a pasta demo/ com BRIEF.md (público, problema, tarefa, resultado visível, destino e duração, próximo passo de quem assiste, dados e como regravar), reshoot.toml, o roteiro e o edit; o resultado em docs/demo/ (MP4, GIF leve para o README e legendas SRT em inglês e português).
- **Decidido:** dados reais e públicos (os livros da biblioteca), nenhuma resposta simulada, nenhuma conta pessoal na tela.
- **Analisar e propor no plano (com o roteiro, antes de gravar):** a história. Opções: (a) só o site da biblioteca servido localmente (`build.py site` e `zensical build`, determinístico): a página inicial, a trilha, um capítulo, uma resposta aberta, a busca e o link do EPUB; (b) um trecho de terminal com o Claude Code e a skill (a primeira mensagem, a ementa) seguido de (a), sabendo que a resposta do modelo muda a cada gravação e custa uso; (c) terminal só com os scripts (`book.py status`, `build.py`) seguido de (a). Recomendação inicial: (a) ou (c), regraváveis sem custo.
- **Decidido:** o roteiro vai primeiro para prompts/planejamento/saidas/05-roteiro-do-video.md, com uma prévia (`reshoot preview`), e para aqui até o dono aprovar.

## 4. Testes
- `reshoot run demo/reshoot.toml` termina sem passo falho e com as checagens do resultado de cada cena; a skill reshoot-review não acha problema de privacidade (`[check] scan = true`).
- tests/test_repo.py: os arquivos de demo/ e docs/demo/ citados no README existem (o teste de links já cobre os links Markdown).

## 5. Critérios de aceitação
- MP4 de 10 a 30 segundos, GIF com menos de 5 MB, legendas nos dois idiomas.
- Outra pessoa regrava com o comando do BRIEF.md, no WSL.

## 6. Parar e perguntar
- O roteiro e a prévia, antes da gravação final.
- Narração (sem narração ou em qual idioma) e título na imagem.

## 7. Documentação
demo/BRIEF.md; CONTRIBUTING.md e pt-BR ("como regravar a demo", com `stamp`); CHANGELOG, "Development".

## Validação
`pytest --cov`, `ruff check .`, `python tools/translation.py check`; o relatório do `reshoot run` (checagens e varredura de privacidade).

## Git
- Branch: `docs/video-demonstrativo`.
- Commit: `docs: add a reshoot demo of the library a book becomes`.

## Relatório final (além do contrato)
O roteiro aprovado, a duração, o tamanho do GIF e o comando para regravar.
```
