# pdf-toolkit

Plugin Claude Code para geração de documentos PDF a partir de templates Jinja2,
usando **chromium headless** como engine (suporta CSS moderno: flexbox, gap,
web fonts — diferente do wkhtmltopdf).

## Skills incluídas

- **`gerar-doc-empresa`** — Documento oficial de empresa nos sub-tipos
  `laudo`, `relatorio`, `orcamento` ou `proposta`.
- **`gerar-curriculo`** — Currículo profissional a partir de dados em YAML.
- **`gerar-prova`** — Pequena prova/demonstração científico-filosófica
  (hipótese, premissas, argumento, conclusão).

## Instalação

```bash
# Dentro do Claude Code
/plugin marketplace add Eskelsen/pdf-toolkit
/plugin install pdf-toolkit@eskelsen-marketplace
```

## Setup no seu projeto

Cada projeto que consome o plugin precisa ter, na raiz:

```
seu-projeto/
├── pdf-toolkit.yaml       (config: empresa, cores, fontes)
└── assets/
    ├── logo.png
    ├── assinatura.png
    └── (outros recursos)
```

Use `_shared/pdf-toolkit.template.yaml` como ponto de partida. Quando você
invoca qualquer skill pela primeira vez num projeto novo, o Claude oferece
criar essa estrutura automaticamente.

## Dependências

O sistema host precisa ter:

- **chromium** (ou chromium-browser) no PATH
- **Python 3.10+** com:
  - `jinja2`
  - `pyyaml`

Instalação rápida num venv:

```bash
python -m venv .venv
.venv/bin/pip install jinja2 pyyaml
```

## Estrutura do repo

```
pdf-toolkit/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── skills/
│   ├── gerar-doc-empresa/
│   ├── gerar-curriculo/
│   └── gerar-prova/
└── _shared/
    ├── render_pdf.py             (HTML → PDF via chromium)
    ├── load_config.py            (lê pdf-toolkit.yaml)
    ├── styles.css                (CSS base comum)
    └── pdf-toolkit.template.yaml (template de config)
```

## Saídas

Todas as skills geram dois arquivos com o mesmo conteúdo:

- `out/<slug>.md` — versão markdown
- `out/<slug>.pdf` — versão para apresentação

## Licença

MIT
