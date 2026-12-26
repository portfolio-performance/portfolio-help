---
title: Interest - Interest Charge
---

Interest is the compensation received for lending money, such as depositing funds into a cash account. It reflects a traditional bank arrangement where you may earn monthly or yearly interest on the funds held in the account. The transaction is initiated by the credit note from the bank. Taxes can be withheld from the interest payment. Conversely, an interest charge is a fee incurred for borrowing money. When your (physical) cash account becomes negative (indicating borrowing), you pay a fee, which constitutes a debit operation for the bank.

Figure: Interest and Interest Charge transaction. {class=pp-figure}

![](images/interest-interest-charge.svg)

The result of the interest and interest charge transaction is an increase or decrease of the balance of the selected cash account (see Figure 2).

Figure: Result of interest and interest charge transaction on balance.{class=pp-figure}

![](images/interest-interest-charge-balance.png)

There could also be an effect on the performance of the portfolio. The net result on both interest transactions of Figure 1 is an earning of 3 EUR. For a reporting period of 1 year (2024) and based on the data from Figure 2, this gives:

- TTWROR: `r = 603 / 600 = 0.50%`
- IRR: `603 = 600 x (1 + IRR)^(305/365) for IRR = 0.60%`

Please note that the 600 EUR deposit is considered by Portfolio Performance as a (performance neutral) cash inflow but the interest and interest charge transactions are not. They only affect the balance of the deposit account and therefore also the MVE of the portfolio.

## Bonus, cashback, and other credits

Sometimes your broker credits money that you did not deposit yourself, for example a welcome bonus or cashback. Whether this is a deposit or interest depends on where the money comes from:

| Where does the money come from? | Record as |
|---|---|
| From you, or as a gift from another person | [Deposit](deposit-withdrawal.md) |
| Refund of a fee or a tax you paid before | [Fees refund or tax refund](fees-taxes.md) |
| Bonus, cashback, saveback, referral reward, or compensation from the broker | Interest |

A bonus is not interest in the strict sense. However, interest is currently the only transaction type in Portfolio Performance that counts as income and does not require a security. Enter the original description, for example "Welcome bonus", as a note, so you can tell these credits apart from real interest later.

*Example:* You deposit 1,000 EUR and receive a bonus of 10 EUR.

- Recorded as a deposit, the bonus is new capital. The portfolio is worth 1,010 EUR, but the performance is 0%.
- Recorded as interest, the bonus is income. The portfolio is also worth 1,010 EUR, and the performance (TTWROR) is 1%.

If tax is withheld from the bonus, you can enter it directly in the interest transaction. This is not possible for a deposit.

!!! note
    The importers do not yet treat these credits consistently. Some record them as a deposit, others as interest. Check the transaction type after an import.
