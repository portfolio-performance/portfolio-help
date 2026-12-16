---
title: Kostenprinzip 
---
# Gewinne und Anschaffungskostenprinzip: FIFO vs. Gleitender Durchschnitt

Um realisierte und unrealisierte Gewinne nach dem Verkauf eines Wertpapiers korrekt zu bewerten, müssen der verkaufte Betrag und der verbleibende Marktwert mit den Anschaffungskosten des Wertpapiers verglichen werden. Während dies bei einem einzelnen Kauf gefolgt von einem Verkauf einfach ist, gibt es verschiedene Definitionen und Methoden, wenn mehrere Käufe und Verkäufe zu unterschiedlichen Preisen stattfinden. Portfolio Performance berechnet Gewinne anhand zweier Methoden:

- Das **FIFO**-Prinzip (First-In, First-Out)
- Das **Gleitender-Durchschnitt**-Prinzip, auch bekannt als **Adjusted Cost Base (ACB)** 

Beim FIFO-Verfahren behält jede Aktie ihren ursprünglichen Kaufpreis. Bei einem Verkauf werden die ältesten Aktien zuerst verkauft, und der resultierende Gewinn oder Verlust wird anhand ihrer Anschaffungskosten ermittelt.
Beim Gleitender-Durchschnitt-Verfahren wird allen Aktien derselbe durchschnittliche Kaufpreis zugewiesen.

!!! info "Typische Anwendungsfälle"
	**FIFO** wird typischerweise in Deutschland 🇩🇪 verwendet.  
	**Gleitender Durchschnitt** wird typischerweise in Österreich 🇦🇹 ([*GLD-Preis: gleitender Durchschnittspreis*](https://de.wikipedia.org/wiki/Gleitender_Durchschnittspreis)), Kanada 🇨🇦 ([*ACB: Adjusted Cost Base*](https://www.adjustedcostbase.ca/blog/how-to-calculate-adjusted-cost-base-acb-and-capital-gains/)), Frankreich 🇫🇷 ([*CUMP: Coût Unitaire Moyen Pondéré*](https://bofip.impots.gouv.fr/bofip/3619-PGP.html/identifiant%3DBOI-RPPM-PVBMI-20-10-20-40-20191220)) verwendet.


### Beispiel 1:

Betrachten wir folgende Transaktionen für ein bestimmtes Wertpapier:

Kauf: 100 Aktien zu einem Aktienpreis von 95 €  
Kauf: 200 Aktien zu einem Aktienpreis von 105 €  
Kauf: 100 Aktien zu einem Aktienpreis von 107 €  
Verkauf: 150 Aktien zu einem Aktienpreis von 110 €.  

**Gleitender-Durchschnitt-Methode :**

Der gleitende Durchschnittspreis der 400 Aktien ist: $\frac{(100 * 95 €)+(200 * 105 €)+(100 * 107 €)}{400} = 103 €$  
Dies ist der Anschaffungspreis der 150 verkauften Aktien und auch der verbleibenden 250 Aktien.  
Der **realisierte Gewinn** dieses Verkaufs beträgt daher: $150 * 110 € - 150 * 103 € = 1050 €$  
Die **unrealisierten Gewinne** der verbleibenden Aktien betragen $250 * 110 € - 250 * 103 € = 1750 €$  
Hinweis: Die verbleibenden Aktien haben weiterhin denselben Anschaffungspreis wie vor dem Verkauf.  

**FIFO-Methode :**

Die 150 verkauften Aktien sind die ältesten: 100 aus dem ersten Kauf und 50 aus dem zweiten Kauf.  
Der **realisierte Gewinn** dieses Verkaufs beträgt daher $100 * (110 € - 95 €) + 50 * (110 € - 105 €) = 1750 €$  
Dies entspricht einem durchschnittlichen FIFO-Anschaffungspreis der verkauften Aktien von $\frac{(100 * 95 €) + (50 * 105 €)}{150} = 98,33 €$  

Die **unrealisierten Gewinne** der verbleibenden Aktien betragen: $150 * (110 € - 105 €) + 100 * (110 € - 107 €) = 1050 €$  
Dies entspricht einem durchschnittlichen FIFO-Anschaffungspreis der verbleibenden Aktien von $\frac{(150 * 105 €) + (100 * 107 €)}{250} = 105,8 €$  

Hinweis: Die verbleibenden Aktien haben nicht denselben durchschnittlichen Kaufpreis wie vor dem Verkauf, er stieg von 103 € auf 105,8 €.


### Beispiel 2:
Wir ergänzen das obige Beispiel um neue Transaktionen, wobei wir nun die verbleibenden 250 Aktien besitzen.  
Kauf: 50 Aktien zu einem Aktienpreis von 100 €   
Kauf: 300 Aktien zu einem Aktienpreis von 107,5 €   
Verkauf: 200 Aktien zu einem Aktienpreis von 108 €  

**Gleitender-Durchschnitt-Methode :**

Der gleitende Durchschnittspreis der 600 Aktien ist: $\frac{(250 * 103 €)+(50 * 100 €)+(300 * 107,5 €)}{250+50+300} = 105 €$  
Dies ist der Anschaffungspreis der 200 verkauften Aktien und auch der verbleibenden 400 Aktien.  
Der **realisierte Gewinn** dieses Verkaufs beträgt daher: $200 * 108 € - 200 * 105 € = 600 €$  
Die gesamten realisierten Gewinne aus beiden Verkäufen betragen $1050 € + 600 € = 1650 €$  
Die **unrealisierten Gewinne** der verbleibenden Aktien betragen $400 * 108 € - 400 * 105 € = 1200 €$  

**FIFO-Methode :**

Die 200 verkauften Aktien sind die ältesten: die 150 aus dem zweiten Kauf und 50 aus dem dritten Kauf.  
Der **realisierte Gewinn** dieses Verkaufs beträgt daher $150 * (108 € - 105 €) + 50 * (108 € - 107 €) = 500 €$  
Dies entspricht einem durchschnittlichen FIFO-Anschaffungspreis der verkauften Aktien von $\frac{(150 * 105 €) + (50 * 107 €)}{200} = 105,5 €$ 
 
Die gesamten realisierten Gewinne aus beiden Verkäufen betragen $1750 € + 500 € = 2250 €$  
Die **unrealisierten Gewinne** der verbleibenden Aktien betragen: $50 * (108 € - 107 €) + 50 * (108 € - 100 €) + 300 * (108 € - 107,5 €) = 600 €$  
Dies entspricht einem durchschnittlichen FIFO-Anschaffungspreis der verbleibenden Aktien von $\frac{(50 * 107 €) + (50 * 100 €) + (300 * 107,5 €)}{400} = 106,5 €$

Abbildung: Anschaffungspreis im Wertpapier-Chart. {class= pp-figure}

![](images/cost-acquisition-method-security-chart.png)

Beachte, dass der gleitende Durchschnittspreis bei einem Verkauf unverändert bleibt, während sich der FIFO-Durchschnittspreis ändert.  

Zusammenfassung: 

| Gewinne            | Gleitender Durchschnitt | FIFO   | 
| :--------------: | :------------: | :------| 
| Unrealisierte Gewinne | 1200 €         | 600 €  | 
| Realisierte Gewinne   | 1650 €         | 2250 € | 
| Gesamt            | 2850 €         | 2850 € | 

Der Gesamtgewinn bleibt gleich, wird aber je nach verwendeter Kostenmethode unterschiedlich zwischen realisierten und unrealisierten Gewinnen verteilt. Genau das wird von Portfolio Performance in [Berichte > Performance > Berechnung](../reference/view/reports/performance/calculation.md) dargestellt:
Abbildung: Performance-Berechnung mit der Gleitender-Durchschnitt-Methode. {class= pp-figure}

![](images/cost-acquisition-method-calculation-ACB.png)

Abbildung: Performance-Berechnung mit der FIFO-Methode. {class= pp-figure}

![](images/cost-acquisition-method-calculation-FIFO.png)

In Portfolio Performance kannst du:  

- Den **Anschaffungspreis** (durchschnittliche Anschaffungskosten pro Aktie) deiner Aktien im [Wertpapier-Chart](../reference/view/securities/all-securities.md)
 und in den Spalten von [Berichte > Vermögensübersicht](../reference/view/reports/statement/index.md)
 und [Berichte > Performance > Wertpapiere](../reference/view/reports/performance/securities.md)
- Den **Anschaffungswert** (Anschaffungspreis × Anzahl der Aktien) in den Spalten von [Berichte > Vermögensübersicht](../reference/view/reports/statement/index.md) und [Berichte > Performance > Wertpapiere](../reference/view/reports/performance/securities.md)
Abbildung: Anschaffungspreis- und Anschaffungswert-Spalten. {class= pp-figure}

![](images/cost-acquisition-method-purchase-price-columns.png)

- Die **unrealisierten** und **realisierten Kapitalgewinne** in [Berichte > Performance > Berechnung](../reference/view/reports/performance/calculation.md)
 und dem zugehörigen Widget sowie in den Spalten von [Berichte > Vermögensübersicht](../reference/view/reports/statement/index.md) und [Berichte > Performance > Wertpapiere](../reference/view/reports/performance/securities.md).

Abbildung: Performance-Berechnungs-Widget. {class= pp-figure}

![](images/cost-acquisition-method-widget.png)
![](images/cost-acquisition-method-widget-option.png)
