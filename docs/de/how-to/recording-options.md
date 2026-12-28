---
title: Optionen buchen
description: Gekaufte Optionen als eigene Wertpapiere buchen.
---

Portfolio Performance hat keinen eigenen Buchungstyp für Optionen. Lege für jede Option ein eigenes [Wertpapier](../reference/file/new.md#wertpapier) an und buche Käufe und Verkäufe wie bei einer Aktie.

Als Stückzahl trägst du Kontrakte × Multiplikator ein.

*Beispiel:* Du kaufst einen Kontrakt mit dem Multiplikator 100 zum Preis von 4,40 EUR. Das ist ein Kauf von 100 Stück zum Kurs von 4,40 EUR, zusammen 440 EUR.

| Ereignis | Buchung |
|---|---|
| Du kaufst die Option | [Kauf](../reference/transaction/buy-sell.md) |
| Du verkaufst die Option | [Verkauf](../reference/transaction/buy-sell.md) |
| Die Option verfällt wertlos | [Auslieferung](../reference/transaction/delivery.md) mit dem Bruttowert 0 |
| Du übst die Option aus | Auslieferung mit dem Bruttowert 0, danach Kauf (Call) oder Verkauf (Put) des Basiswerts zum Basispreis |

Geschriebene Optionen (Short-Positionen) unterstützt Portfolio Performance nicht offiziell. Behelfslösungen werden im [Forum](https://forum.portfolio-performance.info/t/optionspramien-verbuchen/460) diskutiert.
