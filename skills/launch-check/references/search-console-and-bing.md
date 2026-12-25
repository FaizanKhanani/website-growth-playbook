# Google Search Console and Bing Webmaster Tools: Setup and Tracking Fixes

> Last reviewed: December 2026 · Main sources: [Search Console Help](https://support.google.com/webmasters), [Bing Webmaster Tools](https://www.bing.com/webmasters/help), [IndexNow documentation](https://www.indexnow.org/documentation)

These two free dashboards are how search engines talk to you. They tell you what is indexed, what is broken and which queries bring clicks. Bing matters beyond Bing itself: its index also feeds other search and assistant products, and its tools support IndexNow for fast recrawls.

[← Back to the playbook](../README.md)

---

## 1. Google Search Console setup

- [ ] Add a **Domain property** (verified by DNS TXT record). It covers `http`, `https`, `www`, non-www and every subdomain in one view
- [ ] Add owners and users by role. Never share your Google password with an agency or freelancer
- [ ] Submit the XML sitemap in **Indexing → Sitemaps** and confirm status "Success"
- [ ] Link Search Console to GA4
- [ ] Turn on email notifications for the property

## 2. Bing Webmaster Tools setup

- [ ] Sign in at [bing.com/webmasters](https://www.bing.com/webmasters) and **import your sites from Google Search Console** (fastest), or verify with DNS
- [ ] Submit the same XML sitemap
- [ ] Turn on **IndexNow** so new and updated URLs are pinged instantly. Options:
  - Cloudflare: a dashboard toggle (Crawler Hints)
  - WordPress: Yoast, Rank Math, or Microsoft's IndexNow plugin
  - Custom sites: host a key file at your root and ping on publish (below)

IndexNow ping for a custom site, after hosting `https://example.com/<your-key>.txt` containing the key ([docs](https://www.indexnow.org/documentation)):

```bash
curl -X POST "https://api.indexnow.org/indexnow" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{
    "host": "example.com",
    "key": "<your-key>",
    "keyLocation": "https://example.com/<your-key>.txt",
    "urlList": ["https://example.com/new-page/", "https://example.com/updated-page/"]
  }'
```

Google does not use IndexNow. For Google, keep the sitemap `<lastmod>` accurate and use URL Inspection → **Request indexing** for a handful of key URLs.

## 3. Reports to check, and how often

| Report | Where | What to look for | How often |
|---|---|---|---|
| Pages (indexing) | GSC → Indexing → Pages | New "Not indexed" reasons, spikes in "Crawled, currently not indexed" | Weekly |
| Performance | GSC → Search results | Clicks, impressions, CTR, position by page and query | Weekly |
| Generative AI performance | GSC → Performance | Pages that gain or lose clicks and impressions in AI Overviews and AI Mode ([help](https://support.google.com/webmasters/answer/16984139)) | Monthly |
| Core Web Vitals | GSC → Experience | URL groups in Poor or Needs improvement | Monthly |
| Manual actions and Security issues | GSC → Security & Manual Actions | Anything at all | Monthly + email alerts |
| URL Inspection | GSC top bar | Rendered HTML, canonical Google chose, last crawl | When debugging |
| Site Explorer / Recommendations | Bing WMT | Crawl errors, SEO issues Bing found | Monthly |
| IndexNow | Bing WMT | URLs received | After publishing |
| AI Performance | Bing WMT | Which URLs Microsoft Copilot cites, and the trend | Monthly |

## 4. Track whether a fix worked

Most SEO work is never measured, so nobody knows what moved the needle. Use the same routine every time:

1. **Before you change anything**, note the date and export a baseline: Performance → Search results → filter to the affected pages → **Export** (CSV). Keep the last 28 days
2. **Make one change** (or one group of related changes) and log it with the date, URLs and what changed
3. **Request indexing** for the changed URLs in URL Inspection, and ping IndexNow for Bing
4. **Wait 2 to 4 weeks.** Search Console data lags by about two days, and recrawling takes time
5. **Export the same report** for an equal-length period after the change, then compare:

```bash
python3 skills/search-console-tracking/scripts/gsc_compare.py before/Pages.csv after/Pages.csv --filter /services/
```

Or use Search Console's **Date → Compare** and export once:

```bash
python3 skills/search-console-tracking/scripts/gsc_compare.py Pages.csv
```

The script prints total clicks, impressions and CTR before vs after, the pages and queries that gained or lost the most, and "opportunity" rows (high impressions at positions 4 to 15) for your next round. No API keys or Google login needed.

- [ ] Compare equal-length periods covering the same weekdays
- [ ] Note seasonality, campaigns and Google updates next to the result
- [ ] Clicks up with flat impressions = better title or snippet (CTR). Impressions up = better rankings or coverage

> 🤖 Prefer live data in your AI agent? Community-built Search Console MCP servers exist. Google has not published an official one, so review the code and the permissions it asks for before connecting your account. The CSV route above needs no access at all.

---

**Next:** [AEO and GEO: What Actually Works →](ai-search-aeo-geo.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
