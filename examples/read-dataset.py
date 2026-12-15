"""Read up to ten rows from an existing Apify Dataset, or print a fictional fixture."""

import argparse
import json
import os
import re
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener


class DirectRequest(HTTPRedirectHandler):
    """Keep the Apify token on the original request."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--dataset", metavar="DATASET_ID")
    args = parser.parse_args()
    if args.dataset is None:
        fixture = Path(__file__).resolve().parent.parent / "synthetic" / "dataset.json"
        print(fixture.read_text(encoding="utf-8"), end="")
        return

    if not re.fullmatch(r"[A-Za-z0-9]+", args.dataset):
        parser.error("Use the Dataset ID from Apify Console.")
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        parser.error("Set APIFY_TOKEN privately to read your Dataset.")

    request = Request(
        f"https://api.apify.com/v2/datasets/{args.dataset}/items?limit=10",
        headers={"Authorization": f"Bearer {token}"},
    )
    try:
        with build_opener(DirectRequest()).open(request, timeout=15) as response:
            rows = json.load(response)
    except HTTPError as error:
        raise SystemExit(f"Apify Dataset read failed (HTTP {error.code}).") from None
    except (URLError, TimeoutError, ValueError):
        raise SystemExit("Could not read JSON from the Apify Dataset.") from None
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
