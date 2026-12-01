<div align="center">

# Website Growth Playbook

**The source-backed checklist for websites that rank, load fast, show up in AI search and convert.**

SEO · AEO/GEO · Core Web Vitals · UI/UX · Accessibility · Security · eCommerce · Conversion

Built and maintained by [Faizan Saleem Khanani](https://github.com/FaizanKhanani) and the team at [TekShove](https://tekshove.com).

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)
![Last reviewed](https://img.shields.io/badge/last%20reviewed-December%202026-blue.svg)
![Works with AI agents](https://img.shields.io/badge/works%20with-AI%20agents-8A2BE2.svg)

**[⚡ Quick Wins](QUICK-WINS.md)** · **[🚀 Launch Checklist](launch/website-launch-checklist.md)** · **[🤖 AI Search Myths vs Facts](seo/ai-search-aeo-geo.md)** · **[🧠 Use with AI agents](#use-it-with-ai-agents)**

</div>

---

## Why this playbook is different

Most SEO checklists are outdated, vague, or written to sell a tool. This one is built on three rules:

| | |
|---|---|
| ✅ **Source-backed** | Every rule links to official documentation: Google Search Central, web.dev, W3C, MDN, schema.org |
| 🧭 **Up to date for 2026** | Covers AI Overviews, AI Mode, INP, WCAG 2.2 and the rich results Google has retired |
| 🚫 **Myth-busting** | Says clearly what no longer works, such as FAQ rich results and `llms.txt` for Google |

It works for humans **and** AI agents. Use it to audit your own site, review client work, train your team, or give your coding agent a reliable rulebook.

## Start here

| If you want to... | Go to |
|---|---|
| Fix the biggest problems first | ⚡ [Quick Wins: 25 fixes ranked by priority](QUICK-WINS.md) |
| Launch or relaunch a site safely | 🚀 [Website Launch Checklist](launch/website-launch-checklist.md) |
| Get found in ChatGPT, Perplexity and Google AI | 🤖 [AEO and GEO: What Actually Works](seo/ai-search-aeo-geo.md) |
| Run a full audit with an AI agent | 🧠 [Website Audit skill](skills/website-audit/SKILL.md) |

## All guides

### 🔍 Search
| Guide | Covers |
|---|---|
| [Technical SEO](seo/technical-seo-checklist.md) | Crawling, indexing, canonicals, redirects, JavaScript, mobile, hreflang |
| [On-Page SEO](seo/on-page-seo-checklist.md) | Search intent, titles, headings, E-E-A-T, internal links, images |
| [Local SEO and Google Business Profile](seo/local-seo-google-business-profile.md) | Map pack ranking factors, reviews, NAP, location pages |
| [eCommerce SEO](seo/ecommerce-seo.md) | Faceted navigation, product pages, pagination, out of stock, Merchant Center |
| [AEO and GEO](seo/ai-search-aeo-geo.md) | AI Overviews, AI Mode, ChatGPT, Perplexity, myths vs facts, measurement |
| [JSON-LD Templates](schema/json-ld-templates.md) | Organization, LocalBusiness, WebSite, Breadcrumb, Article, Product, Service, Person |

### ⚡ Performance and security
| Guide | Covers |
|---|---|
| [Core Web Vitals](performance/core-web-vitals.md) | LCP, INP and CLS fixes, WordPress and Shopify quick wins, performance budget |
| [Security Headers](security/security-headers.md) | Security basics, HSTS, CSP and more, with Apache, Nginx and Next.js code |

### 🎨 Design and conversion
| Guide | Covers |
|---|---|
| [UI/UX Design](design/ui-ux-checklist.md) | Hierarchy, typography, navigation, forms, states, developer handoff |
| [Accessibility (WCAG 2.2 AA)](design/accessibility-checklist.md) | 15-minute test, contrast, keyboard, focus, target size, forms |
| [Landing Page Conversion](conversion/landing-page-checklist.md) | Above the fold, page structure, CTAs, proof, forms, tracking |

### 📄 Copy-paste templates
[`robots.txt` with AI crawler options](templates/robots.txt) · [Meta and Open Graph tags](templates/meta-tags.html) · [`.htaccess` redirects](templates/htaccess-redirects.txt) · [JSON-LD schema](schema/json-ld-templates.md) · [Security headers](security/security-headers.md#3-copy-paste-apache--litespeed-htaccess)

## Key thresholds at a glance

| Metric | Target | Source |
|---|---|---|
| Largest Contentful Paint (LCP) | ≤ 2.5 s | [web.dev](https://web.dev/articles/lcp) |
| Interaction to Next Paint (INP) | ≤ 200 ms | [web.dev](https://web.dev/articles/inp) |
| Cumulative Layout Shift (CLS) | ≤ 0.1 | [web.dev](https://web.dev/articles/cls) |
| Text contrast (normal / large) | 4.5:1 / 3:1 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum) |
| Minimum target size | 24 × 24 CSS px | [WCAG 2.2](https://www.w3.org/TR/WCAG22/#target-size-minimum) |
| Sitemap size | 50,000 URLs or 50 MB per file | [Google](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) |
| Google Business Profile description | 750 characters max | [Google Business Profile Help](https://support.google.com/business) |

Core Web Vitals are measured at the 75th percentile of real visits.

## Myths we bust

| Myth | Fact | Source |
|---|---|---|
| "Add FAQ schema to get FAQ rich results" | FAQ rich results stopped appearing in Google on May 7, 2026 | [Google](https://developers.google.com/search/docs/appearance/structured-data/faqpage) |
| "You need llms.txt to appear in AI Overviews" | Google says it isn't needed for its generative AI features | [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| "AEO and GEO are separate from SEO" | For Google Search, they're SEO. Same fundamentals | [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| "A Lighthouse score of 100 means you pass Core Web Vitals" | Google uses real-user field data, not lab scores | [web.dev](https://web.dev/articles/lab-and-field-data-differences) |
| "Blocking a page in robots.txt removes it from Google" | `robots.txt` stops crawling, not indexing. Use `noindex` | [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) |
| "Keywords in your Business Profile name help ranking" | It breaks Google's guidelines and risks suspension | [Google](https://support.google.com/business/answer/3038177) |

## Use it with AI agents

This repo includes [`AGENTS.md`](AGENTS.md) and a ready-made [Website Audit skill](skills/website-audit/SKILL.md). The skill audits a site against this playbook and returns prioritized fixes with evidence and sources.

**Claude Code:**
```bash
git clone https://github.com/FaizanKhanani/website-growth-playbook.git
cp -r website-growth-playbook/skills/website-audit ~/.claude/skills/
```
Then ask: *"Audit https://example.com with the website-audit skill."*

**Cursor, Codex, Copilot and others:** add this repository to your workspace. Agents read `AGENTS.md` automatically or on request.

## How to use the checklists

- Checkboxes (`- [ ]`) can be copied into GitHub Issues, Notion, ClickUp or most task tools as tickable lists.
- **Fork** the repo to keep your own version for your team or agency.
- **Watch** the repo to get notified when Google changes something. All changes are logged in the [CHANGELOG](CHANGELOG.md).

## Free tools referenced

| Tool | What it does |
|---|---|
| [Google Search Console](https://search.google.com/search-console) | Indexing, queries, Core Web Vitals field data |
| [PageSpeed Insights](https://pagespeed.web.dev/) | Real-user and lab performance data |
| [Rich Results Test](https://search.google.com/test/rich-results) | Validate structured data for Google features |
| [Schema Markup Validator](https://validator.schema.org/) | Validate any schema.org markup |
| [Bing Webmaster Tools](https://www.bing.com/webmasters) | Bing indexing, which also feeds several AI assistants |
| [WAVE](https://wave.webaim.org/) | Accessibility checks |
| [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | Color contrast ratios |
| [Mozilla HTTP Observatory](https://developer.mozilla.org/en-US/observatory) | Security header checks |

## Contributing

Found something outdated or wrong? [Open an issue](../../issues/new?template=outdated-or-wrong.md) or send a pull request. Every factual claim needs a source. See [CONTRIBUTING.md](CONTRIBUTING.md).

## About TekShove

[TekShove](https://tekshove.com) is a digital agency and white label technology partner. We build websites, web apps, mobile apps, eCommerce stores, brands and AI automations for agencies and growing businesses in the US, UK, Canada and Australia.

**Want this playbook applied to your site?** Visit [tekshove.com](https://tekshove.com) or email [contact@tekshove.com](mailto:contact@tekshove.com).

---

<div align="center">

If this playbook helped you, give it a ⭐ so others can find it too.

<sub>Search rules change. Each guide shows when it was last reviewed. Always confirm against the linked official documentation.</sub>

</div>
