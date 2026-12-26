<div align="center">

<img src=".claude-plugin/icon.png" alt="" width="88">

# Website Growth Playbook

**The source-backed playbook and AI agent toolkit for websites that rank, load fast, get cited by AI search and convert.**

SEO · AI search (AEO/GEO) · Core Web Vitals · Accessibility · Security · Launch · Analytics · Conversion

Built and maintained by [Faizan Saleem Khanani](https://github.com/FaizanKhanani) and the team at [TekShove](https://tekshove.com).

[![CI](https://github.com/FaizanKhanani/website-growth-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/FaizanKhanani/website-growth-playbook/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Last reviewed](https://img.shields.io/badge/last%20reviewed-December%202026-blue.svg)
![Agent skills](https://img.shields.io/badge/agent%20skills-6-8A2BE2.svg)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
[![Action self-test](https://github.com/FaizanKhanani/website-growth-playbook/actions/workflows/action-test.yml/badge.svg)](https://github.com/FaizanKhanani/website-growth-playbook/actions/workflows/action-test.yml)

**[⚡ Quick Wins](QUICK-WINS.md)** · **[🚀 Launch Checklist](launch/website-launch-checklist.md)** · **[🤖 AI Search: Myths vs Facts](seo/ai-search-aeo-geo.md)** · **[🧠 Install the agent skills](#-use-it-with-ai-agents)**

**Install in one step** (Codex, Cursor, Gemini CLI and more):

`npx skills add FaizanKhanani/website-growth-playbook`

Claude Code, GitHub Copilot or manual setup: [see all install options](#-use-it-with-ai-agents)

⭐ **Useful? [Star this repo](https://github.com/FaizanKhanani/website-growth-playbook) so more people can find it.** Want it done for you? [Talk to TekShove](https://tekshove.com/?utm_source=github&utm_medium=readme&utm_campaign=playbook).

</div>

---

<p align="center"><img src="assets/demo.gif" alt="site_check.py finding leaked API keys, a public .env file, noindex and blocked AI search crawlers on a demo site" width="760"></p>

## What you get

| | |
|---|---|
| 📋 **580 checklist items in 17 guides** | Every rule links to official documentation: Google Search Central, web.dev, W3C, MDN, Shopify, WordPress, Express, MongoDB, schema.org, OpenAI, Anthropic, Apple |
| 🧠 **6 agent skills** | One-command install for Claude Code, GitHub Copilot (`gh skill`), Codex, Cursor and Gemini CLI via [Agent Skills](#-use-it-with-ai-agents) |
| ⚙️ **A GitHub Action** | Block deploys that leak API keys, ship `noindex` or block AI search crawlers. [Use it in CI](#-github-action) |
| 🔬 **A check script that collects evidence** | `site_check.py` runs 50+ checks in seconds with zero dependencies, so audits are built on facts instead of guesses |
| 📈 **Before/after measurement** | `gsc_compare.py` shows whether a fix moved clicks in Search Console. No API keys |
| 📄 **10 copy-paste template files + 8 JSON-LD templates** | robots.txt with AI crawlers by purpose, meta tags, JSON-LD, `llms.txt`, sitemap, security.txt, redirects for Apache, Nginx, Netlify and Vercel |
| 🧾 **Machine-readable checklist** | [`data/checklist.json`](data/checklist.json) for dashboards, task tools and agents |

## Why this one

Most checklists are outdated or vague. Most AI SEO tools are confident about things nobody has verified. This playbook is built on four rules:

| | Typical SEO checklist | Typical AI SEO skill pack | **This playbook** |
|---|---|---|---|
| Every rule links to an official source | Rarely | Rarely | ✅ |
| Says what **no longer** works (FAQ rich results, "AI schema") | ❌ | ❌ | ✅ |
| Separates AI **training** bots from AI **search** bots | ❌ | Sometimes | ✅ |
| Runs real checks, reports evidence | ❌ | ✅ | ✅ |
| Works with no API keys, accounts or installs | ✅ | Rarely | ✅ (Python standard library only) |
| Measures whether a fix worked | ❌ | Sometimes, with paid APIs | ✅ (Search Console CSV) |
| Launch safety: leaked API keys, exposed `.env` | ❌ | ❌ | ✅ |
| Tested in CI, with link checks every week | ❌ | Sometimes | ✅ |

## Start here

| If you want to... | Go to |
|---|---|
| Fix the biggest problems first | ⚡ [Quick Wins: 27 fixes ranked by priority](QUICK-WINS.md) |
| Check a site in 30 seconds | 🔬 `python3 skills/website-audit/scripts/site_check.py https://yoursite.com/` ([sample output](examples/sample-site-check-report.md)) |
| Launch or relaunch a site safely | 🚀 [Website Launch Checklist: the 20-minute pass](launch/website-launch-checklist.md#the-20-minute-launch-pass) |
| Get found and cited in ChatGPT, Perplexity, Claude and Google AI | 🤖 [AEO and GEO: What Actually Works](seo/ai-search-aeo-geo.md) |
| Prove your SEO changes worked | 📈 [Track fixes in Search Console](seo/search-console-and-bing.md#4-track-whether-a-fix-worked) |
| Fix a Shopify, WordPress or MERN site | 🧩 [Shopify](platforms/shopify.md) · [WordPress](platforms/wordpress.md) · [MERN](platforms/mern.md) |
| Track stars, traffic and clones of your GitHub repo | 📊 [GitHub adoption tracker](docs/adoption-tracker.md) |
| Run a full audit with an AI agent | 🧠 [Install the skills](#-use-it-with-ai-agents) |
| Turn traffic into leads with outreach, offers and copy | 🧲 [Companion marketing skills](docs/companion-marketing-skills.md) |

## 🧠 Use it with AI agents

**Claude Code** (one step):

```text
/plugin install website-growth-playbook --marketplace FaizanKhanani/website-growth-playbook
```

Or in two steps on older versions:

```text
/plugin marketplace add FaizanKhanani/website-growth-playbook
/plugin install website-growth-playbook@tekshove
```

**GitHub Copilot** (and any agent, with GitHub CLI 2.90+):

```bash
gh skill install FaizanKhanani/website-growth-playbook
```

**Codex, Cursor, Gemini CLI and other Agent Skills clients:**

```bash
npx skills add FaizanKhanani/website-growth-playbook
```

**Manual:** copy any folder from [`skills/`](skills/) into your agent's skills directory. Each skill carries its own references and scripts.

| Skill | Ask your agent | You get |
|---|---|---|
| [`website-audit`](skills/website-audit/SKILL.md) | "Audit https://example.com" | Prioritized findings with evidence, fixes and sources |
| [`launch-check`](skills/launch-check/SKILL.md) | "Is this site ready to launch?" | 20-point pass and a go / no-go verdict |
| [`ai-search-readiness`](skills/ai-search-readiness/SKILL.md) | "Can ChatGPT and Perplexity cite us?" | Crawler access by purpose, citable content, entity consistency, optional `llms.txt` |
| [`page-speed-debug`](skills/page-speed-debug/SKILL.md) | "Why is the homepage slow on mobile?" | LCP, INP and CLS causes from a real Chrome trace |
| [`schema-generator`](skills/schema-generator/SKILL.md) | "Add the right schema to this page" | Valid JSON-LD that matches visible content |
| [`search-console-tracking`](skills/search-console-tracking/SKILL.md) | "Did last month's fixes work?" | Before vs after clicks, impressions and positions |

**Add lead generation and marketing skills.** The same marketplace also lists [Marketing Skills by Corey Haines](https://github.com/coreyhaines31/marketingskills) (53 MIT-licensed skills for cold email, prospecting, lead magnets, copywriting, CRO and offers):

```text
/plugin install marketing-skills@tekshove
```

See [Companion skills for lead generation](docs/companion-marketing-skills.md) for which skill to use when, and how it pairs with the audit skills.

Add a real browser for JavaScript rendering and performance traces with Google's Chrome DevTools MCP: see [AI agent setup](docs/ai-agent-setup.md). Agents also read [`AGENTS.md`](AGENTS.md) automatically.

## 🔬 Check a site without an agent

**One line, nothing to clone** (with [uv](https://docs.astral.sh/uv/)):

```bash
uvx --from git+https://github.com/FaizanKhanani/website-growth-playbook site-check https://yoursite.com/
```

**Only Python installed?** Download the single script and run it:

```bash
curl -O https://raw.githubusercontent.com/FaizanKhanani/website-growth-playbook/main/skills/website-audit/scripts/site_check.py
python3 site_check.py https://yoursite.com/
```

On Windows, use `curl.exe` instead of `curl` and `python` instead of `python3`.

**Keep both commands installed:** `pipx install git+https://github.com/FaizanKhanani/website-growth-playbook` gives you `site-check` and `gsc-compare`.

Works on Windows, macOS and Linux with Python 3.9+ and no other packages. Add `--json` for machine-readable output or `-o report.md` to save. It checks:

| Area | Checks |
|---|---|
| Access and indexing | Status, redirect chains, HTTP→HTTPS, www/non-www, `noindex` (meta and header), canonical, soft 404s |
| Crawling | robots.txt for Googlebot and Bingbot, blocked CSS/JS, sitemap found and valid, http URLs in sitemap |
| AI search | AI search bots vs AI training bots blocked, `nosnippet`, `llms.txt` presence |
| On-page | Title, meta description, H1, heading order, `lang`, viewport and zoom, Open Graph, favicon |
| Structured data | Invalid JSON-LD, deprecated FAQPage/HowTo, duplicate entities from plugins |
| Performance | Lazy-loaded hero, image dimensions (CLS), third-party script hosts |
| Security | **Secret API keys in front-end JS**, **public `.env` / `.git`**, mixed content, security headers, exposed server versions |
| Launch | Analytics present, form spam protection, form labels, custom 404 page |

Measure results later with `python3 skills/search-console-tracking/scripts/gsc_compare.py before.csv after.csv`.

## ⚙️ GitHub Action

Run the checks on every deploy and fail the build on launch blockers (leaked keys, `noindex`, no HTTPS, public `.env`):

```yaml
# .github/workflows/website-check.yml
name: Website check
on:
  deployment_status:
  schedule:
    - cron: "0 6 * * 1"   # weekly
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: FaizanKhanani/website-growth-playbook@v1.2.0
        with:
          urls: |
            https://yoursite.com/
            https://yoursite.com/contact/
          fail-on: critical   # critical | high | medium | none
```

The full report lands in the job summary, with annotations for each issue. Outputs: `critical`, `high`, `medium`, `report`.

## All guides

### 🔍 Search
| Guide | Covers |
|---|---|
| [Technical SEO](seo/technical-seo-checklist.md) | Crawling, indexing, canonicals, redirects, JavaScript, mobile, hreflang |
| [On-Page SEO](seo/on-page-seo-checklist.md) | Search intent, titles, headings, E-E-A-T, internal links, images |
| [Local SEO and Google Business Profile](seo/local-seo-google-business-profile.md) | Map pack ranking factors, reviews, NAP, location pages |
| [eCommerce SEO](seo/ecommerce-seo.md) | Faceted navigation, product pages, pagination, out of stock, Merchant Center |
| [AEO and GEO](seo/ai-search-aeo-geo.md) | AI Overviews, AI Mode, ChatGPT, Claude, Perplexity, AI crawlers by purpose, myths vs facts |
| [Search Console and Bing](seo/search-console-and-bing.md) | Setup, IndexNow, which reports to watch, measuring whether a fix worked |
| [JSON-LD Templates](schema/json-ld-templates.md) | Organization, LocalBusiness, WebSite, Breadcrumb, Article, Product, Service, Person |

### 🧩 Platforms
| Guide | Covers |
|---|---|
| [Shopify](platforms/shopify.md) | Built-in SEO, product schema, AI shopping channels, theme speed |
| [WordPress](platforms/wordpress.md) | Versions, indexing, hardening, caching, forms that deliver leads |
| [MERN](platforms/mern.md) | JavaScript SEO, real 404s, Express, React and MongoDB security |

### ⚡ Performance and security
| Guide | Covers |
|---|---|
| [Core Web Vitals](performance/core-web-vitals.md) | LCP, INP and CLS fixes, WordPress and Shopify quick wins, performance budget |
| [Security Headers](security/security-headers.md) | Staged HSTS, full CSP build, Apache, Nginx, Next.js and Vercel code |

### 🎨 Design, conversion and measurement
| Guide | Covers |
|---|---|
| [UI/UX Design](design/ui-ux-checklist.md) | Hierarchy, typography, navigation, forms, states, developer handoff |
| [Accessibility (WCAG 2.2 AA)](design/accessibility-checklist.md) | 15-minute test, contrast, keyboard, focus, target size, forms |
| [Landing Page Conversion](conversion/landing-page-checklist.md) | Above the fold, page structure, CTAs, proof, forms, tracking |
| [Analytics and Consent Mode v2](analytics/analytics-and-consent.md) | Measurement plan, GA4 conversions, AI referral tracking, EEA/UK consent |
| [Email Deliverability](email/email-deliverability.md) | SPF, DKIM, DMARC, Gmail bulk sender rules, lead-form email |

### 🚀 Launch
| Guide | Covers |
|---|---|
| [Website Launch Checklist](launch/website-launch-checklist.md) | The 20-minute pass, then content, forms, security, SEO, tracking and the first two weeks |

### 📄 Copy-paste templates
[`robots.txt` with AI crawlers by purpose](templates/robots.txt) · [Meta and Open Graph tags](templates/meta-tags.html) · [`llms.txt`](templates/llms.txt) · [`sitemap.xml`](templates/sitemap.xml) · [`security.txt`](templates/security.txt) · [`site.webmanifest`](templates/site.webmanifest) · [Apache redirects](templates/htaccess-redirects.txt) · [Nginx redirects](templates/redirects-nginx.conf) · [Netlify / Cloudflare Pages](templates/redirects-netlify.txt) · [`vercel.json`](templates/vercel.json) · [JSON-LD schema](schema/json-ld-templates.md) · [Security headers](security/security-headers.md#3-copy-paste-apache--litespeed-htaccess)

## Built on official guidelines

This playbook is independent: Google, Microsoft, Shopify, WordPress, GitHub, OpenAI and Anthropic don't endorse third-party checklists, and we never claim they do. Instead, every rule is traced to what each of them officially publishes, and the tools follow each platform's own standards:

| Area | Official guidance we follow |
|---|---|
| Google Search | [Search Essentials](https://developers.google.com/search/docs/essentials), [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [AI features guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) |
| Shopify | [Shopify Help Center](https://help.shopify.com/en/manual/promoting-marketing/seo), [theme performance best practices](https://shopify.dev/docs/storefronts/themes/best-practices/performance), [agentic storefronts](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts) |
| WordPress | [Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/), [requirements](https://wordpress.org/about/requirements/) |
| MERN | [Express security](https://expressjs.com/en/security/), [MongoDB security checklist](https://www.mongodb.com/docs/manual/administration/security-checklist/), [React docs](https://react.dev/learn/creating-a-react-app) |
| Microsoft Bing and Copilot | [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) (2026 update covering Copilot grounding), [IndexNow](https://www.indexnow.org/documentation) |
| Performance | [web.dev Core Web Vitals](https://web.dev/articles/vitals) |
| Accessibility | [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) |
| Security | [OWASP](https://owasp.org/www-project-secure-headers/), [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers), [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116) |
| AI crawlers | [OpenAI](https://developers.openai.com/api/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518), [Perplexity](https://docs.perplexity.ai/guides/bots), [Apple](https://support.apple.com/en-us/119829) |
| Agent tooling | [Agent Skills spec](https://agentskills.io), [Claude Code plugins](https://code.claude.com/docs/en/plugins) (`claude plugin validate` passes), [GitHub Copilot skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills), [GitHub Actions Marketplace requirements](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/publish-in-github-marketplace) |
| Repository | GitHub community standards: license, code of conduct, contributing guide, security policy, issue and PR templates |

## Key thresholds at a glance

| Metric | Target | Source |
|---|---|---|
| Largest Contentful Paint (LCP) | ≤ 2.5 s | [web.dev](https://web.dev/articles/lcp) |
| Interaction to Next Paint (INP) | ≤ 200 ms | [web.dev](https://web.dev/articles/inp) |
| Cumulative Layout Shift (CLS) | ≤ 0.1 | [web.dev](https://web.dev/articles/cls) |
| Text contrast (normal / large) | 4.5:1 / 3:1 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum) |
| Minimum target size | 24 × 24 CSS px | [WCAG 2.2](https://www.w3.org/TR/WCAG22/#target-size-minimum) |
| Sitemap size | 50,000 URLs or 50 MB per file | [Google](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) |
| Gmail spam rate (bulk senders) | Below 0.1%, never 0.3% | [Google](https://support.google.com/a/answer/14229414) |
| Google Business Profile description | 750 characters max | [Google Business Profile Help](https://support.google.com/business) |

Core Web Vitals are measured at the 75th percentile of real visits.

## Myths we bust

| Myth | Fact | Source |
|---|---|---|
| "Add FAQ schema to get FAQ rich results" | FAQ rich results stopped appearing in Google on May 7, 2026 | [Google](https://developers.google.com/search/docs/appearance/structured-data/faqpage) |
| "You need llms.txt to appear in AI Overviews" | Google says it isn't needed for its generative AI features | [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| "Block GPTBot and you disappear from ChatGPT" | GPTBot is for training. ChatGPT search uses `OAI-SearchBot`, a separate setting | [OpenAI](https://developers.openai.com/api/docs/bots) |
| "AEO and GEO are separate from SEO" | For Google Search, they're SEO. Same fundamentals | [Google](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) |
| "A Lighthouse score of 100 means you pass Core Web Vitals" | Google uses real-user field data, not lab scores | [web.dev](https://web.dev/articles/lab-and-field-data-differences) |
| "Blocking a page in robots.txt removes it from Google" | `robots.txt` stops crawling, not indexing. Use `noindex` | [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) |
| "Keys in front-end code are hidden if the code is minified" | Anything sent to the browser is public. Keep secrets on the server | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) |
| "Keywords in your Business Profile name help ranking" | It breaks Google's guidelines and risks suspension | [Google](https://support.google.com/business/answer/3038177) |

## How to use the checklists

- Checkboxes (`- [ ]`) paste into GitHub Issues, Notion, ClickUp and most task tools as tickable lists. Or import [`data/checklist.json`](data/checklist.json).
- **Fork** the repo to keep your own version for your team or agency.
- **Watch** the repo (Releases only) to hear when Google or the AI platforms change something. Every factual change is logged in the [CHANGELOG](CHANGELOG.md).

## Free tools referenced

| Tool | What it does |
|---|---|
| [Google Search Console](https://search.google.com/search-console) | Indexing, queries, Core Web Vitals field data |
| [Bing Webmaster Tools](https://www.bing.com/webmasters) | Bing indexing and IndexNow |
| [PageSpeed Insights](https://pagespeed.web.dev/) | Real-user and lab performance data |
| [Chrome DevTools MCP](https://developer.chrome.com/docs/devtools/agents/get-started) | Lets AI agents trace and debug pages in real Chrome |
| [Rich Results Test](https://search.google.com/test/rich-results) | Validate structured data for Google features |
| [Schema Markup Validator](https://validator.schema.org/) | Validate any schema.org markup |
| [WAVE](https://wave.webaim.org/) | Accessibility checks |
| [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | Color contrast ratios |
| [Mozilla HTTP Observatory](https://developer.mozilla.org/en-US/observatory) | Security header checks |
| [Google Postmaster Tools](https://postmaster.google.com/) | Gmail spam rate and domain reputation |

## Contributing

Found something outdated or wrong? [Open an issue](../../issues/new/choose) or send a pull request. Every factual claim needs a source. See [CONTRIBUTING.md](CONTRIBUTING.md).

## About TekShove

[TekShove](https://tekshove.com) is a digital agency and white label technology partner. We build websites, web apps, mobile apps, eCommerce stores, brands and AI automations for agencies and growing businesses in the US, UK, Canada and Australia.

**Want this playbook applied to your site?** Visit [tekshove.com](https://tekshove.com/?utm_source=github&utm_medium=readme&utm_campaign=playbook) or email [contact@tekshove.com](mailto:contact@tekshove.com).

---

<div align="center">

If this playbook helped you, give it a ⭐ so others can find it too.

<sub>Search rules change. Each guide shows when it was last reviewed, and links are checked every week. Always confirm against the linked official documentation.</sub>

</div>
