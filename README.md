# Aulas

Site de aulas do Prof. Dr. Edson Melo de Souza para o Inteli. É composto por páginas HTML estáticas, sem etapa de compilação, e pode ser publicado no GitHub Pages.

## Organização

| Caminho | Conteúdo |
|---|---|
| `index.html` | Página do módulo, com as aulas por sprint |
| `slides/aula-NN.html` | Slides |
| `materiais/aula-NN.html` | Material de leitura |
| `planos/aula-NN.html` | Plano de ensino |
| `dados/` | Bases simuladas, publicadas com o site |
| `modelos/` | Ponto de partida dos três documentos |
| `css/aulas.css`, `js/aulas.js` | Aparência e comportamento comuns |
| `scripts/verificar.py` | Conferência antes do commit |
| `CLAUDE.md` | Regras para criar aulas com o agente |

## Uso

Abra `index.html` no navegador para revisar o site. Nos slides, use as setas do teclado.

A versão do .NET é definida uma única vez, na primeira linha de código de `js/aulas.js`.

Antes de cada commit:

    python scripts/verificar.py

Este repositório é público. Não inclua gabaritos, provas, dados de parceiros ou dados de alunos.

## Crédito

A organização das páginas (módulo por sprint e três documentos por aula) é baseada no acervo de aulas do Prof. Afonso Brandão: https://afonsolelis.github.io/aulas/. Os textos e o código deste repositório são próprios.
