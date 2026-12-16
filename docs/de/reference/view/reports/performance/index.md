---
title: Performance
---
Die wichtigsten Performance- und Risikoindikatoren werden in einem Dashboard zusammengefasst, ergänzt durch ein Berechnungs-Widget. Das Dashboard ist über das Menü `Ansicht > Berichte > Performance` oder über die Seitenleiste erreichbar (siehe Abbildung 1). Du kannst das Dashboard mit Dutzenden von Widgets [anpassen](./dashboard.md).

Abbildung: Dashboard mit wichtigsten Performance- und Risikoindikatoren sowie Berechnungs-Widget.{class=pp-figure}

![](./images/performance-dashboard-3yrs.png)

Bitte beachte, dass die Performance- und Risikoindikatoren immer für das gesamte Portfolio und für einen bestimmten [Berichtszeitraum](../../../../concepts/reporting-period.md) berechnet werden. Standardmäßig ist das ein Jahr ab heute. Du kannst den Zeitraum ändern, indem du einen anderen auswählst oder in der Dropdown-Liste (oben rechts) einen neuen erstellst. In Abbildung 1 ist der Berichtszeitraum `vom 12. Juni 2020 bis 12. Juni 2023`. Bei den Performance-Kennzahlen zeigt die Farbe Grün einen Gewinn an, während Rot einen Verlust bedeutet.

## Wichtige Performance-Kennzahlen

### True Time-Weighted Rate of Return (kumuliert)

Die kumulative True Time-Weighted Rate of Return (TTWROR) ist das geometrische Mittel der täglichen Renditen innerhalb des Berichtszeitraums. Für jeden Tag innerhalb des Berichtszeitraums wird die tägliche Rendite nach Gleichung 1 berechnet. Die kumulative Rendite wird mit Gleichung 2 berechnet.

$$\mathrm {r_{daily} = {\frac{MVE + CF_{out}}{MVB + CF_{in}} - 1 {\qquad \text{(Eq 1)}}}}$$

und
$$\mathrm {r_{cum} = [(1 + r_1) \times (1 + r_2) \times ... \times (1 + r_n)] - 1 {\qquad \text{(Eq 2)}}}$$

wobei MVE = der Marktwert des Assets am Ende des Tages, MVB = der Marktwert zu Beginn des Tages (oder am Ende des vorherigen Tages). CF<sub>in</sub> und CF<sub>out</sub> stellen die Netto-Einzahlungen bzw. -Auszahlungen für den Tag dar. Wenn eine Aktie eine Dividende zahlt, ist das eine Auszahlung aus Sicht der Aktie. Eine Einzahlung (zum Kauf der Aktie) ist eine Einzahlung, ebenso wie die Zahlung der damit verbundenen Gebühren.

Eine ausführliche Erklärung der TTWROR-Berechnung findest du unter [Konzepte > Performance > True Time-Weighted Rate of Return](../../../../concepts/performance/time-weighted.md). Eine Schritt-für-Schritt-Berechnung für ein sehr vereinfachtes Beispiel findest du unter [Ansicht > Berichte > Performance > Chart](../performance/performance-chart.md).


### Interner Zinsfuß (IRR)

Die geldgewichtete Rendite oder der IRR eines Berichtszeitraums ist der jährliche Zinssatz, der notwendig ist, um den Marktwert der Investition zu Beginn des Zeitraums (MVB) und alle nachfolgenden Cashflows auf den Marktwert (MVE) am Ende des Berichtszeitraums zu bringen. Um die angegebenen Cashflows innerhalb des gegebenen Zeitraums zu erzeugen, muss dein Portfolio jedes Jahr um einen Prozentsatz wachsen, der dem IRR entspricht. Die Grundformel für die IRR-Berechnung lautet:

$$\mathrm{MVE = MVB \times (1 + IRR)^{\frac{RD_1}{365}} + \sum_{t=1} ^{n}CF_t \times (1+IRR)^{\frac{RD_t}{365}} \qquad \text{(Eq 3)}}$$

wobei *n* = die Anzahl der Cashflows im Berichtszeitraum, $CF_t$ = Cashflow zum Zeitpunkt *t* innerhalb des Zeitraums und $RD_t$ = die Anzahl der verbleibenden Tage innerhalb des Zeitraums. Für MVB entspricht $RD_t$ dem gesamten Zeitraum, dargestellt als Periodenlänge in Jahren. Du kannst die Gleichung vereinfachen, indem du den MVB als initialen Cashflow behandelst. Ein Cashflow ist jeder Betrag, der einer Investition hinzugefügt oder von ihr abgehoben wird. Für eine ausführliche Erklärung siehe [Konzepte > Performance > Geldgewichtete Rendite](../../../../concepts/performance/money-weighted.md).

### Absolute Veränderung

Die absolute Veränderung ist die Differenz zwischen dem Marktwert des Portfolios am Enddatum des Berichtszeitraums (MVE) und dem Marktwert zu Beginn (MVB).

$$\mathrm{MVE - MVB\qquad \text{(Eq 4)}}$$

Zum Beispiel entspricht in Abbildung 1 (Berechnungs-Widget) die absolute Veränderung dem Endwert (426,82 EUR) minus dem Anfangswert (0 EUR).

### Delta

Der Delta-Wert (für den Berichtszeitraum) entspricht der absoluten Veränderung (siehe oben) minus der externen Cashflows, die in dem Zeitraum stattgefunden haben.
$$\mathrm{(MVE - MVB) + \sum_{t=1} ^{n}CF_t {\qquad \text{(Eq 5)}}}$$

Zum Beispiel ist der Delta in Abbildung 1 120,82 EUR. Dieser Wert stellt die tatsächliche Rendite der Wertpapiere im Portfolio dar. Die absolute Veränderung im Portfolio wird teilweise durch externe Einzahlungen verursacht (306 EUR für den Kauf der Wertpapiere). Dieses Geld stammt aus einer externen Quelle und sollte von der absoluten Veränderung abgezogen werden. Sie werden im Berechnungsbereich als Performance-neutrale Transfers zusammengefasst.


## Letzter Tag

### Letzter Tag: True Time-Weighted Rate of Return

Man könnte annehmen, dass der letzte Tag derselbe wie der Endtag des Berichtszeitraums ist. Das ist jedoch nicht der Fall. Es ist der vorherige Handelstag vor „heute", wie man beim Hover über die Beschriftung sehen kann. Abbildung 1 wurde am 8. Dezember 2023 erstellt. Der Marktwert des Portfolios betrug zu diesem Zeitpunkt 459,31 EUR. Der letzte Handelstag vor diesem Datum ist der 2023-12-07 mit einem MV = 455,84 EUR. Am letzten Tag gab es keine Cashflows.

Die TTWROR für diesen Tag ergibt sich aus Gleichung 1: `(459.31 - 155.84)/455.84 = 0.76%`.

### Letzter Tag: Absolute Veränderung

Mit Gleichung 3 kann die absolute Veränderung des letzten Tages berechnet werden. Offensichtlich entspricht der Wert `3,47 EUR = 459,31 EUR - 155,84 EUR`.

## Risikoindikatoren

Risiko bezieht sich auf die Möglichkeit, einen Teil oder das gesamte investierte Kapital zu verlieren oder die erwartete Rendite der Investition nicht zu erreichen. Mehrere Indikatoren werden bereitgestellt, um das Risiko zu messen.

### Maximaler Drawdown

Der maximale Drawdown (MDD) bezeichnet den größten Rückgang von einem Höchststand zu einem Tiefstand in der Performance eines Portfolios oder einer Investition über einen bestimmten Zeitraum, typischerweise als Prozentsatz ausgedrückt. Er misst das Ausmaß des Verlusts vom höchsten Punkt bis zum niedrigsten Punkt, bevor ein neuer Höchststand erreicht wird.

Mit `Ansicht > Berichte > Performance > Chart` kannst du ein Diagramm der kumulativen Performance deines Portfolios, deiner Konten oder bestimmter Wertpapiere erstellen. Abbildung 1 zeigt die Portfolio-Performance für den Berichtszeitraum 2020–2023.

Abbildung: Kumulative Performance des Portfolios mit Angabe des maximalen Drawdowns.{class=pp-figure}

![](./images/performance-mdd.svg)

Der größte Drawdown tritt zwischen dem 18. August 2021 und dem 8. März 2022 auf. Die kumulative Performance fiel von 22,04 % auf -4,12 % (siehe Abbildung 2). Der MDD für den Berichtszeitraum vom 12. Juni 2020 bis 12. Juni 2023 beträgt 21,44 % (siehe Abbildung 1). Wenn du mit der Maus über den Wert hoverst (die Beschriftung zeigt den Berichtszeitraum), werden die Daten angezeigt.

### Maximale Drawdown-Dauer

Die MDD-Dauer ist die schlechteste oder längste Zeitspanne, die eine Investition zwischen Höchstständen verbracht hat. Das sind 292 Tage oder zwischen dem 18. August 2021 und dem 6. Juni 2022. Die längste Erholungsphase (Dauer von einem Tiefpunkt bis zu einem Höchststand) beträgt 90 Tage oder zwischen dem 8. März 2022 und dem 6. Juni 2022.

### Volatilität

Volatilität in der Portfolio-Performance bezieht sich auf das Ausmaß der Schwankungen der Renditen eines Portfolios über die Zeit. Sie ist ein Maß für das Risiko oder die Unsicherheit im Zusammenhang mit der zukünftigen Performance des Portfolios. Ein Portfolio mit hoher Volatilität weist Renditen auf, die stark schwanken, während ein Portfolio mit niedriger Volatilität stabilere Renditen hat.

Die in Abbildung 2 gezeigte Volatilität beträgt 31,33 % (siehe Abbildung 1). Sie stellt die Standardabweichung der täglichen Renditen während des Berichtszeitraums dar. Genauer gesagt wird sie berechnet, indem der natürliche Logarithmus von (1 + tägliche Rendite) genommen und dann mit der Quadratwurzel der Gesamtzahl der Tage im Berichtszeitraum multipliziert wird. weekends und Feiertage werden bei dieser Berechnung nicht berücksichtigt. Eine effiziente Methode, alle täglichen Renditen zu erhalten, ist der Export des Rendite-/Volatilitätsdiagramms als CSV-Datei.

### Semidevation

Die Semidevation (oder Abwärtsvolatilität) berücksichtigt ausschließlich die negativen Schwankungen einer Investition. Sie ist die Standardabweichung der Renditen, die unter dem Durchschnitt liegen. Der Semidevationswert beträgt 22,63 % (siehe Abbildung 1), wobei weekends und Feiertage nicht berücksichtigt werden. Wenn du mit der Maus über diesen Wert hoverst, werden zusätzliche Informationen angezeigt.

In Fällen, in denen negative und positive Schwankungen ausgeglichen sind, gilt die Formel Volatilität (v) = Semidevation (s) x sqrt(2). Für einen gleichmäßig verteilten Datensatz wie in Abbildung 2 dargestellt, würde die Semidevation wie folgt berechnet: `s = v / sqrt(2) = 31.33% / sqrt(2) = 22.15%`.

Da die tatsächliche Semidevation leicht niedriger ist als die geschätzte Semidevation (22,15 % < 22,63 %), deutet dies darauf hin, dass die Renditen nicht symmetrisch verteilt sind und die negativen Renditen die positiven leicht übersteigen.