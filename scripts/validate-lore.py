#!/usr/bin/env python3
"""Prüft die öffentliche lore.json nach Regeln aus AUFRAEUMEN-OFFEN.md / Arbeitsanweisung.

Aufruf: python scripts/validate-lore.py <pfad/zur/lore.json> [--warn-only]

Exit 0: keine Fehler. Exit 1: Fehler gefunden (bricht den Build ab, sofern nicht --warn-only).
Warnungen brechen nie ab.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = {"id", "title", "source", "href", "category", "subcategory", "summary", "content"}
ALLOWED_CATEGORIES = {"Assets", "Charaktere", "Erzaehlungen", "Gruppen", "Kanon", "Orte", "Radio"}
FORBIDDEN_IN_CONTENT = ["{{", "}}", "$json", "Systemrolle", "Systemprompt", "Prompt-Konfiguration", "ELEVENLABS"]
FORBIDDEN_AUDIO_TAG = re.compile(r"\[(whispers|laughs|sighs|pause|warmly|measured)\]", re.IGNORECASE)
MIN_CONTENT_WARN = 400


def validate(data: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        return ["entries fehlt oder ist leer"], warnings

    seen_id: set[str] = set()
    seen_source: set[str] = set()
    seen_title: dict[str, str] = {}

    for e in entries:
        src = e.get("source", "<ohne source>")
        keys = set(e.keys())
        if keys != REQUIRED_FIELDS:
            errors.append(f"{src}: Felder weichen ab (extra: {sorted(keys - REQUIRED_FIELDS)}, fehlend: {sorted(REQUIRED_FIELDS - keys)})")

        for field in ("id", "source", "href"):
            value = str(e.get(field, ""))
            if field == "id":
                if value in seen_id:
                    errors.append(f"{src}: doppelte id {value}")
                seen_id.add(value)
            if field == "source":
                if src in seen_source:
                    errors.append(f"{src}: doppelte source")
                seen_source.add(src)

        title_key = str(e.get("title", "")).casefold().strip()
        if not title_key:
            errors.append(f"{src}: leerer Titel")
        elif title_key in seen_title:
            warnings.append(f"{src}: Titel doppelt mit {seen_title[title_key]} ({e.get('title')})")
        else:
            seen_title[title_key] = src

        # href beginnt mit dem Ausgabeordner (z. B. "dist/"); verglichen wird der Rest.
        href_rest = str(e.get("href", "")).split("/", 1)[1] if "/" in str(e.get("href", "")) else ""
        expected_rest = src[: -len(".md")] + ".html" if src.endswith(".md") else ""
        if href_rest != expected_rest and href_rest != "story/index.html":
            errors.append(f"{src}: href {e.get('href')} weicht vom Schema ab")

        sub = e.get("subcategory")
        if sub is not None and (not isinstance(sub, str) or sub.endswith(".md")):
            errors.append(f"{src}: subcategory ist Dateiname: {sub!r}")

        category = src.split("/", 1)[0]
        if category not in ALLOWED_CATEGORIES and src != "index.md":
            errors.append(f"{src}: Kategorie {category!r} ist nicht erlaubt")

        content = str(e.get("content", ""))
        for token in FORBIDDEN_IN_CONTENT:
            if token in content:
                errors.append(f"{src}: content enthält verbotenes Token {token!r}")
        if FORBIDDEN_AUDIO_TAG.search(content):
            errors.append(f"{src}: content enthält Audio-Tag")
        if re.search(r"https?://[^\s\"')]*//", content):
            errors.append(f"{src}: doppelter Schrägstrich in URL im content")
        if len(content) < MIN_CONTENT_WARN:
            warnings.append(f"{src}: content nur {len(content)} Zeichen")

    return errors, warnings


def main(argv: list[str]) -> int:
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    warn_only = "--warn-only" in argv
    path = Path(argv[0])
    data = json.loads(path.read_text(encoding="utf-8"))
    errors, warnings = validate(data)
    for w in warnings:
        print(f"WARNUNG: {w}")
    for err in errors:
        print(f"FEHLER: {err}")
    print(f"{len(errors)} Fehler, {len(warnings)} Warnungen")
    if errors and not warn_only:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
