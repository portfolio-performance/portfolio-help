---
title: Tausch von Wertpapieren buchen
description: Den Tausch eines Wertpapiers gegen ein anderes, zum Beispiel bei Kryptowährungen oder Fonds, als Verkauf mit anschließendem Kauf buchen.
---

Du tauschst ein Wertpapier direkt gegen ein anderes, zum Beispiel Bitcoin gegen Ether oder einen Fonds gegen einen anderen. Portfolio Performance (PP) hat dafür keinen eigenen Buchungstyp. Buche den Tausch mit zwei Buchungen nacheinander: einem [Verkauf und einem Kauf](../reference/transaction/buy-sell.md).

## Den Tausch buchen

Angenommen, du tauschst 0,1 Bitcoin gegen Ether. An diesem Tag ist ein Bitcoin 80.000 EUR wert und ein Ether 2.500 EUR. Der Tausch hat also einen Wert von 0,1 × 80.000 EUR = 8.000 EUR, und du erhältst 8.000 EUR / 2.500 EUR = 3,2 Ether.

1. Buche einen Verkauf über das Menü `Buchung > Verkauf`. Wähle Bitcoin, den Tag des Tauschs und ein Konto aus. Trage 0,1 Stück zu einem Kurs von 80.000 EUR ein.
2. Buche einen Kauf über das Menü `Buchung > Kauf`. Wähle Ether und verwende denselben Tag und dasselbe Konto. Trage 3,2 Stück zu einem Kurs von 2.500 EUR ein.

Verkauf und Kauf gleichen sich aus, der Kontostand ändert sich also nicht.

Weißt du nur, wie viele Einheiten du erhalten hast, trage sie als `Stück` und den Wert des Tauschs als `Bruttowert` ein. PP berechnet dann den Kurs.

## Fonds tauschen

Bei manchen Banken und Brokern kannst du einen Fonds mit einem einzigen Auftrag in einen anderen tauschen. Buche das genauso: Verkaufe den alten Fonds und kaufe den neuen. Übernimm Tag, Stückzahl und Betrag für jeden Fonds aus der Abrechnung. Weichen die beiden Beträge voneinander ab, bleibt die Differenz auf dem Konto oder wird davon abgebucht.

Die DekaBank zum Beispiel führt beide Teile im Quartalsbericht als `Verkauf / Tausch` und `Kauf / Tausch` auf. [Importierst du das PDF-Dokument](../reference/file/import/pdf-import.md), bucht PP Verkauf und Kauf für dich.

## Automatische Umstellung

Manchmal ersetzt ein Anbieter ein Wertpapier ohne dein Zutun, zum Beispiel wenn ein Krypto-Token auf einen neuen umgestellt wird. Buche auch das als Verkauf und Kauf.

Angenommen, du hältst 1.000 alte Token und erhältst für jeden davon 5 neue. An diesem Tag ist ein alter Token 0,50 EUR wert. Verkaufe die 1.000 alten Token für 500 EUR und kaufe 5.000 neue Token für 500 EUR. Daraus ergibt sich ein Kurs von 0,10 EUR.

Schließen sich zwei Unternehmen zusammen, hilft dir die Seite [Zusammenschluss (Fusion) zweier Firmen](recording-merger.md).

## Auswirkung auf die Berichte

Der Verkauf schließt den [Trade](../reference/view/reports/performance/trades.md) des alten Wertpapiers und realisiert dessen Gewinn oder Verlust. Mit dem Kauf beginnt ein neuer Trade, dessen Kaufpreis der Wert am Tag des Tauschs ist.

Du könntest auch eine [Auslieferung und eine Einlieferung](../reference/transaction/delivery.md) buchen. Dann brauchst du kein Konto, PP behandelt die Lieferungen aber wie eine Entnahme und eine Einlage.

!!! note "Hinweis"
    Diese Seite beschreibt, wie du einen Tausch in PP buchst. Sie sagt nichts darüber, wie er versteuert wird. Die Regeln hängen von deinem Land ab.
