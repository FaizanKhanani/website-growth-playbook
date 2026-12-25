---
name: website-audit
description: Full website audit for SEO, AI search visibility (AEO/GEO), Core Web Vitals, accessibility, security, launch readiness and conversion, using the source-backed Website Growth Playbook. Runs a deterministic check script, then returns prioritized fixes with evidence and official sources. Use when asked to audit, review, score or improve a website or a page.
---

# Website Audit (Website Growth Playbook)

Audit a site against the Website Growth Playbook by TekShove and return fixes a developer or owner can act on today. Every finding must rest on evidence you observed, and every rule on an official source.

## Inputs

- A URL (required), and optionally a codebase.
- Optional: business type (local service, eCommerce, SaaS, publisher), target countries, the 3 to 5 most important pages.

If business type or key pages are not given, infer them from the site and state the assumption at the top of the report.

## Step 1: Run the check script (always)

```bash
python3 scripts/site_check.py <URL> --json
```

Run it for the homepage and up to 4 key pages (main service or category page, a product or post, contact). It needs only Python 3.10+, no packages. It checks status and redirect chains, HTTPS and host redirects, noindex, canonicals, title, meta description, headings, `lang`, viewport, Open Graph, JSON-LD validity and deprecated types, image alt and dimensions, lazy-loaded hero, mixed content, secrets in front-end JS, exposed `.env` and `.git`, soft 404s, favicon, analytics, form spam protection, robots.txt (search engines, AI search bots, AI training bots, blocked assets), sitemap and security headers.

Use its findings as evidence. Do not repeat a check by guessing; if the script could not run (no Python, network blocked), say so and fall back to fetching pages directly.

## Step 2: What the script can't see

1. **Rendering and speed.** If the Chrome DevTools MCP server is connected, open the key pages and record a performance trace (`performance_start_trace`) on mobile emulation. Report the LCP element, layout shift sources and long tasks. Otherwise, ask the user for PageSpeed Insights results or tell them to run https://pagespeed.web.dev/. Judge pass/fail on **field data** (CrUX) only. Thresholds: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile.
2. **Content and E-E-A-T.** Does each key page answer the searcher's question directly near the top? Is there original information (prices, process, results, photos, named authors)? See `references/on-page-seo-checklist.md` and `references/ai-search-aeo-geo.md`.
3. **Conversion.** Hero clarity (5-second test), one primary CTA, proof near the CTA, form length, mobile click-to-call. See `references/landing-page-checklist.md`.
4. **Local or eCommerce specifics** when relevant: `references/local-seo-google-business-profile.md`, `references/ecommerce-seo.md`.
5. **Platform rules** when you can identify the platform: `references/shopify.md`, `references/wordpress.md`, `references/mern.md` (React and Node.js apps).
6. **Accessibility beyond the basics**: keyboard focus, contrast, target size. See `references/accessibility-checklist.md`.

## Step 3: Report

1. **Summary**: 3 to 5 sentences on overall health and the single biggest opportunity.
2. **Findings table**, sorted Critical → High → Medium:

| Priority | Area | Issue | Evidence | Fix | Source |
|---|---|---|---|---|---|

   - Priority follows `references/QUICK-WINS.md`: 🔴 Critical (blocks being found, used or trusted), 🟠 High (clear impact on rankings, speed or leads), 🟡 Medium.
   - Evidence is what you observed: URL, header, HTML snippet, script output. Never guess.
   - Source: the playbook guide or the official documentation it links to.
3. **Ready-to-use fixes** for the top 5 issues: exact code (JSON-LD, robots.txt rules, meta tags, server headers, redirects) adapted to the site's platform. Use the templates in `references/templates/`.
4. **Not checked**: list what you could not verify and how the user can check it.
5. **Next steps**: the 5 most important actions in order, and suggest measuring them with the `search-console-tracking` skill.

## Rules

- Only report what you verified. Say clearly when something couldn't be checked.
- Never guarantee rankings, traffic or revenue.
- Never invent reviews, ratings, testimonials or results.
- Don't recommend FAQPage or HowTo markup for Google rich results; they no longer appear. Don't claim `llms.txt` or special markup is required for Google's AI features.
- Secrets: if the script finds a key in front-end code, tell the user to **rotate it first**, then move it server-side. Never print the full key.
- Prefer official documentation (Google Search Central, web.dev, W3C, MDN) over blogs.

## References

`references/` holds copies of the playbook guides and templates, synced from https://github.com/FaizanKhanani/website-growth-playbook. Load only the files you need.
