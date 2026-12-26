---
title: Decimal places and rounding
description: Why very small amounts become zero in Portfolio Performance and how to record them.
---

Portfolio Performance stores every monetary amount with two decimal places, in every currency. The smallest amount is therefore 0.01, for example one cent. Anything more precise is rounded to the nearest cent, so an amount below half a cent becomes 0.00.

Shares and quotes are more precise:

| Value | Decimal places | Smallest value |
|---|---|---|
| Amount, fee, tax, account balance | 2 | 0.01 |
| Shares | 8 | 0.00000001 |
| Quote | 8 | 0.00000001 |

You cannot change this precision. The options under `Help > Preferences > Presentation > Formatting` only control how many digits of shares and calculated quotes are displayed.

## When an amount becomes zero

A tiny number of shares can be stored exactly even though its value cannot:

| Calculation | Exact result | Stored amount |
|---|---|---|
| 0.0000042 LTC at 218 EUR | 0.0009156 EUR | 0.00 EUR |
| 0.01 USD at an exchange rate of 0.92 | 0.0092 EUR | 0.01 EUR |
| 1.00 JPY at an exchange rate of 0.0058 | 0.0058 EUR | 0.01 EUR |
| 0.50 JPY at an exchange rate of 0.0058 | 0.0029 EUR | 0.00 EUR |

The last row shows that not every amount in one currency has a counterpart in another. 0.50 JPY is a valid amount, but it is worth less than half a cent and becomes zero in euros.

Each amount is rounded on its own. One hundred transactions worth 0.004 EUR each add up to 0.00 EUR, not to 0.40 EUR.

## Recording very small amounts

Most transactions need an amount of at least 0.01. Otherwise, the program reports a missing input, for example `Input required for 'Sub-Total'`. The exception is `Delivery (Outbound)`, which may have a value of zero.

- **Coins or shares leave your portfolio**, for example as a network fee for a crypto transfer: record a [Delivery (Outbound)](../reference/transaction/delivery.md) with the exact number of shares. The holdings are then correct, and the value is 0.00.
- **You sell for less than half a cent**: record a `Delivery (Outbound)` as well. A sale with a value of zero is not possible.
- **You receive or buy many tiny positions**, for example daily rewards: combine them into one transaction, such as one per month, so that the total reaches at least one cent.
- **A fee has more than two decimal places**: round it to the cent yourself, so 0.0263 EUR becomes 0.03 EUR. If you type more digits, they are cut off instead of rounded. If the fee is below half a cent, leave the field at 0.00.

!!! note
    If your broker or exchange calculates with more than two decimal places, the account balance in Portfolio Performance can differ from the statement by a few cents over time. You can correct the difference with a small [deposit or withdrawal](../reference/transaction/deposit-withdrawal.md).
