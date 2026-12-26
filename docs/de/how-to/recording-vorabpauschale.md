---
title: Vorabpauschale buchen
description: Die jährliche Steuer auf Fonds in Deutschland buchen, auch wenn dafür Fondsanteile verkauft werden.
---

!!! note "Nur in Deutschland wichtig"
    Die Vorabpauschale gibt es nur im deutschen Steuerrecht. Diese Seite ist für dich nur wichtig, wenn du in Deutschland steuerpflichtig bist und Fonds oder ETFs hältst.

Die Vorabpauschale ist ein fiktiver Ertrag, auf den Anleger in Deutschland jedes Jahr Steuern zahlen, vor allem bei thesaurierenden Fonds. Sie gilt am ersten Werktag des folgenden Jahres als zugeflossen ([§ 18 Investmentsteuergesetz](https://www.gesetze-im-internet.de/invstg_2018/__18.html)). Die Bank zieht die Steuer meist im Januar ein.

Für Portfolio Performance (PP) zählt nur die **Steuer**, die tatsächlich einbehalten wird. Die Vorabpauschale selbst bekommst du nicht ausgezahlt, deshalb buchst du sie nicht, weder als Dividende noch auf andere Weise. Ist die Steuer vollständig durch deinen Freistellungsauftrag oder eine Verlustverrechnung abgedeckt, ist nichts zu buchen.

## Die Steuer wird vom Konto abgebucht

Buche [Steuern](../reference/transaction/fees-taxes.md) über das Menü `Buchung > Steuern`. Wähle den Fonds als Wertpapier, das Konto und das Datum der Abbuchung aus. Trage die Summe aus Kapitalertragsteuer, Solidaritätszuschlag und gegebenenfalls Kirchensteuer ein.

Die Steuer verringert die Performance des Portfolios, aber nicht die Performance des Fonds selbst. Den Grund findest du unter [Dividende > Auswirkung auf die Performance](../reference/transaction/dividend.md#auswirkung-auf-die-performance).

Importierst du den PDF-Beleg deiner Bank, legt PP diese Buchung bei vielen Banken automatisch an.

## Die Bank verkauft Fondsanteile für die Steuer

Manche Banken verkaufen eine kleine Menge Fondsanteile, statt ein Konto zu belasten. Das kannst du mit einer einzigen Buchung erfassen, einer [Auslieferung](../reference/transaction/delivery.md).

*Beispiel:* Du hältst 10 Anteile zum Kurs von 100 EUR. Die Bank verkauft 0,05 Anteile für 5 EUR, um eine Steuer von 5 EUR zu bezahlen.

1. Öffne `Buchung > Auslieferung` und wähle den Fonds aus.
2. Trage 0,05 Stück und einen Kurs von 100 EUR ein. Der Bruttowert beträgt 5 EUR.
3. Trage 5 EUR als Steuern ein. Der Gesamtbetrag ist 0 EUR.

Dein Bestand stimmt jetzt mit 9,95 Anteilen, die Steuer ist dem Fonds zugeordnet, und das Konto bleibt unberührt. Verwende hier keinen Verkauf, denn PP nimmt keinen Verkauf mit dem Gesamtbetrag 0 an. Genauso buchst du [Verwaltungsgebühren](fees-on-shares.md), die durch den Verkauf von Anteilen bezahlt werden.

## Wenn du den Fonds verkaufst

Beim Verkauf des Fonds berücksichtigt die Bank die bereits versteuerte Vorabpauschale, dadurch fällt dann weniger Steuer an. PP berechnet das nicht. Buche die Steuer so, wie sie auf der Abrechnung deiner Bank steht.

!!! note "Hinweis"
    Diese Seite beschreibt, wie du die Steuer in PP buchst. Sie ist keine Steuerberatung.
