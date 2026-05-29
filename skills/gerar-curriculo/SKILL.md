---
name: gerar-curriculo
description: "Gera currículo profissional (CV) em PDF a partir de dados em YAML/JSON do usuário, com tema visual configurável. Use quando o usuário pedir um currículo, CV ou résumé."
argument-hint: "--slug <slug> [--tema moderno|classico|minimalista] [--input curriculo.yaml]"
allowed-tools: Read Write Bash Glob
---

# gerar-curriculo

Renderiza currículo profissional em PDF (+ versão `.md`) a partir de dados
estruturados, com tema visual herdado de `pdf-toolkit.yaml`.

## Pré-requisitos no projeto consumidor

```
seu-projeto/
├── pdf-toolkit.yaml      # bloco `curriculo:` com dados pessoais
├── curriculo.yaml        # (recomendado) experiências, formação, skills
└── assets/
    └── foto.png          # opcional
```

Se o usuário não tiver `curriculo.yaml`, ofereça criar a partir do esqueleto
abaixo e pause aguardando preenchimento — ou colete os dados interativamente.

## Formato esperado de `curriculo.yaml`

```yaml
resumo: "Parágrafo de apresentação..."
experiencias:
  - cargo: "Senior Developer"
    empresa: "Empresa X"
    periodo: "2022 — atual"
    descricao: "..."
    realizacoes:
      - "Liderou time de 5 pessoas"
      - "Reduziu latência em 40%"
formacao:
  - curso: "Bacharelado em Ciência da Computação"
    instituicao: "Universidade Y"
    periodo: "2015 — 2019"
habilidades:
  tecnicas: ["Python", "Go", "PostgreSQL", "Kubernetes"]
  idiomas:
    - {nome: "Português", nivel: "Nativo"}
    - {nome: "Inglês", nivel: "Fluente"}
projetos:
  - nome: "Projeto Open Source X"
    descricao: "..."
    link: "https://github.com/..."
```

## Temas

- `moderno` — duas colunas, sidebar colorida (default)
- `classico` — coluna única, tipografia serifada
- `minimalista` — preto e branco, sem cores além do texto

Tema é lido de `curriculo.tema` no `pdf-toolkit.yaml`, sobrescrito por `--tema`.

## Fluxo

1. **Carregar config**: `_shared/load_config.py` → dados pessoais + tema.
2. **Carregar conteúdo**: ler `--input` (default `curriculo.yaml` na raiz) ou
   coletar interativamente os 5 blocos (resumo, experiências, formação,
   habilidades, projetos).
3. **Renderizar**: template
   `skills/gerar-curriculo/templates/curriculo-<tema>.html.j2` quando
   existir, fallback para `curriculo.html.j2`.
4. **Converter**: HTML → PDF via `_shared/render_pdf.py`.
5. **Reportar**: caminhos dos dois arquivos.

## Convenções

- **Datas**: usar formato `MMM/AAAA` (`mai/2026`) ou ano apenas, consistente.
- **Foto**: se `assets/foto.png` não existir, renderizar sem foto sem reclamar.
- **Tamanho ideal**: 1 a 2 páginas A4.

## Não

- Não inventar experiências, datas, habilidades ou prêmios.
- Não usar wkhtmltopdf — apenas `chromium --headless=new`.
