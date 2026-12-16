---
title: Einstellungen
---
Es gibt zwei verschiedene Bereiche innerhalb der Portfolio Performance-Software, in denen du die Benutzeroberfläche (UI) und das Gesamtverhalten des Programms anpassen kannst: (1) das Menü `Ansicht > Einstellungen` und (2) das Menü `Hilfe > Preferences` (Windows) oder das Menü `Portfolio Performance > Einstellungen` (Mac). 

!!! Hinweis
    Beachte, dass die Option auf Windows `Preferences` heißt und sich im `Hilfe`-Menü befindet. Auf macOS heißt sie `Einstellungen` und befindet sich im Anwendungs-Menü. Die Menüleiste auf Windows und Mac unterscheidet sich leicht. Auf macOS befindet sich die Menüleiste immer ganz oben auf dem Bildschirm. Zusätzlich haben Mac-Programme zwei zusätzliche Menüs: das Apple-Menü () oben links und das Anwendungs-Menü (z. B. `Portfolio Performance`), das als zweites Menü von links erscheint.

Abbildung: Die allgemeine Option des Menüs Ansicht > Einstellungen. {class=align-right style="width:50%"}

![](images/settings-general.png)

Die `Einstellungen` aus dem Anwendungs-Menü (macOS) oder Hilfe-Menü (Windows) haben systemweite Auswirkungen und gelten für alle Portfolios, die von Portfolio Performance verwaltet werden. Im Gegensatz dazu betreffen die `Einstellungen` aus dem Ansicht-Menü nur das Portfolio, in dem sie vorgenommen wurden.

Das globale Einstellungsfenster verfügt über eine linke Seitenleiste, wie in Abbildung 1 dargestellt, die weiter in sieben Untermenüs unterteilt ist: `Allgemein`, `Darstellung`, `Kalender`, `API-Keys`, `Proxy`, `Experimentelle Funktionen` und `Updates`. 

## Allgemein

Durch Auswahl des Menüpunkts `Allgemein` in der Seitenleiste des `Einstellungsdialogs` (siehe Abbildung 1) werden dir zwei Optionen angezeigt: 

- `GUI-Einstellungen neben Portfolio-Performance-Datei speichern`: Die Einstellungen der grafischen Benutzeroberfläche (GUI) wie die Breite von Spalten oder die Größe von Fenstern werden in einer separaten Datei gespeichert. Diese Datei befindet sich (1) im selben Ordner wie die Portfolio-Datei (wenn die Option aktiviert ist). Der Name der Datei ist <span style="font-variant: small-caps;">[name-of-portfolio].settings</span>; z. B. `demo-portfolio-03.settings`. Oder (2), wenn die Option nicht aktiviert ist, in einem Unterordner des Workspace-Ordners der Portfolio Performance-Anwendung. Der Name ist eine eindeutige zufällige Zeichenkette mit der Erweiterung "txt", z. B. `prf_c4c742f0f7312d48355beadb57dc4a09.txt`. Diese Datei ist standardmäßig unsichtbar. du findest die Datei in einem Unterordner `.metadata\\.plugins\\name.abuchen.portfolio.ui` des Workspace-Ordners:

        - macOS: `~/Library/Application Support/name.abuchen.portfolio.product/workspace`
        - Windows: `%LOCALAPPDATA%\PortfolioPerformance\workspace`
        - Linux: `~/. PortfolioPerformance/workspace`

    Der Speicherort deiner Einstellungsdatei ist kritisch, wenn du dein Portfolio auf einen anderen Computer überträgst. Wenn die Einstellungsdatei neben der Quell-Portfolio-Datei gespeichert ist, wird der Prozess vereinfacht; du musst nur beide Dateien an den neuen Ort kopieren. Wenn die Einstellungsdatei jedoch innerhalb des Workspace-Ordners gespeichert ist, wird sie bei der Installation der Portfolio Performance-Anwendung auf dem neuen Computer nicht automatisch neu erstellt. In diesem Fall musst du die Datei manuell vom alten Computer kopieren und an den entsprechenden Ort auf dem neuen Computer einfügen, um eine korrekte Konfiguration sicherzustellen.

- `SWTChart-Bibliothek für Kreisdiagramme`: In bestimmten Betriebssystemen, wie Linux, ist die Aktivierung dieser Option erforderlich, um Kreisdiagramme korrekt anzuzeigen.

### Kurs-Updates

`Kurse nach dem Öffnen einer Datei automatisch aktualisieren`: Jedes Wertpapier kann eine externe Datenquelle zum [Herunterladen historischer Kurse](../../how-to/downloading-historical-prices/index.md) haben. du kannst den Download-Prozess manuell über das [Online-Menü](../online.md) starten oder die Option aktivieren, historische Kurse automatisch beim Öffnen des Portfolios herunterzuladen.

`Sicherheitspreise periodisch aktualisieren`: Wenn aktiviert, wird der neueste Preis alle 30 Minuten und ältere historische Kurse alle 6 Stunden heruntergeladen. Diese Werte sind fest codiert (siehe Quellcode im Modul name.abuchen.portfolio.ui/src/name/abuchen/portfolio/ui/editor/ClientInput.java).

`Update-Modus`: Um den Update-Prozess zu beschleunigen, kannst du die Anzahl der zu aktualisierenden Wertpapiere begrenzen. Optionen umfassen alle aktiven Wertpapiere (bei denen das Attribut `Aktiv` gesetzt ist) oder alle gekauften (gehaltenen) Wertpapiere. Wenn du [Watchlists](../file/new.md#watchliste) in deinem Portfolio definiert hast, kannst du das Update auch auf die Wertpapiere einer bestimmten Watchlist beschränken.

### Voreinstellungen

Es gibt nur eine Voreinstellung, die konfiguriert werden kann, nämlich die Zeitangabe für neu eingegebene Daten, wie die Zeit einer Kauftransaktion. Die Standard-Einstellung ist `Beginn des Tages` (= `00:00`). Alternativ kannst du `Aktuelle Zeit` wählen, was die Zeit von deiner Computeruhr für neue Einträge verwendet.

### Backups

Abbildung: Einstellungen für das Backup der Datendateien. {class=align-right style="width:40%"}

![](images/settings-backup.png)

Die erste Option ermöglicht ein automatisches Backup deines Portfolios, das eine Kopie erstellt, kurz bevor die vorherige Version mit der aktuellen überschrieben (gespeichert) wird. Dies dient als Schutz, falls du versehentlich Elemente in deinem Portfolio änderst und auf den vorherigen Zustand zurückkehren musst.

du hast drei Möglichkeiten für den Backup-Speicherort:

- `Neben Datendatei`: Das Backup wird im selben Ordner wie das Original-Portfolio gespeichert, mit dem Text `.backup` am Namen angehängt; z. B. `myPortfolio.backup.xml`.
- `Ausgewähltes Verzeichnis`: Das Backup wird im Ordner neben "Backup-Speicherort" gespeichert. Dies kann ein völlig anderes Verzeichnis oder Laufwerk sein. Verwendest du die Durchsuchen-Schaltfläche, um das appropriate Verzeichnis auszuwählen (siehe Abbildung 2).
- `Verzeichnis neben Datendatei`: Das Backup wird in einem Ordner auf derselben Ebene wie die Portfolio-Datei gespeichert. Der Name des Ordners wird unten angegeben (z. B. `backups`, wie in Abbildung 2 gezeigt); die Durchsuchen-Schaltfläche ist jedoch deaktiviert.

!!! Hinweis
    Tatsächlich erstellt die Aktivierung der Backup-Option eine Datei wie `myPortfolio.backup-after-open.xml` direkt nach dem Öffnen deines Portfolios. Diese Datei enthält den Zustand deines Original-Portfolios vor Änderungen.

- `Autosave-Kopie alle X Minuten`: du kannst die Anzahl der Minuten im angegebenen Textfeld festlegen. Mit dieser aktivierten Option wird der aktuelle Zustand der Portfolio-Datei automatisch alle X Minuten gespeichert. Jede vorhandene Autosave-Datei wird überschrieben. Um diese Funktion zu deaktivieren, gibst du null (0) Minuten ein. Die Autosave-Datei wird `[name-of-portfolio].autosave.[extension]` benannt und im selben Ordner wie das Original-Portfolio gespeichert.

## Darstellung

- `Indirekte Notierung für Wechselkurse verwenden`: Jedes Portfolio hat eine einzelne Basiskur, die bei der [Erstellung des Portfolios](../../getting-started/create-portfolio.md) festgelegt und später in der [Vermögensaufstellung](../view/reports/statement/index.md)-Ansicht angepasst werden kann. Bei Transaktionen in einer Fremdwährung (fremd relativ zur Basiskur) muss ein Wechselkurs angewendet werden. Bei indirekter Notierung gibt der Wechselkurs an, wie viel Fremdwährung benötigt wird, um eine Einheit der Basiskur zu kaufen. Bei direkter Notierung wird angegeben, wie viel Basiskur benötigt wird, um eine Einheit der Fremdwährung zu erwerben.

    Zum Beispiel, wenn deine Basiskur EUR ist, würde der Wechselkurs mit USD wie folgt dargestellt:

    - **Indirekte Notierung**: 0,9321 USD/EUR (eine Einheit der Basiskur erfordert 0,9321 Einheiten der Fremdwährung)
        
    - **Direkte Notierung**: 1,0729 EUR/USD (1,0729 Einheiten der Basiskur werden für eine Einheit der Fremdwährung benötigt)

- `Währungscode für Geldwerte immer anzeigen`: Wenn diese Option nicht aktiviert ist, zeigt Portfolio Performance den Währungscode (z. B. USD) nur an, wenn die Währung von der Basiskur abweicht, was eine sauberere und weniger überladene Ansicht ergibt.
- `"p.a." zu annualisierten Renditen hinzufügen`: Die Interne Rendite (IRR) ist per Definition eine annualisierte Rendite. Die True-Time Weighted Rate of Return (TTWROR) wird pro Berichtszeitraum berechnet (und daher möglicherweise nicht annualisiert). Die Aktivierung dieser Option fügt konsequent das Suffix "p.a." hinzu, um anzugeben, wann die Rendite annualisiert ist.

### Sprache

Abbildung: Einstellungen für Sprache, Land und Java-Locale. {class=align-right style="width:30%"}

![](images/settings-language.png)

Über das Sprach-Dropdown-Menü kannst du die Sprache der Benutzeroberfläche der Portfolio Performance-Software ändern, wie Menüs und Dialoge. Dreizehn verschiedene Sprachen sind verfügbar: Deutsch, English, Español, Français, Italiano, Nederlands, Português, čeština, русский, Slovenská, Polskie, 中文, Dansk, Türk, Tiếng Việt, Català und Suomi.

Die ausgewählte Sprache beeinflusst auch die verfügbaren Länderoptionen. Zum Beispiel wird Niederländisch in sieben Ländern gesprochen: Aruba, Belgien, Karibische Niederlande, Curaçao, Niederlande, Sint Maarten und Suriname.

Wenn Englisch als UI-Sprache ausgewählt wird, können mehrere Länder ausgewählt werden, einschließlich einer Option für Europa und Welt. Die Kombination aus Sprache und Land bestimmt die Java-Locale. Zum Beispiel ergibt die Auswahl der Sprache "Niederländisch" und des Landes "Belgien" die Java-Locale "nl_BE". Die Wahl von "English" und "Europe" ergibt die Java-Locale "en_150".

Die Java-Locale ist verantwortlich für die Formatierung von Daten, Währung, Dezimal- und Gruppierungstrennzeichen sowie den ersten Tag der Woche. Zum Beispiel erzeugt die Kombination von Englisch und Belgien die Java-Locale "en_BE", die ein Datum wie "03 Oct 2024 15:49" (englische Sprache, aber belgische Notation) mit Montag als ersten Tag der Woche, ein Komma (,) als Dezimaltrennzeichen und einen Punkt als Gruppierungssymbol anzeigt.

Die Kombination von Englisch und den Vereinigten Staaten (en_US) ergibt ein Datumsformat wie "Jul 3, 2024, 3:49 PM" mit Sonntag als ersten Tag der Woche und ein Zahlenformat wie 12,345.67.

### Theme

Abbildung: Theme-Einstellungen - Beispiel für Light vs Dark Theme. {class=pp-figure}

![](images/settings-theme.svg)

Im Abschnitt `Einstellungen > Theme` kannst du entweder ein Light- oder Dark-Theme wählen (siehe Abbildung 4) oder dich für die System-Einstellung entscheiden. Wenn du die automatische Option wählst, bestimmt die Systemuhr, ob das Light- oder Dark-Theme angewendet wird.

Die Standard-Schriftgröße ist auf 11 Pixel eingestellt, aber du kannst sie nach deiner Präferenz anpassen, mit Optionen von 8 bis 20 Pixel.

Mit dem Standard-Farbschema werden positive Werte in Grün und negative Werte in Rot angezeigt. Dies funktioniert jedoch nicht gut für Menschen mit Farbsehstörungen. Darüber hinaus steht in Asien Rot für positive Werte. In den Einstellungen kannst du zwischen drei Farbschemas wählen: `Grün/Rot` (Standard), `Blau/Orange` und `Asien` (Rot für Gewinne / Grün für Verluste).

### Formatierung

In diesem Abschnitt kannst du die Anzeige-Genauigkeit für die Anzahl der Aktien (Standard = auf 1 Dezimalstelle gerundet) und die Anzeige-Genauigkeit für berechnete Kurse (Standard = 2) anpassen. Beachte, dass die Änderungen nur bei Dezimalzahlen (die auf die angegebene Anzahl von Dezimalstellen gerundet werden müssen) in schreibgeschützten Ansichten wie der Vermögensaufstellungs-Ansicht sichtbar sind. Auf Eingabeformularen, wie einem Kauf-Eingabeformular, kannst du weiterhin eine genauere Zahl mit zusätzlichen Dezimalstellen eingeben.

## Kalender

Ein Kalender gibt die Feiertage (deiner Börse) oder die Nicht-Handelstage für ein ausgewähltes Jahr an. Kalender spielen eine wesentliche Rolle in Berechnungen, bestimmten Diagramm-Ansichten und Sparplänen innerhalb von PP. Zum Beispiel, wenn das Startdatum eines monatlichen [Sparplans](../view/accounts/investment-plans.md) auf einen Feiertag fällt, wird die Transaktion auf den nächsten Arbeitstag verschoben.

Portfolio Performance bietet 14 verschiedene Börsenkalender. Dazu gehören die Australian Stock Exchange (ASX), Euronext, deutsche Börsen (DE), IBOV Sao Paulo Stock Exchange (Brasilien), ISE Italian Stock Exchange (ISE), London Stock Exchange (LSE), Moscow Exchange (MICEX-RTS), New York Stock Exchange (NYSE), Santiago Stock Exchange (SSE), Swiss Exchange (SIX), Toronto Stock Exchange (TSE) und Vienna Stock Exchange (VSE). Es gibt auch 4 weitere generische Kalender:

- (Keiner): Jeder Tag des Jahres, vom 1. Januar bis 31. Dezember, wird als Handelstag betrachtet.
- Standardkalender: Definiert sieben quasi-universelle Feiertage, wie Neujahr.
- Erster des Monats: Dieser Kalender markiert jeden ersten des Monats, z. B. 1. Jan, 1. Feb, ... als Handelstag, alle anderen Tage ausgeschlossen. Dieser Kalender kann in Kombination mit dem [Berichtszeitraum](../../concepts/reporting-period.md) verwendet werden, um einen Zeitraum zu definieren, der am ersten des Monats beginnt.
- TARGET2 (Eurozone-Bankentag): Feiertage für das Trans-European Automated Real-time Gross settlement Express Transfer (TARGET), ein System, das europäischen Banken ermöglicht, Geld sofort untereinander zu übertragen.

Wenn du einen Kalender aus der Dropdown-Liste auswählst, werden die entsprechenden Feiertage für den gewählten Kalender und das Jahr angezeigt.

!!! Hinweis
    Änderungen an den Kalendereinstellungen werden erst nach einem Neustart des Portfolio Performance-Programms wirksam.

## API-Keys

Eine API (Application Programming Interface) ist eine Reihe von Regeln und Protokollen, die verschiedenen Software-Anwendungen die Kommunikation miteinander ermöglicht. Ein API-Key ist ein eindeutiger Identifikator, der zur Authentifizierung eines Benutzers bei einer API verwendet wird. API-Keys werden verwendet, um die Nutzung der API zu verfolgen und zu kontrollieren, Missbrauch zu verhindern und Zugang zu bestimmten Diensten oder Daten bereitzustellen; siehe [Herunterladen historischer Kurse](../../how-to/downloading-historical-prices/index.md) für einige Beispiele.

Zum Beispiel ist Alpha Vantage eine beliebte API, die Zugang zu Finanzdaten bietet. Um die Alpha Vantage API zu nutzen, musst du dich zunächst auf ihrer Website registrierst und einen API-Key erhältst. Dann kannst du eine HTTP-Anfrage wie `https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=AAPL&apikey=your_api_key` stellen. Um wiederholte Eingabe deines API-Keys zu vermeiden, kannst du ihn im Einstellungen-Bereich speichern.

## Proxy

Das Herunterladen historischer Kurse erfordert den Zugriff auf einen externen Webserver wie Yahoo Finance. Die Verwendung eines Proxy-Servers kann deine IP-Adresse verbergen und deine Online-Aktivität anonymisieren. In einer Unternehmensumgebung werden Proxies oft verwendet, um Internet-Nutzungsrichtlinien durchzusetzen, Mitarbeiteraktivitäten zu überwachen und die Einhaltung regulatorischer Anforderungen sicherzustellen.

## Experimentelle Funktionen

`Experimentelle Funktionen aktivieren`: Diese Funktion ist nur für Entwickler oder "mutige" Benutzer gedacht, die neue experimentelle Funktionen testen möchten, wie ein neues Dateiformat.

## Updates

Portfolio Performance wird regelmäßig gepflegt und aktualisiert. Um manuell nach Updates zu suchen, kannst du die [Homepage](https://www.portfolio-performance.info/en/) besuchen. Die Versionsnummer (z. B. 0.74.0) wird über den Download-Links angezeigt. Zusätzlich findest du die [neueste Version](https://github.com/portfolio-performance/portfolio) auf GitHub.

Durch Aktivierung der Option `Beim Start nach Updates suchen` im Einstellungen-Bereich wird Portfolio Performance automatisch die neueste Version (falls erforderlich) beim Start prüfen, herunterladen und installieren. Der Update-Prozess wird von der URL `https://updates.portfolio-performance.info/portfolio` durchgeführt.

Auf Mac findest du diese Option im App-Menü Portfolio Performance.