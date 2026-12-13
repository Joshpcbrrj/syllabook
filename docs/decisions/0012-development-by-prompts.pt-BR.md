<!-- translation-of: 0012-development-by-prompts.md sha256:7c7b7a842ff7 -->
# 12. Desenvolvimento por prompts guardados no repositório

[English](0012-development-by-prompts.md) | **Português**

**Situação:** aceita · **Origem:** `prompts/README.md`, pedido do dono em 13/12/2026

## Contexto

A reconstrução de novembro de 2026 foi guiada por um plano longo (`plano/`) e por notas para retomar uma conversa. O trabalho de um agente de IA precisa, em cada sessão, do contexto certo, de um objetivo verificável, de limites e de um jeito de provar que terminou; um plano que vive no histórico da conversa ou no Notion perde isso entre uma sessão e outra. O outro projeto do dono, o SkillHNotes (`Joshpcbrrj/projeto-palavras`), já trabalha assim.

## Decisão

O repositório é a única fonte do trabalho planejado. O `CLAUDE.md` guarda as regras que toda mudança segue. Cada trabalho é um arquivo de prompt em `prompts/`, pequeno o bastante para um pull request revisável, executado numa sessão nova (`Execute o prompt prompts/NN-nome.md`), com um contrato de execução comum e um modelo fixo. Uma rodada de planejamento (`prompts/planejamento/`: auditoria, decisões do dono e um ciclo depois de cada prompt) mantém detalhados só os próximos prompts. O Notion guarda só o resumo e a lista de conferência do dono. Esses arquivos são internos e escritos em português, como o `plano/` era, então não têm versão em inglês (exceção à decisão 8).

## Consequências

Qualquer sessão retoma o trabalho só pelos arquivos. O pull request de cada prompt o marca como feito e o move para `prompts/feitos/`; um teste confere que a fila e os arquivos batem. O roteiro até a 1.0 do `plano/V1.md` virou os prompts 01 a 08.
