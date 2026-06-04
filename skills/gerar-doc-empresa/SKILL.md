---
name: gerar-doc-empresa
description: "Gera documento oficial de empresa em PDF — laudo, relatório, orçamento ou proposta — com identidade visual (logo, cores, fontes, assinatura) carregada de pdf-toolkit.yaml. Use quando o usuário pedir um documento formal para clientes ou parceiros."
argument-hint: "--tipo <laudo|relatorio|orcamento|proposta> --slug <slug>"
allowed-tools: Read Write Bash Glob
---

# gerar-doc-empresa

Gera documentos oficiais da empresa em formato PDF (com versão `.md` paralela),
sustentados pela identidade visual configurada em `pdf-toolkit.yaml` do projeto
consumidor.

## Sub-tipos suportados

| Sub-tipo     | Quando usar                                              | Template               |
|--------------|----------------------------------------------------------|------------------------|
| `laudo`      | Parecer técnico, vistoria, perícia                       | `laudo.html.j2`        |
| `relatorio`  | Relatório executivo, de progresso ou de status           | `relatorio.html.j2`    |
| `orcamento`  | Cotação de preços com itens, valores, totais             | `orcamento.html.j2`    |
| `proposta`   | Proposta comercial / técnica, com escopo e condições     | `proposta.html.j2`     |
| `documento`  | Documentação técnica / manual livre a partir de markdown | `documento.html.j2`    |

## Pré-requisitos no projeto consumidor

```
seu-projeto/
├── pdf-toolkit.yaml      # bloco `empresa:` + `doc_empresa:` preenchidos
└── assets/
    ├── logo.png
    └── assinatura.png    # opcional, usado em laudos/propostas
```

Se `pdf-toolkit.yaml` não existir, ofereça copiar
`${CLAUDE_PLUGIN_ROOT}/_shared/pdf-toolkit.template.yaml` para a raiz do
projeto e pause aguardando o usuário preencher.

## Fluxo

1. **Validar argumentos**: `--tipo` (obrigatório, um dos 4) e `--slug`
   (obrigatório, kebab-case para o nome do arquivo).
2. **Carregar config**: `python ${CLAUDE_PLUGIN_ROOT}/_shared/load_config.py`
   → dict com `empresa.*`, `estilo.*`, `doc_empresa.*`, `_assets_dir`.
3. **Coletar o conteúdo** do documento perguntando ao usuário ou lendo de
   um arquivo de entrada (.md, .json, .yaml) se ele indicar um caminho:
   - **laudo**: objeto, escopo, metodologia, achados, conclusões
   - **relatorio**: período, objetivos, atividades, resultados, próximos passos
   - **orcamento**: cliente, itens (descrição/qtd/valor unit/valor total),
     condições de pagamento, validade
   - **proposta**: cliente, escopo, entregáveis, prazo, valor, condições
4. **Renderizar Jinja2**: template em
   `${CLAUDE_PLUGIN_ROOT}/skills/gerar-doc-empresa/templates/<tipo>.html.j2`
   com o contexto montado. Gerar também a versão `.md` equivalente.
5. **Converter HTML → PDF**:
   `python ${CLAUDE_PLUGIN_ROOT}/_shared/render_pdf.py out/<slug>.html out/<slug>.pdf`
6. **Reportar**: caminhos dos dois arquivos + resumo dos dados principais.

## Contexto Jinja2 esperado

Além dos campos específicos de cada sub-tipo, o contexto deve conter:

- **`fonts_dir`** — caminho absoluto para `_shared/fonts/`. Já vem em
  `config["_fonts_dir"]` retornado por `load_config.py`. **Obrigatório**
  para `@font-face` da Inter funcionar nos templates editoriais.
- **`empresa`, `estilo`, `doc_empresa`** — vindos do `pdf-toolkit.yaml`.
  `estilo.blocos_capa` é uma lista de 5 cores hex para os bloquinhos da capa
  (default já populado por `load_config.py`).

Para os templates **`relatorio`** e **`proposta`** (que têm capa editorial):

- **`titulo`** — h1 grande na capa (44pt).
- **`subtitulo`** — sublinha abaixo do título.
- **`numero`**, **`data_extenso`** — entram no bloco meta da capa.
- **`kind`** *(opcional)* — rótulo do tipo de documento (ex: `"Relatório consolidado"`).
- **`sections`** *(opcional)* — lista de strings para o sumário (TOC).
  Se omitido, a página de sumário é suprimida.

Adicional para **`relatorio`**:

- **`kpis`** *(opcional)* — lista de `{label, value, hint?}` para os cards
  de KPI no sumário executivo.

## Filtros Jinja2 necessários

`orcamento` e `proposta` usam **`format_moeda`** — registrar no Environment
antes de renderizar, por exemplo:

```python
def format_moeda(v): return f"R$ {float(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
env.filters["format_moeda"] = format_moeda
```

## Sub-tipo `documento` (markdown livre)

Para documentação técnica longa que já está em markdown, use `documento.html.j2`.
Ele aceita um campo `body_html` com o markdown já convertido para HTML, mais os
campos editoriais da capa (`titulo`, `subtitulo`, `kind`, `autor`, `sections`).

O fluxo recomendado:

1. Extrair `# Título` (primeiro H1) → vira `titulo` da capa.
2. Extrair primeiro blockquote `> ...` → vira `subtitulo`.
3. Extrair todos os `## ...` → lista `sections` para o TOC.
4. Converter o restante via `markdown.markdown(..., extensions=["tables", "sane_lists", "fenced_code"])` → `body_html`.
5. Renderizar `documento.html.j2`.

No corpo, o template aplica:
- `h1` do markdown (sub-partes / "PARTE I, PARTE II") vira página banner.
- `h2` vira seção numerada com page-break.
- `h3/h4` ficam como subtítulos.
- Tabelas, listas, blockquotes, pre/code, hr — todos estilizados.

O campo `empresa` é opcional (sem ele, a capa fica sem logo, com bloquinhos +
título + meta apenas).

## Convenções

- **Numeração**: documentos podem ter um identificador (`LAU-2026-001`).
  Se não fornecido, gerar a partir de `<TIPO>-<YYYY>-<NNN>` consultando
  `out/` para o próximo número livre.
- **Data**: dia/mês/ano por extenso quando couber (`28 de maio de 2026`).
- **Cidade**: usar `doc_empresa.cidade_padrao` salvo se o usuário sobrescrever.
- **Assinatura**: linha + nome + cargo + opcional imagem `assinatura.png`.

## Não

- Não inventar valores monetários, prazos ou compromissos sem o usuário fornecer.
- Não modificar `pdf-toolkit.yaml` do projeto — é dado do usuário.
- Não usar wkhtmltopdf. O motor é `chromium --headless=new`.
