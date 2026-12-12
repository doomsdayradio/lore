# AUFRÄUMEN – offene Entscheidungen und Notizen

Stand: Phase 1, erster Schritt (Branch `chore/lore-aufraeumen`).

## Erledigt in Phase 1 (Schritt 1)

- Werkstatt-Dateien nach `content/produktion/` verschoben (`git mv`):
  - `redaktion/`: Stilguide, zwei Systemprompts, Hörbuch-Skript
  - `radio/`: Redaktionsworkflow, Technik/Pipeline/Finanzierung, Skript- und Folgen-Index der Jagd um Laura
  - `vorlagen/`: Standardprofil Charaktere, Standardprofil Konflikte, Vorlage Romanerzählung
- Hörbuch-Audios und Cover nach `content/story/Erzaehlungen/Wir-berichten-selbst-wenn-keiner-mehr-zuhoert/` verschoben (Entscheidung B).
- Interne Links auf verschobene Dateien entfernt oder als Text belassen.
- Nicht verschoben, siehe unten: Profil-Konfiguration (Entscheidung A), Staffelplan, Show-Profile, Bot-Konfigurationen.

## Entscheidungen für Menschen

1. **Profil-Konfiguration (Entscheidung A, vorläufig).** Bots, Charaktere, Bands und Shows bleiben in `story/`, weil `svc-agents` (`engine/runner.py`) `character_profile` und `show_profile` direkt aus `lore.json` liest. Erst wenn `svc-agents` eine eigene Konfigurationsdatei liest, können `kind`/`runtime` und die Prompt-Abschnitte aus dem Export. Reihenfolge: zuerst Konsumenten umstellen, dann exportieren.
2. **Staffelplan der Jagd um Laura** (`Radio/Die-Jagd-um-Laura/staffelplan.md`) bleibt öffentlich, bis entschieden ist, ob er Spoiler enthält.
3. **Grenzfälle** `Radio/index.md` und `Radio/programm.md`: Die Zeilen mit Links auf Produktionsdokumente wurden entfernt. Die übrigen Werkstatt-Absätze (Pipeline, Automatisierung, Finanzierung) sind noch nicht ausgelagert.
4. **Doppelte Titel** `Wir berichten …` (Erzählung vs. Kanon-Geschichte): Welche Fassung ist kanonisch? Standard aus der Anweisung: Erzählung bekommt Zusatz „(Erzählung)“.
5. **Bot-Lore-Teil** (Persönlichkeit, Sendeplatz) unter `Radio/Bots/` lassen oder nach `Charaktere/` verschieben.

## Technische Hinweise

- `id` ist positionsabhängig (`N-slug`). Wenn Einträge entfallen oder umsortiert werden, ändern sich alle folgenden IDs. Vorschlag für Phase 3: ID aus dem Quellpfad ableiten (stabil).
- Öffentliche Seiten, die entfallen: `story/lore/Redaktion/*` (vier Seiten, siehe `site/site/sitemap.xml`). Für sie braucht es Weiterleitungen oder einen bewussten Verzicht.
- Audio-URLs der Hörbuch-Dateien ändern sich von `…/Redaktion/Hoerbuecher/…` nach `…/Erzaehlungen/…`. Weiterleitung nötig, falls extern verlinkt.
- Der aktive Exporter ist `build_lore_html_impl.py` im Repo-Root (vom Workflow aufgerufen). Die Kopie unter `tools/website_generation/` wird nicht verwendet und sollte in Phase 3 entfernt werden.
- `weltdesign/worldmodel/*.json` enthält Markdown-Auszüge der Radio-Seiten (z. B. `programm.md`). Diese Dateien sind generiert und müssen nach dem Umbau neu erzeugt werden.

## Dünne Einträge (Phase 5, nicht erfinden)

- `Gruppen/Orden/index.md` (140 Zeichen)
- `Assets/Pflanzen/Kiefer.md` (386 Zeichen)
- `Assets/Pflanzen/Pappel.md` (396 Zeichen)
- `Kanon/Ziele/index.md` (397 Zeichen)

Eintrag ausbauen – Stichpunkte nötig.
