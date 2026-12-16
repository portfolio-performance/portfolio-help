---
title: Portfolio aktuell halten
---

Die Synchronisation zwischen deinem physischen und digitalen (PP) Portfolio ist entscheidend für fundierte Entscheidungen. Der Status deines physischen Portfolios – wie Marktwert, Kontostand und Cashflows – sollte deinem digitalen (PP) Portfolio entsprechen, um genaue Entscheidungen zu ermöglichen. Beispielsweise bietet die Rebalancing-Funktion (siehe [vorheriger Abschnitt](./rebalancing.md)) Vorschläge zum Kauf oder Verkauf von Aktien basierend auf den erfassten Beständen in deinem digitalen Portfolio.

Nachdem du Transaktionen bei deinem Broker oder deiner Bank durchgeführt hast, musst du dein Portfolio in Portfolio Performance aktualisieren. Das kann manuell oder automatisch erfolgen:

- **Manuelle Aktualisierung**: Du erstellst Transaktionen in Portfolio Performance basierend auf den Informationen deiner Bank oder deines Brokers. Siehe [Referenzhandbuch > Transaktionsmenü](../reference/transaction/index.md) für Details zu allen verfügbaren Transaktionen.
  
- **Automatischer Import**: Du kannst Transaktionsdaten von deiner Bank automatisch importieren. Je nach Format kann dies mit PDF-Dokumenten oder CSV-Dateien erfolgen. Es ist sehr wichtig, dass die Struktur und das Format deiner Daten dem vom Import-Assistenten erforderlichen Format entsprechen. Beispielsweise könnte deine CSV-Datei ein Semikolon als Trennzeichen verwenden (in europäischen Ländern üblich). Der Import-Assistent sollte diese Einstellung berücksichtigen.

  - **CSV-Datei importieren**: Verwende das Menü `Datei > Import > CSV-Dateien (kommagetrennte Werte)`, um historische Kurse, Konten, Wertpapiere und Transaktionen zu importieren. Siehe [Referenzhandbuch > Datei > Import](../reference/file/import/csv-import.md#importieren-einer-csv-datei) für weitere Informationen.
  
  - **PDF-Dokumente importieren**: Banken und Broker stellen Kontoauszüge oft auf Papier oder im PDF-Format zur Verfügung. Portfolio Performance kann PDF-Dokumente von mehr als 90 Banken oder Brokers lesen. Um zu prüfen, ob deine Bank unterstützt wird, versuche, ein PDF-Dokument zu importieren. Der Import-Assistent erkennt es entweder automatisch oder zeigt eine Fehlermeldung mit allen Banken/Brokers, die versucht wurden. Du kannst auch im [Forum](https://forum.portfolio-performance.info/c/english/) nach dem Begriff `PDF Import` oder `PDF Import [Name deiner Bank oder deines Brokers]` suchen, um zu sehen, ob ein Importer für dein Institut verfügbar ist oder ob es Probleme gibt. Siehe [Referenzhandbuch > Datei > Import > PDF-Bankdokumente](../reference/file/import/pdf-import.md) für weitere Informationen, einschließlich wie du einen neuen Importer für deine Bank anfordern kannst.
