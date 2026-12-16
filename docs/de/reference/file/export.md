---
title: Datei > Exportieren
---

Das Menü `Datei > Exportieren` bietet nur drei Optionen: `CSV-Dateien (kommagetrennte Werte)`, `Portfolio Performance XML` und `Taxonomie exportieren`.

## CSV-Dateien (kommagetrennte Werte)

Wenn du die Option `CSV-Dateien` auswählst, erscheint ein zusätzliches Panel, in dem du die Art der zu exportierenden Informationen angeben kannst. Die exportierte CSV-Datei verwendet die UTF-8-Kodierung, eine universelle und weit verbreitete Methode zur Umwandlung von Text in Bytes. Diese Kodierung kann jedes Zeichen im Unicode-Standard darstellen und umfasst über 140.000 Zeichen aus verschiedenen Sprachen und Schriftsystemen. Die Bedeutung der Kodierung wird deutlich, wenn die CSV-Datei importiert wird. Die meisten Programme wie Excel können die Kodierung korrekt erkennen. Für die Importfunktion von PP ist es jedoch entscheidend, die richtige Kodierung auszuwählen.


Abbildung: Dialog zum Exportieren einer CSV-Datei aus demo-portfolio-04.xml.{pp-figure}

![](./images/export-csv-file.png)


Wie in Abbildung 1 zu sehen ist, gibt es zwei Depotkonten (EUR und USD) und ein Wertpapierkonto (broker-A). Das USD-Depotkonto wird für share-3 verwendet, das in USD angegeben ist.

Wenn du Wertpapiere in einer anderen Währung als der Basiswährung des Portfolios hast, wie in Abbildung 1, kannst du die historischen Kurse in die Basiswährung umrechnen, indem du `Alle Kurse der Wertpapiere in die Portfolio-Basiswährung umrechnen` anhakst. Beachte, dass diese Option die Kaufpreise, Gebühren usw., die möglicherweise in einer anderen Währung angegeben sind, nicht umrechnet.

### Depotkonto-Transaktionen

Für jedes *Depotkonto* kannst du alle Transaktionen (Kauf, Verkauf, Einzahlung, …) exportieren. Für jede Transaktion werden folgende Felder exportiert: `Datum, Typ, Wert, Transaktionswährung, Steuern, Anteile, ISIN, WKN, Ticker-Symbol, Wertpapiername` und `Notiz`.

Es ist *nicht* möglich, mehrere Konten auszuwählen.

### Wertpapierkonto-Transaktionen

Aus dem Wertpapierkonto werden nur Kauf- und Verkaufstransaktionen exportiert; *keine* Dividenden. Folgende Felder werden exportiert: `Datum, Typ, Wert, Transaktionswährung, Bruttobetrag Währung, Bruttobetrag, Wechselkurs, Gebühren, Steuern, Anteile, ISIN, WKN, Ticker-Symbol, Wertpapiername` und `Notiz`. Leider enthält das Datum die Uhrzeit der Transaktion (z. B. 2021-01-15T00:00), wodurch es in Excel als Textfeld behandelt wird. Du kannst in Excel ein benutzerdefiniertes Datumsformat erstellen, um solche Datumsangaben zu verarbeiten.

### Wertpapiere

- Stammdaten: Für jedes Wertpapier im Portfolio werden folgende Felder exportiert: `ISIN, WKN, Ticker-Symbol, Wertpapiername, Währung` und `Notiz`.

- Alle historischen Kurse: Organisiert mit einer eigenen Spalte für jedes Wertpapier, wobei das Ticker-Symbol als Spaltenüberschrift verwendet wird. Jedes Datum mit einem historischen Kurs entspricht einer Zeile mit dem jeweiligen Preis in der entsprechenden Spalte. Wenn ein Wertpapier für ein bestimmtes Datum keinen erfassten Preis hat, bleibt die entsprechende Zelle leer.

- Alle Transaktionen und Dividenden: Mit dieser Option kannst du alle Kauf-, Verkaufs- und Dividenden-Transaktionen exportieren. Die exportierten Felder sind (auf Deutsch): Datum, ISIN, Name, Typ, Transaktion, Preis, Anzahl, Kommission und Steuern. Das Datumsformat enthält keine Uhrzeit-Information.

- VINIS-App: Die VINIS-App ist eine mobile Anwendung für iPhone und Apple Watch, die Nutzern hilft, ihre finanziellen Ziele festzulegen, zu verfolgen und zu erreichen. Die App ermöglicht es, benutzerdefinierte Ziele und Kennzahlen zu erstellen und sie mit externen Datenquellen wie Google Sheets, Excel oder Numbers-Dokumenten zu verknüpfen. Die App bietet außerdem Visualisierungs-, Vorhersage- und Erinnerungsfunktionen, um den Fortschritt zu überwachen. Folgende Felder werden exportiert: Fondssumme, Kaufpreis Wertpapiere, Marktpreis Wertpapiere, Gesamtkaufpreis, Gesamtwert Marktpreis, Erträge laufendes Jahr, Erträge letztes Jahr, Erträge gesamt, Kursgewinne laufendes Jahr, Kursgewinne letztes Jahr, Kursgewinne gesamt, Realisierte Kursgewinne laufendes Jahr, Realisierte Kursgewinne letztes Jahr, Realisierte Kursgewinne gesamt.

### Historische Kurse

Ähnlich wie bei der vorherigen Beschreibung „Alle historischen Kurse" enthält der Export alle verfügbaren Preise für das ausgewählte Wertpapier. Die exportierten Daten umfassen zwei Felder: `Datum` (ohne Uhrzeit) und `Kurs`.


## Portfolio Performance XML

Dieser Befehl ist identisch mit dem Befehl [Datei > Speichern](save.md) oder dem Menübefehl `Datei > Speichern unter` mit der Option XML.

## Taxonomie exportieren

Mit diesem Befehl kannst du alle Taxonomien, die in deinem Portfolio verfügbar sind, in eine JSON-Datei exportieren. Diese JSON-Datei definiert, wie Finanzinstrumente gruppiert und kategorisiert werden. In diesem Beispiel aus [demo-project-04.xml](../../assets/portfolios/demo-portfolio-04.xml) heißt die Taxonomie `My Taxonomy` und unterteilt die Bestände in zwei Kategorien: `EUR` und `Non-EUR`. Jede Investition oder jedes Konto (wie `share-1`, `share-3` oder `broker-A`) wird aufgelistet und einer dieser Kategorien zugeordnet. Einige Investitionen enthalten auch ein Ticker-Symbol, damit sie eindeutig identifiziert werden können. Die Prozentangaben (hier 100 %) zeigen, dass die gesamte Investition zu dieser Kategorie gehört.

``` json
    [
        {
            "name": "My Taxonomy",
            "color": "#8de0c2",
            "categories": [
            {
                "name": "EUR",
                "color": "#ada2b4"
            },
            {
                "name": "Non-EUR",
                "color": "#95c387"
            }
            ],
            "instruments": [
            {
                "identifiers": {
                "name": "share-1",
                "ticker": "DTE.DE"
                },
                "categories": [
                {
                    "path": [
                    "EUR"
                    ],
                    "weight": 100.0
                }
                ]
            },
            {
                "identifiers": {
                "name": "share-2",
                "ticker": "TMV.DE"
                },
                "categories": [
                {
                    "path": [
                    "EUR"
                    ],
                    "weight": 100.0
                }
                ]
            },
            {
                "identifiers": {
                "name": "broker-A (EUR)"
                },
                "categories": [
                {
                    "path": [
                    "EUR"
                    ],
                    "weight": 100.0
                }
                ]
            },
            {
                "identifiers": {
                "name": "share-3",
                "ticker": "ADBE"
                },
                "categories": [
                {
                    "path": [
                    "Non-EUR"
                    ],
                    "weight": 100.0
                }
                ]
            },
            {
                "identifiers": {
                "name": "broker-A (USD)"
                },
                "categories": [
                {
                    "path": [
                    "Non-EUR"
                    ],
                    "weight": 100.0
                }
                ]
            }
            ]
        }
    ]
```
