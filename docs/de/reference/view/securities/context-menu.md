---
title: Wertpapier Kontextmenü
---

Abbildung: Kontextmenü eines ausgewählten Wertpapiers.{class=align-right style="width:30%"}

![](images/mnu-context.png)

Das Kontextmenü eines Wertpapiers enthält mehrere zusätzliche Optionen, die im `Ansicht-Menü` nicht verfügbar sind. Du kannst das Kontextmenü aufrufen, indem du ein Wertpapier oder eine Wertpapieransicht (z. B. Depotkonto) auswählst und einen Rechtsklick ausführen. Es wird ein Pop-up angezeigt, wie in Abbildung 1 dargestellt. Die Menüpunkte Kauf, Verkauf, Dividende, Steuererstattung, Lieferung (Eingang & Ausgang) sind bereits im [Transaktionsmenü](../../transaction/index.md) verfügbar. Andere Punkte wie Ereignisse können in anderen Ansichten aufgerufen werden.

## Anderswo dokumentiert

Mehrere Menüpunkte erscheinen auch in anderen Menüs oder Ansichten und sind bereits in anderen Abschnitten der Dokumentation dokumentiert.
- Kauf, Verkauf, Dividende, Steuererstattung, Lieferung (Eingang), Lieferung (Ausgang) erscheinen und werden im [Transaktionsmenü](../../transaction/index.md) dokumentiert.
- Der Punkt Transfer erscheint unter der leicht anderen Bezeichnung `Wertpapier übertragen ...`, ebenfalls im [Transaktionsmenü](../../transaction/index.md).
- Neuer Plan ... wird in der Seitenleiste Konten > Sparpläne behandelt und ist unter [Referenz > Ansicht > Konten > Sparpläne](../../view/accounts/investment-plans.md) dokumentiert.


## Aktiensplit ...

Ein Aktiensplit ist eine Unternehmensmaßnahme, bei der ein Unternehmen die Anzahl seiner ausstehenden Aktien erhöht oder verringert, während der Gesamtwert des Unternehmens unverändert bleibt. Bei einem **Vorwärtssplit**, z. B. 5-für-1, erhöht sich die Anzahl der Aktien und der Preis pro Aktie sinkt proportional. Bei einem **Rückwärts-Split**, z. B. 1-für-5, verringert sich die Anzahl der Aktien und der Preis pro Aktie steigt proportional. Unabhängig von der Art bleibt der Gesamtwert der Bestände eines Investors gleich.

Zum Beispiel war die Aktie von Amazon Anfang 2022 auf etwa 3.000 USD pro Aktie gestiegen, ein Preis, der für die meisten Investoren zu hoch war (siehe Abbildung 2). Um dies zu adressieren, genehmigte Amazon einen 20-für-1 Aktiensplit, der am 6. Juni 2022 wirksam wurde. Bei diesem Split wurde jede bestehende Aktie des Unternehmens in 20 neue Aktien aufgeteilt, wobei jede neue Aktie ein Zwanzigstel des ursprünglichen Aktienwerts wert war.

Abbildung: Historische Kurse von Amazon.{class=pp-figure}

![](images/split-stock-amazon-unadjusted-PP.png)

Das resultierende Diagramm der historischen Kurse (siehe Abbildung 2) ist unattraktiv und schwer zu interpretieren; beispielsweise ist unklar, um wie viel die Aktie 2023-2024 steigt. Portfolio Performance behandelt Aktiensplits derzeit auf dieselbe Weise wie die meisten Finanzdienstleister, aber dieser Ansatz hat einige Nachteile (siehe die [Forum-Diskussion](https://forum.portfolio-performance.info/t/aktiensplit-buchen/11758)). Im Wesentlichen wird rückwirkend angenommen, dass die Aktien *immer* gesplittet wurden. Im Fall des erwähnten 20-für-1 Splits werden die historischen Aktienkurse vor dem 6. Juni 2022 auf ein Zwanzigstel ihres ursprünglichen Wertes angepasst, während die Anzahl der Aktien in den Transaktionen mit 20 multipliziert wird; wodurch die Verbindung mit den *realen* Zahlen auf Papieraktien gebrochen wird. Für detailliertere Informationen und Hintergrund siehe [How-to > Aktiensplit buchen](../../../how-to/recording-stock-split.md).

Durch Auswahl der Option Aktiensplit wird ein Assistent gestartet, der dich durch drei Schritte zur Durchführung des Splits führt. In **Schritt 1** wählst du das Wertpapier aus und definierst das Split-Datum und das Split-Verhältnis.

Du kannst das Dropdown-Menü verwenden, um das Wertpapier auszuwählen, falls es nicht bereits ausgefüllt ist. Das Ex-Datum (Ausführungsdatum) ist das Datum, an dem die Börse die gesplitteten Aktien erstmals zum angepassten Preis handelt. Zum Beispiel wäre beim Amazon-Split das Ex-Datum der 6. Juni 2022. Zusätzlich musst du das Split-Verhältnis angeben, z. B. 20-für-1. Ein Rückwärts-Split wäre 1-für-20. Beachte, dass diese Verhältnisse auch Dezimalzahlen sein können.

Abbildung: Aktiensplit-Assistent – Schritt 1. {class=pp-figure}

![](images/split-stock-wizard-step-1.png)

**Schritt 2** zeigt dir die Auswirkungen des Aktiensplits auf jede Transaktion (Kauf, Verkauf, Lieferung). Das Ergebnis ist, dass die Anzahl der Aktien in deinem Besitz entsprechend dem Split-Verhältnis geändert wird. Du kannst diesen Schritt überspringen und die Transaktionen unverändert lassen, indem du die Option `Transaktionen umrechnen` deaktivierst. Wenn keine Transaktionen vorhanden sind, hat dieser Schritt keine Auswirkung.

Wie in Abbildung 2 und 4 zu sehen ist, gab es nur eine Kauftransaktion am 3. Januar 2022 (vor dem Split-Datum) von einer Aktie. Somit hast du ab dem 3. Januar 2022 20 Aktien in deinem Konto, sofern die Standardoption `Transaktionen umrechnen` aktiviert ist.

Die historischen Kurse können im folgenden Schritt angepasst werden.

Abbildung: Aktiensplit-Assistent – Schritt 2. {class=pp-figure}

![](images/split-stock-wizard-step-2.png)

**Schritt 3** zeigt dir die umgerechneten historischen Kurse. Wenn du die historischen Kurse nicht ändern möchtest, deaktiviere `Historische Kurse umrechnen`. Wichtig ist, dass nur Kurse vor dem Split-Datum geändert werden; z. B. Kurs (neu). Kurse nach dem Split werden automatisch korrekt vom Markt angepasst.

Die Umrechnung ist einfache Mathematik. Zum Beispiel betrug der alte Preis am 3. Juni 2443 USD. Der neue Preis wird 1/20 oder 122 USD sein.

Abbildung: Aktiensplit-Assistent – Schritt 3. {class=pp-figure}

![](images/split-stock-wizard-step-3.png)

In der Chart-Ansicht der historischen Kurse zeigt eine kleine vertikale Linie mit dem Split-Verhältnis am unteren Rand den Aktiensplit an. Mit dem :gear:-Menü `Chart konfigurieren > Markierung > Ereignisse` kannst du diese Linie ein- oder ausschalten. Du kannst das Ereignis auch im Ereignisse-Tab im unteren Panel löschen; siehe [Ereignisse](./all-securities.md#diagramm-menu). Dies entfernt den Marker im Chart, entfernt den Split aber **NICHT** aus den Transaktionen und historischen Kursen.

Abbildung: Ergebnis des Aktiensplit-Assistenten (Amazon). {class=pp-figure}

![](images/split-stock-amazon-adjusted-PP.png)

Beachte den Unterschied zwischen diesem Chart und Abbildung 2. Der Anstieg in 2023 und 2024 ist deutlich sichtbar, wobei die Kurse vor dem 6. Juni 2022 mit den angepassten Kursen übereinstimmen. Zum Beispiel wird die Kauftransaktion vom 3. Januar 2022 von einer Aktie zu etwa 3.400 USD nun als Kauftransaktion von 20 Aktien zu jeweils etwa 170 USD angezeigt.

## Ereignis

Ein Ereignis ist eine Art Notiz, die einem bestimmten Wertpapier an einem bestimmten Datum zugeordnet werden kann. Sie können im historischen Kurschart des Wertpapiers angezeigt werden. Sie werden automatisch eingefügt, um Aktiensplits oder Dividendenankündigungen zu markieren, können aber auch für wichtige Aktiennews verwendet werden.

Ereignisse werden automatisch bei einer Aktiensplit-Operation oder einer Dividendenankündigung generiert. Zusätzlich kannst du eigene benutzerdefinierte Ereignisnotizen über das Kontextmenü eines Wertpapiers (siehe Abbildung 1) oder das Kontextmenü im Ereignisse-Tab des Informationsbereichs erstellen.

Abbildung: Ereignis hinzufügen. {class=pp-figure}

![](images/mnu-context-event-add.png)

Beim Erstellen eines benutzerdefinierten Ereignisses musst du den Wertpapier-Namen (aus der Dropdown-Liste), das Datum und freien Text angeben. Dieser Text kann recht lang sein, da er im Chart angezeigt wird, empfiehlt es sich, ihn kurz zu halten – nur ein paar Wörter.

Neben der Anzeige im historischen Kurschart kannst du alle Ereignisse eines Wertpapiers im Ereignisse-Tab des Informationsbereichs für das ausgewählte Wertpapier sehen (siehe Abbildung 8).

Abbildung: Ereignistypen. {class=pp-figure}

![](images/mnu-context-event-types.png)

Die Ereignistabelle enthält fünf Spalten: `Datum`, `Typ`, `Zahlungsdatum`, `Betrag` und `Details`. Die Ereignistypen umfassen:
- `Aktiensplit`: Automatisch generiert nach einer Aktiensplit-Operation (siehe [oben](context-menu.md))
- `Dividendenankündigung`: Automatisch abgerufen durch Verbindung zum Webdienst von (siehe How-to > Dividendenankündigungen) für weitere Details.
- `Notiz`: Manuell erstellte benutzerdefinierte Notizen (siehe oben).

Über das Kontextmenü (Rechtsklick) in der Ereignistabelle kannst du ein oder mehrere ausgewählte Ereignisse löschen. Um ein Ereignis zu bearbeiten, musst du auf das Feld `Datum` oder `Details` doppelklicken. Die anderen Felder sind nicht bearbeitbar.

