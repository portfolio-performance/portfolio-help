---
title: Gold- und Edelmetallpreise abrufen
---

Investitionen in Gold werden oft in Zeiten wirtschaftlicher Unsicherheit gewählt. Es gibt mehrere Möglichkeiten, sich an Gold zu beteiligen. Eine beliebte Methode ist die Investition in physisches Gold, also der Kauf von Goldbarren, Münzen oder Schmuck. Ein anderer Ansatz ist die Investition in Gold-ETFs oder Gold-Tracker, wie [Invesco Physical Gold](https://www.invesco.com/uk/en/financial-products/etfs/invesco-physical-gold-etc.html). Diese Finanzinstrumente zielen darauf ab, die Performance des Goldpreises abzubilden, indem sie physisches Gold in einem sicheren Tresor halten. Eine dritte, indirekte Methode ist der Kauf von Aktien von Goldminenunternehmen. Goldminenunternehmen beschäftigen sich mit der Exploration, Förderung und Produktion von Gold, und ihre Aktienkurse können vom Goldpreis beeinflusst werden.

Die Investition in Gold über ETFs und Aktien von Goldminenunternehmen kann ähnlich wie bei regulären Aktien wie Apple Inc. behandelt werden, mit einfacher Zugänglichkeit, Liquidität und möglichen Erträgen. Obwohl physisches Gold sich in mehreren Aspekten von traditionellen Aktien unterscheidet (z. B. bietet Gold keine Unternehmensbeteiligung oder Dividendenansprüche), kann es dennoch als Anlage betrachtet werden, die gekauft, verkauft und als Teil eines gut diversifizierten Portfolios verwaltet werden kann. Daher kann es in Portfolio Performance wie ein reguläres Wertpapier behandelt werden.

Im Portfolio Performance Forum gibt es einen Thread [Wo kann ich aktuelle und historische Gold- und Silberkurse laden?](https://forum.portfolio-performance.info/t/wo-kann-ich-aktuelle-und-historische-gold-und-silberkurse-laden/14/49). Dieser Abschnitt fasst die dort diskutierten Informationen zusammen und erweitert sie.

## Website Ariva.de

Die Website `ariva.de` hat eine spezielle Seite für [Rohstoffe](https://www.ariva.de/rohstoffe/) wie Gold, Silber und andere. Den aktuellen Goldpreis herunterzuladen ist so einfach wie den [Kursfeed auf eine Webseite](./downloading-historical-prices/table-website.md) `https://www.ariva.de/gold-kurs/kurse/historische-kurse` zu setzen. Leider liefert diese Methode nur Daten für die letzten 30 Tage. Mit der Zeit werden die Daten für zukünftige Tage aktualisiert, sodass sich allmählich mehrere Monate Goldpreis-Historie ansammeln.

Abbildung: Ariva.de-Webseite (übersetzt) mit historischen Goldpreisen. {class=pp-figure}

![](./images/gold-ariva.de-website.png)

Du kannst die Kursfeed-URL auch durch eine der vorherigen Monate ersetzen (z. B. `https://www.ariva.de/gold-kurs/kurse/historische-kurse?go=1&boerse_id=172&month=2026-10-11`). Beim Import der Daten fragt Portfolio Performance, ob du die bestehenden historischen Kurse behalten möchtest. Wenn du die bisherigen Daten behältst, kannst du eine durchgehende Aufzeichnung der Goldpreise für alle Monate erhalten, die du heruntergeladen hast.

Aber vielleicht ist die bessere Methode, eine dynamische Daten-URL zu verwenden. Ersetze den `month=2026-10-11` in der URL oben durch die Makro-Version `month={DATE:yyyy-MM-32}`. Dieses Makro iteriert durch alle vorherigen Monate (bis zurück zu 2003) und sendet für jeden Monat eine Anfrage, bis keine Daten mehr verfügbar sind. Wenn du von Null startest, kann dieser Prozess einige Zeit dauern und den ariva.de-Webserver stark belasten.

Eine weitere Möglichkeit, historische Goldpreise zu erhalten, ist die Registrierung eines kostenlosen Kontos. Dann kannst du die historischen Kurse als CSV-Datei herunterladen, die in Portfolio Performance (PP) [importiert](../reference/file/import/csv-import.md#importieren-einer-csv-datei) werden kann.

## London Bullion Market Association (LBMA)

Die [London Bullion Market Association](https://www.lbma.org.uk/prices-and-data/precious-metal-prices#/table) ist die Branchenvereinigung des Londoner Edelmetallmarktes – der weltweit größte und bedeutendste Markt für den Handel mit Gold und Silber. Du kannst die Preise für Gold, Silber, Platin und Palladium pro Jahr, zurück bis 1968, in USD, GBP und EUR abrufen. Es gibt zwei Auktionen pro Tag (AM und PM). Die Daten können als Graph oder Tabelle pro Jahr angezeigt werden.

Leider können diese Tabellen nicht mehr ohne Lizenzkey abgerufen werden. Die Graphen (3m, 6m, YTD, All) sind nur vorfertigte Bilder (png) und können innerhalb der Portfolio Performance App nicht verwendet werden.

## Website EdelKurs

Die meisten Kursangaben repräsentieren den Preis, zu dem Händler Edelmetalle *verkaufen*. Die [EdelKurs](https://edelkurs.de)-Website (ein Projekt eines Portfolio Performance Forum-Nutzers) verfolgt den gegenteiligen Ansatz: Jeden Tag um Mittag werden die *Ankaufspreise* – der Preis, den ein Händler tatsächlich zahlen würde – von mehreren bekannten Edelmetallhändlern in EUR erfasst. Wenn du in physische Münzen und Barren investierst, ist dies der Wert, den du beim Verkauf erzielen würdest, was es zu einer realistischeren Angabe als den Spotpreis macht.

EdelKurs-Daten werden seit Februar 2019 täglich erfasst (ältere Daten bis zurück zu 2006 basieren auf Verkaufspreisen). Die Erfassung läuft vollautomatisch und umfasst Gold, Silber, Platin und Palladium, sowohl Barren als auch beliebte Münzen wie Krügerrand, Maple Leaf, Wiener Philharmoniker und der 100 g Goldbarren.

Der einfachste Weg, sie zu nutzen, ist über die Portfolio Performance Suche selbst. Suche einfach nach `Krügerrand` beim Hinzufügen eines neuen Wertpapiers. Die passende EdelKurs-Konfiguration erscheint in den Ergebnissen, und die JSON-Kursfeed-Einstellungen werden automatisch angewendet.

Alternativ kannst du den [JSON Kursfeed](./downloading-historical-prices/json.md) manuell mit folgenden Parametern einrichten:

- Feed-URL: `https://edelkurs.de/Kursdaten/Gold_Kruger.json`
- Pfad zum Datum: `$[*].datum`
- Pfad zum Schlusskurs: `$[*].kurs`

Die `datum`-Einträge werden pro Tag zusammengefasst (z. B. 2026-11-10) mit dem entsprechenden Ankaufspreis in EUR (z. B. 3612.20) für einen Krügerrand von 1 oz. Für andere Produkte ersetze einfach den Dateinamen in der URL, z. B. `Gold_Barren.json` (Goldbarren 100 g), `Gold_Maple.json` (Maple Leaf 1 oz), `Gold_WienPhil.json` (Wiener Philharmoniker 1 oz), `Silber_Barren.json` (Silberbarren 1000 g), `Silber_Kruger.json` (Silber Krügerrand 1 oz), `Silber_Maple.json` (Silber Maple Leaf 1 oz), `Platin_Barren.json` (Platinbarren 100 g), `Platin_Munze.json` (Platinmünze 1 oz), `Palladium_Barren.json` (Palladiumbarren 100 g) oder `Palladium_Munze.json` (Palladiummünze 1 oz). Wenn du z. B. einen 10 g Goldbarren statt des 100 g Barrens besitzt, kannst du einen Faktor (z. B. `0.1`) in den Kursfeed-Einstellungen anwenden, um den Preis entsprechend umzurechnen.

## Website Gold.de

Die deutsche Website [gold.de](https://www.gold.de/) veröffentlicht tägliche Referenzpreise für alle vier Edelmetalle: Gold, Silber, Platin und Palladium. Die Preise werden in EUR und USD angegeben, pro Gramm, pro Feinunze oder pro Kilogramm, und die Historie reicht etwa zehn Jahre zurück. Ähnlich wie die [gold.org](#website-goldorg)-Preise folgen sie eng dem internationalen Marktpreis (basierend auf dem London Bullion Market), sind aber nicht identisch mit dem offiziellen LBMA-Benchmarkpreis.

Abbildung: Gold.de-Webseite (übersetzt) mit historischen Goldpreisen. {class=pp-figure}

![](./images/gold.de-website.png)

Die Charts auf den Seiten [Gold](https://www.gold.de/kurse/goldpreis/), [Silber](https://www.gold.de/kurse/silberpreis/), [Platin](https://www.gold.de/kurse/platinpreis/) und [Palladium](https://www.gold.de/kurse/palladiumpreis/) werden von einer kleinen JSON-API gespeist. Zum Beispiel liefert folgende URL den Goldpreis in EUR pro Feinunze über das letzte Jahr:

`https://www.gold.de/api/index.php?cur=e&em=g&zr=1j&stkl=oz&from=&to=&func=emk`

Die Antwort ist eine einfache Liste von `[Timestamp, Preis]`-Paaren, wobei der Timestamp in Unix-Millisekunden ausgedrückt wird, was Portfolio Performance nativ verarbeiten kann.

```json
[
[1767318000000, 4352.95],
[1767404400000, 4364.9],
[1767490800000, 4381.25],
...
]
```

Richte den [JSON Kursfeed](./downloading-historical-prices/json.md) mit folgenden Parametern ein:

- Feed-URL: `https://www.gold.de/api/index.php?cur=e&em=g&zr=1j&stkl=oz&from=&to=&func=emk`
- Pfad zum Datum: `$[*][0]`
- Pfad zum Schlusskurs: `$[*][1]`

Die URL-Parameter können deinen Bedürfnissen angepasst werden:

- `em=g` (Gold), `em=s` (Silber), `em=pl` (Platin) oder `em=pa` (Palladium)
- `cur=e` (EUR) oder `cur=u` (USD)
- `stkl=g` (pro Gramm), `stkl=oz` (pro Feinunze) oder `stkl=kg` (pro Kilogramm)
- `zr=1j` (ein Jahr) oder `zr=10j` (zehn Jahre)

!!! Hinweis
    Verwende genau die obigen Werte für den `em`-Parameter. Jeder andere Wert liefert stillschweigend den *Gold*-Preis, was in einem Edelmetall-Portfolio leicht übersehen wird. Der `func=emk`-Feed unterstützt kein `zr=hist`; nur die unten beschriebenen Produktcharts bieten die vollständige Historie.

Viele Produktseiten enthalten auch Preischarts für bestimmte Münzen und Barren, z. B. den Krügerrand oder den American Buffalo; sie verwenden dieselbe API mit `func=ppe` und einer Produkt-ID (`kid=`), die du aus der API-Anfrage in den Entwickler-Tools deines Browsers lesen kannst. Da die [EdelKurs](#website-edelkurs)-Website bereits Händler-*Ankaufspreise* für die gängigsten Münzen und Barren bietet, sind die Gold.de-Metall-Referenzpreise oben die natürlichere Ergänzung: ein Kurs pro Metall, in der Währung und Einheit deiner Wahl.

## Website Gold.org

Die Website gold.org bietet historische Goldpreise in verschiedenen Währungen und für verschiedene Mengen (oz, Gramm, kg; 1 (Fein)Unze = 31,1034768 g). Um auf die numerischen Daten zuzugreifen, brauchst du einen Workaround. Öffne zunächst den [Goldpreis-Graph](https://www.gold.org/goldhub/data/gold-prices). Der Server sendet eine Textdatei (JSON-Datei) mit den Daten, die dann lokal auf deinem Computer zur Erstellung des Graphen verwendet wird. Diese Methode ist effizienter in Bezug auf Zeit und Bandbreite.

Um die URL für den JSON-Download zu finden, folge diesen Schritten:

1. Öffne das Entwickler-Tools-Fenster in deinem Browser, normalerweise durch Drücken der F12-Taste.
2. Ändere etwas im Graph, z. B. den Zeitraum, um eine Datenaktualisierung auszulösen.
3. Suche nach einer Änderung im Netzwerk-Tab des Entwickler-Tools-Fensters.
4. Kopiere die URL, die erscheint. Sie sollte ungefähr wie die unten gezeigte aussehen.

Abbildung: gold.org-Webseite mit sichtbaren Entwickler-Tools. {class=pp-figure}

![](./images/gold-developer-tools.png)

Die URL sollte ungefähr so aussehen:

`https://fsapi.gold.org/api/goldprice/v13/chart/price/usd/grams/1699833600000,1794418427236?cache09092024`

Beim Aufrufen dieser URL im Browser siehst du das unten gezeigte Ergebnis.

```json
{
  "system": {
    "request_time": "2026-11-11 17:34:26",
    "APIserverHostname": "fsapi.gold.org",
    "protocol": "https",
    "uri": "https://fsapi.gold.org/api/goldprice/v13/chart/price/usd/grams/1699833600000,1794418427236?cache09092024=",
    "route": "fsapi.gold.org",
    "cached": false,
    "q": false,
    "params": {

    },
    "user": null,
    "response_size": 9515,
    "time_start": "2026-11-11 17:34:27",
    "time_stop": "2026-11-11 17:34:27",
    "mem_start": 1497456,
    "time": "0.039 secs",
    "mem_stop": 2072448,
    "mem_used": "561.52 KB",
    "size": "9.38 KB"
  },
  "chartData": {
    "USD": [
      [1699833600000, 62.0879],
      [1700006400000, 62.9576],
      [1700179200000, 63.6922],
```

Du kannst den `?cache`-Parameter entfernen. Beachte, dass der Workaround sich ändern kann, wenn die Website ihre Struktur oder Datenabrufmethode aktualisiert.

Diese URL liefert JSON-Daten von Goldpreisen zwischen zwei Daten, ausgedrückt als Unix-Timestamps (Anzahl der Millisekunden seit dem 1. Januar 1970), zum Beispiel 1693853240038 und 1709582076959. Du kannst diese Timestamps einfach in lesbare Daten umwandeln und umgekehrt über die [Epoch Converter](https://www.epochconverter.com/)-Website. Glücklicherweise kann Portfolio Performance nativ mit diesen Daten arbeiten.

- 1699833600000: Montag, 13. November 2023
- 1794268800000: Dienstag, 10. November 2026

Natürlich möchtest du die Goldpreise bis heute, nicht bis zum 10. November 2026. Das Weglassen des zweiten Parameters erledigt das. Also zeigt folgende URL die Goldpreise vom 4. September 2023 bis heute (beachte das Komma am Ende):

- Feed-URL: `https://fsapi.gold.org/api/goldprice/v11/chart/price/eur/gram/1699833600000,`
- Pfad zum Datum: $.chartData.EUR[*].[0]
- Pfad zum Schlusskurs: $.chartData.EUR[*].[1]

Um das Datum und den Preis zu extrahieren, brauchst du den JSON-Pfad (siehe Abbildung 4 unten).

Abbildung: Kursfeed JSON-Provider mit Feed-URL und Pfad zu Datum und Schlusskurs. {class=pp-figure}

![](./images/gold-PP-JSON-path.png)

!!! Hinweis
    Achte auf den gewünschten Zeitraum

## Weltbank (Monatsdurchschnitte)

Für eine langfristige Sicht veröffentlicht die Weltbank monatliche Rohstoffpreise in ihrem sogenannten [Pink Sheet](https://www.worldbank.org/en/research/commodity-markets) (Commodity Markets data), einschließlich Gold, Silber, Platin und Palladium in USD pro Feinunze seit 1960. Jeder Wert ist der Durchschnitt der täglichen London-Fixings des jeweiligen Monats.

Der zugrunde liegende Preis ist derselbe London Bullion Market-Benchmark, der im [LBMA-Abschnitt](#london-bullion-market-association-lbma) oben beschrieben wird. Der Kompromiss ist die Auflösung: Dies sind Monatsdurchschnitte, keine täglichen Kurse – perfekt geeignet für einen jahrzehntelangen Chart oder eine langfristige Asset-Allokation, nicht für die Verfolgung des letzten Fixings. Beachte auch die Veröffentlichungsverzögerung: Die aktuelle Datei läuft bis zum letzten vollständigen Monat.

Eine bequeme, maschinenlesbare Möglichkeit, die Serie zu erhalten, ist der CSV-Mirror im [datasets/gold-prices](https://github.com/datasets/gold-prices)-Repository auf GitHub:

`https://raw.githubusercontent.com/datasets/gold-prices/master/data/monthly.csv`

Die Datei ist eine einfache Zwei-Spalten-Liste; die monatlichen Werte ab 1960 stammen vom World Bank Commodity Markets Portal, während die älteren Werte bis zurück zu 1833 auf historischen Aufzeichnungen von Timothy Green basieren. Eine `annual.csv` mit Jahresdurchschnitten ist ebenfalls verfügbar.

```
Date,Price
1833-01,18.930
1833-02,18.930
...
2026-10,4105.000
```

Da dies eine statische Datei und keine API ist, kann sie nicht direkt als Kursfeed verwendet werden. Lade die CSV-Datei herunter und [importiere sie](../reference/file/import/csv-import.md#importieren-einer-csv-datei) in Portfolio Performance, wobei du `Date` dem Datum (Format `yyyy-MM`) und `Price` dem Schlusskurs zuordnest. Importiere sie einmal für die langfristige Historie und kombiniere sie mit einem der täglichen Kursfeeds aus den obigen Abschnitten für die letzten Monate.

## Abgleich der Quellen mit einem Gold-ETC

Die obigen Preisquellen sind sehr unterschiedlicher Natur: ein täglicher Referenzpreis einer Branchenvereinigung (gold.org), ein Händler-Ankaufspreis (EdelKurs) und ein Monatsdurchschnitt (Weltbank). Eine praktische Methode, sie zu validieren, ist der Vergleich mit einem Exchange Traded Commodity (ETC): ein börsengehandeltes Wertpapier, das vollständig durch physisches Gold gedeckt ist, wie der [iShares Physical Gold ETC](https://www.ishares.com/uk/individual/en/products/258441/ishares-physical-gold-etc) (ISIN `IE00B4ND3602`). Anders als Aktien von Goldminenunternehmen folgt er dem Metall selbst, und er kann in Portfolio Performance einfach als reguläres Wertpapier mit seinem üblichen Ticker hinzugefügt werden.

Abbildung: Vergleich der drei Datenquellen für Goldpreise. {class=pp-figure}

![](./images/comparison-gold-prices.png)

Da die drei Serien in verschiedenen Währungen und Einheiten angegeben werden, vergleiche die täglichen *Prozentänderungen* statt der absoluten Werte:

1. Füge den ETC als Wertpapier in Portfolio Performance mit seinem Börsen-Ticker hinzu.
2. Erstelle den `gold.org` JSON Kursfeed ab dem [1. Januar](https://www.epochconverter.com/), z. B. `https://fsapi.gold.org/api/goldprice/v13/chart/price/usd/grams/1767225600000,`.
3. Füge den EdelKurs-Ankaufspreis eines 1 oz-Produkts hinzu, z. B. `https://edelkurs.de/Kursdaten/Gold_Kruger.json`.
4. Stelle alle drei Wertpapiere ab demselben Datum dar. Wenn die Kurven innerhalb weniger Zehntel Prozent pro Tag synchron laufen, bestätigen sich die Quellen gegenseitig.

!!! Hinweis
    Erwarte einige kleine Abweichungen: Ein ETC handelt kontinuierlich an der Börse, während die anderen Quellen einen täglichen Preis veröffentlichen; der ETC-Preis hinkt dem Metall leicht nach aufgrund seiner laufenden Kosten (die [Total Expense Ratio](https://www.ishares.com/uk/individual/en/products/258441/ishares-physical-gold-etc) beträgt 0,12 % pro Jahr, abgezogen von der Golddeckung); und ein Händler-Ankaufspreis liegt unter dem Marktpreis um die Händlermarge.
