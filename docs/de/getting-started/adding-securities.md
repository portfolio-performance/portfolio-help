---
title: Bestände aufbauen
---

Direkt nach dem Abschluss des Schritts *Portfolio erstellen* ist Dein Portfolio noch leer. Du kannst das überprüfen, indem Du in der linken Seitenleiste auf `Wertpapiere > Alle Wertpapiere` navigierst. Diese Liste zeigt alle Wertpapiere an, die Du beobachtest, **nicht** nur die, die Du gekauft hast. Zu diesem Zeitpunkt ist die Liste leer (siehe Abbildung 1).

!!! note

    Ein Wertpapier ist ein Finanzinstrument, das einen Wert hat und zwischen Parteien gehandelt werden kann. Wertpapiere lassen sich grob in folgende Kategorien einteilen: Schuldverschreibungen (z. B. Banknoten, Anleihen und Schuldverschreibungen), Aktien (z. B. Stammaktien), Derivate (z. B. Futures, Optionen und Swaps) [[Quelle Wikipedia]](<https://en.wikipedia.org/wiki/Security_ (finance)>).

Abbildung: Neues Wertpapier anlegen.{class=pp-figure}

![](images/wertpapier-anlegen.gif)

Abbildung: Hauptbildschirm nach dem Erstellen eines neuen Portfolios.{class=pp-figure}

![](images/adding-securties-starting-screen.svg)

Die :octicons-plus-circle-16:{.green} Schaltfläche `Neues Investmentinstrument hinzufügen` (links und rechts; siehe Abbildung 1) ermöglicht es Dir, Wertpapiere zu Deinem Portfolio hinzuzufügen. Wie in Abbildung 1 zu sehen ist, kannst Du neue Instrumente (Aktien, Anleihen, ...), Kryptowährungen und Wechselkurse hinzufügen. Du kannst auch Wertpapiere aus einer CSV-Datei importieren oder ein neues leeres Wertpapier erstellen. Diese letzte Option ermöglicht es Dir, den Assistenten zur Erstellung zu umgehen, und zeigt sofort den Dialog [Stammdaten des Wertpapiers](../reference/file/new.md#stammdaten-des-wertpapiers) an. Du kannst auch das Menü `Datei > Neu` verwenden (siehe Abbildung 1).

**Assistent zur Erstellung neuer Instrumente**

Angenommen, Du möchtest NVIDIA-Aktien erwerben. *Bevor* Du mit dem Kauf fortfährst, musst Du zunächst die entsprechende Aktie zur Liste der Wertpapiere hinzufügen. Dafür wählst Du entweder `Neu > Wertpapier` aus dem Dateimenü oder klickst auf eine der :octicons-plus-circle-16:{.green} Schaltflächen `Neues Instrument...`. Diese Aktion öffnet das folgende Fenster (siehe Abbildung 2).

Abbildung: Suchen und Hinzufügen neuer Wertpapiere zur Liste „Alle Wertpapiere".{class=pp-figure}

![](../reference/file/images/mnu-file-new-instrument.png)

Du kannst (einen Teil) des Wertpapier-Namens in das Suchfeld eingeben, z. B. *NVI*. Mit den Schaltflächen `EUR`, `USD`, `Aktie`, `Kryptowährung`, `Rohstoff` und/oder `Anbieter` kannst Du die Suche auf bestimmte Kategorien beschränken. Nach dem Klick auf die `Suchen`-Schaltfläche wird die obige Liste mit möglichen Zielinstrumenten gefüllt (siehe Abbildung 2). Wie in Abbildung 2 dargestellt, werden historische Kurse von Quellen wie der integrierten Portfolio Performance-Datenquelle oder Yahoo bereitgestellt, die viele Aktienmärkte abdecken. Die nächste Schaltfläche ermöglicht es Dir, die tatsächlichen historischen Kurse zu sehen.

!!! Note
    Die meisten Datenquellen benötigen zusätzliche Informationen, wie Benutzerzugangsdaten. Details zum Herunterladen historischer Kurse von verschiedenen Anbietern, einschließlich [Portfolio Performance (integriert)](../how-to/downloading-historical-prices/portfolioperformance.md), [Yahoo](../how-to/downloading-historical-prices/yahoo-finance.md), [Morningstar](../how-to/downloading-historical-prices/morningstar.md) und vielen anderen, findest Du im Abschnitt [How-to > Historische Kurse herunterladen](../how-to/downloading-historical-prices/index.md).

Nachdem Du das passende Wertpapier (und den Aktienmarkt) ausgewählt hast, klickst Du auf die `Übernehmen`-Schaltfläche, um zum nächsten Schritt zu gelangen. Bestimmte Details, wie Name, Symbol und historische Kurse, werden basierend auf der ausgewählten Datenquelle vorausgefüllt. Du kannst all diese Informationen, einschließlich des Namens, nach Deinen Bedürfnissen ändern. Bitte beachte, dass in Abbildung 3 die Währung für die NVIDIA-Aktie auf EUR gesetzt ist, was möglicherweise nicht auf Deine Situation zutrifft.

Abbildung: Panel zur Eingabe von Informationen zum ausgewählten Wertpapier.{class=pp-figure}

![](images/adding-securities-additional-info.svg)


In einigen Fällen kann es einfacher sein, mit einem leeren Instrument zu starten und die Informationen manuell einzugeben. Obwohl nur der Name erforderlich ist, ist es empfehlenswert, zusätzliche Details wie `Währung`, `Symbol` und `Historische Kurse-Feed` festzulegen.

Weitere Informationen zu all diesen Attributen findest Du im [Referenzhandbuch > Datei > Neu](../reference/file/new.md). Wie Du die richtigen Einstellungen zum Importieren der historischen Kurse Deines Wertpapiers findest, wird im [How-to-Bereich](../how-to/downloading-historical-prices/index.md) beschrieben.
