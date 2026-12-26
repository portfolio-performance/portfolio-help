---
title: Zusammenschluss (Fusion) zweier Firmen
changes:
  - date: 2026-12-26
    author: stoeggich
    description: Erfassung von Gebühren bei einer Fusion erklärt
---

Eine Fusion (Zusammenschluss) tritt ein, wenn sich zwei separate Unternehmen zusammenschließen, um eine neue Organisation zu bilden, während eine Übernahme bedeutet, dass ein Unternehmen ein anderes übernimmt. Wie [Investopedia](https://www.investopedia.com/ask/answers/021815/what-difference-between-merger-and-acquisition.asp) erklärt, ist die Unterscheidung zwischen diesen beiden Begriffen zunehmend verschwommen.

Am Samstag, den 16. Januar 2021, wurde die Fusion zwischen Peugeot S.A. (PSA) und Fiat Chrysler Automobiles N.V. (FCA) abgeschlossen, was zur Gründung von Stellantis N.V. (STLA) führte. Abbildung 1 zeigt historische Kursdaten der beteiligten Unternehmen, heruntergeladen von XETRA über PortfolioReport, mit den jeweiligen ISIN-Nummern: FCA (NL0010877643), PSA (FR0000121501) und Stellantis (NL00150001Q9).

Abbildung: Historische Kurse für Fiat, Peugeot und Stellantis vom 01.07.2020 bis 01.07.2021. {class=pp-figure}

![](./images/record-merger.png)

Die Entschädigung für die alten Aktionäre bei der Stellantis-Fusion war:

- Jeder FCA-Aktionär erhielt 1 Stellantis-Aktie für jede FCA-Aktie, die er hielt.
- Jeder PSA-Aktionär erhielt 1,742 Stellantis-Aktien für jede PSA-Aktie, die er hielt.

Wie in Abbildung 1 dargestellt, waren die Schlusskurse der Unternehmen am Tag vor der Stellantis-Fusion: FCA bei 12,68 € und PSA bei 22,07 €. Basierend auf dem Entschädigungsverhältnis hätte der PSA-Preis 1,742 × FCA-Preis, also 12,68 € × 1,742 = 22,09 €, betragen, was nahezu dem PSA-Schlusskurs von 22,07 € entspricht. Stellantis hatte nach der Fusion einen positiven Börsenstart an europäischen Börsen, wobei die Aktien am ersten Handelstag um 8 % von 12,68 € auf etwa 13,60 € stiegen.

Die Erfassung dieser Fusion in Portfolio Performance ist unkompliziert, da es sich um die Erstellung eines neuen Wertpapiers handelt. Um dein Portfolio zu aktualisieren:

1. Verkaufe die FCA- und PSA-Aktien zu ihren jeweiligen Preisen.
2. Kaufe die Stellantis-Aktien (STLA). Die Anzahl der gekauften Stellantis-Aktien wird berechnet als 1,742 × FCA-Aktien + PSA-Aktien. Da keine Teilaktien gehandelt werden können, wird dein Broker die Anzahl der Stellantis-Aktien wahrscheinlich abrunden, was einen kleinen Cash-Überschuss in deinem Einlagekonto hinterlässt.

## Gebühren für die Fusion

Wenn dein Broker für die Fusion eine Gebühr verlangt, erfasse sie nur einmal:

- Ist die Gebühr im Kaufbetrag enthalten, trage sie im Feld `Gebühren` der Transaktion `Kauf` ein.
- Wird die Gebühr getrennt von deinem Einlagekonto abgebucht, erfasse eine Transaktion [`Gebühren`](../reference/transaction/fees-taxes.md) zum neuen Wertpapier. Das gilt auch, wenn du die Fusion mit Aus- und Einlieferung statt mit Verkauf und Kauf erfasst, denn [Gebühren einer Ein- oder Auslieferung](../reference/transaction/delivery.md#gebuhren-und-steuern) verändern das Einlagekonto nicht.
