---
title: Zinsen und Zinsbelastung
---

Zinsen sind die Vergütung, die du für die Verleihung von Geld erhältst, zum Beispiel durch die Einzahlung von Geld auf ein Einlagekonto. Sie entsprechen einer traditionellen Bankvereinbarung, bei der du monatliche oder jährliche Zinsen auf die im Konto gehaltenen Gelder verdienen kannst. Die Transaktion wird durch die Gutschrift der Bank ausgelöst. Von der Zinszahlung können Steuern einbehalten werden. Umgekehrt ist eine Zinsbelastung eine Gebühr, die für die Aufnahme von Krediten anfällt. Wenn dein (physisches) Einlagekonto negativ wird (was eine Kreditaufnahme bedeutet), zahlst du eine Gebühr, was für die Bank eine Belastung darstellt.

Abbildung: Zinsen und Zinsbelastung Transaktion. {class=pp-figure}

![](images/interest-interest-charge.svg)

Das Ergebnis der Zinsen- und Zinsbelastungstransaktion ist eine Erhöhung oder Verringerung des Kontostands des ausgewählten Einlagekontos (siehe Abbildung 2).

Abbildung: Ergebnis der Zinsen- und Zinsbelastungstransaktion auf den Kontostand.{class=pp-figure}

![](images/interest-interest-charge-balance.png)

Es kann auch eine Auswirkung auf die Performance des Portfolios geben. Das Nettoergebnis beider Zins-Transaktionen in Abbildung 1 ist ein Ertrag von 3 EUR. Für einen Berichtszeitraum von 1 Jahr (2024) und basierend auf den Daten aus Abbildung 2 ergibt sich:

- TTWROR: `r = 603 / 600 = 0.50%`
- IRR: `603 = 600 x (1 + IRR)^(305/365) für IRR = 0.60%`

Bitte beachte, dass die 600 EUR Einlage von Portfolio Performance als (performance-neutraler) Geldeingang betrachtet wird, die Zinsen- und Zinsbelastungstransaktionen jedoch nicht. Sie beeinflussen nur den Kontostand des Einlagekontos und damit auch den MVE des Portfolios.

## Bonus, Cashback und andere Gutschriften

Manchmal schreibt dir dein Broker Geld gut, das du nicht selbst eingezahlt hast, zum Beispiel einen Willkommensbonus oder Cashback. Ob das eine Einlage oder Zinsen sind, hängt davon ab, woher das Geld kommt:

| Woher kommt das Geld? | Buchung |
|---|---|
| Von dir selbst oder als Geschenk einer anderen Person | [Einlage](deposit-withdrawal.md) |
| Erstattung einer Gebühr oder Steuer, die du vorher gezahlt hast | [Gebührenerstattung oder Steuerrückerstattung](fees-taxes.md) |
| Bonus, Cashback, Saveback, Empfehlungsprämie oder Entschädigung vom Broker | Zinsen |

Ein Bonus ist kein Zins im eigentlichen Sinn. Zinsen sind in Portfolio Performance aber zurzeit der einzige Buchungstyp, der als Ertrag zählt und kein Wertpapier braucht. Trage die ursprüngliche Bezeichnung, zum Beispiel „Willkommensbonus“, als Notiz ein. So kannst du diese Gutschriften später von echten Zinsen unterscheiden.

*Beispiel:* Du zahlst 1.000 EUR ein und erhältst einen Bonus von 10 EUR.

- Als Einlage gebucht ist der Bonus neues Kapital. Das Portfolio ist 1.010 EUR wert, die Performance beträgt aber 0 %.
- Als Zinsen gebucht ist der Bonus ein Ertrag. Das Portfolio ist ebenfalls 1.010 EUR wert, und die Performance (TTWROR) beträgt 1 %.

Wird vom Bonus Steuer einbehalten, kannst du sie direkt in der Zinsbuchung eintragen. Bei einer Einlage geht das nicht.

!!! note "Hinweis"
    Die Importer behandeln solche Gutschriften noch nicht einheitlich. Manche buchen sie als Einlage, andere als Zinsen. Prüfe nach einem Import den Buchungstyp.
