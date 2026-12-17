---
title: Vermögensaufstellung
---
# Vermögensaufstellung

Der Bericht **Vermögensaufstellung** bietet eine Momentaufnahme der Vermögenswerte deines Portfolios (Wertpapiere und Konten) zu einem *bestimmten* Zeitpunkt. Standardmäßig wird der aktuelle Tag angezeigt. Mit der :material-calendar-month: Zeitmaschine, erreichbar über das Kalender-Symbol oben rechts (siehe Abbildung 1), kannst du ein anderes Datum auswählen.

Abbildung: Vermögensaufstellungsbericht von demo-portfolio-04.xml (zwei Momentaufnahmen){class=pp-figure}

![](./images/sb-reports-statement.svg)

Wie in Abbildung 1 dargestellt, unterscheiden sich die beiden Momentaufnahmen von [`demo-portfolio-04.xml`](../../../../assets/portfolios/demo-portfolio-04.xml) erheblich. Zum Zeitpunkt der ersten Momentaufnahme war *nur* `share-1` gekauft worden, sodass diese Aktie 100 % des Portfolio-Werts ausmachte. Zur zweiten Momentaufnahme waren alle Transaktionen für dieses Portfolio abgeschlossen, einschließlich des Kaufs von `share-2` und `share-3` (in USD) sowie einer Dividendenzahlung. Beachte, dass das Referenzkonto `broker-A (USD)` nicht erwähnt wird, obwohl es existiert. Der Grund dafür ist, dass sein Kontostand 0 USD beträgt.

## Symbolleiste

Die Symbolleiste enthält die Symbole: :material-window-maximize:{.active}`Standardansicht`, :pp-view-plus: `Neue Ansicht`, EUR :octicons-triangle-down-16: `Währung`, :material-calendar-month:{.active}`Portfolio-Zeitmaschine`, :material-layers-triple:`Daten filtern`, :octicons-upload-16:`Daten exportieren` und :gear:`Spalten`. Eine [ausführliche Beschreibung](../../../../how-to/user-interface.md) findest du im Abschnitt zur Benutzeroberfläche.

- :material-window-maximize:{.active}`Standardansicht`: Abbildung 1 zeigt die `Standardansicht` des Berichts Vermögensaufstellung mit den Spalten `Anteile`, `Name`, `Symbol`, `Kurs`, `Marktwert`, `Anteil in %` und `Notiz`. Oben und unten wird eine Gesamtsumme hinzugefügt. Du kannst diese `Standardansicht` anpassen, indem du Spalten oder Summen hinzufügst oder entfernst. Mit der Option :gear: `Spalten zurücksetzen` in Abbildung 2 kannst du zur Standardanordnung der Spalten zurückkehren. Um die aktuelle Ansicht umzubenennen, zu duplizieren oder zu löschen, klicke auf das Dreieck rechts neben dem Ansichtsnamen. Wenn du häufig ein individuelles Layout benötigst, kannst du die Standardansicht duplizieren, ihr einen neuen Namen geben und sie nach deinen Wünschen anpassen. Zusätzlich steht eine `Neue Ansicht`-Schaltfläche zur Verfügung, um eine neue Ansicht basierend auf der Standardkonfiguration zu erstellen.

- EUR :octicons-triangle-down-16: `Währung`: Die Währungsschaltfläche ist mit der Basiswährung des Portfolios beschriftet (in diesem Fall EUR), aber du kannst andere Währungen auswählen, auch wenn dein Portfolio keine Vermögenswerte in dieser Währung enthält. Alle berechneten Felder, wie `Marktwert`, werden in die ausgewählte Währung umgerechnet. Der Kurspreis bleibt jedoch in der Währung, in der der Kurs gehandelt wird.

- :material-calendar-month:{.active}`Portfolio-Zeitmaschine`: Das Symbol der Portfolio-Zeitmaschine ermöglicht es dir, das Datum für die Berechnungen festzulegen. Standardmäßig wird der `Marktwert` eines Vermögenswerts für den aktuellen Tag `Heute` berechnet. Du kannst auch den `Vorhandenen Handelstag` oder einen `Anderen Tag` auswählen, den du aus einem Kalender wählen kannst. Das gewählte Datum wird *nicht* mit der Ansicht gespeichert. Der Bericht in Abbildung 1 (untere Hälfte) zeigt alle verfügbaren Vermögenswerte am 12. September 2023, einschließlich des Referenzkontos mit dem Ergebnis des Verkaufs von `share-1`. Die Wertpapiere werden zu ihren Marktpreisen basierend auf den Schlusskursen des Vortags bewertet, also dem 11. September 2023. `Share-2` wird in USD behandelt, und die Umrechnung in EUR basiert auf dem von der EZB bereitgestellten Wechselkurs (Schlusskurs des Vortags).

- :material-layers-triple:`Daten filtern`: Diese Option ermöglicht es dir, die in den Berechnungen verwendeten Vermögenswerte zu filtern. Du kannst das gesamte Portfolio, ein einzelnes Depot oder ein Depot zusammen mit seinem zugehörigen Referenzkonto auswählen. Zusätzlich kannst du einen individuellen Filter erstellen, um andere Konten auszuwählen.

- :octicons-upload-16:`Daten exportieren`: Die Tabelle, wie sie mit den ausgewählten Spalten und Zeilen angezeigt wird, kann als CSV-Datei (Comma-Separated Values) exportiert werden.

- :gear:`Spalten`: Diese Option zeigt alle verfügbaren Spalten (siehe unten). Die derzeit sichtbaren Spalten sind links mit einem Häkchen markiert. Mit der Darstellungsoption am Ende der Liste (siehe Abbildung 2 unten) kannst du die Gesamtsummenzeilen hinzufügen oder entfernen. Die Standard-Einstellung zeigt Summen sowohl oben *als auch* unten an. Da dem Demo-Portfolio keine Klassifikation hinzugefügt wurde, werden alle Vermögenswerte als `Ohne Klassifikation` aufgelistet.

## Verfügbare Spalten

Abbildung: Verfügbare Spalten. {class=align-right}

![](./images/sb-reports-statement-gear-icon.png)

Du kannst die Standard-Spalten über das :gear:-Symbol in der oberen rechten Ecke anpassen (siehe Abbildung 1). Die standardmäßig angezeigten Spalten sind `Anteile`, `Name`, `Symbol`, `Kurs`, `Marktwert`, `Anteil in %` und `Notiz`. Viele weitere Spalten/Felder sind verfügbar (siehe Abbildung 2). Während die Spaltenüberschriften größtenteils selbsterklärend sind, benötigen einige davon weitere Erläuterungen.

**Kaufpreis & Wert (FIFO & gleitender Durchschnitt)**

Wie in der Diskussion über [Kaufwert](../../../../concepts/purchase-value.md) erwähnt, verwendet Portfolio Performance die FIFO-Methode (First-in, First-out) zur Berechnung von Preisen und Werten. Der „gleitende Durchschnitt" ist eine weitere gängige Methode. In Abbildung 1 unterscheidet sich der Kaufpreis zwischen den beiden Methoden leicht (inklusive Steuern und Gebühren): 16,15 EUR (gleitender Durchschnitt) gegenüber 15,93 EUR (FIFO) am 2023-09-12, aber nicht am 2022-09-01 (15,93 EUR). Warum? Schauen wir uns die Transaktionen an:

- Kauf von 10 Anteilen zu 15,00 EUR am 15. Januar 2021, Gesamtbetrag 155 EUR (inklusive Gebühren und Steuern).
- Kauf von 5 Anteilen zu 16,00 EUR am 14. Januar 2022, Gesamtbetrag 84 EUR.
- Verkauf von 5 Anteilen zu 22,40 EUR am 12. April 2023, Gesamtbetrag 105 EUR.

Wie hoch ist der Kaufpreis der verbleibenden 10 Anteile im Portfolio?

- *Gleitender Durchschnitt*: Der Durchschnittspreis der ursprünglichen 15 Anteile wird berechnet als (155 + 84) / 15 = 15,93 EUR. Die verbleibenden 10 Anteile werden zu diesem Preis bewertet.
- *FIFO-Methode*: Die verbleibenden 10 Anteile bestehen aus 5 Anteilen aus dem ersten Kauf und 5 Anteilen aus dem zweiten Kauf. Ihr Gesamtwert wird berechnet als (155 / 2) + 84 = 161,5 EUR. Der FIFO-Durchschnittspreis beträgt daher 161,5 / 10 = 16,15 EUR.

**Gewinn/Verlust**

Das Feld `Gewinn/Verlust` stellt die Differenz zwischen dem (aktuellen) `Marktwert` und dem `Kaufwert` (FIFO) dar. In Abbildung 1 beträgt der `Marktwert` von `share-1` beispielsweise 205,40 EUR. Der berechnete `Kaufwert` (FIFO) der verbleibenden 10 Anteile ist 10 × 16,15 EUR/Anteil, also 161,50 EUR. Der Gewinn beträgt somit 43,90 EUR.

**Performance & Dividenden**

Die verfügbaren Felder unter `Performance` und `Dividenden` werden in einem [separaten Kapitel](../performance/index.md) behandelt.

**Attribute**

Mit der Option `Attribute` kannst du individuelle Felder zur Tabelle hinzufügen. Diese Felder werden in `linke Seitenleiste > Einstellungen > Attribute: Wertpapiere` oder im Menü `Ansicht > Einstellungen` und den folgenden Panels definiert. Du kannst einen bestimmten Attributwert für ein Wertpapier im Panel `Zusätzliche Attribute` des Wertpapiers eingeben (siehe beispielsweise Abbildung 3 in [Erste Schritte > Wertpapiere hinzufügen](../../../../getting-started/adding-securities.md)).

**Forex**

Die Option `Forex` (Fremdwährung) ermöglicht es dir, die Währung des Kurses für jeden Vermögenswert und seinen Wechselkurs relativ zur Basiswährung des Portfolios zu sehen. Die Felder mit der Bezeichnung `Marktwert**`, `Kaufpreis**` und `Gewinn/Verlust**` (mit Doppelstern) haben dieselbe Bedeutung wie ihre Entsprechungen in der Basiswährung (siehe oben), werden aber in der Fremdwährung dargestellt.

Betrachten wir beispielsweise `share-3`, das in USD gehandelt wird. In der Standardansicht wird der `Marktwert` in EUR angegeben (127,96 in Abbildung 1, untere Hälfte). Wenn du diesen Wert stattdessen in USD sehen möchtest, kannst du das Feld `Marktwert**` auswählen (siehe Abbildung 3).

**Abstand zum gleitenden Durchschnitt (SMA)**

Abbildung: Vermögensaufstellungsbericht von demo-portfolio-04.xml (Marktwert **, SMA und ATH){class=pp-figure}

![](./images/sb-reports-statement-SMA-ATH.png)

Der `Abstand zum SMA` ist eine Kennzahl, die die Differenz zwischen dem aktuellen Kurs einer Aktie und dem Durchschnittskurs dieser Aktie über eine angegebene Anzahl vergangener Tage misst. Das Kürzel „SMA" steht vermutlich für „Simple Moving Average" (einfacher gleitender Durchschnitt).

Wenn du diese Spalte auswählen möchtest, musst du auch einen Zeitraum angeben, z. B. 5 Tage, 20 Tage, 50 Tage oder 200 Tage. Angenommen, du möchtest den &Delta; zum SMA5 (Abstand zum SMA für einen 5-Tage-Zeitraum) von `share-1` kennen. Die letzten 5 verfügbaren Kurse (vor dem 2023-09-12) sind: 20,43, 20,14, 20,015, 19,942 und 19,868 EUR/Anteil. Die Berechnung erfolgt wie folgt:

1. Durchschnittspreis der letzten 5 Tage berechnen = (20,43 + ... + 19,868)/5 = 20,10 EUR.
2. Differenz des heutigen Kurses zum Durchschnittspreis berechnen = 20,43 - 20,08 = 0,33 EUR.
3. Diese Differenz durch den Durchschnittspreis teilen und in Prozent umrechnen = -0,33/20,43 = 1,62 %. Der letzte Kurs ist 1,62 % höher als der Durchschnittspreis der letzten 5 Tage.

**Abstand vom ATH**

`Abstand vom ATH` (All Time High) ist eine ähnliche Kennzahl, die zeigt, wie weit der letzte Kurs in einem Berichtszeitraum vom höchsten Kurs in diesem Zeitraum entfernt ist. Du musst diesen Zeitraum in einem Untermenü auswählen. Beispielsweise war der höchste Kurs von `share-1` im Jahr 2022 am 25. November 2022 19,766 EUR. Durch Hovering über das Feld kannst du den genauen Preis und das Datum des All-Time-High (ATH) sehen. Der letzte Kurs in diesem Zeitraum war 18,638 EUR/Anteil am 30. Dezember 2022. Der &Delta; ATH für 2022 (Abstand zum ATH für das Jahr 2022) beträgt somit (18,638 - 19,766)/19,766 oder -5,71 %.

**Kursbereich**

Abbildung: Vermögensaufstellungsbericht von demo-portfolio-04.xml (Kursbereich){class=pp-figure}

![](./images/sb-reports-statement-price-range.png)

Für dieses Feld musst du einen Berichtszeitraum angeben, z. B. 1, 2 oder 3 Jahre, und optional ein Bewertungsdatum über die Zeitmaschine.

Die Spalte `Kursbereich` zeigt den aktuellen Kurs in Relation zum höchsten und niedrigsten Kurs eines Wertpapiers innerhalb des gewählten Zeitraums. Der aktuelle Kurs hängt jedoch vom gewählten Zeitraum ab.

Abbildung 4 zeigt den Kursbereich für das Jahr 2022, mit dem Bewertungsdatum auf den 12. September 2023 gesetzt (siehe auch Abbildung 1). In diesem Fall entspricht der aktuelle Kurs dem letzten verfügbaren Kurs aus dem Jahr 2022, z. B. dem 30. Dezember 2022. Dies ist NICHT der Kurs in der dritten Spalte, der den Kurs zum Bewertungsdatum der Zeitmaschine zeigt, z. B. 2023-09-12. Wenn ein natürlicherer Zeitraum wie 1 Jahr gewählt wird, entspricht der aktuelle Kurs tatsächlich dem letzten verfügbaren Kurs.

Wenn du über den ersten (kleinen schwarzen) Balken von `share-1` hoverst, erscheint ein Tooltip mit der Erklärung der Kursbereichsberechnung:
- Der höchste Kurs im Zeitraum (All-Time High) ist 19,766 EUR am 25. November 2022.
- Der niedrigste Kurs im Zeitraum ist 15,10 EUR am 8. März 2022.
- Der „aktuelle Kurs" ist 18,638 EUR, der Kurs am 30. Dezember 2022.

Unter der Annahme, dass die Differenz zwischen dem höchsten und niedrigsten Kurs 100 % entspricht, wird die relative Position des aktuellen Kurses zum niedrigsten Kurs wie folgt berechnet:

`(aktueller Kurs - niedrigster Kurs) / (höchster Kurs - niedrigster Kurs)`

Für dieses Beispiel:
`(18,638 - 15,10) / (19,766 - 15,10) = 75,83 %`

Der aktuelle Kurs liegt bei 75,83 % des Intervalls zwischen dem höchsten und niedrigsten Kurs. Der kleine schwarze Balken in der Spalte befindet sich tatsächlich bei ungefähr 3/4 der Spaltenbreite. Alternativ kannst du berechnen, wie weit der aktuelle Kurs vom höchsten Kurs entfernt ist:

`(aktueller Kurs - höchster Kurs) / (höchster Kurs - niedrigster Kurs)`

Für dieses Beispiel:
`(18,638 - 19,766) / (19,766 - 15,10) = -24,17 %`

Die Summe der absoluten Werte beider Indizes ergibt 100 %.

## Mehrere Diagramme

Das Informationspanel zeigt normalerweise ein Diagramm des im oberen Panel ausgewählten Wertpapiers. Du kannst jedoch mehrere Wertpapiere anzeigen (siehe Abbildung 5). Verwende die `Shift`-Taste, um benachbarte Wertpapiere auszuwählen, oder `Ctrl` (`Cmd` auf Mac) für nicht benachbarte. Marker, die du über das :gear: `Diagramm konfigurieren`-Symbol hinzugefügt hast – wie Dividenden, Käufe, Verkäufe usw. – werden nicht mehr angezeigt, um das Diagramm übersichtlich zu halten.

 Abbildung: Mehrere Diagramme im Informationspanel der Ansicht Vermögensaufstellung. {class=pp-figure}

  ![](./images/sb-reports-statement-chart.mp4)

