# Douyin keyword trends and related terms API

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

Use identical dates for coffee and tea and calculate changes within each series. Coffee moves from 120 to 150, a 25% gain. Leave day three blank because a missing reading gives no evidence of a decline.

<!-- task-install -->

## Compare keywords on shared dates

[Review instructions](https://github.com/onefeedapi/skills/tree/main/douyin-keyword-index)

```sh
npx skills add onefeedapi/skills --skill douyin-keyword-index
```

A scores 90 on Monday and 110 on Tuesday. B has only a Tuesday observation of 105. Compare Tuesday only. The five-point gap is an index difference.

<details>
<summary>Other tasks — choose one command</summary>

[douyin-related-keywords](https://github.com/onefeedapi/skills/tree/main/douyin-related-keywords)

`npx skills add onefeedapi/skills --skill douyin-related-keywords`

[douyin-keyword-tgi](https://github.com/onefeedapi/skills/tree/main/douyin-keyword-tgi)

`npx skills add onefeedapi/skills --skill douyin-keyword-tgi`

</details>

<!-- /task-install -->

## Try the example and check the result

Run from the repository root.
```sh
python3 report.py
```
First record from the [input fixture](sample.json).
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
Supply both dates for a trend. Related terms take one keyword and an end date.

## Endpoint reference

- [Douyin trend-index keyword trends](https://onefeedapi.com/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=reference_en)
- [Douyin trend-index related keywords](https://onefeedapi.com/apis/douyin/index/keywords/related/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=guide_en&capability=douyin.index.keywords.history) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=douyin-index-api&utm_content=guide_en)
