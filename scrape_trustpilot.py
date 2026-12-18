#!/usr/bin/env python3
"""Scrape Trustpilot company reviews & 1-3 star pain signals via devil_port369-owner/trustpilot-reviews."""
import argparse
import csv
import json
import os
import sys
from apify_client import ApifyClient

ACTOR_ID = "devil_port369-owner/trustpilot-reviews"


def main() -> int:
    parser = argparse.ArgumentParser(description="Scrape Trustpilot reviews & competitor complaints without an API key.")
    parser.add_argument("--domains", nargs="+", required=True, help="Company domains or Trustpilot URLs")
    parser.add_argument("--stars", nargs="*", type=int, help="Filter by star ratings (e.g. --stars 1 2 3)")
    parser.add_argument("--max-reviews", type=int, default=100, help="Max reviews per company (default: 100)")
    parser.add_argument("--verified-only", action="store_true", help="Only verified reviews")
    parser.add_argument("--analyze", action="store_true", help="Enable built-in sentiment analysis")
    parser.add_argument("--out", default="trustpilot_reviews.csv", help="Output CSV/JSON path")
    args = parser.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    run_input = {
        "mode": "companyReviews",
        "companyUrls": args.domains,
        "maxReviews": args.max_reviews,
        "sort": "recency",
        "verifiedOnly": args.verified_only,
        "includeBusinessProfile": True,
        "analyzeReviews": args.analyze,
    }
    if args.stars:
        run_input["stars"] = args.stars

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    if args.out.lower().endswith(".json"):
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(items, f, indent=2)
    elif items:
        keys = sorted({k for row in items for k in row.keys()})
        with open(args.out, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys)
            w.writeheader()
            for row in items:
                w.writerow({k: json.dumps(v) if isinstance(v, (dict, list)) else v for k, v in row.items()})

    print(f"Exported {len(items)} Trustpilot records -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
