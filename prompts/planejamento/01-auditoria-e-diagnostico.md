# PLANEJAMENTO 01 — Auditoria e diagnóstico (só leitura)

- [ ] Feito

> **Ajuste (18/12/2026, decisão 1 da [descoberta](contexto/descoberta-2026-12-18.md)):** a descoberta é insumo deste prompt. Atualizar os números do "Contexto" (medição de 18/12: 673 testes, 6 pulados, 97,94%, mínimo de 97%), partir dos itens 1 a 11 dela em vez de redescobri-los e rodar o `cartographer:map --readonly` (passo 3). Pré-condição: o G1 mesclado. Incorporar este bloco ao corpo antes de executar (contrato, item 3).

```txt
Escopo: entender o projeto real antes de qualquer decisão. Só leitura: o único arquivo que este prompt grava é prompts/planejamento/saidas/01-diagnostico.md. Fica para depois: as decisões (planejamento 02) e qualquer mudança na skill, nos scripts, na documentação ou no Notion (fila).

Contexto: Projeto Syllabook, versão 0.4.3-dev na main. A reconstrução de nov/2026 terminou com 8 livros publicados na biblioteca real; o roteiro até a v1.0 (plano/V1.md, fases A a E) foi reescrito como a fila do prompts/README.md em 13/12/2026, junto com o CLAUDE.md e a Decisão 12. Este prompt substitui os prompts 1 e 2 de auditoria do Notion (contexto/originais/), sem o que eles tinham de execução: decidir é do 02, executar é da fila. Medição de 13/12/2026 (WSL, Python 3.12, e a CI de 28/11): 648 testes, 646 passam e 2 são pulados no Linux (Pillow não está no requirements-dev.txt), cobertura de ramos 96,26% (mínimo 95%).

Tarefa: Fazer a auditoria do repositório, da skill, dos testes e da biblioteca, cruzar com as ideias do Notion, e gravar o relatório que o 02 usa para as decisões.

## 1. Ler antes
- CLAUDE.md, prompts/README.md (contrato e "Ordem"), prompts/planejamento/README.md ("Fontes e confiabilidade"), docs/decisions/README.md e os 12 registros, docs/testing.md, evals/README.md, CONTRIBUTING.md.
- plano/V1.md inteiro (o roteiro que virou a fila) e, em plano/PLANO.md, só as seções 2 (decisões), 17 (fases), 19 (fora do escopo) e 22 (idiomas).
- contexto/notion-syllabook-2026-12-13.md e contexto/originais/.
- skills/syllabook/SKILL.md inteiro; dos modes/ e references/, só o índice (títulos) e o que o passo 4 pedir. Não ler os pilotos um por um.

## 2. Estado do repositório (sem alterar nada)
- Branch, commit, alterações locais e arquivos não rastreados (`git status`, `git log -10`). Não fazer fetch, pull, checkout, reset nem stash.
- Rodar `pytest --cov -rs` e `ruff check .` (só leitura: não grava nada fora de .coverage e caches ignorados). No Windows, rodar também no WSL 2 (os testes de workflow precisam de bash; pôr o bin do ambiente no PATH, senão zensical e shellcheck são pulados). Anotar os números: testes, pulados e por quê, cobertura total e por arquivo.
- Releases (`gh release list`), última execução da CI (`gh run list -L 3`), issues e PRs abertos.

## 3. Mapa da skill e dos scripts
- Rodar `/cartographer:map --readonly` (grava em ~/.cartographer/, fora do repositório). Não rodar `/cartographer:audit`.
- Tamanho de cada arquivo de instruções (SKILL.md, cada modo, cada referência, em linhas e KB) e o que cada passo do fluxo lê: onde há risco de contexto demais, instrução repetida em dois arquivos ou regra que contradiz outra. Para cada repetição, dizer se ela é proposital (a regra precisa estar no passo em que é usada) antes de sugerir tirar.
- Para cada script: o que faz, quem o chama (modo, passo), testes que o cobrem e as linhas sem cobertura (passo 2), separando o que é caminho de erro raro do que é regra sem teste.

## 4. Diagnóstico de qualidade (régua: SkillHNotes)
Comparar, citando arquivos, com o projeto-palavras (CLAUDE.md, prompts/README.md, codecov.yml, vitest.config.js, .github/workflows/): governança (CLAUDE.md, decisões, contrato de prompts), CI (lint, testes, matriz, segurança: CodeQL, revisão de dependências, versões fixas), cobertura (total, por módulo, linhas novas), avaliações de comportamento (o que cobrem, quando rodaram pela última vez, com que modelo e resultado), documentação bilíngue e a promessa de compatibilidade da 1.0. Para cada lacuna: risco, custo e se já há prompt na fila que a trata (o 03, adiantado e já feito, tratou a CI: medir a CI nova e dizer o que ainda falta). Não propor o que o projeto decidiu não ter (Decisões 3 e 11, por exemplo) sem dizer qual decisão mudaria.

## 5. Biblioteca real e livros
- Na biblioteca (repositório e site), sem alterar nada: os 8 livros, a pasta de cada um, a trilha, o EPUB na release `epubs`, a cópia no Notion (`notion_url`).
- Livros em andamento (Violão do zero, nos pilotos e no `handoff`) e os achados para o modo 5 (plano/V1.md, fase B). Não rodar `book.py review` aqui: é o prompt 02 da fila.
- Tabela: livro, perfil, modo (criado, aprimorado, traduzido), versão da skill que o fez, situação (publicado, em andamento, bloqueado) e o que falta.

## 6. Cruzamento com o Notion
- Abrir a página do Syllabook no Notion e comparar com a cópia em contexto/. O que for novo entra marcado "só no Notion". Página que não abrir: registrar e seguir com a cópia.
- Para cada ideia: Implementada e testada / Parcial (o que falta) / Nova / Conflita (com qual decisão, regra ou avaliação) / Depende de pesquisa. Indicar o impacto na promessa de compatibilidade da 1.x (book.yaml, library.yaml, estrutura da biblioteca) e se precisa ser decidida antes do prompt 04 (skill congelada).
- Codex: conferir, com fonte oficial aberta na sessão, o que o Codex lê hoje (AGENTS.md, skills no padrão Agent Skills) e o que mudaria na skill; sem fonte, marcar como hipótese.

## 7. Processo
Em no máximo uma página: a fila nova (prompts 01 a 08) cobre tudo o que o plano/V1.md tinha? Algum item se perdeu? Os critérios de cada prompt são verificáveis? Onde está o risco de continuidade entre sessões (memória "retomada", handoff de livros)?

## 8. Relatório (o único arquivo gravado)
Gravar prompts/planejamento/saidas/01-diagnostico.md com: estado do repositório e números dos testes; fontes consultadas e limitações de acesso; mapa (com o caminho dos diagramas do cartographer); diagnóstico das instruções da skill; cobertura por script; lacunas de qualidade com risco e custo; tabela dos livros; tabela das ideias do Notion; avaliação do processo; riscos; perguntas para o dono (insumo do 02), cada uma com opções e uma recomendação. Marcar o que é fato confirmado, inferência e recomendação.

## Validação
O relatório responde aos oito passos, cita arquivos e diferencia fato de hipótese. `git status` mostra só o arquivo novo em saidas/.

## Git
Não commitar ainda: o 02 continua na mesma branch, `docs/planejamento-diagnostico-e-decisoes`, criada aqui a partir da main atualizada.

## Relatório final (na conversa)
Resumo em até 15 linhas, as limitações de acesso e a lista de perguntas para o 02.
```
