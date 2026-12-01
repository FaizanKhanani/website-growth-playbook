# On-Page SEO Checklist

> Last reviewed: December 2026 · Main sources: [Google SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [Creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)

Use this for every page you publish or update: service pages, product pages, blog posts and landing pages.

[← Back to the playbook](../README.md)

---

## 1. Before you write

- [ ] One clear **primary topic** per page. Do not target the same topic on two pages (keyword cannibalization)
- [ ] You know the **search intent**: is the searcher trying to learn, compare, buy or find a location?
- [ ] You looked at what currently ranks and can offer something better: more depth, first-hand experience, original data, clearer steps
- [ ] The page is written for people first. Ask yourself: *would someone bookmark this or share it?*

## 2. Title tag

- [ ] Unique on every page
- [ ] Describes the page accurately and leads with the main topic
- [ ] Includes the brand where it fits: `Web Development Services in Austin | BrandName`
- [ ] Short enough to read in full on mobile. Around 50 to 60 characters is a practical guide, not a Google rule

> Google may rewrite titles that are vague, stuffed or don't match the page. Source: [Influencing title links](https://developers.google.com/search/docs/appearance/title-link)

## 3. Meta description

- [ ] Unique, specific summary of the page with a reason to click
- [ ] Includes the main topic naturally
- [ ] Long enough to fully summarize the page. Google sets no length limit; about 140 to 160 characters is a practical guide to reduce truncation

> Google can show your meta description when it describes the page better than on-page text, but it may also generate its own snippet. Source: [Control your snippets](https://developers.google.com/search/docs/appearance/snippet)

## 4. Headings and structure

- [ ] Exactly one `<h1>` that states what the page is about
- [ ] `<h2>` and `<h3>` follow a logical outline. Do not skip levels for styling
- [ ] The direct answer or main value appears near the top, not after a long intro
- [ ] Short paragraphs, lists and tables where they help scanning

## 5. Content quality (E-E-A-T)

- [ ] Shows **Experience**: real examples, photos, screenshots, results you actually achieved
- [ ] Shows **Expertise**: accurate, specific, up to date
- [ ] Shows **Authoritativeness and Trust**: author name and bio, company details, contact info, sources cited
- [ ] Dates are shown on time-sensitive content, and "last updated" changes only when content truly changes
- [ ] No AI-generated filler published at scale without review. Google's spam policies target scaled content made mainly to rank ([source](https://developers.google.com/search/docs/essentials/spam-policies#scaled-content))

## 6. URL

- [ ] Short, descriptive, lowercase, hyphens: `/blog/core-web-vitals-guide/`
- [ ] No dates or IDs in URLs for evergreen content
- [ ] Don't change a URL that already ranks unless you add a 301 redirect

## 7. Internal links

- [ ] 3 or more relevant internal links **from** other pages **to** this page
- [ ] Links from this page to related services, products or guides
- [ ] Descriptive anchor text ("our WooCommerce development service"), not "click here"
- [ ] No broken internal links

## 8. Images and media

- [ ] Descriptive file names: `blue-running-shoes.webp`, not `IMG_0234.jpg`
- [ ] Meaningful `alt` text on informative images. Empty `alt=""` on decorative ones
- [ ] Modern formats (WebP or AVIF) and correctly sized for their display size
- [ ] `width` and `height` attributes set to prevent layout shift
- [ ] `loading="lazy"` on images below the fold. **Never** on the main hero image

## 9. Structured data

- [ ] Relevant schema added: Organization, LocalBusiness, Product, Article, BreadcrumbList. See [templates](../schema/json-ld-templates.md)
- [ ] Every value in the markup is visible on the page
- [ ] Validated with the [Rich Results Test](https://search.google.com/test/rich-results)

## 10. Social sharing

- [ ] Open Graph tags (`og:title`, `og:description`, `og:image`, `og:url`) set
- [ ] Share image is at least 1200 × 630 px
- [ ] See the [meta tags template](../templates/meta-tags.html)

## 11. After publishing

- [ ] Request indexing via URL Inspection in Search Console for important new pages
- [ ] Share it on your channels and link to it from relevant existing pages
- [ ] Check Search Console after 4 to 8 weeks: which queries show it, and what is the click-through rate?
- [ ] Refresh pages whose rankings or traffic drop

---

**Next:** [Local SEO and Google Business Profile →](local-seo-google-business-profile.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
