# PROMPT 06 — Documentação (1/2): README e mapa do repositório (antiga fase D)

```txt
Escopo: os itens D2 e D3 do antigo roteiro até a v1.0, mais o vídeo do prompt 05 no README. Fica para a parte 2/2 (prompt 07): FAQ, página "Explicação", registro 13, conferência da documentação e fixtures de compatibilidade.

Contexto: Projeto Syllabook, skill congelada desde o prompt 04. Decisão 8 (documentação em inglês e português). Ao mudar uma página em inglês, mudar a .pt-BR.md e rodar `python tools/translation.py stamp <arquivo.pt-BR.md>`. O item D1 saiu antes, na limpeza de 02/01/2027: a pasta plano/ foi apagada (fica no histórico do git), os pilotos foram para evals/pilotos/ e "Como revisar uma sessão de livro" e "Como retomar" viraram docs/book-sessions.md, nos dois idiomas. O D3 é pedido do dono de 28/11/2026.

Tarefa: Deixar a página principal do projeto pronta para a v1.0.

## 1. Pré-condições
- Prompt 05 mesclado (o vídeo existe em docs/demo/).

## 2. Levantamento antes de editar
- README.md e README.pt-BR.md.

## 3. O que muda
- **Decidido (D2):** README sem "Early version (0.x)"; a promessa da 1.x (book.yaml e library.yaml compatíveis, campos novos só opcionais, tests/test_compat.py; mudança incompatível só numa 2.0; sem promessa de migração automática); "Veja funcionando" com os 8 livros, os quatro perfis e as duas traduções; modelos (Opus até a ementa, Sonnet nos capítulos, Haiku não recomendado, com o resultado das avaliações do prompt 04).
- **Decidido (D3):** imagem "mapa do repositório", uma cheat sheet com cada pasta e o que ela guarda em uma linha (.claude-plugin, .githooks, .github, demo, docs, epub, evals, install, prompts, skills com scripts, modes, references e assets, tests, tools), SVG desenhado com o `diagram.py`, com texto alternativo completo, uma versão em cada idioma, logo abaixo do vídeo.
- **Decidido:** o GIF do prompt 05 no lugar da imagem parada do início (que pode ficar mais abaixo), com o link do MP4 e das legendas de cada idioma.

## 4. Testes
- `test_internal_links_point_to_existing_files` cobre os links novos.

## 5. Critérios de aceitação
- Nenhum link quebrado; os dois README com o mesmo conteúdo e o `stamp` em dia.

## 6. Parar e perguntar
- O texto da promessa da 1.x, antes de gravar.

## 7. Documentação
README e docs/README nos dois idiomas; CLAUDE.md ("Plano de trabalho"); CHANGELOG.

## Validação
`pytest --cov`, `ruff check .`, `python tools/translation.py check`; ver o README renderizado no GitHub da branch (depois do push autorizado) ou com um visualizador de Markdown local.

## Git
- Branch: `docs/readme-v1`.
- Commit: `docs: prepare the README for 1.0`.

## Relatório final (além do contrato)
O que mudou no README e o que a parte 2/2 precisa saber.
```
