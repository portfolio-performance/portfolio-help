---
title: Recording an asset swap
description: Record the exchange of one security for another, such as a crypto swap or a fund switch, as a sale followed by a purchase.
---

You exchange one security directly for another, for example Bitcoin for Ether or one fund for another. Portfolio Performance (PP) does not have a transaction type for this. Record the swap as two transactions, one after the other: a [sale and a purchase](../reference/transaction/buy-sell.md).

## Recording the swap

Suppose you swap 0.1 Bitcoin for Ether. On that day, Bitcoin is worth 80,000 EUR and Ether 2,500 EUR. The value of the swap is therefore 0.1 × 80,000 EUR = 8,000 EUR, and you receive 8,000 EUR / 2,500 EUR = 3.2 Ether.

1. Record a sale with the menu `Transaction > Sell`. Select Bitcoin, the day of the swap, and a cash account. Enter 0.1 shares at a quote of 80,000 EUR.
2. Record a purchase with the menu `Transaction > Buy`. Select Ether and use the same day and the same cash account. Enter 3.2 shares at a quote of 2,500 EUR.

The sale and the purchase cancel each other out, so the balance of the cash account does not change.

If you only know how many units you received, enter them as `Shares` and the value of the swap as `Gross Value`. PP then calculates the quote.

## Switching funds

Some banks and brokers offer to switch from one fund to another with a single order. Record this in the same way: sell the old fund and buy the new one. Use the day, the number of shares, and the amount shown for each fund on the statement. If the two amounts differ, the difference remains in the cash account or is taken from it.

DekaBank, for example, lists both parts in its quarterly report as `Verkauf / Tausch` (sale / swap) and `Kauf / Tausch` (purchase / swap). If you [import the PDF document](../reference/file/import/pdf-import.md), PP records the sale and the purchase for you.

## Automatic conversion

Sometimes a provider replaces a security without any action on your part, for example when a crypto token is converted into a new one. Record this as a sale and a purchase as well.

Suppose you hold 1,000 old tokens and receive 5 new tokens for each of them. On that day, the old token is worth 0.50 EUR. Sell the 1,000 old tokens for 500 EUR and buy 5,000 new tokens for 500 EUR, which results in a quote of 0.10 EUR.

If two companies merge, see [Recording a merger](recording-merger.md).

## Effect on the reports

The sale closes the [trade](../reference/view/reports/performance/trades.md) of the old security and realizes its gain or loss. The purchase starts a new trade with the value on the day of the swap as the purchase price.

You could also record an [outbound and an inbound delivery](../reference/transaction/delivery.md). You then do not need a cash account, but PP treats the deliveries as a removal and a deposit.

!!! note
    This page describes how to record a swap in PP. It does not say how it is taxed. The rules depend on your country.
