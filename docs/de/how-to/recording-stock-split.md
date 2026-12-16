---
title: Aktiensplitt buchen
---

Ein Aktiensplitt erhöht die Anzahl der Aktien eines Unternehmens. Zum Beispiel besitzt nach einem 2-für-1-Splitt jeder Investor doppelt so viele Aktien, und jede Aktie ist halb so viel wert wie zuvor. Ein Aktiensplitt führt zu einer Reduktion des Marktpreises der einzelnen Aktien, ändert aber nicht die gesamte Marktkapitalisierung des Unternehmens. Aktiensplitts werden häufig durchgeführt, um Aktien für einen breiteren Kreis von Investoren zugänglicher zu machen und die Marktliquidität zu erhöhen. Umgekehrt bedeutet ein Reverse-Splitt (1-für-5) weniger Aktien, aber zu einem höheren Preis.

Es gibt im Wesentlichen zwei Methoden, einen Aktiensplitt in PP zu buchen: die eingebaute Funktion oder eine Verkauf-Rückkauf-Operation. Jede Methode hat ihre eigenen Vor- und Nachteile.

## Nutzung der eingebauten Aktiensplitt-Funktion

Portfolio Performance unterstützt Aktiensplitts derzeit über einen Workaround; siehe die [Diskussion im Forum](https://forum.portfolio-performance.info/t/aktiensplit-buchen/11758). Im Wesentlichen wird rückwirkend angenommen, dass die Aktien *immer* gesplittet waren. Dies stellt die korrekte Anzahl der Wertpapiere im Portfolio *nach* dem Splitt sicher und erhält historisch konsistente Cashflows und Bewertungen, wodurch die Performance des Wertpapiers erhalten bleibt. Allerdings kann die Anzahl der Aktien *vor* dem Splitt nicht mit der tatsächlichen historischen Situation übereinstimmen, was das Verständnis der Wertpapierhistorie erschweren kann.

Diese Änderung ist destruktiv. Sie ist nicht einfach rückgängig zu machen. Falls nötig, kann ein falsch ausgeführter Splitt durch einen Splitt mit umgekehrtem Verhältnis korrigiert werden. Aber vielleicht ist es besser, eine Sicherungskopie der Portfolio-Datei zu erstellen.

In der Beschreibung des Aktiensplitt-Prozesses im Referenzhandbuch wird das Beispiel des Amazon 20-für-1-Aktiensplitts am 6. Juni 2022 verwendet. Bitte lies diesen Abschnitt zuerst, um Details darüber zu erfahren, [wie die eingebaute Aktiensplitt-Funktion](../reference/view/securities/context-menu.md#aktiensplit) von PP verwendet wird.

In Abbildung 1 ist die Kursentwicklung über die letzten fünf Jahre dargestellt. Sehr auffällig ist ein massiver Abfall zwischen dem 3. und 6. Juni 2022. An diesen Tagen lagen die Schlusskurse bei `$ 2447` bzw. `$ 124.79` (aber denk daran, dass du 20-mal mehr Aktien besitzt).

Abbildung: Historische Kurse-Chart von Amazon (nicht angepasste Kurse – Chart von PP). {class=pp-figure}

![](../reference/view/securities/images/split-stock-amazon-unadjusted-PP.png)


Viel Verwirrung entsteht, wenn du diesen Chart mit denen von den meisten anderen Finanzwebsites vergleichst; zum Beispiel sieht der 5-Jahres-Chart von [investing.com](https://www.investing.com/equities/amazon-com-inc) sehr anders aus.

Abbildung: Historische Kurse-Chart von Amazon (angepasste Kurse – Chart von investing.com). {class=pp-figure}

![](./images/split-stock-amazon-adjusted-investing.png)

Beide Charts umfassen einen Fünf-Jahres-Zeitraum. Aber während dein Kaufpreis um Januar 2022 bei `$ 3408` lag (Abbildung 1), scheint er laut [investing.com](https://www.investing.com/equities/amazon-com-inc) bei etwa `$ 150` zu liegen (Abbildung 2). Diese Abweichung entsteht, weil Finanzwebsites typischerweise alle historischen Kurse nach einem Aktiensplitt "anpassen". Diese Anpassung beinhaltet die Neuberechnung der historischen Kurse vor dem Splitt, genau wie die Aktiensplitt-Funktion von PP es tut.

Abbildung: Historische Kurse-Chart von Amazon (angepasste Kurse nach Aktiensplitt – Chart von PP). {class=pp-figure}

![](../reference/view/securities/images/split-stock-amazon-adjusted-PP.png)

!!! Wichtig

    Der *reguläre* Yahoo Finance Schlusskurs ist bereits für Splits angepasst. Der *Angepasste Schlusskurs* (Adjusted close) ist zusätzlich für Splits und Dividenden- und/oder Kapitalgewinn-Ausschüttungen angepasst.

**Einige Überlegungen**

- Die eingebaute Aktiensplitt-Funktion spiegelt perfekt den Ansatz wider, den die meisten Finanzwebsites verwenden. Dies führt dazu, dass der Angepasste-Kurse-Chart (Abbildung 3) identisch mit den Charts auf anderen Plattformen wie investing.com oder Yahoo Finance (Abbildung 2) ist.

- Es ist wichtig zu erkennen, dass die historischen Transaktionen *und* Kurse dauerhaft verändert werden. Das bedeutet, dass die Aufzeichnungen von PP über vergangene Transaktionen nicht mehr die tatsächlichen Transaktionen widerspiegeln, wie sie in deinen Papierunterlagen dokumentiert sind. Im Laufe der Zeit kann dies die Rekonstruktion der Wertpapierhistorie erschweren.

- Eine bemerkenswerte Herausforderung entsteht, wenn ein Splitt zu Bruchteilen von Aktien führt, wie im Fall des Prosus-Splitts, der am 14. September 2023 mit einem Verhältnis von 2,1796-für-1 angekündigt wurde. In diesem Szenario werden 10 bestehende Aktien in 21,796 Aktien gesplittet. Während Portfolio Performance Bruchteile von Aktien handhaben kann, können die meisten Broker oder Banken dies nicht. Typischerweise passen sie sich an diese Situation an, indem sie 21 neue Aktien ausgeben und eine Entschädigung für den Bruchteil (0,796 Aktien in diesem Fall) bereitstellen. Folglich musst du nach dem Splitt diese Entschädigung buchen, was im Wesentlichen eine Verkaufstransaktion des Bruchteils bedeutet.

## Nutzung der Verkauf-Rückkauf-Operation

Eine alternative Methode, die die historischen Kurse und Transaktionen intakt hält, ist das folgende Verkauf-Rückkauf-Verfahren. Am Splitttag (Ex-Date)

- Verkaufe alle Aktien zum Schlusskurs des Tages vor dem Splitt. Erfasse keine Gebühren oder Steuern, da dies eine interne Operation ist. Lass die historischen Kurse unberührt.
- Erwerbe gleichzeitig am selben Datum eine neue Aktienmenge, die dem theoretischen Ergebnis des Splits entspricht (alte Menge x Split-Verhältnis). Stelle sicher, dass der gesamte Kaufbetrag dem zuvor ermittelten Verkaufswert entspricht.
- Runde die neue Aktienmenge auf die nächste ganze Zahl ab. Wenn es einen Rest gibt, verkaufe ihn zum selben Preis wie in Schritt 2 beschrieben.

Wenden wir diesen Workflow auf ein vereinfachtes Beispiel an (siehe Abbildung 4). Am 1. Januar 2021 besitzt du eine Aktie zum Preis von 100 EUR. Dieser Preis blieb im Wesentlichen unverändert bis zum 31. Dezember 2021. Am 1. Januar 2022 fand ein 10-für-1-Aktiensplitt statt, was zu 10 Aktien führte. Der Preis am Ende des Tages war 11 EUR. Bis Ende des Jahres stieg der Preis auf 13 EUR pro Aktie, was deinem Portfolio einen Marktwert von 130 EUR gibt.

Abbildung: Vereinfachtes Beispiel des Verkauf-Rückkauf-Aktiensplitts. {class=pp-figure}

![](./images/stock-split-sell-buy-back-method.svg)

Die Performanceberechnung für die eingebaute Aktiensplitt-Funktion ist recht einfach. Aufgrund der rückwirkenden Natur der Splitt-Funktion wird der ursprüngliche Kauf von 1 Aktie zu 100 EUR/Aktie (MVB) auf den Kauf von 10 Aktien zu 10 EUR/Aktie angepasst. Am Ende des zweijährigen Berichtszeitraums besitzt du immer noch 10 Aktien, aber ihr Gesamtwert ist auf 130 EUR gestiegen (MVE). Mit den Formeln aus den Abschnitten [geldgewichtete (IRR)](../concepts/performance/money-weighted.md) und [zeitgewichtete (TTWROR)](../concepts/performance/time-weighted.md):

- IRR: `130 = 100 * (1 + IRR)^2` oder `IRR = SQRT(130/100) - 1` = 14,0157%.
- TTWROR: `= (130/100) - 1` oder TTWROR = 30%

Bei Verwendung der Verkauf-Rückkauf-Methode musst du zusätzliche Transaktionen nach dem ursprünglichen Kauf einbeziehen. Am Splitttag (2022-01-01) verkaufst du 1 Aktie zum Preis von 110 EUR/Aktie und kaufst 10 Aktien zum Preis von 11 EUR/Aktie. 

- IRR: `130 = 100 * (1 + IRR)^(730/365) - 100 * (1 + IRR)^(365/365) + 100 * (1 + IRR)^(365/365)`. Da die letzten beiden Terme sich gegenseitig aufheben, vereinfacht sich die Formel zu der der eingebauten Splitt-Funktion, und `IRR = SQRT(130/100) - 1` oder 14,0157%. Es ist entscheidend, dass die Kauf- und Verkaufstransaktionen am selben Tag stattfinden; andernfalls sind der zweite und dritte Term nicht gleich. Angenommen, du verkaufst die 1 Aktie am 31. Dezember statt am 1. Januar. Die obige Formel wird zu `130 = 100 x (1+IRR)^(730/365) - 100 x (1+IRR)^(366/365) + 100 x (1+IRR)^(365/365)` oder `IRR = 14,0355%`, etwas höher als das Ergebnis der eingebauten Funktion. Beachte, dass der negative zweite Term einen leicht größeren Exponenten hat, was bedeutet, dass der IRR marginal höher sein muss, um den MVE von 130 EUR zu erzielen.
- TTWROR `= ((110/100) x (130/110)) - 1` oder `(1.1 x 1.1818) - 1 = 30%`. Das genaue Verkaufsdatum ist für die TTWROR-Berechnung unwichtig.

!!! Hinweis
    Für die Kauf- und Verkaufstransaktionen haben wir den Aktienkurs unmittelbar vor dem Splitt verwendet. Allerdings ist gemäß den IRR- und TWROR-Formeln der spezifische verwendete Preis nicht entscheidend, solange derselbe Preis für sowohl die Verkaufs- als auch die Kauftransaktion angewendet wird. Der Vorteil der Verwendung des Preises kurz vor dem Splitt ist, dass der geschlossene Trade (aus der Verkaufstransaktion) die tatsächliche Performance der Aktie bis zum Splitt genau widerspiegelt.

    Beachte, dass in der Ansicht [Ansicht > Berichte > Performance > Trades](../reference/view/reports/performance/trades.md) alle berichteten Performances unabhängig vom Berichtszeitraum sind, aber die tatsächlichen Haltedauern der Trades widerspiegeln. Zum Beispiel ist das Enddatum der Haltedauer heute; nicht das Enddatum des Berichtszeitraums.
