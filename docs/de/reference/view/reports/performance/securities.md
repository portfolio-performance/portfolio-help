---
title: Wertpapiere
---

Während das Menü Berichte > Performance dir die wichtigsten Performance-Kennzahlen auf Portfolioebene wie IRR und TTWROR zeigt, bietet das Menü Berichte > Performance > Wertpapiere viel mehr Detail auf Wertpapierebene. Allerdings ist es wichtig, den Unterschied zu verstehen; insbesondere in Bezug auf Cashflows (siehe Abschnitt zur Performance).

Abbildung: Übersicht Performance > Berichte > Wertpapiere (<a href="https://raw.githubusercontent.com/portfolio-performance/portfolio-help/c66b7b82c0db5e57279a2bfde6ff2d3f5ddb1bf6/docs/en/assets/demo.xml" download="demo.xml">Beispiel-XML-Datei herunterladen</a>). {class=pp-figure}

![](./images/securities-overview.svg)

## Hauptbereich
Das Menü Berichte > Performance > Wertpapiere enthält einen Hauptbereich (oben) und einen Informationsbereich (unten) des aus dem Hauptbereich ausgewählten Wertpapiers. Die Performance-Berechnung ist immer vom gewählten Berichtszeitraum abhängig, der über das Dropdown oben rechts eingestellt werden kann. 

Die erste Filtergruppe (oben rechts) ermöglicht es dir, die Wertpapierliste auf `Anteile` &ne; `0` oder `Anteile = 0` einzugrenzen. Der letztere Filter zeigt nur die Anteile an, die vollständig verkauft wurden, wobei die Anzahl der gekauften Anteile auf null gesunken ist. Ohne einen dieser Filter werden alle Anteile, unabhängig von der Menge, angezeigt. Die zweite Filtergruppe ist ebenfalls im [Performance > Berechnung-Menü](calculation.md#hauptbereich) detailliert beschrieben und ermöglicht die Auswahl entweder des gesamten Portfolios oder bestimmter einzelner Konten.

Die obere und/oder untere Summenzeile zeigt die Summe von Spalten wie Kaufwert, Marktwert, gezahlte Dividenden und andere, einschließlich Gebühren (siehe unten, um diese Spalte hinzuzufügen), aber nur für die gefilterten Wertpapiere. Über das **Einstellungen**-Symbol :gear: kannst du wählen, ob die Summe oben, unten, both oder gar nicht angezeigt wird.

Die `Als CSV-Datei exportieren`-Option speichert die aktuelle Tabelle, einschließlich nur der sichtbaren Spalten, als CSV-Datei.

Das Symbol `Spalten anzeigen oder ausblenden` bietet Zugriff auf die gesamte (lange) Liste der verfügbaren Felder, die angezeigt werden können.

### Sichtbare Spalten
- Anteile: die Anzahl der Anteile im Wertpapierkonto zum Bewertungszeitpunkt; das ist das Enddatum des Berichtszeitraums; z. B. 12. Juni 2023 in Abbildung 1.
- Name: der Name des Wertpapiers.
- Kaufwert: Das kleine Symbol vor dem Überschriftsnamen zeigt an, dass dieses Konzept vom gängigeren `Kaufpreis` abweicht. Wenn du mit der Maus über den Spaltenkopf hoverst, erscheint ein kleines Popup, das die Bedeutung des Konzepts erklärt. Der Kaufwert der verfügbaren Anteile (zum Bewertungszeitpunkt) wird nach der FIFO-Methode (First-in/First-Out) berechnet und enthält Transaktionsgebühren und Steuern.
    Für `share-2` in Abbildung 1 ist diese Berechnung relativ einfach. Am 30. September 2022 wurden acht Anteile zu einem Kurs von 16 EUR/Anteil gekauft, insgesamt 67 EUR, einschließlich 3 EUR Transaktionsgebühren und Steuern.

    Wenn du über den Kaufwert von `share-1` hoverst, wird eine Transaktionshistorie angezeigt (siehe Abbildung 2), die komplexer ist. Am 15. Januar 2021 wurden zehn Anteile für 155 EUR (einschließlich Gebühren und Steuern) gekauft. Von diesen 10 Anteilen bleiben 5 nach dem Verkauf am 12. April 2023, bewertet mit 77,50 EUR (die Hälfte der ursprünglichen 155 EUR). Ein zweiter Kauf von 5 Anteilen wurde am 14. Januar 2022 für 84 EUR getätigt, was den gesamten Kaufwert zum Bewertungszeitpunkt auf 161,50 EUR bringt.

    Abbildung: Kaufwert. {class=pp-figure}

    ![](./images/securities-popup-purchase-value.png)

- Kaufpreis: Wie beim Kaufwert ist dies der berechnete Kaufpreis, der mehrere Käufe und Verkäufe berücksichtigt. Zum Beispiel wurden die fünf verbleibenden Anteile von `share-1` aus dem ersten Kauf zu 15 EUR ohne Gebühren und Steuern bewertet. Der zweite Kauf von 5 Anteilen wurde zu 16 EUR (ohne Gebühren und Steuern) bewertet. Der *gewichtete* durchschnittliche Kaufpreis ist [(5 x 15) + (5 x 16)]/10 = 15,50 EUR.
- Kurs am Ende des Berichtszeitraums (Bewertungszeitpunkt).
- &delta; %: Repräsentiert die Änderung des Kurses im Vergleich zum vorherigen Tag, berechnet von heute aus. Wenn du über den Wert hoverst, werden die genauen Kurspreise für die beiden Tage angezeigt.
- &delta; Betrag: Ähnlich wie oben, aber in absolutem Wert angegeben; z. B. Euro.
- Marktwert: Ist gleich der Anzahl der Anteile x dem Kurspreis zum Bewertungszeitpunkt; z. B. 190,06 EUR = 10 x 19,006 EUR für `share-1`.
- &sum; Div: die Summe der gezahlten Dividenden, einschließlich Gebühren und Steuern.
### Verfügbare Spalten

Zusätzlich zu den oben beschriebenen standardmäßig sichtbaren Spalten können mehrere weitere Felder hinzugefügt werden (siehe Abbildung 3).

Abbildung: Verfügbare Felder Wertpapiere. {class=align-right style="width:30%"}

![](./images/securities-available-columns.png)

- Kaufwert (gleitender Durchschnitt): Standardmäßig verwendet Portfolio Performance die FIFO-Methode, um den Aktienbestand zu bewerten. Nach dieser Methode wird bei einem Verkauf die zuerst gekaufte Aktie auch zuerst verkauft, wobei die neueren Käufe als verbleibender Bestand übrig bleiben. In einem steigenden Markt bedeutet dies, dass die teuersten Anteile übrig bleiben und die Performance günstiger erscheint, insbesondere im Vergleich zur LIFO-Methode.

    Bei der gleitenden Durchschnittsmethode werden keine Annahmen darüber gemacht, welche Wertpapiere bei einem Verkauf verwendet werden. Es könnte die zuerst gekaufte, die letzte oder irgendeine zufällig ausgewählte Aktie sein. Der gewichtete Durchschnittspreis der Aktien wird berechnet. Wenn neue Aktien gekauft werden, bewegt sich dieser gewichtete Durchschnitt towards den Preis der neu gekauften Aktien.

    Bei einem einzigen Kauf, wie bei `share-2`, gibt es keinen Unterschied zwischen den beiden Methoden. Der `Kaufwert` (Standard-Spalte) und `Kaufwert (gleitender Durchschnitt)` sind gleich: 67 EUR. Der Unterschied wird jedoch zum Zeitpunkt der Verkäufe bei einem Mehrfachkauf wie `share-1` deutlich. Die Standard-FIFO-Berechnung ergibt 177,50 EUR (siehe oben für Berechnungsdetails). Die (einfache) gleitende Durchschnittsmethode wird wie folgt berechnet: zunächst 10 Anteile zu 15,5 EUR/Anteil (einschließlich Gebühren und Steuern) und später 5 Anteile zu 20 EUR/Anteil, was [(10 x 15,5) + (5 x 20)] / (10 + 5) = 17 EUR/Anteil ergibt. Die verbleibenden 10 Anteile nach dem Verkauf werden mit 170 EUR bewertet.

- Kaufpreis (gleitender Durchschnitt): Der Preis enthält *nicht* Gebühren und Steuern. Die Berechnung wird: [(10 x 15) + (5 x 19,20)] / (10 + 5) = 16,40 EUR/Anteil. 
- Gebühren & Steuern: Dies ist der Gesamtbetrag der gezahlten Gebühren und Steuern.
- ISIN, Symbol, WKN, Notiz: siehe [Referenz > Datei > Neue Stammdaten](../../../file/new.md#stammdaten-des-wertpapiers). 

- Dividenden: Standardmäßig wird die Summe der Dividenden angezeigt.
    - Div %: Auch Dividendenrendite genannt = Summe der Dividendenzahlungen / Kaufwert basierend auf FIFO. Für `share-1`: 30 / 177,50 = 16,90%.
    - Div % (gleitender Durchschnitt): wie oben, aber basierend auf der gleitenden Durchschnittsmethode (siehe oben). Für `share-1`: 30 /170 = 17,65%.
    - Div%/Jahr: Auch Dividendenrendite pro Jahr genannt = Dividendenzahlung / Aktienkurs zum Zeitpunkt der Dividendenzahlung (Durchschnitt pro Jahr). Der Kurspreis von share-1 am Dividendenzahlungsdatum (2022-12-15) war 18,898 EUR/Anteil. Die Div%/Jahr = 30/
    - Anzahl der Dividendenzahlungen: Gesamtzahl der Dividendenzahlungen im Berichtszeitraum.
    - Datum der letzten Dividendenzahlung: Datum der letzten Dividendenzahlung im Berichtszeitraum.
    - Periodizität: Die Periodizität wird geschätzt, basierend auf den Zahlungen während des Berichtszeitraums. `share-2` hat keine Dividendenzahlungen; der Wert ist also `keine`. Und, da es nur 1 Dividendenzahlung für `share-1` gibt, ist sie vorerst `unbekannt`. Wenn es mehrere Zahlungen gibt, kann die Periodizität `jährlich`, `halbjährlich`, `quartalsweise` oder `monatlich` sein.
- Performance: Standardmäßig werden TTWROR (kumuliert), IRR und Absolute Performance % angezeigt.
    - TTWROR (annualisiert): siehe Abschnitt zur Performance-Berechnung.
    - Kapitalgewinne (FIFO, aktuelle Bestände): Für die Wertpapiere im Portfolio am Ende des Berichtszeitraums (aktuelle Bestände) = Marktwert - Kaufwert (FIFO). Für `share-1`: 190,06 - 177,50 = 12,56 EUR. 
    - Kapitalgewinne % (FIFO, aktuelle Bestände): Wie oben, aber als Prozentsatz: (Marktwert - Kaufwert (FIFO))/ Kaufwert (FIFO). 
    - Kapitalgewinne (gleitender Durchschnitt, aktuelle Bestände): Wie oben, aber der gleitende Durchschnitt-Kaufwert wird verwendet. Für `share-1`: 190,06 - 170 = 20,06
    - Kapitalgewinne % (gleitender Durchschnitt, aktuelle Bestände): Wie oben, aber als Prozentsatz: (Marktwert - Kaufwert (gleitender Durchschnitt))/ Kaufwert (gleitender Durchschnitt).
    - Absolute Performance %: Die absolute Performance (siehe oben), aber als Prozentsatz ausgedrückt.

- Kapitalgewinne: Für eine detailliertere Erklärung von `Kapitalgewinne`; siehe Abschnitt [Berichte > Performance > Berechnung](calculation.md#).

    - Realisierte Gewinne: Wenn du über den Wert hoverst, erscheint ein Popup mit weiteren Informationen. Zum Beispiel ist der realisierte Gewinn von `share-1` 37 EUR. Die fünf Anteile wurden für den Bruttowert von 112 EUR verkauft; während der Kaufwert (ohne Gebühren und Steuern) 75 EUR betrug. Der realisierte Gewinn beträgt somit 37 EUR.

        Abbildung: Realisierte Gewinne für share-1. {class=pp-figure}

        ![](./images/securities-popup-realized-gains.png)

    - Währungsgewinne / Realisierte Gewinne: Wenn ein Wertpapier in einer Fremdwährung verkauft wird, können Währungsgewinne entstehen. Zum Beispiel war eine Investition von 100 USD am 2022-04-01 90,48 EUR wert; aufgrund des USD/EUR = 0,9048 Wechselkurses. Der Verkauf dieser Investition am 2024-04-26 würde 93,34 EUR realisieren; nur weil der Wechselkurs auf USD/EUR = 0,9334 gestiegen ist. Ohne jede Änderung des Kurspreises hätte diese Investition einen Währungsgewinn von 2,86 EUR.
    - Unrealisierte Gewinne: Die unrealisierten Gewinne stammen aus Wertpapieren, die noch nicht verkauft wurden. `share-2` wurde seit dem ersten Kauf nicht verändert. Die realisierten Gewinne sind also null EUR. Das Anteil wurde im September 2022 für 64 EUR (ohne Steuern und Gebühren) gekauft. Am Ende des Berichtszeitraums (12. Juni 2023) beträgt der Marktwert 11,76 EUR. Die unrealisierten Gewinne sind 47,76 EUR.
    - Währungsgewinne / Unrealisierte Gewinne: wie oben, aber für unrealisierte Gewinne.

- Risikoindikatoren (siehe [Ansicht > Berichte > Performance](../performance/index.md) für weitere Informationen zu diesen Konzepten):

    - Maximaler Drawdown (MDD): Ein Maß für den maximalen Verlust, den eine Investition während des Berichtszeitraums erfahren hat; Spitzenwert - niedrigster Wert des Wertpapiers. Für share-1 ist dies 28,98%: 339 EUR am 2023-04-11, 147 EUR am 2021-01-30 -- siehe Artikel auf [Investopedia](https://www.investopedia.com/terms/m/maximum-drawdown-mdd.asp)
    Wenn eine Investition nie einen Cent verloren hat, wäre der maximale Drawdown null. Der schlimmstmögliche maximale Drawdown wäre -100%, was bedeutet, dass die Investition vollständig wertlos ist.
    - Maximale Drawdown-Dauer: die schlechteste (die maximale/längste) Zeitspanne, die eine Investition zwischen Spitzen (Hochpunkten) gesehen hat
    - Volatilität: Volatilität in der Portfolio-Performance bezieht sich auf das Maß der Variabilität der Renditen eines Portfolios über die Zeit.
    - Semideviation: Die Semideviation (oder Downside-Volatilität) berücksichtigt ausschließlich die negativen Schwankungen einer Investition.


Die einzigen Cashflows, die aus Portfolio-Sicht relevant sind, sind die Ein-/Auszahlungs-Transaktionen auf einem Depotkonto ODER der Geldwert der Ein-/Auslieferungen von Wertpapieren in ein Depotkonto. Nur Geld aus diesen Transaktionen fließt in das Portfolio hinein oder hinaus.

Aus der Sicht eines Wertpapiers (Kontos) wird die Performance eines Wertpapiers durch den Wert (Preis) von Kauf- oder Verkaufs-Transaktionen oder den entsprechenden Ein- oder Auslieferungen beeinflusst. Die Zahlung einer Dividende wird als Geldzufluss in das Wertpapier betrachtet (was die Performance erhöht), ebenso wie Gebührenrückerstattungen. Das Bezahlen von Gebühren für Wertpapiertransaktionen hingegen verringert die Performance und reduziert den Geldfluss als Ergebnis der Kauf-/Verkaufs- oder Ein-/Auslieferungs-Transaktion.

Steuern sind eine Ausnahme. In Portfolio Performance werden sie aus der Wertpapier-Perspektive als performance-neutral betrachtet.
- TTWROR und IRR: siehe Abschnitt zur Performance-Berechnung unten.
- Absolute Performance: Absolute Performance = Marktwert + Verkäufe/Auslieferungen + Dividenden - Steuern - Gebühren - Anfangsbewertung - Käufe/Einlieferungen. Die absolute Performance ist immer auf den Berichtszeitraum beschränkt, z. B. ist der Kaufwert die Bewertung zu Beginn des Berichtszeitraums. Die absolute Performance unterscheidet sich von den Kapitalgewinnen (aktuelle Bestände) dadurch, dass Dividenden, Steuern und Kapitalgewinne verkaufter Wertpapiere einbezogen werden.