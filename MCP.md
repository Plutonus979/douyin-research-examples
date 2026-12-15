# Use Apify MCP for a Douyin brief

Try the [browser demo](https://douyin.plutonus.tech/Douyin-Interactive-Demo) to rehearse with fictional examples. The [Agent Skill](skills/douyin-research/SKILL.md) helps turn authorized material into a brief.

## Connect to read an existing run

Import [mcp.json](mcp.json) in a compatible client, or add the HTTPS endpoint below. Sign in through your client and use your own Apify access. Keep tokens and storage identifiers private. [Apify MCP documentation](https://docs.apify.com/mcp)

```text
https://mcp.apify.com?tools=get-actor-run,get-dataset-items,get-key-value-store-record
```

1. Provide the ID of a completed run you are entitled to read. Use `get-actor-run` to retrieve its status and storage identifiers.
2. Use `get-dataset-items` with its Dataset ID. Ask for a finite page and state how much of the result the brief covers.
3. If you need the run summary, read the `OUTPUT` record in that run's default key-value store. Refer to the current Actor output documentation for available files. [Actor output documentation](https://apify.com/plutonus/douyin-scraper/output-schema)

> Review up to ten records from the completed run I provided. Pick two clips worth checking for a commuter sunscreen brief. Cite the available caption or chapter text, identify any missing context, and mark your proposed shots as ideas to test.

For a fresh search, use the Actor's Apify page to check the current inputs, access, and pricing. [Douyin Scraper](https://apify.com/plutonus/douyin-scraper)
