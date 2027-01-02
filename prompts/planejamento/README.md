# Planejamento do Syllabook

Rodada que vem **antes da fila** do [prompts/README.md](../README.md). Ela confere o projeto real, leva as ideias do Notion para dentro do repositório como decisões (ou as descarta) e deixa a fila pronta, sem reescrever tudo de uma vez. Mesmo modelo do SkillHNotes (`projeto-palavras/prompts/planejamento/`), em tamanho menor: a arquitetura do Syllabook já está registrada em `docs/decisions/` e não precisa de uma etapa própria.

```
01 Auditoria e diagnóstico (só leitura) ─┐
02 Decisões do dono do projeto ──────────┘ planejar
   ↓
01 da fila → 05 Ciclo: validar e replanejar → 02 da fila → 05 → …
```

- A fila detalha só os próximos prompts. O que vem depois da v1.0 fica no "Horizonte" do `prompts/README.md`, sem prompt pronto.
- Depois de cada prompt da fila mesclado, o [05](05-ciclo-validar-e-replanejar.md) valida o resultado, registra o que se aprendeu e ajusta o próximo prompt. É o único prompt que se repete.

## Ordem

- [x] [01 — Auditoria e diagnóstico (só leitura)](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/prompts/planejamento/01-auditoria-e-diagnostico.md)
- [x] [02 — Decisões do dono do projeto](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/prompts/planejamento/02-decisoes-do-dono.md)
- [ ] [05 — Ciclo: validar e replanejar](05-ciclo-validar-e-replanejar.md) (depois de cada prompt da fila)

Para executar: abrir uma **sessão nova** do Claude Code na raiz do repositório e pedir `Execute o prompt prompts/planejamento/NN-nome.md`. Uma sessão por prompt. Cada prompt grava o resultado em [saidas/](saidas/), para que o próximo não dependa do histórico da conversa.

## Pastas

- [contexto/](contexto/): a descoberta de 18/12/2026 (usada pelo S1 e pelo S2) e a decisão dos dois repositórios (usada pelo R1). **Não são prompts.** Cada arquivo sai com o último prompt que o usa.
- [saidas/](saidas/): as decisões do dono, os achados dos livros, o diário dos ciclos e os artefatos que o dono precisa aprovar (demos, roteiros de vídeo).

## Fontes e confiabilidade

Os prompts citam as fontes abaixo por nome; os endereços ficam só aqui.

**Ordem de autoridade** (orientação, não dispensa conferir):

1. Código da `main` local deste repositório: o estado real. A release publicada pode estar atrás.
2. `CLAUDE.md` e `docs/decisions/`: regras e decisões aprovadas.
3. `prompts/README.md` e a fila: ordem e histórico do trabalho planejado.
4. `CHANGELOG.md`, `docs/` e `evals/README.md`: o que foi feito e como se testa.
5. `evals/pilotos/`: os testes que explicam o porquê de muitas regras. O [plano da reconstrução](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/plano/PLANO.md) (nov/2026) fica no histórico do git.
6. A biblioteca real (`biblioteca-syllabook`): o resultado da skill nos livros publicados.
7. `contexto/` e o Notion: visão e propostas, nunca requisito sem decisão registrada.
8. Guias de método: como conduzir o trabalho, não o que a skill faz.

Quando duas fontes divergirem: citar as duas, dizer qual é mais recente, explicar o impacto e levar ao dono se houver decisão em jogo.

**Notion do dono do projeto.** Um link não prova acesso: confirmar que o conteúdo abriu; se não abrir, registrar a limitação e não deduzir o conteúdo.

- Syllabook (visão, ideias e lista de conferência): https://app.notion.com/p/435345e2044380f9b18df6a4e6da2bd6
- SkillHNotes (padrão de organização da página): https://app.notion.com/p/42e345e2044381afb123fcba00591bd5

**Repositórios:**

- Este: https://github.com/Joshpcbrrj/syllabook.
- Biblioteca real: https://github.com/Joshpcbrrj/biblioteca-syllabook, site em https://joshpcbrrj.github.io/biblioteca-syllabook/.
- Modelo de biblioteca: https://github.com/Joshpcbrrj/syllabook-library.
- Padrão de referência (SkillHNotes): https://github.com/Joshpcbrrj/projeto-palavras (`CLAUDE.md`, `prompts/README.md`, `prompts/planejamento/`, `demo/`, `codecov.yml`, `.github/workflows/`).

**Guias de método** (página "Estudo e dicas de engenharia de prompts e bons padrões de desenvolvimento com IA", no Notion do SkillHNotes):

- Página de estudo: https://app.notion.com/p/435345e2044381c68a29cf07cb58a945
- 7. Modelos de prompt prontos: https://app.notion.com/p/435345e20443819191ceee07a2c27c7c
- 9. Checklist antes de enviar um prompt: https://app.notion.com/p/435345e2044381f598bdf63fda8944b9
