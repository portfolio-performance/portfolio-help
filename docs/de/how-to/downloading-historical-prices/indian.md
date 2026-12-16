---
title: Indische ETFs
---

Abbildung: Kursquellen-Anbieter für Indien. {class= align-right style="width:50%"}

![](./images/indian-quote-feed-providers.svg)


Du möchtest in indische Wertpapiere investieren, vorzugsweise in ETFs, die in Indischen Rupien (INR) notiert sind. Der Zugang zu historischen Kursen lässt sich über zwei verfügbare Datenfeeds erleichtern (siehe Abbildung 1):

- AMFI India: [Association of Mutual Funds of India](https://www.amfiindia.com/)
- MFAPI: [Indiens erste kostenlose Mutual Fund API](https://www.mfapi.in/).


## AMFI

Um diesen Kursquellen-Anbieter zu nutzen, benötigst du die ISIN des ETFs. Eine vollständige Liste der verfügbaren ETFs mit ihren ISINs findest du unter dem Link [Download NAV](https://www.amfiindia.com/nav-history-download). Klicke auf `Download Complete NAV Report in Text Format`, um auf die Daten zuzugreifen. Zum Beispiel ist die ISIN für den *Aditya Birla Sun Life Mutual Fund* `INF209KA12Z1`. Stand 4. Oktober 2024 ist der letzte Kurs 107,2257 INR (siehe unten). Bitte beachte, dass mehrere Varianten verfügbar sind (z. B. Regular Monthly, Regular Quarterly usw.).

Du musst die ISIN im [Wertpapier-Stammdaten](../../reference/file/new.md#stammdaten-des-wertpapiers)-Panel eingeben.

!!! Hinweis
    Der Kursquellen-Anbieter liefert nur den letzten Kurs. Wenn du historische Kurse benötigst, musst du sie als Textdatei herunterladen. Wähle den ETF-Namen aus dem Dropdown, gib die Art und den Zeitraum an und lade den historischen NAV herunter. Du kannst Daten für maximal 90 Tage auf einmal herunterladen.

Abbildung: Liste der ETFs bei AMFI. {class=pp-figure}

![]()

```
Scheme Code;ISIN Div Payout/ ISIN Growth;ISIN Div Reinvestment;Scheme Name;Net Asset Value;Date
 
Open Ended Schemes(Debt Scheme - Banking and PSU Fund)
 
Aditya Birla Sun Life Mutual Fund
 
119551;INF209KA12Z1;INF209KA13Z9;Aditya Birla Sun Life Banking & PSU Debt Fund  - DIRECT - IDCW;107.2257;04-Oct-2024
119552;INF209K01YM2;-;Aditya Birla Sun Life Banking & PSU Debt Fund  - DIRECT - MONTHLY IDCW;115.4552;04-Oct-2024
119553;INF209K01YO8;-;Aditya Birla Sun Life Banking & PSU Debt Fund  - Direct - Quarterly IDCW;102.8152;04-Oct-2024
108272;INF209K01LX6;INF209KA11Z3;Aditya Birla Sun Life Banking & PSU Debt Fund  - REGULAR - IDCW;151.0032;04-Oct-2024
110282;INF209K01LU2;-;Aditya Birla Sun Life Banking & PSU Debt Fund  - REGULAR - MONTHLY IDCW;111.6213;04-Oct-2024
108274;INF209K01LN7;-;Aditya Birla Sun Life Banking & PSU Debt Fund  - REGULAR - Quarterly IDCW;101.1877;04-Oct-2024
110490;INF209K01LR8;-;Aditya Birla Sun Life Banking & PSU Debt Fund  - retail - monthly IDCW;111.4018;04-Oct-2024
106157;INF209K01LS6;-;Aditya Birla Sun Life Banking & PSU Debt Fund  - retail - quarterly IDCW;102.2589;04-Oct-2024
108273;INF209K01LV0;-;Aditya Birla Sun Life Banking & PSU Debt Fund - Regular Plan-Growth;345.5725;04-Oct-2024
103176;INF209K01LT4;-;Aditya Birla Sun Life Banking & PSU Debt Fund - Retail Plan-Growth;518.7508;04-Oct-2024
119550;INF209K01YN0;-;Aditya Birla Sun Life Banking & PSU Debt Fund- Direct Plan-Growth;357.7647;04-Oct-2024
 
Axis Mutual Fund
 
128952;INF846K01NF8;-;Axis Banking & PSU Debt Fund - Direct Plan - Bonus Option;1532.8272;14-Jun-2017
120437;-;INF846K01CU0;Axis Banking & PSU Debt Fund - Direct Plan - Daily IDCW;1038.5921;04-Oct-2024
120438;INF846K01CR6;-;Axis Banking & PSU Debt Fund - Direct Plan - Growth Option;2554.2888;04-Oct-2024
120439;INF846K01CT2;INF846K01CS4;Axis Banking & PSU Debt Fund - Direct Plan - Monthly IDCW;1034.0405;04-Oct-2024
120436;INF846K01CV8;INF846K01CW6;Axis Banking & PSU Debt Fund - Direct Plan - Weekly IDCW;1038.4695;04-Oct-2024
128953;INF846K01NG6;-;Axis Banking & PSU Debt Fund - Regular Plan - Bonus Option;1289.4075;18-May-2015
117447;-;INF846K01CC8;Axis Banking & PSU Debt Fund - Regular Plan - Daily IDCW;1038.5836;04-Oct-2024
117446;INF846K01CB0;-;Axis Banking & PSU Debt Fund - Regular Plan - Growth option;2482.1514;04-Oct-2024
117449;INF846K01CF1;INF846K01CG9;Axis Banking & PSU Debt Fund - Regular Plan - Monthly IDCW;1033.9605;04-Oct-2024
117448;INF846K01CD6;INF846K01CE4;Axis Banking & PSU Debt Fund - Regular Plan - Weekly IDCW;1038.4353;04-Oct-2024
 
Bajaj Finserv Mutual Fund
...
...
```

## MFAPI

Auf der [MFAPI](https://www.mfapi.in/)-Website kannst du im Suchfeld den Namen eines Mutual Funds eintippen, z. B. "Aditya Birla Sun Life". Während du weiter tippst, erscheint eine Liste der verfügbaren ETFs (siehe Abbildung 3).

Abbildung: Liste der ETFs auf MFAPI. {class=pp-figure}

![](./images/indian-quote-feed-providers-MFAPI.svg)

Wenn du einen Mutual Fund auswählst, wird die URL angezeigt, über die du entweder die historischen Kurse oder den letzten Kurs abrufen kannst.

Um historische Kurse mit Portfolio Performance abzurufen, benötigst du den Scheme Code (die letzten sechs Ziffern der Nummer), z. B. `119551`. Dieser Scheme Code kann auch von der AMFI-Website bezogen werden; er ist die erste Nummer vor der ISIN in der Antwort (siehe Abbildung 2).

Abbildung: Kursquellen-Anbieter für die MFAPI-Website. {class=pp-figure}

![](./images/indian-quote-feed-providers-MFAPI-result.svg)

Mit etwas Programmierung kannst du dasselbe Ergebnis über den JSON Kursquellen-Anbieter erzielen. Zum Beispiel könnte die URL lauten: [https://api.mfapi.in/mf/119551](https://api.mfapi.in/mf/119551). Der Pfad zu Datum und Schlusskurs ist in Abbildung 4 dargestellt.

Abbildung: Abrufen der historischen Kurse über den JSON Kursquellen-Anbieter. {class=pp-figure}

![](./images/indian-quote-feed-providers-MFAPI-json.svg)
