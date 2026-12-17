---
title: Letzte Kurse
---

Mit dem Menü [Online](../../online.md) kannst du die historischen Kurse einiger oder aller deiner Wertpapiere aktualisieren. Je nach Internetverbindung, gewähltem Datenanbieter und Anzahl der Wertpapiere kann dieser Vorgang sehr schnell oder spürbar langsam sein.

Die Ansicht `Preisupdate-Status` (siehe Abbildung 1) bietet einen detaillierten Statusbericht dieses (automatischen) Update-Prozesses.

Abbildung: Menü Ansicht > Preisupdate-Status.{class=pp-figure}

![](images/mnu-view-price-update-status.png)

Der Titel oben links zeigt den Namen der Ansicht und das Datum der angezeigten Aktualisierung. Auf der rechten Seite findest du mehrere (Dropdown-)Buttons und das :gear:-Symbol für `Spalten anzeigen oder ausblenden`.

Standardmäßig zeigt die Tabelle darunter folgende Spalten.

- Name des Wertpapiers  
- Letzter Kurs  
- Datum des letzten Kurses 

Die nächsten sechs Spalten zeigen den Status, die Quelle und eventuelle Fehlermeldungen im Zusammenhang mit dem Update-Prozess für sowohl historische Kurse als auch den letzten Kurs. Der Status kann sein:

- `Aktualisiert`  
- `Keine Änderung`  
- `Übersprungen` – angezeigt, wenn die Kursquelle auf `Kein automatischer Kursdownload` 
  in den [Stammdaten des Wertpapiers](../../file/new.md#stammdaten-des-wertpapiers) gesetzt ist.  

Die Kursquelle wird ebenfalls in den Stammdaten des Wertpapiers definiert.

Mit dem :gear:-Symbol kannst du diese Ansicht anpassen, um verschiedene Spalten anzuzeigen.

Der Dropdown-Button `Kurse aktualisieren` (oben) funktioniert ähnlich wie das [Online](../../online.md)-Menü.  

- Die Auswahl `In Bearbeitung` zeigt dir eine vorläufige Ansicht des Update-Prozesses während er läuft.  
- Sobald das Update abgeschlossen ist, werden alle Informationen gelöscht. Um den letzten Statusbericht (siehe Abbildung 1) zu behalten, wähle den Button `Abgeschlossen`.
- Wenn der Update-Prozess auf einen Fehler stößt (z. B. die Quellwebsite ist nicht verfügbar), kannst du das Fehlerprotokoll über den Button `Fehler` anzeigen.  

Es gibt auch einen dedizierten Button `Portfolio-Report migrieren` für Nutzer, die zuvor auf die externe Portfolio-Report-Website als Datenquelle angewiesen waren und nun auf die eingebaute Portfolio Performance-Datenquelle wechseln möchten.
