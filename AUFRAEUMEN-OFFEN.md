# AUFRÄUMEN – Status und offene Entscheidungen

Branch: `chore/lore-aufraeumen`. Validator: `scripts/validate-lore.py` (im Deploy-Workflow verankert), Stand 0 Fehler.

## Erledigt

- Phase 1: Werkstatt-Dateien nach `content/produktion/`. Bot-, Viktor-Weiss- und Musik-Konfiguration nach `content/produktion/{bots,charaktere,musik}/`. Show-Runtime nach `content/produktion/shows/`. Die Engine lädt sie (svc-agents, Branch `chore/produktions-runtime-laden`).
- Phase 2:
  - `Assets/Sateliten` → `Assets/Satelliten` (Pfade in Content und Exporter angepasst).
  - `Gruppen/Zeros` und `Gruppen/DerStack`: Langtext ist jetzt `index.md`, die Einleitung steht als Abschnitt „Kurzfassung“. Die zweite Datei ist entfernt.
  - Titel eindeutig: Timeline-Einträge mit Zusatz „(Timeline)“, „Die Jagd um Laura – Radioserie“, Erzählung mit „(Erzählung)“.
- Phase 3:
  - `subcategory` nur für Dateien unterhalb eines Unterordners.
  - Bild-Alt-Text nicht mehr im `content`.
  - Doppelte Schrägstriche in Bot-URLs entfernt.
  - `id` ist stabil (Slug aus dem Quellpfad) statt positionsabhängig.

## Entscheidungen für Menschen

1. **Weiterleitungen.** Öffentliche URLs haben sich geändert:
   - `story/lore/Assets/Sateliten/*` → `Satelliten/*` (6 Seiten)
   - `Gruppen/Zeros/zeros.html` und `Gruppen/DerStack/der-stack.html` → `index.html`
   - `Redaktion/*` (Seiten entfallen)
   - Audio der Hörbuch-Datei: `Redaktion/Hoerbuecher/…` → `Erzaehlungen/…`
   Der Hosting-Mechanismus (Bunny) ist im Repo nicht dokumentiert. Bitte Weiterleitungen dort anlegen oder bewusst verzichten.
2. **Root-`href`.** Die Startseite des Exports bleibt bei `dist/story/index.html`. Das Schema `dist/index.html` würde die öffentliche Startseite verschieben. Der Validator akzeptiert diese Ausnahme ausdrücklich.
3. **Alte Exporter-Kopie.** `tools/website_generation/build_lore_html_impl.py` wird nicht verwendet, außer von `tools/website_generation/build_lore_html.py`. Entfernen würde auch den dortigen Test-Import berühren (`test_inject_umami_loader.py` nutzt das Modul derselben Gruppe). Bitte entscheiden, ob der ganze Ordner entfernt werden soll.
4. **Generierte Dateien.** `weltdesign/worldmodel/*.json` und `svc-werbung/.../entity_index.json` enthalten Auszüge aus den geänderten Seiten. Sie müssen nach dem Umbau neu erzeugt werden.
5. **Grenzfälle.** `Radio/index.md` und `Radio/programm.md`: Die Zeilen mit Links auf Produktionsdokumente sind entfernt. Pipeline- und Finanzierungsabsätze sind noch nicht ausgelagert.
6. **Staffelplan** `Radio/Die-Jagd-um-Laura/staffelplan.md` bleibt öffentlich. Spoiler-Frage offen.
7. **Bot-Lore-Teil** (Persönlichkeit, Sendeplatz) bleibt unter `Radio/Bots/`.
8. **Hörbuch-Ordner** `Erzaehlungen/Wir-berichten…/` enthält Audio und Cover. Der Ordner heißt wie die Erzählungsdatei. Ob das so bleiben soll, bitte bestätigen.

## Dünne Einträge (Phase 5, nicht erfinden)

- `Gruppen/Orden/index.md` (140 Zeichen)
- `Assets/Pflanzen/Kiefer.md` (386 Zeichen)
- `Assets/Pflanzen/Pappel.md` (396 Zeichen)
- `Kanon/Ziele/index.md` (397 Zeichen)

Eintrag ausbauen – Stichpunkte nötig.
