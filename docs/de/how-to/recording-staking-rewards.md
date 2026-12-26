---
title: Staking-Rewards buchen
description: Staking-Rewards für Kryptowährungen als Dividende mit anschließendem Kauf buchen.
---

Wenn du eine Kryptowährung stakst, erhältst du dafür Rewards, meist als zusätzliche Einheiten desselben Coins. Portfolio Performance hat dafür keinen eigenen Buchungstyp. Ein Konto kann keine Kryptowährung führen, und eine Dividende lässt sich nur in Geld buchen, nicht in Coins.

Der Workaround ist derselbe wie bei einer [Aktiendividende](handling-choice-dividend.md): Du buchst den Wert des Rewards als Dividende und kaufst von diesem Betrag die erhaltenen Coins. Dieser Weg wird auch im [Forum](https://forum.portfolio-performance.info/t/einnahmen-aus-lending-staking-von-kryptowahrungen/11498) diskutiert.

## Den Reward buchen

Angenommen, du hältst 100 Coins und erhältst einen Reward von 0,5 Coins. Der Kurs liegt an diesem Tag bei 20 EUR je Coin. Der Reward ist also 0,5 × 20 EUR = 10 EUR wert.

1. Buche eine [Dividende](../reference/transaction/dividend.md) über das Menü `Buchung > Dividende`. Wähle die Kryptowährung, den Tag des Rewards und ein Konto aus. Trage 10 EUR als `Bruttowert` ein. Die Stückzahl bleibt bei 100, also bei den Coins, die du schon hältst.
2. Buche einen [Kauf](../reference/transaction/buy-sell.md) über das Menü `Buchung > Kauf`. Verwende denselben Tag und dasselbe Konto. Trage 0,5 Stück zu einem Kurs von 20 EUR ein.

Dividende und Kauf gleichen sich aus, der Kontostand ändert sich also nicht. Du hältst jetzt 100,5 Coins, und der Reward von 10 EUR erscheint in den Berichten als Dividende.

Behält dein Anbieter eine Gebühr ein, trage den Reward vor Abzug der Gebühr als `Bruttowert` und die Gebühr in der Dividende ein. Kaufe dann nur die Coins, die du tatsächlich erhalten hast.

!!! tip "Viele kleine Rewards"
    Manche Anbieter zahlen Rewards täglich aus. Du kannst sie zusammenfassen, zum Beispiel zu einer Dividende und einem Kauf pro Monat, jeweils mit der Summe der Coins und ihrem Gesamtwert. Das ist weniger genau, spart aber viel Arbeit. Nötig ist es auch, wenn ein einzelner Reward weniger als einen Cent wert ist, denn ein Betrag von null ist nicht möglich.
