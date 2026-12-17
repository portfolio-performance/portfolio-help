---
title: Anfrage für einen neuen PDF-Importer
description: Schritt-für-Schritt-Anleitung, wie du einen neuen PDF-Importer für Portfolio Performance anfragen kannst, einschließlich wie du Beispiel-PDF-Transaktionsdokumente sammelst, anonymisierst und einreichst.
changes:
    - date: 2025-05-18
      author: Nirus2000
      description:
        - YAML-Quelle hinzufügen
        - Schließt #129
        - Anweisungen aktualisieren
---

## Anfrage für einen neuen PDF-Importer

Wenn Portfolio Performance keinen PDF-Importer für deine Bank oder deinen Broker hat, oder für die spezifische Art der Transaktion, die du brauchst, kannst du die Entwicklung dieses Importers anfragen. Da die Entwickler von Portfolio Performance keinen Zugang zu jeder Bank oder jedem Broker haben, musst du als Nutzer einige Beispiel-PDF-Dokumente mit **echten**, aber **anonymisierten** Beispielen von Transaktionen mit dieser bestimmten Bank oder diesem Broker bereitstellen.

Der folgende Text beschreibt alle notwendigen Schritte. Du kannst auch das [begleitende Video](#video-anleitung) unten ansehen.

---

## Schritt-für-Schritt-Anleitung

### 1. Ein PDF-Dokument sammeln

Sammle ein **PDF-Dokument** jeder Transaktion, die du in dein Portfolio Performance Portfolio importieren möchtest. Idealerweise solltest du ein Beispiel für eine **Kauf**-, **Verkauf**-, und **Dividenden**-Transaktion bereitstellen.

!!! Fehler
    Verwende keine PDFs, die aus einem Browser in PDF konvertiert oder selbst gescannt wurden — nur die **Originaldokumente** von der Bank oder dem Broker sind geeignet.

---

### 2. Diese PDFs in Text umwandeln

Verwende den Parser von PP, zu finden unter:

`Datei > Import > Debug: Text aus PDF extrahieren`

Abbildung: Menü Datei > Import {class="pp-figure"}

![Menü Datei Import](./images/mnuFile-import-debug.png)

Du kannst [dieses Beispiel-PDF-Dokument (fiktiv)](../assets/SelfwealthBuy01.pdf) zum Testen verwenden. Der extrahierte Text erscheint im Textfeld unter den Anweisungen:

Abbildung: Extrahierter Text aus Test-PDF {class="pp-figure"}

![Extrahierter Text](./images/pdf-import-extract-text.png)

---

### 3. Persönliche Informationen anonymisieren

Ersetze (anonymisiere) persönliche Informationen im extrahierten Text, wie zum Beispiel:

- deinen Namen
- deine Adresse
- deine Kontonummer

Du kannst dies tun, indem du auf ein Wort doppelklickst (z. B. deinen Namen). Der Text wird ausgewählt und durch zufällige Zeichen ersetzt.

!!! Warnung
    Persönliche Informationen können an mehreren Stellen im Dokument vorkommen.

Lasse **alle anderen Informationen unverändert**, insbesondere:

- Beträge
- Daten
- Wertpapierbezeichnungen

**Wichtig:** Die folgenden Zeichen können nicht automatisch anonymisiert werden und müssen unverändert bleiben:

- Währungen (z. B. `EUR`)
- ISIN
- Text mit: Bindestrich (`-`), Punkt (`.`), Komma (`,`), Doppelpunkt (`:`), Apostroph (`'`), Schrägstrich (`/`)

!!! Gefahr
    Lösche oder füge **nicht** manuell etwas hinzu.

---

### 4. Den anonymisierten Text kopieren oder speichern

Kopiere den anonymisierten Text in die Zwischenablage oder speichere ihn in einer Textdatei — du brauchst dies später bei der Einreichung deiner Anfrage.

---

## 5. Deine Anfrage einreichen

### 5a. Im Forum

Wenn es noch keinen Importer für deine Bedürfnisse gibt:

- Erstelle einen neuen Thread im [Portfolio Performance Forum](https://forum.portfolio-performance.info/c/english/16) mit dem Namen:

  ```
  PDF Import von [deine Bank oder Broker]
  ```

- Wenn ein bestehender Thread bereits deine Bank betrifft, poste stattdessen eine Antwort. Beispiel: [PDF Import von SelfWealth](https://forum.portfolio-performance.info/t/pdf-import-from-selfwealth/17399)

- Füge den anonymisierten extrahierten Text für jeden Transaktionstyp (Kauf/Verkauf/Dividende) separat hinzu.

Umschließe den Text mit **dreifachen Anführungszeichen**, damit er korrekt als Code formatiert wird:

<pre>
```
Dein extrahierter PDF-Debug ...
```
</pre>

!!! Hinweis
    Wird automatisch beim Extrahieren eingefügt

!!! Tipp
    Wenn deine Transaktion in einer Fremdsprache ist, gib eine Übersetzung oder kurze Erklärung der verwendeten Begriffe.

---

### 5b. Auf GitHub

Du kannst PDF-Debug-Ausgaben auch direkt über GitHub melden:

- Gehe zum [GitHub-Issue-Formular](https://github.com/portfolio-performance/portfolio/issues/new?template=pdf_report.yml)
- Fülle das Formular **vollständig** aus und füge den anonymisierten extrahierten Text bei.

---

## 6. Auf eine Antwort warten

Ein Entwickler wird auf deine Anfrage reagieren. Sobald der Importer fertig ist, wird er in einem der kommenden Portfolio Performance Updates enthalten sein.

---

## Video-Anleitung

<video width="100%" controls>
  <source src="../../assets/videos/request-importer/PP-request-importer.mp4" type="video/mp4">
</video>
