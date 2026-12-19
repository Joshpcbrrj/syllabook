# PROMPT 02 — Conferir a biblioteca real (antiga fase B)

- [ ] Feito

> **Ajuste (19/12/2026, [planejamento 02](planejamento/saidas/02-decisoes.md), pergunta 15):** investigar a nota do *Docker do zero* ("âncora de título com emoji difere entre GitHub e Zensical (problema da skill a investigar)"): reproduzir com um título com emoji no livro de exemplo e, se for defeito da skill, abrir um PR `fix/...` próprio com teste (contrato, item 7). Incorporar este bloco ao corpo antes de executar (contrato, item 3).

```txt
Escopo: rodar a revisão da skill nos 8 livros da biblioteca real, com as regras de hoje, e separar o que é defeito da skill (corrigido aqui, com teste) do que é problema do livro (anotado para o modo 5, depois da v1.0). Os livros não são alterados. Fica para depois: refazer os livros com o modo 5 (Horizonte do prompts/README.md).

Contexto: Projeto Syllabook. Biblioteca real `biblioteca-syllabook` (D:\01 - DEV\Github\biblioteca-syllabook): 3 livros criados, 3 aprimorados, 2 traduzidos, com site e release `epubs`. Decisão do dono, 28/11/2026: os livros antigos não recebem errata agora; um erro de fato que engana o leitor (data, nome) é levado ao dono. Achados que já existiam (plano/V1.md, "Achados para o modo 5"): Docker do zero com 71 avisos antigos de linha longa e meta fraca no cap. 5; Git e GitHub essencial com 10 avisos de linha longa; Docker Compose na prática com meta fraca no cap. 7.

Tarefa: Saber, com as regras corrigidas no prompt 01, o que cada livro publicado precisa e se a skill ainda tem defeitos.

## 1. Pré-condições
- Prompt 01 mesclado; a biblioteca local atualizada (`git pull` lá, sem alterar nada).

## 2. Levantamento antes de editar
- skills/syllabook/modes/REVIEW.md e `book.py review` (o que ele roda e o formato da saída).
- library.yaml e os book.yaml dos 8 livros.

## 3. O que muda
- **Decidido:** `book.py review` em cada livro, numa cópia temporária fora dos dois repositórios. Tabela: livro, erros, avisos por tipo, o que é antigo (já conhecido) e o que é novo.
- **Decidido:** cada achado vai para uma de três listas: defeito da skill (corrigir com teste, como no prompt 01, neste PR ou num `fix/` próprio se for grande); problema do livro (prompts/planejamento/saidas/02-achados-para-o-modo-5.md); erro de fato que engana o leitor (perguntar ao dono se vale errata já).
- **Decidido:** no site publicado, os 8 livros na página inicial, as trilhas certas, a busca funcionando e os 8 EPUBs na release `epubs`. Anotar o que divergir.

## 4. Testes
Para cada defeito da skill: o teste que falha antes da correção.

## 5. Critérios de aceitação
- Os 8 livros têm linha na tabela; nenhum arquivo da biblioteca mudou (`git status` limpo lá).
- saidas/02-achados-para-o-modo-5.md existe e o "Horizonte" do prompts/README.md aponta para ele.

## 6. Parar e perguntar
- Erro de fato que engana o leitor.
- Defeito da skill que muda uma regra das instruções (vai para avaliação no prompt 04).

## 7. Documentação
CHANGELOG, se houver correção na skill.

## Validação
`pytest --cov`, `ruff check .`. Mostrar a tabela e o `git status` da biblioteca.

## Git
- Branch: `fix/conferir-biblioteca-real` (ou `docs/...` se não houver correção na skill).
- Commit: `docs: review the published library with the current rules` (e um `fix:` por defeito corrigido).

## Relatório final (além do contrato)
A tabela dos livros e os defeitos corrigidos, para o prompt 04 saber quais avaliações rodar.
```
