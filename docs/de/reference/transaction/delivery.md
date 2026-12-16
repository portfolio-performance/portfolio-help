---
title: Einlieferung und Auslieferung
---

Eine Einlieferung bezeichnet das Hinzufügen oder Entfernen von Wertpapieren auf ein Wertpapierkonto, ohne dass eine Einlage-Transaktion erforderlich ist. Ein Vergleich zwischen Einlieferung (Inbound) und Auslieferung (Outbound) sowie Einlage- und Entnahme-Transaktionen kann Klarheit schaffen.

Beide Transaktionstypen beinhalten die Übertragung von Vermögenswerten (Geld), betreffen aber unterschiedliche Kontotypen. Einlage- und Entnahme-Transaktionen wirken nur auf Einlagekonten. Bei einer Einlage erhöht sich das Einlagekonto, bei einer Entnahme verringert es sich. Ebenso beinhalten Einlieferungen und Auslieferungen das Hinzufügen oder Entfernen von Wertpapieren auf ein Wertpapierkonto. In beiden Fällen werden Vermögenswerte – ob Geld oder Wertpapiere – einem Konto hinzugefügt oder entnommen.

Einlieferungs-Transaktionen können besonders in folgenden Szenarien nützlich sein:

1. **Portfolio-Rekonstruktion**: Du versuchst, ein Portfolio anhand historischer Daten zu rekonstruieren, aber es fehlen spezifische Transaktionsdetails wie Preise, Gebühren oder sogar Daten.

2. **Erbschaften und Schenkungen**: Wenn du Wertpapiere erbst oder als Geschenk erhältst, hast du möglicherweise nicht alle historischen Details und wahrscheinlich nur Informationen über den aktuellen Marktpreis. Eine Einlieferung zum aktuellen Datum und Preis könnte eine Lösung sein.

3. **Währungsaspekte**: Wenn das Wertpapier in einer Währung ist, für die kein Einlagekonto im Portfolio existiert, kann eine Einlieferungs-Transaktion verwendet werden, um das Wertpapier dem Portfolio hinzuzufügen.

4. **Unternehmensmaßnahmen**: Bestimmte Unternehmensmaßnahmen wie Aktiensplits, Fusionen oder Übernahmen können manchmal einfacher mit Einlieferungen statt mit Kauf/Verkauf umgesetzt werden.


Abbildung: Einlieferung (Inbound) und Auslieferung (Outbound) Transaktion – eine Währung.{pp-figure}

![](images/delivery-same-currency.svg)

## Eine Währung

Jedes Wertpapierkonto ist mit einem entsprechenden Einlagekonto gekoppelt, das automatisch bei der Erstellung hinzugefügt wird. Da das Wertpapierkonto-1 mit einem Einlagekonto in EUR verbunden ist, wird EUR als Standardwährung in Abbildung 1 vorgeschlagen. Die Währungsbezeichnung im Feld (EUR) kann geändert werden; der Text rechts beschreibt die Währung (Euro).

Wenn die gewählte Transaktionswährung mit der Währung des Wertpapiers (share-1) übereinstimmt, ist keine Umrechnung notwendig. Alle anderen Felder wie Datum, Anteile, Kurs usw. bleiben identisch zu denen in der [Kauf/Verkauf-Transaktion](buy-sell.md).

## Zwei Währungen

Die Transaktionswährung kann durch die Wahl eines anderen Wertpapiers oder Wertpapierkontos geändert werden. Es ist jedoch auch möglich, die Transaktionswährung direkt bei einem gegebenen Wertpapier und/oder Wertpapierkonto zu ändern. Um die Währung der Transaktion zu ändern, kannst du:

- Das Textfeld neben dem Wertpapierkonto anklicken. Verwende die Scrollbar, um eine andere Währung zu finden und doppelklicke darauf.
- Die verfügbare Währung (z.B. EUR) auswählen und mit der neuen Währung (z.B. ZAR) überschreiben.
- Das Feld anklicken und die verfügbare Währung (z.B. EUR) auswählen. Dann den ersten Buchstaben der gewünschten Währung (z.B. Z für ZAR) eingeben. Diese Aktion zeigt eine Liste aller verfügbaren Währungen, die mit dem Buchstaben Z beginnen.

Ein Wechselkurs von der ECB wird vorgeschlagen. Beachte jedoch, dass Gebühren und Steuern nur in der Währung des Wertpapiers gelten, was sich von der Konfiguration bei der Kauf/Verkauf-Transaktion unterscheidet.

!!! Wichtig

    Wie in Abbildung 2 dargestellt, hast du die Möglichkeit, jede Währung aus der [Liste der verfügbaren Währungen](../view/general-data/currencies.md) für die Umrechnung auszuwählen (mehr als 50 Optionen). Es ist kein entsprechendes Einlagekonto in dieser Währung erforderlich. Zum Beispiel wird in Abbildung 2 der chinesische Yuan gewählt, obwohl kein Einlagekonto in CNY existiert. Es wird auch kein Einlagekonto in dieser Währung erstellt. Beachte, dass bei einer Einlieferungs-Transaktion ein Wertpapier scheinbar "magisch" erscheint oder verschwindet.

Abbildung: Einlieferung (Inbound) und Auslieferung (Outbound) Transaktion – zwei Währungen.{pp-figure}

![](images/delivery-different-currency.svg)

