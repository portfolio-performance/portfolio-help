---
title: currencies
---



*Portfolio Performance* supports accounts and securities denominated in foreign currencies.

- The **reporting currency** is set in `Reports > Statement of Assets` in the toolbar at the top right.
- Amounts in the reporting currency are usually displayed without the currency abbreviation, because the views would otherwise carry unnecessary information.
- Accounts and securities can be held in a foreign currency. A portfolio may contain securities in many different currencies. A security without a currency is interpreted as a *stock index* and therefore cannot be purchased.
- In addition to the exchange rates of the [European Central Bank](#reference-exchange-rates-of-the-european-central-bank), you can create [user-defined exchange rates](#user-defined-exchange-rates) and feed them with quotes from the usual sources, just like any other security.
- By default, Portfolio Performance uses 2 decimal places for monetary amounts and 4 decimal places for exchange rates. When an exchange rate is inverted, 10 decimal places are used.
- Exchange rates can be displayed using [quantity or price quotation](#quotation).
- Where possible, the amounts of a transaction are converted using the exchange rate stored in the transaction itself.

## Viewing exchange rates

The available exchange rates are found under `View > General Data > Currencies`. More than 50 currency combinations such as EUR/USD are provided. These rates are provided by the [European Central Bank](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) (ECB) and go back to 1999, when the EUR was introduced on the financial markets. These are reference rates and will probably differ slightly from the real transaction rates used by your broker or bank.

!!! Note

    Only a chart can be displayed; there is no numerical data. The context menu of the chart is described [elsewhere](../../view/securities/all-securities.md#chart-menu).

!!! Note

    You can download a CSV file with all exchange rates going back to 1999 from the [Euro foreign exchange reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) page; scroll down to the time series.

## Quotation

Exchange rates can be displayed using quantity or price quotation. This setting can be changed under `Help > Preferences > Presentation`.

!!! Note

    An indirect (quantity) quote expresses the amount of foreign currency needed to buy or sell one unit of the domestic currency. The price of the domestic currency is expressed in terms of a foreign currency. For a citizen of the European Community, the quotation EUR/USD = 1.0370 is an indirect quotation.
    In a direct (price) quote, the foreign currency is the base currency and the domestic currency is the counter currency. For a citizen of the European Community, the quotation USD/EUR = 0.9643 is a direct quotation.

The eurozone, the United Kingdom, Australia and New Zealand predominantly use the quantity quotation, while elsewhere the price quotation is common, for example in Switzerland. ([Source: Wikipedia](https://en.wikipedia.org/wiki/Exchange_rate))

!!! example "Examples"
    Quantity quotation: EUR/USD 1.1232

    "One euro costs 1.1232 US dollars."

    Price quotation: USD/EUR 0.89

    "One US dollar costs 0.89 euros."

## Currency converter

The second tab under `View > General Data > Currencies` opens the currency converter. With this tool you can convert any amount from the base currency to a counter currency for a specific date, and check which exchange rate Portfolio Performance uses for a conversion.

In the foreign exchange (forex) market, currency pairs are commonly depicted as XXX/YYY, where XXX is the base currency. One unit of the base currency XXX is worth YYY units of the counter currency. For example, on February 13, 2025 the exchange rate EUR/USD = 1.0370 meant that 1 EUR was worth 1.0370 USD.

Since EUR/USD = 1.0370, it follows that USD/EUR = 0.9643. Which quotation you prefer depends on your domestic currency and on whether you prefer to multiply or divide. Portfolio Performance defaults to the quantity (indirect) quotation.

Both types can be displayed by clicking the `Switch currencies` button located beneath the date field.

The example below converts the dirham of the United Arab Emirates (AED) first into US dollars and then into euros.

## Weighting of exchange rates by Portfolio Performance

When several sources provide a rate for the same currency pair, Portfolio Performance uses the exchange rate with the **lowest weight**.

| Source | Weight |
|---|---|
| User-defined exchange rate | 1 |
| Exchange rate of the European Central Bank | 2 |
| Inverted exchange rate (reciprocal) | +2 |
| Chain of exchange rates | +1 |

These weights ensure that a user-defined exchange rate is preferred over a rate of the European Central Bank. On the other hand, a rate of the European Central Bank is preferred over the reciprocal of a user-defined exchange rate. A direct exchange rate is preferred over a chain of exchange rates that would lead to the same conversion.

## Reference exchange rates of the European Central Bank

Portfolio Performance automatically loads the [reference exchange rates of the European Central Bank](https://www.ecb.europa.eu/stats/exchange/eurofxref/html/index.en.html) at startup, so it knows the rates of all major currencies from the US dollar to the Japanese yen, the British pound and the Swiss franc.

According to the European Central Bank's website, the rates are updated at around 16:00 CET:

> The reference rates are usually updated at around 16:00 CET every working day, except on TARGET closing days. They are based on a daily conciliation procedure conducted between the central banks in the euro area at around 14:15 CET. ([Source](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html))

## User-defined exchange rates

A user-defined exchange rate is nothing more than a security that, in addition to its own currency, also has a target currency. The quotes are used to convert amounts. Exchange rates can be loaded using the same mechanisms as [historical prices](../../how-to/downloading-historical-prices/index.md), for example from Yahoo Finance or via a CSV import.

Create a user-defined exchange rate using the dialog `Securities > Create new exchange rate...`.

In addition to the base currency, enter the target currency of the exchange rate.

### Loading exchange rates from Yahoo Finance

To load exchange rates from **Yahoo Finance**, use a symbol consisting of the base and target currency with the suffix **=X**. For converting EUR into the Vietnamese dong (VND) the symbol is `EURVND=X`.

### Importing exchange rates from a CSV file

Alternatively, exchange rates can be imported via CSV: `File > Import... > CSV files`. You can generate the CSV file for the EUR to VND rate in Google Sheets using the `GOOGLEFINANCE` function for the currency pair `CURRENCY:EURVND`, for example for the past year.

Download the Google Sheets file as CSV and import it into Portfolio Performance with the regular CSV import.
