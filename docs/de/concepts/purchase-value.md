---
title: Anschaffungswert
---
Der **Anschaffungswert** eines Wertpapiers ist die Gesamtsumme, die erforderlich ist, um dieses Wertpapier innerhalb eines bestimmten [Berichtszeitraums](./reporting-period.md) zu erwerben. Der Preis pro Aktie hängt vom Kaufdatum in Relation zum Berichtszeitraum ab.  

- Wenn der Kauf **innerhalb** des Berichtszeitraums stattfindet, ist der Wert die Summe aller Kauftransaktionen (+) und Verkaufstransaktionen (-), einschließlich Gebühren und Steuern.  
- Wenn der Kauf **vor** dem Berichtszeitraum stattfand, basiert der Wert auf dem Marktwert zu Beginn des Zeitraums. Der ursprüngliche Kaufpreis wird *nicht* berücksichtigt, als wäre das Wertpapier zu Beginn des Berichtszeitraums gekauft worden.  
- Wenn der Kauf **nach** dem Berichtszeitraum stattfindet, ist der Anschaffungswert null. In diesem Zeitraum sind keine Wertpapiere verfügbar.  

Der **Anschaffungspreis** ist der hypothetische durchschnittliche Kaufpreis pro Aktie, basierend auf allen Käufen oder Bewertungen. Die Begriffe Anschaffungswert und Anschaffungspreis werden in [Ansicht > Berichte > Performance > Wertpapiere](../reference/view/reports/performance/securities.md) verwendet (siehe Abbildung 1).  

Als Referenz dient das Szenario aus [demo-portfolio-03.xml](../assets/demo-portfolio-03.xml). Eine Übersicht aller Transaktionen findet sich im Abschnitt zur [geldgewichteten Rendite](./performance/money-weighted.md).  

Abbildung: Anschaffungswert von Wertpapieren für mehrere Berichtszeiträume. {class=pp-figure}

![](images/purchase-value-reports-securities.png)

Wie in Abbildung 1 dargestellt, hängt der ausgewiesene Anschaffungswert einiger Wertpapiere (z. B. `share-1`) vom gewählten Berichtszeitraum ab. Schauen wir uns zunächst `share-2` an, dessen Anschaffungswert und Anschaffungspreis über alle drei Berichtszeiträume hinweg unverändert bleiben.  

Aus [demo-portfolio-03.xml](../assets/demo-portfolio-03.xml) ist bekannt, dass am 30. September 2022 8 Aktien zu 8 EUR/Aktie gekauft wurden, insgesamt 67 EUR, einschließlich 3 EUR Gebühren und Steuern. Da dieses Kaufdatum in jeden Berichtszeitraum fällt, dienen die tatsächlichen Kaufdaten als Grundlage für alle drei Berichtszeiträume, was zu einem Anschaffungswert von 67 EUR und einem Anschaffungspreis von 8 EUR/Aktie führt.  

`Share-1` ist komplexer. Am 15. Januar 2021 wurden 10 Aktien für insgesamt 155 EUR (einschließlich Gebühren und Steuern) gekauft, und am 14. Januar 2022 weitere 5 Aktien für 84 EUR. Am 12. April 2023 wurden 5 Aktien für 105 EUR verkauft.  

Die historischen Preise für den 3-, 2- und 1-Jahres-Berichtszeitraum betragen 14,705 EUR, 17,794 EUR bzw. 18,15 EUR/Aktie. Weitere Details siehe Abbildung 2 der [geldgewichteten Rendite](./performance/money-weighted.md).  

- **1-Jahres-Berichtszeitraum**  

Beide Käufe erfolgten vor Beginn des Berichtszeitraums. Der historische Preis von 18,15 EUR/Aktie zu Beginn des Zeitraums wird zur Bewertung des Wertpapiers verwendet.  

Zu Beginn des Zeitraums befanden sich 15 Aktien im Portfolio, mit einem Gesamtwert von 15 × 18,15 EUR = 272,25 EUR. Während des Zeitraums wurden 5 Aktien verkauft. Die verbleibenden 10 Aktien waren (272,25 × 10/15) = 181,50 EUR wert, was genau dem Anschaffungswert für diesen 1-Jahres-Berichtszeitraum entspricht.  

Der Anschaffungspreis beträgt 18,15 EUR/Aktie, was dem historischen Preis zu Beginn des Berichtszeitraums entspricht.  

- **2-Jahres-Berichtszeitraum**  

Da der Zeitraum am 12. Juni 2021 beginnt, fällt der erste Kauf außerhalb des Zeitraums, während der zweite Kauf und die Verkaufstransaktion innerhalb des Zeitraums stattfinden.  

Zu Beginn des Zeitraums werden die 10 vorhandenen Aktien mit 10 × 17,794 EUR/Aktie = 177,94 EUR bewertet. Nach dem FIFO-Prinzip werden 5 Aktien verkauft, wodurch ein Restwert von 177,94 / 2 = 88,97 EUR verbleibt.  

Weitere 5 Aktien werden für 84 EUR gekauft. Der gesamte Anschaffungswert für diesen Zeitraum beträgt somit 88,97 + 84 = 172,97 EUR.  

Der Anschaffungspreis ist der gewichtete Durchschnitt aus der Bewertung des ersten Kaufs (17,794 EUR/Aktie) und dem zweiten Kauf (16 EUR/Aktie), berechnet als: (17,794 + 16) / 2 = 16,90 EUR/Aktie.

- **3-Jahres-Berichtszeitraum**

Da alle Transaktionen innerhalb des Berichtszeitraums stattfinden, werden die tatsächlichen Kaufdaten verwendet.  

Der erste Kauf von 10 Aktien wird mit 155 EUR bewertet. Nach dem Verkauf verbleiben nur 5 Aktien, was einen Zwischen-Anschaffungswert von 155 / 2 = 77,50 EUR ergibt.  

Der zweite Kauf wird mit 84 EUR bewertet, was einen endgültigen Anschaffungswert von 77,50 + 84 = 161,50 EUR ergibt. Diese Berechnung wird im Pop-over angezeigt, wenn man über den Anschaffungswert fährt (siehe Abbildung 3).  

Abbildung: Pop-over-Panel für das Anschaffungswert-Feld. {class=pp-figure}  

![](images/purchase-value-pop-over.png)  

Der Anschaffungspreis ist der Durchschnitt der ersten und zweiten Kaufpreise, berechnet als: (15 + 16) / 2 = 15,50 EUR/Aktie.
