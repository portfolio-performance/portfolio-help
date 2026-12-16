---
title: Anleihen verwalten
---

Eine Anleihe ist ein Finanzinstrument, das eine Schuldverschreibung darstellt. Wenn eine Einrichtung, wie eine Regierung oder ein Unternehmen, eine Anleihe ausgibt, leiht sie sich Geld von Investoren. Im Gegenzug versprechen sie, den Kapitalbetrag zusammen mit regelmäßigen Zinszahlungen über einen bestimmten Zeitraum zurückzuzahlen [[1](https://www.investopedia.com/articles/bonds/08/bond-market-basics.asp)]. Anleihen werden in Portfolio Performance nicht gut unterstützt, aber mit ein paar einfachen Workarounds, die im [deutschen Forum](https://forum.portfolio-performance.info/t/verbuchung-von-anleihen/1537/43) beschrieben werden, kannst Du sie effektiv verwalten.

## Anlegen der Anleihe als Wertpapier.

Nehmen wir an, Du hast eine Volkswagen-Anleihe gekauft. Du erhältst eine Abrechnung wie in Abbildung 1 gezeigt.

Abbildung: Abrechnung beim Kauf einer Anleihe.{pp-figure}

![](../../images/info-bank-note-bond-vw.svg)



Bevor Du die Kaufbuchung vornehmen kannst, musst Du das [Wertpapier anlegen](../adding-securities.md) im Depot. Die Suche nach der ISIN in Portfolio Performance liefert keine Ergebnisse, und die Suche nach dem Namen liefert die handelbaren Volkswagen-Aktien. Daher musst Du ein leeres Wertpapier anlegen und die Informationen für die Anleihe manuell eingeben. Historische Anleihenkurse sind nicht besonders wichtig, da die Anleihe bei Fälligkeit schließlich zu 100 % zurückgezahlt wird. Allerdings – falls notwendig – können sie [im Tabellenformat heruntergeladen](../../how-to/downloading-historical-prices/table-website.md) werden, zum Beispiel von der [ariva.de-Website](https://www.ariva.de/XS1972547696/kurse/historische-kurse?go=1&boerse_id=1&month=&clean_bezug=1). Wichtig ist, dass Anleihenkurse in historischen Daten üblicherweise als Prozentwerte von 0 bis 100 % angegeben werden und nicht in einer bestimmten Währung wie EUR, wie es bei Aktien üblich ist.

## Buchen des Kaufs

Da historische Kurse als Zahlen von 0 bis 100 dargestellt werden, kannst Du dieses Format auch für den Kaufkurs verwenden. Am Fälligkeitstag wird die Anleihe bei einem Kurs von 100 % einen Wert von 5000 EUR haben. In “Aktien” und “Kursen” ausgedrückt bedeutet das, dass Du den Wert von 50 Aktien × 100 EUR erhalten wirst. Du kaufst das Wertpapier jedoch zu 91,76 % (siehe Abrechnung in Abbildung 1). Der Bruttowert beträgt 50 × 91,76 EUR = 4588 EUR. Gebühren und Steuern können wie gewohnt eingetragen werden.

Die in Abbildung 1 gezeigte Anleihe wird am 1. Oktober 2027 fällig, mit einem jährlichen Zinssatz von 2,25 %, der jedes Jahr am 1. Oktober gezahlt wird. Da Du die Anleihe am 27. Oktober (Valuta) erworben hast, sind bereits 26 Tage aufgelaufene Zinsen angefallen. Bei einem Zinssatz von 2,25 % entspricht das 5000 EUR × 2,25 % × 26/365, also 8,01 EUR. Diese aufgelaufenen Zinsen musst Du am Kauftag an den Verkäufer zahlen, erhältst sie aber bei der ersten Zinszahlung am 1. Oktober 2023 zurück.

Um die aufgelaufenen Zinsen korrekt zu verbuchen, gibt es einige Möglichkeiten (siehe [Diskussion](https://forum.portfolio-performance.info/t/verbuchung-von-anleihen/1537/43) im Forum für einige Varianten).

1. Den Kaufpreis anpassen. Im Beispiel in Abbildung 1 wird der Kaufpreis zu 4596 EUR (=4588 + 8,01). Der Kurs wird zu 91,92 EUR bzw. 91,92 % (=4596/50). Der Nachteil dieser Methode ist, dass die Preisentwicklung und die Performanceberechnung nicht korrekt sind.

    Abbildung: Workaround durch Anpassung des Kurspreises zur Berücksichtigung der aufgelaufenen Zinsen.

    ![](../../images/mnu-transaction-buy-bond-vw-1.png){pp-figure}

2. Um eine genaue Erfassung des Kaufpreises zu erhalten, könntest Du die aufgelaufenen Zinsen als “Steuer” verbuchen (siehe Abbildung 3). Der Kurs ist korrekt und der richtige Betrag wird vom Depotkonto abgezogen. Die “falschen” Steuern können bei der ersten Zinszahlung mit einer “Steuerrückerstattung” korrigiert werden.

    Abbildung: Workaround durch Buchung der aufgelaufenen Zinsen als Steuer.{pp-figure}

    ![](../../images/mnu-transaction-buy-bond-vw-2.png)

3. Der Kauf der Anleihe wird ohne die aufgelaufenen Zinsen verbucht. Um die Stückzinsen zu handhaben, überweist Du den korrekten Betrag (8,01 EUR) von dem mit dem Wertpapier verbundenen Depotkonto auf ein separates Depotkonto. Bei der ersten Zinszahlung wird der aufgelaufene Zinsbetrag dann wieder auf das ursprüngliche Depotkonto des Wertpapiers zurücküberwiesen.

## Buchen der Zinszahlung

Die Option `Transaktion > Zinsen` ist für die Erfassung von Zinszahlungen auf Einlagenkonten gedacht. Zwar könnte sie für die Verbuchung von Anleihezinszahlungen verwendet werden, aber es fehlt die Möglichkeit, das Wertpapier anzugeben, aus dem die Zinsen stammen. Folglich würde das Einlagenkonto alle Zinszahlungen zusammenfassen, ohne die Möglichkeit, eine bestimmte Zinszahlung der Wertentwicklung eines bestimmten Wertpapiers zuzuordnen.

Ein besserer, wenn auch etwas unintuitiver Ansatz besteht darin, die Transaktion als `Transaktion > Dividende` zu erfassen. Dividenden sind an ein bestimmtes Wertpapier gebunden, in diesem Fall eine Anleihe, wodurch sichergestellt wird, dass die Berechnung der Wertentwicklung der Anleihe korrekt bleibt. Je nach gewählter Erfassungsoption für den Kauf (wie bereits erwähnt), können die folgenden drei Transaktionen vorgenommen werden.

1. Die aufgelaufenen Zinsen werden vollständig als Dividende verbucht (siehe Abbildung 4). Die Stückzinsen (für den Verkäufer) zum Kaufzeitpunkt (8,01 EUR) wurden bereits in den erfassten Kaufpreis einbezogen.

    Abbildung: Zinszahlung 2,25 % von 5000 EUR.

    ![](../../images/mnu-transaction-dividend-vw-1.png)

2. Die Zinszahlung (112,50 EUR) wird um den Betrag reduziert, der bereits am Kaufdatum als Steuer verbucht wurde (8,01 EUR). Über eine `Transaktion > Steuerrückerstattung` wird dieser Betrag zurückerstattet.

3. Die Zinszahlung wird um den Betrag reduziert, der auf ein separates Konto überwiesen wurde. Der aufgelaufene Zinsbetrag wird dann auf das ursprüngliche Depotkonto des Wertpapiers zurücküberwiesen.
