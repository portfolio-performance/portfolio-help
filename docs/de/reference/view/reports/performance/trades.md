---
title: Trades
---

Ein Trade entsteht, wenn du ein Wertpapier durch eine `Kauf`- oder `Verkauf`-Transaktion oder eine `Einlieferung` oder `Auslieferung` erwirbt oder veräußerst. Alle Trades werden in der Ansicht `Berichte > Performance > Trades` aufgelistet. Es gibt zwei Arten von Trades:

- **Offener Trade**: Ein offener Trade wird mit der ersten `Kauf`- oder `Einlieferungs`-Transaktion eines Wertpapiers initiiert. Das `Startdatum` wird auf das Datum dieser initialen Transaktion gesetzt, während das `Enddatum` offen bleibt, wenn es heute noch Anteile im Portfolio gibt. Folgekäufe desselben Wertpapiers werden *diesem* offenen Trade hinzugefügt, wobei die Anzahl der Anteile und Performance-Indikatoren wie Einstiegswert und Gewinn/Verlust aktualisiert werden. Ein Verkauf reduziert die Anzahl der Anteile. Ein offener Trade kann also mehrere Käufe umfassen. Mit der [Trade-Gruppierung](#trade-gruppierung)-Option "Jeden Erwerb als separaten Trade anzeigen" (siehe unten) bildet jeder Kauf seinen eigenen Trade.

- **Geschlossener Trade**: Ein geschlossener Trade wird mit *jeder* `Verkauf`- oder `Auslieferungs`-Transaktion eines Wertpapiers erstellt. Wenn du ein bestimmtes Wertpapier an drei verschiedenen Daten verkaufst, werden drei separate geschlossene Trades erstellt, jeweils identifiziert durch ihr jeweiliges Kauf- und Verkaufsdatum. Ein Verkauf kann das `Startdatum` des zugehörigen offenen Trades beeinflussen, da das System die FIFO-Methode (First In, First Out) verwendet. Wenn alle Anteile eines bestimmten Kaufs verkauft werden, verschiebt sich das `Startdatum` des offenen Trades auf das Datum des nächsten Kaufs.

Abbildung: Die Ansicht Berichte > Performance > Trades <a href="https://raw.githubusercontent.com/portfolio-performance/portfolio-help/5fc9b00128961e41863ecdeb4653080d583a57ba/docs/en/assets/demo-portfolio-07.xml" title="Rechtsklicken und 'Link speichern unter' wählen zum Herunterladen" style="font-style: normal;">[Portfolio Performance Datei]</a>. {class=pp-figure}

![](./images/trades-overview.svg)

Wenn du dir `Alle Transaktionen` in Abbildung 1 (oberes Panel) ansiehst, kannst du 5 Trades unterscheiden (siehe unteres Panel).
1. Geschlossener Trade (`share-1`), endend am 12. April 2023 durch den Verkauf von 5 von 15 Anteilen. Der Trade begann mit (der Hälfte des) ersten Kaufs am 15. Januar 2021; der zweite Kauf (14. Januar 2022) ist nicht Teil dieses Trades - er gehört vollständig zum offenen Trade darunter.
2. Offener Trade (`share-1`), beginnend am 15. Januar 2021 (erster Kauf von 10 Anteilen). Fünf davon wurden am 12. April 2023 verkauft. Die verbleibenden fünf Anteile tragen jedoch weiterhin zum Endwert des Trades bei, ebenso wie die 5 Anteile aus dem zweiten Kauf am 14. Januar 2022. Der Trade ist offen, weil es heute noch 10 Anteile von `share-1` im Portfolio gibt.
3. Geschlossener Trade (`share-2`), gestartet am 30. September 2022 mit dem Kauf von 8 Anteilen und der Auslieferung von 3 Anteilen am 15. April 2024.
4. Offener Trade (`share-2`): weil es heute noch 5 Anteile von `share-2` im Portfolio gibt, existiert ein offener Trade, beginnend am 30. September 2022 mit dem Kauf von 8 Anteilen.
5. Offener Trade (`share-3`): beginnend mit der Einlieferung von 3 Anteilen, die heute noch im Portfolio sind.


Mit dem `Filter`-Menü kannst du die Liste der Trades auf `Nur offene Trades` oder `Nur geschlossene Trades` beschränken. Wenn in dieser Gruppe nichts ausgewählt ist, werden alle Trades angezeigt. In der zweiten Gruppe kannst du zwischen `Nur profitable Trades` oder `Nur verlustreiche Trades` wählen; im Wesentlichen die grün gefärbten versus die rot gefärbten Zeilen.

Das `Als CSV exportieren`-Symbol enthält einen Export namens `Trades`, der die Tabelle aus Abbildung 1 darstellt. Felder, die mit dem :gear: `Einstellungen`-Symbol hinzugefügt oder entfernt werden, werden auch in der CSV-Datei hinzugefügt oder entfernt. Die meisten verfügbaren Felder sind bereits in Abbildung 1 sichtbar.

## Trade-Gruppierung

Wie die Transaktionen eines Wertpapiers zu Trades kombiniert werden, wird durch die `Trade-Gruppierung`-Option im :gear: `Einstellungen`-Menü gesteuert:

- `Erwerbe zu einem Trade kombinieren` (die Standard-Einstellung): alle Käufe, die gleichzeitig offen sind - oder die durch denselben Verkauf geschlossen werden - bilden einen einzelnen Trade. Dies ist das oben beschriebene Verhalten, das auf dieser Seite verwendet wird; die zwei Käufe von `share-1` ergeben den einen offenen Trade in Abbildung 1, Zeile 2.

- `Jeden Erwerb als separaten Trade anzeigen`: jeder Kauf bildet seinen eigenen Trade, sodass ein Trade maximal einen Kauf und maximal einen Verkauf enthält. Die zwei Käufe von `share-1` ergeben nun *zwei* offene Trades - einer beginnend am 15. Januar 2021 mit 5 Anteilen, einer beginnend am 14. Januar 2022 mit 5 Anteilen - jeweils mit eigenem Einstiegswert, Haltedauer und IRR.

    Wenn ein Verkauf mehr als einen Kauf verbraucht, wird er zwischen ihnen aufgeteilt, wiederum nach dem FIFO-Prinzip. Jeder der resultierenden geschlossenen Trades erhält den Anteil des Verkaufs, der zu seinem Kauf gehört: die Anteile, der Erlös, die Gebühren und die Steuern werden so aufgeteilt, dass die Teile genau den ursprünglichen Verkauf ergeben.

    Da dieselben Transaktionen nur anders zugeschnitten werden, ändern sich die Gesamtsummen über alle Trades nicht; nur die Anzahl der Zeilen und die Werte pro Zeile.

Die Gruppierung wird pro Installation gespeichert, nicht in der Portfolio-Datei, sodass sie für jede Datei gilt, die du öffnest. Die Option ist ausgegraut, wenn die Ansicht mit einer vorausgewählten Menge von Trades geöffnet wurde - zum Beispiel durch Klicken von einem Dashboard-Widget - weil diese Trades so angezeigt werden, wie sie berechnet wurden, und hier nicht neu berechnet werden.

Dieselbe Option wird vom :gear:-Menü des `Trades`-Tabs im Informationsbereich anderer Ansichten angeboten (zum Beispiel unter `Alle Wertpapiere`), wo sie getrennt von der Einstellung dieser Ansicht gespeichert wird.

## Verfügbare Spalten

- *Name*: Die Trades werden nach dem Namen des gehandelten Wertpapiers benannt (z.B. `share-1`). Du kannst den Trade umbenennen, indem du doppelt auf den Namen klickst.
- *Startdatum*: Das Datum der ersten Kauf-/Einlieferungs-Transaktion. Wenn alle Anteile eines bestimmten Kaufs verkauft werden (nach der FIFO-Methode), wird das Startdatum auf das Datum des nächsten Kaufs aktualisiert.
- *Enddatum*: Dies ist entweder das Datum, an dem das Wertpapier verkauft wurde, oder es wird als (offen) markiert, wenn die Position noch aktiv ist. Sobald alle Anteile verkauft sind, wird der offene Trade aus der Liste entfernt.
- *&#35; Transaktionen*: Die Anzahl der Transaktionen in einem Trade ist typischerweise eins (nur eine Kauftransaktion) oder zwei (Kauf + Verkauf). Wenn du über die Zelle nahe dem :material-information-outline:-Symbol hoverst, erscheint ein Popup mit zusätzlichen Informationen. Aus Abbildung 2 lässt sich ableiten, dass 5 Anteile von `share-1` am 12. April 2023 verkauft wurden. Wenn du über den offenen Trade (Zeile 2) hoverst, wird sichtbar, dass 5 Anteile am 15. Januar 2021 gekauft wurden und weitere 5 am 14. Januar 2022. Hier kannst du das FIFO-Prinzip in Aktion beobachten. Die fünf verkauften Anteile werden vom ersten Kauf abgezogen, der ursprünglich aus 10 Anteilen bestand.

    Abbildung: Info-Overlay geschlossener Trade share-1. {class=pp-figure}

    ![](./images/trades-info-overlay.png)

- *Anteile*: Die Anzahl der Anteile im Trade.
- *Einstiegswert*: Dies repräsentiert den Nettotransaktionswert (NTV) des Trades, einschließlich Gebühren und Steuern. Du findest diesen Wert in Abbildung 1, in der letzten Spalte des oberen Panels. Für einen offenen Trade ohne Verkaufstransaktion ist dies der NTV des Kaufs. Zum Beispiel wird der Kauf von `share-3` durch einen einzigen Kauf mit NTV von 1211,40 EUR durchgeführt; einschließlich (fremdländischer) Steuern und Gebühren. Für einen Kauf + Verkauf Trade wie `share-2` wird der Nettotransaktionswert des ursprünglichen Kaufs (67 EUR für 8 Anteile) auf den offenen Trade der verbleibenden 5 Anteile (41,88 EUR = 5/8 * 67 EUR) und den geschlossenen Trade von 3 Anteilen (25,13 EUR = 3/8 * 67 EUR) verteilt.

    Die Situation ist komplexer bei dem 2 Kauf + 1 Verkauf Trade von `share-1`. Der ursprüngliche Nettotransaktionswert des Kaufs von 10 Anteilen am 15. Januar 2021 war 155 EUR. Der zweite Kauf von 5 Anteilen hatte einen Nettotransaktionswert von 84 EUR. Der Einstiegswert der verbleibenden 5 Anteile im offenen Trade (161,50 EUR) wird durch 5 Anteile aus dem ersten Kauf und 5 aus dem zweiten gebildet, dem FIFO-Prinzip in der Verkaufstransaktion folgend. Die 5 verkauften Anteile stammen aus dem ersten Kauf. Der NTV des offenen Trades wird dann: (5/10 * 155 EUR) + (5/5 * 84 EUR) oder 161,50 EUR.

- *Einstiegswert (pro Anteil)*: Aktiviere diese Spalte über das :gear: (Zahnrad)-Symbol in den Einstellungen. Der Wert kann leicht berechnet werden, indem der Einstiegswert durch die Anzahl der Anteile dividiert wird.
- *Ausstiegswert*: Für offene Trades ist dies der Marktwert, der der Anzahl der Anteile multipliziert mit dem aktuellen Kurspreis entspricht. Zum Beispiel ist der aktuelle Kurspreis (11. Oktober 2024) von `share-2` 11,645 EUR/Anteil. Der Ausstiegswert ist 5 x 11,645 = 58,23 EUR. Für einen geschlossenen Trade ist der Ausstiegswert der Nettotransaktionswert des Verkaufs. Zum Beispiel wurde `share-2` am 15. April 2024 verkauft: 3 Anteile x 12,48 EUR/Anteil minus Gebühren & Steuern (4 EUR). Der Ausstiegswert ist somit 34,46 EUR.
- *Ausstiegswert (pro Anteil)*: Ähnlich wie Einstiegswert (pro Anteil); wie oben beschrieben.
- *Gewinn/Verlust*: Der Gewinn/Verlust ist die Differenz zwischen dem Ausstiegswert und dem Einstiegswert. Grüne Zahlen zeigen einen Gewinn, rote Zahlen einen Verlust.
- *Brutto-Gewinn/Verlust*: Dies entspricht dem Wert der vorherigen Spalte plus Steuern und Gebühren.
- *Haltedauer (Tage)*: Für einen einzelnen Kauf geschlossener Trade entspricht sie der Anzahl der Tage zwischen End- und Startdatum. Für offene Trades ist es die Differenz zwischen **heute** und dem Startdatum. Diese Berechnung berücksichtigt *nicht* Wochenenden, Feiertage oder einen anderen Kalender.

    !!! Hinweis
        Bei Trades mit mehreren Käufen ist die Haltedauer ein Durchschnitt, gewichtet nach der Anzahl der Anteile. Zum Beispiel, wenn heute der 2024-10-13 ist, dann ist die Haltedauer von `share-1` für den ersten Kauf in Abbildung 2: (2024-10-13 - 2021-01-15) = 1367 Tage und für den zweiten Kauf (2024-10-13 - 2022-01-14) = 1003 Tage. Der gewichtete Durchschnitt ist [(5 x 1367) + (5 x 1003)]/10 = 1185 Tage.

- *Letzter Trade*: Aktiviere diese Spalte über das :gear: (Zahnrad)-Symbol in den Einstellungen. Sie enthält typischerweise entweder das Enddatum für geschlossene Trades oder das Startdatum für offene Trades. Eine Ausnahme ist ein offener Trade mit mehreren Kauftransaktionen, in diesem Fall wird das Datum der letzten Transaktion verwendet.
- *IRR*: Der interne Zinsfuß; für die detaillierte Berechnung siehe den folgenden Abschnitt.
- *Rendite*: Aktiviere diese Spalte über das :gear: (Zahnrad)-Symbol in den Einstellungen. Die Rendite wird berechnet als: `(Ausstiegswert/Einstiegswert) -1`. Dies dient als Indikator für die Performance des Trades (siehe unten für weitere Details).
- *Notiz*: Die Notiz, die mit dem Wertpapier verbunden ist. Du kannst keine separate Notiz für jeden Trade haben.

Zusätzlich können die folgenden Spalten über das :gear: (Zahnrad)-Symbol in den Einstellungen sichtbar gemacht werden: `Depotkonto`, `ISIN`, `Symbol` und `WKN`. Eine Erklärung dieser Felder findest du in der Beschreibung der [Stammdaten](../../../file/new.md#stammdaten-des-wertpapiers) des Wertpapiers.

## Performance-Berechnung

Die IRR- und Rendite-Spalte repräsentieren die Performance der offenen oder geschlossenen Trades. Beachte, dass du keinen Berichtszeitraum explizit festlegen kannst. Der Berichtszeitraum eines Trades liegt immer zwischen heute und dem Startdatum des Trades. Die Spalte Haltedauer (Tage) gibt eine Angabe der Anzahl der Tage zwischen diesen beiden Daten.

Im Abschnitt [Referenz > Grundkonzepte > Performance > Geldgewichtete Rendite](../../../../concepts/performance/money-weighted.md#irr-auf-transaktionsebene) wird eine ausführliche Berechnung des IRR von offenen und geschlossenen Trades gegeben (mit demselben Beispiel von `share-1` wie oben).

Zusammenfassend, gegeben die [IRR-Gleichung](../../../../concepts/performance/money-weighted.md): $\mathrm{MVE = MVB \times (1 + IRR)^{\frac{RD_1}{365}} + \sum_{t=1} ^{n}CF_t \times (1+IRR)^{\frac{RD_t}{365}} \qquad \text{(Eq 1)}}$

Hier sind `MVE` und `MVB` der [Marktwert am Ende und am Anfang](../../../../concepts/performance/index.md) des Berichtszeitraums (`MVB` ist für einen Trade immer null, siehe unten); `CF_t` ist der Betrag des [*t*-ten Cashflows](../../../../concepts/performance/money-weighted.md#definition-der-cashflows) (ein Kauf, in diesem Fall), und `RD_t` die Anzahl der Tage zwischen diesem Cashflow und heute.

`MVB` ist für einen Trade immer null. Anders als ein Portfolio - das bereits Investitionen halten kann, bevor der gewählte Berichtszeitraum beginnt - beginnt die eigene Timeline eines Trades genau bei seinem ersten Kauf; es ist nichts investiert vor diesem Moment. Also ist MVB = 0 und die späteren Käufe tragen zum MVE bei. Bei mehreren Käufen zu verschiedenen Daten wird jeder durch seine eigene Haltedauer abgezinst, da länger investiertes Geld proportional mehr Zeit hat, sich zu verzinsen.

- Geschlossener Trade (`share-1`): die 5 Anteile wurden am 12. April 2023 zu einem Kurs von 22,40 EUR/Anteil verkauft (5 x 22,40 EUR = 112,00 EUR brutto), minus 5 EUR Gebühr und 2 EUR Steuer, was den unten verwendeten 105 EUR MVE ergibt; gehalten für `817` Tage (`2023-04-12 - 2021-01-15`): `105 EUR = 0 + 77,50 EUR * (1 + IRR)^(817/365)`. Ein IRR von 14,53% löst diese Gleichung exakt. Um einen MVE von 105 EUR zu erreichen, wäre ein initialer Einstiegswert von 77,50 EUR erforderlich, der zu einem jährlichen Zinssatz (IRR) von 14,53% über einen Zeitraum von 817 Tagen wächst.

- Offener Trade (`share-1`): anders als der Einstiegswert (der einfach beide Käufe zu 161,50 EUR summiert), benötigt die IRR-Berechnung den Betrag und das Datum jedes Kaufs separat, wie oben erklärt. Der offene Trade hat zwei Cashflows (Kauf). Wenn du über die Transaktionen-Zelle hoverst, werden die Daten sichtbar (siehe Abbildung 2). Angenommen, heute ist der 2024-10-13, der historische Preis von `share-1` ist 27,14 EUR. Für die verbleibenden 10 Anteile ist MVE = 271,40 EUR.

    - Vom ersten Kauf: 5 verbleibende Anteile, gekauft für 77,50 EUR (=5/10 * 155 EUR), gehalten für 1367 Tage (`2024-10-13 - 2021-01-15`).
    - Zweiter Kauf: 5 Anteile gekauft für 84 EUR, gehalten für 1003 Tage (`2024-10-13 - 2022-01-14`).
    
    Die IRR-Gleichung wird: `271,40 EUR = 0 + 77,50 * (1 + IRR)^(1367/365) + 84 * (1 + IRR)^(1003/365)` oder 17,34%. Beachte, dass sich die Haltedauern und der Ausstiegswert ändern, wenn du dieses Beispiel zu einem späteren Datum ausprobierst.

Die Rendite-Spalte ist ein [einfaches Maß der Performance](../../../../concepts/performance/index.md): `(Ausstiegswert/Einstiegswert) -1`. Anders als IRR annualisiert sie das Ergebnis nicht und gewichtet jeden Kauf nicht nach seiner individuellen Haltedauer - sie vergleicht einfach den (kombinierten) Einstiegswert mit dem Ausstiegswert über die gesamte Laufzeit des Trades. Das macht sie leicht zu berechnen, aber Rendite-Zahlen sind nur direkt zwischen Trades mit ähnlichen Haltedauern vergleichbar, und - für einen Trade mit mehreren Käufen - sie spiegelt nicht wider, *wann* jeder Kauf stattfand, nur die Gesamtsummen.

Für einen Trade mit einem einzelnen Kauf, wie den offenen Trade von share-3, sind der interne Zinsfuß (IRR), die zeitgewichtete Rendite pro Jahr (TTWROR p.a.) und die einfache Rendite identisch. Zum Beispiel ist die *periodische* einfache Rendite von `share-3` -5,74%. Die *annualisierte* IRR ist -11,24%. Du kannst eine periodische Rendite r mit der [Formel](../../../../concepts/performance/time-weighted.md#ttwror-pa) annualisieren: `((1 + r)^(365/HP)) - 1`; wobei HP die Haltedauer ist. Zum Beispiel hat die periodische Rendite von -5,74% für eine Haltedauer von 181 Tagen einen annualisierten Wert von `((1 - 0.0574)^(365/181)) - 1` oder -11,24%, was genau der IRR ist.

- Geschlossener Trade (`share-1`): r = (105 EUR/77,50 EUR) - 1 = 35,48%
- Offener Trade (`share-1`): r = (271,40 EUR/161,50 EUR) - 1 = 68,05%

Beachte, dass die Rendite des offenen Trades (68,05%) sehr anders aussieht als sein IRR (17,34%): Rendite ist die *periodische* Rate über die gesamte Haltedauer, während IRR die equivalente *annualisierte* Rate ist - dieselbe Unterscheidung wie oben. Anwendung derselben Annualisierungsformel über die (gewichtete Durchschnitts-)Haltedauer von 1185 Tagen, `((1 + 0.6805)^(365/1185)) - 1`, ergibt 17,34%, was mit dem IRR bis zur angezeigten Genauigkeit übereinstimmt. Diesmal ist es nur eine Näherung (anders als die exakte Übereinstimmung bei share-3): bei mehreren Käufen behandelt dieser Shortcut die Haltedauer als einen einzelnen Durchschnitt, anstatt jeden Kauf individuell zu gewichten, wie es der IRR tut.
