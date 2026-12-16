---
title: Dashboard
---
Ein Dashboard ist eine konfigurierbare Ansicht, die Performancedaten in einem einseitigen Berichtformat zusammenfasst. Du kannst das Standard-Performance-Dashboard über das Menü `Ansicht > Berichte > Performance` oder über die Seitenleiste aufrufen. Es enthält drei Spalten mit wichtigen Performance- und Risikoindikatoren. Ein Dashboard kann jedoch viel komplexer sein; siehe zum Beispiel Abbildung 1.

Abbildung: Jahresübersicht-Dashboard.{class=pp-figure}

![](images/performance-dashboard.svg)

Du kannst ein neues (leeres) Dashboard erstellen, indem du auf das Symbol `Neues Dashboard` links neben dem Berichtszeitraum klickst (siehe Abbildung 1). Du kannst zwischen einem leeren Dashboard, Kennzahlen (= das Standard-Performance-Dashboard) und Erträgen wählen (siehe Abbildung 2). Um ein Dashboard aus dem Menü zu entfernen, klicke auf den Pfeil neben dem Namen und wähle `Löschen`. Du kannst das Dashboard an die erste Stelle der Liste setzen, umbenennen oder das ausgewählte Dashboard duplizieren.

Abbildung: Ein neues Dashboard erstellen. {class=align-right style="width:30%"}

![](./images/dashboard-add-new.png)

Ein Dashboard enthält eine oder mehrere Spalten; das Dashboard in Abbildung 1 enthält 6 Spalten. Die Grenzen der Spalten sind nicht sichtbar. Eine Spalte löschst du per Rechtsklick in die (leere) Fläche. Eine neue Spalte fügst du über das Zahnrad-Symbol oben rechts hinzu, mit dem du das Dashboard konfigurierst. Wenn bereits mindestens eine Spalte vorhanden ist, kannst du auch in einen Spaltenbereich rechtsklicken und `Neue Spalte links`, `Neue Spalte rechts` oder `Spalte duplizieren` wählen (siehe Abbildung 5). Mit `Spaltenbreite` kannst du die Breite der ausgewählten Spalte schrittweise erhöhen oder verringern. Natürlich beeinflusst dies die Breite der anderen Spalten, da die Gesamtbreite des Fensters gleich bleibt. Mit der Option `Auf alle anwenden` kannst du den Berichtszeitraum und die Datenreihe für alle Widgets im Dashboard festlegen.

Jede Spalte kann mehrere konfigurierbare Widgets enthalten: Datenblöcke, die aus einer Beschriftung und einem numerischen Wert oder einem Diagramm bestehen; z. B. Absolute Veränderung oder ein Performance-Chart. Ein Rechtsklick auf eine *leere Stelle* in einer Spalte ermöglicht die Verwaltung der Widgets, z. B. das Hinzufügen eines Widgets. Ein Rechtsklick auf die *Widget-Beschriftung* ermöglicht die Verwaltung des spezifischen Widgets; z. B. die Änderung der Datenreihe oder des Berichtszeitraums.

Widgets sind ein sehr mächtiges Werkzeug, um das Dashboard nach deinen Wünschen anzupassen. Eine ausführliche Einführung bietet ein [YouTube-Video von Finanzkoch](https://youtu.be/_-9iC7UqLsw) (auf Deutsch gesprochen, englische Untertitel sind möglich). Eine [Liste mit schönen Dashboards](https://forum.portfolio-performance.info/t/beispiele-fur-auswertungen-grafiken-und-berichte/5367/118) von anderen Anwendern findest du im Forum. Das Menü `Neues Widget` zeigt ein Untermenü mit sechs Kategorien von Widgets (siehe Abbildung 3). Nachfolgend findest du eine Beschreibung jedes Widgets. Ein Rechtsklick auf die Widget-Beschriftung zeigt ein Kontextmenü. Die meisten Widgets bieten Optionen wie `Beschriftung bearbeiten`, `Löschen` und `Höhe`. Du kannst Widgets innerhalb und zwischen Spalten per Drag & Drop verschieben. Drücke die STRG-Taste (Windows), um zu duplizieren statt zu verschieben.

Abbildung: Neues Widget-Menü mit Übersicht aller verfügbaren Widgets. {class=pp-figure}

![]()

``` mermaid
graph TD
    A[Neues Widget] --> B(1. Allgemein);
    A --> C(2. Vermögensübersicht);
    A --> D(3. Performance-Widgets);
    A --> E(4. Risikoindikatoren);
    A --> F(5. Erträge);
    A --> G(6. Trades);

    %% Optional: eine beschreibende Überschrift/Form für die Hauptkategorie
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#ccf,stroke:#333
    style C fill:#ccf,stroke:#333
    style D fill:#ccf,stroke:#333
    style E fill:#ccf,stroke:#333
    style F fill:#ccf,stroke:#333
    style G fill:#ccf,stroke:#333
```
### 1. Allgemein
 - *Überschrift*: Ein einzeiliges Textfeld.
 - *Beschreibung*: Ein mehrzeiliges Textfeld mit kleinerer Schrift.
 - *Aktuelles Datum*: Der Text "Aktuelles Datum", gefolgt vom Systemdatum des Computers in der Sprache und dem Format, das unter Hilfe > Einstellungen > Darstellung > Sprache festgelegt ist.
 - *Einklappbarer Bereich*: Nach der Erstellung kannst du andere Widgets in diesen Bereich per Drag & Drop ziehen. Klicke auf das ▼-Symbol (Pfeil nach unten), um die Inhalt-Widgets anzuzeigen. Klicke auf das ▶-Symbol (Pfeil nach rechts), um den Inhalt zu verbergen.
  
 - *Wechselkurs*: Ein Wechselkurs im Format XXX/YYY Nummer. Rechtsklick, um den spezifischen Wechselkurs auszuwählen, z. B. EUR/USD.
  
 - :material-chart-box-outline:*Handelsaktivität*: Ein Diagramm, bei dem die Zeit (pro Jahr und pro Monat) auf der X-Achse dargestellt wird, während die Anzahl der Trades auf der Y-Achse repräsentiert wird. Mit dem Kontextmenü kannst du die Y-Achse hinzufügen oder entfernen, den Berichtszeitraum ändern (standardmäßig wird der Zeitraum des Dashboards verwendet) oder den Handelstyp ändern (standardmäßig Kauf, Verkauf, Einlieferung und Auslieferung) und den Filter (standardmäßig das gesamte Portfolio).
  
 - *Wertpapiere: Limitkurs überschritten*: Du kannst einen Limitkurs pro Wertpapier in den Stammdaten festlegen ([siehe Anleitung](../../../view/securities/all-securities.md#hauptbereich-liste-alle-wertpapiere)). Wenn der aktuelle Kurs (Stand heute; unabhängig vom Berichtszeitraum) des Wertpapiers den Limitkurs überschreitet, werden der Name des Wertpapiers, der aktuelle Kurs und der Limit angezeigt, sowie Anteile mit Daten `nur in der Vergangenheit` oder `nur in der Zukunft`.
  
 - *Wertpapiere: Datum erreicht*: Wie beim Limitkurs (siehe oben) kannst du ein "spezielles" Datum einem Wertpapier als zusätzliches Attribut zuordnen. Dieses Widget zeigt den Text `Wertpapiere: Datum erreicht (xxx)`, wobei xxx die Anzahl der Wertpapiere darstellt, für die das heutige Datum das für das Wertpapier festgelegte Datum überschreitet. Zusätzlich wird eine Liste von Namen und Daten angezeigt. Diese Liste kann aus dem Kontextmenü sortiert werden.

 - *Wertpapiere: Ereignisse*: Ein Ereignis ist eine Art Notiz, die einem bestimmten Wertpapier an einem bestimmten Datum zugeordnet werden kann, wie Aktiensplit, Dividendenzahlung und Notiz. Dieses Widget zeigt das Ereignisdatum, den Typ, den Namen des Wertpapiers und eine Beschreibung des Ereignisses.
  
 - *Wertpapiere: Aktueller Kurs*. Dies ist ein einzeiliges Widget mit dem aktuellen Kurs eines Wertpapiers; das aus dem Kontextmenü ausgewählt werden kann. Die Beschriftung erwähnt den Namen des ausgewählten Wertpapiers.

- Wertpapier: Abstand zum ATH: Die Differenz zwischen dem aktuellen Kurs und dem All Time High (ATH)-Kurs des Wertpapiers, gemessen in %. Das Wertpapier sollte über das Kontextmenü angegeben werden.

 - *Website*: Ein Textfeld mit dem Inhalt einer Website; angegeben durch eine URL im Kontextmenü. Anker sind erlaubt; zum Beispiel `https://help.portfolio-performance.info/en/concepts/performance/#the-money-weighted-rate-of-return`. Die Höhe des Widgets kann über das Kontextmenü erhöht werden.

- Vertikale Trennung: Dieses Widget erzeugt ein unsichtbares Rechteck, das Platz belegt. Es wird verwendet, um Widgets visuell (vertikal) zu trennen. Wenn du mit der Maus über das Widget hoverst, wird seine Beschriftung angezeigt. Mit Rechtsklick kannst du die Höhe ändern.


### 2. Vermögensübersicht

Alle Widgets, außer den letzten drei, sind einzeilige Text-Widgets. 

- *Gesamt*: Der Marktwert des Assets am Ende des Berichtszeitraums. Das Asset und der Berichtszeitraum können über das Kontextmenü festgelegt werden.

- *Absolute Veränderung*, *Delta (für Berichtszeitraum)*, *Delta (seit erster Transaktion)*: [siehe oben](./index.md#absolute-veranderung) für die Definition dieser Begriffe.

- *Performance-neutrale Transfers*: Zeigt die Summe der performance-neutralen Transfers im ausgewählten Haltezeitraum; diese Transfers werden unter [Ansicht > Berichte > Performance > Berechnung](./calculation.md#hauptbereich) erklärt.

- *Monetäre performance-neutrale Transfers*: Zeigt eine Tabelle mit allen performance-neutralen Transfers. Die Werte sind nach Jahr und Monat aufgeschlüsselt.

- *Investiertes Kapital (für Berichtszeitraum)* und *Investiertes Kapital (seit erster Transaktion)*: Das investierte Kapital in einem Aktienportfolio bezieht sich auf den Gesamtbetrag, der in das Portfolio investiert wurde.
- *FIRE-Berechnung*: Deine FIRE-Nummer ist der Zielbetrag an Ersparnissen und Investitionen, den du für finanzielle Unabhängigkeit / Frührente erreichen möchtest. Eine gängige Faustregel schätzt ihn als das 25-fache deiner gewünschten jährlichen Ruhestandskosten, basierend auf einer nachhaltigen 4%-Entnahmerate. In diesem Widget setzt du die FIRE-Nummer manuell. Die Zeit bis FIRE wird dann aus deinem aktuellen Nettovermögen, geschätzten monatlichen Ersparnissen und geschätzten jährlichen Renditen, monatlich verzinst, berechnet.

- *Verhältnis*: Dieses Widget berechnet das Verhältnis zwischen zwei Assets; zum Beispiel Anteil 1 / Gesamtes Portfolio.

- *Vermögensübersicht - Chart*: Dieses Widget erzeugt eine Mini-Version von [Ansicht > Berichte > Vermögensübersicht > Chart](../../reports/statement/statement-chart.md). Wenn mehrere Chart-Ansichten definiert sind, können sie über das Kontextmenü ausgewählt werden.

- *Vermögensübersicht - Positionen*: Kreisdiagramm, das eine Mini-Version von [Ansicht > Berichte > Vermögensübersicht > Positionen](../../reports/statement/holdings.md) ist.

- *Taxonomien*: Kreisdiagramm, das die proportionale Verteilung der Taxonomie-Kategorien illustriert. 

- *Taxonomien: Zielwert*: Zeigt zwei Kreisdiagramme mit der tatsächlichen und Zielzuordnung pro Kategorie der ausgewählten Taxonomie.

### 3. Performance-Widgets

Die ersten drei Widgets sind einzeilige Texte; sie repräsentieren die gängigen Performance-Indikatoren. 

- *True Time-Weighted Rate of Return (kumuliert)*, *True Time-Weighted Rate of Return (annualisiert)* und *Interner Zinsfuß (IRR)* sind die [bekannten](../../../../concepts/performance/index.md) einzeiligen Performance-Indikatoren. Die Datenreihe und der Berichtszeitraum können im Kontextmenü ausgewählt werden.

- *Performance-Berechnung*: Eine vollständig ausgeklappte Tabelle, ähnlich wie [Ansicht > Berichte > Performance > Berechnung](calculation.md); erstes Panel. Die Kategorien können nicht erweitert werden.

- *Top-Beiträger (Wert)*: Die Top 3 Wertpapiere mit der größten absoluten (positiven und negativen) Veränderung im Berichtszeitraum.

- *Top-Performer (TTWROR)*: Die Top 3 Wertpapiere mit der höchsten (positiven und negativen) [TTWROR](./index.md)-Performance im Berichtszeitraum.
  
- *Performance-Chart*: Dieses Widget erzeugt eine Mini-Version von [Ansicht > Berichte > Performance > Chart](../../reports/performance/performance-chart.md). Mit dem `Aggregation`-Kontextmenü kann die Detailstufe (täglich, wöchentlich, monatlich, quartalsweise oder jährlich) festgelegt werden.

- *Monatliche Renditen in einer Heatmap*: Eine Heatmap ist eine grafische Darstellung von Daten, die Farbcodierung verwendet, um die Performance verschiedener Aktien in einem Portfolio zu visualisieren. Eine Heatmap besteht typischerweise aus einer Tabelle oder Matrix, wobei jede Zelle die monatliche Performance eines ausgewählten Assets repräsentiert. Die Farbe jeder Zelle entspricht der Performance dieser Aktie. 

- *Jährliche Renditen in einer Heatmap*: Jede Zelle in der Heatmap repräsentiert ein Jahr.

- *Portfolio-Steuersatz*: Das Verhältnis von Steuern / (realisierte und unrealisierte Kapitalgewinne + Erträge - Gebühren).
### 4. Risikoindikatoren

Die folgenden sechs Widgets sind einzeilige Text-Widgets, die gängige Risikoindikatoren repräsentieren. Siehe [den Anfang dieser Seite](index.md#maximaler-drawdown) für eine Erklärung von `Maximaler Drawdown`, `Aktueller Drawdown`, `Maximale Drawdown-Dauer`, `Volatilität` und `Semidevation`.

Die :material-chart-line: `Drawdown-Chart`-Option erstellt eine Widget-Version des Diagramms, wie in [Abbildung 1](./images/performance-mdd.svg) gezeigt.

Abbildung: Den risikofreien Ertrag aus dem Kontextmenü einstellen. {class=align-right style="width:30%"}

![](images/sharpe-set-risk-free.png)

Die `Sharpe-Ratio` ist eine finanzielle Kennzahl, die die Performance eines Portfolios im Vergleich zu einem risikofreien Asset misst, wobei das Risiko des Portfolios berücksichtigt wird. Sie wird berechnet, indem der risikofreie Ertrag vom Portfolioertrag, wie dem Internen Zinsfuß (IRR), subtrahiert und das Ergebnis durch die Standardabweichung des Portfolioertrags, ein Maß für seine Volatilität, dividiert wird.

Der risikofreie Ertrag ist standardmäßig auf 0% gesetzt, kann aber über das Kontextmenü angepasst werden, um den aktuellen risikofreien Zinssatz widerzuspiegeln (siehe Abbildung 4). Da die Ratio auf Volatilität basiert, sind vollständige historische Kurse erforderlich. Ohne vollständige Kurse kann die berechnete Volatilität unterschätzt werden.

### 5. Erträge

- *Transaktionsübersicht*: Eine Tabelle mit den monatlichen Erträgen, bestehend aus Dividenden, Zinsen oder beides einzeln. Das Jahr kann über einen Spin-Button oben im Widget angepasst werden.

- *Monetäre Erträge*: Eine Tabelle mit den monatlichen Erträgen. Das Jahr sollte über das Kontextmenü gesetzt werden.
- *Kommende Dividenden*: Eine Tabelle mit den kommenden Dividenden, sortiert nach Datum. Die Ex-Date und das Zahlungsdatum werden für jedes Wertpapier angezeigt, das im kommenden Monat eine Dividende hat. Die Daten werden von [DivvyDiary](https://divvydiary.com/en/settings) geladen, wenn das Wertpapier in deinem Portfolio eine ISIN hat und du einen DivvyDiary-API-Key in den [Einstellungen](../../../help/preferences.md) gespeichert hast. Du findest diese Informationen auch im Informationsbereich eines Wertpapiers unter dem [Ereignisse](../../../view/securities/all-securities.md#informationsbereich)-Tab.
- *Erträge pro Monat*, *Erträge pro Quartal* und *Erträge pro Jahr*: Grafische Darstellung (Balkendiagramm) der Erträge pro Monat, Quartal oder Jahr.
- *Erträge nach Taxonomie*: Grafische Darstellung (Ringdiagramm) der Erträge nach Taxonomie.

### 6. Trades

- *Anzahl der Trades mit Gewinn/Verlust*: Ein einzeiliges Widget, das die Gesamtzahl der Trades in grauer Farbe darstellt, zusammen mit einem nach oben zeigenden grünen Pfeil + Zähler für die Anzahl der Trades mit Gewinn und einem nach unten zeigenden roten Pfeil für die Anzahl der Trades mit Verlust.

- *Trades Gewinn/Verlust*: Der gesamte Nettowert der Trades im Berichtszeitraum. Grüne Farbe für Gewinne, rot für Verluste. Assets und Berichtszeitraum können über das Kontextmenü festgelegt werden.

- *Durchschnittliche Haltedauer*: Die durchschnittliche Haltedauer wird wie folgt berechnet: Alle Trades werden einbezogen, die irgendwann innerhalb des ausgewählten Berichtszeitraums im Portfolio waren. Die Haltedauer jedes Wertpapiers ist die Differenz zwischen Kauf- und Verkaufszeitpunkt. Für derzeit gehaltene Positionen wird ein sofortiger Verkauf angenommen. Das Positions-Gewicht wird aus dem Kaufpreis der Position relativ zur Gesamtzahl aller Kaufpreise berechnet. Die durchschnittliche Haltedauer ist die Summe der Produkte "Haltedauer x Prozent-Positions-Gewicht" über alle Positionen. Die Kennzahl kann in Tagen oder Jahren angezeigt werden.

- *Portfolio-Umschlagsrate*: Die Portfolio-Umschlagsrate misst, wie viel (in Geld) des Portfolios während des Haltezeitraums "ersetzt" wurde, als Anteil des durchschnittlichen Portfolio-Werts. Ein Umsatz von 100% bedeutet, dass das gesamte Geld, das in das Portfolio investiert wurde, seitdem ersetzt wurde.

- *Monatliche Investitionen*, *Monatliche Gebühren* und *Monatliche Steuern*: Eine Tabelle, die den Gesamtbetrag der Investitionen, Gebühren oder Steuern darstellt. Die Zeilen entsprechen den Jahren, während die Spalten die Monate repräsentieren, wobei jede Zelle eine monatliche Aufzeichnung innerhalb eines Jahres ist.

- *Portfolio-Gebührenssatz*: Das Verhältnis von Gebühren / (realisierte und unrealisierte Kapitalgewinne + Erträge).
- *Tatsächliche vs. Zielzuordnung*: Zeigt ein Balkendiagramm mit der tatsächlichen und Zielzuordnung pro Kategorie. Ein Linksklick auf das Diagramm zeigt ein Tooltip mit der Abweichung (Delta).
- *Allzeithoch*: Zeigt den höchsten Wert des Gesamtportfolios (oder einer alternativen Datenreihe).