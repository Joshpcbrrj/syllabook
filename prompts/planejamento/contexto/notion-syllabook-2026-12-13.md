# Página do Syllabook no Notion: cópia de 13/12/2026

Cópia da seção "Melhorias para a skill" da página do Syllabook no Notion (endereço no [README do planejamento](../README.md)), feita em 13/12/2026. **São propostas do dono, não requisitos:** cada uma é decidida no [planejamento 02](../02-decisoes-do-dono.md). As notas em itálico, depois de cada ideia, foram escritas na análise de 13/12/2026 e são só insumo do 01.

1. O processo de melhora do material no Notion não precisa ter as questões. Quero deixar isso apenas para o livro e para o GitHub Pages.
   *Nota: conflita em parte com a ideia 5 (questões num módulo final no Notion). Hoje o `notion.py` converte o livro inteiro, com as respostas em toggles.*

2. A etapa final da formulação do material deve vir com a pergunta: 1 — Fazer o EPUB local + subir na biblioteca (EPUB + GitHub Pages) + criar ou atualizar o Notion; 2 — Apenas criar na biblioteca do GitHub (EPUB + GitHub Pages). O usuário deve ter a opção do que escolher, lembrando que o foco principal é o EPUB na biblioteca + GitHub Pages.
   *Nota: hoje o final padrão é "GitHub + cópia no Notion" (`plano/PLANO.md` §2, `modes/PUBLISH.md`). Muda a pergunta do fim, não o formato.*

3. A seção que armazena livros na biblioteca não está muito escalável. Talvez seja melhor categorizar os livros por temas (que viram pastas) e ordenar os livros por ordem alfabética de títulos. Livros subsequentes devem começar com o mesmo título, por exemplo: "Trilha devops Docker 1 — Docker básico ao avançado", "Trilha devops Docker 2 — Docker Compose", "Trilha devops Docker 3 — Kubernetes", para facilitar a ordem. A skill no final deve sugerir um nome para a trilha e para o livro. Caso o usuário não queira, ela segue com o nome e lembra que a biblioteca categoriza nas pastas de tema em ordem alfabética.
   *Nota: muda a estrutura da biblioteca (`created-books/`, `improved-materials/`, `translated-books/`), o `library.yaml` (`tracks`) e os workflows. A 1.0 promete `book.yaml` e `library.yaml` compatíveis em toda a 1.x: decidir antes da v1.0 ou deixar para uma 2.0.*

4. Gostei muito da forma como foi feito o livro do Docker. Ele usa um projeto real e testado e explica os conceitos a partir dele. Essa é uma estratégia diferente. Quero que tenha os conceitos primeiro e um projeto prático testado no final. A skill pode ter isso como padrão nas regras, mas o usuário pode mudar essa opção e pegar um livro apenas conceitual também, o que gastaria menos tokens.
   *Nota: conflita com a regra do projeto contínuo (avaliação 12: a ementa de programação nomeia um projeto que os capítulos constroem passo a passo; `references/TEACHING.md`). Decidir qual é o padrão e qual é a opção.*

5. A reformulação do Notion deve ser diferente do livro. No Notion, as perguntas podem vir em um módulo final (página) dividido em subpáginas de acordo com os tópicos. No Notion fica melhor assim e quero que tenha isso como regra, ou que o usuário peça sem as questões para o Notion (o que reformularia apenas o material).
   *Nota: ver a ideia 1.*

6. Se o usuário não quiser, ele pode fazer o livro apenas em EPUB sem exportar para a biblioteca e o GitHub Pages, e a skill deve ter uma opção para pegar um livro feito anteriormente e colocar na biblioteca do usuário.
   *Nota: a segunda parte já existe em parte (modo 6, "Publicar livro pronto", avaliação 14). O "só EPUB" existe sem GitHub (zip, `modes/PUBLISH.md` §2): conferir se cobre o pedido.*

7. Se possível, ter um módulo no projeto para converter a versão atual da skill para o Codex (GPT). Talvez um script que converta a versão da release automaticamente. Aqui eu preciso de um bom plano.
   *Nota: a skill já segue o padrão aberto Agent Skills (a CI roda `agentskills validate`). Conferir, com fonte, o que o Codex lê hoje (AGENTS.md, skills) antes de planejar um conversor: começar por uma prova de conceito.*

8. Criar a evolução do projeto em prompts seguindo o padrão de divisão de responsabilidades do projeto SkillHNotes (`Joshpcbrrj/projeto-palavras`).
   *Nota: feito em 13/12/2026 (`CLAUDE.md`, `prompts/`, Decisão 12).*
