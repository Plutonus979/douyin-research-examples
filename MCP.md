# Review Douyin search results with Apify MCP · 用 Apify MCP 查看抖音搜索结果

Choose a research question on the website and copy a prompt. Use the Agent Skill to turn authorized exports or an existing run into a brief. [AI prompts](https://douyin.plutonus.tech/?lang=en#agent) · [Agent Skill](skills/douyin-research/SKILL.md)

在网站选择调研问题并复制提示词。用 Agent Skill 根据获准使用的导出数据或已有运行结果撰写简报。[AI 提示词](https://douyin.plutonus.tech/?lang=zh-CN#agent) · [Agent Skill](skills/douyin-research/SKILL.md)

## Connect to read an existing run · 连接并读取已有运行

Import `mcp.json` in a compatible client, or add the HTTPS endpoint below. Sign in through your client with your own Apify account. Keep tokens and storage identifiers private. [MCP configuration](mcp.json) · [Apify MCP documentation](https://docs.apify.com/mcp)

在兼容的客户端中导入 `mcp.json`，或添加下方的 HTTPS 地址。通过客户端登录自己的 Apify 账户，妥善保管令牌和存储标识。[MCP 配置](mcp.json) · [Apify MCP 文档](https://docs.apify.com/mcp)

```text
https://mcp.apify.com?tools=get-actor-run,get-dataset-items,get-key-value-store-record
```

1. Provide the ID of a completed run you are entitled to read. Use `get-actor-run` to retrieve its status and storage identifiers.\
   提供有权读取且已完成的运行 ID，用 `get-actor-run` 获取状态和存储标识。
2. Use `get-dataset-items` with its Dataset ID. Ask for a finite page and state how much of the result the brief covers.\
   用数据集 ID 调用 `get-dataset-items`，指定每页条数，并在简报中注明实际查看的范围。
3. If you need the run summary, read the `OUTPUT` record in that run's default key-value store. Check the output documentation for available files.\
   如需运行摘要，在该次运行的默认键值存储中读取 `OUTPUT`。可用文件见输出文档。[Actor output documentation / Actor 输出文档](https://apify.com/plutonus/douyin-scraper/output-schema)

> Review up to ten records from the completed run I provided. Pick two clips worth checking for a commuter sunscreen brief. Cite the available caption or chapter text, identify any missing context, and mark your proposed shots as ideas to test.

> 查看我提供的已完成运行中的最多十条记录，为通勤防晒简报挑选两条值得回看的作品。引用可用的文案或章节文字，指出缺失的背景，并将拟议的镜头标为待验证创意。

This configuration reads existing runs. To start a fresh search, check the Actor's current inputs, account requirements and pricing. To practice without an account, use the fictional records in the sunscreen demo. [Douyin Scraper](https://apify.com/plutonus/douyin-scraper) · [Sunscreen practice](https://douyin.plutonus.tech/Douyin-Interactive-Demo?lang=en#practice)

此配置用于读取已有运行。发起新搜索前，请核对 Actor 的当前输入要求、账户资格和价格。无需账户即可用防晒演示中的模拟记录练习。[抖音搜索工具](https://apify.com/plutonus/douyin-scraper) · [防晒练习](https://douyin.plutonus.tech/Douyin-Interactive-Demo?lang=zh-CN#practice)
