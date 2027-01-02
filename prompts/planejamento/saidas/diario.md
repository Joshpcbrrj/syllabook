# Diário dos ciclos

Uma entrada por execução do [ciclo 05](../05-ciclo-validar-e-replanejar.md), depois de cada prompt da fila mesclado, da mais antiga para a mais nova.

## 19/12/2026 — Ciclo 01 (prompt 01, defeitos das traduções)

- **Prompt:** [01 — Defeitos que as traduções revelaram](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/prompts/feitos/01-defeitos-das-traducoes.md), PR #14, mesclado em 19/12/2026 (commit `06fbf85`). Versão 0.4.3-dev.
- **Validação (main em `06fbf85`, Windows, Python 3.12):** `pytest --cov -rs` com 700 aprovados e 4 pulados (testes de workflow, que precisam de bash), cobertura total de 97,97% (mínimo de 97%); `audit.py`, `book.py`, `facts.py` e `common.py` em 100%. `ruff check .`, `actionlint`, `translation.py check` e `instructions.py --check` limpos. As 10 verificações do PR e os workflows "Kit tests" e "CodeQL" do commit na `main` aprovados.
- **PR × prompt:** A1 (datas), A2 (`status` na tradução fiel) e A3 (enchimento entre aspas) feitos, com 14 casos novos (7 vistos falhando antes). Foi além: A1 pega também as datas que se leem dos dois jeitos (`06/05/1949`), não só as de dia primeiro. A proposta en-US × en-GB ficou sem campo novo no `book.yaml` (o `language` já aceita `en-GB`).
- **O que funcionou:** os casos reais copiados para testes; rodar o `audit.py` nos livros da biblioteca, só para leitura, deu a linha de base que o prompt 02 usa.
- **O que surpreendeu:** a correção à mão das datas do cap. 6 do From Gears to AI é anterior ao primeiro commit do livro, então não está no histórico; a prova teve de ser numa cópia com a data original. A regra nova achou 3 datas ambíguas ainda no texto (caps. 10 e 11).
- **Ajustar:** sobras de um prompt ("para um `fix/` depois") precisam de destino na fila no ciclo seguinte, senão se perdem. Aqui, o dono pôs o defeito en-GB no prompt 02.
- **Pendências:**
  - Avaliação 13 (traduzir): o `TRANSLATE.md` mudou; roda no prompt 04, com a suíte (paga, sem autorização aqui).
  - `checked_dates` lê datas numéricas de livro en-GB com o mês primeiro: entra no prompt 02 (decisão do dono, 19/12/2026).
  - As 3 datas ambíguas do From Gears to AI (`1/9/2007`, cap. 10; `8/1/2024`, cap. 11, duas vezes): candidato a "erro de fato que engana o leitor" no prompt 02.
- **Próximo prompt preparado:** [02 — Conferir a biblioteca real](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/prompts/feitos/02-conferir-a-biblioteca-real.md): o bloco "Ajuste" da âncora com emoji entrou no corpo, a linha de base do prompt 01 entrou no contexto, o defeito en-GB virou item "Decidido" e as datas ambíguas entraram em "Parar e perguntar". Caminhos conferidos na `main` de hoje.
- **Notion:** página do Syllabook atualizada com autorização do dono (momento atual, prompt 01 na lista de conferência e no histórico, próximo prompt).

## 19/12/2026 — Ciclo 02 (prompt 02, conferir a biblioteca real)

- **Prompt:** [02 — Conferir a biblioteca real](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/prompts/feitos/02-conferir-a-biblioteca-real.md), PRs #16 (revisão da biblioteca e três correções) e #17 (âncoras de títulos), mesclados em 19/12/2026 (commit `afca2a6`). Versão 0.4.3-dev.
- **Validação (main em `afca2a6`, Windows, Python 3.12):** `pytest --cov -rs` com 710 aprovados e 4 pulados (testes de workflow, que precisam de bash), cobertura total de 97,97% (mínimo de 97%); `audit.py`, `book.py`, `facts.py` e `common.py` em 100%. `ruff check .`, `actionlint`, `translation.py check` e `instructions.py --check` limpos. As 10 verificações de cada PR e os workflows "Kit tests" e "CodeQL" do commit na `main` aprovados.
- **PR × prompt:** tudo o que era "Decidido" foi feito: os 8 livros na tabela ([02-achados-para-o-modo-5.md](02-achados-para-o-modo-5.md)), a biblioteca sem mudança, o en-GB com `MONTH_FIRST` (só `en` e `en-US` leem o mês primeiro) e a âncora num `fix/` próprio. Foi além: dois defeitos que a revisão revelou, o nome do site sem a primeira letra ("iblioteca-syllabook") e o `book.py review` sem os avisos do `book.py validate`. As datas ambíguas do From Gears to AI ficaram sem errata (decisão do dono: mês por extenso no modo 5).
- **O que funcionou:** rodar a revisão numa cópia da biblioteca, fora dos dois repositórios; reproduzir a âncora com um build de verdade (Zensical e pandoc) antes de corrigir; separar a âncora num PR próprio, mesclado depois do #16.
- **O que surpreendeu:** a revisão achou mais defeitos da skill (três) do que dos livros; a nota da âncora com emoji já estava resolvida no site desde 27/11, mas o mesmo assunto escondia dois defeitos novos (acentos no site, hífen do GitHub no EPUB); o `book.py review` não mostrava avisos de meta fraca que já se conheciam.
- **Ajustar:** a ferramenta que resume (o `review`) precisa mostrar tudo o que as ferramentas que ela chama acusam; quando um prompt divide o trabalho em dois PRs, o diário cita os dois.
- **Pendências:**
  - O site publicado ainda mostra "iblioteca-syllabook" até a próxima publicação da biblioteca (no fluxo normal, sem ação à parte).
  - Limite conhecido do EPUB: link para um título repetido em outro capítulo vai para o primeiro (nenhum livro publicado tem esse link).
  - Avaliação 13 (traduzir), do prompt 01, continua para o prompt 04.
- **Próximo prompt preparado:** [Q1 — Qualidade (1/2), CI](https://github.com/Joshpcbrrj/syllabook/blob/b4acc49f011b22821c985740b45662cb1c5a047d/prompts/feitos/Q1-qualidade-1-2-ci.md), escrito no padrão a partir da linha da "Ordem" e das decisões 6 da descoberta e 9, 11, 16 e 17 do planejamento 02. Medições de hoje no contexto: o `ruff format` reformataria 49 a 51 arquivos (cerca de 7.100 linhas de diff com aspas simples); linhas cobertas só no Windows ou só no Linux pesam na escolha de onde rodar o `patch_coverage.py`. Caminhos conferidos na `main` de hoje.
- **Notion:** página do Syllabook atualizada com autorização do dono (ver o relatório da sessão).
