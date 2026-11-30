#!/usr/bin/env python3
"""Gera o índice de materiais consumido pela interface local de estudo."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("materiais/estruturados")
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("app/materials.json")
    files = sorted(source.rglob("*.json")) if source.exists() else []
    materials = [json.loads(path.read_text(encoding="utf-8")) for path in files]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(materials, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Índice da interface gerado: {output} ({len(materials)} material(is))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
