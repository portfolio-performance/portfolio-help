---
title: Fondsdaten von Morningstar importieren
letztes Update: 2023-09-13
---
!!! info
    **Beste** Antwort im [Forum](https://forum.portfolio-performance.info/t/import-fund-data-from-morningstar/14516) von SimonFitz!

Die Website von Morningstar ist bekannt für ihre umfangreiche Fondsliste. Mit ein paar Tricks kann man historische Daten für bestimmte Fonds von dieser Website herunterladen.

Gehe zunächst auf die Chart-Seite des Fonds (oder Trusts oder ETFs) auf der Morningstar-Website, z. B. [https://www.morningstar.co.uk/uk/](https://www.morningstar.co.uk/uk/). Als Beispiel verwende ich den Baillie Gifford Positive Change Fund B Accumulation (ISIN GB00BYVGKV59).

Entferne alle anderen Benchmarks etc., die im Chart dargestellt werden (das ist nicht notwendig, macht es aber einfacher). Öffne die "Developer Tools" des Browsers – in Firefox und Edge ist das F12, vermutlich auch in anderen Browsern. Gehe zum "Netzwerk"-Tab und drücke die Löschtaste, die wie ein Mülleimer aussieht; auch das ist nicht nötig, erleichtert aber die Arbeit. Drücke nun den "Chart-Einstellungen"-Button direkt über dem Chart, klicke auf "display options" und dann auf den "percentage"-Button – das wechselt den Chart von der prozentualen Veränderung zum tatsächlichen Fondspreis, und praktisch für unseren Zweck veranlasst die Morningstar-Website damit eine Anfrage an einen Link, den wir in Portfolio Performance mit ein paar Änderungen verwenden können. Dieser Link sollte im "Netzwerk"-Bildschirm der Developer Tools angezeigt werden. Klicke nun mit der rechten Maustaste auf den Eintrag aus der "tools.morningstar.co.uk 44"-Domäne vom Typ "json" und wähle Copy->Copy URL. Der Link sollte lauten:

``` html
https://tools.morningstar.co.uk/api/rest.svc/timeseries_price/
t92wz0sj7c?currencyId=GBP&idtype=Morningstar&frequency=daily&
startDate=2011-02-01&priceType=&outputType=COMPACTJSON&
id=F00000ZB0M]2]0]FOGBR$$ALL&applyTrackRecordExtension=true
```

Du musst nun einige Optionen im Link ändern und ihn etwas vereinfachen, sodass er wird:

``` html
https://tools.morningstar.co.uk/api/rest.svc/timeseries_price/
t92wz0sj7c?currencyId=GBP&idtype=Morningstar&frequency=daily&
outputType=JSON&startDate=2020-12-31&id=F00000ZB0M]2]0]
FOGBR$$ALL
```

Du kannst diesen Link im Browser öffnen, um die Daten zu sehen. Es gibt 4 Optionen, die hervorzuheben sind: frequency liefert Tageskurse, outputType gibt ein JSON-Format, das Portfolio Performance parsen kann, startDate bestimmt, wie weit zurück die Daten gehen, und id ist die Morningstar-Referenz für das Wertpapier – ändere diesen Wert für andere Wertpapiere. Die Reihenfolge der Optionen ist egal, aber es ist einfacher, die id am Ende zu platzieren, wenn man mehrere Wertpapiere einrichtet.

Wähle nun in Portfolio Performance JSON als Provider im Tab "Historische Kurse" des Wertpapiers und verwende die folgenden Werte (siehe auch Abbildung 1):

```
Kurs-URL = der gerade erstellte Link
Pfad zu Datum = $.TimeSeries.Security[*].HistoryDetail[*].EndDate
Pfad zu Kurs = $.TimeSeries.Security[*].HistoryDetail[*].Value
```

![Beispiel JSON-Provider für historische Kurse](../images/morningstar.png){.pp-figure}

Es lohnt sich immer, die angezeigten Werte mit dem Morningstar-Chart abzugleichen.
