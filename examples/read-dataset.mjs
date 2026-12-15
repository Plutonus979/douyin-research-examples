// Read up to ten rows from an existing Apify Dataset, or print a fictional fixture.
import { readFile } from "node:fs/promises";

const [option, dataset, ...extra] = process.argv.slice(2);
if (option === undefined) {
  process.stdout.write(await readFile(new URL("../synthetic/dataset.json", import.meta.url), "utf8"));
} else {
  if (option !== "--dataset" || !/^[A-Za-z0-9]+$/.test(dataset ?? "") || extra.length) {
    console.error("Usage: node examples/read-dataset.mjs [--dataset DATASET_ID]");
    process.exit(2);
  }
  const token = process.env.APIFY_TOKEN;
  if (!token) {
    console.error("Set APIFY_TOKEN privately to read your Dataset.");
    process.exit(2);
  }
  try {
    const response = await fetch(`https://api.apify.com/v2/datasets/${dataset}/items?limit=10`, {
      headers: { Authorization: `Bearer ${token}` },
      redirect: "error",
      signal: AbortSignal.timeout(15000),
    });
    if (!response.ok) {
      console.error(`Apify Dataset read failed (HTTP ${response.status}).`);
      process.exitCode = 1;
    } else {
      console.log(JSON.stringify(await response.json(), null, 2));
    }
  } catch {
    console.error("Could not read JSON from the Apify Dataset.");
    process.exitCode = 1;
  }
}
