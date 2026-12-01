# JSON-LD Structured Data Templates

> Last reviewed: December 2026 · Main sources: [Google structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery), [schema.org](https://schema.org)

Copy-paste templates. Replace every `REPLACE` value with real information from your page.

[← Back to the playbook](../README.md)

---

## Rules before you start

1. **Use JSON-LD.** It is the format Google recommends. Place it in a `<script type="application/ld+json">` tag in the `<head>` or `<body>`.
2. **Only mark up what is visible on the page.** Hidden or made-up data breaks Google's guidelines and can lead to a manual action.
3. **Validate every template** with the [Rich Results Test](https://search.google.com/test/rich-results) and the [Schema Markup Validator](https://validator.schema.org/).
4. **Structured data makes you eligible for rich results. It does not guarantee them.**
5. Most CMS SEO plugins (Yoast, Rank Math, Shopify themes) already output some schema. Check the page source first so you don't create duplicates.

## Contents

- [Organization](#organization)
- [LocalBusiness](#localbusiness)
- [WebSite](#website)
- [BreadcrumbList](#breadcrumblist)
- [Article / BlogPosting](#article--blogposting)
- [Product](#product)
- [Service](#service)
- [Person](#person)

---

## Organization

Use on the homepage or about page. Helps Google understand your brand, logo and official profiles.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://REPLACE.com/#organization",
  "name": "REPLACE Company Name",
  "url": "https://REPLACE.com/",
  "logo": "https://REPLACE.com/images/logo.png",
  "description": "REPLACE one sentence about what the company does.",
  "email": "hello@REPLACE.com",
  "telephone": "+1-000-000-0000",
  "sameAs": [
    "https://www.linkedin.com/company/REPLACE",
    "https://www.facebook.com/REPLACE",
    "https://www.instagram.com/REPLACE",
    "https://github.com/REPLACE"
  ]
}
</script>
```

Reference: [Google: Organization](https://developers.google.com/search/docs/appearance/structured-data/organization)

---

## LocalBusiness

Use on the homepage or contact page of a business with a physical location or service area. Pick the most specific subtype where one exists (`Plumber`, `Dentist`, `Restaurant`, `ProfessionalService` and so on). Values must match your Google Business Profile.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://REPLACE.com/#localbusiness",
  "name": "REPLACE Business Name",
  "image": "https://REPLACE.com/images/storefront.jpg",
  "url": "https://REPLACE.com/",
  "telephone": "+1-000-000-0000",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "REPLACE 123 Main Street",
    "addressLocality": "REPLACE City",
    "addressRegion": "REPLACE State",
    "postalCode": "REPLACE",
    "addressCountry": "US"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 0.0000,
    "longitude": 0.0000
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "09:00",
      "closes": "17:00"
    }
  ],
  "sameAs": [
    "https://www.facebook.com/REPLACE"
  ]
}
</script>
```

Reference: [Google: Local business](https://developers.google.com/search/docs/appearance/structured-data/local-business)

---

## WebSite

Use once, on the homepage. Helps Google show your preferred site name.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "@id": "https://REPLACE.com/#website",
  "name": "REPLACE Site Name",
  "url": "https://REPLACE.com/",
  "publisher": { "@id": "https://REPLACE.com/#organization" }
}
</script>
```

Reference: [Google: Site names](https://developers.google.com/search/docs/appearance/site-names)

---

## BreadcrumbList

Use on any page below the homepage. Should match the visible breadcrumb trail.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://REPLACE.com/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Services",
      "item": "https://REPLACE.com/services/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Web Development"
    }
  ]
}
</script>
```

The last item can leave out `item` because it is the current page.

Reference: [Google: Breadcrumb](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb)

---

## Article / BlogPosting

Use on blog posts and news articles.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "REPLACE Article Title",
  "description": "REPLACE short summary.",
  "image": [
    "https://REPLACE.com/images/article-16x9.jpg",
    "https://REPLACE.com/images/article-4x3.jpg",
    "https://REPLACE.com/images/article-1x1.jpg"
  ],
  "datePublished": "2026-01-15T09:00:00+00:00",
  "dateModified": "2026-02-01T09:00:00+00:00",
  "author": {
    "@type": "Person",
    "name": "REPLACE Author Name",
    "url": "https://REPLACE.com/about/author-name/"
  },
  "publisher": { "@id": "https://REPLACE.com/#organization" },
  "mainEntityOfPage": "https://REPLACE.com/blog/article-slug/"
}
</script>
```

Reference: [Google: Article](https://developers.google.com/search/docs/appearance/structured-data/article)

---

## Product

Use on single product pages. Price, availability and reviews must match what the page shows.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "REPLACE Product Name",
  "image": [
    "https://REPLACE.com/images/product-1.jpg"
  ],
  "description": "REPLACE product description.",
  "sku": "REPLACE-SKU",
  "brand": {
    "@type": "Brand",
    "name": "REPLACE Brand"
  },
  "offers": {
    "@type": "Offer",
    "url": "https://REPLACE.com/product/slug/",
    "priceCurrency": "USD",
    "price": "49.99",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition"
  }
}
</script>
```

Add `aggregateRating` and `review` **only** if those reviews are genuine and shown on the page. Self-serving reviews about your own business (on LocalBusiness or Organization) are not eligible for review rich results.

Reference: [Google: Product](https://developers.google.com/search/docs/appearance/structured-data/product)

---

## Service

Google has no rich result for `Service`, but it is valid schema.org and describes your offering clearly to machines.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "REPLACE Service Name",
  "serviceType": "REPLACE e.g. Website Development",
  "description": "REPLACE what the service includes.",
  "provider": { "@id": "https://REPLACE.com/#organization" },
  "areaServed": ["United States", "United Kingdom", "Canada", "Australia"],
  "url": "https://REPLACE.com/services/slug/"
}
</script>
```

---

## Person

Use on author pages or a founder's about page.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "REPLACE Full Name",
  "jobTitle": "REPLACE Title",
  "worksFor": { "@id": "https://REPLACE.com/#organization" },
  "url": "https://REPLACE.com/about/",
  "image": "https://REPLACE.com/images/headshot.jpg",
  "sameAs": [
    "https://www.linkedin.com/in/REPLACE",
    "https://github.com/REPLACE"
  ]
}
</script>
```

---

## Types to avoid relying on

| Type | Why |
|---|---|
| `FAQPage` | FAQ rich results stopped appearing in Google Search on May 7, 2026. Valid markup, but no visual result |
| `HowTo` | HowTo rich results were deprecated in 2023 |

See [AEO and GEO: What Actually Works](../seo/ai-search-aeo-geo.md) for the full list.

---

**Next:** [Core Web Vitals Playbook →](../performance/core-web-vitals.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
