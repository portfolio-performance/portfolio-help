---
title: Zeit gewichtete Rendite
---
# Die zeit gewichtete Rendite

Die zeit gewichtete Rendite (TWROR) behandelt jede Zeitperiode gleich, wenn die Rendite berechnet wird, unabhängig von der Höhe der Investitionen während dieser Perioden. Im Gegensatz dazu gibt die geld gewichtete Rendite (MWROR) Perioden mit größeren Investitionen mehr Gewicht, indem sowohl die Größe als auch der Zeitpunkt der Cashflows berücksichtigt wird.

Der Zweck der zeit gewichteten Rendite (TWROR) ist es, die tatsächliche Marktrendite widerzuspiegeln, ohne externe Faktoren wie Einzahlungen und Entnahmen. Zum Beispiel, nehmen an, der Marktwert am Ende (MVE) gestern war 100 EUR. Heute steigt der MVE auf 110 EUR, aber diese Änderung besteht aus: einer 1% Marktrendite (1 EUR) und einer 9 EUR Einzahlung.

In diesem Fall sollte die TWROR **1%** (101/100 - 1) sein, und nicht 10% (110/100 - 1).

Nehmen nun an, dass einige Tage später der MVE von 110 EUR auf 120 EUR steigt, aber dies wiederum eine 1% Marktrendite über den Zeitraum (1,1 EUR) und eine 8,9 EUR Einzahlung am letzten Tag enthält.

Auch hier sollte die TWROR für diesen Zeitraum **1%** (111,1/110 - 1) sein, und nicht 9,09% (120/110 - 1).

Schließlich sollte die kumulative Marktrendite (TWROR) für den gesamten Zeitraum (1+1%) x (1+1%) - 1 = **2,01%** sein, und nicht 120/100 - 1 = 20%.

Die Formel für die *einfache Rendite* r = (MVE/MVB) - 1 (siehe [Eq 1 der Performance-Messung](index.md#wertentwicklung-messen)) sollte angepasst werden, um die Cashflows zu neutralisieren oder auszugleichen.

## Allgemeine Methode

In den meisten Finanzmanagement-Handbüchern wird die Berechnung der zeit gewichteten Rendite für einen Berichtszeitraum als ein dreistufiger Prozess beschrieben:

1. Teile den Berichtszeitraum in **Unterperioden** auf, wie Wochen, Monate oder Quartale. Es ist jedoch vorzugt, diese Unterperioden auf Cashflow-Daten zu basieren. In diesem Ansatz beginnt eine Unterperiode entweder zu Beginn des Berichtszeitraums oder kurz vor einem Cashflow und endet kurz vor dem nächsten Cashflow oder am Ende des Berichtszeitraums. Folglich werden die Unterperioden wahrscheinlich ungleiche Dauer haben.

2. Berechnen die Unterperioden **Wachstumsraten** mittels Gleichung 1:

    $$\mathrm{1 + r = \frac{MVE}{MVB + CF} \qquad \text{(Eq 1)}}$$

    wobei MVE = der Marktwert der Anlage am Ende der Haltedauer, MVB der Marktwert zu Beginn der Haltedauer (was derselbe Wert ist wie der MVE der vorherigen Haltedauer). CF ist der eingehende Cashflow (positive Zahl) oder der ausgehende Cashflow (negative Zahl) in dieser Periode. Eq 1 nimmt an, dass Cashflows zu Beginn der Periode auftreten. Wie du später sehen wirst, behandelt Portfolio Performance eingehende Cashflows (*CFin*) als zu Beginn des Tages auftretend, während ausgehende Cashflows (*CFout*) als am Ende des Handelstags auftretend betrachtet werden.

3. **Verbund** die Unterperioden-Renditen in die Gesamtleistung für den Berichtszeitraum mittels Gleichung 2:

    $$\mathrm{r = [(1 + r_1)  \cdots  \times (1 + r_n)] - 1 \qquad \text{(Eq  2)}}$$

    wobei *n* die Anzahl der Haltedauern ist und r<sub>t</sub> die Renditerate für Haltedauer *t*.

## Implementierung in PP

Für optimale Genauigkeit erfordert die oben beschriebene Methode eine Bewertung der Anlage kurz vor jedem Cashflow. In einigen Fällen ist dies jedoch nicht möglich, und Bewertungen sind nur monatlich oder quartalsweise verfügbar. Diese Bewertungen können mit den Cashflows übereinstimmen oder nicht. In solchen Fällen ist das Ergebnis nur eine Näherung der *wahren* Performance. Wenn jedoch eine Bewertung kurz vor jedem Cashflow verfügbar ist, kann eine **True** Time-Weighted Rate Of Return (TTWROR) berechnet werden. Der Begriff wurde geprägt, um diese Methode von den oben genannten Näherungen zu unterscheiden.

In der Vergangenheit, als Rechenleistung teuer war, machte es Sinn, längere Haltedauern zu schaffen, um die Rechenbelastungen zu erleichtern, insbesondere für die erforderlichen Bewertungen bei jedem Cashflow. Heute ist dies nicht mehr der Fall, und Software wie Portfolio Performance kann den Marktwert der Investitionen praktisch in Echtzeit berechnen. Daher berechnet Portfolio Performance den Marktwert der verschiedenen Komponenten auf *täglicher* Basis, unabhängig davon, ob ein Cashflow vorliegt. Folglich haben alle Haltedauern die gleiche Dauer von einem Tag.

Mit täglichen Bewertungen macht es Sinn anzunehmen, dass Cash-*Zuflüsse* zu Beginn des Tages auftreten. Das Geld ist sofort verfügbar, um während des Tages investiert zu werden. Portfolio Performance nimmt auch an, dass Cash-*Abflüsse* am Ende des Tages auftreten, kurz vor der täglichen Bewertung. Daher macht es Sinn, dies in Gleichung 1 zu berücksichtigen: Zuflüsse werden zum MVB addiert wie in Eq 1, und Abflüsse werden zum MVE addiert. Ein Cash-Abfluss wie eine Verkaufstransaktion wird zu einem kleineren MVE führen (Geld hat das Portfolio verlassen); daher wird das Hinzufügen zum MVE den Effekt dieses Cashflows auf die tägliche Performance neutralisieren.

 $$\mathrm{1 + r = \frac{MVE + CFout}{MVB + CFin} \qquad \text{(Eq 3)}}$$

wobei MVE = der Marktwert der Anlage am Ende der Haltedauer, MVB der Marktwert zu Beginn der Haltedauer (was derselbe Wert ist wie der MVE der vorherigen Haltedauer). CFin ist der eingehende Cashflow, und CFout ist der ausgehende Cashflow in dieser Periode.

## TTWROR auf Portfolioebene

Die relevanten Cashflows für die Performance-Berechnung auf Portfolioebene sind: `Einzahlung`, `Entnahme`, `Lieferung ein` und `Lieferung aus`. Siehe den Abschnitt [Definition der Cashflows](money-weighted.md#definition-der-cashflows) und insbesondere [Abbildung 3](./images/transaction-cashflows.svg) aus dem Kapitel über die geld gewichtete Rendite für detaillierte Informationen. Bitte beachte, dass die Dividende oder der Verkauf von `share-1` die *Portfolio*-Performance nicht beeinflusst, da die Erlöse im Portfolio auf einem Depotkonto verbleiben. Abbildung 1 zeigt die notwendigen Informationen für die Berechnung der TTWROR von `demo-portfolio-03`.

Abbildung: Übersicht der Transaktionen - Einzahlung (3x), Kauf (3x), Dividende und teilweiser Verkauf sowie Diagramme von share-1 und share-2.{class=pp-figure}

![](images/demo-portfolio-03-info.svg)

Wir verwenden einen **2-Jahres-Berichtszeitraum** ab dem 12. Juni 2021 in den folgenden Beispielen. Da der anfängliche Kauf von `share-1` für 155 EUR außerhalb dieses Berichtszeitraums stattfand, gibt es nur zwei Cash-Zuflüsse, die die Performance beeinflussen: eine Einzahlung von 84 EUR und eine Einzahlung von 67 EUR. Bis zum 12. Juni 2021 war der Marktwert des Portfolios (MVB) 177,94 EUR; siehe Abbildung 2.

Abbildung: Portfolio aus demo-portfolio-3.xml (2 Jahre Berichtszeitraum).{class=pp-figure}

![](images/TTWROR-manual-calculation-demo-portfolio-03.svg)

Wenn es keine Cashflows in einer Haltedauer gibt, wie in HP1, kann die [einfache Rendite](index.md) Formel verwendet werden. Dies ist natürlich dasselbe wie Eq 1 ohne Cashflows: `r = MVE/MVB - 1 = 160.26/177.94 - 1 = - 0.0994` oder - 9,94% für HP1.

Die zweite Haltedauer beginnt kurz vor dem ersten Cash-Zufluss (+ 84 EUR) und endet kurz vor dem nächsten. Der MVE ist 264,57 EUR. Nach Gleichung 1 ist die Rendite `1 + r = 264.57 / (160.26 + 84)` oder r = 8,31%. Durch die Addition des Cash-Zuflusses zum Nenner wird der Einfluss dieses Cashflows auf die Performance neutralisiert.

Der MVB der HP3 ist derselbe wie der MVE der HP2 oder 264,57 EUR. Es gibt einen Cash-Zufluss von 67 EUR und der MVE = 426,82 EUR. Die Performance `1 + r = 426.82 / (264.57 + 67)` oder r = 28,73%.

Es ist wichtig zu betonen, dass der Zeitpunkt der Cashflows in dieser Berechnung nicht berücksichtigt wird. Es spielt keine Rolle, ob HP1 kurz oder lang ist. Zusätzlich wird die Performance unabhängig von der Größe des Cashflows berechnet, wobei der Cash-Zufluss zum anfänglichen Marktwert des Portfolios (MVB) addiert wird. Dieser Ansatz steht im Gegensatz zur Berechnung der geld gewichteten Rendite, bei der sowohl Zeitpunkt als auch Größe der Cashflows berücksichtigt werden.

Für jede Periode benötigst du MVB<sub>t</sub> (oder MVE<sub>t-1</sub>) und den MVE<sub>t</sub> Periode. Weil der Marktwert am Ende des Handelstags (Schlusskurs) bestimmt wird, ist MVE<sub>t-1</sub> auch der Wert unmittelbar vor dem Cashflow zu Beginn des nächsten Tages.

!!! Hinweis
    Man könnte argumentieren, dass, da wir den Cashflow CFin zum MVE<sub>t-1</sub> addieren müssen (gemäß Gleichung 1), ein alternativer Ansatz darin besteht, den Marktwert von MVE<sub>t</sub> zu betrachten, der diesen Cashflow CFin<sub>t</sub> bereits enthält. Es ist jedoch wichtig zu beachten, dass im Laufe des Tages Marktkräfte Schwankungen im ursprünglichen MVE<sub>t-1</sub> verursachen können, und diese Variationen bei der Bestimmung des Marktwerts zu Beginn des Tages, kurz vor dem Cashflow, ausgeschlossen werden sollten.

Die TTWROR des gesamten Zeitraums ist: `[(1 - 0.0994) * (1 + 0.0831) * (1 + 0.2873)] - 1 = (0,9006 * 1,0831 * 1,2873) - 1  = 25,58%`, was mit dem Menü `Ansicht > Berichte > Performance` überprüft werden kann.


### Daten aus PP exportieren

Du kannst leicht eine CSV-Datei mit den täglichen Portfolio-Werten exportieren. Wähle das Menü `Ansicht > Berichte > Performance > Diagramm` und klicke auf das Symbol (oben rechts) `Daten als CSV exportieren`. Wähle `Gesamtes Portfolio exportieren` (siehe Abbildung 3 für ein verkürztes Beispiel). Die Spalte `Delta in %` entspricht der berechneten Renditerate *r*. Die `Kumulative Performance in %` ist die kumulative oder gesamte TTWROR, die alle Renditen der vorherigen Tage verbindet.

Abbildung: Auszug aus CSV-Datei aus Daten als CSV exportieren (2 Jahre Zeitraum - Portfolioebene).{class=pp-figure}

![](images/TTWROR-manual-calculation-demo-3-excel.png)


## TTWROR auf Wertpapierebene

Der vorherige Abschnitt beschreibt die Performance des gesamten Portfolios, einschließlich Depotkonten. Das Verständnis der Performance-Berechnung für ein einzelnes Wertpapier sollte mittlerweile keine Probleme bereiten. Die gleichen Prinzipien gelten. Es gibt jedoch einige Unterschiede im Ansatz.

1. Die Fokussierung auf ein einzelnes Wertpapier stellt sicher, dass andere Vermögenswerte, wie Depotkonten, nicht in die Berechnung einbezogen werden.
2. Umgekehrt beeinflussen Transaktionen wie Dividenden und Verkäufe die Performance-Berechnung. Da die Erlöse aus einem Verkauf oder einer Dividende auf ein Depotkonto eingezahlt werden, verlässt Geld das System aus der Perspektive des Wertpapiers und wird daher in die Berechnung einbezogen.
3. Besondere Bestimmungen gelten für Steuern. Diese sind *nicht* in der Berechnung enthalten; siehe [IRR für eine Erklärung](./money-weighted.md#irr-auf-wertpapierebene).

In Portfolio Performance kannst du den IRR und TTWROR eines Wertpapiers über das Menü `Ansicht > Berichte > Performance > Wertpapiere` abrufen (siehe Abbildung 4). Diese Werte werden jedoch standardmäßig nicht angezeigt und sollten mit dem :gear: `Spalten anzeigen oder ausblenden` Symbol (oben rechts) verfügbar gemacht werden.

Abbildung: Periodische und jährliche TTWROR für Wertpapiere (2 Jahre Zeitraum). {class=pp-figure}

![](images/info-ttwror-securities-calculation.png)

Das Diagramm aus dem Menü `Ansicht > Berichte > Performance > Diagramm` kann mehrere Zeitreihen anzeigen (klicke auf das Gear-Symbol). In Abbildung 5 wird die kumulative TTWROR für das gesamte Portfolio dargestellt, zusammen mit individuellen Performance-Diagrammen für `share-1` und `share-2` über einen 2-Jahres-Berichtszeitraum, beginnend am 12. Juni 2021. Da `share-2` am 30. September 2022 erworben wurde, wird seine Performance bis zu diesem Datum als null registriert (angezeigt durch die horizontale orange Linie). Von diesem Punkt an divergiert die Performance des gesamten Portfolios von der von `share-1` aufgrund des bemerkenswert erfolgreichen, aber relativ geringen Beitrags von `share-2` im Gesamtpportfolio. Wie zu sehen ist, endet die TTWROR des gesamten Portfolios (schwarze Linie) bei 25,58%, wie in Abbildung 3 berechnet.

Abbildung: Diagramm der kumulativen Performance von Portfolio, share-1 und share-2 (2 Jahre Zeitraum).{class=pp-figure}

![](images/TTWROR-chart-portfolio-shares.png)

Für die *manuelle* Berechnung musst du die Haltedauern definieren. Dies ist für `share-2` relativ einfach. Eine Haltedauer sollte ausreichen: von kurz vor dem Kaufdatum bis zum Ende des Berichtszeitraums. Der MVB von `share-2` zu Beginn der Haltedauer (kurz vor dem Kauf) ist 0 EUR. Der MVE entspricht 111,76. Die Kauftransaktionskosten betragen 66 EUR (Gebühren enthalten; Steuern ausgeschlossen). Die TTWROR ist somit gleich `111.76/(0 + 66) = 69,33%`. Du kannst dies in Abbildung 5 sehen, wo die orange Linie knapp unter 70% endet.

Die manuelle Berechnung für `share-1` ist komplexer. Die folgende Tabelle (Abbildung 6) fasst alle relevanten Informationen zusammen und basiert auf dem CSV-Export der *täglichen* Daten aus dem Diagramm in Abbildung 6 (klicke auf den :material-upload: Pfeil nach oben oben rechts).

Abbildung: Manuelle Berechnung der (kumulativen) Performance von share-1.{class=pp-figure}

![](images/TTWROR-manual-calculation-demo-3-excel-share-1.png)

Die Renditerate der HP1 ist einfach. `r = [(160.26)/(177.94 + 0)] - 1 = -9,94%`. HP2 enthält einen Cash-Zufluss (Kauf): `r = [(287.49)/(160.26 + 83)] - 1 = 6,43%`.

HP3 und HP4 sind Sonderfälle, da sie Cash-Abflüsse enthalten. Die Renditerate für HP3 ist `r = [(339)/(287.49 - 30)] - 1 = 31,66%` und für HP4 `r = [(190.06)/(339 - 107)] - 1 = -18,08%`. Die gesamte TTWROR für den gesamten Berichtszeitraum ist 14,80%; was etwas weniger ist als die berichtete TTWROR von Portfolio Performance in Abbildung 4 (14,98%). Dieser kleine Unterschied wird dadurch verursacht, dass in Eq 1 angenommen wird, dass alle Transaktionen zu Beginn des Handelstags durchgeführt werden, während Eq 3 annimmt, dass Cash-Abflüsse am Ende des Handelstags auftreten. Weil der Marktwert einer Aktie während des Tages schwanken kann, können diese Schwankungen kleine Unterschiede zwischen Eq 1 und 3 verursachen.

## TTWROR p.a.

Abbildung 4 zeigt sowohl die (periodische) `TTWROR` als auch die `TTWROR p.a.` (pro Jahr oder lateinisch für pro Jahr). Die periodische TTWROR repräsentiert die Performance für den gesamten Berichtszeitraum. Du kannst den `TTWROR p.a.` Indikator in jeder Tabelle oder jedem Widget mit dem :gear: Symbol hinzufügen.

Der `TTWROR p.a.` Indikator wird berechnet, indem angenommen wird, dass ein Jahr 365 Tage hat.

Zum Beispiel, wenn die periodische TTWROR 30% über zwei Jahre oder 730 Tage ist, wäre der annualisierte Wert 14,02% oder (1.3 ^ (365/730))-1. Dies entspricht der Quadratwurzel von 1.3.

Wenn die TTWROR für den Monat Januar 2% ist, würde die TTWROR p.a. als (1.02 ^ (365/31))-1 berechnet, was zu 26,26% führt.

Die Annahme von 365 Tagen pro Jahr kann eine leichte Abweichung zwischen der `periodischen TTWROR` und `TTWROR p.a.` verursachen, wenn der Berichtszeitraum den 29. Februar in einem Schaltjahr enthält. Für Nicht-Schaltjahre wie 2023 sind beide Werte jedoch identisch.
Die Berechnung in Abbildung 3 ist analog zur Erklärung der manuellen Berechnung; außer für eine Haltedauer von einem Tag. Beachte, dass die Mehrheit der Zeilen aus dem Excel-Blatt ausgeblendet sind. Der Marktwert des Portfolios am `2021-06-12` war 177,94 EUR. Am Ende der HP1 am `2022-01-13` ist er auf 160,26 EUR gefallen. Am 14. Juni wurde eine Einzahlung (und Kauf von share-2) gemacht. Der MVB der HP2 ist jedoch nicht 160,26 EUR + 84 EUR = 244,26 EUR; aufgrund der Tatsache, dass Gebühren und Steuern auf die Transaktion gezahlt werden und dass sich das Portfolio während des Handelstags 2022-01-14 leicht entwickelt hat. Der Marktwert des Portfolios steigt in HP2 auf 264,57 EUR. Und erneut, aufgrund von Gebühren und Steuern (siehe Abbildung 2), ist die tägliche Performance am 2022-09-30 negativ. Die kumulative Performance wird gemäß Gleichung 2 berechnet, aber jetzt auf *täglicher* Basis, was zu derselben Gesamtleistung von 25,58% für den gesamten Berichtszeitraum führt.