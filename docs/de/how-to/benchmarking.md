---
title: Benchmarking deines Portfolios
---
Das Benchmarking der Portfolio-Performance anhand von Finanzindizes ist eine gängige Praxis im Vermögensmanagement. Dabei werden die Renditen deines Portfolios oder einzelner Wertpapiere mit den Renditen eines ausgewählten Benchmark-Index verglichen.

Ein Aktienindex ist ein Maß für ein hypothetisches Portfolio von Anlagepositionen, das einen Teil des Finanzmarktes repräsentiert. Zum Beispiel misst der [Standard & Poor's 500](https://www.spglobal.com/spdji/en/indices/equity/sp-500/#overview)-Index die Performance von 500 großen Unternehmen, die an US-amerikanischen Börsen gelistet sind. Es handelt sich um einen marktkapitalisierungsgewichteten Index, was bedeutet, dass der Einfluss jedes Unternehmens im Index proportional zu seiner Marktkapitalisierung ist. Am 8. März 2024 stand der S&P 500 Index bei 5.123,69 USD.

## Einen Index finden

Eine Liste der wichtigsten Indizes findest du auf verschiedenen Finanzseiten wie [investing.com](https://www.investing.com/indices/major-indices) und [Yahoo Finance](https://finance.yahoo.com/world-indices/). Um einen Index für das Benchmarking deines Portfolios zu nutzen, musst du ihn als Wertpapier hinzufügen.

Für die auf Yahoo Finance gelisteten Indizes, einfach [ein neues Wertpapier hinzufügen](../getting-started/adding-securities.md) und nach dem Ticker-Symbol suchen, z. B. ^GSPC. Wenn du die Daten von investing.com nutzen möchtest, musst du die historischen Kurse herunterladen. Wähle den richtigen Zeitraum und klicke auf den Download-Button, um eine CSV-Datei zu erhalten (dafür ist eine kostenlose Registrierung erforderlich). Erstelle ein neues leeres Instrument. Siehe den Abschnitt [Datei > Import](../reference/file/import/csv-import.md#importieren-einer-csv-datei) und [How-to > Historische Kurse herunterladen](./downloading-historical-prices/csv-file.md#investingcom) für eine detaillierte Erklärung, wie du diese historischen Kurse importierst. Für das Ergänzen zukünftiger täglicher Kurse kannst du die täglich aktualisierte Tabelle des letzten Monats nutzen. Setze die Kursquelle der Historischen Kurse auf `Table on website` und verwende folgende Feed-URL: `https://www.investing.com/indices/us-spx-500-historical-data`. Diese Kursquelle überschreibt keine vorhandenen Kurse, sondern ergänzt neue.

Es gibt zahlreiche Fonds oder ETFs, die einen Index nachbilden. Zum Beispiel bilden sowohl der [Vanguard 500 Index Fund Admiral](https://investor.vanguard.com/investment-products/mutual-funds/profile/vfiax#portfolio-composition) als auch der [iShares Core S&P 500 ETF](https://www.ishares.com/us/products/239726/ishares-core-sp-500-etf) den S&P 500 sehr eng ab. Du könntest also auch einen dieser Fonds als Benchmark verwenden.

Abbildung: Vergleich des S&P 500 Index mit zwei nachbildenden Fonds. {class=pp-figure}

![](images/benchmark-chart.png)

Wie in Abbildung 1 dargestellt, folgen der iShares Core S&P 500 ETF und der Vanguard Index dem S&P Index so eng, dass sich die einzelnen Linien überschneiden und kaum voneinander zu unterscheiden sind. Obwohl alle drei Benchmarks historische Kurse bis zurück zu 2014 haben, wird ihre Anfangs-Performance zu Beginn des Berichtszeitraums auf null gesetzt.

## Die Benchmark anzeigen

Um ein Diagramm ähnlich wie Abbildung 1 anzuzeigen, folge diesen Schritten:

1. Navigiere zum Menü `View > Reports > Performance > Chart`.
2. Nutze das Symbol `Configure Chart`, dargestellt durch ein :gear: Zahnrad-Symbol, in der oberen rechten Ecke des Bildschirms.
3. In den Konfigurationsoptionen kannst du `time series` und `benchmarks` hinzufügen oder entfernen – das sind Datenreihen, die in regelmäßigen Zeitintervallen aufgezeichnet werden, z. B. Marktwerte oder historische Kurse.
4. Um als Zeitreihe verwendet zu werden, muss ein Wertpapier einen Marktwert haben – das bedeutet, es wurde gekauft. Benchmarks benötigen nur historische Kurse. Da wir weder Anteile von iShares noch von Vanguard gekauft haben, müssen wir die Benchmark-Option nutzen.

Bitte beachte, dass sich die historischen Kurse der Wertpapiere deutlich unterscheiden: rund 5000 USD für den S&P Index und etwa 500 USD für sowohl den iShares ETF als auch den Vanguard Indexfonds. Trotz dieser Diskrepanz überschneiden sich die Kurven, was darauf hinweist, dass die vertikale Wertachse des Diagramms die Performance (in %, nicht in USD) darstellt. Das Diagramm ist tatsächlich ein Performance-Diagramm.

## Vergleich mit der Benchmark

Natürlich möchtest du die Performance deines Portfolios oder eines einzelnen Wertpapiers mit einer der Benchmarks vergleichen. Möglicherweise möchtest du auch deine Erfolgsbilanz beim Kaufen und Verkaufen bewerten, indem du sie mit den unparteiischen historischen Kursen eines bestimmten Wertpapiers vergleichst.

### Vergleich mit dem gesamten Portfolio

Die Option `Add data series` im Menü `Configure Chart` (:gear: Zahnrad-Symbol) öffnet das Fenster `Pick data series ...` (siehe Abbildung 2). Von diesem Fenster aus kannst du Zeitreihen für Konten, Wertpapiere oder das gesamte Portfolio (vor oder nach Steuern) hinzufügen. Das `Pick Data Series`-Fenster ist in Abbildung 2 dargestellt. Bitte beachte, dass `Entire portfolio` (nach Steuern) und `S&P 500 (benchmark)` bereits im Diagramm enthalten sind. Wenn du eine Datenreihe zum Hinzufügen auswählst, wird sie aus der Liste unten entfernt, in der oberen Liste als ausgewählt markiert und natürlich dem Diagramm hinzugefügt.

Abbildung: Vergleich der Performance des Portfolios mit dem S&P 500 Index. {class=pp-figure}

![](images/benchmark-chart-S&P-portfolio.svg)

### Vergleich mit einem einzelnen Wertpapier

Abbildung 3 vergleicht die Performance der tatsächlichen `share-1`-Position im Portfolio mit der `share-1 (Benchmark)` über einen 5-Jahres-Berichtszeitraum. Siehe oben, wie beide Indizes dem Performance-Diagramm im Hauptbereich hinzugefügt werden. Das Informationsfenster am unteren Rand zeigt das historische Kursdiagramm des Wertpapiers mit den Kauf-, Dividenden- und Verkaufbuchungen. Der Berichtszeitraum umfasst in beiden Bereichen 5 Jahre und beginnt deutlich vor dem Beginn des Portfolios am 15. Januar 2021. Bitte beachte:

- Die flache Linie, die die `share-1`-Position vor 2021 darstellt, spiegelt null Performance wider, da kein Kauf stattgefunden hat.
- Die Benchmark beginnt zu Beginn von 2021 mit null Performance, obwohl historische Kurse ab 2014 verfügbar sind.

Abbildung: Benchmark der Performance von share-1 im Portfolio (tatsächlich) im Vergleich zu seinem historischen Kurs (Benchmark). {class=pp-figure}

![](images/benchmark-chart-share-1.png)

Die geringen Unterschiede zwischen der Benchmark und der tatsächlichen Position zu Beginn werden durch die Gebühren des Kaufs und den leicht unterschiedlichen Kaufpreis im Vergleich zum Schlusskurs des Tages verursacht. Zum Beispiel lagen die historischen Kurse der Aktie am 14. und 15. Januar 2021 bei 15,21 und 15,05. Unter Verwendung von [Formel 1 (MVE+out/MVB+in)](../concepts/performance/time-weighted.md) des Abschnitts zur Zeitgewichteten Rendite war die Performance der Benchmark somit ((15.05+0)/(15.21+0))-1 = -1,05 %. Der tatsächliche Kauf von `share-1` erfolgte zu 15 EUR mit 3 EUR Gebühren. Die Performance der Aktie am ersten Tag war somit =(150.5+0/(0+153))-1 = -1,63 %. Die Benchmark nutzt ausschließlich historische Kurse, während die Performance der `tatsächlichen share-1` sowohl Ein- als auch Ausgänge berücksichtigt.

Die signifikanteste Abweichung tritt auf, wenn am 15. Dezember 2022 eine Dividende gezahlt wird. Die Performance der tatsächlichen Share-1-Position profitiert von diesem zusätzlichen Ausgang, was zu einer deutlichen Steigerung der täglichen Performance von rund 9 % führt.

!!! Hinweis
    In den vorherigen Beispielen reichen die historischen Kurse weit vor den Beginn des Berichtszeitraums. Es gibt jedoch Fälle, in denen Wertpapiere nur einen begrenzten Bereich historischer Kurse haben, wie im *kommer.xml*-Beispielprojekt, um die Dateigröße zu reduzieren, oder im Fall der Daimler Truck Holding AG aufgrund einer kürzlich erfolgten Abspaltung.
    
    Wie von Benutzer [@veterini](https://forum.portfolio-performance.info/t/portfolio-performance-documentation/25480/22) angemerkt, ist der Beginn des Berichtszeitraums wichtig. Zum Beispiel zeigen die Abbildungen 4 und 5 die Benchmark der Daimler Truck Holding AG für Berichtszeiträume von 3 und 5 Jahren. Die Anfangs-Performance am 10. Dezember 2021 (dem Abspaltungsdatum) beträgt 3,53 % bzw. 25,73 %, abhängig vom Berichtszeitraum.
    
    Abbildung: Benchmark der Daimler Truck Holding AG mit Berichtszeitraum von 3 Jahren. {class=pp-figure}

    ![](images/benchmark-kommer-01.svg)
    
    Der Beginn des Zeitraums ist in beiden Fällen vor dem ersten verfügbaren historischen Kurs. Beide Startdaten liegen deutlich vor dem frühesten historischen Kurs (10. Dezember 2021: das Einführungsdatum der Abspaltung). Da es unmöglich ist, die Performance der Daimler-Aktie vor diesem Datum zu berechnen, nimmt Portfolio Performance an, dass die Anfangs-Performance der Portfolio-Performance entspricht, was den (späteren) Vergleich erleichtert. Für den 3-Jahres-Zeitraum ist das 3,53 %, für den 5-Jahres-Zeitraum 25,73 %.

    Wenn historische Kurse ab dem Beginn des Berichtszeitraums *verfügbar* sind, nimmt Portfolio Performance für das gesamte Portfolio und das Wertpapier eine Anfangs-Performance von 0 % an. Ab diesem Punkt wird die Performance anhand der verfügbaren historischen Kurse berechnet.
   
    Abbildung: Benchmark der Daimler Truck Holding AG mit Berichtszeitraum von 5 Jahren. {class=pp-figure}

    ![](images/benchmark-kommer-02.svg)


Die Gesamt-Performance der Benchmark kann aus dem Diagramm abgelesen werden. Eine genauere Zahl der `tatsächlichen share-1` lässt sich aus der Wertpapiertabelle unter [View > Report > Securities](../reference/view/reports/performance/securities.md) entnehmen. Leider ist das für die Benchmark nicht möglich (es gibt keine Buchungen). Dennoch ist es möglich, das Performance-Diagramm der Benchmark und die TTWROR-Werte beider Indizes als Widget darzustellen. Siehe [Reference > view > reports > performance](../reference/view/reports/performance/dashboard.md) für Informationen zur Konfiguration des Dashboards.

Abbildung: Dashboard mit Performance-Diagramm und TTWROR-Widgets. {class=pp-figure}

![](images/benchmark-widget.png)

In Abbildung 2 lag der Beginn des Berichtszeitraums *nach* dem ersten Kauf von `share-1`. Was würde passieren, wenn du einen längeren Berichtszeitraum wählst, sodass der erste Kauf von `share-1` innerhalb des Zeitraums liegt? Wie wäre die Anfangs-Performance am ersten Tag dieses Berichtszeitraums? Für die Benchmark sollte es der historische Kurs dieses Tages sein.

Wenn eine Datenreihe als Benchmark hinzugefügt wird, die nach dem Beginn des Berichtszeitraums startet, ist ihr Startwert nicht 0 %.

