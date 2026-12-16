---
title: Hilfe > Fehlerbehebung
description: Leitfaden zur Fehlerbehebung für Portfolio Performance – Logdateien anzeigen, UI zurücksetzen, Update-Fehler behandeln und wichtige Dateiorte für verschiedene Betriebssysteme.
changes:
  - date: 2025-06-14
    author: Nirus2000
    description:
      - Bilder aktualisiert
      - OS-Informationen hinzugefügt
---

In seltenen Fällen kann die Portfolio Performance-App fehlerhaft funktionieren oder abstürzen. Unter dem **Hilfe**-Menü gibt es drei wichtige Optionen, die in solchen Fällen helfen können.

## Fehlerprotokoll anzeigen

Jedes Mal, wenn die App startet, wird eine Logdatei erzeugt. du kannst dieses Protokoll innerhalb der Anwendung über `Hilfe > Fehlerprotokoll anzeigen` einsehen. Durch Doppelklicken auf eine Nachricht wird der vollständige Eintrag angezeigt. Wenn kein Fehler aufgetreten ist, wird das Protokoll minimal sein:

Abbildung: Log nach erfolgreichem Start {class="pp-figure"}

![](./images/show-error-log-minimal.png)

Wenn Fehler auftreten, werden sie der Reihe nach aufgelistet:

Abbildung: Log nach fehlgeschlagener Operation {class="pp-figure"}

![](./images/show-error-log-multiple-errors.png)

Durch Doppelklicken auf einen Fehler-Eintrag werden detailliertere Informationen geöffnet:

Abbildung: Detaillierte Fehleransicht {class="pp-figure"}

![](./images/show-error-log-multiple-errors-dbl-click.png)

Wenn das Portfolio weiterhin geöffnet werden kann, solltest du die historische Kursquelle für das betroffene Wertpapier korrigieren. Wenn nicht, öffnest du die XML-Datei in einem Texteditor und entfernst manuell die fehlerhafte Datenquelle.

du kannst den Logtext in die Zwischenablage kopieren, zum Beispiel wenn du im [Forum](https://forum.portfolio-performance.info/) um Hilfe bitten möchtest, oder ihn in einer Datei speichern.

## Fehlerprotokoll speichern

Die Logdatei wird automatisch in deinem Benutzerzeichnis gespeichert. dein Standardstandort hängt vom Betriebssystem ab:

- **Windows**:  
  `C:\Users\dein-Name\AppData\Local\PortfolioPerformance\workspace\.metadata\`

- **macOS**:  
  `/Users/dein-Name/Library/Application Support/name.abuchen.portfolio.ui/workspace/.metadata/`

- **Linux**:  
  `/home/dein-Name/.portfolio-performance/workspace/.metadata/`

Um das aktuelle Protokoll in eine `.log`-Datei zu exportieren, verwendest du den Befehl `Hilfe > Fehlerprotokoll speichern`.

Diese Version enthält mehr technische Details als das In-App-Fenster:

```
!SESSION 2025-06-07 14:12:08.240 -----------------------------------------------
eclipse.buildId=0.76.3.
java.version=21.0.5
java.vendor=Azul Systems, Inc.
BootLoader constants: OS=win32, ARCH=x86_64, WS=win32, NL=de_DE
Command-line arguments:  -os win32 -ws win32 -arch x86_64

This is a continuation of log file C:\Users\[dein-Name]\AppData\Local\PortfolioPerformance\workspace\.metadata\.bak_0.log
Created Time: 2025-06-07 14:27:55.719

!ENTRY name.abuchen.portfolio.ui 4 0 2025-06-07 14:27:55.719
!MESSAGE Widget is disposed
!STACK 0
org.eclipse.swt.SWTException: Widget is disposed
	at org.eclipse.swt.SWT.error(SWT.java:4922)
	at org.eclipse.swt.SWT.error(SWT.java:4837)
...
```

Bei der Meldung von Problemen auf [GitHub](https://github.com/portfolio-performance/portfolio/issues) fügst du diese Logdatei bei. Vermeide das Hochladen von Portfolios, die sensible Daten enthalten.

## Debug: UI zurücksetzen

Die Option `Hilfe > Debug: UI zurücksetzen` öffnet einen Dialog. Nach Bestätigung startest du die Anwendung neu:

Abbildung: Dialog "GUI zurücksetzen" {class="pp-figure"}

![](./images/reset-UI.png)

Abbildung: Erfolgreiche Bestätigung des Zurücksetzens {class="pp-figure"}

![](./images/reset-UI-successful.png)

Das Zurücksetzen der UI beeinflusst **nicht**:

- Erstellte Ansichten
- Benutzerdefinierte Berichtszeiträume
- Liste der zuletzt geöffneten Dateien

Es setzt **zurück**:

- Fenstergröße und -position
- Sichtbarkeit/Layout der Bereiche
- Offene Dateien (werden beim Neustart nicht erneut geöffnet)

Verwendest du **UI zurücksetzen** als ersten Schritt mit minimaler Auswirkung bei der Fehlerbehebung von UI-Problemen.

## Update-Fehler

Wenn die Installation beschädigt ist oder Dateien fehlen, können automatische Updates fehlschlagen. In solchen Fällen erscheint eine Fehlermeldung:

Abbildung: Update-Fehlermeldung {class="pp-figure"}

![](./images/error-on-updating.png)

Die empfohlene Lösung ist, die Anwendung zu löschen und neu zu installieren.
