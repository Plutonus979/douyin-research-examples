# Douyin keyword search and research

Shortlist creators, turn recurring questions into support FAQs, or choose product tests and content topics from Douyin search results. Search by keyword and review captions, engagement, creator details and available video chapters across categories.

[Explore the browser demo, no signup required](https://douyin.plutonus.tech/?lang=en) · [简体中文](README.zh-CN.md)

## Four research studies

| Study | What you can do |
| --- | --- |
| [Home espresso](https://douyin.plutonus.tech/research/home-espresso/?lang=en) | Shortlist creators whose posts repeatedly mention espresso techniques, then review the original footage. |
| [Winter heating](https://douyin.plutonus.tech/research/winter-heating/?lang=en) | Prioritize air-conditioning FAQ topics and flag claims for technical verification. |
| [Robot vacuums](https://douyin.plutonus.tech/research/robot-vacuums/?lang=en) | Choose repeatable product tests for thresholds, hair tangles and dock cleaning. |
| [Sunscreen](https://douyin.plutonus.tech/research/sunscreen/?lang=en) | Compare caption and chapter matches to find more examples about reapplication. |

These studies publish observed aggregates from dated search samples. The 24-second walkthrough is available in English and Simplified Chinese. It uses fictional robot vacuum records to find 门槛 (door thresholds) in chapter titles and export two posts. [Watch the walkthrough](https://douyin.plutonus.tech/?lang=en#video)

## Raw Data Only

Use the Raw Data Only preset to feed an existing dashboard, spreadsheet or analysis pipeline. It returns normalized, deduplicated post rows with observed keyword matches. The preset turns off creator profile and collection enrichment, research files and media downloads. Fields already present in search results can still appear. [Raw Data Only input](examples/raw-input.json) · [Copy the preset on the website](https://douyin.plutonus.tech/?lang=en#raw)

## Run a search

- **Apify Actor**. Use the web console, a saved task or the API with an eligible Apify account. API calls require an Apify token. Edit the research input, check the run's current pay-per-event terms and set a maximum charge before starting. Eligible non-paying accounts can use limited trials at standard rates. [Actor](https://apify.com/plutonus/douyin-scraper) · [Research input](examples/input.json) · [Input documentation](https://apify.com/plutonus/douyin-scraper/input-schema) · [Apify pricing](https://apify.com/plutonus/douyin-scraper/pricing)
- **Direct x402 API**. Use a compatible x402 client and wallet with USDC on Base to pay directly without a Plutonus or Apify account. Request an unsigned quote to review the terms before signing. Quotes neither reserve capacity nor guarantee purchase acceptance. [Client guide and pricing](https://x402.plutonus.tech/v1/douyin/client-guide.md#pricing) · [OpenAPI](https://x402.plutonus.tech/v1/douyin/openapi.json)

## Python and JavaScript quickstart

Run either example with no arguments to print a fictional response. Use Node.js 22+ or Python 3. No extra packages are required.

```sh
node examples/read-dataset.mjs
python3 examples/read-dataset.py
```

To read your own existing Dataset, supply `--dataset DATASET_ID` and provide your Apify token in the `APIFY_TOKEN` environment variable. Each example performs a single authenticated GET and outputs up to ten records. Choose a Dataset from a completed run you have permission to access. Keep your credentials and results private. [Apify Dataset API](https://docs.apify.com/api/v2/dataset-items-get)

## Use an AI assistant

Copy a bilingual prompt for your own export, an authorized Apify connection or a compatible x402 client. The read-only MCP guide shows how to give an assistant access to an existing Apify run. Use the Agent Skill to draft a brief from authorized material. [Copy an AI prompt](https://douyin.plutonus.tech/?lang=en#agent) · [Apify MCP guide](MCP.md) · [Agent Skill](skills/douyin-research/SKILL.md)

## Sunscreen practice and offline access

The historical sunscreen campaign example pairs observed aggregate counts with nine fictional posts for practicing filters by keyword, creator or chapter text. To work offline, extract the sample ZIP, keep its files together and open `RESEARCH_REPORT.html` in your browser. Practice exports are fictional. The aggregate CSV and JSON record observed totals and their provenance. [Interactive practice](https://douyin.plutonus.tech/Douyin-Interactive-Demo?lang=en#practice) · [Offline sample ZIP](https://douyin.plutonus.tech/douyin-campaign-sample.zip) · [Research worksheet (PDF)](https://douyin.plutonus.tech/Douyin-Creative-Brief.pdf) · [Editorial workflow](WEEKLY.md)

[Plutonus Studio on X](https://x.com/plutonusstudio)
