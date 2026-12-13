# Prompts de auditoria do Notion (originais, 13/12/2026)

Cópia dos três prompts da página "Prompts para auditoria do app que peguei no Google", subpágina do Syllabook no Notion, como estavam em 13/12/2026. **Não executar:** os planejamentos [01](../../01-auditoria-e-diagnostico.md) e [02](../../02-decisoes-do-dono.md) os substituem. O que mudou e por quê está no fim.

## Prompt 1: Descoberta, Inventário e Leitura das Fontes (Modo Leitura)

```markdown
Atue como arquiteto de software sênior, engenheiro de contexto e especialista em plugins/skills do Claude Code.

Estamos iniciando uma auditoria técnica, documental e de produto do projeto **Syllabook**, usando como referência de padrão o ecossistema **SkillHNotes**.

### Fontes a consultar (nesta ordem)
1. **Repositório principal (Syllabook):** inspecione a estrutura geral, `README.md`, `CHANGELOG.md`, `pyproject.toml`, `.claude-plugin/`, `skills/syllabook/`, `docs/`, `evals/`, `tests/`, `tools/`, a pasta temporária `plano/` e **todos os livros, rascunhos ou arquivos de biblioteca de teste pendentes** no repositório (ou referenciados nele).
2. **Página do Notion (Syllabook):** acesse e leia integralmente `https://app.notion.com/p/josuebalmeida/App-Sylabook-435345e2044380f9b18df6a4e6da2bd6` e eventuais subpáginas.
3. **Referência de padrão técnico, documental e de prompts (SkillHNotes):**
   - **Repositório local:** `D:\01 - DEV\Github\projeto-palavras` — inspecione `CLAUDE.md`, `DECISOES.md`, `docs/FORMATO-CADERNO.md`, `prompts/README.md`, `.github/workflows/` e a organização de `tests/` para absorver o padrão de documentação, rigor de testes, divisão de prompts e esquema de Cadernos.
   - **Página do Notion (SkillHNotes):** acesse e leia `https://notion.com` (e subpáginas principais, se acessíveis) para absorver o padrão de síntese, organização de tópicos e documentação de processos.
4. **Referências metodológicas no Notion (se acessíveis):**
   - `Guia de Padrões para Bons Prompts e Engenharia de Contexto em Agentes de Programação`
   - `Manual prático — Como conduzir um projeto real com agentes de programação`

### Regras de execução
- **Modo estritamente analítico:** NÃO altere arquivos, NÃO execute scripts que modifiquem o ambiente, NÃO instale pacotes e NÃO faça commits.
- **Leitura em duas fases:** primeiro mapeie a árvore de arquivos e o estado do Git (`status`, `branch`, commits recentes); depois leia os arquivos críticos e as páginas do Notion.
- **Proteção de contexto:** no repositório do SkillHNotes, leia apenas os arquivos-chave de arquitetura, decisões, testes e organização de prompts listados acima (não leia dezenas de prompts antigos individuais).
- **Rigor de evidências:** se alguma página do Notion não estiver acessível, registre a limitação explicitamente sem deduzir seu conteúdo.

### Entregável desta etapa
Apresente apenas um **Mapa de Inventário e Estado Atual** contendo:
1. Confirmação das fontes acessadas (Syllabook, SkillHNotes e Notion).
2. Resumo da arquitetura atual da skill (`skills/syllabook/`), dos scripts Python (`epub/`, `tools/`) e da suíte de validação (`tests/` e `evals/`).
3. **Inventário dos livros de teste pendentes:** lista de cada livro/rascunho encontrado (ex: trilha Git, Docker, Docker Compose, WSL ou outros), informando o que já está pronto, o que falta e se está bloqueado.
4. Síntese dos padrões aprendidos com o **SkillHNotes** (documentação, qualidade de testes e estrutura de prompts) que servirão de régua para a auditoria.
5. Situação do plano temporário em `plano/` e divergências iniciais entre código, documentação e Notion.

Ao concluir, **pare e aguarde** minha confirmação antes de avançar para o diagnóstico.
```

## Prompt 2: Diagnóstico Técnico, Qualidade da Skill e Novas Ideias (Modo Análise)

```markdown
Com base no inventário e nos padrões levantados na etapa anterior, realize a auditoria profunda do **Syllabook** cobrindo estas 6 frentes:

1. **Padrão de Engenharia de Skills (Claude):**
   - Avalie a clareza, modularidade e tamanho dos arquivos de instrução em `skills/syllabook/` (risco de perda de contexto, instruções redundantes ou ambíguas).
   - Verifique se os fluxos de interação (criação de livro, melhoria de material, tradução, continuação de trilha e revisão) possuem critérios claros de parada e aprovação humana.
2. **Qualidade Técnica e Testes (Régua SkillHNotes):**
   - Compare o rigor de engenharia do Syllabook com o padrão do **SkillHNotes**: cobertura e qualidade dos scripts em `tests/`, eficácia das avaliações comportamentais em `evals/`, esteira de CI (`.github/workflows/`) e presença de arquivos de governança (`CLAUDE.md`, registro formal de decisões).
   - Identifique débitos técnicos, arquivos obsoletos (incluindo o que ainda resta em `plano/`) e inconsistências na documentação bilíngue (EN / PT-BR).
3. **Cruzamento Código vs. Notion:**
   - Compare o que está implementado no repositório com a visão e as ideias registradas na página `App-Sylabook` do Notion.
   - Classifique cada funcionalidade entre: *Implementada e testada*, *Parcial*, *Apenas documentada* ou *Ideia pendente de decisão*.
4. **Oportunidades de Evolução e Sinergia entre Projetos:**
   - Avalie a viabilidade técnica de exportar capítulos/exercícios do Syllabook diretamente para o formato de Caderno JSON do **SkillHNotes** (respeitando `docs/FORMATO-CADERNO.md`).
   - Avalie o esforço e a estrutura necessária para criar uma camada de compatibilidade com **OpenAI Codex (`AGENTS.md`)**.
   - Proponha refinos funcionais alinhados à filosofia do projeto.
5. **Reestruturação Documental e Fila de Prompts:**
   - Proponha a nova estrutura da página `App-Sylabook` no Notion espelhando o padrão de síntese, checklists e organização do **SkillHNotes**.
   - Decomponha as melhorias necessárias em uma **fila de prompts atômicos, sequenciais e verificáveis** (seguindo os padrões do Guia de Engenharia de Contexto), indicando objetivo, escopo, restrições e critérios de aceitação de cada um.
6. **Plano de Ação Priorizado e Fila Final de Livros de Teste:**
   - Organize as melhorias técnicas em Curto, Médio e Longo Prazo, indicando arquivos afetados, dependências e decisões que precisam da minha aprovação.
   - **Fila de Livros Pendentes (Etapa Final):** Crie uma fila separada e ordenada para retomar/concluir os livros de teste pendentes (indicando o que é viável resolver automaticamente e o que exige minha entrada), condicionando a execução dessa fila **exclusivamente para depois** que a skill, os scripts e os `evals/` estiverem 100% funcionais e aprovados.

**Restrição:** Continue em modo estritamente analítico, sem alterar nenhum arquivo nem páginas do Notion. Aguarde minha aprovação do plano antes de qualquer execução.
```

## Prompt 3: Reescrita, Limpeza e Sincronização da Documentação (Modo Execução Controlada)

```markdown
Aprovo o diagnóstico e o plano de ação da etapa anterior [ajuste aqui se quiser excluir algum item].

Inicie agora a **execução controlada** das melhorias aprovadas, seguindo esta ordem obrigatória:
1. **Execução atômica da engenharia:** execute uma frente por vez (1. limpeza e governança/decisões; 2. refino das instruções em `skills/syllabook/`; 3. scripts e testes). **Não toque nos livros de teste pendentes antes de concluir e validar esta etapa.**
2. **Engenharia de contexto na skill:** ao editar `skills/syllabook/`, elimine repetições, mantenha cada modo focado, adicione guardrails claros e preserve a compatibilidade com o empacotamento do plugin.
3. **Validação obrigatória do motor:** rode toda a suíte de testes (`pytest` / scripts em `tests/`), valide os `evals/` e confirme que a skill está 100% funcional sem regressões.
4. **Documentação no padrão SkillHNotes:**
   - Atualize `CHANGELOG.md`, `README.md`, `README.pt-BR.md` e os registros formais de decisão do repositório.
   - Atualize a página `App-Sylabook` no Notion seguindo o mesmo padrão estrutural e de síntese da página do **SkillHNotes** (visão geral, status real das funcionalidades, decisões arquiteturais, fila de prompts de evolução e a fila final dos livros de teste).
5. **Fila final de livros de teste (Validação Ponta a Ponta):** somente após confirmar que os passos 1 a 4 estão concluídos, apresente a fila dos livros pendentes pronta para execução e pergunte qual livro devemos processar primeiro como teste real da skill estabilizada.

Ao concluir, apresente o resumo detalhado das alterações feitas e aguarde minha revisão antes de realizar qualquer commit ou release.
```

## O que mudou nos prompts que os substituem

- **Onde está o código:** a pasta local conhecida era a da biblioteca; o código da skill estava só no GitHub. O 01 parte do clone em `D:\01 - DEV\Github\syllabook` e explica os três repositórios (`CLAUDE.md`).
- **Endereços:** o do SkillHNotes era `https://notion.com`, e os dois guias citados ficaram em "Fontes originais (avaliadas)". Os endereços certos ficam só no README do planejamento.
- **O roteiro existente:** os prompts ignoravam o `plano/V1.md` (fases A a E até a v1.0). A fila nova parte dele.
- **Contexto:** "ler todos os livros" estoura o contexto. O 01 usa os metadados e a saída dos scripts; o `book.py review` dos livros é o prompt 02 da fila.
- **Execução separada da análise:** o Prompt 3 juntava governança, refatoração da skill, scripts, documentação e Notion numa execução só. Agora cada item é um prompt e um PR, com o ciclo 05 entre eles.
- **Regras da skill:** "eliminar repetições" sem rodar as avaliações apagaria regras que nasceram de falhas reais dos pilotos. Mudança nas instruções roda a avaliação da parte mudada (`CLAUDE.md`).
- **Critérios verificáveis:** "100% funcional" virou comandos com números (`pytest --cov`, `ruff`, `actionlint`, `translation.py check`, avaliações com votos e custo).
- **Ações de risco:** push, tag, release, Notion e avaliações pagas pedem autorização (`CLAUDE.md`, contrato).
- **Escopo:** o Caderno do SkillHNotes saiu (ninguém pediu); o Codex ficou como pergunta com pesquisa de fonte no 01 e decisão no 02.
- **Papel no início:** "Atue como arquiteto sênior" saiu: o contexto certo faz mais que o papel.
