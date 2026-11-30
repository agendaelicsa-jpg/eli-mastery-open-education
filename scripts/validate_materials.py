#!/usr/bin/env python3
"""Valida materiais estruturados com verificações simples e sem dependências externas."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

LEVELS = {"inicial", "basico", "intermediario", "avancado", "desafio"}
STATUSES = {"draft", "review", "published"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,80}$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")


def require(data: dict, keys: tuple[str, ...], path: Path) -> list[str]:
    return [f"{path}: campo obrigatório ausente: {key}" for key in keys if key not in data]


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return [f"{path}: JSON inválido: {exc}"]

    if not isinstance(data, dict):
        return [f"{path}: o material deve ser um objeto JSON"]

    errors.extend(require(data, ("id", "title", "level", "objective", "activity", "verification", "accessibility", "sources", "review"), path))

    if "id" in data and (not isinstance(data["id"], str) or not ID_RE.fullmatch(data["id"])):
        errors.append(f"{path}: id deve usar letras minúsculas, números e hífens")
    if "title" in data and (not isinstance(data["title"], str) or len(data["title"].strip()) < 3):
        errors.append(f"{path}: title muito curto")
    if "level" in data and data["level"] not in LEVELS:
        errors.append(f"{path}: level deve ser um de {sorted(LEVELS)}")
    if "objective" in data and (not isinstance(data["objective"], str) or len(data["objective"].strip()) < 10):
        errors.append(f"{path}: objective muito curto")

    for field in ("activity", "verification"):
        value = data.get(field)
        if not isinstance(value, list) or not value or not all(isinstance(item, str) and len(item.strip()) >= 3 for item in value):
            errors.append(f"{path}: {field} deve ser uma lista não vazia de textos")

    accessibility = data.get("accessibility")
    if not isinstance(accessibility, dict):
        errors.append(f"{path}: accessibility deve ser um objeto")
    else:
        for key in ("clear_instructions", "small_steps", "adaptation", "privacy_checked"):
            if key not in accessibility:
                errors.append(f"{path}: accessibility.{key} ausente")
        if accessibility.get("privacy_checked") is not True:
            errors.append(f"{path}: privacy_checked deve ser true antes da publicação")
        if not isinstance(accessibility.get("adaptation"), str) or len(accessibility.get("adaptation", "").strip()) < 10:
            errors.append(f"{path}: accessibility.adaptation muito curta")

    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append(f"{path}: sources deve ser uma lista não vazia")
    else:
        for index, source in enumerate(sources):
            if not isinstance(source, dict) or not source.get("title") or not source.get("url_or_note"):
                errors.append(f"{path}: source {index} precisa de title e url_or_note")

    review = data.get("review")
    if not isinstance(review, dict):
        errors.append(f"{path}: review deve ser um objeto")
    else:
        if review.get("status") not in STATUSES:
            errors.append(f"{path}: review.status inválido")
        if not isinstance(review.get("last_reviewed"), str) or not DATE_RE.fullmatch(review.get("last_reviewed", "")):
            errors.append(f"{path}: review.last_reviewed deve estar no formato AAAA-MM-DD")
        if not isinstance(review.get("reviewer_note"), str) or len(review.get("reviewer_note", "").strip()) < 10:
            errors.append(f"{path}: review.reviewer_note muito curta")

    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("materiais/estruturados")
    files = sorted(root.rglob("*.json")) if root.exists() else []
    if not files:
        print(f"Nenhum material JSON encontrado em {root}")
        return 1
    errors = [error for path in files for error in validate(path)]
    if errors:
        print("Validação falhou:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print(f"OK: {len(files)} material(is) validado(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
