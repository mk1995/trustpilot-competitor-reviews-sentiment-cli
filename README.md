# Trustpilot Competitor Reviews & Sentiment Monitor (Python CLI)

Extract verified Trustpilot customer reviews, TrustScores, 1–3 star competitor complaints, and optional AI sentiment reports with **no Trustpilot API key required**.

Powered by **[Trustpilot Reviews & Sentiment Scraper](https://apify.com/devil_port369-owner/trustpilot-reviews)** (`From $0.99 / 1,000 reviews`).

---

## Use Cases
* **Competitor Pain & Switching-Intent Triggers:** Pull recent 1–3 star complaints for competing SaaS/service brands to power outbound messaging and battlecards.
* **Voice-of-Customer (VoC) & Sentiment Analytics:** Export structured reviews into CSV/JSON or enable `--analyze` for automated theme & sentiment summaries.
* **Reputation Monitoring:** Track verified reviews, star ratings, and owner replies across multiple domains on a schedule.

---

## Quickstart

```bash
pip install -r requirements.txt
export APIFY_TOKEN="your_apify_api_token"

# Pull recent 1-3 star complaints for competitor domains
python scrape_trustpilot.py   --domains www.apify.com   --stars 1 2 3   --max-reviews 100   --out competitor_pain_reviews.csv
```

### Hosted 1-Click Apify Tasks
* [Monitor Competitor 1-3 Star Trustpilot Reviews](https://apify.com/devil_port369-owner/trustpilot-competitor-negative-reviews-monitor)
* [Export Trustpilot Company Reviews & Sentiment to CSV](https://apify.com/devil_port369-owner/trustpilot-company-reviews-sentiment-export)

### Apify MCP Server Config

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com/?tools=devil_port369-owner/trustpilot-reviews"
    }
  }
}
```

MIT License.
