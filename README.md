# Plutonus Douyin Research Examples

Try a bilingual, signup-free walkthrough of a sunscreen campaign. Compare observed aggregate counts, then use nine fictional posts to practice filtering by keyword, creator, or chapter text. Use the results to frame what to review before writing a creative brief. [Open the interactive demo](https://douyin.plutonus.tech/Douyin-Interactive-Demo?lang=en)

[简体中文](README.zh-CN.md) · [Campaign overview and 30-second video](https://douyin.plutonus.tech/?lang=en#video) · [Printable brief](https://douyin.plutonus.tech/Douyin-Creative-Brief.pdf) · [Editorial workflow](WEEKLY.md)

## Work offline

Extract the [offline sample ZIP](https://douyin.plutonus.tech/douyin-campaign-sample.zip), keep the extracted files together, and open `RESEARCH_REPORT.html` in your browser. The archive includes a README. Practice exports contain fictional examples. The aggregate CSV and JSON contain the observed totals and their provenance.

## Read an existing Apify Dataset

Run either example with no arguments to print a fictional response. Use Node.js 22+ or Python 3. No extra packages are required.

```sh
node examples/read-dataset.mjs
python3 examples/read-dataset.py
```

To read your own existing Dataset, supply `--dataset DATASET_ID` and provide your Apify token in the `APIFY_TOKEN` environment variable. Each example performs a single authenticated GET and outputs up to ten records. Choose a Dataset from a completed run you have permission to access. Keep your credentials and results private. [Apify Dataset API](https://docs.apify.com/api/v2/dataset-items-get)

## Prepare your own search

Open the Actor on Apify, confirm access and current pricing, and adjust the [example input](examples/input.json) to your category. To collect standardized post data for a dashboard, use the [Raw Data Only input](examples/raw-input.json). It disables creator profiles and collections, research files, and media downloads. [Douyin Scraper](https://apify.com/plutonus/douyin-scraper) · [Input documentation](https://apify.com/plutonus/douyin-scraper/input-schema) · [Pricing](https://apify.com/plutonus/douyin-scraper/pricing)

Use the [Apify MCP guide](MCP.md) to review an existing run with an AI assistant.

[Plutonus Studio on X](https://x.com/plutonusstudio)
