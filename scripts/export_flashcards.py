#!/usr/bin/env python3
"""Exporta cartões opcionais dos materiais estruturados para CSV."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path


def main() -> int:
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("materiais/estruturados")
    output = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("flashcards.csv")
    rows = []
    for path in sorted(source.rglob("*.json")) if source.exists() else []:
        data = json.loads(path.read_text(encoding="utf-8"))
        for index, card in enumerate(data.get("flashcards", []), start=1):
            rows.append({
                "id": f"{data['id']}-{index}",
                "material": data["title"],
                "level": data["level"],
                "front": card["front"],
                "back": card["back"],
                "source_file": path.as_posix(),
            })

    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["id", "material", "level", "front", "back", "source_file"],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"Cartões exportados: {output} ({len(rows)} cartão(ões))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
