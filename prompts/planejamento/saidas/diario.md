# Diário dos ciclos

Uma entrada por execução do [ciclo 05](../05-ciclo-validar-e-replanejar.md), depois de cada prompt da fila mesclado, da mais antiga para a mais nova.

## 19/12/2026 — Ciclo 01 (prompt 01, defeitos das traduções)

- **Prompt:** [01 — Defeitos que as traduções revelaram](../../feitos/01-defeitos-das-traducoes.md), PR #14, mesclado em 19/12/2026 (commit `06fbf85`). Versão 0.4.3-dev.
- **Validação (main em `06fbf85`, Windows, Python 3.12):** `pytest --cov -rs` com 700 aprovados e 4 pulados (testes de workflow, que precisam de bash), cobertura total de 97,97% (mínimo de 97%); `audit.py`, `book.py`, `facts.py` e `common.py` em 100%. `ruff check .`, `actionlint`, `translation.py check` e `instructions.py --check` limpos. As 10 verificações do PR e os workflows "Kit tests" e "CodeQL" do commit na `main` aprovados.
- **PR × prompt:** A1 (datas), A2 (`status` na tradução fiel) e A3 (enchimento entre aspas) feitos, com 14 casos novos (7 vistos falhando antes). Foi além: A1 pega também as datas que se leem dos dois jeitos (`06/05/1949`), não só as de dia primeiro. A proposta en-US × en-GB ficou sem campo novo no `book.yaml` (o `language` já aceita `en-GB`).
- **O que funcionou:** os casos reais copiados para testes; rodar o `audit.py` nos livros da biblioteca, só para leitura, deu a linha de base que o prompt 02 usa.
- **O que surpreendeu:** a correção à mão das datas do cap. 6 do From Gears to AI é anterior ao primeiro commit do livro, então não está no histórico; a prova teve de ser numa cópia com a data original. A regra nova achou 3 datas ambíguas ainda no texto (caps. 10 e 11).
- **Ajustar:** sobras de um prompt ("para um `fix/` depois") precisam de destino na fila no ciclo seguinte, senão se perdem. Aqui, o dono pôs o defeito en-GB no prompt 02.
- **Pendências:**
  - Avaliação 13 (traduzir): o `TRANSLATE.md` mudou; roda no prompt 04, com a suíte (paga, sem autorização aqui).
  - `checked_dates` lê datas numéricas de livro en-GB com o mês primeiro: entra no prompt 02 (decisão do dono, 19/12/2026).
  - As 3 datas ambíguas do From Gears to AI (`1/9/2007`, cap. 10; `8/1/2024`, cap. 11, duas vezes): candidato a "erro de fato que engana o leitor" no prompt 02.
- **Próximo prompt preparado:** [02 — Conferir a biblioteca real](../../feitos/02-conferir-a-biblioteca-real.md): o bloco "Ajuste" da âncora com emoji entrou no corpo, a linha de base do prompt 01 entrou no contexto, o defeito en-GB virou item "Decidido" e as datas ambíguas entraram em "Parar e perguntar". Caminhos conferidos na `main` de hoje.
- **Notion:** página do Syllabook atualizada com autorização do dono (momento atual, prompt 01 na lista de conferência e no histórico, próximo prompt).
