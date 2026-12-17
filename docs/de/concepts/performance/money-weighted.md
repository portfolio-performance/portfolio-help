---
title: Geld gewichtete Rendite
---
# Die geld gewichtete Rendite
Die geld gewichtete Rendite ist identisch mit der internen Zinsfußmethode (IRR), die im Projektmanagement verwendet wird. Diese Berechnung berücksichtigt sowohl den Zeitpunkt (wann) als auch die Höhe (wie viel) der Cashflows innerhalb des Berichtszeitraums. Ein Cashflow ist jeder Betrag, der einem Portfolio hinzugefügt oder daraus entnommen wird. Die Grundformel für die IRR-Berechnung lautet:

<a id="irr-equation"></a>

$$\mathrm{MVB \times (1 + IRR)^{\frac{RD}{365}} + \sum_{t=1} ^{n}CF_t \times (1+IRR)^{\frac{RD_t}{365}} = MVE \qquad \text{(Eq 1)}}$$

wobei *n* = die Anzahl der Cashflows im Berichtszeitraum, CF<sub>t</sub> = der Cashflow zum Zeitpunkt *t*, und RD<sub>t</sub> = die Anzahl der verbleibenden Tage im Zeitraum nach CF<sub>t</sub>. Für MVB entspricht RD dem gesamten Zeitraum, dargestellt in Tagen. Um die Rendite zu annualisieren, musst du die verbleibenden Tage durch 365 teilen. Um die periodische Rendite für den gesamten Zeitraum wie z. B. 2 Jahre zu berechnen, teile durch die Anzahl der Tage des gesamten Zeitraums; z. B. 730 Tage.

Gleichung 1 ähnelt stark der Berechnung des Zukunftswerts. In Abbildung 1 wächst das Anfangskapital von 1000 EUR bei einer angenommenen Verzinsung von 10 % auf einen Zukunftswert von 1331 EUR in drei Jahren. Zusätzliche Cashflows von 500 EUR und 1000 EUR in den Folgejahren ergeben 605 EUR bzw. 1100 EUR. Der gesamte Zukunftswert der Anlage beträgt dann 3036 EUR nach drei Jahren.


Abbildung: Visualisierung der Zukunftswertberechnung.{class=pp-figure}

![](images/info-irr-future-value.svg) 

Die Berechnung des IRR ist die Umkehrung der Berechnung des Zukunftswerts (FV) einer Anlage. Du kennst den Zinssatz oder IRR nicht, aber du kennst den MVB, den MVE und die dazwischenliegenden Cashflows. Nach der Gleichung:

`1000 * (1 + IRR)^(3x365/365) + 500 * (1 + IRR)^(2x365/365) + 1000 * (1 + IRR)^(365/365) = 3036`

Ab hier werden Gleichungen in einem tabellenartigen Stil dargestellt, wobei das Sternchen (*) für die Multiplikation und das^K (^) für die Potenz verwendet wird. Dieser Ansatz führt zu kürzeren Gleichungen, die sich einfach in eine Tabellenkalkulation kopieren und dort überprüfen lassen.

`500 * (1 + IRR)^(2x365/365)` ist somit der erwartete Zukunftswert eines Cashflows von 500 EUR am 2025-01-01 bis zum Ende des Zeitraums (nach 2*365 Tagen) mit einem jährlichen Zinssatz = IRR. Beachte, dass Gleichung 1 ohne Cashflows der (annualisierten) einfachen Renditeformel [MVE = MVB x (1 + r)](./index.md) ähnelt.

Der IRR ist der jährliche Zinssatz, der auf den Anfangswert der Anlage (MVB) und alle nachfolgenden Cashflows für ihre jeweiligen Zeiträume angewendet werden muss, um den Endwert (MVE) zu erreichen. Anders gesagt: Der IRR deines Portfolios ist der jährliche Zinssatz, mit dem es wachsen (oder schrumpfen) muss, um den Endwert zu erreichen.

Leider gibt es keine einfache Möglichkeit, den IRR-Wert aus Gleichung 1 abzuleiten. Softwaretools wie Excel haben Funktionen wie IRR und XIRR, die einen Brute-Force-Ansatz verwenden und die Gleichung iterativ mit verschiedenen "Annahmen" für den IRR lösen, bis eine passende Übereinstimmung gefunden wird. In den folgenden Beispielen verwenden wir die Zielsteuerung (Goal Seek) von Excel, um die Lösung zu veranschaulichen.
## Definition der Cashflows

Das Konzept der Cashflows scheint einfach: Es bezeichnet das Geld, das in ein Systemzufließt oder daraus abfließ. Betrachten wir jedoch das demo-portfolio-03 als Beispiel (siehe Abbildung 2).

Abbildung: Übersicht der Transaktionen – Einzahlung (3x), Kauf (3x), Dividende, teilweiser Verkauf und Diagramme von share-1 und share-2.{class=pp-figure}

![](images/demo-portfolio-03-info.svg) 

Dieses Portfolio hat ein Depotkonto `broker-A (EUR)` und ein Wertpapierdepot `broker-A` mit zwei Wertpapieren `share-1` und `share-2`. Es werden nur vier [Arten von Transaktionen](../../reference/transaction/index.md) durchgeführt: Einzahlung, Kauf, Dividende und Verkauf. Die Frage ist, welche Cashflows in Gleichung 1 in diesem Kontext relevant sind. Zum Beispiel überträgt eine Einzahlung Geld in das Portfolio *und* in das Depotkonto. Ein Verkauf entzieht Geld aus einem Wertpapier und Wertpapierdepot *und* überträgt es in ein Depotkonto, *aber* er beeinflusst das Portfolio nicht.

Bevor die relevanten Cashflows definiert werden, muss festgelegt werden, auf welcher Ebene die Performanceberechnung erfolgen soll. Musst du die Performance des gesamten Portfolios (und für welchen Zeitraum), eines bestimmten Kontos oder Wertpapiers oder einer bestimmten Transaktion berechnen?

Aus Sicht des Portfolios treten Cashflows nur auf, wenn Geld oder Wertpapiere das Portfolio verlassen oder betreten. Nur vier Transaktionstypen sind relevant: `Einzahlung`, `Entnahme`, `Einlieferung` und `Auslieferung` (siehe Abbildung 3, links und rechts). Kauf-, Verkaufs- oder Dividendentransaktionen erzeugen keinen Portfolio-Cashflow. Geld fließt weder in das Portfolio hinein noch heraus; es bewegt sich nur zwischen Konten *innerhalb* des Portfolios.

Aus Sicht des Wertpapiers oder Wertpapierdepots sind nur fünf Transaktionen relevant: `Kauf`, `Verkauf`, `Dividende` sowie `Einlieferung` und `Auslieferung`. Diese Transaktionen bringen Geld in das Wertpapier (Depot) hinein oder heraus. Manche finden es schwierig zu erkennen, dass Dividenden keine Portfolio-Cashflows sind. Es scheint, als käme Geld von einer externen Quelle, ähnlich wie eine Einzahlung. Allerdings wird die Dividende von einem Unternehmen an seine Aktionäre als Gewinnverteilung gezahlt. Als Aktionär bist du im Grunde ein Teilhaber, sodass die Aktien die Dividende gewissermaßen selbst zahlen.

In Abbildung 3 fällt auf, dass der Cashflow in ein Wertpapier oder aus einem Wertpapier anders dargestellt wird als der in das Wertpapierdepot oder Portfolio (Quadrat versus Kreis). Betrachte den ersten Kauf von `share-1`. Der Abfluss aus dem Depotkonto beträgt 155 EUR. Dieser Betrag wird für den reinen Kapitalkauf (150 EUR), Gebühren (3 EUR) und Steuern (2 EUR) verwendet. Wie hoch ist also der Zufluss in das Wertpapier (Depot)? Es gibt vier Möglichkeiten

- **Mit Gebühren und Steuern (155 EUR)**: Dieser Betrag entspricht genau dem, was wir tatsächlich für `share-1` bezahlen. Aber selbst wenn der Aktienkurs *leicht* steigt, wird der MVE wahrscheinlich geringer als der MVB sein, mit einer *negativen* Performance als Ergebnis.
- **Nur mit Gebühren (153 EUR)**: Die Tatsache, dass wir 2 EUR Steuern gezahlt haben, sollte nicht berücksichtigt werden. Die Steuererhebung variiert stark von Land zu Land und liegt ebenfalls außerhalb unserer Kontrolle. Manche Länder erheben Steuern zum Kaufzeitpunkt (wie in diesem Fall), manche teilweise beim Kauf und teilweise später, und manche erheben sie zum Verkaufszeitpunkt. Es könnte argumentiert werden, Steuern aus der Performanceberechnung auszuschließen.
- **Nur mit Steuern (152 EUR)**: Gebühren werden nicht berücksichtigt; nur Steuern. Obwohl Gebühren ebenfalls sehr variabel sind, sind sie dem Kauf inhärenter als Steuern, da sie die tatsächlichen Kosten für den Broker zur Durchführung der Transaktion widerspiegeln sollten. Steuern einzubeziehen, aber Gebühren zu ignorieren, ist ein wenig widersprüchlich.
- **Ohne Gebühren und Steuern (150 EUR)**: Dies ist der Wert, den die 10 Aktien zum Kaufzeitpunkt hatten. Wenn das Wertpapier (Depot) in Zukunft mehr oder weniger wert ist, ist dies die Zahl zum Vergleich. In dieser Sicht sollten Gebühren und Steuern nicht in die Performanceberechnung einbezogen werden.

Es zeigt sich, dass Portfolio Performance eine Zwischenposition einnimmt. Für die Berechnung der Performance des gesamten Portfolios werden Gebühren und Steuern einbezogen (z. B. 155 EUR). Für die Performance auf Wertpapier- und Depotkontoebene werden nur Gebühren einbezogen, Steuern bleiben außen vor.


Abbildung: Definition aller möglichen Cashflows innerhalb eines Portfolios.{class=pp-figure}

![](images/transaction-cashflows.svg)
## <span style="color:orange">IRR auf Portfolioebene</span>

Die folgenden Beispiele berechnen den IRR für ein gesamtes Portfolio. Diesen Performance-Indikator findest du im Dashboard `Ansicht > Berichte > Performance`. Der resultierende IRR kann nicht auf ein einzelnes Konto oder Wertpapier extrapoliert werden. Es handelt sich um die Performance des gesamten Portfolios. Siehe die folgenden Abschnitte, um den IRR eines [bestimmten Wertpapiers](#irr-auf-wertpapierebene) oder [Trades](#irr-auf-transaktionsebene) zu berechnen. Wir verwenden das [demo-portfolio-03](../../assets/demo-portfolio-03.xml) für alle Beispiele.

### **Beispiel 1**: eine Einzahlung + Kauftransaktion

Nehmen wir an, in unserem demo-portfolio-03 ist *nur* die erste **Einzahlungstransaktion** am 15. Januar 2021 erfolgt. Für einen Berichtszeitraum von drei Jahren (2020-06-12 :material-arrow-right: 2023-06-12) beträgt der MVB des Portfolios null. Das Portfolio ist am 12. Juni 2020 tatsächlich leer. Am 15. Januar 2021 steigt der Kontostand des Depotkontos auf 155 EUR und bleibt bis zum 12. Juni 2023 auf diesem Niveau. Der MVE des Portfolios beträgt daher ebenfalls 155 EUR. Nach Gleichung 1 könnte der IRR abgeleitet werden aus:

```
MVB*(1+IRR)^(RD/365) + CF1*(1+IRR)^(RD1/365) = MVE
         ↓                        ↓            ↓
0*(1+0)^(1095/365)  +  155*(1+0)^(878/365) =  155
```

Es ist klar, dass `IRR=0` die Gleichung erfüllt, weil eins (1+0) hoch irgendeiner Potenz gleich eins ist. Daher bleibt die Performance des Depotkontos und folglich des Portfolios null, selbst nach mehreren Einzahlungen. Das liegt daran, dass Einzahlungen sowohl das Depotkonto als auch den MVE des Portfolios erhöhen, sodass Gleichung 1 mit IRR = 0 ausgeglichen bleibt.

Portfolio Performance hat einen speziellen Begriff für diese Art von Cashflows oder Transfers: `Performance-Neutrale Transfers`; siehe zum Beispiel das [Performance-Berechnungs-Widget](../../reference/view/reports/performance/calculation.md). Eine Einzahlung ist "Performance-Neutral", weil der Transfer von Geld den MVE und das Konto in gleicher Höhe beeinflusst. Ein Depotkonto erhält keine Zinsen und verursacht keine Kosten. Ein eingezahlter Betrag bleibt im Konto bis zum Ende des Zeitraums unverändert. Die Auswirkung auf die Performance (z. B. IRR) ist null.

Was passiert, wenn eine **Kauftransaktion** hinzugefügt wird, ähnlich wie die zweite Transaktion in Abbildung 2? Das Ergebnis ist zweifach:

- Das Depotkonto wird um 155 EUR reduziert, wodurch es auf null gebracht und die erste Transaktion aufgehoben wird.
- Der Wert von `share-1` wird um 10 Einheiten erhöht, die zum Kaufzeitpunkt 150 EUR wert waren. Die verbleibenden 5 EUR deckten Gebühren (3 EUR) und Steuern (2 EUR).

Da wir uns weiterhin auf die Berechnung der *Portfolio*-Performance konzentrieren, gilt die obige Gleichung weiterhin. Am Ende des Zeitraums wird `share-1` jedoch mit 19,006 EUR/Aktie notiert, was einen MVE des Portfolios von 190,06 EUR ergibt.

```
           MVB           +               CF1         =   MVE
            ↓                             ↓               ↓
0*(1+IRR)^(1095/365)  +  155*(1+IRR)^(878/365) =  190.06
```

Ein `IRR = 8,85 %` löst diese Gleichung. Um einen MVE von 190,06 EUR zu erzeugen, muss der anfängliche Cashflow CF1 von 155 EUR jährlich um 8,85 % über 2,41 Jahre bzw. 878 verbleibende Tage wachsen.
### **Beispiel 2**: mehrere Kauftransaktionen
Bei mehreren Cashflows wird die Ableitung des Internen Zinsfußes (IRR) viel komplexer. Nehmen wir zum Beispiel die drei Kauftransaktionen aus Abbildung 1. Die gleiche Logik wie zuvor erwähnt gilt weiterhin.

- MVB ist am 2020-06-12 weiterhin null. Die Periodenlänge beträgt drei Jahre bzw. 1095 Tage.
- Es gibt sechs Transaktionen: 3 Einzahlungen und 3 Kauftransaktionen (siehe Abbildung 2), was zu mehreren Cashflows auf mehreren Komponenten führt.
- Die Cashflows auf Portfolioebene betragen jeweils 155, 84 und 67 EUR (inklusive Gebühren und Steuern).
- Die verbleibenden Tage im Berichtszeitraum sind jeweils 878, 514 und 255 Tage für diese drei Cashflows.
- MVE = 15 Aktien zu einem Notierungspreis von 19,006 EUR und 5 Aktien zu 13,77 EUR, insgesamt 396,85 EUR. Das Depotkonto ist leer.

Ein `IRR = 15,60 %` löst die Gleichung.
```
MVB           CF1                    CF2                    CF3             MVE
↓              ↓                      ↓                      ↓               ↓
0 + 155*(1+IRR)^(878/365) + 84*(1+IRR)^(514/365) + 67*(1+IRR)^(255/365) = 396.85`
```


Abbildung 5 veranschaulicht die Berechnung in Excel ([Arbeitsmappe herunterladen](../../assets/demo-portfolio-03-calculation.xlsx)). Der anfängliche Cashflow von 155 EUR wäre auf 219,68 EUR angewachsen, wenn die Haltedauer 878 Tage betragen hätte und der jährliche Zinssatz 15,60 % gewesen wäre. Der zweite Kauf erhöht sich von 84 EUR auf 103,03 EUR. Der Gewinn von `share-2` erscheint aufgrund der geringeren Haltedauer kleiner. Die IRR-Berechnung kann in Excel mit der `Daten > Zielsteuerung-Methode` simuliert werden (siehe Abbildung 4). Die Methode versucht, den Wert des berechneten MVE (Zelle F11) auf den beobachteten MVE (manuelle Eingabe) zu setzen, indem der IRR-Wert (Zelle F3) iterativ geändert wird, bis eine Übereinstimmung (15,60 %) gefunden wird.

Bitte beachte, dass die individuell berechneten Endwerte der Aktien nicht unbedingt mit den beobachteten individuellen Endwerten übereinstimmen. Vergleiche zum Beispiel den erwarteten und beobachteten Wert von `share-2`. Der beobachtete Wert (Zelle J9) ist viel höher. Nur die Summe des gesamten Portfolios stimmt überein und derselbe berechnete IRR wird auf alle Aktien angewendet. Portfolio Performance kann – natürlich – auch den IRR für einzelne Wertpapiere berechnen; siehe unten, um die Performance von [einzelnen Wertpapieren](#irr-auf-wertpapierebene) und [Trades](#irr-auf-wertpapierebene) zu berechnen.

Abbildung: IRR-Berechnung für drei Kauftransaktionen. {class=pp-figure}

![](images/info-irr-caluclation-excel-buys-only.png)

### **Beispiel 3**: Kauf - Dividende - Verkauf Transaktionen

In PP werden die Cash-Erlöse aus einer Verkaufstransaktion auf ein Depotkonto eingezahlt. Eine Verkaufstransaktion ist somit das Gegenteil einer Kauftransaktion. Das Wertpapier (Konto) wird reduziert, während das referenzierte Depotkonto um denselben Betrag erhöht wird. Beide Cashflows heben sich gegenseitig auf.

Wenn eine Dividendenzahlung erfolgt, wird das zugehörige Depotkonto ebenfalls um den Dividendenbetrag erhöht. Es kann jedoch unklar erscheinen, woher dieses Geld stammt. Obwohl es von einer externen Quelle zu kommen scheint, behandelt Portfolio Performance es so, als würde es vom Wertpapier selbst erzeugt. Ohne das Wertpapier gäbe es keine Dividende. Wenn ein Unternehmen eine Dividende an seine Aktionäre zahlt, bedeutet das im Wesentlichen, dass du als Aktionär/Eigentümer dir selbst eine Dividende aus den Gewinnen oder Erträgen des Unternehmens zahlst. Daher sinkt der Wert des Unternehmens und deiner Aktien entsprechend.

Aus der Sicht der Portfolio-Performance-Berechnung sind diese Details jedoch nicht wichtig. Da kein Geld das Portfolio verlässt oder betritt, ist die Performance-Gleichung dieselbe wie in Beispiel 2, außer dass der MVE = 426,82 EUR beträgt, einschließlich des Ergebnisses aus Verkauf und Dividendenzahlung.

```
MVB              CF1                       CF2                       CF3             MVE
↓                 ↓                         ↓                         ↓               ↓
0 + 155*(1+0.2028)^(878/365) + 84*(1+0.2028)^(514/365) + 67*(1+0.2028)^(255/365) = 426.82`
```

Abbildung: IRR-Berechnung für Kauf-Verkauf-Dividende-Transaktionen. {class=pp-figure}

![](images/info-irr-caluclation-excel-buys-dividend-sell.png)

Wenn jedoch die Dividendenzahlung oder Verkaufstransaktion "verbraucht" wird (du hast dir davon einen Kaffee gekauft), was zu einem externen Cashflow (Entnahme) führt, sollte diese Transaktion in PP erfasst werden. Ebenso muss eine neue Transaktion in PP erfasst werden, wenn du die Dividende oder die Erlöse aus einem Verkauf reinvestieren möchtest.
### **Beispiel 4**: MVB > 0
In den vorherigen Beispielen fanden alle Transaktionen innerhalb des Berichtszeitraums statt. Das ist nicht immer der Fall. Es ist sehr wichtig, folgende Fälle zu unterscheiden:

  1. CF<sub>t</sub> tritt vor dem Beginn des Berichtszeitraums (MVB-Datum). Portfolio Performance berechnet den Wert von CF<sub>t</sub> über historische Kurse zum Zeitpunkt *t*. Der Marktwert der Anlage zum Zeitpunkt *t* wird in der Berechnung verwendet, nicht der Kaufwert. Die Haltedauer ist der gesamte Berichtszeitraum.

  2. CF<sub>t</sub> tritt nach dem Beginn, aber vor dem Ende des Berichtszeitraums. Der Wert von CF<sub>t</sub> ist durch die Transaktionsdaten bekannt. Die Haltedauer ist die Anzahl der verbleibenden Tage vom Zeitpunkt *t* bis zum Ende des Berichtszeitraums.

  3. CF<sub>t</sub> fällt nach dem Ende des Berichtszeitraums. CF<sub>t</sub> trägt nicht zum MVE bei und wird aus der IRR-Berechnung für diesen Berichtszeitraum ausgelassen.

 Betrachte ein Szenario, in dem die Haltedauer nur *zwei* Jahre beträgt (vom 2021-06-12 bis 2023-06-12), bzw. 730 Tage. Da der erste Kauf von `share-1` außerhalb dieses Zeitraums liegt (Punkt 1 oben), wird der Notierungspreis von `share-1` zu Beginn des Zeitraums verwendet, anstatt des tatsächlichen Kaufpreises.

- MVB = 177,94 EUR, entsprechend 10 Aktien von `share-1` zum Schlusskurs von 17,794 EUR am 11. Juni 2021 (= Schlusskurs des Tages vor Beginn des Zeitraums).
- Zusätzliche Käufe: zwei zusätzliche Käufe innerhalb des Berichtszeitraums mit jeweiligen verbleibenden Tagen von 514 und 255 Tagen und bekannten Kauftransaktionspreisen.
- Die Dividende und der Verkauf werden zum Enddatum im MVE bewertet und werden in dieser Berechnung nicht als CF betrachtet.
- MVE = 426,82 EUR, einschließlich 125 EUR auf dem Depotkonto aus Dividende und Verkauf.

Die resultierende Formel mit `IRR = 17,63 %` lautet:

```
            MVB                       CF2                    CF3             MVE
             ↓                         ↓                      ↓               ↓
177.94 x (1+IRR)^(730/365) + 84*(1+IRR)^(514/365) + 67*(1+IRR)^(255/365) = 426.82`
```

Abbildung: IRR-Berechnung für eine 2-jährige Haltedauer (MVB > 0).{class=pp-figure}

![](images/info-irr-caluclation-excel-2y-period.png)


## <span style="color:orange">IRR auf Wertpapierebene</span>

Der Wert des IRR, berechnet auf Portfolioebene, sagt wenig über die Performance eines bestimmten Wertpapiers aus. Zum Beispiel beträgt der IRR von `demo-portfolio-03` (3-jähriger Berichtszeitraum) 20,28 % (siehe Abbildung 5). Der Wertpapier-IRR von `share-2` beträgt 112,53 % (siehe Abbildung 7 oben). Ein kurzer Blick auf Abbildung 7 (unten) sollte klären, warum: Das Wertpapier wird zum niedrigsten Preis während des gesamten Zeitraums erworben. Du kannst den IRR für jedes Wertpapier separat über das Menü `Ansicht > Berichte > Wertpapiere` abrufen (siehe Abbildung 7).

Abbildung: IRR-Berechnung für einzelne Wertpapiere.{class=pp-figure}

![](images/info-irr-calculation-securities.png)

 Die relevanten Transaktionen bei der Berechnung der Performance eines einzelnen Wertpapiers sind Kauf, Verkauf und Dividende (siehe Abbildung 3). In diesem Fall waren keine Wertpapierlieferungen beteiligt. Bitte beachte, dass aus der Sicht eines einzelnen Wertpapiers:
 
- Kauf: Erzeugt einen Cash-Abfluss aus dem Depotkonto und einen Cash-Zufluss zum Wertpapier.
- Verkauf: Erzeugt einen Cash-Abfluss aus dem Wertpapier und einen Cash-Zufluss zum Depotkonto.
- Dividende: Erzeugt einen Cash-Abfluss aus dem Wertpapier und einen Cash-Zufluss zum Depotkonto.
!!! Wichtig
    - Der Cashflow zu und von einem Wertpapier ist immer *inklusive* Gebühren. Gebühren gelten als inhärenter Teil des Wertpapiers und die Performance des Wertpapiers ist teilweise von der Höhe der Gebühren abhängig.

    - Steuern sind aus der Berechnung des Wertpapier-IRR *ausgeschlossen*. Dieser Ausschluss ist gerechtfertigt, da Steuern nicht direkt mit einem bestimmten Wertpapier verbunden sind, sie werden von der Regierung erhoben (manchmal zu späteren Zeitpunkten) und liegen außerhalb der Kontrolle des Investors. Anders als Gebühren, die bis zu einem gewissen Grad beeinflusst werden können, können Steuern nicht beeinflusst werden. Daher ist der Cashflow, der für die Wertpapier-IRR-Berechnung berücksichtigt wird, die Belastung der Transaktion minus Steuern.

    - Im Gegensatz zum Portfolio-IRR werden Dividenden-, Kauf- und Verkaufstransaktionen als Cashflows behandelt. Das Geld aus diesen Transaktionen wird das Wertpapier "betreten" oder "verlassen". Dies geschieht am Transaktionsdatum. Der Kauf/Verkauf des Wertpapiers (zu einem guten oder schlechten Zeitpunkt) und die Zahlung von Dividenden beeinflussen die Performance des Wertpapiers. Als Nebeneffekt sind Depotkonten *nicht* in die Wertpapier-IRR-Berechnung einbezogen.

    - Bei einem Wertpapier mit mehreren Transaktionen kann der Kaufpreis und Wert etwas schwierig zu bestimmen sein. Zum Beispiel sind die verbleibenden 10 Aktien von `share-1` das Ergebnis von zwei Kauftransaktionen und einer Verkaufstransaktion. Nach dem FIFO-Prinzip (First In, First Out) bestehen diese 10 Aktien aus den 5 verbleibenden Aktien aus dem ersten Kauf und den 5 Aktien aus dem zweiten Kauf. Dies ergibt einen Durchschnittspreis von 15,50 EUR (siehe Beispiel 6).


### **Beispiel 5**: ein Wertpapier mit einer Kauftransaktion

Ein unkompliziertes Beispiel ist die IRR-Berechnung von `share-2`. Die einzelne Kauftransaktion fällt in jeden Haltedauer (1, 2 oder 3 Jahre). Der gesamte Cashflow der Transaktion, einschließlich Gebühren aber ohne Steuern, beträgt 66 EUR.

- MVB = 0 EUR.
- Erster und einziger Cashflow: 8 Aktien zu 8 EUR/Aktie + 2 EUR Gebühren. Verbleibende Tage = 255 für einen 3-Jahres-Zeitraum, endend am `2023-06-12`.
- MVE = 111,76 EUR bzw. 8 Aktien zu 13,97 EUR/Aktie.

Einsetzen dieser Werte in Gleichung 1 ergibt eine Lösung mit `IRR = 112,53 %`; siehe auch Abbildung 8.

```
          MVB        +            CF1       =   MVE
           ↓                       ↓             ↓
0 x (1+IRR)^1095/365 + 66 x (1+IRR)^255/365 =  111.76
```


### **Beispiel 6**: ein Wertpapier mit mehreren Transaktionen

Wie in Abbildung 2 zu sehen ist, hat `share-1` mehrere Transaktionen, 2x Kauf, teilweiser Verkauf und Dividende. Es ist wichtig, die Daten und Cashflows korrekt zu erfassen, siehe Abbildung 9.

Abbildung: IRR-Berechnung für ein einzelnes Wertpapier mit mehreren Transaktionen.{class=pp-figure}

![](images/info-irr-calculation-multiple-securities.png)

Der erste und zweite Cashflow sind ziemlich unkompliziert. 10 Aktien zu 15 EUR/Aktie + 3 EUR Gebühren und 5 Aktien zu 16 EUR/Aktie plus 3 EUR Gebühren. Unter der Annahme eines `IRR = 18 %` (siehe Abbildung 7) beträgt der berechnete Endwert von `share-1` = 153 x 1.18^(878/365) = 227,81 EUR. 

Bitte beachte, dass Dividendenzahlungen und Verkäufe als Cashflows am Transaktionsdatum erfasst werden. Dies unterscheidet sich vom Verhalten bei IRR-Berechnungen auf Portfolioebene. 

Einsetzen dieser Werte in Gleichung 2 ergibt:

```
MVB             CF1 (Kauf)               CF2 (Kauf)               CF3 (Dividende)             (Verkauf)          MVE
↓                ↓                        ↓                        ↓                           ↓              ↓
0 + 153 x (1+IRR)^(878/365) + 83 x (1+IRR)^(514/365) - 30 x (1+IRR)^(179/365) - 107 x (1 + IRR)^(61/365) = 190.06`
```

Wie aus Abbildung 8 ersichtlich ist, passt ein `IRR = 18,00 %` in die Gleichung.

## <span style="color:orange">IRR auf Transaktionsebene</span>
Ein Trade wird durch die Aggregation aller Kauf- und Verkaufstransaktionen bezogen auf ein bestimmtes Wertpapier gebildet. Ein Trade kann als entweder "geschlossen" oder "offen" klassifiziert werden. Ein geschlossener Trade bedeutet, dass keine weiteren Transaktionen innerhalb dieses Trades durchgeführt werden können, während ein offener Trade bedeutet, dass zusätzliche Transaktionen möglich sind. Das `demo-portfolio-03` enthält 3 Trades (siehe `Bericht > Performance > Trades`; Abbildung 9). Ein *geschlossener* Trade beginnt mit einem Kauf von `share-1` am `2021-01-15` und endet mit einem teilweisen Verkauf am `2022-01-14`. Die verbleibenden Aktien initiieren den zweiten *offenen* Trade, beginnend am `2022-01-14` und endend am aktuellen Datum (z. B. `2023-06-12`). Der dritte Trade ist ebenfalls offen, weil `share-2` noch nicht verkauft wurde.

!!! Wichtig
    - Die Performance eines Trades wird immer **mit Gebühren und Steuern** berechnet.
    - Im Gegensatz zur Portfolio- und Wertpapier-IRR-Berechnung kannst du **keinen** Berichtszeitraum festlegen. Ein geschlossener Trade hat ein festes Start- und Enddatum. Alle offenen Trades haben ein Enddatum, das auf den heutigen Tag gesetzt ist.
    - Portfolio Performance folgt dem **FIFO-Prinzip** (First-In; First-Out), um zu bestimmen, welche Aktien verkauft werden. Die 5 Aktien, die am `2023-04-12` verkauft wurden, entsprechen den am `2021-01-15` erworbenen, nicht den am `2022-01-14` erhaltenen.

Abbildung: IRR-Berechnung für Trades.{class=pp-figure}

![](images/mnu-view-reports-trade-irr-example.png)

### **Beispiel 7**: IRR-Berechnung eines geschlossenen Trades

Fünf Aktien von `share-1` wurden am 12. April 2023 verkauft. Der historische Schlusskurs an diesem Tag war 22,40 EUR/Aktie. Gebühren und Steuern betrugen 7 EUR, was einen Nettotransaktionswert von 105 EUR ergibt (siehe Abbildung 1) oder den Exit-Wert in Abbildung 10.

Aufgrund des FIFO-Prinzips stammten diese 5 Aktien aus dem 1. Kauf, was bedeutet, dass sie für 5 x 15 EUR = 75 EUR gekauft wurden. Die Gebühren und Steuern (5 EUR für 10 Aktien) werden proportional verteilt, in diesem Fall 5/2 = 2,5 EUR. Der Einstiegswert dieses geschlossenen Trades beträgt somit 77,50 EUR. Die Wertpapiere werden 817 Tage gehalten (vom `2021-01-15` bis `2023-04-12`). Die Verkaufstransaktion wird mit dem MVE zusammenfallen. Wir könnten die [vereinfachte Gleichung](index.md) (ohne Transaktionen) verwenden. Ein `IRR = 14,53 %` löst die Gleichung.

```
MVB x (1 + IRR)^RD/365   =   MVE
↓                        ↓
  0  x (1 + IRR)^817/365  =   105
```


### **Beispiel 8**: IRR-Berechnung eines offenen Trades

!!! Wichtig
    Portfolio Performance verwendet immer das aktuelle Datum, um den IRR eines offenen Trades zu berechnen. Wenn du dem vorherigen Beispiel folgen möchtest, kannst du versuchen, das Systemdatum auf deinem Computer zu ändern. Ein Neustart von Portfolio Performance ist nicht erforderlich.

Nehmen wir an, heute ist der 2023-06-12. Der offene Trade mit `share-2` ist ziemlich einfach. Bezüglich Abbildung 2 wurden diese Aktien für einen Nettowert von 64 EUR + 3 EUR Gebühren und Steuern am `2022-09-30` erworben, was 255 Tage her ist, davon ausgehend, dass das heutige Datum der 12. Juni 2023 ist. Der aktuelle Wert beträgt 111,76 EUR, was zu `67 * (1 + IRR)^255/365 = 111.7 ` oder `IRR = 108 %` führt.

Der offene Trade mit `share-1` ist ein Sonderfall. Da es sich um einen offenen Trade handelt, endet er am aktuellen Tag (`2023-06-12`). Die Anzahl der Tage zwischen dem Kaufdatum und heute beträgt 696 Tage. Der historische Preis an diesem Datum war 19,006 EUR/Aktie. Der Exit-Wert beträgt somit 190,06 EUR.

Der Trade besteht aus Aktien, die 2021 und 2022 gekauft wurden. Fünf Aktien stammen aus 2021. Der Cashflow dieser Aktien beträgt somit 77,5 EUR (siehe auch Absatz oben). Heute sind sie mit 95,03 EUR bewertet. Die verbleibenden 5 Aktien stammen vom `2022-01-04` mit einem Cashflow von 5 x 16 EUR/Aktie + 4 EUR Gebühren und Steuern (siehe Abbildung 1). Diese 5 Aktien sind heute (`2023-06-12`) ebenfalls 95,03 EUR wert.