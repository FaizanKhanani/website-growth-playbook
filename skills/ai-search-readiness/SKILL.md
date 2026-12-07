---
name: ai-search-readiness
description: Check whether a website can be found, trusted and cited by AI search (Google AI Overviews and AI Mode, ChatGPT search, Claude, Perplexity, Copilot) using official guidance only. Checks AI crawler access by purpose, crawlability, citable content, entity and business-fact consistency, structured data, Bing presence, and drafts an optional llms.txt. Use for AEO, GEO, "AI visibility", "will ChatGPT cite us" or llms.txt requests.
---

# AI Search Readiness (AEO / GEO)

Answer one question with evidence: **can an AI assistant find this site, understand it and quote it?** Separate what official sources confirm from hype.

## Steps

1. **Access.** Run `python3 scripts/site_check.py <URL> --json`. From `facts` and findings, report:
   - Googlebot and Bingbot access (required for Google AI features and Bing-powered assistants).
   - AI **search** bots blocked? (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Blocking these can remove the site from those assistants' answers. Flag as High unless the owner chose it.
   - AI **training** bots blocked? (`GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`). A business choice; it does not affect citations. Report as Info.
   - `noindex` / `nosnippet` limits.
   Use the crawler table in `references/ai-search-aeo-geo.md`.
2. **Content worth citing.** For the 3 to 5 key pages: is there a direct answer to the main buyer question in the first 100 to 150 words? Original facts (prices, process, data, named experts, real photos)? Dates and authorship? Content in HTML text, not only images or PDFs? Google's guide says commodity summaries are less likely to stand out.
3. **Entity consistency.** Compare business name, address, phone, services, prices and hours across the site, Google Business Profile, LinkedIn/Facebook and the Organization/LocalBusiness JSON-LD. List mismatches.
4. **Structured data.** Valid JSON-LD that matches visible content (Organization, LocalBusiness, Product, Article, BreadcrumbList). Use `references/json-ld-templates.md`. It helps understanding; it is not a special AI lever.
5. **Bing.** Ask whether Bing Webmaster Tools is verified and IndexNow is on; see `references/search-console-and-bing.md`.
6. **Optional `llms.txt`.** If the user wants one, draft it from the site's real pages using `references/templates/llms.txt`. State clearly that Google says it isn't needed for its AI features and that no citation benefit is confirmed elsewhere.
7. **Measurement plan.** AI referral tracking in analytics (`chatgpt.com`, `perplexity.ai`, `copilot.microsoft.com`, `gemini.google.com`, `claude.ai`), a monthly manual check of 10 to 20 buyer questions in each assistant, and "How did you hear about us?" with an AI option on forms.

## Output

- **AI readiness summary** (3 sentences) and a table: Area | Status | Evidence | Fix | Source.
- The 30-day plan from `references/ai-search-aeo-geo.md`, adapted to this site.
- `llms.txt` draft only if requested.

## Rules

- Don't claim special "AI schema", content chunking, `llms.txt` or rewriting "for AI" is required for Google. Google's guide says it is not.
- Don't promise citations or traffic from any assistant.
- Never invent statistics about AI traffic. If you cite a number, link its source.
