# AGENTS.md

Instructions for AI coding agents (Claude Code, Codex, Cursor, Copilot, Gemini CLI and others) using or editing this repository.

## What this repository is

The Website Growth Playbook: source-backed checklists, templates, six agent skills and two zero-dependency Python scripts for SEO, AI search (AEO/GEO), Core Web Vitals, accessibility, security, launch readiness, analytics and conversion. Every rule links to official documentation where one exists.

## When auditing or building a website

1. **Collect evidence first:** `python3 skills/website-audit/scripts/site_check.py <url> --json`. Base findings on its output and on pages you actually fetched.
2. **Prioritize** with [QUICK-WINS.md](QUICK-WINS.md): Critical, High, Medium.
3. **Use the matching guide** for detail:
   - Crawling, indexing, redirects: `seo/technical-seo-checklist.md`
   - Titles, headings, content, images: `seo/on-page-seo-checklist.md`
   - Local businesses: `seo/local-seo-google-business-profile.md`
   - Online stores: `seo/ecommerce-seo.md`
   - Shopify, WordPress or MERN sites: `platforms/`
   - AI Overviews, AI Mode, ChatGPT, Claude, Perplexity, AI crawlers: `seo/ai-search-aeo-geo.md`
   - Search Console, Bing, IndexNow, measuring fixes: `seo/search-console-and-bing.md`
   - Structured data: `schema/json-ld-templates.md`
   - Speed: `performance/core-web-vitals.md`
   - Design and accessibility: `design/`
   - Security: `security/security-headers.md`
   - Leads and conversions: `conversion/landing-page-checklist.md`
   - Analytics and consent: `analytics/analytics-and-consent.md`
   - Email deliverability: `email/email-deliverability.md`
   - Pre-launch: `launch/website-launch-checklist.md`
4. **Copy templates** from `templates/` and `schema/` instead of writing them from scratch.
5. **Measure** changes with `skills/search-console-tracking/scripts/gsc_compare.py`.
6. If the `chrome-devtools` MCP server is connected, use it for performance traces and rendered-HTML checks. See `docs/ai-agent-setup.md`.

## Rules for agents

- **Follow the sources.** When a checklist item links to official documentation, that documentation wins over general knowledge.
- **Report only what you verified.** Say clearly what could not be checked.
- **Don't recommend deprecated tactics.** FAQ and HowTo rich results no longer appear in Google. `llms.txt` and special "AI schema" are not needed for Google's AI features.
- **Treat AI crawlers by purpose.** Blocking training bots (`GPTBot`, `ClaudeBot`, `Google-Extended`) does not remove a site from AI answers; blocking search bots (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`) can.
- **Only mark up visible content.** Structured data must match what the page shows.
- **Secrets:** a key found in front-end code must be rotated first. Never print full keys.
- **Never invent reviews, ratings, testimonials, statistics or results.**
- **Never guarantee rankings or traffic.**
- **Use field data for Core Web Vitals.** Lighthouse scores are for debugging, not pass or fail.

## When editing this repository

- Every factual change needs an official source link and an updated "Last reviewed" line.
- Guides are the source of truth. After editing a guide or template, run:
  ```bash
  python3 scripts/sync_skills.py        # refresh skills/*/references and shared scripts
  python3 scripts/build_checklist.py    # refresh data/checklist.json
  python3 scripts/validate.py           # links, JSON, skills, review dates
  python3 -m unittest discover -s tests # script tests
  ```
- Never edit files under `skills/*/references/` directly; they are generated copies.
- The scripts must stay standard-library only and run on Python 3.10+.
- Don't commit real or realistic-looking secrets, even in tests. Build fake ones at runtime.

## Agent skills

Six skills live in [`skills/`](skills/): `website-audit`, `launch-check`, `ai-search-readiness`, `page-speed-debug`, `schema-generator`, `search-console-tracking`. Install them as a Claude Code plugin, with `gh skill install FaizanKhanani/website-growth-playbook`, with `npx skills add FaizanKhanani/website-growth-playbook`, or by copying a skill folder. The same checks run in CI through the GitHub Action in `action.yml`. See [docs/ai-agent-setup.md](docs/ai-agent-setup.md).
