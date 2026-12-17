---
title: Währung
---

*Portfolio Performance* unterstützt Konten und Wertpapiere in Fremdwährungen.

- Die **Berichtswährung** wird unter *Berichte → Vermögensaufstellung* in der Werkzeugleiste oben rechts eingestellt.
- Beträge in der Berichtswährung werden in der Regel ohne die Abkürzung der Währung angezeigt, da die Ansichten sonst unnötige Informationen tragen.
- Konten und Wertpapiere können in einer Fremdwährung geführt werden. Ein Portfolio kann Wertpapiere in den unterschiedlichsten Währungen enthalten. Ein Wertpapier ohne Währung wird als *Aktienindex* interpretiert und kann daher nicht gekauft werden.
- Neben den Wechselkursen der [Europäischen Zentralbank](#referenzwechselkurse-der-europaischen-zentralbank) können auch [benutzerdefinierte Wechselkurse](#benutzerdefinierte-wechselkurse) angelegt und analog zu Wertpapieren mit Kursen der üblichen Quellen gespeist werden.
- Standardmäßig rechnet *Portfolio Performance* bei monetären Beträgen mit 2 Nachkommastellen und bei Wechselkursen mit 4 Nachkommastellen. Wird der Wechselkurs invertiert, rechnet *Portfolio Performance* mit 10 Nachkommastellen.
- Wechselkurse können in [Mengennotierung oder Preisnotierung](#notierung) dargestellt werden.
- Beträge in einer Buchung werden – wenn möglich – mit dem Wechselkurs aus der Buchung selbst umgerechnet.

## Wechselkurse anzeigen

Die verfügbaren Wechselkurse findest du unter `Ansicht → Allgemeine Daten → Währungen → Wechselkurse`. Es werden mehr als 50 Währungskombinationen wie EUR/USD bereitgestellt. Diese Wechselkurse stammen von der [Europäischen Zentralbank](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.de.html) (EZB) und reichen bis ins Jahr 1999 zurück, als der EUR auf den Finanzmärkten eingeführt wurde. Es handelt sich um Referenzkurse, die wahrscheinlich leicht von den tatsächlichen Transaktionskursen abweichen, die dein Broker oder deine Bank verwendet.

!!! Note
    Es kann nur ein Diagramm angezeigt werden; keine numerischen Daten. Das Kontextmenü des Diagramms wird [anderweitig](../view/securities/all-securities.md#diagramm-menu) beschrieben.

!!! Note
    Du kannst eine CSV-Datei mit allen Wechselkursen seit 1999 auf der Webseite [Euro foreign exchange reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.de.html) herunterladen; scrolle dazu zu den Zeitreihen.

## Notierung

Wechselkurse können in Mengen- oder Preisnotierung dargestellt werden. Diese Einstellung kann unter `Hilfe → Einstellungen → Darstellung` geändert werden.

!!! Note
    Eine indirekte (Mengen-)Notierung gibt an, wie viel ausländische Währung benötigt wird, um eine Einheit der inländischen Währung zu kaufen oder zu verkaufen. Der Preis der inländischen Währung wird in einer ausländischen Währung ausgedrückt. Für einen Bürger der Europäischen Gemeinschaft ist die Notierung EUR/USD = 1,0370 eine indirekte Notierung.
    In einer direkten (Preis-)Notierung ist die ausländische Währung die Basiswährung und die inländische Währung die Gegenwährung. Für einen Bürger der Europäischen Gemeinschaft ist die Notierung USD/EUR = 0,9643 eine direkte Notierung.

In der Eurozone, dem Vereinigten Königreich, Australien und Neuseeland wird überwiegend die Mengennotierung verwendet, anderswo ist die Preisnotierung üblich, so zum Beispiel in der Schweiz. ([Quelle: Wikipedia](https://de.wikipedia.org/wiki/Wechselkurs))

!!! example "Beispiele"
    Mengennotierung: EUR/USD 1,1232

    „Ein Euro kostet 1,1232 US-Dollar.“

    Preisnotierung: USD/EUR 0,89

    „Ein US-Dollar kostet 0,89 Euro.“

## Währungsrechner

Der zweite Reiter unter *Allgemeine Daten → Währungen → Währungsrechner* öffnet den Währungsrechner. Damit lässt sich ein beliebiger Betrag zu einem bestimmten Datum von der Basiswährung in eine Gegenwährung umrechnen. So lässt sich nachvollziehen, welchen Wechselkurs *Portfolio Performance* für eine Umrechnung verwendet.

Beispiel: Der Dirham der Vereinigten Arabischen Emirate (AED) wird zunächst in US-Dollar und anschließend in Euro umgerechnet.

Im Devisenhandel (Forex) werden Währungspaare üblicherweise als XXX/YYY dargestellt, wobei XXX die Basiswährung bezeichnet. Eine Einheit der Basiswährung XXX hat den Wert von YYY Einheiten der Gegenwährung. Am 13. Februar 2025 bedeutete der Wechselkurs EUR/USD = 1,0370, dass 1 EUR 1,0370 USD wert war.

Da EUR/USD = 1,0370 entspricht, folgt daraus, dass USD/EUR = 0,9643 ist. Welche Notierung bevorzugt wird, hängt von der inländischen Währung und davon ab, ob man lieber multipliziert oder dividiert. *Portfolio Performance* verwendet standardmäßig die Mengennotierung.

Beide Notierungen lassen sich anzeigen, indem die Schaltfläche *Wechselkurse wechseln* unter dem Datumsfeld angeklickt wird.

## Gewichtung der Wechselkurse durch Portfolio Performance

Wenn mehrere Quellen einen Kurs für dasselbe Währungspaar liefern, verwendet *Portfolio Performance* den Wechselkurs mit dem **niedrigsten Gewicht**.

| Quelle | Gewicht |
|---|---|
| Benutzerdefinierter Wechselkurs | 1 |
| Wechselkurs der Europäischen Zentralbank | 2 |
| Invertierter Wechselkurs (Umkehrkurs) | +2 |
| Kette von Wechselkursen | +1 |

Diese Gewichte stellen sicher, dass ein benutzerdefinierter Wechselkurs einem Kurs der Europäischen Zentralbank vorgezogen wird. Andererseits wird ein Wechselkurs der Europäischen Zentralbank dem Umkehrkurs eines benutzerdefinierten Wechselkurses vorgezogen. Ein direkter Wechselkurs wird einer Kette von Wechselkursen vorgezogen, die zur selben Umrechnung führen würde.

## Referenzwechselkurse der Europäischen Zentralbank

*Portfolio Performance* lädt beim Start automatisch die [Referenzwechselkurse der Europäischen Zentralbank](https://www.ecb.europa.eu/stats/exchange/eurofxref/html/index.de.html), sodass die Wechselkurse aller wichtigen Währungen vom US-Dollar bis zum Japanischen Yen, dem Britischen Pfund oder dem Schweizer Franken bekannt sind.

Laut der Webseite der Europäischen Zentralbank werden die Wechselkurse gegen 16 Uhr aktualisiert:

> Die Referenzwechselkurse werden in der Regel jeden Arbeitstag gegen 16:00 Uhr MEZ aktualisiert, außer an TARGET-Schließungstagen. Sie basieren auf einem täglichen Abstimmungsverfahren zwischen den Zentralbanken des Euroraums, das gegen 14:15 Uhr MEZ durchgeführt wird. ([Quelle](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.de.html))

## Benutzerdefinierte Wechselkurse

Benutzerdefinierte Wechselkurse sind nichts anderes als Wertpapiere, die neben Ihrer eigenen Währung eine Zielwährung haben. Die Kurse werden verwendet, um Beträge umzurechnen. Die Wechselkurse können analog zu den [historischen Kursen](../../how-to/downloading-historical-prices/index.md) geladen werden, zum Beispiel über Yahoo Finance oder per CSV-Import.

Einen benutzerdefinierten Wechselkurs legt man über das Dialogfenster *Wertpapiere → Neuen Wechselkurs anlegen...* an.

Neben der Basiswährung gibt man die Zielwährung des Wechselkurses an.

### Wechselkurse über Yahoo Finance laden

Um Wechselkurse über **Yahoo Finance** zu laden, wird ein Symbol aus Basis- und Zielwährung mit dem Suffix **=X** verwendet. Für die Umrechnung von EUR in den vietnamesischen Dong (VND) lautet das Symbol `EURVND=X`.

### Wechselkurse über eine CSV-Datei importieren

Alternativ können Wechselkurse per CSV importiert werden: `Datei → Importieren... → CSV-Dateien`. Die CSV-Datei für den Wechselkurs EUR nach VND kann mit Google Sheets über die `GOOGLEFINANCE`-Funktion für das Währungspaar `CURRENCY:EURVND` erzeugt werden, zum Beispiel für das letzte Jahr.

Die Google-Sheets-Datei lässt sich als CSV herunterladen und über den normalen CSV-Import in Portfolio Performance importieren.
