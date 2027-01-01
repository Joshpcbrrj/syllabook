<!-- translation-of: CONTRIBUTING.md sha256:f627e435ec84 -->
# Como contribuir

[English](CONTRIBUTING.md) | **Português**

Obrigado por querer ajudar. Este projeto é feito para quem estuda sozinho, e toda correção deixa os livros melhores para a próxima pessoa.

## Conteúdo

- [Achei um erro num livro](#achei-um-erro-num-livro)
- [Quero sugerir um tema](#quero-sugerir-um-tema)
- [Quero mudar a skill ou os scripts](#quero-mudar-a-skill-ou-os-scripts)
- [Testes](#testes)
- [Traduções](#traduções)
- [Versões](#versões)
- [Regras gerais](#regras-gerais)

## Achei um erro num livro

Abra uma issue com o formulário **Report an error (Reportar erro)**. Diga o livro, o capítulo, o trecho e o que está errado. Se souber a correção, mande junto, com a fonte quando for um fato.

## Quero sugerir um tema

Abra uma issue com o formulário **Suggest a topic (Sugerir tema)**. Conte o que você quer aprender e para quê.

## Quero mudar a skill ou os scripts

1. Abra uma issue antes, explicando a mudança, para combinarmos o caminho.
2. Faça um fork e uma branch com nome curto (ex.: `fix-audit-tables`).
3. Siga o padrão do projeto: a skill e o código em inglês, frases curtas, um termo por conceito.
4. Rode as verificações antes de enviar (veja [Testes](#testes)). A Action "Kit tests" roda o mesmo em todo pull request, no Windows e no Linux, e ainda confere o EPUB do livro de exemplo com o EPUBCheck.
5. Abra o pull request preenchendo o roteiro que aparece.

As decisões de projeto ficam registradas em [`docs/decisions/`](docs/decisions/README.pt-BR.md), um registro curto para cada uma. Se a sua mudança contraria uma delas, explique por quê no pull request.

## Testes

```bash
pip install -r requirements-dev.txt
ruff check .              # verificação de estilo do código
ruff format --check .     # o formato do código (`ruff format .` corrige)
git config core.hooksPath .githooks   # uma vez por clone: estilo, formato, traduções e AGENTS.md antes de cada commit
git config blame.ignoreRevsFile .git-blame-ignore-revs   # uma vez por clone: o git blame pula a reformatação
pytest --cov              # todos os testes, com cobertura (mínimo no pyproject.toml; 100% nos scripts de regra)
python tools/patch_coverage.py   # depois do pytest --cov: toda linha que você acrescentou ou mudou roda num teste
pytest tests/test_build.py   # só uma parte
pytest -m "not slow"      # pula os testes que geram um EPUB ou um site de verdade
```

Há um arquivo de teste para cada parte do kit. [Como os testes funcionam](docs/testing.pt-BR.md) explica cada arquivo, as fixtures compartilhadas, o que os testes não cobrem e como acrescentar um teste.

O `ruff check .` tem um parceiro para os workflows do GitHub: `actionlint .github/workflows/*.yml skills/syllabook/assets/library/.github/workflows/*.yml`. A release e a publicação no GitHub Pages de verdade rodam numa biblioteca pública de verdade, a [biblioteca-syllabook](https://github.com/Joshpcbrrj/biblioteca-syllabook).

**Avaliações de comportamento:** além desses testes, a pasta [`evals/`](evals/README.md) tem casos para o `claude plugin eval`, que conferem o que a skill faz numa conversa de verdade. Eles rodam na sua própria conta do Claude, nunca no CI.

**Vai acrescentar uma regra a um script?** Acrescente um caso de teste para ela: a maioria dos arquivos tem uma tabela de casos (`ERRORS`, `WARNINGS`) em que uma regra nova é uma linha a mais. O livro de exemplo em `tests/fixtures/sample-book/` passa em todas as checagens; os testes o copiam e quebram uma coisa de cada vez.

## Regras dos agentes

O `CLAUDE.md` guarda as regras para as pessoas e os agentes de IA que desenvolvem o kit. O Claude Code lê esse arquivo; o Codex lê o `AGENTS.md`, cópia byte a byte gerada a partir dele. Mude só o `CLAUDE.md`, rode `python tools/instructions.py --sync` e faça o commit dos dois arquivos juntos. O hook de pre-commit (`--staged`), a CI (`--check`) e um teste recusam um commit em que os dois sejam diferentes.

Duas skills do projeto põem em ordem os passos em torno de um pull request: `preparar-pr` (da mudança pronta até o pull request) e `conferir-merge` (a conferência depois do merge). Elas ficam em `.claude/skills/` e, com o mesmo texto, em `.agents/skills/` para o Codex; um teste compara as cópias. Servem para desenvolver o kit e não vão junto com a skill Syllabook.

## Traduções

A documentação é escrita em inglês, com a versão em português ao lado de cada página (`pagina.md` e `pagina.pt-BR.md`). Quando mudar uma página em inglês, atualize também a em português e rode `python tools/translation.py stamp <pagina>.pt-BR.md` para registrar de qual versão em inglês ela é a tradução. Se não puder traduzir, diga no pull request: os testes vão apontar a página como desatualizada até alguém traduzir.

## Versões

1. Passe as notas de `[Unreleased]` do `CHANGELOG.md` para uma versão nova e ponha a mesma versão em três lugares: `.claude-plugin/plugin.json`, `VERSION` em `skills/syllabook/scripts/common.py` e `metadata.version` em `skills/syllabook/SKILL.md`. Entre uma versão e outra, enquanto `[Unreleased]` tiver notas, os dois últimos terminam em `-dev` (por exemplo, `0.4.3-dev`); os testes cobram isso.
2. Envie para a `main` e espere os testes; depois crie uma tag anotada e envie-a (`git tag -a vX.Y.Z -m vX.Y.Z && git push origin vX.Y.Z`). A Action "Skill release" cria a release no GitHub e anexa o `syllabook.zip`. Não crie a release à mão: a Action falha quando a release já existe.
3. Se `skills/syllabook/assets/library/` mudou, atualize o [modelo de biblioteca](https://github.com/Joshpcbrrj/syllabook-library): clone-o, rode `python tools/sync_template.py <clone>` e depois faça o commit e envie o clone.

## Regras gerais

- Respeite o [Código de Conduta](CODE_OF_CONDUCT.pt-BR.md).
- Não envie trechos copiados de livros, cursos ou documentação de terceiros, além de citações curtas com a fonte.
- Não envie dados pessoais (seus ou de outras pessoas) em issues, commits ou arquivos.
- Ao contribuir, você concorda que o conteúdo é licenciado sob [CC BY-SA 4.0](LICENSE) e o código sob [MIT](LICENSE-CODIGO).
