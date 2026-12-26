---
title: Datei > Neu
---
# Datei > Neu

Über den Menüpunkt `Datei > Neu` kann einerseits eine neue Portfoliodatei und andererseits die verschiedenen in Portfolio Performance verwalteten Assets angelegt werden.

Abbildung: Untermenü `Datei > Neu`.{class=pp-figure}

![Screenshot des Menü Datei - Neu](./images/menu-datei-neu.png)

## Portfolio (Datei)

Das Menüelement `Datei > Neu... > Datei` initiiert in einem eigenen Fenster den Assistenten zur Anlage einer neuen Portfoliodatei. Die Portfoliodatei ist das Herzstück von Portfolio Performance und speichert alle in Portfolio Performance verwalteten Assets. Im Assistenten muss verpflichtend die Hauptwährung konfiguriert sowie ein Depot und ein zugehöriges Referenzkonto angelegt werden. Optional können weitere Depots sowie Referenzkonten, Extrakonten und Klassifikationen angelegt werden. Eine detaillierte Anleitung zum Assistenten ist unter [Erste Schritte > Portfoliodatei anlegen](../../getting-started/create-portfolio.md) zu finden.

## Wertpapier

Die Menüoption `Datei > Neu > Wertpapier` erklärt sich selbst: sie erlaubt die Anlage eines neuen Wertpapiers. Das geht auch an anderen Stellen der Oberfläche; zum Beispiel im Assistenten zur Portfoliodatei (siehe oben), mit dem kleinen grünen Symbol neben Wertpapiere in der Seitenleiste :octicons-plus-circle-16:{.green} oder in der Ansicht `Alle Wertpapiere`.

Abbildung: Menü `Datei > Neu > Wertpapier`.{class=pp-figure}

![](images/mnu-file-new-instrument.png)

Du kannst entweder ein neues leeres Wertpapier anlegen (unten links) oder ein bestehendes suchen.  
Gib (einen Teil des) Namens des Wertpapiers in das Suchfeld ein (z. B. `NVI`) und klicke auf `Suchen`.  
Beachte, dass der Suchbegriff nicht zwischen Groß- und Kleinschreibung unterscheidet. Alle Wertpapiere, die den Suchbegriff enthalten, werden angezeigt (z. B. Veolia eNVIronment).

Mit den Buttons `EUR`, `USD`, `Aktie`, `Kryptowährung` oder `Rohstoff` kannst du die Suchergebnisse auf Wertpapiere in der angegebenen Währung oder Art einschränken. Wenn mehrere Ergebnisseiten vorhanden sind (z. B. 1/20), kannst du mit den Buttons `>` oder `<` durch die Ergebnisse blättern.

Für jedes Wertpapier werden folgende Felder angezeigt:

- Name des Wertpapiers, z. B. NVIDIA CORP
- Art (z. B. Aktie, Exchange-Traded Product (ETP) wie Exchange-Traded Funds (ETF) oder Rohstoff wie Energie oder Metalle)
- die Währungen, in denen das Wertpapier gehandelt wird
- die ISIN des Wertpapiers
- die Quelle der historischen Kurse (CoinGecko, Yahoo Finance oder die in Portfolio Performance integrierte Datenquelle)

Eine Definition jedes Begriffs findest du unter [Grundkonzept > Portfolio Performance Begriffsübersicht](../../concepts/portfolio-performance-terminology.md).

Nach der Auswahl eines Wertpapiers wird der Button `Weiter` verfügbar, mit dem du die konkrete Börse auswählen kannst (London Stock Exchange (LSE), Deutsche Börse (XETRA), NASDAQ usw.). Ein Klick auf `Weiter` zeigt die historischen Kurse der letzten drei Monate zur Überprüfung. Bei einer falschen Auswahl kannst du immer einen Schritt zurückgehen. Ein Klick auf `Übernehmen` erstellt das Wertpapier mit allen verfügbaren historischen Kursen.

Einige Informationen wie Name, Währung, Symbol und historische Kurse werden anhand der gewählten Datenquelle bereits vorausgefüllt. Du solltest diese Angaben immer überprüfen, insbesondere die Börse. Alle Details können geändert werden – auch der Name.

Alternativ kannst du mit einem leeren Wertpapier starten und die erforderlichen Informationen manuell eintragen.

Abbildung: Eingabefenster zur Anlage eines Wertpapiers.{class=pp-figure}

![](./images/securities-master-data.svg)

Nur der `Name` ist verpflichtend, aber einige weitere Felder verdienen Aufmerksamkeit. Sie sind in 5 Teilbereiche gegliedert, die in der Abbildung mit einer gelben Linie markiert sind.

- ### **Stammdaten des Wertpapiers**

    Dieser Bereich ist in der Abbildung vollständig sichtbar. Das Feld `Währung` muss der Währung entsprechen, in der das Wertpapier gehandelt wird. Sobald Transaktionen mit diesem Wertpapier erfasst sind, kann die Währung nicht mehr geändert werden. Ein Klick auf das Währungsfeld öffnet eine Dropdown-Liste mit allen verfügbaren Währungen.

    Die Felder `ISIN`, `Symbol` und `WKN` wurden bereits erklärt. Das Symbol-Feld ist besonders wichtig, da es im Kursfeed für die historischen Kurse verwendet wird (weitere Details weiter unten).

    Das Dropdown `Kalender` ermöglicht die Auswahl eines bestimmten Börsenkalenders, etwa Euronext, London Stock Exchange oder New York Stock Exchange. Diese Kalender enthalten Informationen über Handelstage und (Bank-)Feiertage, die einige Berechnungen, die Anzeige von Kurslücken und die Ausführung von Sparplänen beeinflussen. Eine ausführlichere Beschreibung findest du im Menü `Hilfe > Einstellungen > Kalender`.

    Ein Wertpapier kann als aktiv oder `inaktiv` gesetzt werden. Ist es inaktiv, erscheint es nicht in Kauf- oder Verkaufsdialogen und die historischen Kurse werden nicht automatisch aktualisiert.

    Am Ende der Maske kannst du eine persönliche `Notiz` für dieses Wertpapier hinzufügen.

- ### **Zusätzliche Attribute**

    Neben den Stammdaten kannst du weitere Attribute verwenden, zum Beispiel ein Logo. Diese zusätzlichen Attribute können Tabellen wie `Berichte > Performance > Wertpapiere` hinzugefügt werden. Die Werte dieser Attribute müssen manuell eingegeben werden und können nicht in Berechnungen verwendet werden.

    Zusätzliche Attribute werden in `(linke) Seitenleiste > Stammdaten > Einstellungen > Attribute: Wertpapiere` (unten) definiert. [Mehr dazu hier.](../view/general-data/settings.md#attribute-wertpapiere)

- ### **Klassifizierungen**

    Eine Klassifizierung ist ein System zur Kategorisierung deiner Wertpapiere. Klassifizierungen gruppieren Wertpapiere typischerweise anhand gemeinsamer Merkmale wie Branche, Sektor, geografische Region, Marktkapitalisierung oder Anlageklasse. Mit der vorhandenen Klassifizierung `Anlageklassen` kannst du deine Wertpapiere in Kategorien wie *Cash*, *Aktien*, *Schulden*, *Immobilien* oder *Rohstoffe* einordnen.

    Wenn du den Bereich Klassifizierungen in einem neuen Portfolio erstmals öffnest, ist er leer. Um Klassifizierungen zu nutzen, musst du eine oder mehrere für dein Portfolio anlegen. In der Abbildung sind vier Klassifizierungen sichtbar: Anlageklassen, Asset Allocation, Branchen (GICS, Sektoren) und Regionen. Diese Klassifizierungen erscheinen auch im Menü `Ansicht`.

    Abbildung: Bereich Klassifizierungen.{class=pp-figure}

    ![](../view/taxonomies/images/taxonomies-assign-security.png)

    Um ein Wertpapier einer Kategorie einer Klassifizierung zuzuordnen, klicke unter der Klassifizierung auf die Schaltfläche `Neue Kategorie`. Es erscheint ein Dropdown-Menü mit allen möglichen Kategorien und einem Feld für die Gewichtung. Du kannst ein Wertpapier mehreren Klassifizierungen zuordnen. Es ist auch möglich, mehrere Kategorien einer Klassifizierung zuzuordnen, solange die kombinierte Gewichtung 100 % nicht überschreitet. Wenn die Gewichtung nicht neben der Kategorie angezeigt wird, ist sie auf 100 % gesetzt. Klicke auf das Minuszeichen (-) neben der Kategorie, um sie aus der Zuordnung zu entfernen. Diese Aktionen lassen sich (einfacher) in der Ansicht Klassifizierungen durchführen.

    Ausführliche Anweisungen zum Erstellen, Bearbeiten und Verwenden von Klassifizierungen findest du im Abschnitt [Referenzhandbuch > Ansicht > Klassifizierung](../view/taxonomies/index.md).

- ### **Historische Kurse**

    Für die Auswertung deines Portfolios brauchst du die aktuellen und historischen Kurse des Wertpapiers. In diesem Bereich kannst du die Quelle des `Kursfeeds` festlegen. Als `Anbieter` stehen mehrere Alternativen zur Auswahl: Yahoo Finance, Alpha Vantage, Quandl, ... Du kannst sogar auf eine Webseite verweisen (z. B. einer Investor-Seite), die diese historischen Daten enthält; ein Beispiel ist [Fondendaten von Morningstar importieren](../../how-to/downloading-historical-prices/morningstar.md). Oder du erstellst die Kurse selbst und importierst sie aus einer CSV-Datei.

    Abbildung: Bereich Historische Kurse.{class=pp-figure}

    ![](images/historical-quotes.png)

    Je nach gewähltem Anbieter musst du weitere Angaben machen. Ist der Anbieter eine Webseite, musst du eine URL angeben. Deckt der Anbieter mehr als eine `Börse` ab, musst du die richtige auswählen.

    Abbildung: Kursfeeds der Anbieter.{class=pp-figure}

    ![](images/quote-feeds.png)

    Das Herunterladen historischer Kurse für Large-Caps (große Unternehmen) ist relativ unkompliziert. Für weniger gängige Aktien, Fonds, Anleihen, Bitcoin usw. ist die Datenbeschaffung manchmal schwieriger. Diese Themen behandeln wir ausführlich im How-to-Abschnitt [Historische Kurse herunterladen](../../how-to/downloading-historical-prices/index.md).

- ### **Letzter Kurs**

    Der Bereich `Letzter Kurs` ist dem Bereich `Historische Kurse` sehr ähnlich. Hier kannst du Werte für **Echtzeitdaten** konfigurieren, zum Beispiel Letzter Kurs, Letzter Trade, Tageshoch, Tagestief und Volumen.

## Kryptowährung

Abbildung: Neue Kryptowährung anlegen.{class=align-right style="width:30%"}

![](images/new-cryptocurrency.png)

Eine Kryptowährung ist ein digitales Asset, das auf einem Blockchain-System basiert. Es gibt Tausende verschiedener Kryptowährungen auf dem Markt, die bekannteste ist Bitcoin. Anders als klassische Anlagen wird eine Kryptowährung weder materiell noch immateriell besichert. Ihr Wert ergibt sich allein aus der Nachfrage und dem Preis, den Investoren bereit sind, dafür zu zahlen.

In PP werden Kryptowährungen wie jedes andere Wertpapier behandelt, etwa Aktien. Du kannst Kryptowährungen kaufen und verkaufen, aber kein Einlagekonto in einer Kryptowährung führen.

Die beliebte [CoinGecko-Webseite](https://www.coingecko.com/) ist die Quelle der Kryptowährungen. Über das Suchfeld kannst du eine bestimmte Kryptowährung in dieser sehr langen Liste finden. Wenn die gesuchte Kryptowährung nicht gelistet ist, solltest du ein neues [leeres Wertpapier](#wertpapier) anlegen; in PP sind Kryptowährungen nicht anders als Wertpapiere. Du musst allerdings eine Möglichkeit finden, historische Kursdaten für dieses neue Wertpapier zu beziehen.

Wie du den Tausch einer Kryptowährung gegen eine andere buchst, steht unter [Tausch von Wertpapieren buchen](../../how-to/recording-asset-swap.md).

## Wechselkurs

Abbildung: Neuen Wechselkurs anlegen.{class=align-right style="width:30%"}

![](images/new-exchange-rate.png)

Portfolio Performance verwendet die Wechselkurse der [Europäischen Zentralbank](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html). Die Liste der rund 40 verfügbaren Wechselkurse findest du im Menü [Ansicht > Währungen](../view/general-data/currencies.md). In seltenen Fällen brauchst du einen Wechselkurs, der nicht in der Liste enthalten ist.

Um einen eigenen Wechselkurs anzulegen, verwende das Menü `Datei > Neu > Wechselkurs`. Du benötigst einen Kursanbieter, etwa eine JSON-Quelle oder eine Webseite, für die Währung, die du hinzufügen möchtest. Nach der Erstellung wird der eigene Wechselkurs in die Währungsliste aufgenommen; in der Spalte `Anbieter` steht dann `Wertpapierbasierter Wechselkursanbieter`.

## Verbraucherpreisindex

Abbildung: Neuen Verbraucherpreisindex anlegen.{class=align-right style="width:30%"}

![](images/new-consumer-price-index.png)

Der Harmonisierte Verbraucherpreisindex (HICP) wird von der [Eurostat-Webseite](https://ec.europa.eu/eurostat/databrowser/view/teicp000/default/table?lang=en) bezogen und stellt die monatliche Inflationsrate der von Haushalten im Euroraum gekauften Konsumgüter und Dienstleistungen dar. Der HICP ist "harmonisiert", weil alle Länder der Europäischen Union dieselbe Methode zur Berechnung verwenden. Die Basis von 100 gilt für das Jahr 2015.

Nach der Auswahl des Landes wird ein Wertpapier mit dem Namen `[Name des Landes] (HICP)` erstellt, mit dem Kalender [Erster Tag des Monats](../help/preferences.md#kalender) und `Eurostat - Harmonised Indices of Consumer Prices (HICP)` als Kursfeed-Anbieter.

Da es sich um einen Index handelt, werden diese Datenreihen normalerweise nicht als reguläres Wertpapier (Kauf oder Verkauf) verwendet. Sie können als [Benchmark](../../how-to/benchmarking.md) für deine anderen Anlagen dienen.

## Klassifizierung

Um eine neue Klassifizierung zu erstellen, wähle im Menü `Datei > Neu > Klassifizierung`. Es öffnet sich das Eingabefenster `Neue Klassifizierung`, in dem du die Klassifizierung benennen und entscheiden kannst, ob du eine neue leere Struktur verwenden oder eine Vorlage wie Anlageklassen oder Branchen (GICS) übernehmen möchtest. Weitere Informationen zum Erstellen und Verwalten von Klassifizierungen findest du im Abschnitt [Klassifizierung](../view/taxonomies/index.md) im Referenzhandbuch.



## Watchliste

Abbildung: Zwei Watchlisten.{class=align-right style="width:50%"}

![](images/mnu-file-new-watchlist.png)

Eine Watchliste ist eine manuelle Gruppierung von Wertpapieren. Um eine neue Liste zu erstellen, wähle im Menü `Datei > Neu > Watchliste`. Nach der Erstellung erscheint sie unter der Überschrift `Alle Wertpapiere`. In der Abbildung sind beispielsweise zwei Watchlisten namens `Indizes` und `Asien` zu sehen, wobei die erste vier Aktienindizes wie den DAX und den Dow Jones enthält. In PP kannst du beliebig viele Watchlisten anlegen.

Über das Kontextmenü einer Watchliste (Rechtsklick auf die Liste) kannst du sie umbenennen, löschen oder innerhalb der Seitenleiste verschieben. Das Löschen einer Watchliste entfernt nicht die Wertpapiere darin; nur die Liste verschwindet aus der Seitenleiste.

Das Hinzufügen von Wertpapieren zu einer Watchliste erfolgt manuell: Ziehe einfach ein oder mehrere Wertpapiere aus der Ansicht `Alle Wertpapiere` auf die Watchliste. Um ein Wertpapier aus der Watchliste zu entfernen, klicke mit der rechten Maus auf das Wertpapier und wähle `Aus *Deine_Watchliste* entfernen`. Dabei wird das Wertpapier nicht gelöscht, sondern nur aus der Watchliste entfernt; es bleibt in der Ansicht `Alle Wertpapiere` verfügbar. Die weiteren Menüoptionen findest du im [Kontextmenü](../view/securities/context-menu.md).

Watchlisten übernehmen die Ansichtseinstellungen von `Alle Wertpapiere`, also dieselben Spalten und deren Konfiguration wie Breite, Spaltennamen und Sortierreihenfolge. Änderungen an der Ansicht in einer Watchliste gelten für alle anderen Watchlisten einschließlich `Alle Wertpapiere`. Filtereinstellungen wie `Gehaltene Anteile = 0` werden hingegen für jede Watchliste einzeln gespeichert.

