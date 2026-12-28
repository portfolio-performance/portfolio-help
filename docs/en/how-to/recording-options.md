---
title: Recording options
description: Record bought options as separate securities.
---

Portfolio Performance does not have a transaction type for options. Create a separate [security](../reference/file/new.md#security) for each option and record purchases and sales as you do for a share.

Enter the number of contracts × the multiplier as the number of shares.

*Example:* You buy one contract with a multiplier of 100 at a price of 4.40 EUR. This is a purchase of 100 shares at a quote of 4.40 EUR, a total of 440 EUR.

| Event | Record as |
|---|---|
| You buy the option | [Purchase](../reference/transaction/buy-sell.md) |
| You sell the option | [Sale](../reference/transaction/buy-sell.md) |
| The option expires worthless | [Outbound delivery](../reference/transaction/delivery.md) with a gross value of 0 |
| You exercise the option | Outbound delivery with a gross value of 0, then a purchase (call) or a sale (put) of the underlying at the strike price |

Portfolio Performance does not officially support written options (short positions). Workarounds are discussed in the [forum](https://forum.portfolio-performance.info/t/optionspramien-verbuchen/460) (in German).
