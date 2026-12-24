# Aulas

Site de aulas criado por Edson Melo de Souza para o Inteli. É composto por páginas HTML estáticas, sem etapa de compilação, e pode ser publicado no GitHub Pages.

## Organização

| Caminho | Conteúdo |
|---|---|
| `index.html` | Entrada do portal, com menu lateral |
| `pages/modulo.html` | Página do módulo, com as aulas por sprint |
| `pages/` | Primeiro ano, Autoestudos, Exec, Diversos, Inteli Camp, Tutorial GitLab e Professor |
| `slides/aula-NN.html` | Slides |
| `materiais/aula-NN.html` | Material de leitura |
| `planos/aula-NN.html` | Plano de ensino |
| `dados/` | Bases simuladas, publicadas com o site |
| `modelos/` | Ponto de partida dos três documentos |
| `images/logo.png` | Logo do Inteli |
| `css/aulas.css`, `js/aulas.js` | Aparência e comportamento comuns |
| `scripts/verificar.py` | Conferência antes do commit |
| `CLAUDE.md` | Regras para criar aulas com o agente |

## Uso

Abra `index.html` no navegador para revisar o site. Nos slides, use as setas do teclado.

A versão do .NET é definida uma única vez, na primeira linha de código de `js/aulas.js`.

Antes de cada commit:

    python scripts/verificar.py

Após alterar o CSS ou o JavaScript, acrescente `--atualizar` ao comando, para que os navegadores carreguem a nova versão.

Este repositório é público. Não inclua gabaritos, provas, dados de parceiros ou dados de alunos.

## Crédito

A organização do portal e das páginas (módulo por sprint e três documentos por aula) é baseada no acervo de aulas do Prof. Afonso Brandão: https://afonsolelis.github.io/aulas/. A programação de 2027 das páginas Exec, Primeiro ano e Inteli Camp foi consultada nesse acervo e remete a ele. Os textos e o código deste repositório são próprios.
