# Richtlinien für das deutsche Handbuch

Diese Richtlinien gelten für alle Seiten unter `docs/de/`, egal ob du eine englische Seite übersetzt oder eine deutsche Seite überarbeitest. Ablauf, Bilder, Front-Matter und die automatischen Prüfungen beschreibt [CONTRIBUTING.md](CONTRIBUTING.md); hier steht nur, was für das Deutsche zusätzlich gilt.

## 1. Anrede

Das Handbuch spricht die Leserinnen und Leser mit **du** an.

- „du“, „dein“, „dich“ und „dir“ schreibst du klein.
- Anleitungen stehen im Imperativ: „Öffne `Datei > Neu`.“ statt „Öffnen Sie `Datei > Neu`.“
- Überarbeitest du eine Seite, die noch siezt, stelle die ganze Seite auf du um, nicht nur den geänderten Abschnitt.

## 2. Stil

- Übersetze den Inhalt, nicht Wort für Wort: Verstehe zuerst, was die englische Seite erklärt, und schreibe es dann so, wie man es auf Deutsch sagen würde.
- Schreibe kurze, aktive Sätze.
- Englische und deutsche Seite bleiben inhaltlich gleich: gleiche Abschnitte, gleiche Reihenfolge, gleiche Beispiele.

## 3. Beschriftungen aus Portfolio Performance

Menüs, Schaltflächen, Felder, Dialoge und Spalten zitierst du so, wie die **deutsche Oberfläche** sie zeigt, und setzt sie in Backticks: `Ansicht > Berichte > Performance`, `Datei > Neu > Wertpapier`, Spalte `Marktwert`. Übersetze eine englische Beschriftung nicht selbst, sondern sieh im Programm nach.

Beschreibst du dasselbe als Begriff im Fließtext, steht es ohne Backticks: „Wähle einen Berichtszeitraum, um die Performance zu sehen.“

## 4. Glossar

| Englisch | Deutsch | Hinweis |
|---|---|---|
| Portfolio Performance | Portfolio Performance | Produktname, wird nie übersetzt |
| security | Wertpapier | |
| securities account | Depot | |
| account, deposit account | Konto | |
| reference account | Referenzkonto | das Konto, das einem Depot zugeordnet ist |
| transaction | Buchung / Transaktion | Beschriftungen wie in der Oberfläche (`Buchung`, `Neue Buchung`). Im Fließtext sind beide Begriffe verbreitet: Behalte bei Änderungen den Begriff bei, den die Seite verwendet. |
| reporting period | Berichtszeitraum | |
| market value | Marktwert | |
| MVB / MVE | Anfangswert / Endwert | So heißen die Spalten im Programm. Als Begriff im Text: Marktwert zu Beginn bzw. am Ende des Berichtszeitraums. |
| cash flow | Cashflow | |
| IRR | IZF | interner Zinsfuß |
| TTWROR | TTWROR | True Time-Weighted Rate of Return, wird nicht übersetzt |
| repository, branch, commit, fork, pull request | bleiben englisch | |

Fehlt ein Begriff, nimm das Wort der deutschen Oberfläche. Gibt es dort keines, behalte den englischen Fachbegriff, wenn keine etablierte deutsche Übersetzung existiert.

## 5. Formatierung

- Übernimm die Markdown-Struktur der englischen Seite: gleiche Überschriftenebenen, Listen, Tabellen und Hinweisboxen.
- Aufzählungen beginnen mit `-`, nummerierte Listen mit `1.`.
- Titel von Hinweisboxen übersetzt du: `!!! note "Hinweis"`.
- Bildunterschriften beginnen mit `Abbildung:` statt `Figure:`, zum Beispiel `Abbildung: Neues Wertpapier anlegen. {class="pp-figure"}`.
- Codeblöcke übersetzt du nicht. Kommentare darin darfst du übersetzen, wenn es beim Verständnis hilft.
- Datei- und Ordnernamen sind in allen Sprachen gleich (`getting-started/installation.md`). Interne Links zeigen deshalb mit demselben relativen Pfad auf die deutsche Seite.
- Links auf externe Seiten bleiben unverändert.

## 6. Bilder

- Zeigt ein Screenshot die Programmoberfläche, verwende nach Möglichkeit einen Screenshot der deutschen Oberfläche und lege ihn in den `images`-Ordner neben der deutschen Seite.
- Gibt es noch keinen deutschen Screenshot, darfst du vorerst auf das Bild der englischen Seite verlinken.
- Bildunterschriften und Alternativtexte übersetzt du.

## 7. Front-Matter

`title` und `description` stehen auf Deutsch. Einträge unter `changes:` beschreibst du ebenfalls auf Deutsch.

## 8. Vor dem Pull Request

- Lies die gerenderte Seite durch (`./serve.sh de`, siehe [README.md](README.md#build-locally)).
- Prüfe Anrede, Begriffe und Beschriftungen anhand dieser Richtlinien.
- Führe die Prüfungen aus [CONTRIBUTING.md](CONTRIBUTING.md#before-you-open-a-pull-request) aus.

## Fragen

Ansprechpartner für die deutsche Übersetzung ist [Sn1kk3r5](https://github.com/Sn1kk3r5). Fragen kannst du auch im [Forum](https://forum.portfolio-performance.info/) oder in einem Issue in diesem Repository stellen.
