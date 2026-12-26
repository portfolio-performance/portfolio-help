---
title: Einlage und Entnahme
---

Eine Einlage ist der Vorgang, bei dem Geld auf ein Einlagekonto eingezahlt wird, während eine Entnahme der Vorgang ist, bei dem Geld von einem Konto abgehoben wird. Ein Einlagekonto wird manchmal auch als `Geldkonto` bezeichnet. 

Abbildung: Beispiel einer Einlage (in EUR) und Entnahme in USD. {class=pp-figure}

![](images/deposit-withdrawal.svg)

Abbildung 1 zeigt eine Einlage von 15 EUR und eine Entnahme von 14 USD. Obwohl die Einlage den Kontostand *deines* Kontos erhöht (belastet), wird sie als `Gutschrift` bezeichnet, weil die Mittel von einem Dritten stammen, dessen Konto reduziert (gutgeschrieben) wird. Dies ähnelt einem Szenario wie einer Warenrücksendung, bei der du eine Gutschrift vom Unternehmen erhältst.

!!! tip "Nicht jede Gutschrift ist eine Einlage"
    Ein Bonus oder Cashback von deinem Broker ist ein Ertrag und kein neues Kapital. Siehe [Bonus, Cashback und andere Gutschriften](interest.md#bonus-cashback-und-andere-gutschriften).

Die Währung der Transaktion wird durch das zugehörige Einlagekonto bestimmt. Obwohl es redundant erscheinen mag, die Währung in die Namen der Einlagekontos aufzunehmen, kann es hilfreich sein, um ein Konto schnell auszuwählen, wenn du es aus einem Dropdown-Menü auswählst. Wenn du sie `einlagekonto-1`, `einlagekonto-2` benennst, musst du dir merken, dass konto-1 für EUR und konto-2 für USD ist.

Implizite Einlagen oder Entnahmen können auch durch andere Transaktionen erfolgen, wie zum Beispiel einen Aktienkauf, der automatisch eine Entnahme des entsprechenden Betrags von einem Einlagekonto auslöst.

Ein häufiger Fehler von Anfängern ist, eine Kauftransaktion zu erfassen, ohne zuvor sicherzustellen, dass die notwendigen Einlagen getätigt wurden. Dies kann zu einem negativen Kontostand auf dem Einlagekonto führen, was den Marktwert des Portfolios am Ende des Berichtszeitraums beeinflusst und damit die Performance des Portfolios beeinträchtigt. Dieser Effekt ist natürlich in der Performance eines einzelnen Wertpapiers oder einer einzelnen Transaktion nicht sichtbar.

Es ist nicht möglich, ein Zins auf ein Einlagekonto zu setzen, wie es bei Banken üblich ist. Daher behalten Gelder, die auf ein Einlagekonto eingezahlt werden, ihren exakten Wert bis zum Ende des Berichtszeitraums (MVE). Somit haben Einlagen und Entnahmen allein keinen Einfluss auf die Performance des Portfolios. Angenommen, der Marktwert (MVB) des Portfolios beträgt 100 EUR zu Beginn des Berichtszeitraums und es gibt nur eine Einlage von 50 EUR genau in der Mitte des 1-Jahres-Zeitraums (siehe [Konzepte > Performance](../../concepts/performance/index.md) für weitere Informationen zur Berechnung).

- TTWROR: `r = [150/(100 + 50)] - 1 = 0%`. 
- IRR: `150 = 100 x (1 + IRR)^1 + 50 x (1 + IRR)^1/2 = 0%`.

Um ein Einlagekonto mit Zinsen zu versehen, kannst du das Menü `Transaction > Interest` verwenden.

