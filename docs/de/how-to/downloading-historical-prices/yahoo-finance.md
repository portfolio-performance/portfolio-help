---
title: Yahoo Finance
---

[Yahoo Finance](https://finance.yahoo.com/) bietet eine breite Palette von Tools und Finanzdaten, einschließlich historischer und Echtzeit-Aktienkurse, interaktiver Diagramme und aktueller Nachrichten, die ein breites Spektrum von Finanzmärkten abdecken.

Abbildung: Website von Yahoo Finance mit historischen Kursen der Deutschen Telekom.{class=pp-figure}

![](images/yahoo-website-telekom.png)

Klicke oben auf das Suchfeld und gib einen (Teil-)Namen ein, zum Beispiel "Deu". Wähle das richtige Wertpapier aus, in diesem Fall die Deutsche Telekom (DTE.DE). Navigiere zum zweiten Menü und klicke auf Historische Kurse (siehe Abbildung 1). Anschließend kannst du den Zeitraum und die Häufigkeit nach Bedarf anpassen.

!!! Hinweis
    Das Yahoo-Symbol (Ticker) ist in Klammern hinter dem Namen des Wertpapiers zu sehen, wie in Abbildung 1 dargestellt. Das Tickersymbol ist eine Reihe von Buchstaben, die ein börsennotiertes Unternehmen oder Finanzinstrument kennzeichnen. Das Tickersymbol für Apple Inc. lautet zum Beispiel "AAPL". Wenn es zu Verwechslungen kommen könnte, wie bei "DTE" (es gibt zwei Unternehmen DTE), wird der Handelsplatz hinzugefügt: "DTE.DE", um auf die Deutsche Telekom zu verweisen; ein an der Deutschen Börse gehandeltes Wertpapier oder "DTE (Standard)": DTE Energy Company, dass an der NASDAQ gehandelt wird.

Seit Ende 2024 kann man diese historischen Kurse nicht mehr als CSV-Datei herunterladen, ohne ein kostenpflichtiges Abonnement. Im Kapitel [CSV-Datei](./csv-file.md) behandeln wir dieses Thema ausführlicher.

Abbildung: Datenquellen Historische Kurse.{class=align-right style="width:40%"}

![](./images/yahoo-finance-historical-quotes-aapl.png)

Portfolio Performance hat einen vordefinierten Kursquellen-Anbieter für Yahoo Finance und Yahoo Finance (Adjusted Close). Bitte beachte, dass in beiden Fällen Tageshoch, Tagestief und Volumen nicht abgerufen werden.

Um die historischen Kurse von `Apple` abzurufen, gib das Tickersymbol (AAPL) in den Wertpapier-Stammdaten ein (siehe Abbildung 1, oben links) und wähle Yahoo Finance als Kursquellen-Anbieter im Tab Historische Kurse. Eine Liste von 30 Kursen, beginnend mit heute, wird angezeigt.

Im Hintergrund initiiert Portfolio Performance die folgende Abfrage (wird im Fehlerfall sichtbar, zum Beispiel mit dem Tickerticker DTE.XX).

`https://query1.finance.yahoo.com/v8/finance/chart/AAPL?range=3mo&interval=1d`

Wenn du eine andere Menge an historischen Daten brauchst, Daten aus einem anderen Zeitraum oder du möchtest Tageshoch, Tagestief und Volumen einbeziehen, kannst du die Abfrage manuell initiieren. Diese Funktion ist über den [JSON Kursquellen-Anbieter](./json.md) verfügbar.