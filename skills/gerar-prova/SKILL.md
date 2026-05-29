---
name: gerar-prova
description: "Gera uma pequena prova/demonstração científica ou filosófica em PDF, estruturada em hipótese, premissas, argumento e conclusão. Use quando o usuário pedir uma demonstração formal de um argumento, hipótese, teorema ou tese."
argument-hint: "--slug <slug> [--input prova.md|prova.yaml]"
allowed-tools: Read Write Bash Glob
---

# gerar-prova

Renderiza uma pequena prova científico-filosófica em PDF (+ versão `.md`),
formatada para leitura e citação, com estrutura argumentativa explícita.

## Pré-requisitos no projeto consumidor

```
seu-projeto/
├── pdf-toolkit.yaml      # bloco `prova:` com autor e estilo de citação
└── (opcional) prova.yaml ou prova.md com o conteúdo
```

## Estrutura canônica de uma prova

A skill organiza qualquer conteúdo recebido nas seções abaixo (omite as que
não se aplicam ao caso):

1. **Hipótese / Tese** — Afirmação a ser demonstrada (1-2 frases).
2. **Contexto** — Pano de fundo, motivação, escopo do problema.
3. **Definições** — Termos técnicos usados, com precisão.
4. **Premissas** — Pontos de partida aceitos (axiomas, evidências, dados).
5. **Argumento / Demonstração** — Encadeamento lógico das premissas até a tese.
   Subdividir em passos numerados quando útil.
6. **Objeções e respostas** — Contra-argumentos antecipados e refutações.
7. **Conclusão** — Recapitulação do que ficou estabelecido + implicações.
8. **Referências** — Bibliografia no estilo configurado (ABNT, APA, Chicago).

## Formato de `prova.yaml` (opcional)

```yaml
titulo: "Sobre a impossibilidade de X em Y"
hipotese: "X é impossível em Y porque..."
contexto: "..."
definicoes:
  - termo: "X"
    definicao: "..."
premissas:
  - "Premissa 1: ..."
  - "Premissa 2: ..."
argumento:
  - passo: 1
    afirmacao: "..."
    justificativa: "Decorre de premissa 1 e definição de X."
objecoes:
  - objecao: "..."
    resposta: "..."
conclusao: "..."
referencias:
  - "AUTOR, Nome. Título. Editora, Ano."
```

Alternativamente, o usuário pode fornecer `prova.md` em texto livre — neste
caso, a skill **lê o markdown e organiza** em seções, perguntando ao usuário
se tiver dúvida sobre onde encaixar trechos ambíguos.

## Fluxo

1. **Carregar config**: autor, afiliação, `estilo_citacao`.
2. **Carregar conteúdo**: ler `--input` ou coletar interativamente.
3. **Organizar** o material na estrutura canônica acima.
4. **Renderizar**: `skills/gerar-prova/templates/prova.html.j2` com
   tipografia adequada para leitura longa (serif, 11pt, espaçamento 1.5).
5. **Converter**: HTML → PDF.
6. **Reportar**: caminhos + sinopse da tese em uma frase.

## Estilo

- **Tom**: rigoroso, impessoal, sem coloquialismos.
- **Numeração**: seções e passos do argumento numerados.
- **Citações**: respeitar `estilo_citacao` (ABNT default).
- **Tamanho ideal**: 3 a 8 páginas A4.

## Não

- **Não inventar premissas, citações, autores ou dados.** Se uma premissa
  não está sustentada no que o usuário forneceu, marcar como "pressuposto
  a verificar" em vez de fabricar fonte.
- Não suavizar a tese para soar mais aceitável — manter o que o usuário
  pediu para demonstrar.
- Não usar wkhtmltopdf.
