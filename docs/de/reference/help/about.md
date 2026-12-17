---
title: Hilfe > Über Portfolio Performance
---

# Über Portfolio Performance

Detaillierte Informationen zum Programm **Portfolio Performance** sind unter dem Menü verfügbar:  
`Hilfe > Über Portfolio Performance`.

---

## Übersicht des "Über"-Panels

Abbildung: Panel "Über Portfolio Performance" {class="pp-figure"}

![Panel "Über Portfolio Performance"](./images/about.png)

---

### oberer Bereich

- **Version:** 0.76.2 (Mai 2025)
- **Plattform:** Windows (win32, x86*64), Linux oder macOS  
  siehe [Installation](../../getting-started/installation.md) für Details.
- **Java-Version:** Version der Java Runtime Environment (JRE) oder des Java Development Kit (JDK), die verwendet wird  
  Portfolio Performance wird in **Java** entwickelt. Es wird empfohlen, die neueste **Long-Term Support (LTS)** OpenJDK-Version zu verwenden, verfügbar von [Azul Zulu](https://www.azul.com/downloads/?package=jdk#zulu).
- Das Projekt wurde 2012 von **Andreas Buchen** gestartet.

---

### unterer Bereich

- **Software**, die vom Programm verwendet wird
- **Code-Mitwirkende**
- **[Übersetzer](./join-translation-teams.md)**
- Dokumentations-**Autoren**
- **[Installationsdetails](../../getting-started/installation.md)**  
  Detaillierte Informationen über die Umgebung, in der Portfolio Performance läuft (Betriebssystem, Java- und Eclipse-Komponenten, Logdateipfade usw.)

---

## Wichtige Softwarekomponenten & Bibliotheken

Portfolio Performance nutzt eine robuste Reihe von Open-Source-Bibliotheken und Frameworks, um seine Funktionen bereitzustellen, plattformübergreifende Kompatibilität sicherzustellen und eine native Benutzererfahrung zu bieten:

- **[Eclipse Foundation](https://www.eclipse.org/)**  
  Die zentrale Entwicklungsplattform für Portfolio Performance. Eclipse bietet die **Integrated Development Environment (IDE)** und den **Standard Widget Toolkit (SWT)**, ein GUI-Toolkit, das verwendet wird, um plattformübergreifend nativ aussehende grafische Oberflächen zu erstellen. SWT ermöglicht das Rendern von Komponenten, die auf Windows, Linux und macOS konsistent wirken, indem die zugrunde liegenden OS-Widgets verwendet werden.

- **[Apache Software Foundation](https://apache.org/)**  
  Bietet mehrere grundlegende Bibliotheken. Zum Beispiel:

  - PDF-Parsing und Metadatenextraktion (ermöglicht Portfolio Performance die Verarbeitung von PDFs für Berichte oder Dokumentenverarbeitung).
  - HTTP-Client-Bibliotheken, die die Netzwerkkommunikation verwalten, einschließlich Anfragen an Online-Kursdatenanbieter und Portfolio-Report-Dienste.

- **[SWT Chart Project](https://github.com/eclipse/swtchart/wiki)**  
  Erweiterter SWT mit umfangreichen Diagrammfunktionen. Portfolio Performance verwendet es, um Liniendiagramme, Kreisdiagramme und andere visuelle Darstellungen finanzieller Daten zu rendern, was interaktive und hochwertige Grafiken gewährleistet.

- **[Tree Map Library](https://github.com/smurf667/treemaplib)**  
  Implementiert Treemap-Visualisierungen, eine platzsparende Methode zur Darstellung hierarchischer Daten mit verschachtelten Rechtecken. Wird insbesondere im Taxonomie-Menü verwendet, um die Verteilung und Klassifizierung von Portfolio-Assets zu visualisieren.

- **[jsoup Java HTML Parser](https://jsoup.org/)**  
  Eine leistungsstarke, benutzerfreundliche HTML- und XML-Parser-Bibliothek. Portfolio Performance verwendet jsoup, um historische Kursdaten und andere relevante Informationen von Finanz-Websites zu extrahieren, indem reale Webseiten geparst werden, auch wenn sie schlecht formatiert sind.

- **[JSON.simple](https://github.com/fangyidong/json-simple)**  
  Ein leichtgewichtiger Java-Toolkit zum Kodieren und Dekodieren von JSON-Text. Essentiell für die Verarbeitung von Daten-Downloads aus JSON-APIs, wie das Abrufen historischer Kursfeeds und anderer Online-Datenquellen.

- **[Protocol Buffers (Protobuf)](https://github.com/protocolbuffers/protobuf)**  
  Googles effizienter, sprach- und plattformneutraler Serialisierungsmechanismus. Portfolio Performance verwendet Protobuf, um die XML-basierten Datenstrukturen des Portfolios in optimierte Java-Objekte für schnelleren Zugriff und Manipulation zu konvertieren.

- **[Guava](https://github.com/google/guava)**  
  Googles Erweiterung der Java-Kernbibliotheken. Guava bietet immutable Collections, Caching-Utilities, erweiterte Concurrency-Bibliotheken und andere Utilities, die die Codebasis robuster und entwicklerfreundlicher machen.

- **[JsonPath](https://github.com/json-path/JsonPath)**  
  Eine Abfragesprache für JSON, inspiriert von XPath für XML. Portfolio Performance verwendet JsonPath, um spezifische Informationen effizient aus großen JSON-Dokumenten zu extrahieren.

- **[D3.js](https://d3js.org/)**  
  Obwohl primär eine JavaScript-Bibliothek zur Erstellung dynamischer, interaktiver Datenvisualisierungen im Web, wird D3.js innerhalb der Berichts-Komponenten von Portfolio Performance (z. B. Portfolio Report) verwendet, um reichhaltige, webbasierte Diagramme und Grafiken zu generieren, die in die App eingebettet sind.

- **[XStream](https://github.com/x-stream/xstream)**  
  Serialisiert und deserialisiert Java-Objekte in XML- und JSON-Formate. Diese Bibliothek hilft Portfolio Performance, komplexe Portfolio-Datenstrukturen nahtlos zu speichern und zu laden.

- **[OpenJDK](https://openjdk.org/)**  
  Das Open-Source Java Development Kit, das erforderlich ist, um Portfolio Performance auszuführen. Die empfohlenen Builds stammen von [Azul Zulu](https://www.azul.com/downloads/?package=jdk#zulu), was Stabilität und langfristige Unterstützung über Plattformen hinweg gewährleistet.

---

## Mitwirkende

Portfolio Performance wird von einer großen, weltweiten Community von Mitwirkenden entwickelt und gepflegt. Hunderte von Entwicklern aus der ganzen Welt verbessern die Software kontinuierlich.  
Eine vollständige Übersicht der Mitwirkenden und ihrer Aktivitäten seit 2012 ist auf dem [GitHub-Mitwirkenden-Graph](https://github.com/portfolio-performance/portfolio/graphs/contributors) verfügbar.

Abbildung: Mitwirkende {class="pp-figure"}

![Mitwirkende](./images/commits-over-time.png)

---

## Übersetzungen

Portfolio Performance ist in viele Sprachen verfügbar, darunter:  
Spanisch, Niederländisch, Portugiesisch, Brasilianisches Portugiesisch, Französisch, Italienisch, Tschechisch, Russisch, Slowakisch, Polnisch, Vereinfachtes Chinesisch, Traditionelles Chinesisch, Dänisch, Türkisch, Vietnamesisch, Katalanisch, Finnisch und Deutsch.


du kannst zum Übersetzungsprojekt beitragen oder beitreten über [Join the POEditor Project](https://poeditor.com/join/project?hash=4lYKLpEWOY).

---

## Dokumentations-Autoren

Die primären Quellen der Dokumentation sind:

- **Forum:** [Deutsch](https://forum.portfolio-performance.info/c/deutsch/10) | [Englisch](https://forum.portfolio-performance.info/c/english/16)
- **Handbuch:** [Deutsch](https://help.portfolio-performance.info/de/) | [Englisch](https://help.portfolio-performance.info/en/)

---

## Installationsdetails

Der **[Installationsdetails](../../getting-started/installation.md)**-Tab bietet einen umfassenden Bericht über die Umgebung, in der Portfolio Performance läuft, einschließlich:  
Betriebssystemdetails, Java- und Eclipse-Komponenten-Versionen, Konfigurationspfade und Speicherorte von Logdateien.

---
