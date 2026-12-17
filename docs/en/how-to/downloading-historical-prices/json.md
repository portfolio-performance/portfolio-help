---
title: JSON Quote Feed Provider
---

## Import the data with an API

Financial web services commonly expose their data, e.g. historical prices, through an Application Programming Interface (API). To access these historical prices through the API, users can send HTTP requests to specific API endpoints, specifying parameters such as date ranges, stock symbols, and any other relevant filters. The API endpoint (=server) processes these requests, retrieves the requested historical price data from its database, and returns the information in a structured format, often JSON or XML.

For example, the following [endpoint URL](https://eodhd.com/api/eod/AAPL?from=2024-01-15&to=2024-01-17&period=d&api_token=demo&fmt=json) can be used to request the historical quotes of Apple between 2024-01-15 and 2024-01-17 from the `eod historical data` website.

`https://eodhd.com/api/eod/AAPL?from=2024-01-15&to=2024-01-17&period=d&api_token=demo&fmt=json`

As of January, 2024, the demo API token or key provided is still valid. If it ceases to function in the future, kindly apply for a [free API key](./eodhd.md).

``` JSON
[
    {
        "date": "2024-01-16",
        "open": 182.16,
        "high": 184.26,
        "low": 180.93,
        "close": 183.63,
        "adjusted_close": 183.63,
        "volume": 65603000
    },
    {
        "date": "2024-01-17",
        "open": 181.27,
        "high": 182.93,
        "low": 180.3,
        "close": 182.68,
        "adjusted_close": 182.68,
        "volume": 47317400
    }
]

```

A JSON response can contain two kinds of elements: lists and objects. A list is an ordered collection of elements between [ ]. These can be accessed by their position. An object is an unordered collection of key-value pairs between { }. A key is a unique identifier for a value, and a value can be any type of data, such as a number, a string, a boolean, a list, or an object. A JSON response is a hierarchical structure, meaning that a list can contain other lists or objects, and an object can contain other lists or objects.

To access a specific value within this hierarchical structure, you need to specify the path from the root to the element. To access an element from a list, you need to use its index, which is a number that indicates its position in the list. The index starts from 0 for the first element. To access an element from an object, you need to use its key, which is a string that indicates its name in the object. The key is enclosed in double quotes " ".

A query language such as *JSONPath* (used by PP) represents the root of the JSON response with a $ symbol. To separate the elements in the path, you need to use a dot. For example, to access the close price on the second day, you need to use the path ``$[1].close``. This means that you start from the root $, then go to the second element in the list ``$[1]``, which is an object, then go to the value with the key "close" in the object ``$[1].close``, which is a number.

You need this JSON path to complete PP's JSON Quote Feed Provider. Use the following parameters to retrieve the historical quotes (see also Figure 1). For an explanation of the meaning of different quote prices, please check [Concepts > Historical Prices](../../concepts/historical-prices.md).

Figure: Server response from JSON Quote Feed Provider (EODHD). {class=pp-figure}

![](images/json-eodhd-parameters.png)


- Feed URL: `https://eodhd.com/api/eod/AAPL?from=2024-01-15&to=2024-01-17&period=d&api_token=demo&fmt=json`
- Path to Date: `$[*].date`
- Path to Close: `$[*].close`
- Path to Day's Low: `$[*].low`
- Path to Day's High: `$[*].high`
- Path to Volume: `$[*].volume`


Let's try a more complicated example. The following endpoint URL enables the retrieval of NVIDIA's two most recent daily quotes from Yahoo Finance (click the following link to see the result).

[https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=5d](https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=2d)


The response from the Yahoo server is a lengthy JSON document with all the historical quotes of the last 2 days. The output has been restructured and abbreviated for clarity (scroll down to see the quotes).

``` JSON
{
  "chart": {
    "result": [
      {
        "meta": {
          "currency": "USD", 
          "symbol": "NVDA"
        },
        "timestamp": [1705415400, 1705501800],
        "indicators": {
          "quote": [
            {
              "close": [563.82, 560.53],
              "open": [550.17, 563.46],
              "high": [568.34, 564.71],
              "low": [549, 547.40],
              "volume": [44958000, 47439400]
            }
          ],
          "adjclose": [
            {
              "adjclose": [563.82, 560.53]
            }
          ]
        }
      }
    ],
    "error": null
  }
}

```

The JSON response from above is an object, surrounded by { }. It contains meta data of the security, Unix timestamps from the two retrieved dates, and the different quote prices. You need a JSON path to retrieve the different values:

- Error code of the response: `$.chart.error`
- Metadata of the security: `$.chart.result[0].meta`. The result field is an array, even though there is only one element, probably because one can also ask data for multiple securities.
- Symbol name: `$.chart.result[0].meta.symbol`
- Requested dates: `$.chart.result[0].timestamp[*]`. The * serves as wildcard, facilitating the retrieval of all values.
- Second date: `$.chart.result[0].timestamp[1]`
- All available quotes (incl adjusted quotes): `$.chart.result[0].indicators`
- All non-adjusted quotes: `$.chart.result[0].indicators.quote[0]`
- Close quotes: `$.chart.result[0].indicators.quote[0].close`
- Close quote of the first date: `$.chart.result[0].indicators.quote[0].close[0]`

If you want to practice, you can use the [JSONPath Online Evaluator](https://jsonpath.com/). Copy the JSON result from the URL endpoint into the input window. Another practical tool is the [JSONPath Finder](https://jsonpathfinder.com/).

With the above information, it should be easy to provide the JSON Quote Feed provider of Portfolio Performance with the correct input.

Figure: JSON Quote Feed provider parameters. {class=pp-figure}

![](images/json-yahoo-parameters.png)


For most services, one needs to register and obtain an API key, which is a unique identifier that authenticates the user and grants access to the service. While numerous financial services provide seemingly free API keys, their terms of use and long-term commitment often prove inadequate. Portfolio Performance has, for compatibility reasons, maintained several of these services in its list of Quote Feed providers; e.g. Alpha Vantage, eodhd, .... Although once considered excellent solutions, they have changed their offerings and are no longer as useful as free services. In practical terms, only Portfolio Report and Yahoo Finance can be recommended for a typical portfolio.

## Onvista API Example (as of: 03.08.2024)
Onvista (https://www.onvista.de/) offers a wide range of assets with very long historical data available.
If you need historical data going back 10 years or more (e.g. for tracking pension plans etc.),
you have a good chance of finding it here.

On an asset's page, you can currently view one month of historical data directly under `Alle Kurse` (All Prices) at the very bottom under `Historische Kurse zu XYZ` (Historical Prices for XYZ).
Longer time periods must be downloaded as a CSV file.

Figure: Show all prices on Onvista {class="pp-figure"}

![](images/screenshot_onvista_json_alle_kurse.png)

Figure: Historical price data Onvista {class="pp-figure"}

![](images/screenshot_onvista_json_historische_Daten.png)

In the filter selection above the table, it is possible to select the respective exchange,
set the start date, and define the time period to be viewed. Once more than one month is selected,
a download button appears instead of the price list and you must download a CSV.
An automated CSV import from a URL is currently not possible via Portfolio Performance.
However, since the download mechanism calls the Onvista API (HTTP) in the background,
which returns a JSON object, the call URL and the returned JSON can be used for an automated import.

Example URL:
[https://api.onvista.de/api/v1/instruments/FUND/6278016/eod_history?idNotation=35420185&range=M1&startDate=2024-07-03&withEarnings=true](https://api.onvista.de/api/v1/instruments/FUND/6278016/eod_history?idNotation=35420185&range=M1&startDate=2024-07-03&withEarnings=true)).

### URL Structure
The URL differs depending on what was selected in the filter above the table.

The important parts are:

- The value after `/FUND/` (here: `6278016`) in the URI represents the asset to be exported.
- The `idNotation` parameter (here: `35420185`) determines the exchange.
- The `range` parameter (here: `M1`) specifies the time period (duration).
- The `startDate` parameter (here: `2024-07-03`) specifies the start date of the quotes.

The remaining parameters are irrelevant for the import.

### Determining the URL
To obtain the largest possible historical period, set `Dauer` (Duration) to `max.`.
The start date then automatically jumps to the beginning of the Unix epoch `01.01.1970`.
Then select the desired exchange or try a few exchanges and choose the one with the
longest history or the best data quality. To do this, download the files as examples first and open
them in Excel or similar.

To get the URL of the call, you can use the developer tools of your browser. In Chrome, the
Developer Toolbar can be opened via the `F12` key or the `Ctrl+Shift+I` key combination (alternatively via the
browser menu under `More Tools -> Developer Tools`).

In the developer tools, select the `Network` tab and set the filter to `Fetch/XHR`. Also set the
text filter to `eod_history?`. It is also best to clear all existing calls first using the
`Clear Network Logs` button.
This way, when you run the download, you will only see the calls related to the CSV download.
After running the download again, you can then see the download call in the log list.

Figure: Onvista API Call Developer Tools {class="pp-figure"}

![](images/screenshot_onvista_json_developer_tools.png)

By clicking on the call, you can examine it in more detail and copy the URL from the call details.
The part `&withEarnings=true` can be omitted.

Figure: Obtaining the Onvista JSON URL via Developer Tools {class="pp-figure"}

![](images/screenshot_onvista_json_developer_tools_details.png)

This URL can now be entered in Portfolio Performance as the feed URL.

Figure: Onvista JSON in Call Details {class="pp-figure"}

![](images/screenshot_onvista_json_settings_pp.png)

### Viewing the JSON Response
To determine the JSON paths described above, you can simply enter the URL in the browser address bar and
you will see the JSON directly in the browser. Alternatively, it can also be found in the `Response` tab in the call details.

Figure: Onvista JSON in Call Details {class="pp-figure"}

![](images/screenshot_onvista_json_developer_tools_details_json.png)

### JSON Example
Here is a shortened example of the Onvista API JSON:

```json
{
  "expires": 1722542222119,
  "entityType": "FUND",
  "entityValue": "11680838",
  "market": {
	"name": "Frankfurt",
	"codeMarket": "_FRA",
	"nameExchange": "Frankfurt",
	"codeExchange": "FRA",
	"idNotation": 15911132,
	"isoCountry": "DE"
  },
  "idInstrument": 11680838,
  "idNotation": 15911132,
  "isoCurrency": "EUR",
  "unitType": "STK",
  "datetimeStartAvailableHistory": "2006-10-20T00:00:00.000+00:00",
  "datetimeEndAvailableHistory": "2024-07-31T23:59:59.000+00:00",
  "idTradingSchedule": 66,
  "datetimeLast": [
	1719835200,
	1719921600,
	1720008000,
	1720094400,
	1720180800,
	1720440000,
	1720526400,
	1720612800,
	1720699200
  ],
  "first": [
	2107.229,
	2106.275,
	2119.345,
	2126.186,
	2114.754,
	2116.483,
	2125.949,
	2133.487,
	2152.971
  ],
  "last": [
	2109.383,
	2114.109,
	2123.822,
	2115.041,
	2119.793,
	2131.636,
	2133.645,
	2143.027,
	2132.029
  ],
  "high": [
	2109.777,
	2114.109,
	2123.822,
	2126.186,
	2119.793,
	2134.405,
	2138.599,
	2143.078,
	2154.079
  ],
  "low": [
	2102.052,
	2098.794,
	2110.312,
	2114.702,
	2112.632,
	2116.483,
	2125.949,
	2133.487,
	2132.029
  ],
  "volume": [
	0.0,
	0.0,
	0.0,
	0.0,
	0.0,
	0.0,
	0.0,
	0.0,
	40.0
  ],
  "numberPrices": [
	23,
	27,
	23,
	18,
	22,
	23,
	20,
	28,
	1
  ],
  "displayUnit": "EUR"
}
```
From the structure, the following entries in Portfolio Performance result:

| Portfolio Performance Field | JSON Path           |
|----------------------------|---------------------|
| Path to Date             | `$.datetimeLast[*]` |
| Path to Close            | `$.last.*`          |
| Path to Day's Low        | `$.low.*`           |
| Path to Day's High       | `$.high.*`          |
| Path to Volume           | `$.volume.*`        |


#### Input in Portfolio Performance
Once you have provided the URL, the date path, and the close path, Portfolio Performance should already load price data and
display it in the dialog window at the bottom. The other fields are not strictly necessary.

Figure: Final Settings Portfolio Performance Onvista JSON {class="pp-figure"}

![](images/screenshot_onvista_json_settings_pp_final.png)

### Further Fields

#### Date Format
Portfolio Performance automatically detects common date formats. This includes ISO date format (e.g. 2025-06-21) and UNIX timestamps (seconds since midnight 1970-01-01, UTC). If an API represents dates another way, it can be described using this field. E.g. for a date in month/day/year format, type in "MM/dd/yyyy". For a complete list of all possible identifier characters see [https://docs.oracle.com/javase/8/docs/api/java/time/format/DateTimeFormatter.html#patterns](https://docs.oracle.com/javase/8/docs/api/java/time/format/DateTimeFormatter.html#patterns).

#### Date Time Zone
If the API provides dates relative to a timezone different of the exchange's timezone, then it is possible that quotes are attributed to the wrong date due to time shift. In this case, you can correct this by supplying time zone information manually. This field accepts fixed offsets like "+01:00", or timezone IDs like "Europe/Berlin" (in this case the offset may change dynamically depending on daylight saving time).

#### Factor (for quotes)
Some APIs may provide quotes in cents/pennies instead of dollars/pounds/euros. Should this be the case, then this field can be used to provide a conversion factor.
