---
name: search-console-tracking
description: Measure whether SEO fixes worked by comparing Google Search Console exports before and after a change (clicks, impressions, CTR, position by page or query), with no API keys. Also finds next opportunities (high impressions at positions 4 to 15) and sets up a change log. Use for "did our SEO changes work", "track clicks after the fix", "compare Search Console periods" or reporting to clients.
---

# Search Console Tracking (before vs after)

Prove or disprove that a change moved search performance, using the CSV files Search Console exports.

## Steps

1. **Get the data.** Ask the user for either:
   - Two exports of the same report (Performance → Search results → Pages or Queries → Export): one for the period **before** the change and one of equal length **after** it; or
   - One export made with **Date → Compare**.
   If a Search Console MCP server or connector is available and the user approves, you may pull the same data from it instead.
2. **Run the comparison.**
   ```bash
   python3 scripts/gsc_compare.py before.csv after.csv [--filter /blog/] [--min-impressions 50]
   python3 scripts/gsc_compare.py compare-export.csv
   ```
   CSV files may sit inside the zip Search Console downloads (`Pages.csv`, `Queries.csv`); unzip first.
3. **Interpret** using `references/search-console-and-bing.md`:
   - Clicks up with flat impressions → CTR improved (title/snippet).
   - Impressions up → rankings or coverage improved.
   - Note seasonality, campaigns and Google updates in the same window.
   - Judge after 2 to 4 weeks; data lags about two days.
4. **Next round.** From the "Opportunities" table, pick the top 3 to 5 pages and suggest specific on-page fixes (title, intro answer, internal links) from `references/on-page-seo-checklist.md`.
5. **Change log.** Give the user a simple log to keep: date, URLs, what changed, expected effect, result date.

## Output

- Before/after totals, biggest gains and losses, opportunities (from the script).
- A plain-language verdict: worked / unclear / didn't work, and why.
- Next 3 to 5 actions.

## Rules

- Correlation is not proof. Say what else could explain the change.
- Compare equal-length periods covering the same weekdays.
- Never fabricate numbers. If the user has no exports yet, tell them exactly how to make them.
