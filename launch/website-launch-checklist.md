# Website Launch Checklist

> Last reviewed: December 2026

Run this before any website goes live, and after any redesign or migration. Each section links to a deeper guide.

[← Back to the playbook](../README.md)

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
- [ ] Auto-reply emails work and don't go to spam
- [ ] All links work. No 404s (run a crawler)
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
- [ ] Debug mode is off in production
- [ ] Spam protection on forms

## 8. Analytics and tracking

- [ ] Analytics installed and receiving data (check real-time reports)
- [ ] Conversion events tracked: form submits, calls, purchases, bookings
- [ ] Google Search Console and Bing Webmaster Tools verified
- [ ] Consent banner works and respects user choices where required
- [ ] Uptime monitoring set up (many free options exist)

## 9. Business listings

- [ ] Google Business Profile links to the new site ([local SEO guide](../seo/local-seo-google-business-profile.md))
- [ ] Social profiles link to the new site
- [ ] Email signatures updated

## 10. After launch (first 2 weeks)

- [ ] Check Search Console daily for crawl errors and indexing issues
- [ ] Monitor 404 errors and add redirects for any missed URLs
- [ ] Watch analytics for unusual drops in traffic or conversions
- [ ] Collect feedback from real users and the client
- [ ] Hand over logins, documentation and a maintenance plan

---

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
