---
title: Neue Portfoliodatei anlegen
---
# Neue Portfoliodatei anlegen

Mit einem Assistenten erstellst du schnell eine Datei in *Portfolio Performance*. Der Assistent führt dich durch die Einrichtung in fünf Schritten, von denen nur die ersten beiden Pflicht sind. Starte über das Menü `Datei > Neu > Datei`, um eine neue Portfoliodatei anzulegen.

- **Schritt 1**

    Zunächst wählst du die Standardwährung für das Portfolio (siehe Abbildung 1). Die Währung einzelner Wertpapiere kannst du jederzeit ändern. *Portfolio Performance* unterstützt nahezu jede denkbare Währung: von AED (Dirham der Vereinigten Arabischen Emirate) bis ZWL (Simbabwe-Dollar).

    Abbildung: Standardwährung für das Portfolio auswählen.{class=pp-figure}

    ![Schritt 1](../images/mnu-file-new-file-create-portfolio-wizard-step-1.png)

- **Schritt 2**

    Dein Portfolio muss mindestens ein [Depot](../reference/view/accounts/index.md) und ein zugehöriges Referenzkonto (Einlagekonto) enthalten.

    Abbildung: Depot- und Referenzkonten zum Portfolio hinzufügen.{class=pp-figure}

    ![Schritt 2](../images/mnu-file-new-file-create-portfolio-wizard-step-2.png)

    Sobald mindestens ein Depot mit Referenzkonto angelegt ist, wird der Button `Fertigstellen` aktiv. Mach dir keine Gedanken über die weiteren Schritte, wenn du nicht verstehst, worum es dabei geht.

    !!! note "Hinweis"
        Wenn du bereits ein Portfolio hast, unterstützt *Portfolio Performance* den Import von CSV-Dateien, um Wertpapiere, Kauf- und Verkaufbuchungen sowie Zahlungen schnell hinzuzufügen. Siehe [dieses Tutorial](https://forum.portfolio-performance.info/t/import-csv-file/17123) für den Import eines Portfolios und von Dividenden.

- **Schritt 3**

    Manchmal brauchst du mehr als ein Einlagekonto. Diese zusätzlichen Konten (zum Beispiel in anderen Währungen) kannst du deinem Portfolio hier hinzufügen.

    Abbildung: Zusätzliche Konten zum Portfolio hinzufügen.{class=pp-figure}

    ![Schritt 3](../images/mnu-file-new-file-create-portfolio-wizard-step-3.png)

- **Schritt 4**

    Im Rahmen des Assistenten kannst du auch die Wertpapiere hinzufügen, die du in diesem Portfolio beobachten möchtest. Diese Wertpapiere stammen aus deutschen Index-Trackern wie DAX (Deutscher Aktienindex), tecDax, SDAX und MDAX. Du kannst auch den Index selbst oder andere Indizes (zum Beispiel NASDAQ) über `Indizes` hinzufügen. Natürlich kannst du Wertpapiere auch später ergänzen – dann ist deine Auswahl deutlich größer.

    Abbildung: Wertpapiere zum Portfolio hinzufügen.{class=pp-figure}

    ![Schritt 4](../images/mnu-file-new-file-create-portfolio-wizard-step-4.png)

- **Schritt 5**

    Taxonomien wie Assetklassen und Regionen dienen der Klassifizierung deiner Wertpapiere. Diese Einteilung kannst du später in der Performance-Analyse nutzen (zum Beispiel: zeige mir die Wertentwicklung aller Wertpapiere aus Region xxx).

    Abbildung: Taxonomien zum Portfolio hinzufügen.{class=pp-figure}

    ![Schritt 5](../images/mnu-file-new-file-create-portfolio-wizard-step-5.png)

- **Fertigstellen**

    Nach Abschluss des Assistenten wird eine Datei `unnamed.xml` erstellt. Alle Daten deines Portfolios werden in dieser XML-Datei (eXtensible Markup Language) gespeichert. Mehr zu den [verfügbaren Dateiformaten](../reference/file/save.md) findest du hier. Selbstverständlich solltest du die Datei unter einem anderen Namen und an einem anderen Ort speichern.

## Aufsetzpunkt festlegen

Es kommt auf deine Zielsetzung an, wie weit du die zurückliegenden Transaktionen in *Portfolio Performance* erfassen möchtest.

Um die Performance des Portfolios von der ersten Einlage bis heute zu bestimmen, musst du alle Bewegungen auf dem Depot und Referenzkonto seit der Einrichtung nachvollziehen. Das ist einmalig ein bisschen Arbeit, schafft aber die volle Transparenz (**Variante A**). Alternativ kannst du mit den Beständen aus einem Depot-Auszug (Quartals- oder Jahresauszug) beginnen, dann kannst du aber nur bis zu diesem Stichtag zurückschauen (**Variante B**).

### Variante A: Lückenlose Buchung aller zurückliegenden Transaktionen für Depot und Referenzkonto

Möchtest du die Performance der Bestände und Einlagen auf Depot und Referenzkonto rückwirkend nachvollziehen, musst du bei null starten. Du buchst rückwirkend:

* alle Käufe und Verkäufe für das Depot inkl. Gebühren und Steuern
* alle Einlagen, Entnahmen, Zinsen und Steuern für das Referenzkonto

Das kann je nach Alter des Portfolios und Menge der Transaktionen etwas Mühe machen.

Auf den ersten Blick kann es dir überflüssig erscheinen, die Buchungen auf dem Referenzkonto auch noch zu erfassen, und nicht nur die Bewegungen im Depot. Das ist aber grundsätzlich sinnvoll:

* Dividenden werden auf das Referenzkonto ausgezahlt.
* Laufende Depotgebühren werden vom Referenzkonto abgebucht.
* Eine möglicherweise anfallende [Vorabpauschale](../how-to/recording-vorabpauschale.md) als jährlicher Steuerabschlag wird vom Referenzkonto abgebucht.
* Zuletzt ist auch das Guthaben auf dem Referenzkonto relevant für die gesamte Wertentwicklung deines Vermögens.

### Variante B: Anlage der Bestände zu einem Stichtag, danach lückenlose Buchung

Basis sind die Kontoauszüge von Depot und Referenzkonto zu einem Stichtag. Du betrachtest die Bestände der Wertpapiere im Depot und das Guthaben auf dem Referenzkonto zum gewählten Stichtag als „vom Himmel gefallen“. Dazu buchst du:

* die Bestände zum Stichtag als Einlieferung in das Depot
* den Stand des Referenzkontos zum Stichtag als Einlage

Damit hast du einen sauberen Aufsetzpunkt für die Buchung der Transaktionen nach dem Stichtag. Du buchst jetzt noch vom Stichtag bis heute:

* alle Käufe und Verkäufe für das Depot inkl. Gebühren und Steuern
* alle Einlagen, Entnahmen, Zinsen und Steuern für das Referenzkonto
