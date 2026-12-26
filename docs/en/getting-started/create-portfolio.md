---
title: Creating your portfolio
---
# Creating your portfolio

You can quickly create a Portfolio Performance file using a wizard to guide you through the setup process. There are five steps, but only the first two are mandatory. Start with the menu `File > New > File` to create a new portfolio file.

- **Step 1**
    
    First, you need to select the default currency for the portfolio (see figure 1). You can always change the currency for individual securities. Portfolio Performance supports almost every possible currency: from AED (United Arab Emirates Dirham) to ZWL (Zimbabwean dollar).

    Figure: Selecting the default currency for the portfolio.{class=pp-figure}

    ![Step 1](../images/mnu-file-new-file-create-portfolio-wizard-step-1.png)

- **Step 2**

    Your portfolio must contain at least one security [account](../reference/view/accounts/index.md) and one associated reference (deposit) account.

    Figure: Adding security and reference accounts to the portfolio.{class=pp-figure}

    ![Step 2](../images/mnu-file-new-file-create-portfolio-wizard-step-2.png)

    When at least one security account with a reference account has been created, the `Finish` button becomes available. Don't worry about the next steps if you don't understand what they are about.

    !!! note
        If you have an existing portfolio, Portfolio Performance supports importing CSV files to quickly add securities, buy and sell transactions, and payments. See [this tutorial](https://forum.portfolio-performance.info/t/import-csv-file/17123)
 for importing a portfolio and dividends.

- **Step 3**

    Sometimes, you need more than one deposit account. You can add these extra cash accounts (e.g., in different currencies) to your portfolio.

    Figure: Adding additional cash accounts to the portfolio.{class=pp-figure}

    ![Step 3](../images/mnu-file-new-file-create-portfolio-wizard-step-3.png)

- **Step 4**

    As part of the creation wizard, you can also add the securities that you want to track in this portfolio. These securities are retrieved from German index trackers such as DAX (Deutscher Aktienindex), tecDax, SDAX, and MDAX. You can also add the index itself or others (e.g., NASDAQ) with `Indizes`. Of course, you can add securities later on. Your choice is then much larger.

    Figure: Adding instruments to the portfolio.{class=pp-figure}

    ![Step 4](../images/mnu-file-new-file-create-portfolio-wizard-step-4.png)

- **Step 5**

    Taxonomies, such as Asset classes and Regions, are used to classify your securities. This classification can then later on be used in performance analysis (e.g., show me the performance of all securities from region xxx).

    Figure: Adding taxonomies to the portfolio.{class=pp-figure}

    ![Step 5](../images/mnu-file-new-file-create-portfolio-wizard-step-5.png)

- **Finish**

    When the wizard is finished, an `unnamed.xml` file is created. All data of your portfolio is stored in this XML-file (eXtensible Markup Language). More info on the [available file-formats](../reference/file/save.md) here. Of course, you should save it with a different name and location.

## Defining the starting point

It depends on your goals how far back you want to record past transactions in *Portfolio Performance*.

To determine the performance of your portfolio from the very first deposit to today, you need to trace all movements in your security account and reference account since inception. This requires a bit of one-time effort, but provides complete transparency (**Option A**). Alternatively, you can start with the holdings from a security account statement (quarterly or annual statement), though you will only be able to look back as far as that reporting date (**Option B**).

### Option A: Complete recording of all past transactions for security and reference accounts

If you want to retrospectively track the performance of your holdings and deposits across both your security account and reference account, you need to start from scratch. You retrospectively record:

* all buys and sells for the security account, including fees and taxes
* all deposits, removals, interest, and taxes for the reference account

Depending on the age of the portfolio and the volume of transactions, this can require some effort.

At first glance, it might seem unnecessary to also record the entries in the reference account rather than just the movements in the security account. However, this is generally recommended:

* Dividends are paid out to the reference account.
* Ongoing custody fees are debited from the reference account.
* Any applicable advance lump sum tax ([Vorabpauschale](../how-to/recording-vorabpauschale.md)) as an annual tax prepayment is debited from the reference account.
* Finally, the cash balance in the reference account is relevant for the overall performance of your assets.

### Option B: Recording holdings as of a key date, followed by complete recording

This approach is based on the statements of your security account and reference account as of a specific key date. You treat the security holdings in your security account and the cash balance in your reference account on the chosen key date as having "fallen from the sky." To do this, you record:

* the holdings as of the key date as an inbound delivery into the security account
* the balance of the reference account as of the key date as a deposit

This gives you a clean starting point for recording subsequent transactions. From the key date up to today, you then record:

* all buys and sells for the security account, including fees and taxes
* all deposits, removals, interest, and taxes for the reference account
