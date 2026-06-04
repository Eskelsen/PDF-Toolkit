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
  - cargo: "Senior Developer"          # ou nome do projeto, no tema classico
    empresa: "Empresa X"
    periodo: "2022 — atual"
    descricao: "..."
    realizacoes:
      - "Liderou time de 5 pessoas"
      - "Reduziu latência em 40%"
    # campos extras usados pelo tema classico:
    tipo_contrato: "Contrato PJ. Presencial, seg-sex, 9-18 h."
    tecnologias: "Yii, AWS, MySQL, PHP, Apache, nginx, Linux"
formacao:
  - curso: "Bacharelado em Ciência da Computação"
    instituicao: "Universidade Y"
    cidade_uf: "Belo Horizonte – MG"   # opcional, usado no classico
    periodo: "2015 — 2019"
habilidades:
  tecnicas: ["Python", "Go", "PostgreSQL", "Kubernetes"]
  soft: ["Proatividade", "Resolução de problemas"]    # usado no tema classico
  idiomas:
    - {nome: "Português", nivel: "Nativo"}
    - {nome: "Inglês", nivel: "Fluente"}
projetos:
  - nome: "Projeto Open Source X"
    descricao: "..."
    periodo: "2024"          # opcional
    link: "https://github.com/..."
```

E, dentro do bloco `curriculo:` do `pdf-toolkit.yaml`, campos adicionais
usados pelo tema **classico**:

```yaml
curriculo:
  nome_completo: "Daniel Eskelsen"
  titulo_profissional: "Programador PHP / Desenvolvedor Web"
  cidade_uf: "São Paulo – SP"
  email: "voce@exemplo.com"
  telefone: "(31) 99175-5993"
  tema: "classico"
```

## Temas

- `moderno` — duas colunas, sidebar colorida com foto (default).
  Template: `curriculo.html.j2` (também serve de fallback).
- `classico` — coluna única, serif estilo LaTeX/Computer Modern, cabeçalho
  centralizado, sem cor primária, sem foto. Bom para CV de papel ou ATS.
  Template: `curriculo-classico.html.j2`.
- `minimalista` — *(planejado)* preto e branco, sem cores além do texto.

Tema é lido de `curriculo.tema` no `pdf-toolkit.yaml`, sobrescrito por `--tema`.
O renderer deve buscar `curriculo-<tema>.html.j2` e, se não existir, cair
para `curriculo.html.j2`.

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
