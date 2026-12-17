---
title: Transaktionen
---
Abbildung: Transaktionsmenü. {class=align-right style="width:30%"}

![](./images/transaction-types.png)

In PortfolioPerformance (PP) stellt eine Transaktion einen Vorgang dar, der den Zustand eines Portfolios verändert; zum Beispiel erhöht eine Einlage ein Einlagekonto. Wie in Abbildung 1 dargestellt, gibt es 15 Transaktionstypen. `Wertpapier umbuchen ...` und `Transfer zwischen Konten ...` weichen leicht von den anderen ab und erscheinen nur, wenn mehr als ein Wertpapier- und/oder Einlagekonto vorhanden ist. Die Transaktionen können in Paare von Vorgängen mit gegensätzlichen Wirkungen gruppiert werden:

- Kauf/Verkauf: Der Kauf eines Assets erhöht den Wert eines Wertpapierkontos und verringert ein Einlagekonto, während der Verkauf eines Assets die umgekehrte Wirkung hat.
- Einlieferung/Auslieferung: Eine Einlieferung fügt Wertpapiere einem Wertpapierkonto hinzu, während eine Auslieferung sie entfernt. Das Einlagekonto bleibt unberührt.
- Einlage/Entnahme: Eine Einzahlung oder Entnahme erhöht bzw. verringert den Wert eines Einlagekontos.
- Zinsen/Zinsbelastung: Der Erhalt von Zinsen bedeutet eine Erhöhung eines Einlagekontos, während das Bezahlen von Zinsen zu einer Verringerung führt.
- Gebühren/Gebührenrückerstattung: Das Bezahlen einer Gebühr bedeutet eine Entnahme von einem Einlagekonto, während der Erhalt einer Rückerstattung eine Einzahlung bedeutet.
- Steuern/Steuererstattung: Steuern werden durch Entnahme von Geld aus einem Einlagekonto beglichen; umgekehrt führt eine Steuererstattung zu einer Einzahlung auf das Einlagekonto.

!!! Hinweis
    Theoretisch könnte Portfolio Performance mit 8 Transaktionstypen auskommen: Handel, Einlieferung, Einlage, Gebühren, Steuern, Zinsen, Transfer und Dividende. Jede Transaktion könnte mit einem positiven oder negativen Wert ausgedrückt werden, zum Beispiel: Verkauf oder Handel(-) und Kauf oder Handel (+).
    
    Tatsächlich wird dies dadurch nahegelegt, dass der Typ einer Transaktion in einer Tabelle wie `Alle Transaktionen` durch Doppelklick auf das Schlüsselwort (z.B. Kauf) und Auswahl der Alternative aus dem Dropdown geändert werden kann (Verkauf, Einlieferung, Auslieferung). Diese Technik funktioniert nicht bei Gebühren und Steuern.    

Abbildung 2 zeigt die Wirkung aller 15 Transaktionstypen auf das Einlage- und Wertpapierkonto. Die Analyse von Abbildung 2 verdeutlicht, welche Auswirkung jeder Transaktionstyp auf ein Portfolio hat.

- Wertpapierkonten werden ausschließlich durch Kauf, Verkauf, Einlieferung (Inbound & Outbound) und Wertpapier-Umbuchung-Transaktionen beeinflusst. Dies erklärt wahrscheinlich, warum sie mit einer Trennlinie gruppiert sind (siehe Abbildung 1). Beachte, dass zwar eine Kauf/Verkauf-Transaktion sowohl Einlage- als auch Wertpapierkonten beeinflusst, Einlieferungs- und Umbuchungs-Transaktionen dies nicht tun. Eine Einlieferung ist im Wesentlichen eine Kauf/Verkauf-Transaktion ohne Einlage und wird als von außerhalb des Portfolios kommend dargestellt.

- Alle Transaktionstypen außer Einlieferung und Umbuchung (siehe oben) beeinflussen das Einlagekonto. Diese Wirkungen können als Zuflüsse (grüne Farbe) oder Abflüsse (rote Farbe) dargestellt werden.

- Das Farbschema könnte etwas verwirrend sein. Im Bild auf der linken Seite von Abbildung 2 (aus der `Alle Wertpapiere`-Ansicht) führt eine Kauftransaktion zu einem Abfluss vom Einlagekonto; sie wird jedoch in Grün dargestellt. Umgekehrt wird ein Transfer (von einem Wertpapier-/Einlagekonto zu einem anderen) in Rot dargestellt.

- Mit Ausnahme von Zinsen sind alle Transaktionstypen einem bestimmten Wertpapier zugeordnet, wie einer Aktie. Zinsen sind nur mit einem Einlagekonto verbunden. Eine Konsequenz davon ist, dass Zinsen auf Anleihen in Portfolio Performance als Dividende erfasst werden sollten, wenn du die Verbindung zur Anleihe beibehalten möchtest.

Abbildung: Alle 15 Transaktionstypen mit ihrer Wirkung.{class=pp-figure}

![](./images/info-transaction-types.svg)

