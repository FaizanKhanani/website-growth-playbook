---
name: launch-check
description: Pre-launch and post-redesign check for a website, covering the 20 things people forget most (leaked API keys, exposed .env files, noindex, HTTPS, sitemap and robots.txt, meta tags, social preview, favicon, 404 page, forms, spam protection, legal pages, analytics, Search Console). Returns a go / no-go list. Use before a site goes live, after a migration, or when asked "is this ready to launch?".
---

# Launch Check (Website Growth Playbook)

Decide whether a site is safe to launch, and produce a short punch list for anything that isn't.

## Inputs

- The staging or live URL. If staging is password protected, ask for the live URL or for the user to run the script themselves.
- Optional: the codebase, the list of forms, and whether it replaces an old site (migration).

## Steps

1. Run `python3 scripts/site_check.py <URL>` on the homepage, the contact page and one inner page.
2. If you have the codebase, also search it for secrets that would ship to the browser:
   - Values in client-exposed env vars: `NEXT_PUBLIC_`, `VITE_`, `REACT_APP_`, `PUBLIC_`, `EXPO_PUBLIC_`.
   - Patterns: `sk_live_`, `sk-`, `sk-ant-`, `AKIA`, `service_role`, `-----BEGIN PRIVATE KEY-----`, SMTP passwords.
   - `.env` files committed to git (`git ls-files | grep -i env`).
3. Walk the 20-point launch pass in `references/website-launch-checklist.md`. Mark each item ✅ verified, ❌ failed (with evidence) or ⚠️ needs a human (with the exact test to run).
4. For a migration, also check that old URLs 301 to their new equivalents (ask for the old sitemap or URL list) and follow Google's site move guide linked in the checklist.

## Output

1. **Verdict**: 🟢 Go, 🟡 Go after fixes (list them), or 🔴 No-go (any Critical failure: leaked secret, exposed `.env`/`.git`, `noindex` on live, no HTTPS, forms not delivering).
2. **The 20-point table** with status and evidence.
3. **Fixes** with copy-paste code from `references/templates/` (robots.txt, meta tags, security.txt, sitemap, redirects).
4. **Launch-day tasks**: submit the sitemap in Search Console and Bing, export a Search Console baseline, turn on IndexNow, set up uptime monitoring.

## Rules

- A leaked secret is always Critical: rotate it first, then move it server-side. Never print the full key.
- Never mark something verified that you didn't test. Real-device testing, form delivery and legal review need a human; say so.
- Not legal advice: for privacy policy and cookie consent, check that pages and the banner exist and work, and recommend the user confirms the content with an advisor.
