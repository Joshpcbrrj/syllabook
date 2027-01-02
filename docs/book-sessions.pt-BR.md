<!-- translation-of: book-sessions.md sha256:ef6ed5258f2f -->
# Sessões de livro

[English](book-sessions.md) | **Português**

Os testes e as avaliações não mostram como a skill se comporta num livro inteiro. Uma **sessão de livro** mostra: o Claude escreve um livro de verdade com a skill, e quem desenvolve o kit revisa o que aconteceu. Muitas regras da skill vieram dessas sessões. Esta página é para quem faz essa revisão.

## Antes de uma sessão

- Um livro de cada vez. Com uma sessão rodando, não mude `skills/` no mesmo clone (use um worktree do git) nem rode avaliações: elas dividem o mesmo limite de uso.
- Um defeito da skill achado num livro é corrigido, com teste, **antes** da próxima sessão.
- Os livros ficam fora deste repositório: na sua biblioteca ou numa pasta de testes.

## Rodar e retomar

1. Grave antes a mensagem num arquivo dentro da pasta de trabalho: o `claude -p` não lê arquivos fora dela.
2. Na mensagem, peça pelo nome a skill Syllabook do plugin e diga no que a sessão não pode mexer: outros livros e os contêineres e portas de outros projetos.
3. Use o Opus até a ementa (ou o glossário de uma tradução) ser aprovada e o Sonnet nos capítulos, cerca de três por sessão nova.
4. Para continuar, retome a sessão pelo id, com o mesmo modelo. Numa sessão nova, parta dos arquivos do livro: `python scripts/book.py status` e o `handoff` do `book.yaml`.
5. Anote o custo de cada turno. É assim que se conhece o custo de um livro inteiro.

Para conferir uma página copiada para o Notion sem baixá-la, rode os `checks` que o `notion.py all` mostra: cada um é uma atualização em que o texto antigo e o novo são iguais, e ela falha quando o texto não está lá.

## Revisar uma sessão

1. Leia a resposta e o custo.
2. Confira as releituras no registro da sessão: cada `done` deve usar o código de uma saída do `reread` lida inteira. Um atalho tentado (`grep`, `cut`, uma faixa de linhas) e depois refeito direito é aceitável.
3. Confira a ordem do trabalho: cada fonte foi aberta antes de receber data, e `facts.py`, `audit.py` e `done` rodaram em todos os capítulos.
4. Leia pelo menos um capítulo inteiro: o perfil da área foi aplicado, a língua soa nativa, nada foi inventado, as imagens têm crédito e as datas seguem o formato da língua.
5. Nas partes fixas, leia inteiros o capítulo 0 e o glossário (inclusive a ordem alfabética) e confira os números do simulado contra os capítulos.

O Claude Code guarda o registro num arquivo `.jsonl` em `~/.claude/projects/`, numa pasta com o nome da pasta de trabalho. O arquivo mais novo é a última sessão.

O que você achar vira uma correção com teste, um caso em [`evals/`](../evals/README.md) ou uma nota para a próxima edição do livro. Os cinco primeiros testes estão em [`evals/pilotos/`](../evals/pilotos/).
