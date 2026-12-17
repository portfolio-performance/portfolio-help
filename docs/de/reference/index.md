---
title: Referenzhandbuch
---

Das `Referenzhandbuch` ist rund um die Benutzeroberfläche (`UI`) des Programms aufgebaut und bietet Nutzern, Entwicklern und Mitwirkenden eine einfache und effiziente Möglichkeit, relevante Informationen zu finden. Beachte, dass es zwischen den Menüsystemen auf Apple- und Windows-Computern geringfügige Unterschiede gibt (siehe Abbildung 1 für Apple und Abbildung 2 für Windows).

=== "Apple-Menü"

    Abbildung: oberes Menü für Apple-Computer. {class=pp-figure}

    ![](images/menu-system-apple.svg)

    *Sieh dir [dieses Video](../assets/videos/Menu-system-Portfolio-Performance.mp4) an, um die Menüs in Aktion zu sehen.*

=== "Windows-Menü"

    Abbildung: oberes Menü für Windows-Computer. {class=pp-figure}

    ![](images/menu-system-windows.svg)

Mehrere Menüs enthalten Untermenüs, z. B. `Datei`  &rsaquo; `Neu`, `Datei`  &rsaquo; `Import`, `Ansicht` &rsaquo; `Optionen`, ... Sie werden mit dem **:material-greater-than:**-Symbol gekennzeichnet. Eine textuelle Darstellung aller Menüs und Untermenüs findest du weiter unten.

Die Struktur des Abschnitts `Referenz` des Handbuchs spiegelt das oberste Menü und die Untermenüs des Programms wider, mit Abschnitten wie `Datei`, `Ansicht`, `Transaktion` oder `Datei` &rsaquo; `Import`. Siehe die Seitenleiste dieser Seite, oder – wenn du dies auf einem kleinen/Mobil-Bildschirm liest – das :material-menu:-Hamburger-Menü.

```
Datei
├── Neu
│   ├── Datei
│   ├── Wertpapier
│   ├── Kryptowährung
│   ├── Wechselkurs
│   ├── Verbraucherpreisindex
│   ├── Taxonomie
│   └── Beobachtungsliste
├── Öffnen... Ctrl+O
├── Zuletzt geöffnet
│   ├── ...
│   ├── Liste löschen
├── Speichern Ctrl+S
├── Speichern als... Ctrl+S
│   ├── Passwortgeschützt (AES-256)
│   ├── Binär
│   ├── XML
├── Alle speichern
├── Währung >
│   ├── EUR (Euro)
│   ├── USD (US-Dollar)
│   ├── A - D >
│   │   ├── AED (Vereinigte Arabische Emirate Dirham)
│   │   ├── ...
│   │   ├── DZD (Algerischer Dinar)
│   └── E - I >
│   ├── ...
├── Werkzeuge
│   ├── Plausibilitätsprüfung...
│   ├── Reparatur: Wiederherstellen ...
├── Import
│   ├── PDF-Bankdokumente
│   ├── CSV-Dateien (kommagetrennte Werte)
│   ├── Vorlagen >
│   │   ├── comdirect Musterdepot
│   │   ├── ...
│   │   ├── eigene Vorlagen
│   ├── XML-Dokumente (experimentell)
│   ├── Interactive Brokers: Activity Flex Query
│   └── Debug: Text aus PDF erstellen...
├── Export
│   ├── CSV-Dateien (kommagetrennte Werte) .. Ctrl+Shift+S
│   ├── Portfolio Performance XML
├── Datei schließen
└── Beenden Ctrl+Q
```

```
Ansicht
├── Optionen
│   ├── Immer mit 'Alle Transaktionen' in diesem Bereich beginnen
│   ├── Immer mit der letzten Ansicht beginnen
│   ├── Seitenleiste ausblenden ... Ctrl+K
│   ├── Informationsbereich ausblenden ... Ctrl+L
│   ├── Diskreter Modus
├── Wertpapiere
├── ├── Alle Wertpapiere
├── Konten
├── ├── Girokonten
├── ├── Depotkonten
├── ├── Sparpläne
├── ├── Alle Transaktionen
├── Berichte
│   ├── Vermögensübersicht
|   |   |── Diagramm
|   |   ├── Bestände
│   ├── Performance
│       ├── Berechnung
│       ├── Diagramm
│       ├── Rendite / Volatilität
│       ├── Wertpapiere
│       ├── Zahlungen
│       └── Trades
├── Taxonomien
└── Allgemeine Daten
    ├── Währungen
    ├── Einstellungen
    └── Kurs-Update-Status
```

```
Transaktion
├── Kauf ...
├── Verkauf ...
├── Lieferung (eingehend) ...
├── Lieferung (ausgehend) ...
├── Wertpapierübertrag ...
├── Dividende ...
├── Einzahlung ...
├── Entnahme ...
├── Zinsen ...
├── Zinsbelastung ...
├── Gebühren ...
├── Gebührenrückerstattung ...
├── Steuern ...
├── Steuernrückerstattung ...
└── Übertrag zwischen Konten ...
```

```
Online
├── Kurse aktualisieren ... Ctrl+U, K
├── Kurse aktualisieren (nur aktive Wertpapiere) ... Ctrl+U, A
├── Kurse aktualisieren (nur gehaltene Wertpapiere) ... Ctrl+U, H
└── Kurse aktualisieren (ausgewähltes Wertpapier) ... Ctrl+U, T
```

```
Hilfe
├── Willkommen
├── Über Portfolio Performance
├── Einstellungen ...
├── Auf Updates prüfen ...
├── Neu & Bemerkenswert
├── Änderungsprotokoll
├── Handbuch
├── Forum
├── Anleitungen
├── Ein Problem melden...
├── Übersetzungsteams beitreten
├── Quellcode auf Github
├── Fehlerprotokoll anzeigen
├── Fehlerprotokoll speichern ...
└── Debug: GUI zurücksetzen ...
```

