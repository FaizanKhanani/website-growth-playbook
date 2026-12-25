# AEO and GEO: What Actually Works in AI Search

> Last reviewed: December 2026 · Main sources: [Google: Optimizing for generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Search Console: Search generative AI control](https://support.google.com/webmasters/answer/16908024), [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a)

**AEO** (Answer Engine Optimization) and **GEO** (Generative Engine Optimization) are names for getting your content cited in AI answers: Google AI Overviews and AI Mode, ChatGPT search, Perplexity, Copilot and similar tools.

There is a lot of hype here. This guide separates what official sources confirm from what is speculation.

[← Back to the playbook](../README.md)

---

## The short version

For Google, AEO and GEO **are SEO**. In its 2026 guide, Google says optimizing for AI search is still SEO, with no special files or markup needed for AI Overviews or AI Mode. The same fundamentals apply: crawlable pages, helpful original content, good page experience and accurate structured data.

Other AI assistants work differently from each other, but they all need to **access** your content and **trust** it enough to cite it.

## ✅ What works (backed by official guidance)

### 1. Let AI and search crawlers access your content
- [ ] Your pages are indexed and allowed to show a **snippet** in Google. Google requires both before a page can appear in its generative AI features ([source](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide))
- [ ] Search Console's **Search generative AI control** is set to **Include**. This is the default. Choosing Exclude keeps your links and content out of AI Overviews and AI Mode ([source](https://support.google.com/webmasters/answer/16908024))
- [ ] You made a **deliberate**, per-purpose decision about AI crawlers in `robots.txt` (table below). Blocking a *training* crawler does not remove you from AI answers. Blocking a *search* crawler can. See the [robots.txt template](../templates/robots.txt)
- [ ] Your site is verified in **Bing Webmaster Tools** with a sitemap submitted and IndexNow on. Bing's index also powers Microsoft Copilot and other partners ([setup guide](search-console-and-bing.md))
- [ ] Important content is in HTML text, not only in images, PDFs or behind logins

#### AI crawlers by purpose

Each company runs separate agents, and blocking one does not block the others.

| Company | Training (opt out of model training) | AI search (lets you be found and cited) | User-triggered fetch |
|---|---|---|---|
| OpenAI ([docs](https://developers.openai.com/api/docs/bots)) | `GPTBot` | `OAI-SearchBot` | `ChatGPT-User` (robots.txt "may not apply") |
| Anthropic ([docs](https://support.claude.com/en/articles/8896518)) | `ClaudeBot` | `Claude-SearchBot` | `Claude-User` |
| Perplexity ([docs](https://docs.perplexity.ai/guides/bots)) | none (states it does not train foundation models) | `PerplexityBot` | `Perplexity-User` (generally ignores robots.txt) |
| Google ([docs](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers)) | `Google-Extended` (Gemini; does **not** affect Search or AI Overviews) | `Googlebot` (Search, AI Overviews, AI Mode) | n/a |
| Apple ([docs](https://support.apple.com/en-us/119829)) | `Applebot-Extended` (a control token; it does not crawl) | `Applebot` (Siri, Spotlight, Safari) | n/a |

**Sensible default for a business that wants leads:** allow every bot in the AI search column. Decide on the training column based on how you feel about model training. It does not change whether you get cited.

### 2. Publish content worth citing
- [ ] Original information: your own data, prices, case results, process, photos, expert opinion
- [ ] Clear, direct answers to the real questions your customers ask
- [ ] Author and company credentials are visible
- [ ] Facts are accurate and kept up to date

Google's guide warns that summarizing what already exists elsewhere is commodity content and is less likely to stand out.

### 3. Keep your business facts consistent everywhere
- [ ] Name, services, location, prices and contact details match on your website, Google Business Profile, social profiles and directories
- [ ] Selling on Shopify? Check your AI shopping channels in the [Shopify checklist](../platforms/shopify.md#4-get-products-into-ai-shopping-channels)
- [ ] Google Business Profile and Merchant Center (for products) are complete and accurate, since Google's AI features use them for local and shopping answers

### 4. Use structured data correctly
- [ ] Use schema where it fits (Organization, LocalBusiness, Product, Article). See [templates](../schema/json-ld-templates.md)
- [ ] Structured data **matches the visible page content**. Google states this directly in its AI features guidance

### 5. Good page experience
- [ ] Fast, mobile friendly, no intrusive pop-ups. See [Core Web Vitals](../performance/core-web-vitals.md)

### 6. Use preview controls if you need to limit use
- [ ] `nosnippet`, `data-nosnippet`, `max-snippet` and `noindex` control what Google can show, including in AI features. More restrictive settings limit how you appear ([source](https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search))

### 7. Bing and Microsoft Copilot

Microsoft rewrote the [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) in 2026 to cover how content is selected for Copilot's AI answers ("grounding"), not only classic results.

- [ ] Each URL focuses on **one topic**, with the essential information near the top of the page. Bing says single-topic pages are more likely to be selected for grounding
- [ ] `data-nosnippet` used on sections you don't want quoted in snippets or AI summaries (Bing supports it, as does Google)
- [ ] Bing Webmaster Tools **AI Performance** report checked monthly: it shows which of your URLs are cited in Microsoft's AI answers and how that changes ([Bing announcement](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview))
- [ ] Sitemap submitted and IndexNow on, so new pages reach Bing fast ([setup](search-console-and-bing.md#2-bing-webmaster-tools-setup))

## ❌ What Google says you can ignore (for Google Search)

From Google's official AI optimization guide:

| Common advice | Google's position |
|---|---|
| Create an `llms.txt` file | Not needed for Google's generative AI features |
| Add special "AI" schema or markup | There is no special schema.org markup required |
| "Chunk" content into small AI-friendly blocks | Not needed |
| Rewrite content specifically for AI | Not needed. Write for people |
| Seek inauthentic brand mentions | Don't. Spam systems target manipulation |
| Focus heavily on structured data for AI visibility | Don't overfocus. It is not a special lever for AI features |

> 💡 `llms.txt` is a community proposal ([llmstxt.org](https://llmstxt.org/)). Some AI tools and coding agents read it, but there is no confirmed benefit in Google Search or for citations elsewhere. If you want one anyway, it takes 15 minutes: use the [llms.txt template](../templates/llms.txt), keep it accurate, and never treat it as a replacement for crawlable HTML pages. The [`ai-search-readiness` skill](../skills/ai-search-readiness/SKILL.md) can draft it from your site.

## ⚠️ Rich results that no longer appear

Many "AEO" guides still recommend these for visibility in Google. They no longer produce rich results:

| Type | Status |
|---|---|
| **FAQ** rich results | Stopped appearing in Google Search on **May 7, 2026** |
| **HowTo** rich results | Fully deprecated in **2023** |
| Course Info, Claim Review, Estimated Salary, Learning Video, Special Announcement, Vehicle Listing, Book Actions | Phased out from **June 2025** |

The markup is still valid schema.org and won't harm you. Just don't expect a visual result in Google from it. A visible FAQ section on the page is still useful for **readers**.

## How to measure AI search visibility

- [ ] **Google Search Console:** the **Generative AI performance report** shows clicks and impressions from AI Overviews and AI Mode by page, country and device. It is available worldwide, but stays hidden until your site has enough AI impressions ([source](https://support.google.com/webmasters/answer/16984139))
- [ ] **Google Analytics:** link Search Console to see the **Generative AI** report inside GA4 ([source](https://support.google.com/analytics/answer/19061024))
- [ ] **Bing Webmaster Tools:** the AI Performance report shows which URLs Microsoft Copilot cites
- [ ] **Analytics:** set up referral tracking for AI assistants (for example `chatgpt.com`, `perplexity.ai`, `copilot.microsoft.com`, `gemini.google.com`)
- [ ] **Manual checks:** ask the top 10 to 20 questions your buyers ask in each assistant every month and record whether you are cited
- [ ] **Leads:** add "How did you hear about us?" to forms with an "AI assistant" option

## A practical 30-day plan

| Week | Focus |
|---|---|
| 1 | Fix crawl and index issues ([technical checklist](technical-seo-checklist.md)). Check `robots.txt` AI crawler rules. Verify Bing Webmaster Tools |
| 2 | Make business facts consistent across website, Google Business Profile and directories |
| 3 | Improve your 5 most important pages with original information and clear answers to buyer questions |
| 4 | Add or fix structured data, then set up AI referral tracking and a monthly manual citation check |

---

**Next:** [JSON-LD Structured Data Templates →](../schema/json-ld-templates.md)

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
