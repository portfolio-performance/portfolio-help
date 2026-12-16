---
title: Dividende
---

Eine Dividende ist eine Ausschüttung von Gewinnen eines Unternehmens an seine Aktionäre. Wenn die Ausschüttung in bar erfolgt, sollte dieser Transaktionstyp verwendet werden. Für eine Wahl- oder Aktien dividende siehe [Umgang mit Wahldividenden](../../how-to/handling-choice-dividend.md) im How-to-Bereich.

## Eine Dividende erfassen
Mit dem Menü `Transaction > Dividend` kannst du die Dividendenzahlung in deinem Depot erfassen. Du kannst auch das Kontextmenü durch Rechtsklick nutzen. Wenn ein Wertpapier ausgewählt wurde, wird das Feld `security` automatisch vorausgefüllt.

Abbildung: Dividenden-Dialogfeld für Zahlungen in gleicher und unterschiedlicher Währung. {class=pp-figure}

![](images/dividend.svg)

- **Wertpapier**: Eine Dividende ist an ein Wertpapier gebunden, häufig an eine Aktie eines Unternehmens. Dividenden können jedoch auch verwendet werden, um die [Zinszahlung](../../getting-started/manage-portfolio/bonds.md#buchen-der-zinszahlung) einer Anleihe zu erfassen. Verwende das Dropdown-Menü, um das Wertpapier auszuwählen, aus dem die Dividende stammt.
- **Konto**: Da die Dividende eine Barzahlung ist, benötigst du ein Einlagekonto, um sie zu erfassen. Bitte beachte, dass wenn die Währung des Wertpapiers und des Einlagekontos nicht übereinstimmen, zusätzliche Felder im Dialogfeld angezeigt werden (Abbildung 1; rechtes Panel).
- **Datum**: Es gibt vier [Daten](https://www.investopedia.com/terms/d/dividend.asp), die im Zusammenhang mit Dividenden relevant sind. Möglicherweise ist das Zahlungsdatum das naheliegendste für die Verwendung in PP. Du kannst optional das Ex-Datum einer Dividende erfassen, indem du das Kontrollkästchen aktivierst und ein Datum eingibst. Das Ex-Datum ist das Datum, an dem das Instrument an der Börse ohne die Dividende gehandelt wird. Derzeit wird dieses Datum nicht verwendet und ist rein informativ. Es könnte verwendet werden, um die Performance genauer zu berechnen (die Preisadjustierung erfolgt am Ex-Datum) und um Dividenden genauer den Positionen zuzuordnen; siehe auch unten für ein Beispiel der Performanceberechnung.
- **Anteile**: Eine Dividende wird pro Anteil gezahlt. Die Anzahl der Anteile wird automatisch ausgefüllt, wenn ein Datum ausgewählt wird. Du kannst die Anzahl manuell ändern; wenn ein anderes Datum ausgewählt wird, wird die Anzahl auf die tatsächlich zu diesem Zeitpunkt verfügbare zurückgesetzt.
- **Dividendenzahlung pro Anteil**: Dies ist der Betrag, den das Unternehmen pro Anteil vereinbart hat. Dein Broker stellt dir diese Informationen zur Verfügung. Die Währung wird durch das Anteil bestimmt. Viele Finanzseiten wie [Yahoo Finance](https://finance.yahoo.com/quote/MSFT/history?filter=div) oder [investing.com](https://www.investing.com/dividends-calendar/) bieten historische Übersichten über Dividendenzahlungen.
- **Bruttowert**: Der Bruttowert wird automatisch als Anteile multipliziert mit der Dividendenzahlung pro Anteil berechnet. Du kannst diesen Wert ändern, was jedoch automatisch die Dividendenzahlung pro Anteil verändert.
- **Kurs**: Dieses Feld erscheint, wenn die Währung des Wertpapiers und des Einlagekontos nicht übereinstimmen. Der [Kurs](../view/general-data/currencies.md) wird für das eingegebene Datum von der EZB abgerufen. Der Wert kann manuell geändert werden. Wenn ein anderes Datum ausgewählt wird, wird ein neuer Wert von der EZB abgerufen. Du kannst auch die `Invert`-Schaltfläche verwenden, um die Umrechnungsrichtung zu ändern, zum Beispiel von EUR zu USD oder umgekehrt. Der Bruttowert in der Fremdwährung wird berechnet, und zusätzliche Felder für Gebühren und Steuern werden angezeigt.
- **Gebühren und Steuern**: Können separat erfasst werden; auch in der Fremdwährung.
- **Gutschrift**: Dies ist der berechnete Nettowert, also der Bruttowert minus Gebühren und Steuern. Wenn dieser Wert manuell geändert wird, beeinflusst dies den Bruttowert und damit auch die Dividende pro Anteil.
- **Notiz**: Zusätzliche textliche Informationen zu dieser Dividendenzahlung.

## Auswirkung auf die Performance

**Steuern** werden auf Portfolioebene in die Performanceberechnung einbezogen, aber auf Wertpapierebene von der Berechnung ausgeschlossen. **Gebühren** werden immer einbezogen. Der Grund liegt darin, was jede Kennzahl messen soll: Die Portfolio-Performance verfolgt, wie sich dein Vermögen entwickelt, während die Wertpapier-Performance misst, wie gut ein Instrument aus sich heraus performt.

Auf **Portfolioebene** werden Gebühren und Steuern identisch behandelt. Beide repräsentieren echtes Geld, das das Portfolio dauerhaft verlässt — an einen Broker gezahlt oder von den Steuerbehörden einbehalten. Sie reduzieren das Einlagekonto und damit den Endwert des Portfolios. Je mehr du an Gebühren und Steuern zahlst, desto niedriger ist deine Rendite.

Auf **Wertpapierebene** liegt der Fokus auf der Investition selbst, unabhängig vom Anleger. Gebühren werden einbezogen, weil sie eng mit dem Wertpapier verbunden sind: Einige Wertpapiere sind teurer zu handeln als andere. Steuern hingegen hängen stärker vom Anleger ab — in welchem Land er lebt, wann das Einkommen besteuert wird und seine breitere finanzielle Situation. Da Steuern kein stabiles oder vergleichbares Merkmal des Wertpapiers sind, werden sie aus der Berechnung ausgeschlossen, um sicherzustellen, dass die Performance die Investition und nicht den individuellen Anleger widerspiegelt.

 Eine ausführliche Erklärung der Performanceberechnung findest du in [Konzepte > Performance](../../concepts/performance/index.md).

