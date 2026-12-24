# Site de aulas

Páginas HTML estáticas em português do Brasil, publicadas no GitHub Pages. Não há compilação nem framework.

## Criar uma aula
1. Pergunte o que faltar: título, objetivo, sprint, data e onde o conteúdo é cobrado. Não invente datas, parceiro ou avaliação. Use "A definir".
2. Apresente o conteúdo e o cronograma para aprovação antes de criar arquivos.
3. Copie `modelos/plano.html`, `modelos/material.html` e `modelos/slides.html` para `planos/aula-NN.html`, `materiais/aula-NN.html` e `slides/aula-NN.html`, com dois dígitos em NN.
4. Troque todo `NN` e todo texto entre colchetes. A Aula 01 é a referência de profundidade e tom.
5. Acrescente o cartão da aula em `index.html`, na sprint correta, com os três links.
6. Execute `python scripts/verificar.py` e corrija o que for apontado.

## Regras de conteúdo
- Cada encontro tem 120 minutos. O cronograma é o mesmo nos três documentos.
- O plano mantém as 12 seções do modelo, na mesma ordem.
- O material explica em prosa e traz comandos testáveis, erros recorrentes, entregável e checklist.
- Os slides trazem uma ideia por tela. O detalhe fica no material.
- Comandos e versões devem ser conferidos na documentação oficial. Diga o que não foi testado.
- Escrita acadêmica, direta e impessoal. Não use travessões: prefira vírgulas, parênteses ou dois-pontos.

## Regras técnicas
- Use apenas as classes de `css/aulas.css`. Não crie estilos dentro das páginas.
- A versão do .NET fica em `js/aulas.js`. Nas páginas, use `<span data-net></span>`.
- Links internos são relativos.

## Limites
- O repositório é público. Nunca inclua gabaritos, provas, dados de parceiros ou dados de alunos.
- Não use logotipos sem autorização confirmada.
- Não faça commit ou push sem autorização.
