---
title: Gratisaktien und Mitarbeiteraktien buchen
description: Gratisaktien vom Broker oder von einem Unternehmen, Mitarbeiteraktien (RSU) und Aktien mit Rabatt buchen.
---

Manchmal erhältst du Aktien, ohne dafür zu bezahlen, oder zu einem reduzierten Preis. In Portfolio Performance (PP) darfst du solche Aktien nicht mit einem Wert von 0 oder 0,01 EUR buchen. Eine Aktie, die „aus dem Nichts“ kommt, führt zu einer unendlichen oder absurd hohen Performance. Deshalb nimmt PP Käufe und Einlieferungen mit dem Betrag 0 nicht an. Die Regel lautet also: **Buche die Aktien mit ihrem Marktwert** an dem Tag, an dem du sie erhältst.

Wie du sie buchst, hängt davon ab, warum du die Aktien erhalten hast:

| Warum hast du die Aktien erhalten? | Buchung |
|---|---|
| Prämie von deinem Broker, zum Beispiel für die Depoteröffnung | Zinsen und Kauf |
| Gratisaktien, die ein Unternehmen an alle Aktionäre ausgibt | Dividende und Kauf |
| Vergütung von deinem Arbeitgeber (zum Beispiel RSU) | Einlieferung |
| Kauf mit Rabatt (Mitarbeiteraktienprogramm) | Einlage des Rabatts und Kauf |

## Gratisaktie vom Broker

Du erhältst für die Depoteröffnung eine Aktie mit einem Marktwert von 100 EUR. Die Prämie ist ein Ertrag:

1. Buche [Zinsen](../reference/transaction/interest.md) von 100 EUR. Trage eine Bezeichnung als Notiz ein, zum Beispiel „Gratisaktie für Neukunden“.
2. Buche am selben Tag und mit demselben Konto einen [Kauf](../reference/transaction/buy-sell.md) der Aktie für 100 EUR.

Der Kontostand ändert sich nicht, und die Prämie zählt zur Performance deines Portfolios. Möchtest du das nicht, buche stattdessen eine [Einlieferung](../reference/transaction/delivery.md) zum Marktwert. PP behandelt die Aktie dann wie eine Einlage.

## Gratisaktien von einem Unternehmen

Manche Unternehmen wandeln Rücklagen in Grundkapital um und geben dafür Gratisaktien (Berichtigungsaktien) an alle Aktionäre aus, zum Beispiel eine neue Aktie für je zehn alte. Du besitzt danach mehr Aktien, aber jede ist entsprechend weniger wert.

*Beispiel:* Du hältst 100 Aktien zum Kurs von 11 EUR und erhältst 10 Gratisaktien. Der Kurs fällt danach auf 10 EUR, dein Bestand ist also weiterhin 1.100 EUR wert.

1. Buche eine [Dividende](../reference/transaction/dividend.md) von 100 EUR, also den Marktwert der 10 neuen Aktien. Trage eine Bezeichnung als Notiz ein, zum Beispiel „Gratisaktien“.
2. Buche am selben Tag und mit demselben Konto einen [Kauf](../reference/transaction/buy-sell.md) von 10 Stück für 100 EUR.

Der Kontostand ändert sich nicht, und die Performance beträgt wie erwartet 0 %. Der Betrag erscheint in den Auswertungen der Dividenden, obwohl keine Dividende in Geld gezahlt wurde.

Buche in diesem Fall keine Einlieferung. PP würde die neuen Aktien als zusätzliches Kapital behandeln und den niedrigeren Kurs als Verlust. Im Beispiel ergäbe das eine Performance von -8,3 %, obwohl sich der Wert deines Bestands nicht geändert hat.

Konntest du zwischen Geld und Aktien wählen, handelt es sich um eine [Wahldividende](handling-choice-dividend.md).

## Mitarbeiteraktien (RSU)

Bei Restricted Stock Units (RSU) sagt dir dein Arbeitgeber Aktien zu, die dir nach einer Wartezeit gehören (Vesting). Buche sie erst, wenn sie dir tatsächlich gehören. Oft wird ein Teil der Aktien sofort verkauft, um die Lohnsteuer zu bezahlen (Sell to cover).

*Beispiel:* Du erhältst 100 Aktien mit einem Marktwert von je 10 EUR. Davon werden 40 Aktien für 400 EUR verkauft, um die Steuer zu bezahlen.

1. Buche eine [Einlieferung](../reference/transaction/delivery.md) von 100 Stück mit einem Wert von 1.000 EUR. Die Aktien wurden dir gewährt und nicht von dir gekauft, vom Konto geht also kein Geld ab.
2. Buche einen [Verkauf](../reference/transaction/buy-sell.md) von 40 Stück für 400 EUR.
3. Buche für die Steuer eine [Entnahme](../reference/transaction/deposit-withdrawal.md) von 400 EUR, mit einer Notiz wie „Einbehaltene Lohnsteuer“.

Verwende im dritten Schritt nicht den Buchungstyp `Steuern`. Die Steuer fällt auf deine Vergütung an, nicht auf deine Geldanlage. Als Steuern gebucht würde sie die Performance deines Portfolios verringern.

Erhältst du nur die übrigen Aktien und steht kein Verkauf auf der Abrechnung, genügt eine Einlieferung dieser Aktien zum Marktwert.

## Aktien mit Rabatt

*Beispiel:* Du kaufst über ein Mitarbeiteraktienprogramm eine Aktie mit einem Marktwert von 100 EUR für 80 EUR.

1. Buche für den Rabatt eine [Einlage](../reference/transaction/deposit-withdrawal.md) von 20 EUR.
2. Buche einen Kauf für 100 EUR.

Der Kontostand sinkt um die 80 EUR, die du tatsächlich bezahlt hast. Buchst du stattdessen einen Kauf für 80 EUR, erscheint der Rabatt am ersten Tag als Kursgewinn von 25 %. Die Kennzahlen zeigen dann nicht mehr, wie gut sich die Aktie selbst entwickelt hat.

!!! note "Hinweis"
    Diese Seite beschreibt, wie du die Aktien in PP buchst. Sie sagt nichts darüber, wie sie versteuert werden. Der Einstandswert in PP kann von dem Wert abweichen, den deine Bank oder das Finanzamt verwendet.
