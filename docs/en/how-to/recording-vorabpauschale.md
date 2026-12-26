---
title: Recording the German Vorabpauschale
description: Record the annual advance tax on funds in Germany, including the case that fund units are sold to pay it.
---

!!! note "Only relevant in Germany"
    The Vorabpauschale exists only in German tax law. This page is relevant for you only if you are taxable in Germany and hold funds or ETFs. The English version exists so that the manual has the same pages in both languages.

The *Vorabpauschale* is a notional income on which investors in Germany pay tax every year, mainly for accumulating funds. It is deemed to be received on the first working day of the following year ([section 18 of the Investment Tax Act](https://www.gesetze-im-internet.de/invstg_2018/__18.html), in German). The bank usually collects the tax in January.

Only the **tax** that is actually withheld is relevant for Portfolio Performance (PP). You do not receive the Vorabpauschale itself, so it is not recorded, neither as a dividend nor in any other way. If the tax is fully covered by your exemption order (*Freistellungsauftrag*) or by a loss offset, there is nothing to record.

## The tax is debited from your cash account

Record [taxes](../reference/transaction/fees-taxes.md) with the menu `Transaction > Taxes`. Select the fund as the security, the cash account, and the date of the debit. Enter the total of capital gains tax, solidarity surcharge, and church tax, if applicable.

The tax reduces the performance of the portfolio but not the performance of the fund itself. See [Dividend > Effect on performance](../reference/transaction/dividend.md#effect-on-performance) for the reason.

If you import the PDF document of your bank, PP creates this transaction for many banks automatically.

## The bank sells fund units to pay the tax

Some banks sell a small number of fund units instead of debiting a cash account. You can record this in a single transaction, an [outbound delivery](../reference/transaction/delivery.md).

*Example:* You hold 10 units at a price of 100 EUR. The bank sells 0.05 units for 5 EUR to pay a tax of 5 EUR.

1. Open `Transaction > Delivery (Outbound)` and select the fund.
2. Enter 0.05 shares and a quote of 100 EUR. The gross value is 5 EUR.
3. Enter 5 EUR as taxes. The total is 0 EUR.

Your holdings are now correct with 9.95 units, the tax is assigned to the fund, and the cash account is not affected. Do not use a sale here, because PP does not accept a sale with a total of 0. The same technique is used for [management fees](fees-on-shares.md) that are paid by selling shares.

## When you sell the fund

The bank takes the taxed Vorabpauschale into account when you sell the fund, so less tax is due then. PP does not calculate this. Record the tax as shown on the statement of your bank.

!!! note
    This page describes how to record the tax in PP. It is not tax advice.
