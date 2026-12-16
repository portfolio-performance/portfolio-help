---
title: Portfolio Performance (integriert)
---
# Portfolio Performance (integriert)

Die Datenquelle **Portfolio Performance (integriert)** für historische Kurse ist am einfachsten zu verwenden und der zuverlässigste Anbieter für historische Marktdaten. Sie deckt mehr als 20 europäische Börsenmärkte und die großen amerikanischen Börsen ab. Der Anbieter ist in die Portfolio Performance-Anwendung integriert und kostenlos nutzbar.  

Um den integrierten Anbieter zu nutzen, musst du:

- Eine `Portfolio Performance ID` erstellen (nur eine verifizierbare E-Mail-Adresse ist erforderlich).  
- Dich beim Service anmelden und deine Sitzung ungefähr alle drei Monate aktualisieren.  
- Die Datenquelle eines Wertpapiers auf den integrierten Anbieter setzen.  

Bitte beachte, dass der integrierte Anbieter nur einer von mehr als 20 Datenquellen in Portfolio Performance ist, wie Yahoo Finance, Alpha Vantage, JSON und andere (siehe [Historische Kurse herunterladen](./index.md) für eine Übersicht). Du kannst Portfolio Performance also auch ohne den integrierten Anbieter nutzen.

**1. Eine Portfolio Performance ID erstellen**

Bevor du den integrierten Kursanbieter nutzen kannst, musst du dich registrieren, indem du eine **kostenlose Portfolio Performance ID** erstellst. Das muss nur einmal gemacht werden. Eine verifizierte E-Mail-Adresse ist erforderlich – das heißt, du musst einen Bestätigungscode eingeben, der an diese Adresse gesendet wird, bevor du fortfahren kannst. Es werden keine weiteren persönlichen Informationen verlangt. Am einfachsten registrierst du dich über die Option **Einstellungen/Präferenzen** im **Anwendungsmenü (macOS)** oder **Hilfemenü (Windows)**; siehe Abbildung 1a.  

Abbildung: Registrieren deiner Portfolio Performance ID.{class=pp-figure}

<div class="grid cards" markdown>

- ![](images/settings-api-keys.png){width="400" .center}
- ![](images/built-in-sign-in.png){width="400" .center}
- ![](images/built-in-create-account.png){width="400" .center}
- ![](images/built-in-verify-email.png){width="400" .center}

</div>

Durch Klicken auf den `Login`-Button öffnet sich die [Registrierungs-/Anmeldungswebsite](https://accounts.portfolio-performance.info/sign-in) (Abbildung 1b). Wähle `Account erstellen`, gib eine verifizierbare E-Mail-Adresse ein, hol den Bestätigungscode aus deiner E-Mail und füge ihn wie aufgefordert ein (siehe Abbildung 1d).  

Richte anschließend ein Passwort für zukünftige Anmeldungen ein. Du kannst dann den Browser schließen. Deine Zugangsdaten werden sicher auf einem dedizierten Identitätsserver gespeichert. Du kannst dich jederzeit abmelden, indem du eine E-Mail an [info@portfolio-performance.app](mailto:info@portfolio-performance.app) sendest. siehe die [Datenschutzrichtlinie](https://www.portfolio-performance.app/privacy-policy) für weitere Details.


**2. Anmeldung beim Service**

Über dasselbe `Einstellungen`-Panel kannst du dich mit deiner Portfolio Performance ID und deinem Passwort beim Service anmelden.  
Nach einer erfolgreichen Anmeldung wird deine E-Mail-Adresse (Portfolio Performance ID) neben dem Benutzerfeld im Einstellungs-Panel angezeigt (siehe Abbildung 1a).

Die Anmeldung erstellt ein **Refresh-Token**, das lokal im Workspace-Verzeichnis gespeichert wird – nicht in der Portfolio-XML-Datei. Diese Anmeldung ist unabhängig von anderen Anmeldungen, wie denen für das Forum oder für Cloud-Dienste wie OneDrive oder Google Drive. Das Refresh-Token ermöglicht automatische Reauthentifizierung, wann immer historische Kurse aktualisiert werden. Es bleibt **90 Tage** gültig, danach musst du dich erneut anmelden, um es zu verlängern.

Es gibt auch ein separates `Abonnement`-Feld. Du kannst den Service mit derselben E-Mail-Adresse wie dein (kostenpflichtiges) Mobile-App-Konto abonnieren. Der Abonnementtyp (z. B. `Premium`) wird dann neben der Beschriftung angezeigt.  
Ein abonnierter Nutzer kann nicht nur historische Kurse herunterladen, sondern auch verzögerte Kurse abrufen, die im Tab [Aktueller Kurs](../../reference/file/new.md#letzter-kurs) des Wertpapierdaten-Panels verwendet werden können.

---

**3. Die Datenquelle eines Wertpapiers auf den integrierten Anbieter setzen**

Du kannst die integrierte Datenquelle einem Wertpapier entweder über den [Assistenten zur Erstellung neuer Wertpapiere](../../getting-started/adding-securities.md) zuweisen – der alle Schritte übernimmt, einschließlich ID-Erstellung und Anmeldung – oder manuell im Tab [Historische Kurse](../../reference/file/new.md#historische-kurse) des Wertpapierdaten-Panels.

- Im Tab [Wertpapier-Stammdaten](../../reference/file/new.md#stammdaten-des-wertpapiers) des Wertpapierdaten-Panels gib mindestens das `Tickersymbol` ein, das deine gewählte Börse verwendet (zum Beispiel `AAPL` für Apple Inc. an der NASDAQ).  
- Setze dann im Tab `Historische Kurse` den `Kursquellen-Anbieter` auf `Portfolio Performance (integriert)`.  
- Wenn mehrere Börsenmärkte verfügbar sind, kannst du auch den relevanten Markt auswählen.  
  Wie in Abbildung 2 gezeigt, unterstützt der integrierte Anbieter 12 europäische Börsenmärkte zusätzlich zur amerikanischen NASDAQ für das Tickerticker-Symbol `AAPL`.  

Abbildung: Historische Kurse vom integrierten Anbieter.{class=pp-figure}

![](images/built-in-historical-quotes-aapl.png)

Wenn du ein kostenpflichtiges Abonnement für die Mobile-App hast, kannst du auch den `Aktueller Kurs`-Anbieter angeben, um verzögerte Kurse herunterzuladen. Derzeit ist diese Option nur für US-Wertpapiere verfügbar.
