---
name: schema-generator
description: Generate valid JSON-LD structured data (Organization, LocalBusiness, WebSite, BreadcrumbList, Article, Product, Service, Person) that matches a page's visible content, following Google's structured data policies. Flags deprecated types (FAQPage, HowTo rich results) and duplicates from plugins. Use when asked to add, fix or review schema markup.
---

# Schema Generator (JSON-LD)

Write structured data that is valid, honest and matches what the page shows.

## Steps

1. Fetch the page (or read the template file) and list the **visible** facts: business name, address, phone, hours, logo, prices, availability, author, dates, breadcrumbs, ratings shown on the page.
2. Run `python3 scripts/site_check.py <URL> --json` and read `facts.jsonld_types` plus any `jsonld-invalid`, `jsonld-duplicate` or `jsonld-deprecated` findings. If a CMS plugin already outputs a type, extend or fix it there instead of adding a second copy.
3. Pick the types from `references/json-ld-templates.md`:
   - Homepage: Organization (or the most specific LocalBusiness subtype) + WebSite.
   - Inner pages: BreadcrumbList.
   - Posts: Article/BlogPosting with author (Person) and dates.
   - Product pages: Product with Offer (price, currency, availability).
   - Use `@id` references so entities link up (`https://site.com/#organization`).
4. Fill values only from visible content. Leave a field out rather than guess.
5. Output the JSON-LD in a `<script type="application/ld+json">` block, plus where to put it for the user's platform (theme file, Rank Math/Yoast settings, Shopify theme, Next.js `<Script>` or metadata).
6. Validate: confirm the JSON parses, then tell the user to test in the Rich Results Test and the Schema Markup Validator.

## Rules

- Only mark up content visible on the page. Hidden or invented data breaks Google's guidelines.
- Never add reviews or ratings that aren't genuine and shown on the page. Self-serving reviews on Organization/LocalBusiness are not eligible for review rich results.
- FAQPage and HowTo markup no longer produce Google rich results. Don't add them for that reason.
- Structured data makes a page eligible for rich results; it never guarantees them.
