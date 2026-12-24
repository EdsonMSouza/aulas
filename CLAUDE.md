# Site de aulas

Páginas HTML estáticas em português do Brasil, publicadas no GitHub Pages. Não há compilação nem framework.

## Criar uma aula
1. Pergunte o que faltar: título, objetivo, sprint, data e onde o conteúdo é cobrado. Não invente datas, parceiro ou avaliação. Use "A definir".
2. Apresente o conteúdo e o cronograma para aprovação antes de criar arquivos.
3. Copie `modelos/plano.html`, `modelos/material.html` e `modelos/slides.html` para `planos/aula-NN.html`, `materiais/aula-NN.html` e `slides/aula-NN.html`, com dois dígitos em NN.
4. Troque todo `NN` e todo texto entre colchetes. A Aula 01 é a referência de profundidade e tom.
5. Acrescente o cartão da aula em `pages/modulo.html`, na sprint correta, com os três links.
6. Execute `python scripts/verificar.py` e corrija o que for apontado.

## Regras de conteúdo
- Cada encontro tem 120 minutos. O cronograma é o mesmo nos três documentos.
- O plano mantém as 12 seções do modelo, na mesma ordem.
- O material explica em prosa e traz comandos testáveis, erros recorrentes, entregável e checklist.
- Os slides trazem uma ideia por tela. O detalhe fica no material.
- Comandos e versões devem ser conferidos na documentação oficial. Diga o que não foi testado.
- Escrita acadêmica, direta e impessoal. Não use travessões: prefira vírgulas, parênteses ou dois-pontos.

## Páginas do portal
- A página inicial é geral: apresenta o site, a agenda e os módulos. Conteúdo de aulas específicas fica em `pages/modulo.html`.
- O menu superior é repetido em `index.html` e em todas as páginas de `pages/`. Ao incluir ou renomear um item, altere todas.
- A página Exec lista somente programas de 2027. Indique docente, situação e fonte. Não atribua a Edson Melo de Souza atividades de outros docentes.

## Crédito obrigatório
- Edson Melo de Souza é o criador do site. O crédito ao Prof. Afonso Brandão, com link para o acervo dele, permanece no rodapé de todas as páginas e na capa dos slides. Não o remova.

## Visual
- Layout de periódico acadêmico: títulos em Source Serif 4, texto em Source Sans 3, fios pretos, vermelho escuro nos destaques e azul ardósia em figuras e códigos.
- O layout é próprio. Não o aproxime do site do Prof. Afonso Brandão.
- A barra `tempo` resume os 120 minutos. A soma dos valores de `--m` deve ser 120.
- O nome do professor aparece em tamanho discreto (até 34 px) na página inicial e na página Professor.
- Slides ocupam a tela toda. Use `passos`, `gantt`, `corpo` com `c2`, `c3` ou `c73`, `ct` (quadro), `grande`, tabela ou código. Não deixe listas soltas no alto do slide.
- Mostre uma imagem para aprovação antes de mudar o visual.

## Regras técnicas
- Depois de alterar `css/aulas.css` ou `js/aulas.js`, execute `python scripts/verificar.py --atualizar`. Sem isso, quem já visitou o site pode ver páginas novas com o estilo antigo.
- Use apenas as classes de `css/aulas.css`. Não crie estilos dentro das páginas.
- A versão do .NET fica em `js/aulas.js`. Nas páginas, use `<span data-net></span>`.
- Links internos são relativos.

## Limites
- O repositório é público. Nunca inclua gabaritos, provas, dados de parceiros ou dados de alunos.
- O logo do Inteli fica em `images/logo.png`. Mantenha cores e proporções originais, sempre sobre fundo claro. Não acrescente outros logotipos sem autorização confirmada.
- Não faça commit ou push sem autorização.
