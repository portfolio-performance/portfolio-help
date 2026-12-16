---
title: Kontotypen
---

# Kontotypen

Ein Konto ist eine Sammlung von [Buchungen](../../transaction/index.md). Diese Buchungen können Kauf- und Verkaufstransaktionen von Wertpapieren (Aktien usw.) für ein Wertpapierkonto oder Einlagen und Entnahmen von Geld für ein Depotkonto umfassen. Jedes Konto hat eine Standardwährung zugeordnet. Im Rahmen des Installationsprozesses hast du bereits mindestens ein Wertpapierkonto und ein Depotkonto erstellt.

Portfolio Performance (PP) hat zwei Hauptkontotypen: [Depot](./deposit-account.md)- und [Wertpapier](./security-account.md)konten. Sie werden im [Leitfaden für den Einstieg](https://forum.portfolio-performance.info/t/guide-on-getting-started/5390) von Thomas (Mitwirkender) recht gut beschrieben; du musst ziemlich weit nach unten scrollen. Weitere verwandte Begriffe sind Referenzkonto, Gegenkonto und Depotkonto.

Abbildung: Beispiel für ein Depotkonto. {class="pp-figure"}

![](images/sb-accounts-deposit-accounts.png)

Abbildung: Beispiel für ein Wertpapierkonto. {class = "pp-figure"}

![](images/sb-accounts-securities-accounts-transactions.png)

## Verwandte Begriffe

### Referenzkonto

Ein Wertpapierkonto ist immer mit einem Depotkonto verknüpft. Dies ist das Depotkonto, das (falls kein anderes explizit zugewiesen wird) für jede Kauf- oder Verkaufbuchung auf diesem Wertpapierkonto verwendet wird. Dieses Depotkonto wird als Referenzkonto bezeichnet. In Abbildung 2 hat das Wertpapierkonto `Broker-1` ein Referenz- (Depot-)konto namens `Broker-1 (EUR)`.

Das Referenzkonto eines Wertpapierkontos muss bei der Erstellung dieses Kontos festgelegt werden (siehe Abbildung 2 von [Portfolio erstellen](../../../getting-started/create-portfolio.md)). Du kannst das Referenzkonto jederzeit ändern, indem du in der linken Seitenleiste `Konten > Wertpapierkonten` auswählst. Doppelklicke auf die Währung des betreffenden Referenzkontos und wähle eine neue aus dem Dropdown-Menü (siehe Abbildung 2; zweite Spalte).

### Gegenkonto

Das Gegenkonto ist ein wesentlicher Bestandteil bei der Abwicklung von Wertpapierbuchungen. Es fungiert als Gegenpart zum Wertpapierkonto. Mit anderen Worten: Für jede Buchung, die im Wertpapierkonto erfolgt, wird ein gleicher und gegensätzlicher Eintrag im Gegenkonto erfasst.

Wenn du Aktionen wie den Kauf oder Verkauf von Wertpapieren in deinem Wertpapierkonto durchführst, werden diese Buchungen durch entsprechende Einträge im Gegenkonto ausgeglichen. Zum Beispiel werden beim Kauf von Wertpapieren die gekauften Wertpapiere dem Wertpapierkonto hinzugefügt, und ein entsprechender Betrag wird vom Gegenkonto abgezogen. Dies stellt sicher, dass der Gesamtsaldo deiner Konten null oder ausgeglichen bleibt.

Allerdings ist auch der Begriff „Gegenkonto" ein relativer Konzept. Vergleiche die unteren Bereiche in Abbildung 1 und 2. Für ein `Depotkonto` (Abbildung 1) bezieht es sich auf ein `Wertpapierkonto` und umgekehrt.
