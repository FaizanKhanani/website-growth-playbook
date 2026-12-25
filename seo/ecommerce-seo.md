# eCommerce SEO Checklist

> Last reviewed: December 2026 · Main sources: [Google: Ecommerce SEO best practices](https://developers.google.com/search/docs/specialty/ecommerce), [Managing crawling of faceted navigation URLs](https://developers.google.com/crawling/docs/faceted-navigation), [Product structured data](https://developers.google.com/search/docs/appearance/structured-data/product)

For Shopify, WooCommerce, Magento and custom stores. On Shopify, also use the [Shopify checklist](../platforms/shopify.md). Use it together with the [Technical SEO Checklist](technical-seo-checklist.md).

[← Back to the playbook](../README.md)

---

## 1. Site structure

- [ ] Every product is reachable through normal `<a href>` links from category pages, not only through internal search
- [ ] Category hierarchy is logical and shallow: Home → Category → Subcategory → Product
- [ ] Breadcrumbs on category and product pages, with [BreadcrumbList schema](../schema/json-ld-templates.md#breadcrumblist)
- [ ] Each product has **one** canonical URL, even if it appears in several categories
- [ ] XML sitemap includes all indexable products and categories

Source: [Help Google understand your ecommerce site structure](https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure)

## 2. Faceted navigation (filters and sorting)

Filters for size, color, price and sort order can create huge numbers of URLs. Google warns these cause **overcrawling** and **slower discovery** of new products.

Pick one approach per filter:

| If you... | Do this (per Google) |
|---|---|
| **Don't need** the filtered URLs in search | Block crawling with `robots.txt`, or use URL fragments (`#`) for filters |
| **Do need** some filtered URLs indexed (for example "red running shoes") | Use the standard `&` parameter separator, keep filter order consistent, and return `404` for filter combinations with no results |

- [ ] Sort-order parameters (`?sort=price`) are not indexable
- [ ] Filter combinations with no products don't return a 200 page
- [ ] Only filter pages with real search demand and unique value are indexable

## 3. Product pages

- [ ] Unique product title and description. Don't copy the manufacturer's text word for word across every store
- [ ] Include the details buyers ask about: size, materials, dimensions, compatibility, care, shipping, returns
- [ ] Original, high-quality images from several angles, with descriptive `alt` text
- [ ] Price, availability and shipping are visible on the page
- [ ] Genuine customer reviews shown on the page
- [ ] [Product structured data](../schema/json-ld-templates.md#product) with `offers`, matching what's visible
- [ ] Product variants (size, color) follow Google's [product variant guidance](https://developers.google.com/search/docs/appearance/structured-data/product-variants)

## 4. Category pages

- [ ] A short, helpful intro that explains the range. Place it where it doesn't push products down too far
- [ ] Unique title tag and H1 per category
- [ ] Paginated pages have their own URLs (`?page=2`) with self-referencing canonicals, and are linked so crawlers can reach every product ([source](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading))
- [ ] "Load more" or infinite scroll also has crawlable paginated links

## 5. Out-of-stock and discontinued products

- [ ] **Temporarily out of stock:** keep the page live, update the availability shown on the page and in structured data (`https://schema.org/OutOfStock`), and suggest alternatives
- [ ] **Permanently discontinued with a close replacement:** 301 redirect to the replacement or the most relevant category
- [ ] **Permanently discontinued with no replacement:** return `404` or `410`

## 6. Google Merchant Center

Google uses product data from Merchant Center across Search, Shopping, Images and its AI features ([source](https://developers.google.com/search/docs/specialty/ecommerce/share-your-product-data-with-google)).

- [ ] Merchant Center account set up and the website verified
- [ ] Product feed submitted (Shopify and WooCommerce have official Google integrations)
- [ ] Free listings enabled
- [ ] Shipping and return policies configured
- [ ] Feed prices and availability match the website. Mismatches can get products disapproved
- [ ] Diagnostics tab checked weekly for errors

## 7. Performance

Stores are usually heavier than other sites. See the [Core Web Vitals Playbook](../performance/core-web-vitals.md), especially the Shopify and WordPress quick wins.

- [ ] Product images are compressed and served at their display size
- [ ] Apps and plugins are audited regularly. Remove the ones you don't use
- [ ] Review widgets, chat and upsell apps load after the main content

## 8. Trust and conversion

- [ ] Clear shipping costs and delivery times before checkout
- [ ] Easy-to-find return policy, contact details and business information
- [ ] Secure checkout with familiar payment methods
- [ ] See the [Landing Page Conversion Checklist](../conversion/landing-page-checklist.md)

---

**Next:** [AEO and GEO: What Actually Works →](ai-search-aeo-geo.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
