---
title: Übersetzungsteam beitreten
description: Wie man den Übersetzungsteams von Portfolio Performance beitritt, neue Sprachen beiträgt und bestehende Übersetzungen verbessert.
changes:
  - date: 2025-05-18
    author: Portfolio Performance Team
    description:
      - Erstellt initialen Leitfaden für das Beitreten von Übersetzungsteams
      - Anweisungen für Übersetzer und Mitwirkende hinzugefügt
---
grep -nE "\b(Sie|Ihnen|Ihr|Ihre|Ihrem|Ihren|Ihrer)\b" docs/de/getting-started/installation.md
# Übersetzungsteams beitreten

Portfolio Performance wird derzeit in mehrere Sprachen übersetzt. Um die Zugänglichkeit zu erweitern und die Qualität der Übersetzungen zu verbessern, laden wir Mitwirkende herzlich ein, unseren Übersetzungsteams beizutreten.

---

## Warum am Übersetzungsprojekt teilnehmen?

Genaue und natürliche Übersetzungen machen Portfolio Performance für Sprecher vieler Sprachen weltweit einfacher und angenehmer zu nutzen. Deine Hilfe stellt sicher, dass die App native wirkt.

---

## Wie man eine neue Sprache beiträgt oder bei Übersetzungen hilft

1. **Registrierung beim POEditor-Projekt**  
   Um beizutragen, registrierst du dich bitte hier:  
   [Join the POEditor Project](https://poeditor.com/join/project?hash=4lYKLpEWOY)  
   Diese Plattform ist der Ort, an dem alle Übersetzungsarbeiten stattfinden und verwaltet werden.

2. **Ticket für neue Sprachen eröffnen**  
   Wenn du planst, eine völlig neue Sprache hinzuzufügen und Test-Builds oder weitere Unterstützung benötigst, bitte eröffnest du ein Ticket im Issue-Tracker. Dies hilft uns, notwendige Ressourcen zu koordinieren und bereitzustellen.

3. **Übersetzungs-Workflow**  
   Vor einem neuen Release lädt das Entwicklungsteam alle aktualisierten Übersetzungen von POEditor herunter und integriert sie in die Portfolio Performance Codebasis. Dies stellt sicher, dass deine Übersetzungen im nächsten App-Update enthalten sind.

---

## Wichtige Hinweise für Übersetzer

- **Übersetze du in deine Muttersprache, wenn möglich**  
  Um die höchste Qualität sicherzustellen, empfehlen wir dringend, dass Übersetzungen von Muttersprachlern oder Personen durchgeführt werden, die ausreichend fließend sind, um genaue, natürliche Formulierungen zu liefern.

- **🇬🇧 Englisch ist die Referenzsprache**  
  Alle Übersetzungen basieren auf englischen Quelltexten. Es ist wichtig, den englischen Kontext und die Bedeutung klar zu verstehen, bevor man übersetzt.

---

## Wenn du zum Code beitragen möchtest

Wenn du neue Funktionen oder Labels hinzufügst, die Übersetzungen erfordern, bitte folgst du diesen Richtlinien:

- Verwendest du **Source → Externalize Strings** in Portfolio Performance, um neue Strings zu extrahieren, die übersetzt werden müssen. Dies stellt sicher, dass neuer Text korrekt in die Ressourcendateien aufgenommen wird.

- Bearbeitest und formatierst du Ressourcendateien mit dem **ResourceBundle Editor**. Der Update-Prozess von POEditor hängt vom Format ab, das von diesem Editor erzeugt wird, daher ist korrekte Formatierung entscheidend.

- Für neue Labels oder Strings übersetzt du diese in alle vorhandenen Sprachen. du kannst maschinelle Übersetzungstools wie **DeepL** verwenden, um erste Entwürfe zu beschleunigen, aber diese sollten von Muttersprachlern überprüft werden.

---

## Nützliche Links

- [Join the Translation Project on POEditor](https://poeditor.com/join/project?hash=4lYKLpEWOY)
- [Portfolio Performance GitHub Issues](https://github.com/portfolio-performance/portfolio/issues) — für das Eröffnen von Tickets oder Koordination

---

Vielen Dank, dass du hilfst, Portfolio Performance für Menschen auf der ganzen Welt zugänglich und benutzerfreundlich zu machen!

_dein Portfolio Performance Team_
