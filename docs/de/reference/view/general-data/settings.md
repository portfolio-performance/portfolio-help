---
title: Einstellungen
---

`Einstellungen` ist ein Untermenü unter `Ansicht > Allgemeine Daten`. Fünf Unterpanel oder Tabs sind verfügbar.

- ## Lesezeichen
    Die meisten Finanz websites bieten die Möglichkeit, nach einem bestimmten Wertpapier zu suchen. Zum Beispiel kannst du durch Klicken auf das Suchfeld auf [https://www.ariva.de/](https://www.ariva.de/) ein Wertpapier anhand seines `Namens`, seiner `WKN` oder seiner `ISIN` finden.

    Abbildung: Zusätzliche Attribute definieren.{class=pp-figure}

    ![](../images/settings-bookmarks.png)

    Die in den Einstellungen definierten Lesezeichen dienen der Vereinfachung dieses Prozesses. Du kannst dann jedes Wertpapier per Rechtsklick auf das Wertpapier oder die Transaktion im Browser `Im Browser öffnen`. Das erforderliche Attribut für diese Website wird automatisch in die URL eingebettet, die dich zur passenden Seite auf der Finanzwebsite führt.

    Die Liste enthält mehrere Beispiele. Im [Forum](https://forum.portfolio-performance.info/t/verschiedene-links-fur-im-browser-offnen/629) werden viele weitere vorgeschlagen, zusammen mit einigen Workarounds.

    Mit dem Icon `Neues Lesezeichen` (oben rechts) kannst du eigene Lesezeichen für deine persönliche Situation hinzufügen. Eine Zeile namens "Neues Lesezeichen" wird zur Liste hinzugefügt mit der URL `http://example.net/{tickerSymbol}?isin={isin}&wkn={wkn}&name={name}` (siehe Abbildung 1, letzte Zeile). Doppelklick auf Name oder URL, um den Wert zu ändern. Du musst die ursprüngliche Website untersuchen, um herauszufinden, wie eine korrekte URL gebildet wird. Zum Beispiel erfordert finance.yahoo.com eine URL wie https://finance.yahoo.com/quote/NVDA, um die Webseite von NVIDIA aufzurufen. Mit dem Platzhalter {tickerSymbol} wird die URL zur Laufzeit dynamisch mit dem passenden Symbol für das gewählte Wertpapier gefüllt.

    Abbildung: Kontextmenü der Lesezeichenseite.{class=align-right style="width:50%"}

    ![](../images/bookmarks-context-menu.svg)

    Die verfügbaren Platzhalter sind im Kontextmenü (per Rechtsklick erreichbar) auf der Lesezeichenseite unter der Option "Ersetzung einfügen" aufgelistet (siehe Abbildung 2): {isin}, {name}, {wkn}, {tickersymbol} und {tickersymbolprefix}. Im Ticker-Format XXX.YY (zum Beispiel DTE.DE) entspricht XXX dem {tickersymbolprefix}, und xxx.YY repräsentiert {tickersymbol}. Für manche Websites benötigst du nur den {tickersymbolprefix}.

    Mit diesem Kontextmenü kannst du die Lesezeichenliste verwalten.

    - **Im Browser öffnen**: Ein zweites Pop-up zeigt alle verfügbaren Wertpapiere; das könnte eine sehr lange, unsortierte Liste sein. Eine Webseite aus einem ausgewählten Wertpapier in der Ansicht `Alle Wertpapiere` zu öffnen, ist der bessere Ansatz.
    - **Nach oben verschieben**: Verschiebt ein Lesezeichen eine Zeile nach oben in der Liste; zum Beispiel, um die Lesezeichen in einer bestimmten Reihenfolge zu sortieren.
    - **Davor einfügen** und **Danach einfügen**: Mit dem neuen Lesezeichen-Icon (siehe weiter oben) wird es am Ende der Liste angehängt. Mit diesen Optionen kann ein neues Lesezeichen vor oder nach dem ausgewählten platziert werden.
    - **Trenner hinzufügen**: Fügt eine Leerzeile nach dem ausgewählten Lesezeichen ein.
    - Ersetzung einfügen: Zeigt ein zusätzliches Pop-up mit den verfügbaren Platzhaltern. Der ausgewählte Platzhalter wird am Ende der URL angehängt. Beachte, dass du Platzhalter mit einem Komma trennen kannst, was bedeutet, dass der erste verfügbare Platzhalter (auf der Website) verwendet werden soll.
    - **Löschen**: Entfernt ein Lesezeichen aus der Liste.

 

- ## Attribute: Wertpapiere

    Neue Attribute oder Felder können für Wertpapiere (siehe Abbildung 2), Depotkonten, Wertpapierkonten und Sparpläne definiert werden.
    Neben den Attributen, die bereits in den Stammdaten des Wertpapiers definiert sind wie Name, ISIN, Kursquelle, ..., enthält Abbildung 2 sechs zusätzliche Attribute wie Logo, Gesamtkostenquote, ....

    Abbildung: Zusätzliche Attribute definieren.{class=pp-figure}

    ![](../images/settings-securities-attributes.png)

    Du kannst neue eigene Attribute mit dem Icon `Neues Attribut mit Feldtyp` (oben rechts) erstellen. Ein Klick darauf zeigt ein Unterpanel mit den verfügbaren Datentypen (siehe Abbildung 2). Zum Beispiel ist das bestehende Attribut `Aktiv` wahrscheinlich vom Typ `Ja/Nein`, während das Namensattribut vom Typ `Text` sein sollte.

    Diese zusätzlichen Attribute werden in jeder Tabellenansicht, die Wertpapiere betrifft, und im Panel [Zusätzliche Attribute](../../file/new.md#zusatzliche-attribute) eines Wertpapiers sichtbar. Diese Attribute können nicht in Berechnungen verwendet werden, aber du kannst die Liste damit sortieren.

- ## Attribute: Depotkonten
- ## Attribute: Wertpapierkonten
- ## Attribute: Sparpläne
