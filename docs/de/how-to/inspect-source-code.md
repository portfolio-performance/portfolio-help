---
title: Quellcode untersuchen
lastUpdate: 2023-11-05
---

Bei der Verwendung von Portfolio Performance stoßt du manchmal auf Ergebnisse, die du nicht vollständig verstehst. Portfolio Performance bemüht sich bereits sehr, seine Berechnungen und Ergebnisse zu erklären, indem es Zwischenergebnisse, Popovers mit detaillierten Informationen und Möglichkeiten bietet, die Daten in verschiedenen Formaten zu exportieren, um sie mit anderen Tools wie Excel weiter zu analysieren.

Eine weitere Möglichkeit ist die Untersuchung des Quellcodes oder der XML-Datei. Die Schönheit von Open-Source-Software wie Portfolio Performance ist, dass der Quellcode readily verfügbar ist. Die Untersuchung des Codes bietet einen einzigartigen Einblick in die Messung und Berechnung.

## Beispiel 1: Wie wird der Volatilitätsindikator berechnet?

Das Performance-Dashboard (Ansicht > Berichte > Performance) zeigt mehrere Indikatoren für Performance und Risiko, einschließlich des Volatilitätsindikators. Aus anderen Quellen, wie [Investopedia's How Do You Calculate Volatility in Excel?](https://www.investopedia.com/ask/answers/021015/how-can-you-calculate-volatility-excel.asp), weiß man, dass Volatilität oft durch die Standardabweichung zwischen Renditen einer Investition gemessen wird. Eine typische Excel-Formel sieht wie folgt aus: `= STDEV.S(A1:A100) * SQRT(100)`, assuming dass die täglichen Renditen im Bereich A1:A100 in Excel liegen.

Wenn du dies auf dein Portfolio anwendest, erhältst du unterschiedliche Ergebnisse. Also entscheidest du dich, den Quellcode zu untersuchen.

1. Navigiere zum GitHub-Quellcode: [https://github.com/portfolio-performance/portfolio](https://github.com/portfolio-performance/portfolio). Die Software ist in Java geschrieben und in mehrere Module strukturiert.
2. Verwende die Suchleiste ganz oben im Fenster, um im Repository zu suchen: `portfolio-performance/portfolio`. Gib einen relevanten Suchbegriff wie „volatility" ein, um den Quellcode zu finden, in dem dieser Begriff erwähnt wird. Scrolle durch die verschiedenen Module, um ein Gefühl zu bekommen. Es wird ziemlich offensichtlich sein, warum `volatility` in diesen Modulen auftaucht.

    Abbildung: Ergebnis der Suche „Volatility" im GitHub-Repo von PP. {class=pp-figure}

    ![](./images/source-code-search-volatility.png)

3. Das erste Modul (name.abuchen.portfolio/src/name/abuchen/portfolio/math/Risk.java) ist am relevantesten. Es geht um „Risiko" in einem Ordner namens „portfolio/math". Klicke innerhalb des Kastens, um den Code zu sehen.
4. Sofort wirst du zu Zeile 111 geführt, wo die Java-Klasse „Volatility" beginnt. Einige Zeilen weiter wird etwas namens „averageLogReturn" berechnet. Die Untersuchung des Codes dieser Funktion zeigt, dass sie das arithmetische Mittel der Renditen berechnet, aber offenbar den natürlichen Logarithmus von (1 + Rendite) verwendet. Da ein Logarithmus nicht aus einer negativen Zahl berechnet werden kann, wird 1 addiert.
5. Dieser Durchschnitt wird dann verwendet, um die Standardabweichung zu berechnen, wiederum mit den Werten von (natürlichem) log(1 + Rendite). Da die Standardabweichung unabhängig vom tatsächlichen Durchschnitt ist, spielt die Addition von 1 keine Rolle.
6. An diesem Punkt wird offensichtlich, dass deine eigene Excel-Berechnung die falsche Eingabe verwendet. Wenn du zur ursprünglichen Formel zurückgehst und sie in `= STDEV.S(B1:B100) * SQRT(100)` änderst, wobei Spalte B die logarithmischen Werte der Renditen wie `=LN(1 + A1)` enthält, erhältst du genau dieselbe Volatilität wie PP.
7. Natürlich hättest du auch die Dokumentation lesen können. Eine Erklärung zur Volatilität und warum natürliche Logarithmen verwendet werden, findet sich unter Grundlegende Konzepte > Risiko.
