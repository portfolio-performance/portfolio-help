---
title:  Kauf und Verkauf
---

Beim Kauf oder Verkauf eines Wertpapiers gibt es zwei Hauptszenarien bezüglich der Währung des Einlagekontos. 

Im ersten Szenario, wenn das Wertpapier in derselben Währung wie das Einlagekonto ist, ist die Transaktion unkompliziert. Der Käufer oder Verkäufer zahlt oder erhält einfach den entsprechenden Betrag, der dem Wert des Wertpapiers entspricht, und der entsprechende Betrag wird vom oder auf das Einlagekonto belastet oder gutgeschrieben.

Im zweiten Szenario, wenn das Wertpapier nicht in derselben Währung wie das Einlagekonto ist, ist eine Währungsumrechnung notwendig. Dieser Bedarf an Währungsumrechnung kann auch entstehen, wenn dein Broker oder deine Bank dir Steuern und Gebühren in deiner lokalen Währung berechnet, während du ein Einlagekonto in der Fremdwährung des Wertpapiers nutzt.

## Eine Währung

Abbildung: Kauf- und Verkaufstransaktion mit einer Währung. {class=pp-figure}

![](images/buy-sell-same-currency.svg)

In Abbildung 1 sind sowohl das Wertpapier als auch das Einlagekonto in EUR denominiert. Folglich ist keine Währungsumrechnung erforderlich, da Gebühren und Steuern für diesen Broker ebenfalls in EUR sind. Die Felder `Wertpapier`, `Wertpapierkonto`, `Einlagekonto`, `Anteile` und `Belastung` sind Pflichtfelder. Eine Fehlermeldung wird oben angezeigt, bis alle Bedingungen erfüllt sind, wie in Abbildung 1 dargestellt.

Du kannst diese Felder mit der Tab-Taste auf deiner Tastatur oder mit der Maus durchlaufen.

- **Wertpapier** : Das Feld `Wertpapier` ist normalerweise mit dem ersten oder ausgewählten Wertpapier aus der Liste `Alle Wertpapiere` vorausgefüllt. Du kannst natürlich ein anderes Wertpapier aus der Dropdown-Liste auswählen. Beachte, dass die Währung automatisch gesetzt wird, da jedes Wertpapier eine Referenzwährung hat, die beim [Erstellen des Wertpapiers](../../getting-started/create-portfolio.md) festgelegt wird.
- **Wertpapierkonto** : Wähle aus dem Dropdown-Menü. Das zugehörige Einlagekonto daneben wird automatisch hinzugefügt. 
- **Einlagekonto**: Wähle aus dem Dropdown-Menü oder lass es mit dem [Konto](../../reference/view/accounts/index.md) vorausgefüllt, das dem Wertpapier zugeordnet ist. Wenn die Währung des gewählten Einlagekontos von der Wertpapierwährung abweicht, musst du den Bruttobetrag sowie Gebühren und Steuern umrechnen, was einen Wechselkurs erfordert. Siehe unten.
- **Transaktionsdatum**: Du kannst dieses Datum aus einem Kalender auswählen oder manuell eingeben (Format = YYYY-MM-DD). Rechts (00:00) kannst du die Transaktionszeit eingeben. Die Wahl zwischen 12-Stunden- oder 24-Stunden-Uhr wird durch die Menüeinstellung `Help > Preferences > Language > Country` bestimmt. Zum Beispiel verwendet Großbritannien eine 12-Stunden-Uhr (mit AM und PM), während Belgien eine 24-Stunden-Uhr verwendet. Standardmäßig wird der `Beginn des Tages`, z.B. 00.00 verwendet. Du kannst ihn auf `Aktuelle Zeit` ändern über das Menü `Help > Preferences > General >Presets`. 
- **Anteile**: die Anzahl der Wertpapiere, die du kaufst oder verkaufst. Dies kann eine Dezimalzahl sein, aber nicht null oder negativ. .
- **Kurs** : Dies ist der Preis, den du für eine Aktie gezahlt hast. Wenn das Wertpapier historische Preise enthält (siehe [Wertpapiere hinzufügen](../../getting-started/adding-securities.md)), wird der korrekte Preis für das angegebene Datum bereits vorausgefüllt. Allerdings kann dieser historische Preis nicht mit dem übereinstimmen, was deine Bank liefert, da er auf Tagesendkursen basiert, während die Bank Echtzeitinformationen verwendet.

Die oben genannten sechs Felder (+ die berechnete Belastung) sind *Pflichtfelder* für die Durchführung der Transaktion. Die meisten dieser Felder werden basierend auf dem ausgewählten Wertpapier vorausgefüllt. Die folgenden Felder werden entweder berechnet oder sind optional.

- **Bruttowert** : Dies ist das Ergebnis der Multiplikation von Anteile × Kurs. Wenn du später den Bruttowert änderst, wird der Kurs entsprechend angepasst, um die Gleichung Anteile × Kurs beizubehalten.

- **Gebühren** und **Steuern** : Eine Kauftransaktion verursacht in der Regel Gebühren und Steuern. Diese können in der Währung des Wertpapiers und/oder des Einlagekontos sein.

- **Belastung** : Dies ist der Betrag, den du als Ergebnis dieser Kauftransaktion zahlen musst. Er wird berechnet als Anteile × Kurs + Gebühren + Steuern. Andere Begriffe dafür sind Wert oder Nettowert.

- **Notiz** : Du kannst jeder Transaktion eine textliche Notiz hinzufügen.

Der typische Ablauf für die Eingabe dieser Informationen ist wahrscheinlich `Anteile × Kurs (Preis) >> Bruttowert + Gebühren + Steuern >> Belastung`. Es gibt einige Nuancen, wenn du später Änderungen vornimmst (siehe Abbildung 3).

Abbildung: Berechnungsablauf zwischen Anteilen und Belastung.

![](./images/info-transaction-calculation-flow.svg){.pp-figure}

- Die Änderung der *Belastung* (nachträglich) verändert den Bruttowert, und folglich wird der Kurs angepasst. Die Anzahl der Anteile bleibt unverändert.
- Die Änderung des *Bruttowerts* nachträglich verändert die Belastung und den Kurs. Gebühren, Steuern und die Anzahl der Anteile sind nicht betroffen.

Durch Klicken auf die "Speichern"-Schaltfläche wird das Portfolio entsprechend aktualisiert. Wenn du "Speichern & Neue" auswählst, wird nicht nur das Portfolio aktualisiert, sondern auch ein neuer Kauf/Verkauf-Dialog für weitere Transaktionen geöffnet.

## Zwei Währungen

Manchmal kann die Währung des Wertpapiers von der Währung des verwendeten Einlagekontos abweichen. In solchen Fällen wird automatisch ein [Wechselkurs](../view/general-data/currencies.md) für das vorausgefüllte Datum generiert. Dieser Wechselkurs wird täglich von der ECB (Europäische Zentralbank) bezogen und berücksichtigt nicht die Tageszeit. Beachte, dass eine nachträgliche Änderung des Datums auch eine Änderung des Wechselkurses bewirkt, unabhängig davon, ob der Wechselkurs automatisch abgerufen oder manuell eingegeben wurde.

Abbildung: Kauf- und Verkaufstransaktion mit zwei Währungen. {class=pp-figure}

![](images/buy-sell-different-currency.svg)

Beachte, dass der Kurs und der (erste) Bruttobetrag immer in der Währung des gehandelten Wertpapiers angegeben werden (zum Beispiel EUR in Abbildung 2). Die Belastung hingegen wird immer in der Währung des Einlagekontos angegeben (da sie die tatsächliche Zahlung darstellt). Gebühren und Steuern können jedoch entweder in der Währung des Wertpapiers (auf der linken Seite) oder in der Währung des Einlagekontos (auf der rechten Seite) oder sogar in beiden Währungen gleichzeitig eingegeben werden.
