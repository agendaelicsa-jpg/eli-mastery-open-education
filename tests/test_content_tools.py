#!/usr/bin/env python3
"""Testes mínimos do pipeline de conteúdo usando apenas a biblioteca padrão."""

from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ContentToolsTests(unittest.TestCase):
    def test_validator_accepts_structured_materials(self) -> None:
        result = subprocess.run(
            [sys.executable, "scripts/validate_materials.py"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("material(is) validado(s)", result.stdout)

    def test_catalog_and_flashcards_are_generated(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            catalog = output / "CATALOG.md"
            cards = output / "flashcards.csv"
            catalog_result = subprocess.run(
                [sys.executable, "scripts/build_catalog.py", "materiais/estruturados", str(catalog)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            cards_result = subprocess.run(
                [sys.executable, "scripts/export_flashcards.py", "materiais/estruturados", str(cards)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(catalog_result.returncode, 0, catalog_result.stdout + catalog_result.stderr)
            self.assertEqual(cards_result.returncode, 0, cards_result.stdout + cards_result.stderr)
            self.assertIn("Classificar uma informação", catalog.read_text(encoding="utf-8"))
            with cards.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertGreaterEqual(len(rows), 4)
            self.assertIn("front", rows[0])
            self.assertIn("back", rows[0])

    def test_app_data_is_generated(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "materials.json"
            result = subprocess.run(
                [sys.executable, "scripts/build_app_data.py", "materiais/estruturados", str(output)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            materials = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(len(materials), 5)
            self.assertEqual(
                {material["id"] for material in materials},
                {
                    "classificar-informacao-inicial",
                    "classificar-informacao-basico",
                    "classificar-informacao-intermediario",
                    "construir-procedimento-decisao-avancado",
                    "classificar-informacao-desafio",
                },
            )


if __name__ == "__main__":
    unittest.main()
