---
title: Wertpapierkonten
---

Die Ansicht `Wertpapierkonten` bietet eine [Zwei-Bereich-Ansicht](../../../how-to/user-interface.md) (siehe Abbildung 1) aller Wertpapierkonten innerhalb des Portfolios. Der Hauptbereich zeigt eine Liste aller Wertpapierkonten, während der Informationsbereich im unteren Panel detaillierte Informationen zum ausgewählten Konto liefert.

Abbildung: Beispiel für Wertpapierkonten. {class=pp-figure}

![](images/sb-accounts-securities-accounts.png)

## Hauptbereich

Ein Wertpapierkonto enthält deine Wertpapiere und wird für den Handel verwendet. Verwende das Datenwerkzeug-Symbol :octicons-feed-plus-16:, um ein neues Konto hinzuzufügen. Für jedes Wertpapierkonto wird der Gesamtwert seiner Bestände als `Volumen der Wertpapieranlagen` angezeigt, sowie der Gesamtsaldo des [Referenzkontos](../../../concepts/portfolio-performance-terminology.md#stammdaten). Ein Wertpapierkonto wird meist nach dem Broker oder der Bank benannt, die du für den Kauf oder Verkauf nutzt. Aber andere Varianten sind möglich. Zum Beispiel könntest du alle deine Bitcoin-Investitionen in einem separaten Konto `Kryptowährung` sammeln oder zwischen deinem Konto und dem deines Partners unterscheiden.

Es ist erwähnenswert, dass, obwohl das Portfolio vier Depotkonten hat (siehe [Abbildung 1](images/sb-accounts-deposit-accounts.png) im Abschnitt Depotkonten), nur eines davon, namens `Depotkonto`, als Referenzkonto festgelegt ist. Dieses Referenzkonto wird für die Abwicklung von Buchungen verwendet, wenn kein anderes Konto explizit zugewiesen wird. Der Informationsbereich (unteres Panel) zeigt die Ansicht `Ertragsrechnung` für das ausgewählte Wertpapierkonto.

## Informationsbereich

Der Informationsbereich enthält vier Tabs: `Ertragsrechnung`, `Buchungen`, `Diagramm` und `Bestände`.

### Ertragsrechnung

Der Tab `Ertragsrechnung`, dargestellt in Abbildung 1, ist standardmäßig ausgewählt. Er enthält Details wie die Anzahl der Anteile, den Namen und die ISIN des Wertpapiers, den letzten Kurs, den Kaufwert, den Gesamtwert (berechnet als Anteile multipliziert mit dem Kurs) und den Anteil des Wertpapiers am Gesamtportfolio. Es ist dieselbe Tabelle wie im Menü [Ansicht > Berichte > Ertragsrechnung](../../view/reports/statement/index.md), aber beschränkt auf das ausgewählte Wertpapierkonto.

Mit dem :gear:-Symbol `Spalten anzeigen oder ausblenden` kannst du zahlreiche weitere Felder wie Kaufpreis, Dividenden und viele andere hinzufügen. Diese Felder werden ausführlich in [Ansicht > Berichte > Ertragsrechnung](../reports/statement/index.md#verfugbare-spalten) beschrieben. Das Symbol :material-upload: „Daten als CSV exportieren" ermöglicht es dir, die angezeigte Tabelle als CSV-Datei zu speichern.

### Buchungen

Dieser Abschnitt zeigt eine Tabelle mit allen Buchungen, die mit dem gewählten Wertpapierkonto verbunden sind. Die Tabelle bietet detaillierte Informationen zu jeder Buchung, wie Datum, Buchungstyp, betroffenes Wertpapier, Menge, Kurs, Gebühren und andere relevante Daten. Siehe [Ansicht > Konten > Alle Buchungen](all-transactions.md) für weitere Informationen zu den verfügbaren Feldern und zur Anpassung der Tabelle mit den Datenwerkzeugen.

### Diagramm

Der Tab `Diagramm` zeigt ein bestimmtes Liniendiagramm mit dem Marktwert des ausgewählten Kontos über die Zeit (z. B. Broker-Konto in Abbildung 2), das investierte Kapital seit der ersten Buchung in diesem Wertpapierkonto und die Differenz zwischen beiden.

Abbildung: Diagramm aus Wertpapierkonto (Informationsbereich). {class=pp-figure}

![](images/sb-accounts-securities-accounts-chart.png)


Durch Klicken auf einen beliebigen Punkt im Diagramm werden die tatsächlichen Daten aller drei Zeitreihen angezeigt. Mit dem :gear:-Datenwerkzeug (oben rechts) kannst du auch die Zeitreihen `Steuern (kumuliert)` und `Gebühren (kumuliert)` zum Diagramm hinzufügen. Siehe den Abschnitt zur [Benutzeroberfläche](../../../how-to/user-interface.md#) für weitere Hinweise zur Anpassung des Diagramms.

### Bestände

Das Bestandsdiagramm aus dem Wertpapierkonto hat keine zusätzlichen Datenwerkzeuge. Es ist sehr ähnlich dem Bestandsdiagramm des Portfolios; siehe [Ansicht > Berichte > Ertragsrechnung > Bestände](../../view/reports/statement/holdings.md). Durch Klicken auf einen beliebigen Teil des Diagramms werden einige zusätzliche Informationen angezeigt.

Abbildung: Bestandsdiagramm aus Wertpapierkonto (Informationsbereich). {class=pp-figure}

![](images/sb-accounts-securities-accounts-holdings.png)


## Ein oder mehrere Wertpapierkonten?

Solltest du nur ein Wertpapierkonto erstellen, um alle deine Buchungen zu halten?

- Jedes Wertpapierkonto ist mit einem entsprechenden Depotkonto verbunden, das bei der Erstellung eingerichtet wird. Wenn du ein Wertpapierkonto für eine Kauf- oder Verkaufbuchung auswählst, wird das Referenz-Depotkonto automatisch gewählt. Eine manuelle Auswahl ist in diesem Fall nicht nötig. Allerdings erfordert die Wahl eines anderen Depotkontos für die Buchung eine manuelle Auswahl mit einem zusätzlichen Klick.
- Das Tortendiagramm Berichte > Ertragsrechnung > Bestände kann für das gesamte Portfolio sehr unübersichtlich werden. Die Aufteilung in separate Konten ist eine einfache Möglichkeit, es übersichtlicher zu gestalten. Mit dem Filter kannst du beliebige Kombinationen von Wertpapier- und Depotkonten zur Anzeige erstellen. Dieser Filter kann auch in anderen Ansichten verwendet werden.
- Wenn du doppelte Wertpapiere in einem Konto hältst, wird empfohlen, separate Konten einzurichten. Der Grund dafür ist, dass Portfolio Performance die First-In-First-Out-Methode (FIFO) verwendet, bei der stets die ältesten Anteile zuerst verkauft werden. Wenn beispielsweise du und dein Partner zum unterschiedlichen Zeitpunkt dasselbe Wertpapier gekauft haben, wird bei der Zusammenführung in ein einzelnes Wertpapierkonto beim Verkauf immer der älteste Anteil priorisiert.

