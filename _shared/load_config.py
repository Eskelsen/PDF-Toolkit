"""Lê pdf-toolkit.yaml do projeto consumidor e resolve caminhos de assets."""
from __future__ import annotations

from pathlib import Path

import yaml


CONFIG_FILENAME = "pdf-toolkit.yaml"


def find_config(start: Path | None = None) -> Path:
    """Procura pdf-toolkit.yaml a partir de `start` (default = cwd) subindo
    até a raiz do sistema. Retorna o caminho do primeiro encontrado."""
    cur = (start or Path.cwd()).resolve()
    for parent in (cur, *cur.parents):
        candidate = parent / CONFIG_FILENAME
        if candidate.exists():
            return candidate
    raise FileNotFoundError(
        f"{CONFIG_FILENAME} não encontrado em {cur} nem em diretórios pais. "
        f"Copie _shared/pdf-toolkit.template.yaml para a raiz do projeto."
    )


SHARED_DIR = Path(__file__).resolve().parent
FONTS_DIR = SHARED_DIR / "fonts"

DEFAULT_BLOCOS_CAPA = ["#E03A3E", "#F4C20D", "#3FA535", "#1B9CD8", "#8E44AD"]


def load_config(start: Path | None = None) -> dict:
    """Carrega a config como dict. Adiciona caminhos resolvidos:
    - `_project_dir`   raiz do projeto consumidor
    - `_assets_dir`    pasta `assets/` do projeto consumidor
    - `_fonts_dir`     pasta de fontes bundled (`_shared/fonts/` do plugin)

    Também garante `estilo.blocos_capa` com 5 cores default se ausente."""
    cfg_path = find_config(start)
    data = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
    project_dir = cfg_path.parent
    data["_project_dir"] = str(project_dir)
    data["_assets_dir"] = str(project_dir / "assets")
    data["_fonts_dir"] = str(FONTS_DIR)

    estilo = data.setdefault("estilo", {})
    estilo.setdefault("blocos_capa", list(DEFAULT_BLOCOS_CAPA))

    return data


def resolve_asset(config: dict, relative_path: str) -> Path:
    """Resolve um caminho relativo de asset contra a raiz do projeto."""
    return Path(config["_project_dir"]) / relative_path


if __name__ == "__main__":
    import json
    print(json.dumps(load_config(), indent=2, ensure_ascii=False, default=str))
