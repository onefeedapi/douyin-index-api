# 抖音巨量算数关键词热度趋势与关联词 API

[English](README.en.md) · [OneFeedAPI](README.md)

比较咖啡和茶的搜索趋势时，用相同日期范围，按关键词分别计算日变化。样例中咖啡指数从 120 升到 150，日增幅为 25%。第三天缺值，不能记成下跌 100%。

<!-- task-install -->

## 对齐日期再比较热度

[查看技能说明](https://github.com/onefeedapi/skills/tree/main/douyin-keyword-index)

```sh
npx skills add onefeedapi/skills --skill douyin-keyword-index
```

只用样本。词 A 在周一、周二指数为 90、110，词 B 仅周二为 105。只比较周二，不把缺失值补成零。

<details>
<summary>其他任务，按需选择一条命令</summary>

[抖音巨量算数关联词选题](https://github.com/onefeedapi/skills/tree/main/douyin-related-keywords)

`npx skills add onefeedapi/skills --skill douyin-related-keywords`

[巨量算数关键词人群 TGI](https://github.com/onefeedapi/skills/tree/main/douyin-keyword-tgi)

`npx skills add onefeedapi/skills --skill douyin-keyword-tgi`

</details>

<!-- /task-install -->

## 示例与结果核对

在仓库根目录运行。
```sh
python3 report.py
```
以下是 [样例输入](sample.json) 中的第一条记录。
```json
{
  "keyword": "咖啡",
  "points": [
    {
      "date": "2026-09-01T00:00:00Z",
      "search_index": 120,
      "composite_index": 85
    },
    {
      "date": "2026-09-02T00:00:00Z",
      "search_index": 150,
      "composite_index": 87
    },
    {
      "date": "2026-09-03T00:00:00Z",
      "search_index": null,
      "composite_index": 90
    }
  ]
}
```

```csv
keyword,date,search_index,composite_index,day_change_pct
咖啡,2026-09-01,120,85,
咖啡,2026-09-02,150,87,25.0
咖啡,2026-09-03,,90,
```
查趋势时同时给起止日期。关联词查询只传一个词和截止日期。

## 相关接口与参数

- [抖音巨量算数关键词热度趋势](https://onefeedapi.com/zh/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=reference_zh)
- [抖音巨量算数关联词](https://onefeedapi.com/zh/apis/douyin/index/keywords/related/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=guide_zh&capability=douyin.index.keywords.history) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=guide_zh)
