---
title: How-to
---




Abbildung: Documentation framework.{class=align-right style="width:50%"}

![](../images/doku_framework.svg)


Dieser Abschnitt des Handbuchs soll dir helfen, alle Merkmale und Funktionen von Portfolio Performance in einer realen Arbeitsumgebung zu nutzen. Im Gegensatz zum Abschnitt "Erste Schritte", der allgemeiner gehalten ist und vereinfachte Beispiele verwendet, zeigt dir der Abschnitt "How-to", wie du das Programm in einer realen Umgebung mit realen Daten nutzen kannst.

Der Abschnitt "How-to" behandelt Themen wie [unterschiedliche Währungen](../reference/file/currency.md)

 [Reinvestieren von Dividenden](handling-choice-dividend.md), Erfassen von [Aktiensplits](recording-stock-split.md) und [Spin-offs](recording-spin-off.md), [Herunterladen von historischen Kursen](downloading-historical-prices/index.md) aus verschiedenen Quellen und vieles mehr.

Nachfolgend findest du eine kurze Zusammenfassung jedes Themas, alphabetisch sortiert.

- [Benchmarking deines Portfolios](./benchmarking.md): Beim Benchmarking vergleichst du die Wertentwicklung deines Portfolios mit Finanzindizes wie dem *S&P 500*. Dieser Abschnitt erklärt, wie du Indizes aus Quellen wie Yahoo Finance oder investing.com findest und hinzufügst. Er behandelt außerdem, wie du Benchmarks in Performance-Charts anzeigst und die Wertentwicklung deines Portfolios mit diesen Benchmarks vergleichst.

- [Wertpapiere zwischen Portfolios kopieren](./copy-securities.md): Diese Seite erklärt, wie du Wertpapiere zwischen verschiedenen Portfolios in Portfolio Performance übertragen kannst. Dabei werden Methoden wie *Drag & Drop*, *Exportieren & Importieren* sowie *Kopieren und Einfügen* (mit einer Zwischen-CSV-Datei) behandelt. Die Seite geht auch auf die Schwierigkeiten beim Kopieren zwischen XML-Dateien ein.

- [Historische Kurse herunterladen](./downloading-historical-prices/index.md) bietet verschiedene Methoden und Quellen, um historische Kurse zu beziehen. Die meisten Wertpapiere werden von [Portfolio Performance](downloading-historical-prices/portfolioperformance.md) oder [Yahoo Finance](downloading-historical-prices/yahoo-finance.md) abgedeckt. In manchen Fällen sind ausgefeiltere Methoden nötig, etwa das Herunterladen aus einer [CSV-Datei](downloading-historical-prices/csv-file.md), die Nutzung eines [JSON-Kursdaten-Anbieters](downloading-historical-prices/json.md) oder das Auslesen einer [Tabelle auf einer Website](downloading-historical-prices/table-website.md). Es gibt viele weitere Quellen wie [Alpha Vantage](downloading-historical-prices/alpha-vantage.md), [EODHD](downloading-historical-prices/eodhd.md) und [Morningstar](downloading-historical-prices/morningstar.md).

- [Choice-Dividenden verarbeiten](handling-choice-dividend.md) behandelt Dividenden mit Wahlrecht, bei denen Aktionäre zwischen einer Bar- oder einer Aktienzahlung wählen können. Der Abschnitt zeigt praktische Wege, solche Buchungen in Portfolio Performance zu erfassen.

- [Wertpapiere in GBX importieren](import-gbx.md) ist eine kurze Anleitung für den Import von Buchungen und Wertpapieren, die in GBX (Pennys) notiert sind. Dabei geht es vor allem darum, Wertpapiere in der richtigen Währung anzulegen und die Buchungsdaten für den Import als CSV-Datei aufzubereiten.

- [Quellcode untersuchen](inspect-source-code.md) zeigt, wie du den Quellcode von Portfolio Performance auf GitHub ansehen kannst, um Berechnungsmethoden zu verstehen, beispielsweise den Volatilitäts-Indikator.

- [Kapitalrückzahlungen buchen](recording-return-of-capital.md) zeigt, wie du die Rückzahlung eines Teils deines eingesetzten Geldes buchst und warum der Einstandspreis dabei gleich bleibt.

- Eine [Fusion](recording-merger.md), [Abspaltung](recording-spin-off.md) oder einen [Aktiensplit](recording-stock-split.md) zu buchen, ist im Portfolioalltag durchaus üblich. Diese Seiten diskutieren verschiedene Vorgehensweisen, angewandt auf reale Beispiele wie den Aktiensplit von Amazon, die Abspaltung der Daimler Truck Holding AG und die Fusion der Unipol Gruppo. Der Abschnitt zur [Insolvenz](insolvency.md) erklärt, wie du mit Wertpapieren insolventer Unternehmen umgehst, einschließlich der Deaktivierung automatischer Kursupdates, dem Löschen historischer Kurse und der manuellen Anpassung der Wertpapierwerte.

- [Staking-Rewards buchen](recording-staking-rewards.md) zeigt, wie du Rewards für gestakte Kryptowährungen als Dividende mit anschließendem Kauf buchst.

- Das Importieren von Bankbelegen als PDF kann viel Zeit sparen. [Einen neuen PDF-Importer anfragen](requesting-new-importer.md) gibt Anleitung für bestimmte Bank- oder Broker-Buchungen, einschließlich der Extraktion und Anonymisierung des PDF-Texts, der Anfrage im Portfolio Performance Forum und der Wartezeit auf die Integration durch die Entwickler.

- [Kurse für Gold und andere Edelmetalle abrufen](./gold-prices.md): Diese Seite behandelt verschiedene Möglichkeiten, in Gold zu investieren, darunter physisches Gold, ETFs und Aktien von Goldbergbaufirmen. Sie erklärt, wie du historische Goldkurse von Websites wie Ariva.de, LBMA und Gold.org herunterladen kannst.

- [Überblick über die Benutzeroberfläche](user-interface.md)
Beschreibt die Elemente der Benutzeroberfläche von Portfolio Performance, etwa die Menüleiste, die Seitenleiste, Doppelbereich-Ansichten, Tabellen im Hauptbereich und Tastaturkürzel für wichtige Funktionen.
- [Verwaltungsgebühren buchen](./fees-on-shares.md): Manche Broker erheben Verwaltungsgebühren, meist als jährlichen Prozentsatz des Portfolio-Werts, die sie einbehalten, indem sie einen kleinen Teil deiner Aktien verkaufen. Diese Seite zeigt, wie solche Gebühren mit einer einzigen Auslieferungs-Transaktion gebucht werden, sodass der Gesamtbetrag der Auslieferung null ist.

- [Tastenkürzel](./shortcuts.md): Eine Übersicht der wichtigsten Tastenkürzel in Portfolio Performance, etwa Strg+G bzw. Cmd+G für die Befehlspalette, Strg+F für die Suche oder Strg+U, K zum Aktualisieren der historischen Kurse aller Wertpapiere.



Die Anleitungen sind kein Ersatz für die Übungen, die eine umfassendere und pädagogische Einführung in das Programm bieten. Sie sind auch kein Ersatz für die Abschnitte Grundkonzepte und Referenzhandbuch, in denen die theoretischen Grundlagen und die technischen Details des Programms erläutert werden. Das How-to soll diese anderen Abschnitte ergänzen, indem es praktische Anleitungen und Tipps zur effektiven Nutzung des Programms gibt.


Wir haben auch einige Tipps und Tricks hinzugefügt, von denen viele ursprünglich im [Portfolio Performance Forum](https://forum.portfolio-performance.info) diskutiert wurden. Erwähnt werden sollte, dass ein Großteil der Informationen nur auf Deutsch und Englisch behandelt wird, allerdings kannst du die automatische Übersetzung deines Browsers benutzen.

