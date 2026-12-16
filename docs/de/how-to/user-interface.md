---
title: Benutzeroberfläche
---

Abbildung 1 zeigt einen typischen Startbildschirm von Portfolio Performance mit zwei geöffneten Portfolios: `demo-portfolio-03.xml` und das eingebaute Portfolio `kommer`. Das aktive Portfolio ist `kommer`, dessen Inhalte derzeit auf dem Bildschirm angezeigt werden.

Abbildung: Typischer Startbildschirm des Portfolio-Performance-Programms. {class=pp-figure}

![](images/components-UI.svg)

## Komponenten

Abbildung 1 zeigt die Elemente der Benutzeroberfläche, die bei Auswahl der Ansicht `Alle Transaktionen` sichtbar sind. Diese Ansicht kann über die Seitenleiste oder das Menü `Ansicht > Alle Transaktionen` erreicht werden. In diesem Beispiel ist die letzte Dividendentransaktion ausgewählt, wodurch im Informationsbereich ein Diagramm mit den historischen Kursen von `Mercedes Benz Group` angezeigt wird.

- **Menüleiste** mit fünf Elementen: `Datei`, `Ansicht`, `Transaktion`, `Online` und `Hilfe`. Dieses Top-Menü bleibt in allen Ansichten identisch. Untermenüs können jedoch dynamisch sein. Zum Beispiel ist der Menüpunkt `Transfer zwischen Konten ...` nur verfügbar, wenn mehr als ein Einlagekonto vorhanden ist. Eine [Übersicht aller Menüs und Untermenüs](../reference/index.md) findet sich im Referenzteil des Handbuchs.
- **Geöffnete Portfolios**: Du kannst mehrere Portfolios gleichzeitig öffnen. Das hervorgehobene Projekt wird unten angezeigt. Projekte, die mit einem Stern (*) vor dem Namen markiert sind, wurden geändert und sollten vor dem Schließen gespeichert werden. Es ist möglich, zwei Projekte [nebeneinander](../how-to/copy-securities.md) in der Benutzeroberfläche anzuzeigen.
- Die **Seitenleiste** dient als bequemer Shortcut für den Zugriff auf verschiedene Ansichten innerhalb des Projekts. Alle verfügbaren Optionen können auch über das `Ansicht`-Menü erreicht werden. Beachte, dass die Liste in der Seitenleiste die Optionen des `Ansicht`-Menüs spiegelt und eine eins-zu-eins-Übersetzung der verfügbaren Ansichten bietet. Die gewählte Ansicht bestimmt den Inhalt, der in den angrenzenden oberen und unteren Bereichen angezeigt wird. Neben den Optionen `Wertpapiere` und `Taxonomien` ermöglicht ein sehr kleines (grünes) Icon das Hinzufügen neuer Elemente.

    Um die Seitenleiste auszublenden oder einzublenden, kannst du die Menüoption `Ansicht > Optionen > Seitenleiste ausblenden/einblenden` verwenden. Alternativ kannst du das Tastenkürzel `Strg+K` nutzen, um die Sichtbarkeit der Seitenleiste schnell umzuschalten.

- **Doppelbereich-Ansichten**: In PP bestehen alle Ansichten aus Doppelbereich-Layouts mit einem Hauptbereich und einem Informationsbereich. Wenn du ein Element im Hauptbereich auswählst, werden detailliertere Informationen zu diesem Element im Informationsbereich angezeigt. Wenn du eine Einzelbereich-Ansicht bevorzugst, kannst du den Informationsbereich ausblenden (wie unten beschrieben), was den Eindruck einer Einzelbereich-Ansicht erzeugt, wie in der Einstellungen-Ansicht.
- **Hauptbereich**: Im Beispiel von Abbildung 1 enthält der Hauptbereich die Ansicht `Alle Transaktionen`. Dies ist eine Liste aller Transaktionen, die du in deinem Portfolio durchgeführt hast, wie Einlagen, Entnahmen, Käufe und Verkäufe. Die Standard-Spalten wie `Datum`, `Typ`, `Wertpapier` usw. sind zunächst sichtbar. Du kannst sie jedoch über das Einstellungen-Icon (Zahnrad) in der oberen rechten Ecke anpassen. Beachte, dass die Datenwerkzeug-Icons in der oberen rechten Ecke spezifisch für diese Ansicht sind und nicht unbedingt in anderen Ansichten erscheinen.
- Der **Informationsbereich** folgt der Auswahl im Hauptbereich. Zum Beispiel wird bei Auswahl von `NVIDIA Corp` im Hauptbereich von Abbildung 1 das Diagramm dieser Aktie im Informationsbereich angezeigt. Du kannst den Informationsbereich mit dem Menü `Ansicht > Optionen > Informationsbereich ausblenden/einblenden` ein- oder ausblenden. Das Tastenkürzel ist `Strg+L`.
- **Trennleiste**: Der Bereich, der von den oberen und unteren Bereichen eingenommen wird, kann über die Trennleiste angepasst werden. Die Trennleiste kann bis ganz nach oben oder unten gezogen werden, sodass du das Layout nach deinen Wünschen anpassen kannst. Zusätzlich gibt es eine vertikale Trennleiste am rechten Rand der Seitenleiste.
- **Scrollbalken** erscheinen, wenn nicht aller Text angezeigt werden kann. In Abbildung 1 gibt es zwei vertikale und einen horizontalen Scrollbalken.

## Tabellenbearbeitung

Der Hauptbereich in Abbildung 1 besteht aus einer Tabelle. Das erste Icon in den Datenwerkzeugen ermöglicht das Filteren der Zeilen in der Tabelle, zum Beispiel um nur Kauftransaktionen anzuzeigen. Das zweite Icon exportiert die Tabelle wie angezeigt als CSV-Datei. Mit dem dritten Icon (Zahnrad) kannst du Spalten in der Tabelle ein- oder ausblenden.

Klicke auf die Spaltenüberschrift, um die Tabelle aufsteigend (&and;) oder absteigend (&or;) nach dieser Spalte zu sortieren. Du kannst jede Spalte durch Ziehen ihrer Überschrift neu anordnen. Ziehe die Trennlinie zwischen zwei Spalten, um die Breite der linken Spalte anzupassen, oder doppelklicke, um sie optimal anzupassen. Du kannst eine Spalte über das Kontextmenü (Rechtsklick auf die Spaltenüberschrift) umbenennen oder ausblenden. Das Hinzufügen, Entfernen oder Zurücksetzen der Spalten auf ihr ursprüngliches Layout erfolgt über das Icon „Spalten anzeigen oder ausblenden" (Zahnrad-Symbol oben rechts). Ein Klick auf das Zahnrad-Icon zeigt alle verfügbaren Spalten.

## Tastenkürzel

Die Seitenleiste enthält die meisten Menüpunkte aus dem `Ansicht`-Menü, was sie zu einer bequemen Möglichkeit macht, Befehle auszuführen. Du kannst die Seitenleiste über den ersten Menüpunkt des Ansicht-Menüs „Optionen" ein- oder ausblenden.

Es gibt auch viele Tastenkürzel. Zum Beispiel schaltet Strg+K (Windows) oder Cmd+K (Mac) die Seitenleiste um. Eine [vollständige Übersicht](shortcuts.md) aller Kürzel ist verfügbar.
