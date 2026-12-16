---
title: Performance - Chart
---
# Performance &rsaquo; Chart

Über das Menü `Ansicht > Berichte > Performance > Chart` oder das Seitenleisten-Menü kannst du eine grafische Darstellung der relativen Performance deiner Assets über die Zeit erzeugen (siehe Abbildung 1). Die X-Achse repräsentiert die Zeit. Du kannst den gewünschten Berichtszeitraum über das Dropdown-Menü in der oberen rechten Ecke auswählen. Standardmäßig sind Berichtszeiträume von 1, 2 und 3 Jahren verfügbar. Zusätzlich hast du die Möglichkeit, einen individuellen Zeitraum über die `Neu`-Funktion zu erstellen. Siehe [Berichtszeitraum](../../../../concepts/reporting-period.md) für eine Beschreibung.

Die Y-Achse repräsentiert die kumulative Performance als Prozentsatz, beginnend bei 0% zu Beginn des Berichtszeitraums. Sie zeigt die Gesamtzunahme oder -abnahme des Asset-Werts im Vergleich zum vorherigen Zeitraum, der täglich, wöchentlich, monatlich, quartalsweise oder jährlich sein kann. Die Performance über einen längeren Zeitraum wird durch die Verzinsung der täglichen Renditen berechnet.

Abbildung: Der tägliche Performance-Chart einzelner Aktien und des gesamten Portfolios für einen individuellen 2-Jahres-Berichtszeitraum. {class=pp-figure}

![](images/performance-chart.png)

Für eine detaillierte Erklärung, wie die kumulative Performance berechnet wird, siehe den Abschnitt zur [zeitgewichteten Performance](../../../../concepts/performance/time-weighted.md). Da `share-2` erst am 30. September 2022 gekauft wurde, bleibt seine Performance bis zu diesem Datum null, was bedeutet, dass die Performance von `share-1` und dem Portfolio bis dahin identisch ist.

Die Benutzeroberfläche des Performance-Charts ähnelt der Chart-Oberfläche von [Ansicht > Berichte > Vermögensübersicht > Chart](../statement/statement-chart.md). Zum Beispiel ist das Kontextmenü identisch. In diesem Abschnitt behandeln wir nur die Unterschiede; siehe den obigen Link für die gemeinsamen Funktionen.

Mit dem Symbol `Chart konfigurieren` (:gear: oben rechts) kannst du Datenreihen zum Diagramm hinzufügen:

- Reguläre Datenreihen wie `share-1` sowie allgemeinere Reihen wie `Gesamtes Portfolio`, `Gesamtes Portfolio (vor Steuern)` oder `täglich`, `wöchentlich`, `monatlich`, ... Portfolio-Performance. Letztere repräsentieren ein tägliches, monatliches ... Balkendiagramm (siehe Abbildung 3) des gesamten Portfolios, dargestellt als periodische Balken. Du kannst positive und negative Performances über das Legenden-Kontextmenü unterschiedlich färben; z. B. `täglich` in Abbildung 3.  
- Benchmarks wie share-1 (Benchmark) (siehe Abbildung 2). Ein Benchmark ist ein Wertpapier, das ausschließlich für seine historischen Kurse verwendet wird, um tägliche, monatliche ... und kumulative Performance zu berechnen. Typischerweise hat ein Wertpapier ohne Kauf eine Performance von null. Daher kann ein Benchmark als ein Wertpapier mit einem Anteil betrachtet werden, das hypothetisch zu Beginn des Berichtszeitraums gekauft wurde. Natürlich beeinflusst dieses Wertpapier die gesamte Portfolio-Performance nicht.
  
Das Diagramm in Abbildung 2 suggeriert irreführend eine graduale Performance-Steigerung im ersten und zweiten Quartal 2022. Da eine Liniengrafik aufeinanderfolgende (quartalsweise) Datenpunkte verbindet, impliziert sie visuell eine kontinuierliche Veränderung der Performance, obwohl nur zwei Datenpunkte berechnet wurden. Du kannst dies überprüfen, indem du innerhalb eines Quartals auf die Chart-Fläche linksklickst und den Cursor nach links oder rechts bewegst, um Daten zu ändern. Die Performance bleibt innerhalb jedes Quartals unverändert.

Abbildung: Quartalsweiser Performance-Chart von share-1 und seinem Benchmark. {class=pp-figure}

![](images/performance-chart-quarterly.svg)

Wie in Abbildung 3 zu sehen ist, ist der Anstieg in Q1 überhaupt nicht linear, sondern mit Auf und Ab. Beachte, dass die Performance bei 0% beginnt, weil ein neuer Berichtszeitraum ausgewählt wurde (1. Januar bis 31. März). 

Abbildung: Täglicher Performance-Chart des ersten Quartals 2022. {class=pp-figure}

![](images/performance-chart-quarter-1-detail.png)

Die Diagramme in Abbildung 2 & 3 zeigen auch, dass die Performance zwischen `share-1` und seinem Benchmark ab Quartal 1, 2022 zu divergieren beginnt. Dies geschieht aufgrund des ersten Kaufs von `share-1` am 2022-01-14. Denke daran, dass Portfolio Performance immer die tägliche Performance berechnet: `1 + r = (MVE + CFOut)/(MVB + CFIn)` [(Gleichung 1)](../../../../concepts/performance/money-weighted.md). Die quartalsweise Performance ist nur eine Verzinsung der täglichen Performances.

- 2022-01-13 (Tag vor dem Kauf): Der historische Kurs von `share-1` stieg von 16,016 EUR/Anteil auf 16,026 EUR/Anteil. Die tägliche Performance von `share-1 (Benchmark)` beträgt somit (16,026 / 16,016) -1 = 0,0624%. Dies ist die gleiche Performance wie für die bestehende Investition von 10 Anteilen von `share-1`: ((160,26 + 0) / (160,16 + 0)) - 1 = 0,0624%. Für Tage ohne Cashflows haben `share-1` und sein Benchmark die gleiche tägliche Performance.
- 2022-01-14: Der historische Kurs fällt von 16,026 auf 15,962 EUR/Anteil. Die tägliche Performance von `share-1 (Benchmark)` sinkt auf (16,026 / 15,962) -1 = 0,040%. Allerdings, da an diesem Tag zusätzliche 5 Anteile für 83 EUR gekauft werden (5 x 16 EUR/Anteil + 3 EUR Gebühren), wird der MVE dieses Wertpapiers 15 Anteile x 15,962 EUR/Anteil = 239,43 EUR und die tägliche Performance = ((239,43 + 0) / (160,26 + 83)) - 1 = -1,574%. Aufgrund der Gebühren hat der Benchmark eine bessere Performance als die tatsächliche Investition von 15 Anteilen.
-  Bitte beachte, dass die Performance, wie sie in Abbildung 3 ablesbar ist, die kumulative Performance ist und sich daher von der täglichen Performance wie oben berechnet unterscheidet. Für die kumulative Performance musst du die täglichen Performances verzinsen. Für den Benchmark: r14 = (1+r1)x(1+r2)x ... (1+r12)x(1+0,0624%)x(1-1,574%) = -2,07%. 
- Die Dividendenzahlung am 2002-12-15 von 30 EUR (inklusive Steuern) verursacht die zweite Divergenz. Die historischen Kurse fallen von 19,166 EUR/Anteil auf 18,898 EUR/Anteil. Die Performance des Benchmarks am 15. Dezember ist also (18,898/19,166) - 1 = -1,40%. Die Performance von `share-1` ist ((15 * 18,898) + 30) / (15 * 19,166) = 9,04%.
- Die Verkaufstransaktion erfolgte am 2023-04-12: 5 Anteile zu 22,4 EUR/Anteil minus 5 EUR Gebühren oder 107 EUR. Die Performance des Benchmarks zum Zeitpunkt der Verkaufstransaktion am 2023-04-12 ist (22,40/22,60) - 1 = -0,88%. Die Performance von `share-1` ist ((10 * 22,40) + 107) / (15 * 22,60) = 2,36%.  

Bitte siehe [Ansicht > Berichte > Vermögensübersicht > Chart](../statement/statement-chart.md) für eine Beschreibung der anderen Funktionen wie Zoomen, Hinzufügen von Datenreihen, Kontextmenü der Canvas und Legende und weitere.