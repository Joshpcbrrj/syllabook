# Dois repositórios em vez de três (decisão do dono, 19/12/2026)

Avaliado na sessão do prompt G1, a pedido do dono, só com leitura do código; nada da skill mudou nesse PR. Vira o prompt R1 (a escrever), que o Planejamento 02 encaixa na fila antes do 04, porque muda as instruções da skill.

## Pergunta do dono

O `Joshpcbrrj/syllabook-library` (modelo "Use this template") parece um segundo repositório de livros, além da `biblioteca-syllabook`. Dá para ter um repositório só, com a skill, a biblioteca do dono e uma biblioteca de demonstração copiada para o usuário quando a IA tiver acesso ao GitHub?

## Avaliação

**Um repositório só (skill e livros juntos): descartado.**

- O plugin do Claude Code baixa o repositório inteiro: a biblioteca real tem 188 MB de arquivos e 381 MB de histórico (medido em 19/12/2026), que todo usuário levaria para instalar a skill.
- A `main` do kit é protegida (só por PR, com cinco verificações); a skill mescla cada livro direto na branch da biblioteca (`modes/PUBLISH.md` §3). Cada livro viraria um PR com a CI do kit.
- Um site do GitHub Pages por repositório, e os workflows da biblioteca (`epub.yml`, `site.yml`) conviveriam com os do kit, com condições cruzadas.
- Livros e código têm licenças diferentes (Decisão 9), hoje separadas por repositório.

**Dois repositórios: escolhido.**

- A biblioteca de demonstração já existe dentro do kit: `skills/syllabook/assets/library/`. O `modes/PUBLISH.md` §2 já manda copiá-la para um repositório vazio quando a IA tem acesso de escrita ao GitHub.
- O `syllabook-library` é só um espelho dessa pasta para o botão "Use this template". Sai, com o `tools/sync_template.py`, o `tests/test_sync_template.py` e o passo 3 das releases do `CONTRIBUTING.md`.
- Sem acesso da IA ao GitHub, a pessoa baixa um `library-skeleton.zip` que a release anexa (o `skill-release.yml` já anexa o `syllabook.zip`) e o envia para um repositório novo dela.

## Decisão do dono (19/12/2026)

Ficam dois repositórios: `Joshpcbrrj/syllabook` (a skill, com a biblioteca de demonstração em `assets/library/`) e `Joshpcbrrj/biblioteca-syllabook` (os livros do dono). O `syllabook-library` sai.

## O que o prompt R1 precisa fazer

- `modes/PUBLISH.md` §2 e `assets/library/SKELETON.md`: criar a biblioteca copiando `assets/library/` quando houver acesso; sem acesso, o zip da release. Avaliação da parte mudada antes e depois, com autorização e teto de custo (`evals/README.md`, em especial `evals/08-publicar-sem-conexoes`).
- `skill-release.yml`: anexar o `library-skeleton.zip`; `tools/package_skill.py` ou uma ferramenta nova o gera, com teste.
- Tirar `tools/sync_template.py`, o teste dele e todas as menções ao modelo: `CLAUDE.md` (tabela "Os três repositórios" e a regra "Modelo de biblioteca"), `CONTRIBUTING`, `README`, `docs/` (tutorial, FAQ, integrações) nos dois idiomas, o template de PR e os prompts da fila que o citam (02, 05, 08, planejamento).
- Registro de decisão novo nos dois idiomas, porque a Decisão 9 e o `CHANGELOG` citam o modelo.
- O dono arquiva o `syllabook-library` no GitHub depois do merge (nunca a IA, sem autorização).
