# Core Web Vitals Playbook

> Last reviewed: December 2026 · Main sources: [web.dev Web Vitals](https://web.dev/articles/vitals), [Google: Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals)

How to measure and fix the three metrics Google uses to judge real-user page experience.

[← Back to the playbook](../README.md)

---

## The three metrics

| Metric | Measures | Good | Needs improvement | Poor |
|---|---|---|---|---|
| **LCP** Largest Contentful Paint | Loading: when the main content appears | ≤ 2.5 s | ≤ 4.0 s | > 4.0 s |
| **INP** Interaction to Next Paint | Responsiveness: delay after a click, tap or key press | ≤ 200 ms | ≤ 500 ms | > 500 ms |
| **CLS** Cumulative Layout Shift | Visual stability: how much the layout jumps | ≤ 0.1 | ≤ 0.25 | > 0.25 |

- A page **passes** when all three are "good" at the **75th percentile** of real visits, measured separately for mobile and desktop.
- INP replaced First Input Delay (FID) as a Core Web Vital on **March 12, 2024**.
- Core Web Vitals are part of Google's ranking systems, but Google says relevance and content quality matter more. Treat speed as a tie-breaker for search and a big factor for **conversions**.

## Field data vs lab data

| | Field data (real users) | Lab data (simulated) |
|---|---|---|
| Where | Search Console, PageSpeed Insights top section, CrUX | Lighthouse, PageSpeed Insights lower section, DevTools |
| Used by Google for ranking | ✅ Yes | ❌ No |
| Best for | Knowing if you have a problem | Finding and debugging the cause |

> A Lighthouse score of 100 does not guarantee you pass Core Web Vitals, and a lower score does not mean you fail. Always check field data first.

---

## Fixing LCP (slow loading)

Find your LCP element first: PageSpeed Insights → **Largest Contentful Paint element**. It is usually the hero image or main heading.

**Server**
- [ ] Time to First Byte (TTFB) is under about 0.8 s. Use good hosting, server caching and a CDN
- [ ] Page caching is enabled (WordPress: a caching plugin or host-level cache)
- [ ] HTTP/2 or HTTP/3 enabled

**The LCP image**
- [ ] Served in WebP or AVIF, sized for its display size, with responsive `srcset`
- [ ] **Not** lazy loaded. Remove `loading="lazy"` from the hero image
- [ ] Given priority: `<img src="hero.webp" fetchpriority="high" ...>`
- [ ] Not set as a CSS background image that loads late. A real `<img>` is discovered sooner
- [ ] Not hidden behind a slider or animation that waits for JavaScript

**Render blocking**
- [ ] Critical CSS is inlined or kept small. Unused CSS is removed
- [ ] Non-critical JavaScript uses `defer` or `async`
- [ ] Fonts use `font-display: swap` and the main font is preloaded
- [ ] Third-party scripts (chat widgets, heatmaps, pixels) are delayed until after load or interaction

## Fixing INP (slow interactions)

Find slow interactions with the Chrome DevTools **Performance** panel or the [web-vitals library](https://github.com/GoogleChrome/web-vitals) attribution build.

- [ ] Break up long JavaScript tasks (over 50 ms). Yield to the main thread between chunks of work
- [ ] Remove or delay heavy third-party scripts. They are the most common cause on marketing sites
- [ ] Reduce unused plugins, page builder add-ons and tracking tags
- [ ] Give instant visual feedback on click (button state), then do the heavy work
- [ ] Debounce input handlers (search boxes, filters)
- [ ] Keep the DOM size reasonable. Very large pages make every update slower
- [ ] In React and Next.js: avoid unnecessary re-renders, and split large bundles with dynamic imports

## Fixing CLS (layout jumps)

- [ ] Every `<img>`, `<video>` and `<iframe>` has `width` and `height` attributes (or CSS `aspect-ratio`)
- [ ] Space is reserved for ads, embeds and banners before they load
- [ ] Cookie banners and promo bars overlay the content instead of pushing it down
- [ ] No content is inserted above existing content after load, except in response to user action
- [ ] Web fonts use `font-display: swap` with a fallback font of similar size (or `size-adjust`) to limit text reflow
- [ ] Animations use `transform` and `opacity`, not `top`, `left`, `width` or `height`

---

## WordPress quick wins

Full guide: [WordPress checklist](../platforms/wordpress.md)

- [ ] Use a lightweight theme and avoid stacking several page builder add-on packs
- [ ] One caching plugin only. Several caching plugins conflict
- [ ] Image optimization that converts to WebP and sets dimensions
- [ ] Delete inactive plugins. Audit active ones and remove any you don't need
- [ ] Disable sliders on mobile hero sections, or replace them with a single static image
- [ ] Use a CDN (many hosts include one, or use Cloudflare)

## Shopify quick wins

Full guide: [Shopify checklist](../platforms/shopify.md)

- [ ] Remove apps you no longer use. Some leave code in the theme after removal, so check `theme.liquid`
- [ ] Use Shopify's image CDN with the `image_url` filter and sizes, instead of full-size uploads
- [ ] Keep the hero section simple. Avoid autoplay videos on mobile
- [ ] Limit custom fonts to 2 families and the weights you actually use

## Performance budget (good starting targets)

| Item | Target |
|---|---|
| Total page weight (mobile) | Under 1.5 MB |
| JavaScript (compressed) | Under 300 KB |
| Requests | Under 60 |
| Third-party scripts | Only what you can justify |
| Web font files | 4 or fewer |

These are practical guides, not Google requirements. Adjust them for your site.

---

**Next:** [UI/UX Design Checklist →](../design/ui-ux-checklist.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
