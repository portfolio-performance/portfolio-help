---
title: Alle Buchungen
---

# Ansicht &rsaquo; Konten &rsaquo; Alle Buchungen

Die Ansicht `Alle Buchungen` zeigt im Hauptbereich eine Tabelle mit allen Buchungen des Portfolios, sortiert nach dem Zeitpunkt der Erstellung der Buchung im Portfolio (siehe Abbildung 1). Die Standardansicht zeigt die Spalten `Datum`, `Typ`, `Wertpapier`, `Anteile`, `Kurs`, `Betrag`, `Gebühren`, `Steuern`, `Netto-Buchungswert`, `Konto`, `Gegenkonto`, `Notiz` und `Quelle` (siehe [Glossar](../../../concepts/portfolio-performance-terminology.md) für eine Definition dieser Begriffe).

Abbildung: Die Ansicht „Alle Buchungen".{class=pp-figure}

![](images/all-transactions-view.png)

Obwohl sie weniger nützlich ist als in der Ansicht `Alle Wertpapiere`, kann das Informationsfenster am unteren Rand (in Abbildung 1 nicht sichtbar) zusätzliche Details zu dem Wertpapier liefern, das mit der in der Hauptansicht ausgewählten Buchung verknüpft ist.

## Einstellungen

Abbildung: Die Schaltfläche „Spalten anzeigen oder ausblenden" (Zahnrad).{class=align-right style="width:30%"}

![](images/all-transactions-view-gear-icon.png)

Klicke auf den Spaltenkopf, um die Tabelle in aufsteigender (&and;) oder absteigender (&or;) Reihenfolge nach dieser Spalte zu sortieren. Du kannst jede Spalte durch Ziehen ihres Headers neu anordnen. Ziehe die Trennlinie zwischen zwei Spalten, um die Breite der linken Spalte anzupassen, oder doppelklicke, um sie optimal anzupassen. Du kannst eine Spalte über das Kontextmenü (Rechtsklick auf den Spaltenkopf) umbenennen oder ausblenden. Das Hinzufügen, Löschen oder Zurücksetzen der Spalten auf ihre ursprüngliche Reihenfolge erfolgt über das Symbol „Spalten anzeigen oder ausblenden" (Zahnrad-Symbol oben rechts). Die Standardspalten sind in Abbildung 1 dargestellt; sie sind auch in Abbildung 2 angehakt. Abbildung 2 zeigt eine Liste aller verfügbaren Spalten.

Wie zu sehen ist, werden alle verfügbaren Spalten angezeigt, außer `ISIN`, `Symbol` und `WKN`, die typischerweise wertpapierbezogene Begriffe sind (siehe [Glossar](../../../concepts/portfolio-performance-terminology.md)).

## Suche

In einem typischen Portfolio kann die Buchungstabelle hunderte Zeilen enthalten. Mit der Suchfunktion kannst du die angezeigten Zeilen eingrenzen. Diese Funktion durchsucht alle Zellen in jeder Spalte, und wenn eine Zelle den Suchwert enthält, wird die entsprechende Buchung (Zeile) angezeigt. Wenn du beispielsweise `share-3` in das Suchfeld in Abbildung 1 eingibst, wird die Liste auf die erste Zeile reduziert. Die Eingabe von `share` (oder auch `sh` reicht) zeigt alle Buchungen an, bei denen die Wertpapier-Spalte (tatsächlich jede Spalte) das Wort `share` enthält. Die Funktion durchsucht alle verfügbaren Spalten, ob sie angezeigt werden oder nicht. Du kannst keine Wildcards wie * oder ? verwenden, und die Suche kann nicht auf eine einzelne Spalte beschränkt werden.

## Filter

Abbildung: Die Schaltfläche „Wertpapiere filtern".{class=align-right style="width:30%"}

![](images/all-transactions-view-filter-icon.png)

Eine weitere Methode, die Anzahl der Buchungen einzuschränken, ist die Verwendung der Schaltfläche „Wertpapiere filtern" in der oberen rechten Ecke der Oberfläche. Abbildung 3 zeigt alle möglichen Optionen. Standardmäßig werden Buchungen von `Alle Buchungstypen` aus dem `Gesamten Portfolio` in der Tabelle angezeigt.

Es gibt zwei große Filtergruppen: `Daten nach Buchungstyp filtern` versus `Daten nach Portfolio und Referenzkonto filtern`. Die erste Gruppe wählt Buchungen wie alle Käufe oder Verkäufe aus. Die zweite Gruppe wählt Buchungen aus einem bestimmten Wertpapierkonto aus. Die verschiedenen Optionen sind weitgehend selbsterklärend. Der Begriff „Buchungen mit Wertpapier" ist etwas unglücklich. Ein treffenderer Begriff wäre „Buchungen mit Wertpapieren".

Der Filter funktioniert nach dem Prinzip „entweder-oder". Die Wahl einer Option aus einer Gruppe ersetzt jede vorherige Auswahl in dieser Gruppe. Zum Beispiel kannst du „Käufe und Verkäufe" oder nur „Käufe" oder nur „Verkäufe" auswählen.

Der Filterbefehl und die Suchfunktion arbeiten zusammen und ergänzen sich. Wenn du beispielsweise nach „USD" suchst und nach „Einlagen" filterst, wird nur die zweite Zeile in Abbildung 1 angezeigt: eine USD-Einlage.

Es gibt einige Einschränkungen. Zum Beispiel kannst du nur nach dem *Referenzkonto* filtern, nicht nach einem beliebigen Depotkonto wie `broker-A (USD)`. Mit der Option `Neu` kannst du jedoch einen Filter für jedes (Depot-)Konto erstellen. Beachte, dass es offenbar auch nicht möglich ist, nach Buchungen **ohne** Steuern oder Gebühren zu filteren.

Mit der Option `Verwalten` kannst du einen (neuen) benutzerdefinierten Filter umbenennen, Elemente hinzufügen oder den Filter löschen. Die Option `Einträge entfernen` setzt den Filter in der zweiten Gruppe auf das gesamte Portfolio zurück.

## Export

Abbildung: Ausgewählte Zeilen exportieren.{class=align-right style="width:30%"}

![](images/all-transactions-view-export-selected-rows.png)

Mit der Export-Schaltfläche oben rechts kannst du die angezeigte Buchungstabelle als CSV- oder JSON-Datei speichern. Nur die aktuell angezeigten Spalten und Zeilen, einschließlich der Kopfzeile, werden gespeichert.

Wenn du in der Tabelle eine Auswahl getroffen hast, bietet die Export-Schaltfläche vier statt zwei Optionen (siehe Abbildung 4), einschließlich der Möglichkeit, nur die ausgewählten Buchungen zu exportieren.

!!! Hinweis
    
    Der [Datei > Export](../../../reference/file/export.md#depotkonto-transaktionen) exportiert immer **ALLE** Buchungen. Wenn du nur an einer bestimmten Auswahl interessiert bist, verwende diese Option.

