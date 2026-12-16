---
title: currency
---


Portfolio Performance 支持以外币计价的账户和证券。

- **报告货币**在 `报告 > 资产明细` 的右上角工具栏中设置。
- 以报告货币显示的金额通常不带货币缩写，因为否则视图会携带不必要的信息。
- 账户和证券可以以外币持有。一个组合可以包含多种货币的证券。没有货币的证券会被解释为*股票指数*，因此不能购买。
- 除了[欧洲中央银行的参考汇率](#欧洲中央银行的参考汇率)之外，你还可以创建[自定义汇率](#自定义汇率)，并像普通证券一样从常用来源加载报价。
- 默认情况下，Portfolio Performance 对金额使用 2 位小数，对汇率使用 4 位小数。当汇率被反转时，使用 10 位小数。
- 汇率可以以[数量报价或价格报价](#报价方式)显示。
- 账目中的金额尽可能使用账目中自带的汇率进行换算。

## 查看汇率

可用的汇率位于 `视图 > 常规数据 > 货币`。它提供了 50 多种货币组合，例如 EUR/USD。这些汇率取自[欧洲中央银行](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)（ECB），可追溯至 1999 年欧元进入金融市场之时。它们实际上是参考汇率，很可能与你的券商或银行所用的实际成交汇率略有差异。

!!! Note

    这里只能显示图表，没有数值数据。图表的右键菜单另见[此处说明](../../view/securities/all-securities.md#chart-menu)。

!!! Note

    你可以在[欧元外汇参考汇率](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)网页上下载包含所有历史汇率（可追溯至 1999 年）的 CSV 文件；向下滚动至时间序列即可。

## 报价方式

汇率可以以数量报价或价格报价显示。该设置可在 `帮助 > 首选项 > 显示` 中更改。

!!! Note

    间接报价（数量报价）表示买入或卖出一单位本币所需的外币数量。本币的价格以外币表示。对欧洲共同体的居民而言，报价 EUR/USD = 1.0370 属于间接报价。
    在直接报价（价格报价）中，外币是基准货币，本币是对应货币。对欧洲共同体的居民而言，报价 USD/EUR = 0.9643 属于直接报价。

欧元区、英国、澳大利亚和新西兰主要使用数量报价，而其他地区则常用价格报价，例如瑞士。（来源：[Wikipedia](https://en.wikipedia.org/wiki/Exchange_rate)）

!!! example "示例"
    数量报价：EUR/USD 1.1232

    "一欧元等于 1.1232 美元。"

    价格报价：USD/EUR 0.89

    "一美元等于 0.89 欧元。"

## 货币转换器

`视图 > 常规数据 > 货币` 下的第二个标签页打开货币转换器。借助此工具，你可以把任意金额从基准货币换算为某个指定日期的对应货币，并查看 Portfolio Performance 用于换算的汇率。

在外汇（forex）市场，货币对通常写作 XXX/YYY，其中 XXX 为基准货币。基准货币 XXX 的一个单位等于对应货币的 YYY 个单位。例如，2025 年 2 月 13 日的汇率 EUR/USD = 1.0370 意味着 1 EUR 等于 1.0370 USD。

既然 EUR/USD = 1.0370，那么 USD/EUR = 0.9643。你更偏好哪种报价方式取决于你的本币以及你偏好乘法还是除法。Portfolio Performance 默认采用数量报价。

点击日期字段下方的 `切换货币` 按钮即可显示两种报价。

示例：阿联酋迪拉姆（AED）先换算为美元，再换算为欧元。

## Portfolio Performance 对汇率的加权

当多个来源提供同一货币对的报价时，Portfolio Performance 使用**权重最低**的汇率。

| 来源 | 权重 |
|---|---|
| 自定义汇率 | 1 |
| 欧洲中央银行的汇率 | 2 |
| 反转汇率（倒数汇率） | +2 |
| 汇率链 | +1 |

这些权重确保自定义汇率优先于欧洲中央银行的汇率。另一方面，欧洲中央银行的汇率优先于自定义汇率的倒数。直接汇率优先于导致同一换算的汇率链。

## 欧洲中央银行的参考汇率

Portfolio Performance 启动时会自动加载[欧洲中央银行的参考汇率](https://www.ecb.europa.eu/stats/exchange/eurofxref/html/index.en.html)，因此从美元到日元、英镑和瑞士法郎等主要货币的汇率都已知。

根据欧洲中央银行的网页，汇率约在 16:00 更新：

> 参考汇率通常在每个工作日约 16:00 CET 更新，TARGET 关闭日除外。它们基于欧元区中央银行之间约 14:15 CET 进行的每日协调程序。（来源：[欧洲中央银行](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)）

## 自定义汇率

自定义汇率本质上就是证券，除了自身货币之外还有一个目标货币。这些报价用于换算金额。汇率可以按照[历史报价](../../how-to/downloading-historical-prices/index.md)的相同方式加载，例如通过 Yahoo Finance 或 CSV 导入。

使用对话框 `证券 > 新建汇率...` 创建自定义汇率。

除基准货币之外，还需填写汇率的目标货币。

### 通过 Yahoo Finance 加载汇率

要通过 **Yahoo Finance** 加载汇率，使用由基准货币和目标货币组成、后缀为 **=X** 的符号。将 EUR 换算为越南盾（VND）的符号是 `EURVND=X`。

### 通过 CSV 文件导入汇率

或者可以通过 CSV 导入汇率：`文件 > 导入... > CSV 文件`。EUR 到 VND 的汇率 CSV 文件可以在 Google Sheets 中用 `GOOGLEFINANCE` 函数针对货币对 `CURRENCY:EURVND` 生成，例如过去一年的数据。

将 Google Sheets 文件下载为 CSV，然后用常规的 CSV 导入功能导入 Portfolio Performance。
