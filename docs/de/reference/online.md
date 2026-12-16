---
title: Menü Online
---

Um die Performance deines Portfolios zu beurteilen, ist es unerlässlich, historische Kurse oder Quotes für alle Wertpapiere zu haben. Diese kannst du manuell eingeben oder, komfortabler, über einen Kursdienst (Quote Feed) beziehen. Das kann in Form einer Tabelle auf einer Website oder einer anderen Online-Datenquelle sein. Mit dem Menü `Online` können diese historischen Kurse aktualisiert werden.

Abbildung: Menü Online.{class=pp-figure}

![](images/mnu-online.png)


## Kurse aktualisieren
Für alle Wertpapiere, die mit einem Online-Kursdienstanbieter verbunden sind, löst dieser Befehl eine Anfrage an den Online-Dienst nach den neuesten Kursen aus – vom ersten historischen Kurs bis zum heutigen Tag.

Kurse, die zuvor heruntergeladen, später aber gelöscht wurden, werden wiederhergestellt. Kurse, die nach dem Online-Download manuell geändert wurden oder die in der historischen Kurstabelle nicht online verfügbar sind (z. B. Kurse aus ferner Vergangenheit), bleiben bei diesem Vorgang jedoch unverändert.

Die Meldung `xxx verbleibende Vorgänge` erscheint kurz in der unteren linken Ecke des Fensters und zeigt den Fortschritt des Aktualisierungsprozesses an. Dieser Prozess läuft im Hintergrund und beeinflusst andere Vorgänge nicht.

Wenn du mehr Details über den Aktualisierungsprozess möchtest, steht eine spezielle Ansicht [Kurs-Update-Status](./view/general-data/price-update-status.md) zur Verfügung.

## Kurse aktualisieren (nur aktive Wertpapiere)

Wertpapiere können in der Registerkarte Stammdaten des Panels Wertpapierattribute als aktiv oder inaktiv gesetzt werden (siehe Abbildung 2, unten).

Abbildung: Inaktiv-Einstellung in der Registerkarte Stammdaten.{class=pp-figure}

![](../reference/file/images/securities-master-data.svg)

Dieser Befehl aktualisiert nur die Wertpapiere, bei denen die Option `Inaktiv` deaktiviert ist.

## Kurse aktualisieren (nur gehaltene Wertpapiere)

Mit diesem Menü kannst du die Kursaktualisierungen auf Wertpapiere beschränken, die du tatsächlich besitzt (hältst) oder die zu einer Beobachtungsliste hinzugefügt wurden (d. h. *ohne* erfasste Käufe).


## Kurse aktualisieren (kein Instrument ausgewählt/xxx Instrumente ausgewählt)

In einer Tabellenansicht wie Alle Wertpapiere kann man eines oder mehrere Wertpapiere auswählen. Für eine zusammenhängende Auswahl klicke auf die erste Zeile, halte Shift gedrückt und klicke auf die letzte Zeile. Für eine nicht zusammenhängende Auswahl verwende die Ctrl-Taste.

Das Menü zeigt eine Angabe (xxx) über die Anzahl der ausgewählten Wertpapiere. Nur diese Wertpapiere werden aktualisiert.

## Kurse aktualisieren (Beobachtungsliste)

Eine [Watchliste](../reference/file/new.md#watchliste) ist eine manuell erstellte Gruppe von Wertpapieren. In Abbildung 1 wurden zwei Beobachtungslisten eingerichtet (benannt `Indices` und `Asia`). Mit diesem Menü kannst du die historischen Kurse nur für die Wertpapiere in diesen Beobachtungslisten aktualisieren.

