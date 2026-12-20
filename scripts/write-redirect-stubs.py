#!/usr/bin/env python3
"""Schreibt Weiterleitungsseiten für umbenannte oder zusammengeführte Lore-Seiten.

Aufruf: python scripts/write-redirect-stubs.py dist

Jede Stub-Datei enthält <link rel="canonical"> und <meta http-equiv="refresh"> auf die
neue Seite. Sie braucht keine Konfiguration beim Hoster. Das Skript bricht ab, wenn
das Ziel im Build fehlt oder an der Stelle der alten Adresse schon eine echte Seite liegt.
"""
from __future__ import annotations

import posixpath
import sys
from html import escape
from pathlib import Path

# alte Seite (relativ zum Lore-Root) -> neue Seite
REDIRECTS: dict[str, str] = {
    "Assets/Sateliten/index.html": "Assets/Satelliten/index.html",
    "Assets/Sateliten/Aufklaerungs-Satelliten.html": "Assets/Satelliten/Aufklaerungs-Satelliten.html",
    "Assets/Sateliten/Messstationen-Wetter-Umwelt.html": "Assets/Satelliten/Messstationen-Wetter-Umwelt.html",
    "Assets/Sateliten/Orbital-Laserplattformen.html": "Assets/Satelliten/Orbital-Laserplattformen.html",
    "Assets/Sateliten/Orbitale-Nukleartraeger.html": "Assets/Satelliten/Orbitale-Nukleartraeger.html",
    "Assets/Sateliten/Starlink-Relais.html": "Assets/Satelliten/Starlink-Relais.html",
    "Gruppen/Zeros/zeros.html": "Gruppen/Zeros/index.html",
    "Gruppen/DerStack/der-stack.html": "Gruppen/DerStack/index.html",
}


def stub_html(old_rel: str, new_rel: str) -> str:
    href = posixpath.relpath(new_rel, posixpath.dirname(old_rel))
    href = escape(href, quote=True)
    css = escape(posixpath.relpath("design-system.css", posixpath.dirname(old_rel)), quote=True)
    return (
        "<!doctype html>\n"
        '<html lang="de">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        "<title>Umgezogen – Doomsday Radio</title>\n"
        '<meta name="doomsday-redirect" content="stub">\n'
        f'<link rel="stylesheet" href="{css}" />\n'
        f'<link rel="canonical" href="{href}">\n'
        f'<meta http-equiv="refresh" content="0; url={href}">\n'
        "</head>\n"
        "<body>\n"
        f'<p>Diese Seite ist umgezogen. <a href="{href}">Weiter zur neuen Adresse</a>.</p>\n'
        '<script src="https://neatstats.net/view.js"></script>\n'
        "</body>\n"
        "</html>\n"
    )


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    dist = Path(argv[0])
    for old_rel, new_rel in REDIRECTS.items():
        target = dist / new_rel
        old = dist / old_rel
        if not target.is_file():
            print(f"FEHLER: Ziel fehlt im Build: {new_rel}")
            return 1
        if old.exists() and "<meta http-equiv=\"refresh\"" not in old.read_text(encoding="utf-8", errors="replace"):
            print(f"FEHLER: an {old_rel} liegt schon eine echte Seite, Stub würde sie überschreiben")
            return 1
        old.parent.mkdir(parents=True, exist_ok=True)
        old.write_text(stub_html(old_rel, new_rel), encoding="utf-8")
    print(f"{len(REDIRECTS)} Weiterleitungsseiten geschrieben")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
