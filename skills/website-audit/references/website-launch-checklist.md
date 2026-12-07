# Website Launch Checklist

> Last reviewed: December 2026

Run this before any website goes live, and after any redesign or migration. Each section links to a deeper guide.

[← Back to the playbook](../README.md)

> 🤖 **Automate the first pass:** `python3 skills/website-audit/scripts/site_check.py https://yoursite.com/` checks about half of these in seconds, including leaked API keys, exposed `.env` files, soft 404s, noindex, sitemap, robots.txt, favicon, Open Graph, alt text and analytics. Or ask your agent to run the [`launch-check` skill](../skills/launch-check/SKILL.md).

## The 20-minute launch pass

The fixes people forget most, in the order that protects you best. Each links to its detail below.

| # | Fix | Quick test | Auto-checked |
|---|---|---|---|
| 1 | Secrets are not in front-end code | Search the built JS for `sk_live`, `sk-`, `AKIA`, `service_role`, private keys | ✅ |
| 2 | `.env`, `.git` and backup files are not public | Open `yoursite.com/.env` and `yoursite.com/.git/config`. Both must 404 | ✅ |
| 3 | HTTPS everywhere, HTTP redirects to it | Visit the `http://` and `www` versions | ✅ |
| 4 | Search engines are not blocked (`noindex` removed) | View source, search for `noindex` | ✅ |
| 5 | Sitemap and `robots.txt` live and correct | Open both URLs | ✅ |
| 6 | Unique meta titles and descriptions | View source on 5 key pages | ✅ |
| 7 | Social preview image (Open Graph) | Paste the URL in WhatsApp or LinkedIn | ✅ |
| 8 | Favicon set | Look at the browser tab | ✅ |
| 9 | Mobile responsive, no sideways scrolling | Real phone, not only a resized browser | Partly |
| 10 | Images compressed, sized and with `alt` text | PageSpeed Insights, view source | Partly |
| 11 | Page speed acceptable on mobile | [PageSpeed Insights](https://pagespeed.web.dev/) | No |
| 12 | Custom 404 page that returns a real `404` status | Open `yoursite.com/no-such-page` | ✅ |
| 13 | No broken links | Crawl the site (Screaming Frog free covers 500 URLs) | No |
| 14 | Color contrast passes | [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | No |
| 15 | Forms validate on the **server**, not only in the browser | Submit empty and malformed data with JS turned off | No |
| 16 | Forms have spam protection | Look for a honeypot, Turnstile or reCAPTCHA | ✅ |
| 17 | Every form delivers to the right inbox or CRM | Submit each one yourself | No |
| 18 | Privacy Policy, Terms and cookie consent where required | Footer links, banner on first visit | No |
| 19 | Analytics and conversion tracking working | Real-time report while you submit a form | ✅ |
| 20 | Search Console and Bing Webmaster Tools verified, sitemap submitted | Both dashboards | No |

---

## 1. Content

- [ ] All placeholder text ("Lorem ipsum") and placeholder images are removed
- [ ] Spelling and grammar checked on every page
- [ ] Phone numbers, emails and addresses are correct and consistent
- [ ] Prices, offers and dates are correct
- [ ] Legal pages exist: Privacy Policy, Terms, Cookie Policy (where required), Refund Policy (for stores)
- [ ] Copyright year in the footer is current, or set automatically

## 2. Functionality

- [ ] Every form submits and reaches the correct inbox or CRM. Test each one
- [ ] Forms are validated **on the server** as well as in the browser. Browser checks (`required`, `type="email"`) are for convenience; anyone can bypass them. Test with empty, very long and malformed input
- [ ] Clear error messages appear next to the field that needs fixing, and the user's input is kept
- [ ] Auto-reply emails work and don't go to spam
- [ ] All links work. No 404s (run a crawler)
- [ ] Custom 404 page exists, returns a real `404` status (not `200`, not a redirect to the homepage) and offers navigation, search and contact links
- [ ] Click-to-call (`tel:`), email (`mailto:`) and WhatsApp links work on mobile
- [ ] Search, filters and sorting work
- [ ] **eCommerce:** test a full purchase with a real or test payment, including shipping, taxes, coupons, confirmation emails and refunds
- [ ] Logged-in areas, registration and password reset work

## 3. Cross-device and browser

- [ ] Tested on Chrome, Safari, Firefox and Edge
- [ ] Tested on a real iPhone and a real Android phone, not only browser resizing
- [ ] Tested on tablet
- [ ] No horizontal scrolling on mobile

## 4. SEO ([full technical checklist](../seo/technical-seo-checklist.md))

- [ ] **"Discourage search engines" / `noindex` removed** from the live site (a common launch mistake on WordPress)
- [ ] `robots.txt` allows crawling of the live site. See the [template](../templates/robots.txt)
- [ ] XML sitemap generated and submitted to Google Search Console and Bing Webmaster Tools
- [ ] Every page has a unique title tag and meta description ([on-page checklist](../seo/on-page-seo-checklist.md))
- [ ] One `<h1>` per page
- [ ] Canonical tags point to the live domain, not staging
- [ ] **Redesign or migration:** every old URL is 301 redirected to its new equivalent ([redirect template](../templates/htaccess-redirects.txt)). For a domain change, follow Google's [site move guide](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) and use the Change of Address tool in Search Console
- [ ] Structured data added and validated ([templates](../schema/json-ld-templates.md))
- [ ] Open Graph tags and share image set ([meta tags template](../templates/meta-tags.html))
- [ ] Favicon and app icons set

## 5. Performance ([Core Web Vitals playbook](../performance/core-web-vitals.md))

- [ ] Images compressed, in WebP or AVIF, and correctly sized
- [ ] Caching and CDN enabled
- [ ] PageSpeed Insights checked on mobile for key pages
- [ ] Unused plugins, apps and scripts removed

## 6. Accessibility ([full checklist](../design/accessibility-checklist.md))

- [ ] Keyboard navigation works on every page
- [ ] Color contrast passes
- [ ] Images have appropriate `alt` text
- [ ] Forms have labels
- [ ] WAVE or Lighthouse accessibility audit shows no errors

## 7. Security

- [ ] SSL certificate active. HTTP redirects to HTTPS
- [ ] Admin username is not `admin`. Strong passwords and two-factor authentication on all admin accounts
- [ ] CMS, theme and plugins updated
- [ ] Staging or dev sites are password protected or taken down
- [ ] Automatic off-site backups are scheduled. **Test a restore** at least once
- [ ] Debug mode is off in production, and error pages don't show stack traces
- [ ] **No secrets in front-end code.** API keys for OpenAI, Anthropic, Stripe (`sk_live_`), AWS, email services, database service roles and admin tokens live only on the server. Anything in browser JavaScript, `NEXT_PUBLIC_` / `VITE_` / `REACT_APP_` variables or the page source is public. If a secret ever shipped, **rotate it**, then move the call to a server route ([OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html))
- [ ] `.env`, `.git/`, database dumps and backup files are not reachable from the web
- [ ] Database access rules are on for client-side databases (for example Supabase Row Level Security, Firebase Security Rules)
- [ ] Spam protection on forms: a honeypot field, Cloudflare Turnstile or reCAPTCHA, plus server-side rate limiting
- [ ] [`security.txt`](../templates/security.txt) published so researchers can report problems to you

## 8. Analytics and tracking

- [ ] Analytics installed and receiving data (check real-time reports)
- [ ] Conversion events tracked: form submits, calls, purchases, bookings
- [ ] Google Search Console and Bing Webmaster Tools verified
- [ ] Consent banner works and respects user choices where required. For EEA and UK visitors with Google tags, Consent Mode v2 is set up ([analytics and consent guide](../analytics/analytics-and-consent.md))
- [ ] Domain email authenticated (SPF, DKIM, DMARC) so form notifications and replies reach the inbox ([email deliverability guide](../email/email-deliverability.md))
- [ ] Uptime monitoring set up (many free options exist)

## 9. Business listings

- [ ] Google Business Profile links to the new site ([local SEO guide](../seo/local-seo-google-business-profile.md))
- [ ] Social profiles link to the new site
- [ ] Email signatures updated

## 10. After launch (first 2 weeks)

- [ ] Check Search Console daily for crawl errors and indexing issues
- [ ] Export a Search Console baseline on launch day so you can measure changes later ([tracking guide](../seo/search-console-and-bing.md))
- [ ] Monitor 404 errors and add redirects for any missed URLs
- [ ] Watch analytics for unusual drops in traffic or conversions
- [ ] Collect feedback from real users and the client
- [ ] Hand over logins, documentation and a maintenance plan

---

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
