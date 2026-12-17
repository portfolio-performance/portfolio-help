---
title: Installation
---

Portfolio Performance ist für macOS, Windows und Linux verfügbar. Du kannst die Anwendung auf verschiedene Arten herunterladen, wie unten beschrieben. Der einfachste Weg, die neueste Version zu erhalten, sind in der Regel die Installationsdateien, die auf der [Homepage](https://www.portfolio-performance.info/) verlinkt sind. Dort findest du auch einen Link zu den Versionshinweisen.

## Versionsnummer in Dateinamen

In den Dateinamen der Installationsprogramme und ZIP-Dateien findest du typischerweise eine Versionsnummer im Format `X.X.X`. Die erste Zahl (`X`) steht für die Hauptversion, größere Änderungen oder neue Kernfunktionen können hier zu einer Erhöhung führen. Die zweite Zahl (`XX`) bezeichnet eine Nebenversion, die in der Regel neue Funktionen oder Verbesserungen beinhaltet. Die dritte Zahl (`X`) kennzeichnet eine Patch-Version, die meist Fehlerbehebungen und kleinere Verbesserungen enthält.

## Windows

Es gibt zwei Hauptwege, Portfolio Performance unter Windows zu installieren: über den Installer oder eine ZIP-Datei.

**Windows Installer (setup.exe):**

1.  Lade den Windows Installer (z. B. `PortfolioPerformance-X.X.X-setup.exe`) von der [Homepage](https://www.portfolio-performance.info/) herunter.
2.  Unter Windows 11 siehst du möglicherweise eine Sicherheitswarnung bezüglich der Ausführung einer ausführbaren Datei. Klicke auf "Weitere Informationen" und dann auf "Trotzdem ausführen", um fortzufahren.
3.  DoppelKlicke auf die heruntergeladene `.exe`-Datei, um den Installationsprozess zu starten.
4.  Du kannst den Zielordner während der Installation ändern. Standardmäßig wird im Benutzerverzeichnis installiert (z. B. `C:\Users\<IhrBenutzername>\Portfolio Performance`).
5.  Die Installation benötigt ungefähr 200 MB freien Speicherplatz.

**ZIP-Datei:**

1.  Lade die komprimierte ZIP-Datei von der [Homepage](https://www.portfolio-performance.info/) herunter.
2.  Wählen Sie ein Verzeichnis auf Ihrem Computer oder sogar einen tragbaren USB-Stick (mit mindestens 250 MB freiem Speicherplatz), um den Inhalt der ZIP-Datei zu entpacken.
3.  Nach dem Entpacken kannst du Portfolio Performance ausführen, indem Sie auf die ausführbare Datei im entpackten Ordner doppelklicken. Diese Methode ermöglicht es dir, Portfolio Performance ohne herkömmliche Installation auszuführen und macht es portabel.

**Bezüglich 32-Bit vs. 64-Bit Windows:** Die auf der Homepage verfügbaren Portfolio Performance Installer und ZIP-Dateien sind in der Regel so konzipiert, dass sie sowohl auf 64-Bit-Versionen von Windows funktionieren. **Bitte beachte, dass die Unterstützung und Pflege für 32-Bit-Versionen von Windows eingestellt wurde.** Die Anwendung selbst basiert auf Java, das die zugrunde liegende Systemarchitektur handhabt. Solltest du Probleme haben, stelle sicher, dass du eine kompatible Java-Version installiert hast (normalerweise die neueste empfohlene Version).

## macOS

Du können Portfolio Performance unter macOS entweder manuell über eine DMG-Datei oder über Paketmanager wie Brew oder MacPorts installieren.

**Manuelle Installation (DMG-Datei):**

1.  Besuche die [Homepage](https://www.portfolio-performance.info/) und lade das passende macOS-Paket für Ihren Mac herunter:
    * **macOS - Intel:** Für Macs mit Intel-Prozessoren.
    * **macOS - Silicon (aarch64):** Für Macs mit Apple Silicon Prozessoren (M1, M2 usw.).
2.  Die heruntergeladene Datei ist eine DMG-Datei (Disk Image), typischerweise benannt wie `PortfolioPerformance-0.XX.X-aarch64.dmg` (für Apple Silicon) oder `PortfolioPerformance-0.XX.X-x86_64.dmg` (für Intel). Eine DMG-Datei ist ein Standard-macOS-Format zur Verteilung von Software.
3.  Doppelklicke auf die DMG-Datei, um sie zu mounten. Ein virtuelles Laufwerk mit der Portfolio Performance Anwendung erscheint im Finder.
4.  Ziehe das **PortfolioPerformance** Symbol vom gemounteten Laufwerk in den **Programme** Ordner. Dadurch wird die Anwendung auf dein System kopiert.
5.  Nach dem Kopieren kannst du das virtuelle Laufwerk auswerfen, indem du auf das Auswurfsymbol in der Finder-Seitenleiste klickst, oder mit der rechten Maustaste darauf klicken und "Auswerfen" wählen. Du kannst auch die heruntergeladene DMG-Datei löschen, um Speicherplatz zu sparen.

**Installation mit Paketmanagern:**

Wenn du einen Paketmanager wie Brew oder MacPorts auf deinem Mac installiert hast, kannst du ihn verwenden, um Portfolio Performance einfach zu installieren:

* **Brew:** Öffne das Terminal und führe den Befehl aus:
    ```bash
    brew install --cask portfolioperformance
    ```
* **MacPorts:** Öffne das Terminal und führe den Befehl aus:
    ```bash
    sudo port install portfolio-performance
    ```
    Möglicherweise wirst du nach Ihrem Administratorpasswort gefragt.

Diese Paketmanager übernehmen den Download und die Installation von Portfolio Performance sowie aller notwendigen Abhängigkeiten.

## Linux

Die empfohlene Methode zur Installation von Portfolio Performance unter Linux ist über Flatpak von [Flathub](https://flathub.org/apps/info.portfolio_performance.PortfolioPerformance).

**Installation via Flatpak (Empfohlen):**

1.  Stelle sicher, dass Flatpak auf deinem Linux-System installiert ist. Wenn nicht, findest du Installationsanweisungen für deine Distribution auf der [Flatpak-Website](https://flatpak.org/setup/).
2.  Öffne ein Terminal und führe den folgenden Befehl aus, um Portfolio Performance von Flathub zu installieren:
    ```bash
    flatpak install flathub info.portfolio_performance.PortfolioPerformance
    ```
    Folge den Anweisungen, um die Installation abzuschließen.

**Manuelle Installation:**

1.  Portfolio Performance benötigt (Stand März 2024) Java 21. Überprüfe, ob es bereits auf deinem System installiert ist. Für Debian-basierte Systeme wie Ubuntu kannst du es mit folgendem Befehl installieren:
    ```bash
    sudo apt update
    sudo apt install openjdk-21-jre
    ```
    Verwende für andere Distributionen den entsprechenden Paketmanager (z. B. `yum` für Fedora/CentOS, `pacman` für Arch Linux).
2.  Gehe zur [Portfolio Performance Download-Seite](https://www.portfolio-performance.info) und lade das GZIP-Archiv für deine Systemarchitektur herunter (entweder `x86_64` für 64-Bit oder `aarch64` für ARM64).
3.  Entpacke das heruntergeladene GZIP-Archiv an einem geeigneten Speicherort, z. B. `/opt`. Das Archiv enthält den Ordner `portfolio`, Portfolio Performance liegt danach also in `/opt/portfolio`. Du kannst dies über das Terminal tun:
    ```bash
    sudo tar -xzf PortfolioPerformance-*.tar.gz -C /opt/
    ```
    (Ersetze `PortfolioPerformance-*.tar.gz` durch den tatsächlichen Dateinamen).
4.  Um Portfolio Performance auszuführen, navigiere im Terminal zum entpackten Verzeichnis und führe die Hauptanwendungsdatei aus (normalerweise ein Shell-Skript namens `PortfolioPerformance` oder ähnlich). Um Portfolio Performance über das Anwendungsmenü zu starten, lege einen Desktop-Eintrag an, wie unten beschrieben.

**Desktop-Eintrag anlegen (manuelle Installation):**

Durch das Entpacken des Archivs erscheint Portfolio Performance noch nicht im Anwendungsmenü deines Desktops. Dafür legst du einen Desktop-Eintrag an:

1.  Lege die Datei `~/.local/share/applications/info.portfolio_performance.PortfolioPerformance.desktop` mit folgendem Inhalt an. Wenn du das Archiv an einem anderen Ort entpackt hast, passe die Pfade bei `Exec` und `Icon` an.
    ```ini
    [Desktop Entry]
    Type=Application
    Name=Portfolio Performance
    Comment=Calculate the overall performance of an investment portfolio
    Exec=/opt/portfolio/PortfolioPerformance %f
    Icon=/opt/portfolio/icon.xpm
    Terminal=false
    Categories=Office;Finance;
    StartupWMClass=Portfolio Performance
    ```
2.  Melde dich ab und wieder an. Portfolio Performance erscheint nun im Anwendungsmenü.

!!! note "Symbol in der Taskleiste"
    Die Zeile `StartupWMClass=Portfolio Performance` teilt dem Desktop mit, welches Fenster zum Desktop-Eintrag gehört. Ohne sie zeigen manche Desktops wie Cinnamon (Linux Mint) in der Taskleiste kein oder ein allgemeines Symbol.

## GitHub

Die Installationsdateien für Portfolio Performance sind auch im [GitHub-Repository des Autors](https://github.com/portfolio-performance/portfolio/releases) verfügbar. Dies kann nützlich sein, wenn du eine bestimmte ältere Version der Anwendung herunterladen musst. Klicke einfach auf die gewünschte Versionsnummer auf der linken Seite, um zu den Download-Links zu gelangen.

Wenn du daran interessiert sind, zur Entwicklung von Portfolio Performance beizutragen, findest du Anweisungen zum Bearbeiten und Kompilieren des Quellcodes in den [Contributing rules](https://github.com/portfolio-performance/portfolio/blob/master/CONTRIBUTING.md#project-setup).

## Workspace Verzeichnis

Das *Workspace*-Verzeichnis speichert temporäre Informationen wie die aktuelle Fenstergröße, die zuletzt geöffneten Dateien und Verzeichnisse und andere Laufzeitinformationen.

Das Workspace-Verzeichnis liegt:

* unter macOS: **~/Library/Application Support/name.abuchen.portfolio.product/workspace**
* unter Windows: **%LOCALAPPDATA%\PortfolioPerformance\workspace** wobei `%LOCALAPPDATA%` üblicherweise nach **C:\Users\\{Benutzername}\AppData\Local** zeigt
* unter Linux: **~/.PortfolioPerformance/workspace**

!!! note "macOS"
    Das "Library"-Verzeichnis ist ein verstecktes Verzeichnis. Am einfachsten ist es im Finder über das Menü *Gehe zu* -> *Gehe zum Ordner...* den Ordner `~/Library/` (ohne Anführungszeichen) zu öffnen.

!!! note "Windows"
    Das "LOCALAPPDATA"-Verzeichnis ist ein verstecktes Verzeichnis. Am einfachsten ist es, die Tastenkombination \[Windows] + \[R] zu drücken und im "Ausführen"-Fenster `%localappdata%` (ohne Anführungszeichen) einzugeben.