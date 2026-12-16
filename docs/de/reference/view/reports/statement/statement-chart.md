---
title: Vermögensaufstellung – Diagramm
---
# Vermögensaufstellung &rsaquo; Diagramm

Über das Menü `Ansicht > Berichte > Vermögensaufstellung > Diagramm` oder die Seitenleiste kannst du eine grafische Darstellung des *Werts* deiner Vermögenswerte über die Zeit erstellen. Sie ähnelt dem anderen Diagramm darunter (`Ansicht > Berichte > Performance > Diagramm`), aber statt der Vermögenswerte zeigt dieses Diagramm die *Performance* über die Zeit.

Du kannst den gewünschten Berichtszeitraum über das Dropdown-Menü in der oberen rechten Ecke auswählen. Standardmäßig sind die Zeiträume von einem, zwei oder drei Jahren verfügbar. Zusätzlich kannst du einen individuellen Zeitraum über die Funktion `Neu` erstellen oder bestehende Zeiträume über `Verwalten` bearbeiten; siehe [Berichtszeitraum](../../../../concepts/reporting-period.md) für eine Beschreibung.

Die Standardansicht `Standard` hat einen Zeitraum von einem Jahr, zeigt zwei Datenreihen (Gesamt und Nettoeinlagen; siehe unten) in Schwarz und Grau und stellt die Y-Achse bei Null nahe dem unteren Rand des Diagramms dar. Alle diese Funktionen können angepasst werden. Es ist generell empfehlenswert, zunächst eine neue Ansicht über die Schaltfläche `Neue Ansicht` (oben rechts) zu erstellen. Diese neue Ansicht dupliziert zunächst die Standardansicht und kann dann nach deinen Wünschen angepasst werden. Über das Dropdown-Menü rechts neben dem Ansichtsnamen kannst du eine Ansicht duplizieren, umbenennen oder löschen. Wenn die Standardansicht gelöscht wird, wird sie automatisch mit ihren Standard-Einstellungen neu erstellt.

Mit der Schaltfläche `Daten als CSV exportieren` erstellst du eine CSV-Datei (Comma-Separated Values) der Daten des sichtbaren Diagramms oder exportierst das Diagramm als Bild. Das :gear:-Symbol wird unten beschrieben.

## Achsen
Die x-Achse stellt die Zeit dar. Anders als beim Performance-Diagramm (zu finden unter [Ansicht > Berichte > Performance > Diagramm](../performance/performance-chart.md)) werden die Zeitreihen immer in täglichen Intervallen dargestellt.

Die y-Achse zeigt den Gesamtwert deiner Vermögenswerte, angegeben in der Standardwährung des Portfolios. Größere Zahlen werden durch die Ergänzung von „k" oder „m" verkürzt, wobei 1k 1000 Einheiten der Portfolio-Währung und 1m eine Million entspricht. Du kannst die Pfeiltasten auf deiner Tastatur verwenden oder das Kontextmenü, um im Diagramm zu scrollen (siehe Abbildung 1).

- Drücke die :octicons-triangle-up-24: Pfeil-nach-oben-Taste auf deiner Tastatur, um nach oben zu scrollen und die Ansicht zu höheren Werten zu verschieben (z. B. von 0–500 auf 100–600 in Abbildung 1), oder die :octicons-triangle-down-24: Pfeil-nach-unten-Taste, um zu niedrigeren Werten zu gelangen.
- Verwende die :octicons-triangle-left-24: Pfeil-nach-links-Taste, um einen früheren Zeitraum zu sehen, und die :octicons-triangle-right-24: Pfeil-nach-rechts-Taste, um einen späteren Zeitraum zu sehen.

Halte Ctrl (oder :material-apple-keyboard-command: Cmd auf macOS) gedrückt, während du die Pfeiltasten verwendest, um hinein- oder herauszoomen. 

- Mit Ctrl+Pfeil links (:material-apple-keyboard-command: :octicons-triangle-left-24:) zoomst du in die X-Achse hinein (zeigt kleinere Zeiträume: Jahre > Quartale > Monate > ...). Ctrl+Pfeil rechts (:material-apple-keyboard-command: :octicons-triangle-right-24:) zeigt größere Zeiträume.

- Ctrl+Pfeil oben (:material-apple-keyboard-command: :octicons-triangle-up-24:) zoomt in die y-Achse hinein. Die Grenzen (z. B. 0 – 500) werden auf kleinere Werte reduziert (z. B. 100 – 400). Ctrl+Pfeil unten (:material-apple-keyboard-command: :octicons-triangle-down-24:) zoomt aus der y-Achse heraus und erweitert die Grenzen.

  Du kannst die Skalierung der Y-Achse auch durch Scrollen mit der mittleren Maustaste anpassen. Halte den Mauszeiger an der vertikalen Position im Diagramm, um die Skalierung dort zu erhöhen oder zu verringern. Dies kann hilfreich sein, um auf einen bestimmten Datenpunkt im Diagramm zu zoomen.

  Verwende die 0-Taste (Null), um das Diagramm auf seine ursprüngliche Skalierung zurückzusetzen.

Abbildung: Diagramm des Gesamtwerts des Demo-Portfolios.{class=pp-figure}

![](./images/sb-reports-chart.svg)

## Diagrammfläche

Die Diagrammfläche ist eine grafische Darstellung einer oder mehrerer Datenreihen. Eine Datenreihe besteht typischerweise aus einer Reihe von Datenpunkten in Tabellenform, wie Datumsangaben und deren zugehörige Werte. Standardmäßig werden zwei Datenreihen angezeigt: `Nettoeinlagen` (hauptsächlich Einlagen) und `Gesamt` (siehe unten für eine Erklärung aller möglichen Datenreihen). Wenn du auf die Diagrammfläche klickst und die Maus auf einem bestimmten Tag gedrückt hältst, z. B. dem 14. Januar 2022, erscheint ein Tooltip-Fenster mit detaillierten Werten für alle ausgewählten Datenreihen an diesem Tag.

Ein Rechtsklick auf die Diagrammfläche zeigt das Kontextmenü mit zusätzlichen Optionen (siehe Abbildung 1).

- Fadenkreuz: Wenn du diese Option auswählst, erscheint nach einem Linksklick auf die Diagrammfläche ein großes Fadenkreuz (siehe Abbildung 1). Der Ursprung wird an der Mausposition des Klicks gesetzt. Solange die Option aktiviert ist, kannst du den Ursprung neu positionieren. Das Fadenkreuz erleichtert das Ablesen des genauen Werts eines bestimmten Punkts innerhalb der Datenreihe.
- Abstand messen: Wähle diese Option, wenn du die genaue Differenz in Zeit und Wert zwischen zwei Punkten im Diagramm bestimmen möchtest. Klicke und ziehe eine Linie zwischen zwei Punkten. Der Tooltip, z. B. `201 | 37,10 +19,63 %`, zeigt eine Differenz von 201 Tagen mit einem Wertzuwachs von 37,10 EUR oder +19,63 % zwischen den beiden Punkten.
- Originalgröße: Durch Drücken der O-Taste (Null) wird das Diagramm auf seine maximale Sichtbarkeit zurückgesetzt und alle Zoom-Einstellungen aufgehoben.
- Verschiedene Navigationsoptionen mit ihren jeweiligen Tastenkürzeln, wie Zoom hinein, Scrollen nach oben und weitere (siehe oben).
- Diagramm speichern: Diese Funktion ermöglicht es dir, das *sichtbare* Diagramm als PNG- oder JPG-Bild auf deinem Computer zu speichern.

## Legende

Ein Rechtsklick auf die Legenden-Symbole (z. B. das blaue oder orange Quadrat aus Abbildung 1) gibt dir Zugriff auf zusätzliche Formatierungsoptionen (siehe Abbildung 1). Für alle Arten von Datenreihen und deren Legenden-Einträge kannst du die `Farbe`, `Position` (Nach hinten senden, Ganz nach hinten senden, Nach vorne bringen, Ganz nach vorne bringen) und `Sortierung` (A-Z oder Z-A) ändern. Die letzten beiden Optionen ordnen die Legenden-Einträge entsprechend von links nach rechts neu an. Bei linientypischen Datenreihen wie dem Gesamtwert kannst du auch den `Linienstil` (durchgehend, gestrichelt, gepunktet, ...) und die Option `Fläche anzeigen` (füllt die Fläche unter der Datenreihe) anpassen. Zusätzlich kannst du eine Datenreihe entweder ausblenden (der Legenden-Eintrag bleibt sichtbar, aber durchgestrichen, und die Datenreihe wird im Diagramm nicht angezeigt) oder vollständig entfernen (sowohl Legende als auch Datenreihe werden komplett aus dem Diagramm entfernt). Du kannst eine Datenreihe auch durch Doppelklick auf das entsprechende Legenden-Symbol ausblenden oder sichtbar machen.

## Diagramm konfigurieren

Abbildung: Konfigurationsmenü.{class=align-right}

![](./images/sb-reports-chart-gear.png)

Über das :gear:-Symbol oben rechts (siehe Abbildung 1) kannst du die Datenreihen sehen, die im Diagramm angezeigt werden, wie Gesamt und Nettoeinlagen. Sobald eine Datenreihe zum Diagramm hinzugefügt wurde, erscheint sie im Menü (siehe Abbildung 2), verschwindet aber aus der Liste der verfügbaren Datenreihen (siehe Abbildung 3).

Portfolio Performance bietet zwei zusätzliche Diagramme: das Performance-Diagramm (unter `Ansicht > Berichte > Performance > Diagramm`) und das Diagramm für Historische Renditen und Volatilität (unter `Ansicht > Berichte > Performance > Rendite/Volatilität`). Die Option `Kopieren von` fügt die Datenreihen aus diesen Diagramm-Ansichten deinem aktuellen Diagramm hinzu. Die Option `Ersetzen durch` funktioniert ähnlich, entfernt aber die bestehenden Datenreihen, bevor die neuen hinzugefügt werden.

Die eigentlichen Daten des Diagramms werden über die :gear:-Menüoptionen `Datenreihe hinzufügen ...` und `Abgeleitete Datenreihe hinzufügen ...` konfiguriert. Eine Datenreihe ist eine Reihe von Datenpunkten wie ein Datum und der Gesamtwert des Portfolios. Eine abgeleitete Datenreihe wird aus den ursprünglichen Datenreihen berechnet oder abgeleitet, wie `Investiertes Kapital`, `Steuern und Gebühren`, `Dividenden` usw. Diese abgeleiteten Datenreihen sind im rechten Panel von Abbildung 3 und unter der Überschrift `Allgemein` (linkes Panel) aufgelistet.

Mit der Option `Depots und Portfolios` kannst du bestimmte Kombinationen von Konten auswählen, wie das *Depot* `broker-A` oder das *Referenzkonto* `broker-A (EUR)` oder die Kombination. Am Ende von Abbildung 2 wird eine Liste einzelner Wertpapiere angezeigt. Wähle die passende Option aus und halte Ctrl (Cmd) gedrückt, um weitere Auswahlen hinzuzufügen. Sobald du eine Datenreihe hinzugefügt hast, erscheint sie nicht mehr in der Liste der verfügbaren Datenreihen in Abbildung 3, sondern ist im :gear:-Menü angehakt. Du kannst eine Datenreihe aus dem Diagramm entfernen, indem sie im :gear:-Menü deaktivierst oder sie aus der Legende löschst (wie oben beschrieben).

Abbildung: Datenreihen (links) und Abgeleitete Datenreihen (rechts).{class=pp-figure}

![](./images/sb-reports-chart-dataseries.svg)

Mit der Option `Depots und Portfolios` kannst du bestimmte Kombinationen von Konten anzeigen, wie das Depot `broker-A` oder das Referenzkonto `broker-A (EUR)` oder die Kombination. Am Ende von Abbildung 2 kannst du auch einzelne Wertpapiere auswählen. Halte Ctrl (Cmd) gedrückt, um weitere Auswahlen hinzuzufügen. Sobald du eine Datenreihe hinzugefügt hast, erscheint sie nicht mehr in der Liste der verfügbaren Datenreihen in Abbildung 3, sondern ist im :gear:-Menü angehakt. Du kannst eine Datenreihe aus dem Diagramm entfernen, indem sie im :gear:-Menü deaktivierst oder sie aus der Legende löschst (wie oben beschrieben).

Bitte beachte, dass die abgeleiteten Datenreihen sowohl im linken als auch im rechten Panel von Abbildung 3 verfügbar sind. Allerdings repräsentieren die Daten im linken Panel immer das gesamte Portfolio, während das rechte Panel eine Aufschlüsselung in Unterkomponenten ermöglicht. Beispielsweise zeigen die Gebühren im linken Panel alle innerhalb des Portfolios gezahlten Gebühren, während sie im rechten Panel nach Ursprungsdepot oder Wertpapier aufgeschlüsselt werden können.

- Delta (für den Berichtszeitraum oder seit der ersten Transaktion) stellt die Änderung des Werts eines Vermögenswerts vom Beginn bis zum Ende des Berichtszeitraums oder von der ersten Transaktion bis zum Ende des Zeitraums dar. Dieses Delta schwankt um null; zum Beispiel ist am ersten Transaktionstag das Delta null. Das Kapitel [Berichtszeitraum](../../../../concepts/reporting-period.md) erklärt, dass die Bewertung eines Portfolios je nach gewähltem `Berichtszeitraum` unterschiedlich ausfallen kann.

- Dividenden, Erträge (= Dividenden + Zinsen), Gebühren, Zinsen, Zinsbelastung und Steuern sind sowohl in kumulativer als auch in „Instanz"-Version verfügbar. Beispielsweise wird eine „instanz" Dividende als Spitze dargestellt, während die kumulative Version ein Diagramm zeigt, das stetig ansteigt, wenn Dividenden im Laufe der Zeit anfallen. Diese Felder werden in [Transaktionen](../../../transaction/index.md) beschrieben und sind Teil jeder Transaktion.

- Investiertes Kapital (für den Berichtszeitraum oder seit der ersten Transaktion): Der Begriff „investiertes Kapital" bezieht sich auf den Gesamtbetrag, den ein Investor für den Kauf verschiedener Wertpapiere wie Aktien, Anleihen oder andere Finanzinstrumente verwendet hat. Er umfasst den ursprünglichen Kaufpreis der Wertpapiere, zusätzliche Investitionen im Laufe der Zeit und andere Faktoren wie Gebühren, Steuern, ...

- Gesamt: der Gesamtwert des Portfolios über die Zeit.

- Nettoeinlagen (instanz und kumulativ): Jede Einzahlung oder Auszahlung, ob Einzahlung/Auszahlung oder Lieferung eingehend/ausgehend, wird durch eine kleine Spitze (positiv oder negativ) am Tag der Transaktion dargestellt (Instanz). Die kumulative Version wird als Balkendiagramm dargestellt, das den kumulativen Nettowert aller Ein- und Auszahlungen über die Zeit zeigt.

