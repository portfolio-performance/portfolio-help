---
title: Ansicht > Alle Wertpapiere
todo: Einstellungen Markttrend, Limits anzeigen, SMA-Berechnung Link
---

Wie der Name schon sagt, enthält diese Liste alle Wertpapiere, die du beobachtest (&ne; gekauft). Um die Wertpapiere zu sehen, die sich aktuell in deinen Depotkonten befinden, navigiere zu `Berichte > Vermögensaufstellung`.

Abbildung: Alle Wertpapiere anzeigen.{class=pp-figure}

![](./images/mnu-all-securities.svg)

Diese Ansicht enthält zwei Bereiche. Der Hauptbereich ist eine Liste aller verfügbaren Wertpapiere. Du kannst mehrere Wertpapiere auswählen, aber nur eines davon kann aktiv sein. Der Informationsbereich zeigt ein Diagramm des aktiven Wertpapiers.

## Hauptbereich: Liste Alle Wertpapiere

Abbildung: Alle verfügbaren Spalten.{class=align-right style="width:30%"}

![](./images/mnu-all-securities-all-columns.png)

Der Hauptbereich stellt im Wesentlichen eine Tabelle mit allen verfügbaren Wertpapieren dar. Klicke auf die Spaltenüberschrift, um die Tabelle nach dieser Spalte zu sortieren. Du kannst jede Spalte durch Ziehen ihres Headers neu anordnen. Ziehe die Trennlinie zwischen zwei Spalten, um die Breite der linken Spalte anzupassen. Du kannst eine Spalte über das Kontextmenü (Rechtsklick auf die Spaltenüberschrift) umbenennen oder ausblenden. Hinzufügen, Löschen oder Zurücksetzen der Spalten auf das ursprüngliche Layout erfolgt über das Symbol `Spalten anzeigen oder ausblenden` (Zahnrad-Symbol oben rechts). Die Standardspalten sind in Abbildung 1 dargestellt; sie sind auch in Abbildung 2 angehakt. Abbildung 2 gibt eine Liste aller verfügbaren Spalten.

siehe das [Glossar](../../../concepts/portfolio-performance-terminology.md) für eine Definition und kurze Erklärung der Spalten. Beachte, dass die Spaltenüberschrift manchmal vom Feldnamen abweicht, z.B. &Delta; Betrag, und dass mehrere Felder in eine einzige Kategorie zusammengefasst werden, z.B. Datenqualität.

Abbildung 1 stellt die `Standard`-Ansicht dar. Eine Ansicht speichert die sichtbaren Spalten, ihre Breiten, Spaltenüberschriften und die Sortierreihenfolge der Tabelle. Durch Klicken auf das Dreieck-Symbol neben der Schaltfläche kannst du Optionen zum Duplizieren, Umbenennen oder Löschen der aktuellen Ansicht aufrufen.

Wenn du regelmäßig ein individuelles Layout benötigst, kannst du die Standardansicht duplizieren, ihr einen neuen Namen geben und sie nach deinen Wünschen anpassen. Die neu erstellte Ansicht wird rechts neben der Standardansicht platziert. Oder du kannst die Schaltfläche `Neue Ansicht` (links neben dem Suchfeld) verwenden, um eine neue Ansicht basierend auf der Standardkonfiguration zu erstellen.

Mit dem Suchfeld kannst du die Liste der sichtbaren Wertpapiere filtern. Zum Beispiel wird durch Eingabe von "DE" im Suchfeld nur share-1 und share-2 angezeigt, weil ihr Tickersymbol die Zeichenkette "DE" enthält.

Das Filter-Symbol wird als kategorischer Filter verwendet. Verfügbare Optionen sind: Nur aktive Instrumente, Nur inaktive Instrumente, Nur Wertpapiere, Nur Wechselkurse, Anteile gehalten &ne; 0, Anteile gehalten = 0 und Wertpapiere: Limitpreis überschritten. Für letzteres musst du in den [Einstellungen](../general-data/settings.md) des Portfolios (Menü Ansicht > Einstellungen) ein neues Attribut vom Typ "Limitpreis" erstellen. Dann kannst du diese Spalte zur Tabelle hinzufügen und Werte eintragen.

Die in der aktuellen Ansicht angezeigte Tabelle kann als CSV-Datei exportiert werden, wobei die Anzahl der Zeilen und Spalten sowie ihre (individuellen) Spaltenüberschriften erhalten bleiben.

Durch Ziehen des Trennbars kannst du die Größe des Hauptbereichs anpassen, ihn größer oder kleiner machen. Du kannst ihn sogar so erweitern, dass er die gesamte Fläche einnimmt, oder ihn vollständig ausblenden. Das Trennbar wird sichtbar, wenn du mit der Maus darüber hoverst.

## Informationsbereich

Der Informationsbereich zeigt standardmäßig ein Diagramm oder eine Grafik des aktiven Wertpapiers, nämlich das zuletzt im Hauptbereich ausgewählte (siehe Abbildung 3). Das Diagramm wird aktualisiert, wenn ein anderes Wertpapier im Hauptbereich ausgewählt wird.

Abbildung: Diagramm des aktiven Wertpapiers aus dem Hauptbereich.{class=pp-figure}

![](./images/mnu-all-securities-bottom-panel-graph.svg)

### Diagramm-Menü

Das `Diagramm-Menü` wird orange, wenn es ausgewählt ist, und zeigt ein Liniendiagramm des aktiven Wertpapiers. Rechts neben dem Diagramm werden detaillierte Informationen zum Wertpapier angezeigt, wie Tickersymbol, letzter Kurs, .... Mit dem vertikalen Trenner kannst du diesen Bereich verkleinern oder erweitern, um mehr oder weniger vom Diagramm zu zeigen. Ziehe den Trenner ganz nach rechts, um diesen Abschnitt vollständig auszublenden. Das Trennbar wird sichtbar, wenn du mit der Maus darüber hoverst.

Mit dem Berichtszeitraum-Menü kannst du den Zeitraum des Diagramms festlegen; von 1 Monat (1M) bis 10 Jahre (10Y). Dieser Zeitraum wird immer von heute minus dem Zeitraum gemessen. Die x-Achse des Diagramms ist in Monate (1M, 2M und 6M), Quartale (1Y und 2Y), 2 Quartale (3Y) oder Jahre (5Y und 10Y) unterteilt. Du kannst auch die YTD-Option (Year-to-Date) auswählen; vom 1. Januar dieses Jahres bis heute. Die Option H steht für die vollständige Haltedauer des Wertpapiers (= vom Kaufdatum bis jetzt), während A "Alle verfügbaren Daten" anzeigt; vom ersten bis zum letzten historischen Kurs.

Wenn du auf das Diagramm klickst und hältst, kannst du das Datum und den Kurs des Wertpapiers zu diesem Zeitpunkt sehen. Wenn weitere Marker vorhanden sind, wie die Anzahl der Anteile oder eine Zeitreihe wie der Simple Moving Average (SMA), werden diese ebenfalls angezeigt. Um diese Einträge nach Wert zu sortieren, kannst du die Alt-Taste drücken und klicken.

Durch Klicken auf das erste Symbol (Fadenkreuz) des Berichtszeitraum-Menüs wird ein großes Fadenkreuz über dem Diagramm angezeigt. Der Ursprung (0,0) befindet sich an der Mausposition des Klicks. Die vertikale Achse zeigt die Position auf der x-Achse oder das genaue Datum. Die horizontale Achse zeigt den historischen Kurs des Wertpapiers an diesem Tag.

Mit dem zweiten Symbol (Abstand messen) kannst du die genaue Anzahl der Tage zwischen zwei Punkten im Diagramm bestimmen. Es zeigt auch den Unterschied im historischen Kurs und den entsprechenden Prozentsatz zwischen den beiden Punkten.

Abbildung: Kontextmenü des Diagramms.{class=align-right style="width:20%"}

![](./images/mnu-all-securities-bottom-graph-context-menu.png)

Beide Optionen können auch über das Kontextmenü (Rechtsklick auf das Diagramm) aufgerufen werden.

- Originalgröße: Setzt das Diagramm auf die Standardgröße des ausgewählten Zeitraums zurück. Die Nummer 0 fungiert hier als Accelerator-Taste.
- Zoom in/out: Mehr Detail (in) oder weniger Detail (out) auf der y-Achse anzeigen. Das Zoomen kann mit den Accelerator-Tasten oder mit dem mittleren Mausrad erfolgen.
- Zoom in/out X-Achse: Eine detailliertere (in) oder weniger detaillierte Zeitskala (out) anzeigen
- Scrollen hoch, runter, links, rechts: Auf der y-Achse nach oben (hoch) oder unten (runter) navigieren oder auf der x-Achse zu einem früheren (links) oder späteren (rechts) Zeitraum navigieren
- Diagramm speichern: Ermöglicht es, das Diagramm als Bild im PNG- oder JPG-Format zu speichern.

Abbildung: Diagramm konfigurieren (Zahnrad-Symbol).{class=align-right style="width:15%"}

![](./images/mnu-all-securities-bottom-graph-configuration.png)


Mit dem Konfigurations-Symbol (Zahnrad oben rechts) kannst du zahlreiche zusätzliche Daten im Diagramm einstellen. Abbildung 5 zeigt die collapsed Ansicht.

- Skalierung (gilt für die y-Achse)
    - Linear: Eine lineare Skala ist gleichmäßig verteilt, wobei jede Einheit auf der Skala eine gleiche Wertdifferenz darstellt.
    - Logarithmisch: Eine logarithmische Skala hat keinen konstanten Abstand zwischen den Werten. Jeder Schritt stellt eine Potenz von 10 dar, z.B. 1, 10, 100, 1000. Die Skala komprimiert große Bereiche in eine übersichtlichere visuelle Darstellung und hebt relative Veränderungen hervor.

<span style="clear: both;"></span>

- Markttrend: Eine zusätzliche horizontale Achse wird angezeigt.
    - Markttrendlinie: Eine zusätzliche horizontale Referenzlinie wird zum Diagramm hinzugefügt, die die Y-Achse am ersten Kurs des ausgewählten Berichtszeitraums schneidet. Diese Linie dient als Referenzpunkt, sodass du einzelne Kurse im Diagramm mit diesem ersten Kurs vergleichen kannst. Der Bereich, in dem die historischen Kurse unterhalb der Markttrendlinie liegen, ist leicht schattiert, was die relativ schlechte Performance im Vergleich zum ersten Kurs des Berichtszeitraums hervorhebt.
    - Markttrend vs. Kaufwert: Die zusätzliche horizontale Achse schneidet auf der Höhe des Kaufpreises dieses Wertpapiers.
- Markierung: Zusätzliche Symbole können im Diagramm integriert werden, um spezifische Informationen zu vermitteln oder wichtige Datenpunkte hervorzuheben.
    - Investments: Kauf- (Lieferung eingehend) und Verkaufs- (Lieferung ausgehend) Transaktionen werden jeweils mit einem grünen nach oben zeigenden Dreieck und einem roten/orangen nach unten zeigenden Dreieck markiert.
    - Anteile: Eine zusätzliche Treppenlinie wird über das Diagramm gelegt, die die Anzahl der Anteile zu jedem Zeitpunkt darstellt.
    - Dividenden: Dividenden werden im Diagramm mit einem kleinen blauen Rechteck dargestellt. Da Dividenden typischerweise einen Bruchteil des Marktpreises darstellen, ist der Marker in unmittelbarer Nähe zum Ursprung der y-Achse positioniert.
    - Ereignisse: Ereignisbeschreibungen werden am unteren Rand des Diagramms eingefügt, passend zu den entsprechenden Daten. Zusätzlich wird eine kleine gestrichelte vertikale Linie im Diagramm am Datum jedes Ereignisses angezeigt.
    - Hoch/Tief: Ein grüner nach oben zeigender Pfeil (hoch) und ein roter nach unten zeigender Pfeil (tief) werden im Diagramm an den Positionen hinzugefügt, wo das Wertpapier seinen höchsten oder niedrigsten Kurs erreicht.
    - Kaufwert (FIFO): Eine pinke Treppenlinie wird über das Diagramm gelegt, die den [Kaufwert](../../../concepts/purchase-value.md) zu diesem Zeitpunkt darstellt. Der Kaufwert wird nach der First-in, First-out-Methode berechnet.
    - Kaufwert (gleitender Durchschnitt): Ähnlich wie die FIFO-Methode wird eine pinke Treppenlinie zum Diagramm hinzugefügt, die den Kaufwert zu jedem Zeitpunkt darstellt. In diesem Fall folgt die Berechnungsmethode dem [gleitenden Durchschnitt](../../../concepts/purchase-value.md).
    - Limits anzeigen: Bevor diese Option aktiviert wird, muss ein neues [Wertpapier-Attribut](../general-data/settings.md#attribute-wertpapiere) vom Typ Limitpreis erstellt werden. Du solltest dieses Attribut auch als [Zusätzliches Attribut](../../file/new.md#stammdaten-des-wertpapiers) zu deinem Wertpapier hinzufügen. Trage als Limit zum Beispiel `> 17` ein (siehe Abbildung 6). Ein oranger horizontaler Balken erscheint beim Wert 17.

        Abbildung: Diagramm mit Limitpreis-Anzeige. {pp-figure}

        ![](../images/limit-price-missing-values.png)

- Indikator
    - Bollinger Bands: Bestehen aus drei Bändern/Linien – einem oberen Band, einem mittleren Band und einem unteren Band – die auf einem Kursdiagramm dargestellt werden. Das mittlere Band (gestrichelt) ist der simple moving average (SMA) des Kurses des Wertpapiers über einen angegebenen Zeitraum. Das obere und untere Band sind +1/-1 Standardabweichung des Kurses vom mittleren Band.
    - MACD: Steht für [Moving Average Convergence Divergence](https://www.investopedia.com/terms/m/macd.asp). Es ist ein beliebter Momentum-Indikator, der zur Analyse der Stärke und Richtung eines Trends im Kurs eines Wertpapiers verwendet wird.
- Durchschnitt
    - Simple Moving Average (SMA) (5, 20, 30, 38, 50, 90, 100, 200 Tage): Für jeden Zeitpunkt wird ein SMA berechnet und über dem Diagramm dargestellt.
    - Exponential Moving Average (EMA) (idem Tage): Während der SMA allen Datenpunkten in der Berechnung gleiches Gewicht gibt, weist der EMA neueren Kursen mehr Gewicht und älteren Kursen weniger Gewicht zu. Dies macht den EMA responsiver auf aktuelle Kursänderungen.
- Einstellungen
    - Mit Markerlinien anzeigen: Wenn die Markierung aktiviert ist (wie oben beschrieben), wird eine vertikale Markerlinie in der entsprechenden Farbe im Diagramm dargestellt, begleitet vom Wert neben der vertikalen Linie.
    - Datenbeschriftungen anzeigen: Alternativ, wenn Datenbeschriftungen aktiviert sind, wird der Wert des Markers direkt neben dem Markersymbol angezeigt, anstatt ihn neben der vertikalen Linie zu platzieren.
    - Fehlende Handelstage anzeigen: Wenn diese Option aktiviert ist, werden kleine vertikale Balken an der Position gezeichnet, wo historische Kurse für einen regulären Geschäftstag fehlen (siehe zum Beispiel Abbildung 6).
    - Prozentachse (sekundär): Eine neue Y-Achse wird am linken Rand des Diagramms hinzugefügt. Die Skala ist in Prozent ausgedrückt, wobei der anfängliche Kaufpreis auf 0% gesetzt wird.
    - Horizontale Linien (Wertachse): Wenn eine sekundäre Prozentachse sichtbar ist, können gestrichelte horizontale Linien an der primären Wertachse (diese Option) oder an der sekundären Prozentachse (die folgende Option) ausgerichtet werden.
    - Horizontale Linien (Prozentachse): Entweder diese Option oder die vorherige sollte aktiviert sein. Mit dieser Option werden die gestrichelten horizontalen Linien auf Prozentniveaus ausgerichtet.

### Historische Kurse

Das Historische-Kurse-Menü im Informationsbereich zeigt eine zweispaltige Tabelle mit dem Datum und Kurs des im Hauptbereich ausgewählten Wertpapiers (siehe Abbildung 6). Durch Klicken auf eine Spaltenüberschrift wird die Tabelle auf- oder absteigend nach dieser Spalte sortiert. Du kannst die Spalten durch Ziehen des Headers neu anordnen.

Doppelklick auf das Datum oder den Kurs, um seinen Wert zu ändern. Sei vorsichtig beim Ändern des Datums, da der neue Kurs jeden für dieses Datum registrierten Kurs überschreibt.

Nutze die Funktion "Daten als CSV exportieren" (Symbol rechts), um die gesamte Tabelle als CSV-Datei zu speichern. Das Kontextmenü (Rechtsklick) bietet verschiedene Verwaltungsoptionen.

Abbildung: Kontextmenü der Historischen Kurse im Informationsbereich.{class=pp-figure}

![](../images/contxt-mnu-all-securities-bottom-panel-hist-quotes.png)

- Hinzufügen: Diese Option ermöglicht es, das Datum und den entsprechenden Kurs für das Wertpapier einzugeben. Du kannst Kurse für jedes gültige Datum hinzufügen, auch in der Zukunft.

- Löschen: Um eine oder mehrere Zeilen zu löschen, treffe eine Auswahl. Für eine zusammenhängende Auswahl klicke auf die erste Zeile, drücke Shift und klicke auf die letzte Zeile. Für eine nicht zusammenhängende Auswahl verwende die Ctrl-Taste. Nutze das Kontextmenü, um die ausgewählten Zeilen zu löschen.

- Alle löschen: Dieser Befehl entfernt alle historischen Kurse in der Tabelle. Beachte, dass diese Aktion nicht rückgängig gemacht werden kann.

- Kurse: Diese Überschrift verbirgt mehrere zusätzliche Optionen (siehe Abbildung 6). Viele dieser Optionen können auch aus einem anderen Kontext ausgeführt werden, z.B. Menü.

    - Kurse online aktualisieren: Shortcut für das [Menü Online > Kurse aktualisieren (ausgewähltes Wertpapier)](../../online.md#kurse-aktualisieren).
    
    - Debug: Serverantwort anzeigen: Wenn das Wertpapier mit einem Online-Datenanbieter verknüpft ist, kannst du die HTTP-Antwort dieses Servers anzeigen.
    
    - Online-Aktualisierung konfigurieren ...: Diese Option zeigt das Formular "Wertpapier-Attribute" mit dem Tab "Historische Kurse" ausgewählt; siehe [Datei > Neu](../../file/new.md#historische-kurse).
    
    - Nach Anbietern von historischen Kursen suchen ...: zeigt den ersten Schritt des [Datei > Neu](../../file/new.md)-Assistenten.
    
    - Aus CSV-Datei importieren ...: Dieser Befehl entspricht dem [Datei > Import](../../file/import/csv-import.md)-Menü. Die CSV-Datei muss mindestens zwei Spalten enthalten.
    
    <a id="import-html-table"></a>

    - HTML-Tabelle importieren ...: Diese Option ermöglicht es, eine Tabelle mit historischen Kursen zu importieren, die du auf einer Webseite finden kannst. Einige Beispiele sind gegeben (siehe Abbildung 7).
        
        Abbildung: HTML-Tabelle aus Kontextmenü Historische Kurse importieren. {class=pp-figure}

        ![](../images/contxt-mnu-all-securities-bottom-panel-hist-quotes-import-html-table.png)

        Navigiere zum Beispiel zu [https://www.finanzen.net/historische-kurse/nvidia](https://www.finanzen.net/historische-kurse/nvidia). Du kannst das Wertpapier auch auf der Startseite suchen. Trage ein Start- und Enddatum sowie einen Marktplatz ein. NVIDIA ist auf XETRA gelistet. Klicke auf Suchen. Rechtsklick auf die Tabelle und wähle "Seitenquelle anzeigen" im Kontextmenü. Alles in PP kopieren und einfügen.
    - Manuell erstellen: Dieser Befehl ist identisch mit der `Hinzufügen`-Option oben.

    - Als CSV-Datei exportieren ...: Dieser Befehl ist identisch mit der `Export-Schaltfläche` (oben rechts).

    - Historische Kurse aus Transaktionen erstellen: Wenn ein Wertpapier Transaktionen (Kauf oder Verkauf) hat, kann der Kurspreis dieser Transaktionen in die historischen Kurse aufgenommen werden. Der Transaktionspreis hat Vorrang und überschreibt jeden vorhandenen historischen Kurs an diesem Datum.

    - Letzten Kurs löschen:

    - Historische Kurse auf X Dezimalstellen runden: Beim Runden eines Wertes wie 99.994 auf zwei Dezimalstellen ergibt sich 99.99, während der Wert 99.995 auf 100.00 aufgerundet wird. Beachte, dass es nicht möglich ist, eine Zahl auf eine höhere Genauigkeit als die ursprünglich verfügbare zu runden. Der Versuch, die vorherige Zahl auf 4 Dezimalstellen zu runden, wird die Zahl nicht ändern.
