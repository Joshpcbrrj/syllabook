# PLANEJAMENTO 02 — Decisões do dono do projeto

- [ ] Feito

```txt
Escopo: levar ao dono as perguntas do diagnóstico, uma de cada vez, e registrar as respostas: em docs/decisions/ (o que vira regra do projeto), em saidas/02-decisoes.md (o resumo, com o que ficou adiado) e na fila (prompts novos ou ajustes nos existentes). Sem mudar a skill, os scripts nem os testes. Notion só com autorização (passo 5).

Contexto: Projeto Syllabook. O planejamento 01 gravou saidas/01-diagnostico.md, com as perguntas para o dono. As ideias do Notion estão em contexto/notion-syllabook-2026-12-13.md. A fila atual vai até a v1.0 (prompts 01 a 08) e a 1.0 promete book.yaml e library.yaml compatíveis em toda a 1.x.

Tarefa: Transformar as ideias e as lacunas do diagnóstico em decisões registradas e numa fila ajustada.

## 1. Ler antes
- saidas/01-diagnostico.md inteiro; prompts/README.md; docs/decisions/README.md; CLAUDE.md.

## 2. Perguntar (uma pergunta por vez)
- Usar a ferramenta de perguntas com opções, a recomendada primeiro, e o motivo em uma linha. Começar pelas que mudam o formato ou a estrutura da biblioteca (precisam vir antes do prompt 04, que congela a skill, e da promessa da 1.x): pastas por tema e nomes de trilha (ideia 3), conceitos primeiro × projeto contínuo (ideia 4), questões no Notion (ideias 1 e 5), a pergunta do fim da publicação (ideias 2 e 6), Codex (ideia 7).
- Depois, as lacunas de qualidade do diagnóstico que não estão no prompt 03.
- Não decidir pelo dono. "Adiar" é uma resposta válida: registrar com o gatilho que reabre a questão.

## 3. Registrar
- Cada decisão que muda uma regra do projeto vira um registro novo em docs/decisions/ (contexto, decisão, consequências), em inglês e em português com o `stamp`, e entra na tabela dos dois README de decisões. Registro que muda um anterior diz qual substitui.
- saidas/02-decisoes.md: cada pergunta, a resposta, o registro criado (ou "sem registro, só fila") e o que ficou adiado.
- Atualizar contexto/notion-syllabook-2026-12-13.md? Não: é cópia datada. A situação de cada ideia fica no 02-decisoes.md.

## 4. Ajustar a fila
- Ideia aceita para antes da v1.0: um prompt novo no padrão (_modelo.md) e na posição certa da "Ordem", ou um bloco "Ajuste…" no prompt que muda (que o ciclo 05 incorpora depois).
- Ideia aceita para depois da v1.0: uma linha no "Horizonte" do prompts/README.md.
- Conferir que nenhum prompt da fila contradiz uma decisão nova.

## 5. Notion (só com autorização)
Mostrar ao dono o texto que mudaria na página do Syllabook (situação de cada ideia, decisões novas, próximo prompt) e gravar só se ele aprovar.

## Validação
`pytest --cov` e `python tools/translation.py check` passam (os registros novos são páginas bilíngues). Cada pergunta do 01 tem resposta ou "adiado" no 02-decisoes.md.

## Git
- Branch: `docs/planejamento-diagnostico-e-decisoes` (a mesma do 01).
- Commits: `docs: add the planning diagnosis` (o arquivo do 01) e `docs: record the owner's decisions and adjust the prompt queue`.
- Marcar "Feito" no 01 e no 02 e no README do planejamento; os dois ficam nesta pasta (não vão para feitos/, como no SkillHNotes).
- PR com o template. Não fazer push sem autorização.

## Relatório final
As decisões em uma linha cada, os registros criados, o que mudou na fila e o próximo prompt a executar.
```
