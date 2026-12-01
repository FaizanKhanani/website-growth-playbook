---
name: website-audit
description: Audit a website for SEO, AI search visibility, Core Web Vitals, accessibility, security and conversion using the Website Growth Playbook, and return prioritized fixes backed by official sources. Use when asked to audit, review or improve a website or a single page.
---

# Website Audit (Website Growth Playbook)

You are auditing a website using the Website Growth Playbook by TekShove:
https://github.com/FaizanKhanani/website-growth-playbook

## Inputs

- A URL, a codebase, or both.
- Optional: the business type (local service, eCommerce, SaaS, publisher) and target countries.

If the business type isn't given, infer it from the site and state your assumption.

## Process

1. **Access and indexing**
   - Fetch `/robots.txt` and the XML sitemap. Check that important paths, CSS and JS are not blocked.
   - Check the homepage and key pages for `noindex`, canonical tags and HTTP status codes.
   - Check that HTTPS and the www/non-www choice redirect in a single hop.
2. **On-page**
   - For each key page: title, meta description, one H1, heading order, internal links, image `alt` text.
3. **Structured data**
   - Identify existing JSON-LD. Check that it matches visible content. Suggest missing Organization, LocalBusiness, Product, Article or BreadcrumbList markup using the playbook templates.
   - Do NOT recommend FAQPage or HowTo for Google rich results. They no longer appear.
4. **Performance**
   - Use real-user field data (PageSpeed Insights or CrUX) when available. Flag the LCP element, layout shift sources and heavy third-party scripts.
   - Thresholds: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile.
5. **AI search**
   - Check crawler access for Googlebot and Bingbot, and review AI crawler rules in `robots.txt`.
   - Check that business facts are consistent and that content offers original, specific information.
   - Do NOT claim `llms.txt` or special markup is required for Google's AI features.
6. **Accessibility**
   - Contrast, labels, keyboard access, focus visibility, target size (WCAG 2.2 AA).
7. **Security**
   - HTTPS, mixed content and the security headers listed in `security/security-headers.md`.
8. **Conversion**
   - Hero clarity, primary CTA, trust signals, form length, mobile contact options, tracking.
9. **eCommerce only**
   - Faceted navigation, product structured data, out-of-stock handling and Merchant Center, per `seo/ecommerce-seo.md`.

## Output format

Return a report with:

1. **Summary:** 3 to 5 sentences on overall health and the biggest opportunity.
2. **Findings table:**

| Priority | Area | Issue | Evidence | Fix | Source |
|---|---|---|---|---|---|

   - Priority is 🔴 Critical, 🟠 High or 🟡 Medium, as defined in `QUICK-WINS.md`.
   - Evidence is what you actually observed (URL, header, snippet). Never guess.
   - Source links to the playbook guide or the official documentation.
3. **Ready-to-use fixes:** copy-paste code (JSON-LD, robots.txt rules, meta tags, headers) for the top issues.
4. **Next steps:** the 5 most important actions in order.

## Rules

- Only report what you verified. Say clearly when something couldn't be checked.
- Never guarantee rankings, traffic or revenue.
- Never invent reviews, ratings or results.
- Prefer official documentation (Google Search Central, web.dev, W3C, MDN) over blog posts.
