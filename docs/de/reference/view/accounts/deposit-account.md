---
title: Depotkonten
---

Ein Depotkonto dient als zentraler Hub für die Verwaltung des Geldflusses innerhalb des Portfolios. Es ermöglicht dir, Mittel für Anlageaktivitäten bereitzustellen und eingehende sowie ausgehende Buchungen zu verfolgen. Man kann es sich wie eine Liste vorstellen, ähnlich einer Einkaufsliste, in der Buchungen wie Einlagen und Entnahmen von digitalem Geld erfasst werden. Innerhalb eines Portfolios kann es mehrere Depotkonten geben, zum Beispiel für verschiedene gehandelte Währungen. Im Rahmen des Installationsprozesses werden bereits mindestens ein Wertpapierkonto und ein Depotkonto erstellt.

Abbildung: Beispiel für Depotkonten. {class="pp-figure"}

![](images/sb-accounts-deposit-accounts.png)


## Hauptbereich

In Abbildung 1 (Hauptbereich) sind vier Depotkonten aufgeführt. Es mag unnötig erscheinen, die Währung in den Namen eines Kontos aufzunehmen, da die Währung für jedes Depotkonto bereits in der dritten Spalte in Abbildung 1 angegeben ist. Allerdings kann es hilfreich sein, die Währung in den Namen des Depotkontos aufzunehmen, wenn du aus einer Liste ein Depotkonto auswählen musst, beispielsweise beim Kauf eines Wertpapiers. In solchen Fällen hilft die klar sichtbare Währung im Kontonamen, schnell und korrekt das richtige Konto auszuwählen.

Du kannst je nach deinen Vorlieben und Bedürfnissen verschiedene Namen für Konten verwenden. Wenn du beispielsweise deine Dividenden und Steuern getrennt halten möchtest, könntest du zwei Konten mit den Namen `Dividenden` und `Steuern` anlegen.

Abbildung: Konto hinzufügen. {class=align-right style="width:20%"}

![](images/create-new-account.png)

Um ein neues Depotkonto zu erstellen, klicke auf das grüne +-Symbol oben rechts (siehe Abbildung 2). Wähle dann die Option `Konto hinzufügen`. Da du dich in der Depotkonto-Ansicht befinden, wird ein neues Depotkonto mit dem Namen `Ohne Namen` in der Standardwährung des Portfolios erstellt. Um das Konto umzubenennen, doppelklicke einfach auf das Namensfeld und gib den gewünschten Namen ein. Denke auch daran, die Währung bei Bedarf zu ändern, indem du auf das Währungsfeld (z. B. EUR) doppelklickst und eine andere Währung aus dem Dropdown-Menü auswählst. Während der Navigation in der Währungsliste kannst du den ersten Buchstaben der gewünschten Währung für eine schnellere Navigation verwenden. Anfangs ist das Guthaben des neu erstellten Depotkontos null.

Ein Depotkonto kann negativ sein. Gute Praxis erfordert jedoch, dass du zunächst eine Einlage in ausreichender Höhe hinzufügst, um die folgenden Kaufbuchungen zu decken, so wie du es bei einem echten Broker tun würdest.

Um ein Konto zu deaktivieren, klicke mit der rechten Maustaste auf das Konto und wähle im Kontextmenü `Konto deaktivieren`. Der Kontoname wird ausgegraut dargestellt und ist in der Liste der Depotkonten bei einer Einlagebuchung nicht mehr sichtbar. Mit dem Filter-Symbol (oben rechts) kannst du inaktive Konten ausblenden.

Du kannst ein Depotkonto über das Kontextmenü löschen. Beachte jedoch, dass du ein Konto nur löschen kannst, wenn keine Buchungen damit verknüpft sind.

Wenn du ein Konto mit Buchungen löschen möchtest, musst du zunächst die Buchungen löschen, die mit diesem Konto verknüpft sind. Sobald alle Buchungen entfernt wurden, kannst du das Konto selbst löschen.

Mit der Option „Spalten anzeigen oder ausblenden" (über das :gear:-Zahnrad-Symbol oben rechts erreichbar) kannst du die Ansicht anpassen, indem du Spalten ausblendest oder hinzufügst. Die verfügbaren Spalten sind: `Konto`, `Guthaben`, `Währung`, `Notiz` und `Attribute`. Siehe auch [How-to > Benutzeroberfläche](../../../how-to/user-interface.md) für detailliertere Informationen zur Bearbeitung der Tabelle.

## Informationsbereich

Der Informationsbereich am unteren Rand zeigt die Buchungen des im Hauptbereich ausgewählten Depotkontos an. Er besteht aus zwei Tabs: Buchungen und Kontostandsdiagramm. Der Tab „Buchungen" zeigt Felder wie Datum, Typ, Betrag und Guthaben jeder Buchung. Das Kontostandsdiagramm bietet eine grafische Darstellung des Kontostands. Aufgrund weniger Datenpunkte im Vergleich zu einem historischen Kursdiagramm kann das Diagramm blockierter wirken. Abbildung 3 zeigt den Kontostand des Kontos `Broker-1 (EUR)`, wobei die frühen Spitzen das Ergebnis von Einlagen sind, gefolgt von Käufen am nächsten Tag.

Abbildung: Beispiel für das Kontostandsdiagramm. {class=pp-figure}

![](images/sb-accounts-deposit-accounts-balance-chart.png)

Das Kontextmenü, erreichbar durch Rechtsklick auf das Diagramm, bietet dieselben Optionen wie viele andere Diagramme; beispielsweise kannst du das [Diagramm-Menü des Informationsbereichs `Alle Wertpapiere`](../../view/securities/all-securities.md#diagramm-menu) für weitere Informationen konsultieren. Es gibt keine weiteren Konfigurationseinstellungen.

## Fehlersuche bei Kontostandsabweichungen

Wenn du Abweichungen in einem Depotkonto zwischen dem von Portfolio Performance berechneten Kontostand und dem tatsächlichen Kontostand der Bank oder des Brokers feststellst, kannst du über das Kontextmenü den Fehler untersuchen. Klicke dazu mit der rechten Maustaste auf das Konto im Hauptbereich und wähle „Fehlersuche bei Kontostandsabweichungen" aus dem Menü.

Daraufhin öffnet sich ein Dialogfenster, das die berechneten monatlichen Kontostände des ausgewählten Depotkontos anzeigt. In der Spalte „Erwarteter Kontostand" kannst du den Kontostand eingeben, den du laut deinem Kontoauszug erwartest. Portfolio Performance (PP) nutzt dann die berechnete Differenz, um Buchungen zu identifizieren, die die Abweichung verursachen könnten. Zum Beispiel kann Portfolio Performance Buchungen finden, die auf ein anderes Konto gebucht wurden oder ein Datum in der Zukunft haben.

<video width="100%"  controls>
  <source src="../images/troubleshoot-balance-discrepancy.mp4" type="video/mp4">
</video>
