---
title: Import von Interactive Brokers Flex Queries
---

Interactive Brokers ermöglicht es Kunden, die Kontoaktivität als XML-Datei zu exportieren.

## Erstellen einer Activity Flex Query

Bevor du zum ersten Mal Daten exportieren kannst, musst du eine Flex Query für Portfolio Performance erstellen. Siehe [Erstellen einer Activity Flex Query](https://www.ibkrguides.com/clientportal/performanceandstatements/activityflex.htm) bei Interactive Brokers, wie du eine neue Query erstellst.

Hier sind die notwendigen Parameter:

- Wähle mindestens folgende _Abschnitte_ aus („Select All" Zeilen, sofern nicht anders angegeben).
  - Account Information (wähle Account ID, Account Alias und Currency)
  - Cash Transactions
  - Corporate Actions
  - Sales Tax Details
  - Trades
- Ändere „Include Currency Rates?" auf „Yes" unter „General Configuration".

## Importieren aus einer Activity Flex Query

Führe die zuvor erstellte Flex Query aus, siehe [Ausführen einer Flex Query](https://www.ibkrguides.com/clientportal/performanceandstatements/runflex.htm) bei Interactive Brokers, wie du dies machst.

In Portfolio Performance verwende `Datei > Importieren > Interactive Brokers: Activity Flex Query` und wähle die XML-Datei, die du gerade heruntergeladen hast.

Beachte, dass du Transaktionen aus mehreren Interactive Brokers Konten gleichzeitig importieren kannst, indem du die Flex Query über „Delivery Options", „Accounts" auf mehrere Konten erweiterst.

### Automatische Zuordnung von Interactive Brokers Konten zu Wertpapierkonten

Interactive Brokers Konten haben eine ID wie U1234567, die nicht besonders einprägsam ist. Der Importer berücksichtigt daher auch den Account Alias, wenn er versucht, eine Transaktion einem Wertpapierkonto zuzuordnen.

Beispiel: Ein Interactive Brokers Konto mit der ID U4242424 und dem Alias „Hotblack Desiato" wird einem Wertpapierkonto zugeordnet, das entweder „U4242424" oder „Hotblack Desiato" heißt.

### Umgang mit Transaktionen in mehreren Währungen

Ein einzelnes Interactive Brokers Konto hat mehrere Fremdwährungsbestände, aber Portfolio Performance unterstützt nur ein Referenzkonto pro Wertpapierkonto. Der Importer verwendet eine Faustregel, um Transaktionen in Fremdwährung den richtigen Girokonten zuzuordnen.

Die Regel lautet, dass jedes Girokonto, das mit dem Namen des Referenzkontos beginnt, als Kandidat betrachtet wird. Wenn beispielsweise das Referenz-Girokonto „IB" heißt, dann erfüllen Konten namens „IB EUR" oder „IB CHF" diese Faustregel.
