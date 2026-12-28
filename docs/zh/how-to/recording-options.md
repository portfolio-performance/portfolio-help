---
title: 记录期权
description: 将买入的期权记录为单独的证券。
---

Portfolio Performance 没有专门的期权账目类型。请为每份期权创建一个单独的[证券](../reference/file/new.md#security)，并像股票一样记录买入和卖出。

份额请输入合约数量 × 合约乘数。

*示例：*你以 4.40 EUR 的价格买入一份合约乘数为 100 的合约。这相当于以 4.40 EUR 的报价买入 100 份，合计 440 EUR。

| 事件 | 记录为 |
|---|---|
| 你买入期权 | [买入](../reference/transaction/buy-sell.md) |
| 你卖出期权 | [卖出](../reference/transaction/buy-sell.md) |
| 期权到期作废 | 总额为 0 的[证券转出](../reference/transaction/delivery.md) |
| 你行使期权 | 总额为 0 的证券转出，然后以行权价买入（看涨期权）或卖出（看跌期权）标的证券 |

Portfolio Performance 并未正式支持卖出开仓的期权（空头头寸）。[论坛](https://forum.portfolio-performance.info/t/optionspramien-verbuchen/460)（德语）上讨论了一些变通方法。
