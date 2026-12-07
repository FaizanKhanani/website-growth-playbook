# Quick Wins: The 27 Highest-Impact Fixes

> Last reviewed: December 2026

Short on time? Start here. Run [`site_check.py`](skills/website-audit/scripts/site_check.py) to test many of these automatically. These are the fixes we see make the biggest difference on real sites, in priority order. Each one links to the full guide.

[← Back to the playbook](README.md)

## Priority legend

| Label | Meaning |
|---|---|
| 🔴 **Critical** | Can stop your site from being found, used or trusted. Fix today |
| 🟠 **High** | Clear impact on rankings, speed or leads. Fix this week |
| 🟡 **Medium** | Worth doing once the above are done |

---

## 🔴 Critical

| # | Fix | How to check | Guide |
|---|---|---|---|
| 1 | Site is not blocked from search (`noindex` or "Discourage search engines" left on) | Search Console → URL Inspection on the homepage | [Launch](launch/website-launch-checklist.md#4-seo-full-technical-checklist) |
| 2 | `robots.txt` isn't blocking important pages, CSS or JS | Open `yoursite.com/robots.txt` | [Technical SEO](seo/technical-seo-checklist.md#1-crawling) |
| 3 | HTTPS works everywhere and HTTP redirects to it | Visit `http://` and `www` versions | [Technical SEO](seo/technical-seo-checklist.md#8-security-and-https) |
| 4 | Every form actually delivers leads | Submit each form yourself | [Launch](launch/website-launch-checklist.md#2-functionality) |
| 5 | Site is verified in Google Search Console with a sitemap submitted | Search Console → Sitemaps | [Technical SEO](seo/technical-seo-checklist.md#2-indexing) |
| 6 | CMS, plugins and theme are updated, with backups running | Your CMS dashboard | [Security](security/security-headers.md#1-basics-first) |
| 7 | Old URLs redirect after a redesign or migration | Crawl old URLs from a backup or analytics | [Technical SEO](seo/technical-seo-checklist.md#5-status-codes-and-redirects) |
| 8 | No API keys or secrets in front-end code, and `.env` / `.git` files are not public | Run `site_check.py`, or open `yoursite.com/.env` (must 404) | [Launch](launch/website-launch-checklist.md#7-security) |

## 🟠 High

| # | Fix | How to check | Guide |
|---|---|---|---|
| 9 | Hero image is not lazy loaded and is compressed (LCP) | PageSpeed Insights → LCP element | [Core Web Vitals](performance/core-web-vitals.md#fixing-lcp-slow-loading) |
| 10 | Images have `width` and `height` set (CLS) | PageSpeed Insights → layout shifts | [Core Web Vitals](performance/core-web-vitals.md#fixing-cls-layout-jumps) |
| 11 | Unused plugins, apps and third-party scripts removed (INP) | List every script on the page | [Core Web Vitals](performance/core-web-vitals.md#fixing-inp-slow-interactions) |
| 12 | Unique title tag and meta description on every page | Crawl the site, filter duplicates | [On-Page SEO](seo/on-page-seo-checklist.md#2-title-tag) |
| 13 | One clear H1 and a direct answer near the top of key pages | View each key page | [On-Page SEO](seo/on-page-seo-checklist.md#4-headings-and-structure) |
| 14 | Google Business Profile claimed, verified and complete | Google Business Profile dashboard | [Local SEO](seo/local-seo-google-business-profile.md) |
| 15 | Name, address and phone identical on the site and all listings | Compare your top 5 listings | [Local SEO](seo/local-seo-google-business-profile.md#4-nap-consistency) |
| 16 | Hero headline states the outcome, with one clear CTA | 5-second test with someone new | [Conversion](conversion/landing-page-checklist.md#1-above-the-fold) |
| 17 | Click-to-call or WhatsApp button on mobile | Open the site on your phone | [Conversion](conversion/landing-page-checklist.md#4-calls-to-action) |
| 18 | Conversion tracking set up for forms, calls and purchases | Analytics real-time report | [Launch](launch/website-launch-checklist.md#8-analytics-and-tracking) |
| 19 | Site verified in Bing Webmaster Tools | Bing Webmaster Tools | [AI Search](seo/ai-search-aeo-geo.md) |

## 🟡 Medium

| # | Fix | How to check | Guide |
|---|---|---|---|
| 20 | Organization or LocalBusiness schema added and validated | Rich Results Test | [Schema](schema/json-ld-templates.md) |
| 21 | Text contrast at least 4.5:1, and the site works by keyboard | WebAIM Contrast Checker, Tab key | [Accessibility](design/accessibility-checklist.md) |
| 22 | Security headers added | securityheaders.com | [Security](security/security-headers.md) |
| 23 | Open Graph tags and a 1200 × 630 share image set | Share the link in WhatsApp or LinkedIn | [Meta tags](templates/meta-tags.html) |
| 24 | Internal links point to your most important pages | Count links to each money page | [On-Page SEO](seo/on-page-seo-checklist.md#7-internal-links) |
| 25 | AI search crawlers (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`) are not blocked, and training bots are a deliberate choice | Open `robots.txt` | [AI crawlers by purpose](seo/ai-search-aeo-geo.md#ai-crawlers-by-purpose) |
| 26 | Faceted filter URLs controlled on stores | Search Console → Pages → crawled URLs | [eCommerce SEO](seo/ecommerce-seo.md#2-faceted-navigation-filters-and-sorting) |
| 27 | Missing pages return a real `404` with a helpful custom page (not `200`, not a homepage redirect) | Open `yoursite.com/no-such-page` | [Launch](launch/website-launch-checklist.md#2-functionality) |

---

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
