---
title: Recording an asset swap
description: Record the exchange of one security for another.
---

You exchange one security directly for another. Portfolio Performance does not have a transaction type for this. Record the swap as a [sale and a purchase](../reference/transaction/buy-sell.md) instead.

Example: You exchange 10 shares of security A, worth 80 EUR each, for security B, which costs 25 EUR. The swap is worth 800 EUR, so you receive 32 shares.

1. `Transaction > Sell`: 10 shares of security A at a quote of 80 EUR.
2. `Transaction > Buy`: 32 shares of security B at a quote of 25 EUR, on the same day and with the same cash account.

The two transactions cancel each other out, so the balance of the cash account does not change.

Without a cash account, `Transaction > Delivery (Outbound)` and `Transaction > Delivery (Inbound)` work in the same way.
