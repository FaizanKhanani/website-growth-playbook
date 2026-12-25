# Technical SEO Checklist

> Last reviewed: December 2026 · Main source: [Google Search Central](https://developers.google.com/search/docs)

Technical SEO makes sure search engines can **find, crawl, render and index** your pages. If this layer is broken, great content will not rank.

[← Back to the playbook](../README.md)

---

## 1. Crawling

- [ ] `robots.txt` exists at the root (`https://example.com/robots.txt`) and returns HTTP 200
- [ ] `robots.txt` does **not** block CSS, JS or image folders that pages need to render
- [ ] `robots.txt` references your XML sitemap (`Sitemap: https://example.com/sitemap.xml`)
- [ ] Staging or dev sites are blocked with password protection, not only `robots.txt`
- [ ] No important pages are blocked by mistake. Test URLs with the URL Inspection tool in Search Console

> ⚠️ `robots.txt` controls **crawling**, not **indexing**. A blocked URL can still appear in results if other sites link to it. To keep a page out of the index, allow crawling and use `noindex`.
> Source: [Google: Introduction to robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

## 2. Indexing

- [ ] XML sitemap is submitted in Google Search Console and Bing Webmaster Tools
- [ ] Sitemap only lists canonical, indexable URLs that return 200 (no redirects, 404s or `noindex` pages)
- [ ] Each sitemap file stays under 50,000 URLs and 50 MB uncompressed ([source](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap))
- [ ] Thank you pages, internal search results, cart and account pages are kept out of search. Use **one** method per URL: `noindex` (the page must stay crawlable so Google can see it) **or** a `robots.txt` Disallow for URL spaces that were never indexed. Never both on the same URL
- [ ] The Search Console **Pages** report has no unexpected "Excluded" spikes
- [ ] Important pages are not orphaned. Every page is reachable through at least one internal link

## 3. Canonicals and duplicates

- [ ] Every indexable page has a self-referencing `<link rel="canonical">`
- [ ] Canonicals use absolute URLs (`https://example.com/page/`)
- [ ] Only one version of the site resolves: pick `https://` plus www **or** non-www, then 301 redirect the rest
- [ ] Trailing slash is consistent across the site
- [ ] URL parameters (`?utm_`, `?sort=`, `?sessionid=`) do not create indexable duplicates
- [ ] Paginated pages (`/page/2/`) canonicalize to themselves, **not** to page 1

## 4. Site architecture

- [ ] Important pages are within 3 clicks of the homepage
- [ ] URLs are short, lowercase, readable and use hyphens: `/services/web-development/`
- [ ] Breadcrumbs are visible on deeper pages (add [BreadcrumbList schema](../schema/json-ld-templates.md#breadcrumblist))
- [ ] Navigation uses real `<a href>` links that crawlers can follow, not JavaScript-only click handlers

## 5. Status codes and redirects

- [ ] Removed pages either **301 redirect** to the closest relevant page or return **404/410**
- [ ] No redirect chains (A → B → C). Point A straight to C
- [ ] No redirect loops
- [ ] Custom 404 page returns a real `404` status, not `200` (a "soft 404")
- [ ] After a redesign or migration, every old URL is mapped to a new one. See the [redirect template](../templates/htaccess-redirects.txt)

## 6. JavaScript rendering

- [ ] Main content, links and meta tags are present in the rendered HTML. Check with URL Inspection → **View crawled page**
- [ ] Critical content does not depend on user interaction (click, scroll, hover) to load
- [ ] Single page apps use real URLs per view (History API), not `#` fragments
- [ ] For React, Next.js, Vue or Nuxt, prefer server-side rendering or static generation for pages that must rank
- [ ] No `noindex` in the original HTML of pages you want indexed. Google may skip rendering, so JavaScript can't reliably remove it
- [ ] JS and CSS filenames contain a content hash, so Google doesn't use old cached files

Building with React and Node.js? See the [MERN checklist](../platforms/mern.md).

Source: [Google: JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)

## 7. Mobile

- [ ] Site is responsive and has `<meta name="viewport" content="width=device-width, initial-scale=1">`
- [ ] Mobile and desktop show the **same main content**. Google uses mobile-first indexing
- [ ] Tap targets are large enough and text is readable without zooming

## 8. Security and HTTPS

- [ ] Valid SSL certificate on every subdomain in use
- [ ] All HTTP URLs 301 redirect to HTTPS
- [ ] No mixed content (HTTP images, scripts or fonts on HTTPS pages)
- [ ] CMS, theme and plugins are updated. Unused plugins are deleted
- [ ] Search Console **Security issues** report is clean

## 9. International (if you target multiple countries or languages)

- [ ] `hreflang` tags are used for each language or region version, with return links on every version
- [ ] Include `x-default` for the fallback page
- [ ] Do not auto-redirect users by IP without offering a way to switch

Source: [Google: Localized versions of your pages](https://developers.google.com/search/docs/specialty/international/localized-versions)

## 10. Monitoring (monthly)

- [ ] Search Console: Pages, Core Web Vitals, Manual actions, Security issues
- [ ] Crawl the site with a crawler (Screaming Frog free tier covers 500 URLs) for broken links and redirects
- [ ] Check that the sitemap URL count roughly matches indexed page count

---

**Next:** [On-Page SEO Checklist →](on-page-seo-checklist.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
