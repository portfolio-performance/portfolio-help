---
title: Klassifizierung bearbeiten
---

Beim Erstellen eines neuen Depots werden anfangs keine Klassifizierungen in der Seitenleiste angezeigt (siehe Abbildung 1, oben links). Theoretisch gibt es keine Einschränkung für die Anzahl der Klassifizierungen, die hinzugefügt werden können. In den meisten Fällen sollten zwei oder drei Klassifizierungen ausreichen. Diese Klassifizierungen werden nicht nur in der Seitenleiste, sondern auch im Menü `Ansicht` aufgelistet.

Abbildung: Klassifizierungen hinzufügen. {class=pp-figure}

![](images/taxonomies-new.svg)

## Eine neue Klassifizierung hinzufügen

Klicke auf den grünen Plus-Button <span style="color:green">:octicons-plus-circle-16:</span> oder verwende das Menü `Datei > Neu > Klassifizierung`, um eine neue Klassifizierung zu deinem Depot hinzuzufügen. Du kannst dann eine der [vordefinierten Vorlagen](index.md) nutzen oder eine neue Klassifizierung erstellen (siehe Abbildung 1), die auf einer der bestehenden Vorlagen basieren kann. Wähle `Leere Klassifizierung`, wenn du bei null beginnen und alle Kategorien und Unterkategorien selbst definieren möchtest. Gib der neuen Klassifizierung einen aussagekräftigen Namen. Zwei Klassifizierungen können denselben Namen haben, was natürlich nicht ideal ist. Klicke auf „OK", um die Klassifizierung in der Seitenleiste hinzuzufügen.


## Eine Klassifizierung bearbeiten

Wenn du eine Klassifizierung aus der Seitenleistenliste auswählst, wird ihre Struktur im Hauptbereich angezeigt (siehe Abbildung 2). Dieser Hauptbereich enthält zwei ausklappbare Listen: eine für die zugewiesenen Anlagen, die typischerweise, aber nicht immer, denselben Namen wie die Klassifizierung hat (z. B. „meineKlassifizierung"), und eine weitere für die nicht zugewiesenen Anlagen, die als `Ohne Klassifizierung` bezeichnet wird. Die erste Liste enthält die Kategorien und Unterkategorien mit ihren zugewiesenen Anlagen und könnte anfangs leer sein. Die zweite Liste enthält eine alphabetisch sortierte Liste von Wertpapieren und Depots, die noch keiner Klassifizierungskategorie zugewiesen wurden.

Abbildung: Hauptbereich einer Klassifizierung. {class=pp-figure}

![](images/taxonomies-edit-classification.png)

In Abbildung 2 sind beide Listen aufgeklappt. Die Liste `meineKlassifizierung` enthält zwei Kategorien `Base Währung` und `Fremdwährungen` mit entsprechenden zugewiesenen Wertpapieren. Die Liste `Ohne Klassifizierung` enthält alle nicht zugewiesenen Wertpapiere. Beachte, dass du **ein Wertpapier mehreren Kategorien zuweisen kannst**. Das Gewicht sollte jedoch insgesamt 100 % ergeben.

Abbildung: Kontextmenü. {class=align-right style="width:20%"}

![](images/taxonomies-edit-context-menu.png)

Wenn du eine leere Klassifizierung ausgewählt hast, musst du zuerst Kategorien und Unterkategorien hinzufügen, bevor du Wertpapiere zuweisen kannst. Verwende das Kontextmenü `Neue Klassifizierung hinzufügen`, um eine neue Klassifizierung zu erstellen (siehe Abbildung 3). Wenn du eine Unterkategorie auswählst, wird die neue Klassifizierung innerhalb dieser erstellt. Die Kategorien können durch einfaches Drag-and-Drop an eine neue Position neu geordnet werden. Um eine ausgewählte Kategorie oder Liste zu löschen, verwende das Kontextmenü.

Ausgewählte Listen können sortiert werden nach: `Typ und Name`, `Typ und aktueller Wert`, `Name` oder `Aktueller Wert`. Wie in Abbildung 2 gezeigt, hat jede Klassifizierungskategorie eine zugewiesene Farbe, die über das Kontextmenü geändert werden kann.


## Wertpapiere hinzufügen

Klassifizierungen werden erstellt, um Anlagen in Kategorien einzuordnen, damit du als Depotmanager ein klares Verständnis der Struktur deines Depots hast. Dafür müssen Wertpapiere den passenden Kategorien und Unterkategorien hinzugefügt oder zugewiesen werden, vergleichbar mit dem Hinzufügen eines Tags zu einem Dokument zur Gruppierung.

Wertpapiere können auf drei Arten einer Kategorie zugewiesen werden:

- **Drag & Drop**: Wähle das Wertpapier aus der Liste „Nicht klassifiziert" und ziehe es in die richtige Kategorie oder Unterkategorie innerhalb deiner Klassifizierung oben. Wenn eine Kategorie zugeklappt und somit nicht sichtbar ist, wird sie durch das Ziehen des Wertpapiers über die übergeordnete Kategorie mit einem hellblauen Hintergrund und einer schwarzen Linie darunter hervorgehoben. Nach einer Weile wird sich die Kategorie automatisch aufklappen. Du kannst dann das Wertpapier in die gewünschte Kategorie ablegen oder den Vorgang für eine tiefere Kategorisierung wiederholen. Wenn deine Klassifizierung viele Kategorien und/oder Anlagen enthält, kann es effizienter sein, die gesamte Klassifizierung vorher aufzuklappen.

- **Kontextmenü**: Rechtsklicke auf eine Kategorie innerhalb deiner Klassifizierung und wähle `Zuweisen` aus dem Kontextmenü. Eine Liste verfügbarer Anlagen erscheint, aus der du das passende Wertpapier auswählen kannst, um es dieser Kategorie zuzuweisen.

Abbildung: Klassifizierungs-Panel im Wertpapierdaten-Fenster. {class=align-right style="width:50%"}

![](images/taxonomies-assign-security.png)

- **Wertpapier bearbeiten**: Diese Methode ist nur für Wertpapiere verfügbar und kann nicht für Indizes und Depots verwendet werden. Rechtsklicke auf ein Wertpapier in einer beliebigen Ansicht, in der es erscheint. Das kann die Liste `Ohne Klassifizierung` oder sogar die Ansicht `Alle Wertpapiere` sein. Wähle `Bearbeiten` aus dem Kontextmenü. Im Tab `Klassifizierungen` kannst du das Wertpapier einer oder mehreren Klassifizierungen hinzufügen. Wie in Abbildung 4 gezeigt, wird das Wertpapier Daimler Truck mehreren vordefinierten Klassifizierungen sowie der Kategorie Base Währung unserer neu erstellten MeineKlassifizierung hinzugefügt. Siehe [Referenz > Datei > Neu](../../file/new.md#klassifizierungen) für weitere Informationen.
