#!/usr/bin/env python3
"""Valida as skills do repositório e os manifestos do plugin.

Uso: python scripts/validate.py
Sai com código 1 se encontrar algum erro.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED = ("anthropic", "claude")


def frontmatter(text: str) -> dict[str, str] | None:
    """Lê o frontmatter YAML simples (name/description, inclusive bloco `>-`)."""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    data: dict[str, str] = {}
    key = None
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            key, value = m.group(1), m.group(2).strip()
            data[key] = "" if value in (">-", ">", "|", "|-") else value.strip("\"'")
        elif key and line.startswith((" ", "\t")):
            data[key] = (data[key] + " " + line.strip()).strip()
    return data


def check_skill(folder: Path) -> list[str]:
    errors: list[str] = []
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return [f"{folder.name}: SKILL.md ausente"]
    fm = frontmatter(skill_md.read_text(encoding="utf-8"))
    if fm is None:
        return [f"{folder.name}: frontmatter YAML ausente ou malformado"]
    name, desc = fm.get("name", ""), fm.get("description", "")
    if name != folder.name:
        errors.append(f"{folder.name}: name '{name}' difere do nome da pasta")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{folder.name}: name deve ter até 64 caracteres, minúsculas, números e hífens")
    if any(word in name for word in RESERVED):
        errors.append(f"{folder.name}: name não pode conter {RESERVED}")
    if not desc:
        errors.append(f"{folder.name}: description vazia")
    elif len(desc) > 1024:
        errors.append(f"{folder.name}: description com {len(desc)} caracteres (máx. 1024)")
    if "<" in desc or ">" in desc:
        errors.append(f"{folder.name}: description não pode conter '<' ou '>'")
    return errors


def check_manifests(skill_count: int) -> list[str]:
    errors: list[str] = []
    for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        path = ROOT / rel
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            errors.append(f"{rel}: ausente")
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: JSON inválido ({exc})")
    readme = ROOT / "README.md"
    if readme.is_file() and f"{skill_count} skills" not in readme.read_text(encoding="utf-8"):
        errors.append(f"README.md: não menciona '{skill_count} skills' (contagem desatualizada?)")
    return errors


def main() -> int:
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    errors = [e for f in folders for e in check_skill(f)]
    errors += check_manifests(len(folders))
    for e in errors:
        print(f"ERRO  {e}")
    print(f"{len(folders)} skills verificadas, {len(errors)} erro(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
