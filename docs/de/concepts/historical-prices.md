---
title: Historische Kurse
---
Zur Berechnung der Wertentwicklung kann Portfolio Performance zwei Arten von historischen Kursen benötigen: historische Wertpapierkurse und, im Falle von ausländischen Investments, historische Wechselkurse.

Die historischen Wechselkurse findest Du unter dem Menüpunkt `Ansicht > Allgemeine Daten > Währungen` (siehe Abbildung 1). Diese Wechselkurse stammen von der [Europäischen Zentralbank](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) (EZB) und reichen bis zum Jahr 1999 zurück, als der EUR auf den Finanzmärkten eingeführt wurde. Es handelt sich dabei um Referenzkurse, die wahrscheinlich leicht von den tatsächlichen Transaktionskursen abweichen, die Dein Broker oder Deine Bank verwendet.

Abbildung: Wechselkurse. {class=pp-figure}

![](../reference/view/general-data/images/currencies.png)


Wertpapiere werden an Börsen wie NASDAQ oder XETRA gehandelt, wo sich Käufer und Verkäufer auf einen Preis einigen. Historische Kurse sind die Kurse von Wertpapieren zu verschiedenen Zeitpunkten. Der `Schlusskurs` ist der letzte Kurs des Wertpapiers am Ende des Handelstages. Weitere Kursarten sind der `Eröffnungskurs`, der erste Kurs des Wertpapiers zu Beginn des Handelstages, der `Low`- und `High`-Kurs, die den niedrigsten und höchsten Kurs des Wertpapiers während des Handelstages darstellen. Der `Aktuell`-Kurs ist der neueste Kurs des Wertpapiers, der von der Börse verfügbar ist. Der aktuellste Kurs kann sich vom Schlusskurs unterscheiden.

Abbildung: Historische Kurse auf Yahoo Finance. {class=pp-figure}

![](../how-to/downloading-historical-prices/images/yahoo-finance-webpage-aapl.png)


!!! Hinweis
    Portfolio Performance verwendet den `Schlusskurs` in seinen Wertentwicklungsberechnungen. Wenn ein aktueller Kurs verfügbar ist, wird dieser in den Schlusskurs integriert. Bei Bitcoins ist die Situation komplexer, da sie rund um die Uhr gehandelt werden. Portfolio Performance verwendet Mitternacht (auf dem System des Benutzers), um den Schlusskurs festzulegen. Daher können die historischen Kurse eines Bitcoins zwischen Benutzern variieren.

Manchmal werden die historischen Kurse angepasst, um bestimmte Ereignisse zu berücksichtigen, die den Wert des Wertpapiers beeinflussen, wie Aktiensplits, Dividenden oder Fusionen. Diese werden als `bereinigte Kurse` (Adjusted Close) bezeichnet. Sie sind nützlich für den langfristigen Vergleich der Wertentwicklung eines Wertpapiers, da sie die Änderungen in der Anzahl der Aktien oder der an die Aktionäre gezahlten Beträge berücksichtigen. 

Es mangelt nicht an Finanzdiensten, die historische Kurse veröffentlichen. Allerdings sind die meisten davon eher teuer. Viele bieten auch ein sogenanntes kostenloses Konto an, aber wie das Sprichwort sagt: *Wenn es kostenlos ist, bist Du das Produkt*. *Gute* (genaue, aktuelle), aber *kostenlose* Datenquellen für alle historischen Kurse zu finden, kann schwierig sein. Portfolio Performance schlägt unter anderem *Alpha Vantage*, *Finnhub* und *Quandl* vor, die einst hervorragende Lösungen waren, aber seitdem ihr Angebot geändert haben und als kostenlose Dienste nicht mehr so nützlich sind. Ihre Nutzungsbedingungen und vor allem ihre langfristige Verpflichtung sind oft unzureichend. In der Praxis können derzeit nur Portfolio Report und Yahoo Finance empfohlen werden (Yahoo Finance hat den CSV-Download seit Ende 2024 hinter eine Bezahlschranke gestellt). Siehe jedoch den [How-to-Bereich](../how-to/downloading-historical-prices/index.md) für Tipps und Tricks.

Börsen müssen die historischen Kurse der Wertpapiere, die sie handeln, veröffentlichen. Mehrere Finanzdienste wie Yahoo Finance, Alpha Vantage und andere bieten über ihre Websites historische Kurse für verschiedene Wertpapiere und Börsenmärkte an.

Es gibt zwei primäre Methoden, um Finanzdaten aus dem Web zu beziehen: das Herunterladen einer CSV-Datei oder die Nutzung einer API (Application Programming Interface), um die Daten zu beziehen.

Beide Methoden beginnen mit einer Anfrage an den Finanzdienst oder die Website. Eine Anfrage ist eine Nachricht, die die Informationen und Parameter enthält, die für den Zugriff auf den historischen Kurs-Feed benötigt werden. Eine Anfrage wird vom Client, also dem Gerät oder der Anwendung des Benutzers, an den Server gesendet, also den Finanzdienst oder die Website. Der Server verarbeitet die Anfrage und sendet eine Antwort zurück. Die Antwort kann eine CSV-Datei oder ein strukturierter Text (JSON oder XML) sein.

In beiden Fällen muss Portfolio Performance seine internen Felder, wie Datum und Wert des Kurses, mit den Daten in der Antwort abgleichen. Bei Erfolg kann Portfolio Performance diese Felder dann in seiner Wertentwicklungsberechnung verwenden.

!!! Hinweis
    Theoretisch könnte man Webseiten scrapen, die Tabellen mit historischen Kursen enthalten (siehe beispielsweise Abbildung 2). Portfolio Performance unterstützt diese Methode; siehe [HTML-Tabelle importieren](../reference/view/securities/all-securities.md#import-html-table). In der Praxis nutzen die meisten Dienstleister heutzutage JavaScript oder eine andere Technologie, die diesen Scraping-Prozess behindert.
