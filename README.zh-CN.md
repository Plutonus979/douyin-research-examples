# 抖音关键词搜索与调研

用抖音搜索结果筛选达人，把反复出现的问题整理为售后常见问题，或确定产品测试和内容选题。按关键词搜索，在不同行业中查看作品文案、互动数据、达人资料及已有的视频章节。

[打开浏览器演示，无需注册](https://douyin.plutonus.tech/?lang=zh-CN) · [English](README.md)

## 四个调研案例

| 案例 | 可用于 |
| --- | --- |
| [家用意式咖啡机](https://douyin.plutonus.tech/research/home-espresso/?lang=zh-CN) | 筛选多次在作品中提到意式咖啡技巧的达人，再回看原片。 |
| [冬季空调制热](https://douyin.plutonus.tech/research/winter-heating/?lang=zh-CN) | 排定制热常见问题的优先级，标记需由技术团队核实的说法。 |
| [扫地机器人](https://douyin.plutonus.tech/research/robot-vacuums/?lang=zh-CN) | 围绕门槛、毛发缠绕和基站清洁安排可重复的产品测试。 |
| [防晒](https://douyin.plutonus.tech/research/sunscreen/?lang=zh-CN) | 对比文案和章节的命中结果，找到更多关于补涂的作品。 |

四个案例均公布了注明观察日期的真实搜索样本汇总。24 秒操作演示提供英文和简体中文版，使用扫地机器人模拟数据，在章节标题中查找「门槛」并导出两条作品。[观看操作演示](https://douyin.plutonus.tech/?lang=zh-CN#video)

## 仅基础数据（Raw Data Only）

用「仅基础数据」配置将结果接入现有看板、表格或分析流程。数据按作品标准化、去重，并保留实际命中的搜索词。配置关闭达人主页及合集信息补充、研究文件和媒体下载。搜索结果已有的字段仍可能保留。[仅基础数据输入](examples/raw-input.json) · [在网站复制配置](https://douyin.plutonus.tech/?lang=zh-CN#raw)

## 运行搜索

- **Apify Actor**。使用符合条件的 Apify 账户，通过网页控制台、已保存的任务或 API 运行。调用 API 需要 Apify 令牌。调整调研输入，核对本次运行的按事件计费条款，并在启动前设置最高费用。符合条件的非付费账户可按标准费率进行有限次数的试用。[采集工具](https://apify.com/plutonus/douyin-scraper) · [调研输入](examples/input.json) · [输入文档](https://apify.com/plutonus/douyin-scraper/input-schema) · [Apify 价格](https://apify.com/plutonus/douyin-scraper/pricing)
- **x402 直连接口**。使用兼容 x402 的客户端及持有 Base 链 USDC 的钱包直接付款，无需 Plutonus 或 Apify 账户。签名前可先获取无签名报价，核对交易条款。报价既不预留容量，也不保证购买请求会被受理。[客户端指南与价格](https://x402.plutonus.tech/v1/douyin/client-guide.md#pricing) · [OpenAPI](https://x402.plutonus.tech/v1/douyin/openapi.json)

## Python 和 JavaScript 快速上手

不带参数运行任一示例，即可打印一份模拟响应。需要 Node.js 22+ 或 Python 3，无需安装其他软件包。

```sh
node examples/read-dataset.mjs
python3 examples/read-dataset.py
```

如需读取有权访问的已完成运行结果，请提供 `--dataset DATASET_ID`，并通过环境变量 `APIFY_TOKEN` 提供自己的 Apify 令牌。每个示例发出一次带身份验证的 GET 请求，最多读取 10 条。请妥善保管凭据和结果。[Apify Dataset API](https://docs.apify.com/api/v2/dataset-items-get)

## 使用 AI 助手

网站用中英双语提供可复制的提示词，支持分析已有导出数据、通过已授权的 Apify 连接运行搜索，或使用兼容的 x402 客户端。MCP 只读指南说明如何让助手读取已有的 Apify 运行结果。可以使用 Agent Skill 根据获准使用的素材撰写简报。[复制 AI 提示词](https://douyin.plutonus.tech/?lang=zh-CN#agent) · [Apify MCP 指南](MCP.md) · [Agent Skill](skills/douyin-research/SKILL.md)

## 防晒练习与离线体验

历史防晒营销案例包含真实汇总数据和 9 条模拟作品，可练习按关键词、达人或章节文字筛选。离线使用时，解压样本包，将文件保留在同一目录，再用浏览器打开 `RESEARCH_REPORT.html`。练习导出为模拟数据，汇总 CSV 和 JSON 则记录真实观察的统计结果及来源。[互动练习](https://douyin.plutonus.tech/Douyin-Interactive-Demo?lang=zh-CN#practice) · [离线样本包](https://douyin.plutonus.tech/douyin-campaign-sample.zip) · [调研工作表（PDF）](https://douyin.plutonus.tech/Douyin-Creative-Brief.pdf) · [每周复盘](WEEKLY.md)

[在 X 上关注 Plutonus Studio](https://x.com/plutonusstudio)
