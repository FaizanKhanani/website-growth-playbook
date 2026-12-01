# AGENTS.md

Instructions for AI coding agents (Claude Code, Cursor, Codex, Copilot, Gemini CLI and others) using this repository.

## What this repository is

The Website Growth Playbook: checklists and templates for SEO, AI search, Core Web Vitals, UI/UX, accessibility, security and conversion. Every rule is linked to official documentation where one exists.

## How to use it when auditing or building a website

1. Start with [QUICK-WINS.md](QUICK-WINS.md) for priority order.
2. Use the matching guide for detail:
   - Crawling, indexing, redirects: `seo/technical-seo-checklist.md`
   - Titles, headings, content, images: `seo/on-page-seo-checklist.md`
   - Local businesses: `seo/local-seo-google-business-profile.md`
   - Online stores: `seo/ecommerce-seo.md`
   - AI Overviews, AI Mode, ChatGPT, Perplexity: `seo/ai-search-aeo-geo.md`
   - Structured data: `schema/json-ld-templates.md`
   - Speed: `performance/core-web-vitals.md`
   - Design and accessibility: `design/`
   - Security: `security/security-headers.md`
   - Leads and conversions: `conversion/landing-page-checklist.md`
   - Pre-launch: `launch/website-launch-checklist.md`
3. Copy templates from `templates/` and `schema/` instead of writing them from scratch.

## Rules for agents

- **Follow the sources.** When a checklist item links to official documentation, that documentation wins over general knowledge.
- **Don't recommend deprecated tactics.** FAQ and HowTo rich results no longer appear in Google. `llms.txt` and special "AI schema" are not needed for Google's AI features. See `seo/ai-search-aeo-geo.md`.
- **Only mark up visible content.** Structured data must match what the page shows.
- **Never invent reviews, ratings, testimonials or results.**
- **Never guarantee rankings or traffic.**
- **Use field data for Core Web Vitals.** Lighthouse scores are for debugging, not pass or fail.
- **Report findings by priority:** Critical, High, Medium, as defined in `QUICK-WINS.md`.

## Agent skill

A ready-to-use skill lives in [`skills/website-audit/SKILL.md`](skills/website-audit/SKILL.md). Copy that folder into your agent's skills directory (for example `~/.claude/skills/` for Claude Code).
