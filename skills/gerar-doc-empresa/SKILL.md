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
