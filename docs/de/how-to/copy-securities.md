---
title: Wertpapiere von einer Portfolio-Datei in eine weitere kopieren
---

Manchmal ist es notwendig, Wertpapiere zwischen verschiedenen Portfolios zu übertragen, was das Kopieren von Informationen zwischen physischen XML-Dateien erfordert. Die Herausforderung besteht darin, dass jedes Wertpapier historische Kursdaten hat, sowie Transaktionen, die an verschiedene Einlagekonten gebunden sind.

## Drag & Drop

Nachdem zwei oder mehr Portfolios geöffnet wurden, werden sie als Tabs in der Portfolio-Leiste direkt unter der Menüleiste angezeigt. Das aktive Portfolio, typischerweise das zuletzt geöffnete, ist leicht erkennbar. Es erscheint mit einer helleren Farbe und einem x-Zeichen nach dem Namen, mit dem du den Tab schließen kannst. Um zwischen Portfolios zu wechseln, wähle einfach den entsprechenden Tab in der Portfolio-Leiste. Nur ein Portfolio kann gleichzeitig angezeigt werden.

Für Aufgaben wie das Kopieren von Wertpapieren zwischen Portfolios ist es jedoch notwendig, beide Portfolios nebeneinander sichtbar zu haben. Wertpapiere können nicht direkt per Drag & Drop oder Kopieren und Einfügen zwischen den Tabs in der Portfolio-Leiste übertragen werden.

Abbildung: Nebeneinanderanzeige von zwei Portfolios.{class=pp-figure}

![](./images/portfolios-side-by-side.png)

Um Portfolios **nebeneinander** anzuordnen, wähle eines in der Portfolio-Leiste, klicke und halte die Maus, um es an eine neue Position zu ziehen. Mit zwei Portfolios kannst du sie horizontal (links nach rechts) oder vertikal (oben nach unten) positionieren. In Abbildung 1 ist die Anordnung links nach rechts. Dieser Vorgang kann mit mehreren Portfolios wiederholt werden, sodass mehr als zwei Portfolios gleichzeitig sichtbar sind. Um die ursprüngliche Anordnung wiederherzustellen, ziehe das Portfolio zurück in die Portfolio-Leiste.

Zum **Kopieren** von Wertpapieren zwischen Portfolios müssen beide Portfolios sichtbar sein. Dann kannst du ein Wertpapier aus Portfolio A auswählen und es in die Option `Alle Wertpapiere` im Seitenpanel von Portfolio B ziehen. Dort kannst du das Wertpapier ablegen, um eine Kopie zu erstellen. Achte darauf, dass es möglich ist, versehentlich identische Wertpapiere zu erstellen (z. B. zwei Instanzen von `share-1`). Du kannst das Wertpapier auch in eine Beobachtungsliste ziehen. Es wird dann automatisch dieser Liste hinzugefügt.

!!! Wichtig
    
    Wenn du Wertpapiere per Drag & Drop von einem Portfolio in ein anderes kopierst, werden die zugehörigen Transaktionen **nicht** mitkopiert. Nur die Stammdaten des Wertpapiers, einschließlich der historischen Kursinformationen, werden in das neue Portfolio übertragen. Das bedeutet, dass alle Käufe, Dividenden oder anderen Transaktionen, die für das Wertpapier im ursprünglichen Portfolio erfasst wurden, im neuen nicht enthalten sind. In dem relativ seltenen Fall, dass du auch die Transaktionen benötigst, kannst du sie entweder manuell eingeben oder die folgende Methode verwenden.

## Exportieren & Importieren

Mit dem Menü Datei > Export > CSV-Dateien kannst du eine Liste aller Wertpapiere, historischen Kurse und Transaktionen erstellen. Siehe [Datei > Export](../reference/file/export.md) für weitere Informationen. Das Kopieren der Wertpapiere mit ihren historischen Kursen ist jedoch viel einfacher mit der oben beschriebenen Drag & Drop-Methode.

Zum Beispiel, nachdem du share-3 aus Abbildung 1 oben in demo-portfolio-03.xml gezogen hast, kannst du die Transaktionen von demo-portfolio-04.xml exportieren und in demo-portfolio-03.xml importieren. Du kannst entweder den Importtyp `Depottransaktionen` oder `Wertpapiertransaktionen` verwenden. Das Ergebnis des Exports enthält jedoch **ALLE** Transaktionen des Projekts, nicht nur die, die mit `share-3` verknüpft sind.

| Datum | Typ | Wert | Transaktionswährung | Bruttobetrag | Währung Bruttobetrag | Wechselkurs | Gebühren | Steuern | Anteile | ISIN | WKN | Ticker | Wertpapiername | Notiz |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2021-01-15T00:00 | Kauf | 155 | EUR |  |  |  | 3 | 2 | 10 |  |  | DTE.DE | share-1 | 2 |
| 2023-04-12T00:00 | Verkauf | -105 | EUR |  |  |  | 5 | 2 | 5 |  |  | DTE.DE | share-1 | 8 |
| 2022-01-14T00:00 | Kauf | 84 | EUR |  |  |  | 3 | 1 | 5 |  |  | DTE.DE | share-1 | 4 |
| 2022-09-30T00:00 | Kauf | 67 | EUR |  |  |  | 2 | 1 | 8 |  |  | TMV.DE | share-2 | 6 |
| 2023-09-12T00:00 | Kauf | 2,267.76 | USD |  |  |  | 14 | 6 | 4 |  |  | ADBE | share-3 | 10-copy |

Aus dieser Tabelle brauchst du tatsächlich nur die letzte Zeile. Beachte, dass der Kauf von share-3 in USD erfolgt. Da das Haupt-Einlagekonto auf EUR gesetzt ist, wird dies einen Fehler erzeugen, es sei denn, du änderst (über das Kontextmenü) das Einlagekonto für diese bestimmte Transaktion auf USD.

Wie in Abbildung 2 zu sehen ist, werden alle Transaktionen importiert (grüner Häkchen links). Du kannst die ersten vier über das Kontextmenü `Nicht importieren` ausschließen (siehe Abbildung 2). Alternativ kannst du die unerwünschten Transaktionen aus der ursprünglichen CSV-Datei löschen, bevor du sie importierst.

Abbildung: Import von Transaktionen mit Änderung des Einlagekontos und Ausschluss. {class=pp-figure}

![](images/copy-securities-import-transactions.png)

Eine effizientere Methode, die gewünschten Transaktionen auszuwählen, ist, von der Ansicht `Alle Transaktionen` aus zu beginnen. Diese Liste kann umfangreich sein, aber du kannst sie mit der Suchfunktion filtern. Zum Beispiel wird die Eingabe von `share-3` die Transaktionen auf nur die anzeigen, die mit dem Wertpapier `share-3` verknüpft sind. Alternativ kannst du die Filterfunktion unter [Ansicht > Konten > Alle Transaktionen](../reference/view/accounts/all-transactions.md) nutzen. Du kannst die Liste weiter einschränken, indem du einzelne Transaktionen auswählst (siehe nächstes Thema).

Sobald du die Liste gefiltert hast, kannst du sie als CSV- oder JSON-Datei exportieren. Klicke auf die Export-Daten-Schaltfläche (oben rechts mit einem nach oben zeigenden Icon), um entweder alle angezeigten Transaktionen oder nur die ausgewählten zu exportieren.

## Kopieren und Einfügen

Manchmal ist es einfacher, die gewünschten Transaktionen manuell zu kopieren und einzufügen, obwohl weiterhin ein CSV-Dateiformat für den Import erforderlich ist.

1. Wähle das gewünschte Wertpapier im Hauptbereich. Navigiere zum Transaktionen-Tab im Informationsbereich (siehe Abbildung 1). Nur die Transaktionen des ausgewählten Wertpapiers werden im Informationsbereich angezeigt. Wenn du mehr als ein Wertpapier im Hauptbereich auswählst, werden nicht alle Transaktionen angezeigt, sondern nur die des "aktiven" Wertpapiers.
2. Um alle Transaktionen auszuwählen, bewege den Cursor über die oberste Zeile, klicke, halte SHIFT (Windows) gedrückt und klicke auf die letzte Zeile. Damit werden alle Zeilen zwischen der ersten und letzten ausgewählt.
3. Für eine nicht zusammenhängende Auswahl klicke auf die erste Zeile, halte CTRL (Windows) gedrückt und klicke auf die folgenden Zeilen.
4. Sobald alle gewünschten Zeilen ausgewählt sind, drücke CTRL+C (Windows), um den Inhalt in die Zwischenablage zu kopieren.
5. Gehe zu einer Tabellenkalkulation oder einem Texteditor und füge den Inhalt ein. Portfolio Performance verwendet den TAB-Code als Trennzeichen.
6. Leider wird die Kopfzeile nicht mitkopiert. Daher solltest du entweder die Felder während des Importprozesses zuordnen (du kannst dafür eine [Vorlage](../reference/file/import/csv-import.md) verwenden) oder sie manuell zum eingefügten Inhalt hinzufügen.
7. Du musst die Datei weiterhin mit der Endung CSV speichern und importieren.

Diese Technik funktioniert auch in der Ansicht `Alle Transaktionen` (siehe vorheriges Thema).

## Kopieren zwischen XML

Theoretisch könnte man auch den Transaktionscode zwischen den beiden XML-Dateien kopieren. Allerdings ist der XML-Code auf Geschwindigkeit optimiert, was die Lesbarkeit beeinträchtigt. Eine Kauftransaktion wird zum Beispiel durch folgenden Code dargestellt:

```
<account-transaction>
    <uuid>0e6a94e5-da57-44d4-aeb1-37dc792d40ef</uuid>
    <date>2024-03-14T00:00</date>
    <currencyCode>EUR</currencyCode>
    <amount>19800</amount>
    <security reference="../../../../../securities/security[2]"/>
    <crossEntry class="buysell">
        <portfolio>
            <uuid>c1c03e7d-c320-4167-8737-2f35cfb1a2e0</uuid>
            <name>broker-1</name>
            <isRetired>false</isRetired>
            <referenceAccount reference="../../../../.."/>
            <transactions>
                <portfolio-transaction>
                    <uuid>75c79e11-4c3d-4b39-bf91-08ab04fe0088</uuid>
                    <date>2024-03-14T00:00</date>
                    <currencyCode>EUR</currencyCode>
                    <amount>19800</amount>
                    <security reference="../../../../../../../../../../../securities/security[2]"/>
                    <crossEntry class="buysell" reference="../../../.."/>
                    <shares>9900000000</shares>
                    <updatedAt>2024-03-14T10:06:25.707240300Z</updatedAt>
                    <type>BUY</type>
                </portfolio-transaction>
            </transactions>
            <attributes>
                <map/>
            </attributes>
            <updatedAt>2024-03-13T18:11:15.593620500Z</updatedAt>
        </portfolio>
        <portfolioTransaction reference="../portfolio/transactions/portfolio-transaction"/>
        <account reference="../../../.."/>
        <accountTransaction reference="../.."/>
    </crossEntry>
    <shares>0</shares>
    <updatedAt>2024-03-14T10:06:25.707240300Z</updatedAt>
    <type>BUY</type>
</account-transaction>
```

In der Praxis wird der XML-Code für ein mittelgroßes Projekt mit einigen Transaktionen und historischen Kursen oft zu groß und komplex, um sicher darin navigieren zu können. Zusätzlich setzen relative Referenzen wie `<security reference="../../../../../../../../../../../securities/security[2]"/>` – die das Ergebnis der Optimierung sind – eine identische Struktur zwischen Quell- und Ziel-XML voraus, insbesondere hinsichtlich der Wertpapierliste. Außerdem ist diese Methode natürlich nicht auf binär codierte Portfolios anwendbar.
