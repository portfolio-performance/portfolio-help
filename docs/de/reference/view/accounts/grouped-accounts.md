---
title: Grupierte Konten
---

Ein Portfolio kann mehrere `Wertpapier`- und `Depot`konten enthalten. Zum Beispiel kann dein Portfolio Wertpapierkonten bei mehreren Brokers haben, jeder mit seinem eigenen Depotkonto. Alternativ möchtest du vielleicht die Investitionen, die du als Eltern tätigst, von denen für deine Kinder in verschiedene Konten trennen.

Abbildung: Filter-Menü. {class="align-right"}

![](../reports/performance/images/calculation-filter.png)

In Ansichten mit dem :material-layers-triple:-Symbol kannst du die Ergebnisse nach ausgewählten Konten filtern. Zum Beispiel kannst du in der Ansicht [Ertragsrechnung](../reports/statement/index.md) die Berechnungsergebnisse für ein bestimmtes Konto oder eine Kombination von Konten filtern (siehe Abbildung 1).

Mit der :material-layers-triple:-Ansicht `Grupierte Konten` haben diese Filter eine eigene Ansicht zur Verwaltung. Klicke auf das Menü `Ansicht > Konten > Grupierte Konten` oder wähle die Option in der Seitenleiste. Verwende die :octicons-plus-circle-16:{.green} Schaltfläche `Neuer Filter ...`, um neue Filter hinzuzufügen.

Abbildung: Grupierte Konten. {class="pp-figure"}

![](./images/sb-grouped-accounts.png)

Wie in Abbildung 2 gezeigt, enthält [demo-portfolio-05.xml](../../../assets/portfolios/demo-portfolio-05.xml) zwei `Wertpapier`konten und drei `Depot`konten. Ein Filter namens `Eltern` umfasst `Wertpapierkonto-1` und die EUR- und USD-Depotkonten. Der Filter `Kinder` zeigt nur die Ergebnisse aus `Wertpapierkonto-2` und dem EUR-Depotkonto.

Du kannst per Drag & Drop die Reihenfolge der Filter neu anordnen. Die Sortierreihenfolge der Konten innerhalb eines Filters wird durch die Sortierreihenfolge der Spalte bestimmt (klicke auf `v` oder `^` im Spaltenkopf). Nur drei Spalten können angezeigt werden: `Konten`, `Guthaben` und `Notiz`. Verwende das :gear:-Symbol `Spalten anzeigen oder ausblenden`, um die sichtbaren Spalten anzupassen.

Der Informationsbereich am unteren Rand liefert detaillierte Informationen zum im Hauptbereich ausgewählten Konto. Für weitere Details siehe die Abschnitte [Ertragsrechnung](../reports/statement/index.md), [Diagramm](../reports/statement/statement-chart.md) und [Bestände](../reports/statement/holdings.md). Diese Ansichten werden entsprechend dem im Hauptbereich ausgewählten Filter gefiltert.

Du kannst Filter auch in anderen Ansichten erstellen und verwalten. Klicke auf das :material-layers-triple:-Symbol, um auf die Filteroptionen zuzugreifen. Wenn du in anderen Ansichten, wie der Berechnungsansicht, neue Filter erstellst, werden sie automatisch der Ansicht `Grupierte Konten` hinzugefügt, wo sie erscheinen.
