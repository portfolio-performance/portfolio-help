---
title: Recording options
description: Record bought and written options as separate securities, and what to watch out for with written options.
---

Portfolio Performance (PP) does not have a transaction type for options. As a workaround, you can create a separate security for each option and record ordinary purchases and sales. This works well for options that you buy. For options that you write (sell to open), it works only with limitations.

## Preparing the option

1. Create a new [security](../reference/file/new.md#security) for each option, that is, for each combination of underlying, expiration date, strike price, and call or put. Use the name of the contract, for example `PUT XYZ 2026-06-19 190`.
2. Choose where the quotes come from. Yahoo Finance offers quotes for many US options under the contract symbol, for example `ORCL171117C00050000`. Otherwise, enter the quotes manually.

**Number of shares:** Enter the number of underlying shares, not the number of contracts: contracts × multiplier. The price of an option is quoted per underlying share, so this is the only way that shares × quote results in the correct amount. The multiplier is often 100, but check the statement of your broker. You can enter the number of contracts as a note.

*Example:* One contract with a multiplier of 100 at a price of 4.40 EUR is recorded as 100 shares at a quote of 4.40 EUR, a total of 440 EUR.

## Options you buy

| Event | Record as |
|---|---|
| You buy the option | [Buy](../reference/transaction/buy-sell.md) 100 shares at 4.40 EUR |
| You sell the option | [Sell](../reference/transaction/buy-sell.md) 100 shares at the price you received |
| The option expires worthless | [Delivery (Outbound)](../reference/transaction/delivery.md) of 100 shares with a gross value of 0 |
| You exercise the option | Delivery (Outbound) with a gross value of 0, then buy (call) or sell (put) the underlying at the strike price |

PP does not accept a sale with an amount of 0, but it does accept an outbound delivery. If the option in the example expires worthless, PP shows a loss of 440 EUR.

## Options you write

When you write an option, you receive a premium first and may have to buy the option back later. PP does not officially support such short positions. There are two workarounds, each with drawbacks.

### Method 1: Sell first, buy later

| Event | Record as |
|---|---|
| You write the option | Sell 100 shares at 4.40 EUR |
| You buy the option back | Buy 100 shares at the price you paid |
| The option expires worthless | Buy 100 shares with a gross value of 0.01 EUR |
| The option is assigned | Buy 100 shares with a gross value of 0.01 EUR, then buy (put) or sell (call) the underlying at the strike price |

The amount of 0.01 EUR is necessary because PP does not accept a purchase with an amount of 0. Do not use an outbound delivery here: it would increase the negative holdings instead of closing the position.

As long as the option is open, its holdings are negative and the consistency check reports a problem. You can ignore this message for this security. PP also does not calculate all key figures correctly for negative holdings, even after the position is closed:

| Where | Result |
|---|---|
| Balance of the cash account, total value of the portfolio | correct |
| `Reports > Performance > Trades` | correct profit or loss |
| Performance of the entire portfolio (TTWROR) | correct, if the option has up-to-date quotes |
| `Reports > Performance > Calculation` | wrong, the profit or loss of the option is missing or incorrect |
| `Reports > Performance > Securities` | rates of return and purchase value of the option are wrong |

### Method 2: Record the premium as a fees refund

Record the premium you receive as a [fees refund](../reference/transaction/fees-taxes.md) and the amount you pay to buy the option back as a fee. If the option expires worthless, there is nothing else to record. If it is assigned, buy or sell the underlying at the strike price.

This method avoids negative holdings, and `Reports > Performance > Calculation` includes the result. The drawbacks are:

- Premiums are mixed with the real fees, so you cannot evaluate them separately.
- PP does not know the open option. The premium counts as a profit immediately, even if buying the option back would be expensive.

### Which method should you use?

Use method 1 if you want to see the result of each option in the list of trades. Use method 2 if the figures of the entire portfolio are more important to you. Do not mix the two methods for the same option.

!!! warning "Do not record premiums as dividends"
    This is often suggested, but it distorts the dividend reports. In addition, a dividend cannot be negative, so you cannot record a loss from buying the option back.

These workarounds are also discussed in the forum, for example in [Expiry of options](https://forum.portfolio-performance.info/t/expiry-of-options/27787) and [Optionsprämien verbuchen](https://forum.portfolio-performance.info/t/optionspramien-verbuchen/460) (in German).
