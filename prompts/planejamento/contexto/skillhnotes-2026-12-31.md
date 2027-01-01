# O que o SkillHNotes tem e o Syllabook pode aproveitar (31/12/2026)

Comparação pedida pelo dono entre o `projeto-palavras` (SkillHNotes, `main` em `2509c57`) e o `syllabook` (`main` em `ea2254a`), com as páginas dos dois projetos no Notion. Como todo arquivo desta pasta, a parte "Propostas" não é requisito: o ciclo 05 leva cada uma ao dono.

## Trazido neste PR

| No SkillHNotes | Aqui | O que mudou na adaptação |
| --- | --- | --- |
| Skills `preparar-pr` e `conferir-merge` (Decisão 123) | `.claude/skills/` e `.agents/skills/`, com `tests/test_project_skills.py` | Comandos do Python, avaliações pagas, tradução com `stamp`, `sync_template.py`, ciclo 05 depois de cada prompt, sem deploy do Pages |
| Mudança pequena com plano curto (Decisão 121c) | Contrato, item 4 | Fica de fora o que mexe nas instruções da skill, no `book.yaml`, no `library.yaml` ou no formato dos livros |
| Revisão em contexto limpo antes do PR (Decisão 122) | Contrato, item 7 | Vale para regra de script e instruções da skill, no lugar de tela e fluxo. Lá, a primeira revisão deu 7 achados, os 7 reais |

## Propostas, na ordem sugerida

| No SkillHNotes | Ganho aqui | Custo e cuidado | Sugestão |
| --- | --- | --- | --- |
| `npm run status:dev`: branch, PR, verificações, último merge e próxima etapa, só leitura | Retomar uma sessão nova, no Claude ou no Codex, sem reler a conversa | Um `tools/status.py` com testes. A lista "Ordem" tem itens sem caixa (Q2, R1, S1), que ele precisa entender | Prompt curto depois do Q2 |
| `npm run doctor`: diagnóstico do ambiente | Avisar sobre pandoc, Zensical, actionlint, `core.hooksPath` e e-mail de commit antes de um teste falhar ou ser pulado | Um script com testes; pode ser um modo do `status.py` | Junto do anterior |
| Seção "Documentation impact" no PR, conferida na CI | Nenhuma mudança de comportamento sem página atualizada | `translation.py` e `test_repo.py` já cobrem parte. Um job novo obrigatório muda a regra "Proteger a main" | Só se um PR esquecer a documentação |
| Prompt executado é apagado, com link para o commit (Decisão 103) | Menos arquivos para o agente ler | Muda o contrato, `tests/test_prompts.py` e os links; hoje são poucos prompts em `feitos/` | Decidir no prompt 06, que já tira o `plano/` do git |
| `CLAUDE.md` com roteiro de leitura por situação e contrato em arquivo próprio (Decisão 96) | Menos texto lido em toda sessão | Mover regras sem perder nenhuma | Decidir no prompt 06 |
| `docs-check`: âncoras dos links | O `test_repo.py` confere o arquivo de destino, não a âncora | Medido hoje: 88 âncoras, nenhuma quebrada | Uma checagem a mais no Q2 |

## Não trazer

- **`version:plan` e `version:apply`:** aqui a versão fica em três lugares, e os testes já cobram.
- **Skills do reshoot no repositório:** o prompt 05 grava o vídeo; decidir nele se ficam.
- **Chrome DevTools MCP:** não adotado lá depois do piloto (Decisão 116).
- **Ferramentas de planejamento (Spec Kit, OpenSpec, Beads, GSD e outras):** recusadas lá por criarem uma segunda fonte ao lado da fila; vale o mesmo aqui.
- **Playwright, axe, CDN e service worker:** são do app no navegador; o Syllabook não tem equivalente.
