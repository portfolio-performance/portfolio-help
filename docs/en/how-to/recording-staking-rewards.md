---
title: Recording staking rewards
description: Record staking rewards for cryptocurrencies as a dividend followed by a purchase.
---

When you stake a cryptocurrency, you receive rewards, usually as additional units of the same coin. Portfolio Performance does not have a transaction type for this. A cash account cannot hold a cryptocurrency, and a dividend can only be paid in money, not in coins.

The workaround is the same as for a [stock dividend](handling-choice-dividend.md): record the value of the reward as a dividend and use this amount to buy the coins you received. This approach is also discussed in the [forum](https://forum.portfolio-performance.info/t/einnahmen-aus-lending-staking-von-kryptowahrungen/11498) (in German).

## Recording the reward

Suppose you hold 100 coins and receive a reward of 0.5 coins. On that day, the price is 20 EUR per coin. The reward is therefore worth 0.5 × 20 EUR = 10 EUR.

1. Record a [dividend](../reference/transaction/dividend.md) with the menu `Transaction > Dividend`. Select the cryptocurrency, the day of the reward, and a cash account. Enter 10 EUR as `Gross Value`. The number of shares remains at 100, the coins you already hold.
2. Record a [purchase](../reference/transaction/buy-sell.md) with the menu `Transaction > Buy`. Use the same day and the same cash account. Enter 0.5 shares at a quote of 20 EUR.

The dividend and the purchase cancel each other out, so the balance of the cash account does not change. You now hold 100.5 coins, and the reward of 10 EUR is shown as a dividend in the reports.

If your provider withholds a fee, enter the reward before the fee as `Gross Value` and the fee in the dividend. Then buy only the coins that you actually received.

!!! tip "Many small rewards"
    Some providers pay rewards daily. You can combine them, for example into one dividend and one purchase per month, using the total number of coins and their total value. This is less precise but saves a lot of work. It is also necessary if a single reward is worth less than one cent, because an amount of zero is not possible.
