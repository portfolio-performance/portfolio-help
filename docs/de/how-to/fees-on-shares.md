---
title: Verwaltungsgebühren buchen
---

Neben Transaktionsgebühren berechnen einige Broker Verwaltungsgebühren, typischerweise einen jährlichen Prozentsatz des Portfolio-Werts. In solchen Fällen zieht der Broker diese Gebühren ab, indem er einen kleinen Teil deiner Aktien verkauft, wodurch die Gesamtzahl der Aktien, die du besitzt, reduziert wird.

Dies ist im Wesentlichen eine Verkaufstransaktion, gefolgt von einer Gebührenbuchung. Diese können in einer einzigen Transaktion über eine [*Auslieferung*](../reference/transaction/delivery.md) gebucht werden, bei der die Aktien verkauft und die Gebühren auf den verkauften Wert innerhalb derselben Transaktion angewendet werden. Das Ergebnis ist ein **Gesamtbetrag der Auslieferung von 0**.

Abbildung: Auslieferung zur Buchung der Gebührenbuchung. {class=pp-figure}

![](images/fees-on-shares-outbound.png)

Um diese Gebühren korrekt zu buchen, ist es wichtig, dass dein Broker die Anzahl der verkauften Aktien angibt.

!!! Hinweis
    Dies kann in einer [*Auslieferung*](../reference/transaction/delivery.md) und nicht in einem [*Verkauf*](../reference/transaction/buy-sell.md) erfolgen, da eine Verkaufstransaktion in Portfolio Performance keinen Endwert von null haben kann.

!!! info "🇫🇷 Praktische Anwendung für französische Produkte"
    Mit dieser Methodik können Gebühren für Wertpapiere in französischen *assurances-vies* gebucht werden.

### Beispiel

In diesem Beispiel betrachten wir 0,5671 Aktien von `stock-A`, die über einen Broker gehalten werden, der jährliche Verwaltungsgebühren von 0,75 % erhebt, abgezogen 4 Mal pro Jahr: 0,75 % / 4 = 0,1875 % Gebühren pro Quartal, am 19. Dezember, 18. März, 17. Juni und 18. September.

Die ersten Quartalsgebühren für `stock-A` bestehen aus einem Verkauf von `0,75/100/4 * 0,5671 = 0,001` Aktien, deren Verkaufswert als Gebühren einbehalten wird.
Und wieder am 18. März: `0,75/100/4 * 0,5661 = 0,001` Aktien werden vom Broker verkauft und der Verkaufswert als Gebühren einbehalten. Gleiches gilt für die anderen Termine.

Abbildung: Mehrere Gebührenbuchungen als Auslieferung. {class=pp-figure}

![](images/fees-on-shares-transactions-list.png)

Das [Performance-Diagramm](../reference/view/reports/performance/performance-chart.md) zeigt die Auswirkungen dieser Gebühren: Im Vergleich zur Kursentwicklung von `stock-A` ist unsere `stock-A`-Performance über ein Jahr 0,75 % niedriger als die ihres Benchmarks.

Abbildung: Performance-Unterschied aufgrund der Verwaltungsgebühren. {class=pp-figure}

![](images/fees-on-shares-performance.png)

### Zweite Methode

Dies könnte auch durch die Trennung von Verkaufs- und Gebührenbuchungen erfolgen, indem:

1. Zunächst eine [*Verkauf*](../reference/transaction/buy-sell.md)-Transaktion
2. Dann eine [*Gebühren*](../reference/transaction/fees-taxes.md)-Transaktion auf dem Einlagekonto, bezogen auf das verkaufte Wertpapier

verwendet wird. Dies erzeugt jedoch zwei Transaktionen und erfordert die Nutzung eines Einlagekontos.

Abbildung: Transaktionsliste auf dem Einlagekonto mit dieser zweiten Methode. {class=pp-figure}

![](images/fees-on-shares-second-method.png)
