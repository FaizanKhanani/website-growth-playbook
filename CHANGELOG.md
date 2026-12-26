# Changelog

All notable changes to the Website Growth Playbook. Search guidance changes often, so every update to a factual rule is logged here.

## 1.3.0 · December 2026

### Added
- Root `plugin.json` following the [Agent Plugins 1.0.0](https://agent-plugins.org/specification) standard
- [GitHub adoption tracker](docs/adoption-tracker.md): daily archive of stars, forks, traffic and release downloads. Copy two files to use it in any repository
- One-line website check with no clone: `uvx --from git+https://github.com/FaizanKhanani/website-growth-playbook site-check <url>`, or `pipx install` for the `site-check` and `gsc-compare` commands
- CI now installs and runs the scripts on Windows, macOS and Linux

### Changed
- Scripts support Python 3.9+ (was documented as 3.10+)

### Fixed
- Scripts no longer crash on Windows consoles that can't print some characters
- Adoption tracker: runs without the traffic token and saves missing traffic data as `null` instead of failing
- Weekly link check: skips the last false positives (template placeholders and an FTC page that blocks bots)

## 1.2.0 · December 2026

### Changed
- AI search guide: Google removed its "AI features and your website" page on December 2, 2026 and merged it into the [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). Links and rules now follow the new guide
- AI search guide: added the Search generative AI control and the Generative AI performance report in Search Console, and the matching GA4 report
- Technical SEO guide: added `noindex` and file-caching rules from Google's JavaScript SEO documentation

### Fixed
- Security guide: replaced a Google hacked-site link that no longer works
- Weekly link check: skips generated copies and placeholder links, so reports show only real problems

### Added
- **Platform guides**: [Shopify](platforms/shopify.md) (including AI shopping channels), [WordPress](platforms/wordpress.md) and [MERN](platforms/mern.md), built from each platform's official documentation and included in the `website-audit` skill
- **Companion marketing skills**: the `tekshove` marketplace now also lists [Marketing Skills by Corey Haines](https://github.com/coreyhaines31/marketingskills) (MIT) as `marketing-skills`, pinned to a reviewed commit. Install with `/plugin install marketing-skills@tekshove`
- [Companion skills for lead generation](docs/companion-marketing-skills.md): which marketing skill to use for prospecting, cold email, lead magnets, offers, copy and CRO, a workflow that combines them with the audit skills, and where the two overlap

## 1.1.0 · December 2026

### Added
- **Six agent skills**, installable as a Claude Code plugin (`.claude-plugin/`) or with `npx skills add`: `website-audit`, `launch-check`, `ai-search-readiness`, `page-speed-debug`, `schema-generator`, `search-console-tracking`. Each skill folder is self-contained with its own references and scripts
- **`site_check.py`**: zero-dependency check script with 50+ checks, including secret API keys in front-end JS, public `.env`/`.git` files, soft 404s, AI search vs AI training bot access, invalid or deprecated JSON-LD, lazy-loaded hero images, security headers, analytics, favicon and form spam protection
- **`gsc_compare.py`**: compares Search Console exports before and after a change, with no API keys
- **GitHub Action "Website Growth Check"** (`action.yml`): runs the checks in CI, writes a job summary and annotations, and fails the build at the chosen priority. Self-tested on every PR
- GitHub Copilot support: `gh skill install`, `.github/copilot-instructions.md`, and skills validated against the Agent Skills naming rules in CI
- AI search guide: Bing Webmaster Guidelines 2026 (Copilot grounding: one topic per URL, key facts near the top, `data-nosnippet`) and the Bing Webmaster Tools AI Performance report
- [Publishing and official listings](docs/publishing-and-listings.md): steps for GitHub Releases, `gh skill publish`, GitHub Marketplace, the Claude plugin directory and the OpenAI plugin directory
- README "Built on official guidelines" section, mapping every area to the official source it follows (no endorsement claimed)
- New guides: [Search Console and Bing Webmaster Tools](seo/search-console-and-bing.md) (including IndexNow and measuring fixes), [Analytics and Consent Mode v2](analytics/analytics-and-consent.md), [Email Deliverability](email/email-deliverability.md), [AI agent setup](docs/ai-agent-setup.md) (including Chrome DevTools MCP)
- New templates: `llms.txt` (optional, with honest status), `sitemap.xml`, `security.txt` (RFC 9116), `site.webmanifest`, Nginx, Netlify/Cloudflare Pages and Vercel redirects
- Launch checklist: "The 20-minute launch pass", secrets in front-end code, server-side form validation, custom 404 with a real 404 status, client-side database rules, security.txt, Search Console baseline
- AI search guide: table of AI crawlers by purpose (training, search, user-triggered) for OpenAI, Anthropic, Perplexity, Google and Apple
- Security guide: staged HSTS rollout, how to build a full Content Security Policy, the Nginx `add_header` inheritance gotcha, `next.config.mjs`
- Quick Wins: now 27 items, adding "no secrets in front-end code" (Critical) and "real 404 page" (Medium)
- `data/checklist.json`: all 481 checklist items and the Quick Wins as structured data
- CI (tests, link/anchor checks, JSON-LD validation, skill validation, sync checks), a weekly external link check that opens an issue, issue forms, PR template, SECURITY.md, CODE_OF_CONDUCT.md, CITATION.cff

### Changed
- `robots.txt` template: AI bots split by purpose. Blocking `GPTBot` (training) no longer described as removing you from AI answers; `OAI-SearchBot`, `Claude-SearchBot` and `PerplexityBot` added as the search bots, `Applebot-Extended`, `ChatGPT-User` and `Claude-User` added. Removed a redundant `Allow: /`. Internal search Disallow rules are now opt-in, with a warning about blocking pages that are already indexed
- Technical SEO: use `noindex` **or** a robots.txt Disallow per URL, never both
- Security headers: copy-paste blocks now use `max-age=31536000` without `includeSubDomains`; add it only after every subdomain is confirmed on HTTPS
- `.htaccess` redirects: all `mod_rewrite` (Apache warns against mixing it with `mod_alias`), page redirects placed before the HTTPS/host rule to avoid chains, and proxy-aware HTTPS detection to prevent loops behind Cloudflare or load balancers
- Meta tags template: hero preload is now conditional and includes `imagesrcset`/`imagesizes` to avoid double downloads; preconnect only for origins actually used

## 1.0.0 · December 2026

### Added
- First public release
- Guides: Technical SEO, On-Page SEO, Local SEO and Google Business Profile, eCommerce SEO, AEO and GEO, JSON-LD templates, Core Web Vitals, UI/UX, Accessibility (WCAG 2.2 AA), Security headers, Landing page conversion, Website launch
- `QUICK-WINS.md` with the 25 highest-impact fixes, ranked Critical, High and Medium
- Templates: `robots.txt` with AI crawler options, meta tags, `.htaccess` redirects
- AI agent support: `AGENTS.md` and the `skills/website-audit` skill

### Reflects these 2026 Google changes
- FAQ rich results stopped appearing in Google Search on May 7, 2026
- Google's guide on generative AI features says `llms.txt`, content chunking and special schema are not needed for AI Overviews and AI Mode
- Structured data types phased out in June 2025 and from January 2026 are listed as not producing rich results
