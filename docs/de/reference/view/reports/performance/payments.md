---
title: Zahlungen
---

Das Menü `Ansicht > Berichte > Performance > Zahlungen` präsentiert eine Übersicht der Zahlungen pro Zeitraum. Eine Zahlung stellt eine Übertragung von Geld auf ein Konto dar, einschließlich Dividenden, Zinsen, Gebühren und Steuern. Die Ansicht ist als Tabelle mit Zeiträumen in Spalten, Instrumenten (Konten und Wertpapiere) in Zeilen und einer aggregierten Zusammenfassungs-Zahlung pro Zelle strukturiert. Über das Haupt- und Sekundärmenü oben kannst du den Zahlungstyp und die Periodenauswahl festlegen (siehe Abbildung 1).

Alle Zahlungen sind in der Standard-Portfolio-Währung angegeben, wie EUR in Abbildung 1. Zahlungen in einer Fremdwährung werden automatisch anhand des Wechselkurses am Zahlungsdatum umgerechnet.

Abbildung: Zahlungsübersicht (<a href="https://raw.githubusercontent.com/portfolio-performance/portfolio-help/0f038406ff9400afb5b828240724e2cffa76bcb8/docs/en/assets/kommer.xml" download="kommer.xml">Beispiel-XML-Datei herunterladen</a>). {class=pp-figure}

![](./images/payments-overview.svg)

## Hauptmenü

- *Berichtszeitraum*: Im Hauptmenü (ganz rechts) kannst du den Gesamt-Berichtszeitraum auswählen. Nutze das Dropdown `Seit xxxx`, um den Zeitraum festzulegen; zum Beispiel `seit 2023`. In Kombination mit der Unterperioden-Auswahl (z. B. Monat) kann dies potentially zu numerous Spalten im Hauptbereich führen. Vier Jahre würden 48 Spalten ergeben.

- Die *Filter*-Funktion funktioniert identisch wie in der [Performance > Berechnung](./calculation.md#hauptbereich)-Ansicht und ermöglicht es dir, die angezeigten Informationen für das gesamte Portfolio oder ein bestimmtes Wertpapierkonto, allein oder in Kombination mit dem zugehörigen Depotkonto, einzugrenzen.

- Die *Export*-Funktion "Daten als CSV" exportiert die monatliche, quartalsweise und jährliche Tabellenansicht sowie die Transaktionsansicht. Die Chart-Diagramme können nicht exportiert werden.

- Das *Konfigurieren*-Symbol ermöglicht es dir, die Spaltenreihenfolge umzukehren (von `Jan > Feb > Mar > ...` zu `Mar > Feb > Jan`), nur das erste Jahr der Liste der Jahre `seit xxxx` anzuzeigen und inaktive Wertpapiere zusammenzufassen. Die Zusammenfassung ergibt eine neue Zeile &sum; `Ausgemusterte Wertpapiere`, die die Ergebnisse aller [inaktiven Wertpapiere](../../../file/new.md#stammdaten-des-wertpapiers) in einer Zeile zusammenfasst. Standardmäßig werden sowohl aktive als auch inaktive Wertpapiere aufgelistet.

- *Art der Zahlung*

    - *Dividenden*: alle Zahlungen des Typs [Transaktion > Dividende ...](../../../transaction/dividend.md). In Abbildung 1 ist der Zahlungstyp Dividenden ausgewählt
    - *Zinsen*: alle Zahlungen des Typs [Transaktion > Zins](../../../transaction/interest.md) und `Zinsbelastung`. Wenn beide Zahlungen im selben Zeitraum auftreten, wird der Nettowert (Zins - Zinsbelastung) angezeigt.
    - *Erträge*: die Summe aller Dividenden und (netto) Zinszahlungen.
    - *Steuern & Gebühren*: alle Zahlungen bezüglich [Steuern & Gebühren](../../../transaction/fees-taxes.md). Diese Zahlungen können als Teil einer anderen Transaktion erfolgen; zum Beispiel Kauf oder Zins. Oder sie können separat mit dem Transaktionstyp `Steuern`, `Steuererstattung`, `Gebühren` oder `Gebührenenerstattung` gebucht werden. Wenn Zahlung und Erstattung im selben Zeitraum auftreten; wird der Nettowert angezeigt.
    - *Geschlossene Trades*: Das Ergebnis einer Verkaufstransaktion ist ein geschlossener Trade. Der hier angezeigte Wert ist der Brutto-Gewinn/Verlust des Verkaufs; also ohne Abzug der gezahlten Steuern und Gebühren. 
    - *&sum; (Summe)*: die Summe (&sum;) aller Zahlungen pro Zeitraum; z. B. `Dividenden + Nettozinsen + Netto-Gebühren + Netto-Steuern`.
    - *Ersparnis*: alle [Ein- und Auszahlungen](../../../transaction/deposit-withdrawal.md) und [Ein- und Auslieferungen](../../../transaction/delivery.md), einschließlich Steuern und Gebühren. Kauf- und Verkaufstransaktionen sind nicht enthalten, da diese bereits eine Ein- oder Auszahlung enthalten.
## Sekundärmenü

Das Sekundärmenü (unter dem Hauptmenü) ermöglicht es dir, das Layout des Hauptbereichs anzupassen. Die ersten drei Optionen ermöglichen die Auswahl einer Tabellenansicht pro Monat, Quartal oder Jahr; markiert mit der grünen Linie in Abbildung 1. Die folgenden vier Optionen präsentieren die gleichen Daten in Form eines Diagramms (blaue Linie). Die letzten zwei Optionen (orange Linie) liefern detaillierte Informationen. Ein Klick auf den Header einer Spalte sortiert die Zeilen in auf- oder absteigender Reihenfolge.

- *Monat/Instrument*: Der Berichtszeitraum (`Seit xxxx`) wird in Monate aufgeteilt, mit einer Spalte pro Monat. Die erste und letzte Spalte enthalten die Namen der Instrumente, die Wertpapiere und/oder Depotkonten sein können. Die Filter-Option (siehe oben) ermöglicht es dir, diese Ansicht auf bestimmte Konten zu beschränken. Eine Summe wird für jede Spalte (Monat) und für jede Zeile (Instrument) angegeben. Wie erwähnt, kann diese Ansicht als CSV-Datei exportiert werden.
- *Quartal/Instrument*: Der Berichtszeitraum (`Seit xxxx`) wird in Quartale aufgeteilt mit einer Spalte pro Quartal. Die Instrument-Spalte wird nur einmal angezeigt.
- *Jahr/Instrument*: Ähnlich wie die vorherige Beschreibung, aber nach Jahr statt Monat organisiert. Die Anzahl der angezeigten Jahre hängt vom ausgewählten Berichtszeitraum (`Seit xxxx`) ab.
    Abbildung: Dividendenzahlungen pro Jahr seit 2022. {class=pp-figure}

    ![](./images/payments-dividend-year-since-2022.png)

    Wie durch den Vergleich von Abbildung 1 und Abbildung 2 ersichtlich ist, ist der Wert für das erste Wertpapier in 2023 die Summe der monatlichen Zahlungen (19,80 = 7,38 + 12,42).

- :bar_chart: *Monat*: Ein Balkendiagramm der `Monat/Instrument`-Ansicht mit den Monaten (Jan - Dez) auf der X-Achse, den Zahlungen auf der Y-Achse und den Jahren, dargestellt durch unterschiedlich gefärbte Balken mit einer entsprechenden Legende. Abbildung 3 zeigt ein Balkendiagramm der monatlichen Dividendenzahlungen seit 2022, abgeleitet aus der tabellarischen Ansicht in Abbildung 1.
    Abbildung: Balkendiagramm der monatlichen Dividendenzahlungen seit 2022. {class=pp-figure}

    ![](./images/payments-dividend-month-chart.png)


- :bar_chart: *Quartal und Jahr*: Ähnlich wie das monatliche Balkendiagramm, aber nach Quartal oder Jahr organisiert.
- :chart_with_upwards_trend: *Monat (kumulativ)*: Ein Liniendiagramm mit den summierten Zahlungen pro Monat. Die X-Achse zeigt die Monate (Jan - Dez), während die Y-Achse die kumulativen Zahlungen repräsentiert. Jedes Jahr wird durch eine unterschiedlich gefärbte Linie (Legende) dargestellt.
- *Übersicht*: eine besondere Art der "Box"-Ansicht, mit einer Box für jedes Jahr und jeden Monat, die die Anzahl der Transaktionen und den Gesamtbetrag der Zahlungen in diesem Zeitraum enthält (siehe Abbildung 4).

      Abbildung: Box-Ansicht der monatlichen Dividendenzahlungen seit 2022. {class=pp-figure}

    ![](./images/payments-dividend-box-view-since-2022.png)

- *Transaktionen*: Eine Liste aller Transaktionen, die mit dem ausgewählten Zahlungstyp im Hauptmenü zusammenhängen. Zum Beispiel, nach Auswahl der `Dividenden`- und `Jahr/Instrument`-Optionen im Haupt- und Sekundärmenü, zeigt der Hauptbereich die gesamte Dividendenzahlung pro Jahr. Wenn du die Transaktionen identifizieren möchtest, die zu diesen Dividendenzahlungen führen, kannst du zur "Transaktionen"-Option im Sekundärmenü wechseln.