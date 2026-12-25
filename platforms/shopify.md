# Shopify Checklist: SEO, AI Channels, Speed and Leads

> Last reviewed: December 2026 · Main sources: [Shopify Help Center: SEO](https://help.shopify.com/en/manual/promoting-marketing/seo), [Shopify theme performance best practices](https://shopify.dev/docs/storefronts/themes/best-practices/performance), [Shopify agentic storefronts](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts)

What Shopify already does for you, what you still need to do, and how to get products into AI shopping channels. Use it with the [eCommerce SEO Checklist](../seo/ecommerce-seo.md).

[← Back to the playbook](../README.md)

---

## 1. What Shopify handles for you

Don't pay an app to redo these. Check that they work, then leave them alone.

| Handled by Shopify | Source |
|---|---|
| `sitemap.xml` and `robots.txt` are generated automatically | [SEO overview](https://help.shopify.com/en/manual/promoting-marketing/seo/seo-overview) |
| Canonical URLs, `hreflang` and per-market sitemaps when you use Markets | [International SEO for markets](https://help.shopify.com/en/manual/markets/seo) |
| Preload hints for render-blocking scripts and stylesheets | [The Shopify platform](https://shopify.dev/docs/storefronts/themes/best-practices/performance/platform) |

## 2. Search basics

- [ ] Domain verified and the store sitemap submitted in Google Search Console ([source](https://help.shopify.com/en/manual/promoting-marketing/seo))
- [ ] Every key product, collection and page has its own title and meta description
- [ ] The theme outputs the title, meta description and `canonical_url` inside `<head>` ([source](https://shopify.dev/docs/storefronts/themes/seo/metadata))
- [ ] `robots.txt.liquid` is only customized for a clear reason. Shopify's default works for most stores, and the template **replaces** the generated file, so save a copy of the current `/robots.txt` and compare first ([source](https://shopify.dev/docs/storefronts/themes/seo/robots-txt))
- [ ] Automatic `hreflang` tags are not duplicated by an app or by hardcoded tags in the theme ([source](https://shopify.dev/docs/storefronts/themes/seo/hreflang))

## 3. Product structured data

Shopify's `structured_data` Liquid filter outputs a `Product`, or a `ProductGroup` when the product has variants. It also supports articles ([source](https://shopify.dev/docs/api/liquid/filters/structured_data)).

```liquid
<script type="application/ld+json">
  {{ product | structured_data }}
</script>
```

- [ ] Product markup appears **once** per product page. Review and SEO apps often add a second copy
- [ ] Price and availability in the markup match what the page shows
- [ ] Reviews are genuine. Google's review guidelines cover fake and undisclosed incentivized reviews ([update log, July 2026](https://developers.google.com/search/updates))
- [ ] Result tested in the [Rich Results Test](https://search.google.com/test/rich-results)

## 4. Get products into AI shopping channels

Agentic storefronts let shoppers find products in ChatGPT, Google AI Mode and Gemini, Microsoft Copilot and Meta. They are **active by default** for eligible stores ([source](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts)).

- [ ] Terms of service, Privacy policy, and Return and refund policy are complete in **Settings → Policies**. Shopify requires all three
- [ ] Channels reviewed in **Sales channels → Agentic**, with a deliberate choice for each one
- [ ] Products are eligible for Shopify Catalog
- [ ] For Google AI Mode and Gemini, the Google & YouTube channel or a Google Merchant Center feed is connected and free of errors
- [ ] Titles, descriptions, options, prices and stock are complete and accurate, because this is the data the channels receive
- [ ] Checkout behavior is understood. It differs by channel and depends on whether agentic checkout is on

> Being in a catalog makes a product **eligible**. Each AI platform still decides what it recommends, so nobody can promise placement.

## 5. Speed (theme code)

- [ ] The LCP image is **never** lazy loaded ([source](https://shopify.dev/docs/storefronts/themes/best-practices/performance/never-lazy-load-lcp-image))
- [ ] The LCP image has `fetchpriority="high"` and is not hidden behind a fade-in animation ([source](https://shopify.dev/docs/storefronts/themes/best-practices/performance))
- [ ] The hero is an `<img>`, not a CSS background image
- [ ] Product details, hero content and navigation are rendered in Liquid and HTML, not built by JavaScript
- [ ] Images use `image_url` with `image_tag`, `widths` and `sizes` ([source](https://shopify.dev/docs/storefronts/themes/best-practices/performance/use-responsive-images))
- [ ] Manual preloads limited to one or two late-discovered resources ([source](https://shopify.dev/docs/storefronts/themes/best-practices/performance/use-preload-resource-hints-sparingly))

Hero image for the first section, following those rules:

```liquid
{{ section.settings.image
  | image_url: width: 1600
  | image_tag:
    loading: 'eager',
    fetchpriority: 'high',
    widths: '600, 900, 1200, 1600',
    sizes: '100vw'
}}
```

## 6. Turn visits into orders and leads

- [ ] Shipping cost, delivery time and returns are clear before checkout
- [ ] Contact, WhatsApp or chat is easy to reach on mobile
- [ ] Unused apps are removed, and leftover app code is cleaned out of the theme
- [ ] Sales tracked by channel, so you can see what AI channels bring
- [ ] [Landing Page Conversion Checklist](../conversion/landing-page-checklist.md) applied to top collections and products

---

**Next:** [WordPress Checklist →](wordpress.md)

**Want this done on your store?** [Talk to TekShove](https://tekshove.com/?utm_source=github&utm_medium=guide&utm_campaign=shopify)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
