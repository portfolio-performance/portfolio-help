---
title: Recording free shares and employee shares
description: Record free shares from a broker or a company, employee shares (RSU), and discounted shares.
---

Sometimes you receive shares without paying for them, or at a reduced price. In Portfolio Performance (PP), such shares must not be recorded with a value of 0 or 0.01 EUR. A share that comes "out of nothing" leads to an infinite or absurdly high performance. For this reason, PP does not accept purchases and inbound deliveries with an amount of 0. The rule is therefore: **record the shares at their market value** on the day you receive them.

How you record them depends on why you received the shares:

| Why did you receive the shares? | Record as |
|---|---|
| Bonus from your broker, for example for opening an account | Interest and purchase |
| Bonus shares that a company issues to all shareholders | Dividend and purchase |
| Compensation from your employer (for example RSU) | Inbound delivery |
| Purchase at a discount (employee share plan) | Deposit of the discount and purchase |

## Free share from your broker

You receive a share with a market value of 100 EUR for opening an account. The bonus is income:

1. Record [interest](../reference/transaction/interest.md) of 100 EUR. Enter a description as a note, for example "Free share for new customers".
2. Record a [purchase](../reference/transaction/buy-sell.md) of the share for 100 EUR on the same day and with the same cash account.

The balance of the cash account does not change, and the bonus counts towards the performance of your portfolio. If you do not want this, record an [inbound delivery](../reference/transaction/delivery.md) at the market value instead. PP then treats the share like a deposit.

## Bonus shares from a company

Some companies convert reserves into share capital and issue bonus shares to all shareholders, for example one new share for every ten existing shares. You own more shares, but each share is worth correspondingly less.

*Example:* You hold 100 shares at a price of 11 EUR and receive 10 bonus shares. The price then falls to 10 EUR, so the value of your holdings is still 1,100 EUR.

1. Record a [dividend](../reference/transaction/dividend.md) of 100 EUR, the market value of the 10 new shares. Enter a description as a note, for example "Bonus shares".
2. Record a [purchase](../reference/transaction/buy-sell.md) of 10 shares for 100 EUR on the same day and with the same cash account.

The balance of the cash account does not change, and the performance is 0%, as expected. The amount appears in the dividend reports, although no dividend was paid in cash.

Do not record an inbound delivery in this case. PP would treat the new shares as additional capital and the lower price as a loss. In the example, this would result in a performance of -8.3%, although the value of your holdings has not changed.

If you could choose between cash and shares, it is a [choice dividend](handling-choice-dividend.md).

## Employee shares (RSU)

With restricted stock units (RSU), your employer grants you shares that become yours after a waiting period (vesting). Record them only when they actually belong to you. Often, some of the shares are sold immediately to pay the income tax (sell to cover).

*Example:* You receive 100 shares with a market value of 10 EUR each. Of these, 40 shares are sold for 400 EUR to pay the tax.

1. Record an [inbound delivery](../reference/transaction/delivery.md) of 100 shares with a value of 1,000 EUR. The shares were granted, not purchased, so no money leaves the cash account.
2. Record a [sale](../reference/transaction/buy-sell.md) of 40 shares for 400 EUR.
3. Record a [withdrawal](../reference/transaction/deposit-withdrawal.md) of 400 EUR for the tax, with a note such as "Tax withheld to cover".

Do not use the transaction type `Taxes` in step 3. The tax is due on your compensation, not on your investment. Recorded as taxes, it would reduce the performance of your portfolio.

If you receive only the remaining shares and there is no sale on your statement, an inbound delivery of these shares at the market value is sufficient.

## Discounted shares

*Example:* You buy a share with a market value of 100 EUR for 80 EUR through an employee share plan.

1. Record a [deposit](../reference/transaction/deposit-withdrawal.md) of 20 EUR for the discount.
2. Record a purchase for 100 EUR.

The balance of the cash account decreases by the 80 EUR you actually paid. If you record a purchase for 80 EUR instead, the discount is shown as a price gain of 25% on the first day. The figures then no longer show how well the share itself has performed.

!!! note
    This page describes how to record the shares in PP. It does not say how they are taxed. The purchase value in PP may differ from the value that your bank or tax office uses.
