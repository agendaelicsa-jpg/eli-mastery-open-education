#!/usr/bin/env python3
"""Gera um catálogo Markdown a partir dos materiais estruturados."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("materiais/estruturados")
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("CATALOG.md")
    files = sorted(source.rglob("*.json")) if source.exists() else []
    entries = []
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        entries.append((data, path))

    lines = [
        "# Catálogo de materiais estruturados",
        "",
        "Este catálogo é gerado automaticamente por `python scripts/build_catalog.py`.",
        "",
    ]
    if not entries:
        lines.append("Nenhum material estruturado foi encontrado.")
    else:
        lines.extend(["| Material | Nível | Área | Status | Arquivo |", "|---|---|---|---|---|"])
        for data, path in entries:
            rel = path.as_posix()
            lines.append(f"| {data['title']} | {data['level']} | {data.get('area', '')} | {data['review']['status']} | [{rel}]({rel}) |")
        lines.extend(["", "## Como usar", "", "Abra o arquivo do material para consultar objetivo, atividade, verificação, adaptações e fontes."])

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Catálogo gerado: {output} ({len(entries)} material(is))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
