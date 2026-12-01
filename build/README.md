# Bauvorlagen für die Französisch-/Englisch-Trainer (Emil und Johanna)

- `franz_template.html` – gemeinsame Vorlage (Platzhalter `__DATA__`, `__ICON64__`, `__ICON180__`)
- `vokabeln.py` – Emils Französischwörter (Dis donc! 5 und 6), eine Liste pro Unité/Partie
- `vokabeln_johanna.py` – Johannas Französischwörter
- `englisch_johanna.py` – Johannas Englischwörter
- `build_franz.py` – baut `emil/franzoesisch.html` (`python3 build/build_franz.py`)
- `build_franz_johanna.py` – baut `einmaleins/franzoesisch.html` und `einmaleins/englisch.html`
  (erwartet das Repo `einmaleins` als Nachbarordner von `emil`)

Eintragsformat: `[Deutsch, Fremdsprache]`, optional `[... , [weitere akzeptierte Antworten]]`, `"!"` = nicht am Komma aufteilen;
`"wort1/wort2"` = Paar männlich/weiblich (zwei Felder); Listen-Flags: `hidden`, `current`, `book`, `part2`.
Nach dem Bauen: Dateien über https://github.com/simonsteppacher/<repo>/upload/main hochladen.
