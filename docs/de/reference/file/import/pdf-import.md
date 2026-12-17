---
title: Import von PDF-Dokumenten
---

Banken und Broker stellen dir oft Transaktionsbelege (Kauf, Verkauf, Dividende usw.) auf Papier oder im PDF-Format zur Verfügung. Portfolio Performance kann PDF-Dokumente von mehr als 90 Banken und Brokers lesen und die darin beschriebenen Transaktionen importieren. Das PDF in Abbildung 1 beschreibt eine (fiktive) Kauftransaktion von einem australischen Broker. Wenn du dem Beispiel folgen möchtest, kannst du das [PDF-Dokument](../../../assets/SelfwealthBuy01.pdf) herunterladen.

Abbildung: Kaufbeleg von SelfWealth über 25 Stück Beta SP500 YieldMax. {class=pp-figure}

![](images/testPDF-buy.png)

## Prüfen, ob ein Importer existiert

Portfolio Performance muss einige Details über das PDF-Dokument deiner Bank oder deines Brokers „kennen". Zum Beispiel wird die Art der Transaktion in Abbildung 1 durch den Titel „Buy Confirmation" erkannt, und das Tickersymbol (UMAX) ist unter der Spaltenüberschrift „Security Code" angegeben. Portfolio Performance muss diese Details für jede Transaktion erkennen, um den notwendigen Inhalt aus dem PDF extrahieren zu können. Daher hat Portfolio Performance für jede unterstützte Bank oder jeden Broker einen spezifischen Importer (Parser) entwickelt, der die verschiedenen [Transaktionstypen](../../transaction/index.md) kennt. Für die Entwicklung dieser Importer ist Portfolio Performance auf Informationen angewiesen, die von seinen Nutzern bereitgestellt werden (siehe [Anfordern eines neuen Importers](pdf-import.md#anfordern-eines-neuen-importers)).

Um zu prüfen, ob deine Bank oder dein Broker unterstützt wird, versuche, ein PDF-Dokument zu importieren (siehe nächsten Abschnitt). Der Importassistent erkennt es entweder automatisch oder zeigt eine Fehlermeldung mit allen Banken/Brokers an, die er versucht hat. Du kannst auch im [Forum](https://forum.portfolio-performance.info/c/english/) nach dem Begriff `PDF import` oder `PDF import [name-of-your-bank-or-broker]` suchen, um zu sehen, ob ein Importer für dein Institut verfügbar ist oder ob es Probleme damit gibt. Wenn der Importer existiert, kannst du zum nächsten Abschnitt übergehen. Andernfalls musst du zuerst einen neuen Importer anfordern (siehe [Anfordern eines neuen Importers](pdf-import.md#anfordern-eines-neuen-importers)).

## Ein PDF importieren

Verwende das Menü `Datei > Importieren > PDF Bankdokumente importieren` oder das Kürzel `CTRL+I, P` und navigiere zu dem PDF-Dokument auf deinem lokalen System. Du kannst *mehr als ein* PDF-Dokument auswählen. Wenn ein Dokument von Portfolio Performance erkannt wird (d. h. ein Importer für die Bank oder den Broker dieses Dokuments existiert), wird ein Dialogfenster `Transaktion importieren` angezeigt, wie in Abbildung 2.

In diesem speziellen Fall gibt es ein kleines Problem und der Importvorgang konnte nicht vollständig ausgeführt werden. Die Fehlermeldung unten gibt einen Hinweis: Das Girokonto `Call Money Account` aus dem Demo-Kommer-Depot wird für die Abwicklung der Transaktion verwendet, aber dieses Girokonto ist in EUR, während die Transaktionswährung AUD ist. Die Auswahl (oder Erstellung) eines AUD-Girokontos behebt das Problem. Beachte, dass in Abbildung 2 zwei Vorgänge geplant sind: (1) die Kauftransaktion und (2) die Erstellung des Wertpapiers `Beta S&P500 Yieldmax`. Wenn dieses Wertpapier bereits im Depot existiert, verwendet der Importassistent das vorhandene Wertpapier.

Abbildung: Importierte Transaktion aus dem PDF von Abbildung 1. {class=pp-figure}

![](images/testPDF-buy-import.png)


Abbildung: Suche nach Anbietern historischer Kurse (Beispiel verfügbar im Portfolio-Bericht). {class=align-right style="width:60%"}

![](images/testPDF-buy-create-security.png)

Bei einem neuen Wertpapier wird ein Fenster `Suche nach Anbietern historischer Kurse` angezeigt. Wenn das Wertpapier auf [Portfolio Performance (integriert)](../../../how-to/downloading-historical-prices/portfolioperformance.md) gelistet ist, können die historischen Kurse automatisch hinzugefügt werden. Andernfalls wird das Wertpapier erstellt, aber du musst die Datenquelle manuell bearbeiten, um die [historischen Kurse herunterzuladen](../../../how-to/downloading-historical-prices/index.md).

<br style="clear:both;">

## Anfordern eines neuen Importers

Wenn Portfolio Performance keinen PDF-Importer für deine Bank/deinen Broker oder für den spezifischen Transaktionstyp, den du benötigst, hat, kannst du die Entwicklung dieses Importers anfordern. Weitere Informationen findest du unter [How-to > Anfordern eines neuen PDF-Importers](../../../how-to/requesting-new-importer.md).
