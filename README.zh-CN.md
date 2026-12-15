# Plutonus 抖音调研示例

打开双语演示，无需注册，即可体验防晒营销案例。先比较真实汇总数据，再用 9 条模拟作品练习按关键词、达人或章节文字筛选，明确撰写创意简报前需要回看的内容。[打开互动演示](https://douyin.plutonus.tech/Douyin-Interactive-Demo?lang=zh-CN)

[English](README.md) · [案例概览与 30 秒视频](https://douyin.plutonus.tech/?lang=zh-CN#video) · [可打印简报](https://douyin.plutonus.tech/Douyin-Creative-Brief.pdf) · [每周复盘](WEEKLY.md)

## 离线体验

解压[离线样本包](https://douyin.plutonus.tech/douyin-campaign-sample.zip)，将文件保留在同一目录，再用浏览器打开 `RESEARCH_REPORT.html`。压缩包内附有说明。练习导出为模拟数据。汇总 CSV 和 JSON 记录真实观察的统计结果及来源。

## 读取已有的 Apify Dataset

不带参数运行任一示例，即可打印一份模拟响应。需要 Node.js 22+ 或 Python 3，无需安装其他软件包。

```sh
node examples/read-dataset.mjs
python3 examples/read-dataset.py
```

如需读取有权访问的已完成运行结果，请提供 `--dataset DATASET_ID`，并通过环境变量 `APIFY_TOKEN` 提供自己的 Apify 令牌。每个示例发出一次带身份验证的 GET 请求，最多读取 10 条。请妥善保管凭据和结果。[Apify Dataset API](https://docs.apify.com/api/v2/dataset-items-get)

## 准备实际搜索

在 Apify 工具页确认账户权限和当前价格，然后按品类修改[示例输入](examples/input.json)。如需将标准化作品数据接入看板，可使用[仅基础数据输入](examples/raw-input.json)，关闭达人主页和合集补充、研究文件及媒体下载。[抖音搜索工具](https://apify.com/plutonus/douyin-scraper) · [输入文档](https://apify.com/plutonus/douyin-scraper/input-schema) · [价格](https://apify.com/plutonus/douyin-scraper/pricing)

如需用 AI 助手查看已有运行结果，请参阅 [Apify MCP 指南](MCP.md)。

[在 X 上关注 Plutonus Studio](https://x.com/plutonusstudio)
