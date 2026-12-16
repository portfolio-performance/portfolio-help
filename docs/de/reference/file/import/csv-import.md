---
title: Importieren einer CSV-Datei
---
# Importieren einer CSV-Datei

PortfolioPerformance führt dich mit einem Assistenten durch den Importvorgang, der aus drei Schritten besteht. In jedem Schritt musst du zusätzliche Angaben machen.

**Schritt 1**. Navigiere zunächst zum Menü `Datei > Importieren > CSV-Dateien (kommagetrennte Werte)`. Gehe in den passenden Ordner und wähle die gewünschte CSV-Datei aus. Standardmäßig zeigt der Dateityp-Filter nur Dateien mit der Endung `.csv` an. Um alle Dateitypen zu sehen, wähle im Dropdown-Menü `Alle Dateien (*.*)`. Alternativ kannst du das Kürzel `Cmd + I` (bzw. `Ctrl + I` unter Windows) verwenden, gefolgt vom Buchstaben `C`.

Eine CSV-Datei ist im Wesentlichen eine einfache Textdatei. Die erste Zeile enthält in der Regel die Namen der Felder (Spalten), getrennt durch ein Trennzeichen wie ein Komma. Die folgenden Zeilen enthalten die Daten, ebenfalls durch dasselbe Trennzeichen getrennt. Welche Felder erforderlich sind und in welchem Format, hängt von der Art des Imports ab. Die Spaltenüberschriften kannst du frei wählen; es empfiehlt sich jedoch, sie an die Feldnamen von PortfolioPerformance anzupassen, um die Zuordnung zu erleichtern (also jede Spalte dem entsprechenden Feld in PortfolioPerformance zuzuordnen).

Die in Tabelle 1 gezeigte Beispiel-CSV-Datei enthält fünf Felder (Spalten) und drei Datenzeilen, die sich für den Import von Wertpapieren in dein Depot verwenden lassen.

*Tabelle 1: Beispiel-Quelldaten für den Import von Wertpapieren.*
```
Ticker Symbol; ISIN; Security Name; Currency; Info
BAS; DE000BASF111; BASF; ; XETRA
NVDA; ; NVIDIA; USD; NASDAQ
```

In diesem Beispiel wird ein Semikolon (`;`) als Feldtrenner verwendet. In Europa werden Zahlen üblicherweise mit einem Komma als Dezimaltrenner geschrieben; daher wird in dieser CSV-Datei ein Semikolon als Marker verwendet. Beachte, dass für die NVIDIA-Aktie keine ISIN angegeben ist. Diese Datei wurde in Excel erstellt und mit UTF-8-Kodierung gespeichert. Grundsätzlich lässt sich eine solche Datei aber mit jedem Tabellenkalkulations- oder Textbearbeitungsprogramm erstellen. Beachte, dass die Endung `.csv` nicht zwingend erforderlich ist. PortfolioPerformance kann auch einfache Textdateien lesen, sofern der Dateityp-Filter auf `Alle Dateien (*.*)` gesetzt ist und die Struktur der in Tabelle 1 gezeigten entspricht.

In **Schritt 2** des Assistenten musst du zusätzliche Angaben machen, damit die CSV-Datei korrekt gelesen werden kann (siehe Abbildung 1).

Abbildung: Zusätzliche Angaben zur CSV-Datei.{class=pp-figure}

![](images/mnu-file-import-securities-step-2.png)

- *Nachrichtenleiste*: Zusätzliche Informationen werden in der Nachrichtenleiste oben angezeigt. Dort können beispielsweise optionale Felder aufgeführt sein, die in der CSV-Datei nicht enthalten sind.

    !!! Hinweis
        Obwohl das Feld `Currency` in der CSV-Datei vorhanden ist, scheint es von PortfolioPerformance nicht erkannt zu werden.

- *Art der Daten*: PortfolioPerformance unterscheidet zwischen 5 Importarten: `Konto-Transaktionen`, `Depot-Transaktionen`, `Wertpapiere`, `Historische Kurse` und `Wertpapierkonto` (siehe Abbildung 1). Diese Vorlagen werden weiter unten ausführlich behandelt. Wähle die passende Art über das Dropdown.

- *Trennzeichen*: PortfolioPerformance wählt wahrscheinlich das richtige Trennzeichen; im Fall von Tabelle 1 ein Semikolon. Du kannst aber manuell ein anderes Trennzeichen einstellen, z. B. Komma, Semikolon oder Tabulator.

- *Kodierung*: Manchmal erscheinen "seltsame" Zeichen in der Ausgabentabelle, was auf eine Unstimmigkeit zwischen der gewählten Kodierung und der Kodierung der Quelldatei hinweist. Es gibt zahlreiche Möglichkeiten, und die richtige Wahl hängt von der Anwendung ab, mit der die Datei erstellt wurde. Eine gute Wahl ist wahrscheinlich `UTF-8` oder `Windows-1250`.

- *Zeilen überspringen*: Deine CSV-Datei kann in den ersten Zeilen irrelevante Informationen enthalten, etwa zusätzliche Titel oder Metadaten. Mit dieser Option gibst du an, wie viele Zeilen am Anfang der Datei übersprungen werden sollen.

- *Erste Zeile enthält Kopfzeile*: Aktiviere diese Option, wenn die erste Zeile deiner CSV die Feldbezeichnungen enthält, wie in Tabelle 1.

- *Vorschautabelle mit Zuordnungsfeldern*: PortfolioPerformance muss die entsprechenden Spalten aus der CSV für seine internen Felder bestimmen. Erkennt PortfolioPerformance ein Feld, wird dies in der zweiten Zeile der Vorschautabelle mit der Meldung `>>> 'Feld'` angezeigt; andernfalls erscheint die Meldung `Hier doppelklicken`. Um eine Spalte einem internen Feld von PortfolioPerformance zuzuordnen, doppelklicke die zweite Zeile. Du kannst dann aus den verfügbaren Feldern wählen. Wenn du kein Feld zuordnen möchtest, wähle die Option `---`. PortfolioPerformance ignoriert diese Spalte dann. Um das Format einer Spalte zu ändern, z. B. das Datumsformat, doppelklicke den Namen in der zweiten Zeile.

- *Konfiguration speichern* (Zahnrad-Symbol): Um die aktuelle Zuordnung zu speichern, klicke auf das Zahnrad-Symbol rechts neben "Art der Daten". Es wird eine Liste der `Integrierten Konfigurationen` angezeigt, etwa comDirect, Consorsbank usw. Mit der Option `Aktuelle Konfiguration speichern` wird deine aktuelle Zuordnungskonfiguration als eigene Vorlage gespeichert. Diese Vorlage ist unter `Benutzerspezifische Konfigurationen` verfügbar. Du kannst Konfigurationen löschen, exportieren und importieren. Die Exportfunktion verwendet das JSON-Format.

**Schritt 3** ist abhängig von der gewählten Importart und kann mehrere Unterschritte umfassen. Beim Import historischer Kurse gibt es beispielsweise nur einen zusätzlichen Schritt (die Angabe des Wertpapiers, dem die historischen Preise zugeordnet werden). Bei allen anderen Importarten musst du mehrere zusätzliche Angaben machen, etwa das Wertpapierkonto und das Girokonto.

### 1. Import von Wertpapieren

Mit diesem Importtyp kannst du neue Wertpapiere aus einer CSV-Datei erstellen. Du kannst acht Felder importieren (siehe Tabelle 2). Es gibt keine Pflichtfelder; ***allerdings*** muss mindestens ein identifizierendes Feld vorhanden sein. Wenn keines der Felder `ISIN`, `Ticker Symbol`, `WKN` oder `Security Name` enthalten ist, wird die Zeile mit einem Fehler abgelehnt. siehe [Glossar](../../../concepts/portfolio-performance-terminology.md) für die Bedeutung dieser Begriffe.

*Tabelle 2: Mögliche Felder für den Importtyp Wertpapiere (siehe Tabelle 1 für Werte)*
```
| Feldname          | Erforderlich | Zeile 1 CSV    | Zeile 2 CSV |
|-------------------|--------------|----------------|-------------|
| Ticker Symbol     |    N         | BAS            | NVDA        |
| ISIN              |    N         | DE000BASF111   | --          |
| Security Name     |    N         | BASF           | NVIDIA      |
| WKN               |    N         | --             | --          |
| Currency          |    N         | --             | USD         |
| Note              |    N         | XETRA          | NASDAQ      |
| Date (of Quote)   |    N         | --             | --          |
| Quote             |    N         | --             | --          |
```

Um die Beispieldaten aus den Spalten 3 und 4 zu importieren, kann die CSV-Datei aus Tabelle 1 verwendet werden. Beachte, dass nicht alle Felder aus Tabelle 2 in der CSV-Datei enthalten sind; beispielsweise sind die Felder `Date` und `Quote` nicht vorhanden. Das Feld `WKN` ist in der CSV-Datei enthalten, hat aber keinen Wert für beide importierten Wertpapiere. Die Reihenfolge, in der die Felder importiert werden, ist egal, und sie werden nicht in derselben Reihenfolge wie in Tabelle 1 gezeigt importiert.

Wie in Abbildung 2 dargestellt, werden zwei Wertpapiere zum Depot hinzugefügt, nämlich BASF und NVIDIA. Die ersten drei Felder werden korrekt erkannt. Die Felder `Currency` und `Info` werden nicht automatisch erkannt und sollten durch Doppelklick auf die zweite Zeile und Auswahl der richtigen Bezeichnung zugeordnet werden (also `Currency` und `Note`). Obwohl das BASF-Wertpapier an der XETRA gehandelt wird (z. B. `BAS.DE`), entspricht das Tickersymbol aus der CSV-Datei nicht diesem. Der ISIN-Code für das zweite Wertpapier (NVIDIA, gehandelt an der NASDAQ) ist in der CSV-Datei nicht verfügbar. Beachte auch, dass die NVIDIA-Aktie in USD gehandelt wird. Die Währung der BASF-Aktie ist nicht angegeben; daher wird die Basiswährung des Portfolios (EUR) verwendet. Beim Import dieser CSV-Datei werden die Dialoge in den Abbildungen 2 und 3 angezeigt.

Abbildung: Import von Wertpapieren (Schritt 3-1).{class=pp-figure}

![](./images/mnu-file-import-securities-step-2.png)

In **Schritt 3-2** (unten) kannst du sehen, dass der Status beider Wertpapiere mit einem grünen Häkchen markiert ist, was bedeutet, dass der Importvorgang erfolgreich durchgeführt werden kann. Wenn ein Wertpapier bereits im Depot existiert, erscheint das grüne Häkchen nicht. In diesem Schritt kannst du auch das Girokonto und das Wertpapierkonto angeben, dem das Wertpapier zugeordnet wird. Klicke auf **Fertig**, um den Importvorgang abzuschließen.

!!! Hinweis
    Das Girokonto und das Wertpapierkonto können global für alle Importzeilen der CSV-Datei über das obere Panel festgelegt werden; siehe Abbildung 3. Du kannst diese Informationen auch als Teil der CSV-Datei angeben (eine Spalte `Account` und `Securities account` hinzufügen). Oder du kannst die Konten über das Kontextmenü festlegen. Rechtsklick auf eine Zeile in der Tabellenvorschau und das passende Konto wählen.

Abbildung: Import von Wertpapieren (Schritt 3-2).{class=pp-figure}

![](./images/mnu-file-import-securities-step-3.png)

Die Wertpapiere sind nun erstellt und erscheinen in der Liste `Alle Wertpapiere`. Beachte, dass mehrere andere Felder wie Kalender, zusätzliche Attribute und Taxonomien nicht über den CSV-Import hinzugefügt werden können. Der Quote Feed für die historischen Kurse kann teilweise im folgenden Schritt hinzugefügt werden (siehe Abbildung 4).

Abbildung: Import von Wertpapieren (Schritt 3-3).{class=pp-figure}

![](./images/mnu-file-import-securities-step-4.png)

Nach der Erstellung der Wertpapiere ermöglicht ein zusätzlicher Schritt die Suche nach einem geeigneten Quote Feed. Sowohl [Yahoo Finance](../../../how-to/downloading-historical-prices/yahoo-finance.md) als auch der [integrierte PortfolioPerformance-Anbieter](../../../how-to/downloading-historical-prices/portfolioperformance.md) werden durchsucht. Die aktualisierte und gelb markierte Konfiguration ist die, die angewendet wird, sofern du nicht auf die Schaltfläche `Konfiguration nicht ändern` klickst. Du müssen eingeloggt sein (siehe [integrierter Anbieter](../../../how-to/downloading-historical-prices/portfolioperformance.md)), um die historischen Kurse vom integrierten Anbieter effektiv lesen zu können. Ein Klick auf `Abbrechen` überspringt diesen Schritt, `OK` liest die historischen Kurse. Beachte, dass die ISIN der NVIDIA-Aktie ausgefüllt wird und das Tickersymbol auf das korrekte `BAS.DE` angepasst wird.

### 2. Import historischer Kurse

Die historischen Kurse der meisten Wertpapiere werden vom integrierten Quote-Anbieter oder anderen Quellen abgedeckt (siehe oben). Manchmal musst du jedoch historische Kurse über eine manuell erstellte CSV-Datei importieren. Dafür brauchst du nur zwei Spalten in der CSV-Datei: eine für das Datum und eine für den entsprechenden Kurs. Beide sind *Pflichtfelder*. Es gibt keine *optionalen* Felder. Der Name des Wertpapiers, dem die historischen Kurse zugeordnet werden, muss in einem zweiten Schritt angegeben werden. Du kannst nicht zum nächsten Schritt fortfahren, wenn eines der Pflichtfelder fehlt oder falsch geschrieben ist.

*Tabelle 3: Mögliche Felder für den Importtyp Historische Kurse*
```
| Feldname          | Erforderlich | Zeile 1 CSV   | Zeile 2 CSV  |
|-------------------|--------------|---------------|--------------|
| Date              |    Y         | 2024-01-09    | 2024-01-08   |
| Quote             |    Y         | 22,51         | 22,54        |
```

Beachte, dass das Datum in Abbildung 5 im Format `YYYY-MM-DD` angegeben ist. Durch Doppelklick auf die zweite Zeile des Ausgabepanels, z. B. `>>> 'Date'`, kannst du ein anderes Datumsformat auswählen; zum Beispiel MM-DD-YY oder dd-MMM-yyyy (aktuelle Sprache), z. B. 01-Feb-2026. Wähle das richtige aus der Liste mit über 20 Optionen.

In Abbildung 5 sind die Schaltflächen `Weiter` und `Fertig` ausgegraut, weil nicht alle notwendigen Informationen verfügbar sind. Die Meldung oben, "Nicht zugeordnete Pflichtfeld(er): Quote", gibt einen Hinweis. In der CSV-Datei wird ein Feld namens `Price` verwendet. Dieses sollte dem internen Feld `Quote` zugeordnet werden. Doppelklicke auf die Spalte und wähle das passende Zuordnungsfeld, z. B. `Quote`. Die Schaltflächen `Weiter` und `Fertig` werden dann verfügbar. Dort kannst du auch zwischen Dezimalpunkt oder Komma wählen.

Abbildung: Import historischer Kurse (Schritt 2).{class=pp-figure}

![](./images/mnu-file-import-step-2.png)

In einem weiteren Schritt des Assistenten kannst du das Wertpapier auswählen, dem die Kurse hinzugefügt werden. Wenn das gewählte Wertpapier bereits historische Kurse hat, werden neue Kurse angehängt, statt bestehende Daten zu überschreiben.

Abbildung: Import historischer Kurse (Schritt 3).{class=pp-figure}

![](./images/mnu-file-import-step-3-historical-prices.png)

### 3. Import von Wertpapierkonten

Mit diesem Importtyp kannst du ein neues Wertpapier erstellen (siehe oben) und gleichzeitig die erste `Kauf`-Transaktion hinzufügen. Tabelle 4 zeigt die akzeptierten Felder; nur `Shares` und `Value` sind erforderlich, und eines von `Ticker Symbol`, `ISIN`, `WKN` oder `Security Name` wird benötigt. Du kannst einen `Quote` und ein `Date of Quote` angeben. Dies führt zur Erstellung eines historischen Kurses an diesem Datum. Dieser Kurs wird jedoch nicht zur Berechnung des Transaktionswerts verwendet (z. B. Value = Shares x Quote). Genau wie bei der manuellen Erstellung einer `Kauf`-Transaktion kannst du eine Transaktion mit einem Kurs erstellen, der von den historischen Kursen abweicht. In Beispiel 1 aus Tabelle 4 beträgt der berechnete Kurs für die Transaktion 45 EUR (=900/20).

*Tabelle 4: Mögliche Felder für den Importtyp Wertpapierkonto*
```
| Feldname           | Erforderlich | Zeile 1 CSV    | Zeile 2 CSV |
|--------------------|--------------|----------------|-------------|
| Shares             |    Y         | 20             | 5           |
| Value              |    Y         | 900            | 750         |
| Ticker Symbol      |    N         | BAS            | NVDA        |
| ISIN               |    N         | DE000BASF111   | --          |
| Security Name      |    N         | BASF           | NVIDIA      |
| WKN                |    N         | --             | --          |
| Currency           |    N         | EUR            | USD         |
| Note               |    N         | --             | --          |
| Date of Quote      |    N         | --             | --          |
| Quote              |    N         | --             | --          |
| Date of Value      |    N         | 2026-04-05     | 2026-04-06  |
| Time               |    N         | --             | --          |
| Cash Account       |    N         | --             | --          |
| Securities Account |    N         | --             | --          |
```

Es werden zwei Wertpapiere erstellt und gleichzeitig zwei `Kauf`-Transaktionen erfasst (20 BASF-Aktien für einen Gesamtwert von 900 EUR und 5 NVIDIA-Aktien für einen Gesamtwert von 750 USD). Gebühren oder Steuern können nicht angegeben werden. Dafür musst du die Importtypen `Konto-Transaktionen` oder `Depot-Transaktionen` verwenden (siehe unten).

Wie in Abbildung 7 zu sehen ist, können das Wertpapier- und Girokonto sowohl über den Dialog (oberer Bereich) als auch über die CSV-Datei angegeben werden. Der Wert aus der CSV-Datei hat Vorrang. Nur wenn sie nicht in der CSV-Datei angegeben sind, verwendet das Programm die vom Benutzer ausgewählten Konten.

Abbildung: Import von Wertpapierkonten.{class=pp-figure}

![](./images/mnu-file-import-securities-account-step-2.png)

Beachte, dass aufgrund der Währung des Wertpapiers (`EUR` oder `USD`) das richtige Girokonto automatisch ausgewählt werden kann.

### 4. Import von Konto-Transaktionen

Der Importtyp `Konto-Transaktionen` wird verwendet, um Transaktionen auf einem Girokonto zu erfassen, wie Einzahlungen, Abhebungen, Zinsen usw. Dies entspricht der manuellen Erfassung einer Transaktion über das Menü Transaktion (dritte Gruppe). Die erforderlichen Felder sind `Date` und `Value`.

!!! Wichtig
    Die Importtypen Konto-Transaktionen und Depot-Transaktionen sind sich sehr ähnlich. Intern ist eine Konto-Transaktion für die Arbeit mit Girokonten und deren Transaktionen wie Einzahlungen reserviert. Eine Depot-Transaktion arbeitet mit Wertpapieren und deren Transaktionen: Kauf, Verkauf, Lieferung, ... Allerdings hat eine Kauf-/Verkaufstransaktion beide Komponenten: etwas wird dem Wertpapierkonto hinzugefügt/entfernt und etwas Geld wird dem Girokonto entnommen/hinzugefügt. In diesem Fall können beide Importtypen verwendet werden.

    :warning:
    <span style="color:orange">Gute Praxis!!! <br/></br>Verwende den Konto-Transaktionen-Typ für Einzahlung, Abhebung, ... und den Depot-Transaktionen-Typ für Kauf, Verkauf, ...</span>

*Tabelle 5: Mögliche Felder für den Importtyp Konto-Transaktionen*
```
| Feldname              | Erforderlich | Zeile 1 CSV      | Zeile 2 CSV      | Zeile 3 CSV          | Zeile 4 CSV     |
|-----------------------|--------------|------------------|------------------|----------------------|-----------------|
| Value                 | Y            | 150              | 150              | 100                  | 2               |
| Date (of Value)       | Y            | 2026-03-04       | 2026-03-04       | 2026-03-04           | 2026-04-06      |
| Time                  | N            | --               | --               | --                   | --              |
| Type (1)              | N            | Withdrawal       | Deposit          | Transfer (Outbound)  | Fees            |
| Shares                | N            | --               | --               | --                   | --              |
| Ticker Symbol         | N            | --               | --               | --                   | --              |
| ISIN                  | N            | --               | --               | --                   | --              |
| Security Name         | N            | --               | --               | --                   | --              |
| WKN                   | N            | --               | --               | --                   | --              |
| Note                  | N            | --               | --               | --                   | --              |
| Gross Amount          | N            | --               | --               | 110                  | --              |
| Fees                  | N            | --               | --               | --                   | --              |
| Taxes                 | N            | --               | --               | --                   | --              |
| Transaction Currency  | N            | --               | --               | --                   | --              |
| Currency Gross Amount | N            | --               | --               | USD                  | --              |
| Exchange Rate         | N            | --               | --               | --                   | --              |
| Cash Account          | N            | broker-B (EUR)   | broker-A (EUR)   | broker-A (EUR)       | broker-A (EUR)  |
| Securities Account    | N            | --               | --               | --                   | --              |
| Offset Account        | N            | --               | --               | broker-A (USD)       | --              |
```

**(1)** Zulässige Werte für das Feld `Type` in Tabelle 5 sind `Deposit`, `Withdrawal (or removal)`, `Dividend`, `Interest`, `Interest Charge`, `Fees`, `Fees Refund`, `Taxes`, `Tax Refund`, `Transfer (Inbound)`, `Transfer (Outbound)`. `Buy` und `Sell` sind ebenfalls möglich, aber wie erwähnt ist es gute Praxis, dafür den Depot-Transaktionen-Typ zu verwenden. Wie in Tabelle 5 zu sehen ist, ist `Type` optional. Wenn er fehlt, wird eine `Kauf`-Transaktion angenommen, wenn `Value` negativ ist, und `Verkauf`, wenn `Value` positiv ist.

Tabelle 5 & Abbildung 8 zeigen die vier Transaktionen, die in der CSV-Datei erfasst sind. Beachte, dass nur ein Teil der erlaubten Felder tatsächlich einen Wert hat:

- Eine Abhebung von 150 EUR vom Girokonto `broker-B (EUR)` am 2026-03-04
- Eine Einzahlung von 150 EUR auf das Girokonto `broker-A (EUR)` am 2026-03-04
- Eine Überweisung von 100 EUR vom Girokonto `broker-A (EUR)` auf das Girokonto `broker-A (USD)`. Da das Zielkonto in USD angegeben ist (= Currency Gross Amount), specifies die CSV-Datei auch den `Gross Amount` (= 110 USD). Dies entspricht einem `Exchange Rate` von 0,9091 USD/EUR. Derzeit ist es nicht möglich, den Exchange Rate anzugeben und PortfolioPerformance den `Gross Amount` berechnen zu lassen. Es ist besser, eine Transfer-Transaktion zu verwenden, um diese Situation zu handhaben, statt einer Abhebung von 100 EUR von `broker-A (EUR)` und einer Einzahlung von 110 USD auf `broker-A (USD)`. Einzahlungen und Abhebungen werden in PortfolioPerformance als extern betrachtet und beeinflussen daher die Performanceberechnung. Diese Überweisung ist jedoch rein intern und sollte die Performance nicht beeinflussen.
- Eine Gebühr von 2 EUR, zahlbar vom Konto `broker-A (EUR)` für den Währungstausch.

Abbildung 8 zeigt das Ergebnis dieses Imports. Beachte, dass die Felder `Gross Amount` und `Currency Gross Amount` in dieser Vorschau nicht angezeigt werden, aber tatsächlich erfasst wurden.

Abbildung: Import von Konto-Transaktionen – Schritt 2.{class=pp-figure}

![](./images/mnu-file-import-account-transactions-step-2.png)

#### Dividenden-Transaktion

Es ist wichtig zu beachten, dass Dividenden-Transaktionen aufgrund ihrer besonderen Komplexität separat behandelt werden sollten, insbesondere bei ausländischen Dividenden. Zum Beispiel können Schwierigkeiten auftreten, wenn eine Dividende in einer Währung gezahlt und auf ein Konto in einer anderen Währung eingezahlt wird.

Betrachten wir eine USD-Dividende von 5 USD/Aktie für drei Aktien, was einen Gross Amount von 15 USD ergibt. Diese Dividende wird in EUR umgerechnet und auf das Girokonto `broker-A (EUR)` eingezahlt. Es ergibt sich ein Betrag von 14 EUR aufgrund eines Wechselkurses von 0,9333 EUR/USD.

Die CSV-Datei enthält Spalten für das Datum, den Transaktionstyp (z. B. Dividend), den Namen des Wertpapiers (NVIDIA) und die Anzahl der Aktien.
```
Date; Type; Security Name; Shares; Value; Cash Account; Gross Amount; Currency Gross Amount;
2024-01-13; Dividend; NVIDIA; 3; 14; broker-A (EUR); 15; USD;
```

Da die Dividende in EUR eingezahlt wird, ist das Girokonto `broker-A (EUR)` mit einem Value von 14 EUR. Dies entspricht einem Gross Amount von 15 USD. Da es sich um eine Dividende handelt, muss das Geld aus einem bestehenden Wertpapier im Portfolio stammen, dessen Währung mit der des `Currency Gross Amount` übereinstimmt.

Abbildung: Ergebnis des Imports einer Dividende. {class=pp-figure}

![](./images/mnu-file-import-portfolio-account-transactions-dividend-result.png)

!!! Wichtig
    Leider unterstützt die aktuelle Version von PortfolioPerformance die Einbeziehung von Gebühren und Steuern für sowohl inländische als auch ausländische Währungen im CSV-Importprozess noch nicht.

### 5. Import von Depot-Transaktionen

Es ist erwähnenswert, dass `Fees` und `Taxes` für `Kauf`- oder `Verkauf`-Transaktionen über eine dedizierte Spalte in der CSV-Datei berücksichtigt werden können. In solchen Fällen werden Steuern und Gebühren vom Gesamtwert abgezogen (Value = Gross Amount + Taxes + Fees). Alternativ kannst du eine separate Transaktion mit dem Typ "Fees" oder "Taxes" erstellen und den Betrag in der Value-Spalte angeben. In diesem Szenario werden Gebühren und Steuern zum Wert addiert.

!!! Wichtig
    Wenn du Transaktionen mit Wertpapieren in verschiedenen Währungen hast, ist es gute Praxis, die Felder `Security Account` und `Cash Account` explizit in deiner CSV-Datei anzugeben. Da `Date` ein Pflichtfeld ist, achte auf das Datumsformat.

```
| Feldname              | Erforderlich | Zeile 1 CSV      | Zeile 2 CSV      |
|-----------------------|--------------|------------------|------------------|
| Date                  | Y            | 2024-01-04       | 2024-01-13       |
| Value                 | Y            | 90               | 1740,98          |
| Shares                | Y            | 2                | 3                |
| Type (1)              | N            | Sell             | Buy              |
| Time                  | N            | --               | --               |
| ISIN                  | N            | --               | --               |
| Ticker Symbol         | N            | --               | --               |
| WKN                   | N            | --               | --               |
| Security Name         | N            | BASF             | NVIDIA           |
| Transaction Currency  | N            | --               | --               |
| Fees                  | N            | 5                | 15               |
| Taxes                 | N            | 3                | 10               |
| Gross Amount          | N            | --               | --               |
| Currency Gross Amount | N            | --               | --               |
| Exchange Rate         | N            | --               | 1,0837           |
| Note                  | N            | --               | --               |
| Cash Account          | N            | broker-A (EUR)   | broker-A (EUR)   |
| Securities Account    | N            | broker-A         | broker-A         |
| Offset Account        | N            | --               | --               |
```

**(1)** Zulässige Werte für Type sind: `Buy`, `Sell`, `Delivery (Inbound)`, `Delivery (Outbound)`, `Transfer (Inbound)` und `Transfer (Outbound)`.

Diese Art des Imports erfordert drei Felder: `Shares`, `Date`, `Value` und eines von `ISIN`, `WKN`, `Ticker Symbol` oder `Security Name`. Bei einer Zinszahlung ist das `Shares`-Feld nicht erforderlich.

Angenommen, du möchtest zwei Depot-Transaktionen importieren: einen Verkauf von 2 BASF-Aktien in EUR und einen Kauf von 3 NVIDIA-Aktien in USD. Da wir in beiden Fällen dasselbe EUR-Girokonto verwenden, muss die Transaktion in USD in EUR umgerechnet werden. In diesem Fall handled PortfolioPerformance dies automatisch, da das NVIDIA-Wertpapier in USD gelistet ist und das Wertpapierkonto in EUR. Alternativ kannst du die `Currency Gross Amount`-Spalte als `USD` festlegen. Ein effizienterer Workflow besteht jedoch darin, das `Cash Account` und möglicherweise auch das `Securities Account` zu definieren. Dies verhindert, dass der Import auf Standardkonten wie `broker-A` und `broker-A (EUR)` zurückgreift.

Abbildung 11 zeigt den Dialog `Mapped to Field`. Alle Felder werden korrekt erkannt. Es ist empfehlenswert, sicherzustellen, dass das ausgewählte Format mit deinen Spracheinstellungen übereinstimmt, besonders wenn du ein Komma als Dezimalzeichen verwendest wie in diesem Beispiel (zugänglich durch Doppelklick auf die Value-Spalte).

Die CSV-Datei sollte wie folgt aussehen.

```
Date;Type;Shares;Security Name;Value;Exchange rate;fees;taxes;Securities Account;Cash Account
2024-01-04; Sell; 2; BASF; 90; ;5; 3; broker-A; broker-A (EUR)
2024-01-13; Buy; 3; NVIDIA; 1740,98; 1,0837; 15; 10; broker-A; broker-A (EUR)
```

Da das Feld `(Net) Value` erforderlich ist, ergibt es keinen Sinn, den `Gross Value` hinzuzufügen, der ohnehin überschrieben wird (Gross Value = Value + Fees + Taxes). Daher verwenden wir in diesem Fall das `Exchange Rate`-Feld. Beachte, dass dieses Feld bei der BASF-Transaktion leer (oder null) ist. Abbildung 11 zeigt das Ergebnis dieser Importtransaktion.

Abbildung: Ergebnis des Imports von oben. {class=pp-figure}

![](./images/mnu-file-import-portfolio-account-transactions-result.svg)

Abbildung 11 zeigt den ersten Schritt des Import-Assistenten. Stelle sicher, dass der Typ Depot-Transaktionen in Schritt 1 ausgewählt ist; andernfalls tritt in Schritt 2 ein Fehler auf.

Abbildung: Ergebnis des Imports von oben. {class=pp-figure}

![](./images/mnu-file-import-portfolio-transactions.png)

Eine Konsistenzprüfung wird durchgeführt, zum Beispiel um sicherzustellen, dass du nicht mehr Wertpapiere verkaufst, als in deinem Portfolio verfügbar sind (siehe Abbildung 12).

Abbildung: Konsistenzprüfung. {class=pp-figure}

![](./images/mnu-file-import-portfolio-transactions-consistency-check.png)

