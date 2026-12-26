---
title: Optionen buchen
description: Gekaufte und geschriebene Optionen als eigene Wertpapiere buchen und worauf du bei geschriebenen Optionen achten musst.
---

Portfolio Performance (PP) hat keinen eigenen Buchungstyp für Optionen. Als Workaround kannst du für jede Option ein eigenes Wertpapier anlegen und normale Käufe und Verkäufe buchen. Für Optionen, die du kaufst, funktioniert das gut. Für Optionen, die du schreibst (als Stillhalter verkaufst), funktioniert es nur mit Einschränkungen.

## Die Option anlegen

1. Lege für jede Option ein neues [Wertpapier](../reference/file/new.md#wertpapier) an, also für jede Kombination aus Basiswert, Verfallstag, Basispreis und Call oder Put. Verwende den Namen des Kontrakts, zum Beispiel `PUT XYZ 2026-06-19 190`.
2. Lege fest, woher die Kurse kommen. Yahoo Finance bietet für viele US-Optionen Kurse unter dem Kontraktsymbol an, zum Beispiel `ORCL171117C00050000`. Andernfalls trägst du die Kurse von Hand ein.

**Stückzahl:** Trage die Anzahl der zugrunde liegenden Aktien ein, nicht die Anzahl der Kontrakte: Kontrakte × Multiplikator. Der Preis einer Option gilt je Aktie des Basiswerts, nur so ergibt Stück × Kurs den richtigen Betrag. Der Multiplikator ist oft 100, prüfe ihn aber auf der Abrechnung deines Brokers. Die Anzahl der Kontrakte kannst du als Notiz eintragen.

*Beispiel:* Ein Kontrakt mit dem Multiplikator 100 zum Preis von 4,40 EUR wird als 100 Stück zum Kurs von 4,40 EUR gebucht, zusammen 440 EUR.

## Optionen, die du kaufst

| Ereignis | Buchung |
|---|---|
| Du kaufst die Option | [Kauf](../reference/transaction/buy-sell.md) von 100 Stück zu 4,40 EUR |
| Du verkaufst die Option | [Verkauf](../reference/transaction/buy-sell.md) von 100 Stück zum erzielten Kurs |
| Die Option verfällt wertlos | [Auslieferung](../reference/transaction/delivery.md) von 100 Stück mit dem Bruttowert 0 |
| Du übst die Option aus | Auslieferung mit dem Bruttowert 0, danach Kauf (Call) oder Verkauf (Put) des Basiswerts zum Basispreis |

Einen Verkauf mit dem Betrag 0 nimmt PP nicht an, eine Auslieferung dagegen schon. Verfällt die Option aus dem Beispiel wertlos, zeigt PP einen Verlust von 440 EUR.

## Optionen, die du schreibst

Wenn du eine Option schreibst, erhältst du zuerst eine Prämie und musst die Option später eventuell zurückkaufen. Solche Short-Positionen unterstützt PP nicht offiziell. Es gibt zwei Workarounds, beide mit Nachteilen.

### Methode 1: Erst verkaufen, dann kaufen

| Ereignis | Buchung |
|---|---|
| Du schreibst die Option | Verkauf von 100 Stück zu 4,40 EUR |
| Du kaufst die Option zurück | Kauf von 100 Stück zum gezahlten Kurs |
| Die Option verfällt wertlos | Kauf von 100 Stück mit dem Bruttowert 0,01 EUR |
| Die Option wird ausgeübt (Zuteilung) | Kauf von 100 Stück mit dem Bruttowert 0,01 EUR, danach Kauf (Put) oder Verkauf (Call) des Basiswerts zum Basispreis |

Der Betrag von 0,01 EUR ist nötig, weil PP keinen Kauf mit dem Betrag 0 annimmt. Verwende hier keine Auslieferung: Sie würde den negativen Bestand vergrößern, statt die Position zu schließen.

Solange die Option offen ist, ist ihr Bestand negativ, und die Konsistenzprüfung meldet ein Problem. Diese Meldung kannst du bei diesem Wertpapier ignorieren. Außerdem berechnet PP bei negativem Bestand nicht alle Kennzahlen richtig, auch nicht, nachdem die Position geschlossen ist:

| Wo | Ergebnis |
|---|---|
| Kontostand, Gesamtwert des Portfolios | richtig |
| `Berichte > Performance > Trades` | Gewinn oder Verlust richtig |
| Performance des gesamten Portfolios (TTWROR) | richtig, wenn die Kurse der Option aktuell sind |
| `Berichte > Performance > Berechnung` | falsch, der Gewinn oder Verlust der Option fehlt oder stimmt nicht |
| `Berichte > Performance > Wertpapiere` | Renditen und Einstandswert der Option sind falsch |

### Methode 2: Die Prämie als Gebührenerstattung buchen

Buche die erhaltene Prämie als [Gebührenerstattung](../reference/transaction/fees-taxes.md) und den Betrag für den Rückkauf als Gebühr. Verfällt die Option wertlos, ist nichts weiter zu buchen. Wird sie ausgeübt, buchst du den Kauf oder Verkauf des Basiswerts zum Basispreis.

Diese Methode vermeidet einen negativen Bestand, und `Berichte > Performance > Berechnung` enthält das Ergebnis. Die Nachteile sind:

- Prämien vermischen sich mit den echten Gebühren, du kannst sie also nicht getrennt auswerten.
- PP kennt die offene Option nicht. Die Prämie zählt sofort als Gewinn, auch wenn ein Rückkauf teuer wäre.

### Welche Methode passt?

Nimm Methode 1, wenn du das Ergebnis jeder Option in der Liste der Trades sehen möchtest. Nimm Methode 2, wenn dir die Kennzahlen des gesamten Portfolios wichtiger sind. Mische die beiden Methoden nicht bei derselben Option.

!!! warning "Prämien nicht als Dividende buchen"
    Das wird oft vorgeschlagen, verfälscht aber die Auswertung der Dividenden. Außerdem kann eine Dividende nicht negativ sein, einen Verlust beim Rückkauf könntest du also nicht buchen.

Diese Workarounds werden auch im Forum diskutiert, zum Beispiel unter [Optionsprämien verbuchen](https://forum.portfolio-performance.info/t/optionspramien-verbuchen/460) und [Expiry of options](https://forum.portfolio-performance.info/t/expiry-of-options/27787) (Englisch).
