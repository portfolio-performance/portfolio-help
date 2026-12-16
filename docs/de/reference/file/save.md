---
title: Speichern - Speichern unter - Alle speichern
---
# Datei &rsaquo; Speichern - Speichern unter - Alle speichern

## Speichern

Abbildung: Dateiformat-Auswahl.{class=align-right style="width:20%"}

![](./images/pick-file-format.png)

Mit dem Menü `Datei > Speichern` kannst du dein Portfolio speichern, ohne dass du etwas weiter eingreifen musst – es wird der bestehende Name und das bestehende Dateiformat verwendet. Wenn die Datei noch nie gespeichert wurde, erscheint ein Dialog `Dateiformat auswählen` (siehe Abbildung 1) mit drei Optionen. Diese Optionen werden im folgenden Abschnitt erläutert. Nach der Auswahl des Dateiformats kannst du wie bei der Option `Datei > Speichern unter` aus dem Menü vorgehen.

## Speichern unter

Die Option `Datei > Speichern unter` bietet die drei Dateiformat-Optionen als Untermenüs. Im nächsten Schritt kannst du den Dateinamen eingeben und den Speicherort festlegen. Diese Option ermöglicht es, eine neue Kopie einer zuvor gespeicherten Datei in einem anderen Dateiformat und/oder mit einem anderen Namen zu erstellen, während die Originaldatei erhalten bleibt.

## Alle speichern

Wenn mehr als ein Portfolio geöffnet ist, speichern die oben genannten Befehle nur das aktive Portfolio. Verwende die Option `Alle speichern`, um alle geöffneten Dateien gleichzeitig zu speichern. 

Abbildung: Dialog nach dem Schließen der App mit zwei aktualisierten Portfolios.{class=pp-figure}

![](./images/app-close.png)

Beim Schließen eines Portfolios, das seit dem Öffnen geändert wurde, erscheint ein Dialog `„xxx.xml wurde geändert. Möchtest du die Änderungen speichern?"`. Beim Schließen der Anwendung mit mehreren aktualisierten Projekten erscheint der Dialog aus Abbildung 2.

## XML-Format

Alle Daten deines Portfolios werden in einer XML-Datei (eXtensible Markup Language) gespeichert. Dies ist ein für Menschen lesbares Dateiformat. Zum Beispiel ist die folgende XML-Datei [test.xml](../../assets/test.xml) ein sehr einfaches Portfolio mit einem Wertpapier (`share-1`) und zwei Transaktionen (eine Einzahlung und ein Kauf). Du kannst den XML-Inhalt anzeigen, indem du die Datei mit einem Texteditor (z. B. Notepad++) öffnest. Hier eine kurze Beschreibung der wichtigsten Elemente:

- `<securities>`: Enthält Informationen über Wertpapiere, einschließlich Details wie UUID, Name, Währungscode, Ticker-Symbol, Feed, historische Preise und Attribute.
    `<prices>`: Enthält historische Preisinformationen für ein Wertpapier.
    `<latest>`: Liefert die neuesten Details für ein Wertpapier, einschließlich Hoch, Tief und Volumen.

- `<accounts>`: Enthält Details zu Kundenkonten, einschließlich UUID, Name, Währungscode und Transaktionen.

- `<transactions>`: Repräsentiert Finanztransaktionen innerhalb eines Kontos, einschließlich Details wie UUID, Datum, Währungscode, Betrag und Typ.

- `<portfolios>`: Enthält Verweise auf Portfolios, die mit Konten verbunden sind.

- `<dashboards>`: Enthält Informationen zu Kunden-Dashboards, einschließlich Name, Konfiguration, Spalten und Widgets.

- `<properties>`: Enthält kundenspezifische Eigenschaften, wie Details zum Wertpapier-Chart.
- `<settings>`: Enthält verschiedene Einstellungen, einschließlich Lesezeichen und Attributtypen.
- `<configurationSets>`: Speichert Konfigurationssätze mit spezifischen Daten.

Unten siehst du den XML-Code für die Kauftransaktion in Abbildung 3.

Abbildung: Beispiel einer Kauftransaktion.{class=pp-figure}

![](./images/mnu-transaction-buy-share-microsoft.png)

Diese einzelne Kauftransaktion wird mit dem folgenden XML-Code dargestellt.

``` xml
<transactions>
   <portfolio-transaction>
      <uuid>72bf2b32-60a5-4c99-ba6d-d3ab695624e5</uuid>
      <date>2023-09-10T00:00</date>
      <currencyCode>USD</currencyCode>
      <amount>174635</amount>
      <security reference="../../../../../../../../../../../securities/security"/>
      <crossEntry class="buysell" reference="../../../.."/>
      <shares>500000000</shares>
      <note>First buy on advice of ...</note>
      <units>
         <unit type="FEE">
            <amount currency="USD" amount="3000"/>
          </unit>
         <unit type="TAX">
            <amount currency="USD" amount="4500"/>
         </unit>
      </units>
      <updatedAt>2023-09-10T18:43:28.135529700Z</updatedAt>
         <type>BUY</type>
   </portfolio-transaction>
</transactions>

```
Wie du sehen kannst, besteht nahezu eine Eins-zu-eins-Beziehung zwischen dem Eingabeformular der Kauftransaktion und dem XML. Beachte, dass Portfolio Performance intern mit Nano-Einheiten (10^9) für die Anzahl der Anteile und Hekto-Einheiten (10^2) für den Preis arbeitet.

Die PortfolioPerformance Mobile-App, die im Februar 2024 eingeführt wurde, unterstützt das XML-Dateiformat nicht.


## Passwortgeschützt (AES-256)

AES-256-Verschlüsselung ist eine Methode, um deine Daten zu schützen, indem sie in einen Code umgewandelt werden, der nur mit einem eindeutigen Schlüssel zugänglich ist. Diese Verschlüsselungstechnik verwendet einen 256-Bit-Schlüssel, eine Zeichenkette aus 256 Nullen und Einsen, um die Daten zu verschlüsseln und zu entschlüsseln. Wenn Daten mit AES-256 verschlüsselt werden, werden sie in eine zufällige Zeichenfolge umgewandelt, die ohne den Schlüssel nicht lesbar ist. Um diesen Schlüssel zu erzeugen, benötigt Portfolio Performance ein Passwort mit mindestens 6 Zeichen. Ein längeres und komplexeres Passwort bietet jedoch mehr Zufälligkeit und Unvorhersehbarkeit, was es schwieriger macht, es zu erraten.

Abbildung: Das Speichern eines Portfolios mit AES-256-Verschlüsselung erfordert ein Passwort.{class=pp-figure}

![](./images/mnu-save-encrypted.png)


## Binär

Eine XML-Datei ist ein für Menschen lesbares Dateiformat (siehe oben für ein Beispiel). Ein binäres Format ist kompakter und effizienter, daher kann eine Datei viel schneller geöffnet und gespeichert werden. Allerdings ist sie nicht mehr für Menschen lesbar. Weitere Informationen findest du in [Issue #2363](https://github.com/portfolio-performance/portfolio/issues/2363); beachte beispielsweise den Vergleich der Öffnungsgeschwindigkeit eines Projekts mit 720 Wertpapieren und 1,3 MB historischen Kursen.

Eine passwortgeschützte oder binäre Datei von einer regulären XML-Datei zu unterscheiden, ist anhand der Dateiendung möglich. Verschlüsselte und binäre Dateien haben die Endung .portfolio statt XML.
