---
title: Klassifizierung benutzen
---
Wenn du eine Klassifizierung aus der Seitenleiste oder dem Ansicht-Menü auswählst, wird die Klassifizierung im Hauptbereich angezeigt. Der Header enthält die Standard-Daten-Icons, ein Suchfeld, den Berichtszeitraum-Selektor und sieben Anzeigeoptionen.

Abbildung: Hauptbereich einer Klassifizierung. {class=pp-figure}

![](images/taxonomies-definition.svg)

## Definitionansicht

Standardmäßig zeigt die Definitionansicht eine Tabelle mit den fünf Spalten:

- **Gewicht**: Das Gewicht stellt den Anteil oder Prozentsatz dar, den ein Wertpapier zu seinem Gesamtwert beitragen kann. Ein Gewicht von 100 % bedeutet, dass alle Wertpapiere in die Berechnung des Gesamtwerts einbezogen werden. Dieses Feld wird in der Rebalancing-Ansicht verwendet.

- **Farbe**: Jede Kategorie wird automatisch eine Farbe zugewiesen. Du kannst die Farbe über das Kontextmenü ändern.

- **Aktueller Wert**: Der Marktwert eines Wertpapiers am aktuellen Tag. Für eine Kategorie ist dies der summierte Marktwert aller dieser Kategorie zugewiesenen Wertpapiere. Zum Beispiel beträgt am 2024-07-08 der Marktwert von Daimler Trucks 20 Aktien x 36,36 EUR = 727,20 EUR und für Mercedes: 10 Aktien x 65,47 EUR = 654,70 EUR. Der Gesamtwert der Kategorie beträgt somit 727,20 EUR + 654,70 EUR = 1381,90 EUR. Beachte, dass es eine erhebliche Anzahl nicht zugewiesener Wertpapiere in `meineKlassifizierung` gibt. Ausländische Wertpapiere (z. B. Amazon) werden in der Base Währung berechnet.

- **Aktuell %**: Der Prozentsatz eines Wertpapiers oder einer Kategorie relativ zur unmittelbaren übergeordneten Kategorie. Zum Beispiel repräsentieren die 727,20 EUR von Daimler 52,62 % des Werts in der unmittelbaren übergeordneten Kategorie `Base Währung`. Die 1381,90 EUR der Kategorie `Base Währung` sind 27,98 % der höchsten Kategorie `meineKlassifizierung`.

- **Aktuell % von Gesamt**: Der Prozentsatz eines Wertpapiers oder einer Kategorie relativ zum Gesamtwert des Depots (einschließlich zugewiesener und nicht zugewiesener Wertpapiere). Zum Beispiel repräsentieren die 1381,90 EUR der Kategorie `Base Währung` nur 6,25 % des Gesamtwerts des Depots.

Mit dem Daten-Icon :gear: Gear-Icon können weitere Felder hinzugefügt werden: Kategorie-Schlüssel, Symbol, ISIN, Notiz, Forex (Wechselkurs, Aktueller Wert**), Erwartete Rendite und Attribute. Der `Aktuelle Wert **` ist der Wert des Wertpapiers in der Originalwährung ohne jegliche Umrechnung.

Das :material-upload:-Icon, `Daten als CSV exportieren`, speichert die auf dem Bildschirm angezeigte Tabelle als CSV-Datei.

Standardmäßig wird das gesamte Depot in die Tabelle einbezogen. Mit dem :material-filter:-Icon kannst du das Ergebnis auf nur Wertpapiere und Kategorien beschränken, deren Wert nicht null ist, oder auf nur die aktiven Konten/Wertpapiere. Das Ergebnis kann auch auf die verfügbaren Wertpapierkonten beschränkt werden, mit oder ohne ihre jeweiligen Referenz-Depots.

Wenn du eine lange Tabelle hast, kannst du das Suchfeld verwenden. Zum Beispiel ist die Klassifizierung Regionen (MSCI) ziemlich detailliert. Um eine Aktie aus Mexiko zu finden, müsstest du normalerweise die Kategorie Emerging Markets > Amerika > Mexiko aufklappen (Doppelklick). Das Suchfeld bietet eine schnellere Alternative.


## Rebalancing-Ansicht

Rebalancing ist eine Strategie, um ein Depot, das von einer angestrebten Asset Allocation abweicht, wieder in Einklang zu bringen [[Wikipedia](https://en.wikipedia.org/wiki/Rebalancing_investments)]. Jede Klassifizierung (wie Branchen oder Regionen) kann als Grundlage für die angestrebte Asset Allocation verwendet werden. Typischerweise würdest du jedoch deine eigene Klassifizierung verwenden.
Abbildung: Rebalancing-Ansicht. {class=pp-figure}

![](images/taxonomies-rebalancing.svg)

Der erste Schritt im Rebalancing-Prozess besteht darin, die angestrebte `Allocation` für jede Kategorie und das `Gewicht` jedes Wertpapiers einzugeben.

- Allocation: Der gewünschte Prozentsatz jeder Unterkategorie innerhalb der übergeordneten Kategorie einer Klassifizierung. Die Summe der Allocations innerhalb einer Kategorie muss immer 100 % ergeben.
- Gewicht: Der Anteil oder Prozentsatz, den ein Wertpapier zu seinem Gesamtwert beitragen kann. Ein Gewicht von 100 % bedeutet, dass der gesamte Wert des Wertpapiers in die Berechnung seines tatsächlichen Beitrags einbezogen wird. Ein Gewicht von 50 % bedeutet, dass nur die Hälfte des Wertpapierwerts zu seinem tatsächlichen Wert beiträgt. Ein Gewicht von 0 % entfernt das Wertpapier aus der Kategorie und placing es in die Liste `Ohne Klassifizierung`.

Der Rebalancing-Prozess berechnet den Zielwert für jede Kategorie basierend auf ihrer Allocation und dem Gesamtwert des Depots. Wenn der tatsächliche Wert vom Zielwert abweicht, berechnet das System die Differenz (Delta). Dann bestimmt es, wie viel jedes Wertpapier innerhalb der Kategorie basierend auf seinem Gewicht erhöht oder verringert werden sollte.

Zum Beispiel beträgt der Gesamtwert von `meineKlassifizierung` 5292,73 EUR, bestehend aus 1376,50 EUR aus der Base Währung und 3916,23 EUR (!) aus den Fremdwährungen. Die Kategorie Base Währung sollte jedoch 30 % des Gesamtwerts oder 1587,82 EUR betragen. Es gibt also eine Differenz von -211,32 EUR (-13,31 %) zwischen Ziel- und Istwert (siehe Abbildung 2).

Um diese Unterkategorie zu rebalancieren, müsstest du Wertpapiere verkaufen. Für sowohl Daimler als auch Mercedes, die jeweils ein Gewicht von 100 % haben, würdest du 105,66 EUR von jedem Wertpapier verkaufen. Das entspricht ungefähr 2,9 Aktien von Daimler und 1,6 Aktien von Mercedes.


## Kreisdiagramm

Abbildung: Kreisdiagramm des Depots + vergrößerte Varianten. {class=pp-figure}

![](images/taxonomies-pie-chart.svg)

Das Kreisdiagramm, das das gesamte Depot in Abbildung 3 darstellt, erscheint einfach und unvollständig, weil nicht alle Wertpapiere Kategorien innerhalb von `meineKlassifizierung` zugewiesen sind. Aus Abbildung 1 lässt sich ableiten, dass ungefähr 28 % der Wertpapiere zugewiesen sind, dargestellt durch das violett gefärbte Segment.

Durch Klicken auf ein Segment des Kreisdiagramms kannst du in diesen bestimmten Bereich zoomen. Das zweite Kreisdiagramm in der Mitte von Abbildung 3 zeigt die Kategorien innerhalb von `meineKlassifizierung`, wie Base Währung und Fremdwährungen. Das dritte Kreisdiagramm fokussiert sich speziell auf die Kategorie `Base Währung`.

## Donut-Diagramm

Abbildung: Donut-Diagramm des Depots. {class=pp-figure}

![](images/taxonomies-donut-chart.png)

Das Donut-Diagramm stellt das gefilterte Ergebnis der Klassifizierung dar. Es ist somit die grafische Darstellung der Spalte `Aktuell % von Gesamt` in Abbildung 1. Mit dem :gear:-Icon kannst du wählen, ob die Kategorie `Ohne Klassifizierung` einbezogen wird. 

## Tree Map

Eine Tree Map ist eine Art Diagramm, das Rechtecke zur Visualisierung von Daten verwendet. Jedes Rechteck repräsentiert ein Wertpapier, und die Größe des Rechtecks entspricht dem Marktwert des Wertpapiers. Ähnlich wie beim Donut-Diagramm spiegelt die Tree Map den Wert der Wertpapiere wider. Allerdings wird in der Tree Map der Prozentsatz durch die Fläche der Rechtecke statt durch Segmente dargestellt. Jede Kategorie wird auch durch eine andere Farbe unterschieden. Wie beim Donut-Diagramm hast du die Möglichkeit, die Kategorie `Ohne Klassifizierung` einzubeziehen.

Abbildung: Tree Map des Depots. {class=pp-figure}

![](images/taxonomies-tree-chart.png)

Abbildung: Gear-Menü der Tree Map. {class=align-right}

![](images/taxonomies-tree-chart-menu-gear.png)

Mit dem `:gear:`-Icon kannst du das Grundfarbschema des Diagramms auswählen (siehe Abbildung 6). Du kannst wählen zwischen: `Grün-Gelb-Rot`, `Grün-Weiß-Rot`, `Grün-Grau-Rot`, `Blau-Grau-Orange` und `Gelb-Weiß-Schwarz`. Die tatsächliche Farbe der Rechtecke kann durch die `Klassifizierung` eines Wertpapiers oder durch die Performance des Wertpapiers bestimmt werden.

Wähle `Farbe nach Klassifizierung`, um jeder Kategorie der Klassifizierung eine andere Farbe zuzuweisen. Alternativ wähle `Farbe nach True-time Weighted Rate of Return (Cumulative)`, um Farben basierend auf der TTWROR-Performance des Wertpapiers zuzuweisen. Für diese Option musst du auch den `Berichtszeitraum` festlegen (z. B. Aktuelles Jahr (YTD) in Abbildung 5). Wertpapiere mit negativer Performance werden näher an der dritten Farbe des Farbschemas dargestellt, während positive Performance näher an der ersten Farbe dargestellt wird. In Abbildung 5 wird das Farbschema `Blau-Grau-Orange` verwendet.

Der (Unter-)Kategoriename, wie `Rohstoffe`, der gruppierten Wertpapiere kann über die Option `Überschriften anzeigen` hinzugefügt werden.

Beim Hoveren über ein Wertpapier wird ein `Kategorie-Breadcrumb` unter dem Tree-Diagramm angezeigt. Zum Beispiel war in Abbildung 5 der Cursor über der Mercedes-Aktie positioniert und zeigte den Breadcrumb-Pfad beginnend bei `Asset Allocation Klassifizierung > Risikobasierter Depotteil > Westeuropa > Mercedes Benz Group AG`.


## Gestapeltes Diagramm

Abbildung: Gestapeltes Diagramm des Depots. {class=pp-figure}

![](images/taxonomies-stacked-chart.png)

Ein gestapeltes Diagramm ist eine Art Diagramm, das Daten als eine Serie farbiger Linien darstellt, wobei jede Linie eine Kategorie repräsentiert. Die Position der Linie auf der Y-Achse entspricht dem kumulativen Wert der Kategorie. Die Linien werden übereinander gestapelt, um den Gesamtwert aller Kategorien kombiniert darzustellen, was 100 % entspricht. Standardmäßig werden die Kategorien von groß nach klein gestapelt, wobei die größte Kategorie am unteren Rand des Diagramms liegt. Die Reihenfolge der Stapelung kann über das :gear:-Icon angepasst werden, sodass Balken nach Größe oder nach ihrer Position in der Klassifizierungsliste gestapelt werden.

Sowohl das gestapelte Diagramm als auch das gestapelte Flächendiagramm tragen die Zeit auf der X-Achse ab, bestimmt durch den ausgewählten Berichtszeitraum (Standard = 1 Jahr).

## Gestapeltes Flächendiagramm

Abbildung: Gestapeltes Flächendiagramm des Depots. {class=pp-figure}

![](images/taxonomies-stacked-area-chart.png)

Die Y-Achse des gestapelten Flächendiagramms repräsentiert den tatsächlichen Geldwert verschiedener Kategorien über die Zeit. Ähnlich wie beim gestapelten Diagramm zeigt es die kumulativen Werte der gestapelten Kategorien. Anders als beim gestapelten Diagramm, bei dem die Werte 100 % ergeben, zeigt das gestapelte Flächendiagramm die tatsächlichen Geldbeträge für jede Kategorie über die Zeit.
