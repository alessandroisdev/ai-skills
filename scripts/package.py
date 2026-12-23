#!/usr/bin/env python3
"""Gera um .zip por skill em dist/, prontos para upload no Claude.ai.

Uso:
  python scripts/package.py                 # todas as skills
  python scripts/package.py design-tokens   # só as indicadas

Cada zip contém a pasta da skill na raiz (ex.: design-tokens/SKILL.md),
formato aceito em Claude.ai > Configurações > Capacidades > Skills.
"""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
IGNORE = {"__pycache__", ".DS_Store", "Thumbs.db"}


def package(folder: Path) -> Path:
    target = DIST / f"{folder.name}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in sorted(folder.rglob("*")):
            if file.is_file() and not IGNORE.intersection(file.parts) and file.suffix != ".pyc":
                zf.write(file, file.relative_to(SKILLS).as_posix())
    return target


def main(names: list[str]) -> int:
    folders = sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())
    if names:
        missing = set(names) - {f.name for f in folders}
        if missing:
            print(f"Skill(s) não encontrada(s): {', '.join(sorted(missing))}")
            return 1
        folders = [f for f in folders if f.name in names]
    DIST.mkdir(exist_ok=True)
    for folder in folders:
        print(f"ok  {package(folder).relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
