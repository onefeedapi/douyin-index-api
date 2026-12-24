# 抖音巨量算数关键词热度趋势与关联词 API · Douyin keyword trends and related terms API

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=readme_zh&capability=douyin.index.keywords.history) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=readme_en&capability=douyin.index.keywords.history) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=readme_en)

| 中文接口文档 | API reference |
|---|---|
| [抖音巨量算数关键词热度趋势](https://onefeedapi.com/zh/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=reference_zh) | [Douyin trend-index keyword trends](https://onefeedapi.com/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=reference_en) |
| [抖音巨量算数关联词](https://onefeedapi.com/zh/apis/douyin/index/keywords/related/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=reference_zh) | [Douyin trend-index related keywords](https://onefeedapi.com/apis/douyin/index/keywords/related/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=reference_en) |

把巨量算数的每日搜索指数、综合指数和搜索指数日涨跌幅导出为 CSV。可在一次历史查询中比较 1–5 个词，也能单独查询一个词的周关联词。指数是热度分值，不能当作搜索次数。

[中文文档](https://onefeedapi.com/zh/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api) · [Daily history](https://onefeedapi.com/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api) · [Related terms](https://onefeedapi.com/apis/douyin/index/keywords/related/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api)

<!-- task-install -->

## 对齐日期再比较热度 · Compare keywords on shared dates

[查看技能说明 · Review instructions](https://github.com/onefeedapi/skills/tree/main/douyin-keyword-index)

```sh
npx skills add onefeedapi/skills --skill douyin-keyword-index
```

只用样本。词 A 在周一、周二指数为 90、110，词 B 仅周二为 105。只比较周二，不把缺失值补成零。

A scores 90 on Monday and 110 on Tuesday. B has only a Tuesday observation of 105. Compare Tuesday only. The five-point gap is an index difference.

<details>
<summary>其他任务 · Choose one command</summary>

[抖音巨量算数关联词选题 · douyin-related-keywords](https://github.com/onefeedapi/skills/tree/main/douyin-related-keywords)

`npx skills add onefeedapi/skills --skill douyin-related-keywords`

[巨量算数关键词人群 TGI · douyin-keyword-tgi](https://github.com/onefeedapi/skills/tree/main/douyin-keyword-tgi)

`npx skills add onefeedapi/skills --skill douyin-keyword-tgi`

</details>

<!-- /task-install -->

## Offline demo · 免费离线运行

Python 3.9+ with synthetic data. No network or key required.

```sh
git clone https://github.com/onefeedapi/douyin-index-api.git
cd douyin-index-api
python3 report.py
python3 -m unittest
```

| 关键词 | 日期 | 搜索指数 | 综合指数 | 日涨跌幅 |
|---|---|---:|---:|---:|
| 咖啡 | 2026-09-01 | 120 | 85 | |
| 咖啡 | 2026-09-02 | 150 | 87 | +25% |
| 咖啡 | 2026-09-03 | | 90 | |

Daily change compares consecutive calendar days within each keyword. Missing values and zero denominators leave the change blank. Dates follow China time (UTC+8). Use `python3 report.py --input response.json` to convert a saved history response. Add `--related` for a saved related-term response.

## Live queries · 可选付费查询

Install the [OneFeedAPI SDK](https://github.com/onefeedapi/onefeedapi-python) and set ONEFEED_API_KEY in your local secret manager. Review [pricing](https://onefeedapi.com/pricing/) first. Each command below makes a separate request, capped at USD 0.02. Successful empty pages may use credits. Failed requests are free.

```sh
python3 -m pip install onefeedapi
python3 report.py --live '咖啡,茶' --since 2026-09-01 --until 2026-09-30 --max-price 0.02 > daily.csv
python3 report.py --related --live '咖啡' --until 2026-09-27 --max-price 0.02 > related.csv
```

历史查询包含起止日。每个词最多 50 个字符，用英文逗号分隔。未收录的词可能缺席。关联词取截至指定日期最近一个完整周。两条查询分别计费，重复运行会发起新请求。账单信息输出到标准错误，方便单独保存 CSV。

**[巨量算数关键词趋势](https://onefeedapi.com/zh/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=field_note)**

如果周一指数为 80、周三为 100，中间缺一天，就不能把 25% 标成周三的日涨幅。

Leave daily change blank when the previous calendar day is missing.
