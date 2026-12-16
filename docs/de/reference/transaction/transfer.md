---
title: Wertpapier umbuchen
---

Die Menüoptionen `Wertpapier umbuchen` und `Transfer zwischen Konten` sind nur sichtbar, wenn mehr als ein Wertpapierkonto und/oder Einlagekonto vorhanden ist.

## Transfer zwischen Konten

Du kannst Geld zwischen Einlagekonten derselben oder unterschiedlicher Währungen transferieren. In Abbildung 1 werden zum Beispiel 100 EUR von `einlagekonto-1 (EUR)` auf `einlagekonto-2 (USD)` transferiert. Bei einem Wechselkurs von 1.0696 EUR/USD ergibt dies eine Einlage von 106.96 USD auf dem letzteren Konto.

Der Wechselkurs wird automatisch für das angegebene Datum von der [ECB](../view/general-data/currencies.md) abgerufen, kann aber bei Bedarf manuell überschrieben werden.

Abbildung: Transfer zwischen EUR- und USD-Einlagekonto. {class=pp-figure}

![](images/transfer-between-dep-accounts.png)

  
## Wertpapier umbuchen
 
Wie der Name vermuten lässt, beinhaltet diese Transaktion die Übertragung einer bestimmten Anzahl von Aktien von einem Wertpapierkonto zu einem anderen. Sie ist nur im Menü zugänglich, wenn das Portfolio mehr als ein Wertpapierkonto enthält. Das Thema [Referenz > Ansicht > Konten > Wertpapierkonten](../view/accounts/security-account.md#ein-oder-mehrere-wertpapierkonten) fasst einige Argumente für Portfolios mit nur einem Wertpapierkonto oder mehreren Konten zusammen.

Es gibt verschiedene Szenarien, in denen Wertpapier-Umbuchungen notwendig sein könnten. Zum Beispiel, wenn du mehrere Broker mit jeweiligen Wertpapierkonten hast, möchtest du möglicherweise ein Wertpapier zwischen ihnen umbuchen, was realen Szenarien entspricht, in denen du ein Wertpapier von einem Broker zu einem anderen überträgst.

Ein weiteres häufiges Szenario betrifft die Vorsorge für die Zukunft, wie zum Beispiel einige deiner Aktien für deine Kinder zu reservieren. Während die Aktien in deinem Portfolio bleiben, kannst du einen Teil vom *Eltern*-Konto auf ein *Kinder*-Konto umbuchen. Diese Trennung stellt sicher, dass der Verkauf von Aktien aus dem Eltern-Konto die Performance des Kinder-Kontos nicht beeinflusst, was eine separate Performance-Verfolgung ermöglicht.

Abbildung: Dialogfeld für Wertpapier-Umbuchung.{class=pp-figure }

![](images/security-transfer.png)


Mit drei Dropdown-Feldern kannst du das Wertpapier (`share-1`), das Quellkonto (`wertpapierkonto-1`) und das Zielkonto (`wertpapierkonto-2`) auswählen; siehe Abbildung 2. Mehrere Prüfungen werden durchgeführt; zum Beispiel kannst du kein Wertpapier umbuchen, das im Quellkonto nicht verfügbar oder nicht ausreichend verfügbar ist. Du musst auch das Datum der Umbuchung, die Anzahl der Anteile und den Kurs angeben.

Obwohl es technisch eine Transaktion ist, erstellt Portfolio Performance im Hintergrund zwei "virtuelle" Transaktionen (siehe Abbildung 3; Informationsbereich). Die Wertpapier-Umbuchung wird in eine Umbuchung (Ausgehend) von 3 Aktien aus `wertpapierkonto-1` gefolgt von einer Umbuchung (Eingehend) in `wertpapierkonto-2` aufgeteilt. Beide Transaktionen werden jedoch als eine Einheit betrachtet. Die Bearbeitung einer davon löst den Wertpapier-Umbuchungs-Dialog aus. Das Löschen einer Transaktion entfernt auch die andere.

Abbildung: Ergebnis der Wertpapier-Umbuchungs-Transaktion.{class=pp-figure}

![](images/security-transfer-result.png)

Eine Konsequenz der Wertpapier-Umbuchungs-Transaktion ist die Erstellung zweier offener Trades, wie in Abbildung 4 dargestellt. Der zweite Trade umfasst die verbleibenden 7 Aktien in `wertpapierkonto-1`, während der erste Trade die vier umbuchten Aktien in `wertpapierkonto-2` umfasst. Beide Trades werden als ab dem Datum des ursprünglichen Wertpapierkaufs beginnend erfasst. Obwohl argumentiert werden könnte, dass der zweite Trade ab dem Datum der Umbuchung beginnen sollte, ist dies nicht der Fall. Zudem teilen beide Trades denselben Kaufpreis, obwohl argumentiert werden könnte, den Kurs der Umbuchung zu verwenden. Beachte, dass das Datum und der Kurs, die bei der Wertpapier-Umbuchung eingegeben werden, in diesem Prozess nicht verwendet zu scheinen.

Abbildung: Resultierende Trades aus der Wertpapier-Umbuchungs-Transaktion.{class=pp-figure}

![](images/security-transfer-result-trades.png)

## Den Kurs festlegen

Warum ist ein Kurs erforderlich? Welchen Preis solltest du eingeben: den Kaufpreis, den historischen Preis zum Zeitpunkt der Umbuchung, null? Warum kannst du die Aktien nicht *einfach* von einem Konto zum anderen übertragen? Die kurze Antwort ist Performance-Verfolgung.

Betrachten wir das Szenario von oben, bei dem 3 Aktien umbucht werden (siehe Abbildung 2). Die Aktie wurde am 1. Januar 2023 zu 10 EUR pro Aktie gekauft. Der historische Preis zum Zeitpunkt der Umbuchung war 12 EUR/Aktie, obwohl du sie zu 10 EUR/Aktie umbuchst (siehe Abbildung 3). Heute (2024-01-01) ist der Preis auf 15 EUR pro Aktie gestiegen. Wie ist die Performance beider Wertpapierkonten für den Berichtszeitraum 2023-01-01 bis 2024-01-01? Beachte, dass der Berichtszeitraum vom Ende des ersten Tages (z.B. 2023-01-01) bis zum Ende des letzten Tages reicht.

Abbildung: Absolute Performance und IRR von Quell- und Zielkonto (Kurs Umbuchung = 10 EUR). {class=pp-figure}

![](images/security-transfer-performance.svg)

Die Formel für [absolute Performance](../view/reports/performance/index.md#absolute-veranderung) ist: **MVE - MVB + CFout - CFin**, wobei MVE = Marktwert am Ende (des Berichtszeitraums), MVB = Marktwert zu Beginn, CFout = Geldabflüsse aus dem Konto und CFin = Geldzuflüsse in das Konto. Die absolute Performance eines Kontos ist die Differenz zwischen dem Anfangs- und Endwert dieses Kontos, korrigiert um die Zu- und Abflüsse.

1. Wenn der Kurs auf den Kaufpreis gesetzt wird (10 EUR):

    * *Absolute Performance*
    
        - Quelle: `MVE (7 x 15) - MVB (10 x 10) + CFout (3 x 10) - CFin (0) = 35 EUR`.
        - Ziel: `MVE (3 x 15) - MVB (0) + CFout (0) - CFin (3 x 10) = 15 EUR`
        
    * *IRR* [[Gleichung](../view/reports/performance/index.md)]

        - Quelle: `(7 x 15 EUR) = (10  x 10 EUR) x (1+46%)^(365/365) - (3 x 10) x (1 + 46%)^(306/365)`
        - Ziel: `(7 x 15 EUR) = (0  x 10 EUR) x (1+62%)^(365/365) + (3 x 10) x (1 + 62%)^(306/365)`. Die Umbuchung wird am 1. März 2023 durchgeführt, mit 306 verbleibenden Tagen bis MVE.

2. Wenn der Kurs auf den historischen Preis zum Zeitpunkt gesetzt wird (12 EUR):

    * *Eltern*-Konto: `(7 x 15) - (10 x 10) + (3 x 12) - 0 = 41 EUR`.
    * *Kinder*-Konto: `(3 x 15) - 0 + 0 - (3 x 12) = 9 EUR`.

3. Wenn der Kurs auf null gesetzt wird (was in PP tatsächlich nicht möglich ist; wähle 0.1 für Tests):

    * *Eltern*-Konto: `(7 x 15) - (10 x 10) + (3 x 0) - 0 = 5 EUR`.
    * *Kinder*-Konto: `(3 x 15) - 0 + 0 - (3 x 0) = 45 EUR`.

Wie man sieht, variiert die absolute Performance stark: von positiv +41 EUR bis 5 EUR für das Quellkonto. Die schlechte Performance ist natürlich sehr verständlich. 3 Aktien aus dem Quellkonto ohne Gegenwert zu übertragen, beeinträchtigt die Performance erheblich.

Die Performance des Portfolios sollte die Summe der Konto-Performances sein, was in allen drei Fällen 40 EUR beträgt. Der MVE des Portfolios ist (7 + 3) * 14 EUR = 140 EUR. Der MVB = 10 * 10 EUR = 100 EUR. Die absolute Performance des Portfolios ist somit tatsächlich 40 EUR.
 