---
title: Nachkommastellen und Rundung
description: Warum sehr kleine Beträge in Portfolio Performance null werden und wie du sie buchst.
---

Portfolio Performance speichert jeden Geldbetrag mit zwei Nachkommastellen, in jeder Währung. Der kleinste Betrag ist also 0,01, zum Beispiel ein Cent. Alles Genauere wird auf den nächsten Cent gerundet. Ein Betrag unter einem halben Cent wird dadurch zu 0,00.

Stückzahlen und Kurse sind genauer:

| Wert | Nachkommastellen | Kleinster Wert |
|---|---|---|
| Betrag, Gebühr, Steuer, Kontostand | 2 | 0,01 |
| Stückzahl | 8 | 0,00000001 |
| Kurs | 8 | 0,00000001 |

Diese Genauigkeit kannst du nicht ändern. Die Optionen unter `Hilfe > Einstellungen > Darstellung > Formatierung` legen nur fest, wie viele Stellen bei Anteilen und berechneten Kursen angezeigt werden.

## Wann ein Betrag null wird

Eine winzige Stückzahl kann Portfolio Performance genau speichern, ihren Wert aber nicht:

| Rechnung | Genaues Ergebnis | Gespeicherter Betrag |
|---|---|---|
| 0,0000042 LTC zu 218 EUR | 0,0009156 EUR | 0,00 EUR |
| 0,01 USD zum Wechselkurs 0,92 | 0,0092 EUR | 0,01 EUR |
| 1,00 JPY zum Wechselkurs 0,0058 | 0,0058 EUR | 0,01 EUR |
| 0,50 JPY zum Wechselkurs 0,0058 | 0,0029 EUR | 0,00 EUR |

Die letzte Zeile zeigt: Nicht jeder Betrag einer Währung hat eine Entsprechung in einer anderen. 0,50 JPY sind ein gültiger Betrag, aber weniger als einen halben Cent wert. In Euro werden sie deshalb null.

Jeder Betrag wird einzeln gerundet. Hundert Buchungen zu je 0,004 EUR ergeben zusammen 0,00 EUR und nicht 0,40 EUR.

## Sehr kleine Beträge buchen

Die meisten Buchungen brauchen einen Betrag von mindestens 0,01. Sonst meldet das Programm eine fehlende Eingabe, zum Beispiel `Eingabe fehlt für Feld "Zwischensumme"`. Die Ausnahme ist die `Auslieferung`: Ihr Wert darf null sein.

- **Coins oder Anteile verlassen dein Depot**, zum Beispiel als Netzwerkgebühr bei einer Krypto-Übertragung: Buche eine [Auslieferung](../reference/transaction/delivery.md) mit der genauen Stückzahl. Der Bestand stimmt dann, der Wert ist 0,00.
- **Du verkaufst für weniger als einen halben Cent**: Buche ebenfalls eine `Auslieferung`. Ein Verkauf mit dem Wert null ist nicht möglich.
- **Du erhältst oder kaufst viele winzige Positionen**, zum Beispiel tägliche Rewards: Fasse sie zu einer Buchung zusammen, etwa einer pro Monat, damit die Summe mindestens einen Cent erreicht.
- **Eine Gebühr hat mehr als zwei Nachkommastellen**: Runde sie selbst auf den Cent, aus 0,0263 EUR werden 0,03 EUR. Gibst du mehr Stellen ein, werden sie abgeschnitten und nicht gerundet. Liegt die Gebühr unter einem halben Cent, lass das Feld auf 0,00.

!!! note "Hinweis"
    Rechnet dein Broker oder deine Börse mit mehr als zwei Nachkommastellen, kann der Kontostand in Portfolio Performance mit der Zeit um einige Cent vom Auszug abweichen. Die Differenz kannst du mit einer kleinen [Einlage oder Entnahme](../reference/transaction/deposit-withdrawal.md) ausgleichen.
