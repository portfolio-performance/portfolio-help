---
title: Berechnungen
---

Detaillierte Informationen zur Performance-Berechnung findest du unter dem Menü `Ansicht > Berichte > Performance > Berechnungen` oder in der Seitenleiste. Der Hauptbereich enthält die Titelleiste (oben rechts) und sieben Tabs bzw. Panels: `Berechnungen`, `Bestände zu Beginn`, `Bestände am Ende`, `Erträge`, `Erträge nach Konto`, `Steuern` und `Gebühren`. Der Informationsbereich zeigt detaillierte Informationen zum im Hauptbereich ausgewählten Eintrag.

Abbildung: Berechnungs-Panel. {class=pp-figure}

![](images/calculation-main-panel.svg)

## Hauptbereich

Abbildung: Filter-Menü.{class=align-right style="width:20%"}

![](images/calculation-filter.png)

Die Titelleiste (oben rechts) zeigt den gewählten [Berichtszeitraum](../../../../concepts/reporting-period.md) (in Abbildung 1 & 2 als `2023` bezeichnet) und einige Utility-Icons. Das `Filter Daten nach Portfolio und Referenzkonto` ermöglicht es dir, die angezeigten Informationen auf das gesamte Portfolio oder ein bestimmtes Depotkonto – allein oder mit dem zugehörigen Einlagekonto – einzuschränken. Standardmäßig ist `Gesamtes Portfolio` ausgewählt. Du kannst nur eine Filteroption wählen. Du kannst auch einen eigenen `Neuen` Filter erstellen, indem du Konten kombinierst und ihm einen Namen gibst. Diese werden unter den Standardfiltern aufgelistet. Die Option `Verwalten...` ermöglicht das Bearbeiten oder Löschen benutzerdefinierter Filter. Wähle den Filternamen aus und verwende das Rechtsklick-Menü, um zusätzliche Konten hinzuzufügen oder den Filter zu löschen. Durch Klicken auf das Dreieck werden die ausgewählten Konten angezeigt, die du einzeln löschen kannst. Die Option `Einträge entfernen` löscht alle benutzerdefinierten Filter.

Mit dem Symbol `Daten als CSV exportieren` kannst du jedes Panel als CSV-Datei speichern. Dies ist nützlich für Berechnungen, z. B. zum Vergleich von `Bestände zu Beginn` und `Bestände am Ende` in einer Tabellenkalkulation. Die Spalten in der CSV-Datei entsprechen den Überschriften des Panels, wie `Anteile`, `Name`, `Symbol`, `Kurs`, ....

Das Symbol `Ansicht konfigurieren` bietet zwei Optionen:

- `Vor Steuern`: Wenn ausgewählt, wird der Abschnitt <span style="color:orange">Steuer</span> auf null gesetzt und Steuern werden stattdessen im <span style="color:orange">Performance-neutralen Transfer</span> berücksichtigt. Ein Häkchen wird angezeigt, wenn die Option ausgewählt ist.

- `Kostenmethode`: Diese Option beeinflusst den Wert von <span style="color:orange">Realisierten</span> und <span style="color:orange">Unrealisierten Kapitalgewinnen</span> basierend auf der gewählten Kostenmethode. Die Unterschiede zwischen den beiden Methoden (FIFO oder gleitender Durchschnitt) werden hier beschrieben: [Kostenmethode](../../../../concepts/cost-methodology.md)

### Berechnungs- und Detail-Panels

Das Berechnungs-Panel (siehe Abbildung 1) enthält den Anfangs- und Endwert des ausgewählten Kontos oder Portfolios sowie alle verschiedenen Kategorien von Veränderungen, die vom Anfangswert zum Endwert führen. Du kannst eine einzelne Kategorie oder alle Kategorien gleichzeitig über das Kontextmenü (Rechtsklick) ein- oder ausklappen. Eine vollständig ausgeklappte Version dieses Panels wird auch als Widget im übergeordneten [Performance](./index.md)-Menü angezeigt.

- <span style="color:orange">Anfangswert</span>: Dieser stellt den Bestand des Portfolios (oder des ausgewählten Kontos) zu Beginn des Berichtszeitraums dar. Wie aus Abbildung 1 & 2 ersichtlich ist, ist der Berichtszeitraum auf das Jahr `2023` gesetzt. Wichtig ist, dass dieser Wert am Ende des Tages fixiert wird, d. h. Transaktionen vom ersten Tag sind *nicht* enthalten. Du kannst den Anfangswert und seine Komponenten im Panel "Bestände zu Beginn" (Abbildung 3) überprüfen. In Bezug auf unsere [Performance-Gleichungen](../../../../concepts/performance/index.md) bezieht sich das MVB-Symbol (Market Value Begin) auf diesen Wert.

    Abbildung: Panel "Bestände zu Beginn". {class=pp-figure}

    ![](images/calculation-assets-start.png)

    Zwischen Anfangs- und Endwert liegen die verschiedenen Kategorien von Veränderungen: Kapitalgewinne, Erträge, Gebühren und Steuern, Währungsgewinne aus Cash-Beständen und Performance-neutrale Transfers (siehe Abbildung 1).


- <span style="color:orange">Kapitalgewinne</span>: Ein Kapitalgewinn oder -verlust bezeichnet die Zunahme oder Abnahme des Wertes eines Kapitalanlageguts, wie Aktien, Anleihen oder Immobilien, zwischen dem Zeitpunkt des Kaufs und dem Zeitpunkt der Bewertung *oder* des Verkaufs. Im letzteren Fall wird der Begriff "Realisierter Kapitalgewinn" verwendet. Für jedes Wertpapier, das im Portfolio verbleibt, wird der absolute Gewinn oder Verlust berechnet. Wichtig ist, dass der Gewinn oder Verlust in der Portfolio-Währung ausgedrückt wird; *nicht* in der Währung des Wertpapiers. Wenn das Wertpapier in einer Fremdwährung denominiert ist, wird jeder Gewinn oder Verlust aufgrund von [Wechselkurs](../../../file/currency.md)-schwankungen berücksichtigt und in der Spalte `davon Fremdwährungsgewinne` angezeigt. Durch Hoveren mit der Maus über den Wert wird ein Pop-up mit einer detaillierteren Berechnung angezeigt. Beispiel für die Berechnung von `share-3` (siehe Abbildung 1 – Informationsbereich):

    - 1. Januar 2023: Bei einem Wechselkurs von 1 EUR = 1,5693 AUD (~0,6372 AUD/EUR) Kauf von 5 Aktien (share-3) zu 20 AUD/Aktie = 100 AUD x 1/1,5693 = 63,72 EUR.
    - 31. Dezember 2023: Bei einem Wechselkurs von 1 EUR = 1,6263 AUD (~0,6149 AUD/EUR) Bewertung von 5 Aktien zu 15 AUD/Aktie = 75 AUD x 1/1,6263 = 46,12 EUR.
    - Kapitalverlust = 46,12 - 63,72 = -17,60 EUR.

    Dieser Verlust wird jedoch durch die Wechselkursänderung verschärft. Die 100 AUD, die am 1. Januar 2023 gekauft wurden, waren 63,72 EUR wert, während sie am 31. Dezember 2023 nur noch 61,49 EUR wert waren. Somit sank die Investition (ausgedrückt in EUR) bereits um -2,23 EUR aufgrund der Wechselkursdifferenz, obwohl der Kurs unverändert blieb. Der gesamte Kapitalverlust von -17,60 EUR ist teilweise durch den Wechselkursverlust von -2,23 EUR verursacht.
    
- <span style="color:orange">Realisierte Kapitalgewinne</span>: Beziehen sich auf den Gewinn oder Verlust, der entsteht, wenn eine Investition zu einem anderen Preis als dem ursprünglichen Kaufpreis verkauft wird. Die *hypothetischen* Kapitalgewinne oder -verluste, wie oben beschrieben, werden dann realisiert. In Abbildung 1 gibt es nur einen realisierten Kapitalgewinn. Am 12. April 2023 werden 5 Aktien von `share-1` zu 5 x 22,40 EUR/Aktie = 112 EUR verkauft (ohne Gebühren und Steuern). Zum Zeitpunkt MVB (31. Dezember 2022) waren sie 5 x 18,638 EUR/Aktie = 93,19 EUR wert. Der realisierte Kapitalgewinn beträgt somit 112 - 93,19 = 18,81 EUR. Bemerkenswert ist, dass `share-1` in zwei Tranchen gekauft wurde: 10 Aktien am 15. Januar 2021 zu 15 EUR/Aktie und 5 Aktien am 14. Januar 2022 zu 16 EUR/Aktie. Aufgrund des FIFO-Prinzips, das Portfolio Performance implementiert, sind die 5 verkauften Aktien diejenigen aus der ersten Tranche von 10. Hätten wir einen längeren Berichtszeitraum betrachtet, der den ursprünglichen Kauf einschließt, wäre die Bewertung des Verkaufs durch den Kaufpreis des Ersterwerbs bestimmt worden, nicht des zweiten.


- <span style="color:orange">Erträge</span>: Gewinn, der durch die Investition erzeugt wird, bestehend aus Dividenden und Zinsen. Wie in Abbildung 4 zu sehen ist, wurde eine Dividende von 30 EUR (inklusive Gebühren und Steuern) für `share-1` gezahlt. Sie wurde auf einem Cash-Konto gutgeschrieben. Dasselbe Cash-Konto erzielt einen Zins, der am 1. Juli 2023 gezahlt wurde.

     Abbildung: Erträge-Panel. {class=pp-figure}

    ![](images/calculation-earnings.png)

    Eine Zusammenfassung pro Konto mit Aufschlüsselung von Dividenden, Zinsen, Gesamterträgen, Gebühren und Steuern wird im Panel "Erträge nach Konto" bereitgestellt.

- <span style="color:orange">Gebühren und Steuern</span>: Gebühren sind Entgelte, die von Banken, Brokerfirmen oder Anlageplattformen für ihre Dienste erhoben werden. Steuern sind Abgaben, die der Staat auf Anlageerträge erhebt. Gebühren und Steuern werden meist bei der Transaktion selbst erfasst (Kauf, Verkauf, Dividende, Zins), können aber auch als separate Transaktion gebucht werden. Zum Beispiel wird die eine Euro Steuer auf die separate Zins-Transaktion in Abbildung 1 als `Sonstige` erfasst. Die Steuern auf den Kauf und die Dividende von share-1 werden als 12 EUR summiert.

     Abbildung: Panel "Steuern und Gebühren". {class=pp-figure}

    ![](images/calculation-taxes-fees.svg)

- <span style="color:orange">Währungsgewinne aus Cash-Beständen</span>: Lies zuerst den Abschnitt über Performance-neutrale Transfers, um dieses Thema besser zu verstehen. Da einige Einlagen und Investitionen in Fremdwährungen getätigt werden, z. B. AUD, können Währungsgewinne oder -verluste aus Cash-Beständen auftreten. Einige Verluste entstehen zum Zeitpunkt des Verkaufs. Zum Beispiel (siehe oben Kapitalgewinn). Es gibt auch einen Verlust auf den verbleibenden Einlage seit dem 1. Januar 2023 auf dem AUD-Cash-Konto. Da nur 100 AUD für den Kauf benötigt wurden, verbleiben die restlichen 400 AUD auf dem Cash-Konto. Der Verlust auf diese Einlage betrug 400 x (1/1,6263 - 1/1,5693) = -8,93 EUR

- <span style="color:orange">Performance-neutrale Transfers</span>: Ein Transfer bezeichnet Geld, das in das Portfolio hinein oder aus ihm heraus fließt; in unseren [Performance-Gleichungen](../../../../concepts/performance/index.md) auch als Cashflow (CFin und CFout) bezeichnet. Dies kann eine Ein- oder Auszahlung auf ein Einlagekonto sein. Es kann auch eine Lieferung von Wertpapieren in ein oder aus ein Depotkonto sein. Im Beispiel von Abbildung 1 gibt es eine Einlage von 500 AUD zu Beginn des Jahres 2023. Bei einem Wechselkurs von 0,6372 AUD/EUR entspricht dies einem neutralen Transfer von 318,61 EUR.

    Es gab auch eine Lieferung von 5 x 20 USD Aktien am 1. Juli. Bei einem Wechselkurs von 0,9203 USD/EUR ergibt sich daraus ein neutraler Transfer von 92,03 EUR. Zusammen ergibt sich ein performance-neutraler Transfer von 410,64 EUR im Jahr 2023.

    !!! Hinweis
        Der Begriff `Neutraler Transfer` betont, dass der Transfer (von Geld oder Aktien) für sich allein die Performance nicht beeinflusst. Wenn ein Investor Geld auf sein Cash-Konto einzahlt, erhöht er lediglich den verfügbaren Kontostand. Es wurde bisher kein Gewinn erzielt. Die anderen Kategorien (Kapitalgewinne, Erträge, Gebühren & Steuern, Währungsgewinne aus Cash-Beständen) sind Transfers, die deinen Gewinn oder deine Performance beeinflussen. Sie sind *nicht* performance-neutral.

- <span style="color:orange">Endwert</span>: Der Endwert stellt die Bewertung des gewählten Kontos oder Portfolios zum Enddatum des Berichtszeitraums dar. Abbildung 6 bietet eine Aufschlüsselung mit dem Endwert jedes im Portfolio oder Konto gehaltenen Wertpapiers. Der Endwert entspricht dem MVE-Symbol (Market Value End) in unseren [Performance-Gleichungen](../../../../concepts/performance/index.md).

    Abbildung: Panel "Bestände am Ende". {class=pp-figure}

    ![](images/calculation-assets-end.png)

## Informationsbereich

Der Informationsbereich bietet umfassende Details zum ausgewählten Wertpapier im Hauptbereich. Er ist im Wesentlichen identisch mit dem Informationsbereich in der [Alle Wertpapiere](../../securities/all-securities.md#informationsbereich)-Ansicht, mit dem einzigen Unterschied, dass das Untermenü `Datenqualität` fehlt.
