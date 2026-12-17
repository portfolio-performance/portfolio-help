---
title: Wie man den CSV-Import für GBX-Kurse nutzen kann
---

# Wie man die CSV-Import-Funktionen für GBX-bepreiste Wertpapiere nutzt

Das folgende *How-to* basiert auf einer Diskussion *[Getting started: Cash vs Deposit/Reference accounts](https://forum.portfolio-performance.info/t/getting-started-cash-vs-deposit-reference-accounts/27365/20)* im englischsprachigen Forum.

## Einführung

Portfolio Performance (im Folgenden PP) unterstützt den Import verschiedener Währungen beim Import von Transaktionen und Bewegungen auf Einlagekonten. Bevor du diesen Leitfaden liest, solltest du den Hauptleitfaden zum Importieren lesen, der Dinge abdeckt, die hier nicht wiederholt werden.

Dieser Leitfaden behandelt hauptsächlich die besonderen Situationen, die aus der britischen Marktgewohnheit entstehen, einige Wertpapiere (insbesondere Fonds) in Pence (GBX in PP-Sprache) statt in Pfund (GBP) zu bepreisen. Das verursacht Komplikationen, weil unsere Konten (Depotkonten, auf denen wir die Wertpapiere halten, und Einlagekonten, die das Geld für Käufe und Verkäufe zeigen) in GBP sind. GBP und GBX sind aus Sicht von Portfolio Performance (und vielen anderen Portfolio-Tools) verschiedene Währungen. Es findet also tatsächlich eine Umrechnung statt, die von Portfolio Performance als Devisenwechsel behandelt wird – ein Sonderfall.

Der Importer macht vieles gut, hat aber Einschränkungen und ist bei Fehlermeldungen manchmal hilfreich oder weniger hilfreich. Der Prozess, der nötig ist, um dies zum Laufen zu bringen, ist nicht immer intuitiv. Es ist auch möglich, erfolgreich zu importieren und später festzustellen, dass die Transaktionen nicht korrekt sind.

Der Hauptleitfaden zum Importieren hilft jetzt sehr viel. Es ist möglich herauszufinden, wie man es macht, seit es diesen Leitfaden gibt. Diese zusätzlichen Informationen sollen genau erklären, wie es geht, und hoffentlich einige Frustration ersparen.

## Die Grundlagen

Wenn du ein Depotkonto (und wahrscheinlich ein zugehöriges Einlagekonto) in Pfund (GBP) hast und etwas importieren musst, das in Pence abgewickelt wurde, *machst du während des Imports eine Währungsumrechnung*. Der Wechselkurs ist immer derselbe (1 GBP = 100 GBX), aber es ist trotzdem eine Umrechnung, die Portfolio Performance nicht automatisch vornimmt, es sei denn, du teilst ihm die Währung und den Wechselkurs mit.

Dies ist **kein** Leitfaden zum Importieren von GBP- und GBX-Transaktionen in Konten, die in einer anderen Währung geführt werden (z. B. Euro oder USD). Einige dieser Informationen können in solchen Fällen dennoch nützlich sein, aber er wurde geschrieben, geprüft und getestet, um ein spezifisches Szenario abzudecken.

Es lohnt sich zu lernen, wie man die Importdaten in einer Tabellenkalkulation vorbereitet. Je mehr so vorbereitet wird, desto einfacher und zuverlässiger werden deine Imports. Es ist mehr Arbeit im Voraus (besonders wenn du einige Tabellen-Tricks lernen musst), zahlt sich aber später aus.

Für nun behandeln wir den Import unter der Annahme, dass Tabellenkalkulationen in der richtigen Form verwendet werden. Genauer gesagt verwenden wir für den eigentlichen Import CSV-Dateien (comma separated values), aber die wahrscheinlichste Methode, diese zu erstellen, ist ein Tabellenkalkulations-Tool (z. B. Excel oder Google Sheets). Der Prozess umfasst:

- Erstellen deiner Wertpapiere
- Vorbereiten deiner Transaktionsdaten
- Importieren von Depottransaktionen
- Importieren von Dividenden

## Erstellen deiner Wertpapiere

***Besondere Sorgfalt ist beim Erstellen von Wertpapieren nötig, die in GBX bepreist sind.***

Es ist besser, deine Wertpapiere ZUERST in PP zu erstellen.

Wenn du Transaktionen importierst, bei denen ein Wertpapier noch nicht existiert, erstellt Portfolio Performance das Wertpapier. Aber es erstellt es mit der Währung GBP, wenn das Depotkonto in GBP ist.

Du kannst die Währung eines Wertpapiers nicht ändern, sobald du Transaktionen dagegen importiert hast, und es erzeugt auch anderen zusätzlichen Aufwand. Das sollte daher vermieden werden.

Du kannst die Wertpapiere manuell erstellen, aber hier behandeln wir, wie man einen Import nutzt.

### Vorbereiten der Wertpapierdaten

Der Hauptleitfaden zum Import behandelt, wie man Wertpapiere importiert, daher konzentrieren wir uns hier auf Dinge, auf die man bei der Erstellung von GBX-Wertpapieren achten sollte.

**Kurzfassung**

Erstelle eine CSV-Datei für den Import mit den richtigen Überschriften und Informationen für jedes Wertpapier. Wie der Hauptleitfaden zum Importieren von Wertpapieren erklärt, gibt es keine Pflichtfelder für einen Wertpapier-Import, aber einer der Deskriptoren des Wertpapiers (Ticker-Symbol, ISIN, WKN oder Wertpapiername) wird benötigt, sonst importierst du nichts.

Für die Zwecke dieses Leitfadens nehmen wir an, dass wir später Yahoo! Finance (YF) für unsere historischen Kurse (Preise) nutzen möchten, und konzentrieren uns auf diesen Fall. Wenn du einen anderen Anbieter historischer Kurse nutzen möchtest, lohnt es sich, herauszufinden, welches Ticker-Symbol oder andere Kennung (z. B. ISIN, WKN) diese Quelle verwendet und es in diesem Stadium einzubeziehen. Die YF-Ticker-Symbole werden tatsächlich nur von YF verwendet. Um es komplexer zu machen, verwendet YF manchmal auch allgemeinere Symbole. Du kannst dies im folgenden Beispiel für VWRP.L, EQIX und GILG.L sehen.

Die Informationen in dieser CSV bestehen also (mindestens) aus: Ticker-Symbol, Währung.

Es lohnt sich, den Wertpapier-Namen hinzuzufügen, solange du dabei bist. So:

Abbildung: Beispiel für ein Wertpapier-Import-Spreadsheet. {class=pp-figure}

![](./images/image4.png)

Die obige Abbildung zeigt ein Beispiel einer Tabellenkalkulation mit mehreren definierten Wertpapieren. Diese kann als CSV-Datei (comma-separated values) für den Import in PP gespeichert werden.

Folge dem Hauptleitfaden für Wertpapier-Import, um die Datei zu importieren.

**Erklärung**

Es lohnt sich, die Liste aller Wertpapiere zusammenzustellen, die du über alle Depotkonten hinweg nutzen möchtest, mit dem Ticker-Symbol deines gewählten Anbieters historischer Kurse (Preise) und der Währung des Wertpapiers (z. B. GBP, USD, GBp/GBX). Wenn du YF für deine historischen Preise nutzen möchtest, ist es unwahrscheinlich, dass dein Broker-Export das Yahoo!-Ticker-Symbol liefert, daher musst du es hinzufügen.

YFs Portfolio-Tools können hier hilfreich sein, da es möglich ist, eine Liste von Wertpapieren zu erstellen, indem man jedes einzeln sucht und einem Portfolio hinzufügt. Du kannst eine Ansicht dieses Portfolios erstellen, die die oben benötigten Informationen zeigt. Siehe Beispiel unten:

Abbildung: Beispiel für eine Yahoo! Finance Portfolio-Ansicht. {class=pp-figure}

![](./images/image8.png)

Leider respektiert die YF-Exportfunktion **nicht** die Ansicht, die du erstellt hast. Stattdessen selektiere die Daten im Browser und kopiere sie in eine Tabellenkalkulation. Wähle beim Einfügen "nur Text".

Wenn du diesen Weg nutzt, musst du YFs Symbol für Pence (GBp) in PPs Symbol (GBX) ändern. Aber ein einfaches (aber case-sensitives) Suchen/Ersetzen kann das. Im folgenden Beispiel wurden die Spaltennamen an die Anforderungen von Portfolio Performance angepasst und GBp durch GBX ersetzt.

Es lohnt sich, einen Punkt aus dem Haupt-Import-Leitfaden zu wiederholen. Die Währungsspalte sollte "Transaktionswährung" heißen. Obwohl Portfolio Performance sie im Import-Assistenten "Währung" nennt. Wenn du die Spalte "Währung" benennst, wird sie nicht automatisch für den Import ausgewählt (du wirst sehen, dass die Spalte im Import-Assistenten nicht grün ist). Es ist jedoch einfach, die Spaltenüberschrift im Import-Assistenten auszuwählen, falls nötig.

Der Name "Transaktionswährung" kann verwirren. Wenn du tatsächlich kaufst und verkauft, macht deine Broker-Plattform wahrscheinlich alles in GBP, nicht GBX, daher mag es seltsam erscheinen, dass die Transaktionswährung hier in GBX definiert wird. Gemeint ist tatsächlich die Währung, in der das Wertpapier bepreist wird. Portfolio Performance muss verstehen, in welcher Währung der Preis/Kurs vom Anbieter geliefert wird.

Abbildung: Beispiel für einen Wertpapier-CSV-Import, erstellt durch Kopieren/Einfügen von Yahoo! Finance. {class=pp-figure}

![](images/image4.png)

### Importieren

Folge dem Hauptleitfaden zum Importieren von Wertpapieren.

Stelle sicher, dass alle Spalten deiner Daten im Portfolio Performance Import-Assistenten grün hervorgehoben sind, wenn du den Import startest. Verschiedene Probleme (wie unsichtbare Zeichen in der Spaltenbezeichnung der CSV) können dazu führen, dass Portfolio Performance die richtige Spaltenzuordnung nicht automatisch erkennt. Wenn das passiert, doppelklicke dort, wo "Doppelklick hier" steht, und wähle den richtigen Feldnamen aus der Dropdown-Liste.

Wie im Hauptleitfaden diskutiert, obwohl Portfolio Performance nach Anbietern historischer Kurse (Preise) sucht, wird es wahrscheinlich wenige finden und YF nicht als Quelle auswählen.

Du kannst historische Preisanbieter später manuell auswählen, nachdem du die Wertpapiere importiert hast. Möglicherweise möchtest du diesen Schritt aufschieben, bis du einige Transaktionsdaten geprüft und importiert hast, damit du sicher bist, dass deine Wertpapiere korrekt erstellt wurden.

Jetzt, da wir unsere Wertpapiere geladen haben, können wir zum Importieren von Transaktionen übergehen.

## Vorbereiten deiner Transaktionsdaten

**Kurzfassung**

Erstelle eine CSV mit allen Transaktionen, die du importieren möchtest, die wie das (Spreadsheet-Format) Beispiel unten aussieht und diese Spaltennamen hat.

Abbildung: Beispiel für Depottransaktionen-Importdaten. {class=pp-figure}

![](./images/image2.png)

Wichtig – Importiere mit dem Datentyp "Depottransaktionen" im Import-Assistenten. Die Standard-Einstellung "Kontotransaktionen" funktioniert nicht.

**Erklärung**

In diesen Beispielen ist die Transaktionswährung GBP. Also sind Wert, Gebühren und Steuern in GBP.

Das Ziel hier ist sicherzustellen, dass deine CSV mit Depottransaktionen konsistent ist und die richtigen Währungseinheiten und Wechselkurse hat, bevor du importierst.

Das ist notwendig, weil Daten, die von Broker-Plattformen exportiert werden, sehr wahrscheinlich nicht genau richtig für den Portfolio Performance Import sind und zusätzliche Daten benötigt werden.

Abbildung: Beispiel für Depottransaktionen-Importdaten. {class=pp-figure}

![](./images/image2.png)

Im obigen Beispiel haben wir folgende Spalten:

Datum – das Transaktionsdatum. Hier haben wir das Standard-Datum- und Zeitformat von Portfolio Performance verwendet. Es kann auch nur im YYYY-MM-DD-Format sein. Dies kann durch Verwendung eines "Benutzerdefinierten" Zahlenformats in Excel geändert werden, indem YYYY-MM-DD als Format eingegeben wird. Das Datum kann in anderen Formaten vorliegen, aber dann musst du das richtige Format im Import-Assistenten wählen, was langsamer ist und leicht vergessen wird, was zu falschen importierten Daten führt. Essentiell.

Depotkonto – dies hilft, Fehler durch Übersehen der Auswahl des richtigen Depotkontos im Import-Assistenten zu vermeiden. Es ist essentiell, wenn du Transaktionen in mehr als ein Konto im selben Import importieren möchtest, sonst ist es optional.

Konto – dies ist aus denselben Gründen wie das Depotkonto enthalten.

Typ – der Typ der Transaktion. Essentiell.

Wert – der Nettowert der Transaktion in der Basiswährung des Depotkontos (d. h. die Anzahl der Anteile × der Preis der Transaktion in der Basiswährung des Depotkontos). In diesem Fall sind alle Werte hier in GBP (£), NICHT GBX/Pence. Essentiell.

Währung Bruttobetrag – die Währung, in der das Wertpapier bepreist ist. NICHT die Transaktionswährung. Wenn die Bepreisungswährung des Wertpapiers mit der Währung des Depotkontos übereinstimmt, ist dies leer, aber essentiell, wenn es einen Unterschied gibt.

Wechselkurs – der Kurs, um ***von*** dem Wert ***zur*** Bepreisungswährung (GBX) des Wertpapierbetrags durch ***Multiplikation*** umzurechnen. Essentiell, wenn die Währung nicht dieselbe ist wie die Depotkonto-Währung – d. h. essentiell bei GBX- oder USD-bepreisten Wertpapieren. Nur nicht essentiell, wenn das Wertpapier in GBP bepreist ist.

Gebühren und Steuern – selbsterklärend und optional. Diese müssen in der Basiswährung des Depot-/Einlagekontos sein – in unserem Fall GBP/£. Optional.

Anteile – die Anzahl der gehandelten Einheiten/Anteile. Essentiell.

Ticker-Symbol – das eindeutige Ticker-Symbol zur Identifizierung des Wertpapiers. In diesem Fall ist dies der YF-Ticker. Eines von Ticker-Symbol, Wertpapiername, ISIN oder WKN ist erforderlich. Als wir die Wertpapiere erstellt haben (siehe oben), haben wir nur das Ticker-Symbol und den Wertpapier-Namen angegeben. Beides funktioniert.

### Importieren

Folge dem Hauptleitfaden zum Importieren von Depottransaktionen.

Wenn du nach dem ersten Bildschirm des Assistenten auf "Weiter" klickst, zeigt Portfolio Performance, welche Transaktionen geladen wurden (grüner Häkchen) und welche möglicherweise fehlgeschlagen sind (weißes Kreuz in einem roten Kreis und durchgestrichen) in der "Status"-Spalte, wie unten gezeigt (Status ist wegen der Spaltenbreite zu S. abgekürzt).

Abbildung: Import mit zwei fehlerhaften Transaktionen und einer Transaktion, bei der kein Wertpapier existiert. {class=pp-figure}

![](./images/image3.png)

Im obigen Beispiel sind zwei Transaktionen als Fehler markiert. Das Wertpapier (iShares Global Inflation Linked Govt...) ist tatsächlich in GBP bepreist, aber ich habe die Währung des Wertpapiers in Portfolio Performance vor diesem Import auf GBX geändert, um den Fehler zu illustrieren.

Weil die Import-CSV (siehe oben) keinen Wechselkurs für Transaktionen dieses Wertpapiers hat, weiß Portfolio Performance nicht, wie es von der Transaktionswährung (GBP) zur Wertpapierwährung (GBX) umrechnen soll.

Beachte auch die letzte Zeile dieses Importbildschirms mit einem Transaktionstyp "Wertpapier". Diese ist vorhanden, weil ich dieses Wertpapier in Portfolio Performance nicht vor dem Import der Transaktionen erstellt habe (du wirst bemerken, dass es im Wertpapier-Import-Beispiel oben fehlte). Portfolio Performance ist clever genug, das Wertpapier zu erstellen, wenn du erstmals eine Transaktion importierst. Wenn es ein GBP-Wertpapier ist, ist das hilfreich und zeitsparend.

ABER, wenn das Wertpapier ein GBX-bepreistes Wertpapier ist, verursacht das ein Problem, weil Portfolio Performance das Wertpapier mit GBP als Währung erstellt (es verwendet standardmäßig die Währung des Depotkontos). Du solltest daher den Import abbrechen und das Problem beheben, indem du das Wertpapier erst erstellst, bevor du den Import erneut versuchst.

Wenn du das nicht machst, musst du alle Transaktionen für das Problem-Wertpapier löschen, das Wertpapier löschen, es mit der Währung GBX neu erstellen und dann erneut importieren.

Du ***kannst*** dieselbe Transaktions-CSV-Importdatei verwenden, weil Portfolio Performance alle bereits aus dieser Datei geladenen Transaktionen ignoriert und diese als Fehler anzeigt.

Alternativ lösche alle Transaktionen und lade alles neu. Es ist nicht langsamer und vielleicht sicherer, von einem leeren Zustand zu starten. So sind alle angezeigten Fehler echte Fehler, und du vermeidest das Risiko, echte Fehler zu übersehen, weil du einige Fehler für doppelte Transaktionen erwartest.

Das war es zu den Transaktionen. Wenn du Dividenden importieren möchtest, lies weiter.

## Importieren von Dividenden

**Kurzfassung**

Das Importieren von Dividenden wird auch im Hauptleitfaden behandelt. Das Importieren von GBP-Dividenden für ein GBX-bepreistes Wertpapier ist ein Beispiel für eine Dividende in einer anderen Währung, und der Import sieht so aus.

Abbildung: Import einer GBP-Dividende für ein GBX-bepreistes Wertpapier. {class=pp-figure}
![](./images/image7.png)

**Erklärung**

Einige Dividenden sind allgemein für das Einlagekonto. Zum Beispiel Ein- und Auszahlungen auf das Einlagekonto. Diese sind nicht an ein bestimmtes Wertpapier gebunden, daher ist kein besonderer Prozess nötig.

Einige Dividenden werden zusammen mit Kauf-/Verkaufstransaktionen erfasst. Das sind Transaktionsgebühren und Transaktionssteuern (Stamp Duty in UK). Diese müssen wir hier nicht berücksichtigen (sie werden oben und im Haupt-Import-Leitfaden behandelt).

Die Situation ist anders für Dividenden, die an Wertpapiere gebunden sind, die in GBX bepreist sind. Normalerweise sind das nur Dividenden und Equalization-Zahlungen. Seltener können Corporate Actions zu einer Kapitalfreisetzung oder anderen Zahlung führen. Jede solche Zahlung eines Geldbetrags während des Haltens von Wertpapieren verwendet den Transaktionstyp "Dividende".

Der Haupt-Import-Leitfaden behandelt, wie man Dividenden-Imports mit Fremdwährung handhabt. Dieser Prozess kann für Dividenden auf GBX-bepreiste Wertpapiere befolgt werden.

In der folgenden Importdatei gibt es vier Dividenden:

1. GBP-bepreistes Wertpapier mit GBP-Dividende, die auf ein GBP-Einlagekonto gezahlt wird
2. GBX-bepreistes Wertpapier mit GBP-Dividende, die auf ein GBP-Einlagekonto gezahlt wird
3. USD-bepreistes Wertpapier, bei dem die USD-Dividende auf ein USD-Einlagekonto gezahlt wird
4. USD-bepreistes Wertpapier mit USD-Dividende, die auf ein GBP-Einlagekonto gezahlt wird.

Abbildung: Beispiel für Dividenden-Importdaten. {class=pp-figure}

![](./images/image5.png)

Datum, Typ, Wert, Bruttobetrag und Wechselkurs sind Pflicht. Eines von Ticker-Symbol, Wertpapiername, ISIN oder WKN ist erforderlich, um zu identifizieren, welches Wertpapier betroffen ist.

Konto ist normalerweise optional, wenn alle Dividenden auf dasselbe Einlagekonto angewendet werden (das im Import-Assistenten angegeben wird). Hier sind wir jedoch spezifisch bezüglich des Kontos, um Dividenden für mehr als ein Einlagekonto gemeinsam zu importieren.

Notiz ist optional.

- Der Bruttobetrag, Währung Bruttobetrag und Wechselkurs können für die erste Zeile (GBP zu GBP) weggelassen werden
- Der Wechselkurs für die GBX-Dividende ist immer 0.01.
- Der Wechselkurs für die USD-Dividende, die auf ein USD-Einlagekonto gezahlt wird, ist immer 1.
- Der Wechselkurs für die USD-Dividende, die auf ein GBP-Einlagekonto gezahlt wird, ist der Kurs, der die Umrechnung zwischen Bruttobetrag und Wert ermöglicht (siehe Haupt-Import-Leitfaden).

Eine seltenere Art von Dividende tritt auf, wenn das Wertpapier in GBP bepreist ist, aber Dividenden in USD erhalten werden. HMEF.L ist ein Beispiel für einen solchen Fonds. Es scheint derzeit keine Möglichkeit zu geben, diese Situation durch Import zu handhaben.

Die Optionen, damit umzugehen, sind:

- Manuell in GBP umrechnen und als GBP importieren
- Die USD-Dividende manuell auf ein USD-Einlagekonto eingeben
