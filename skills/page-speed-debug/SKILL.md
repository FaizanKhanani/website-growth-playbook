---
name: page-speed-debug
description: Find and fix slow pages and Core Web Vitals problems (LCP, INP, CLS) using a real Chrome performance trace via Chrome DevTools MCP when available, with PageSpeed Insights field data as the pass/fail source. Returns the exact elements, scripts and code changes to fix. Use for "site is slow", "fix Core Web Vitals", "improve PageSpeed score" or "why is LCP poor".
---

# Page Speed Debug (Core Web Vitals)

Find **why** a page is slow and give code-level fixes. Pass/fail comes from real-user field data; the trace explains the cause.

## Steps

1. **Field data first.** Ask for, or look up, PageSpeed Insights / CrUX results for the URL (mobile). Note LCP, INP and CLS at the 75th percentile and whether there is enough data. Thresholds: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
2. **Quick static checks.** Run `python3 scripts/site_check.py <URL>` for lazy-loaded hero images, missing image dimensions and third-party script hosts.
3. **Real trace (if the `chrome-devtools` MCP server is connected).**
   - Emulate a mid-range phone: `emulate` with CPU throttling 4x and a slow 4G network, mobile viewport.
   - `performance_start_trace` with reload, then `performance_stop_trace`.
   - Use `performance_analyze_insight` for the insights the trace reports (LCP breakdown, render-blocking requests, layout shifts, document latency, third parties).
   - `list_network_requests` to find the heaviest and late-discovered resources.
   - For INP: interact with the main controls (menu, filters, add to cart) while tracing and find long tasks.
   If it is not connected, explain how to add it (see `references/ai-agent-setup.md`) and continue with Lighthouse output the user provides.
4. **Map causes to fixes** using `references/core-web-vitals.md`:
   - LCP: TTFB and caching, hero image format/size/priority, render-blocking CSS/JS, late-discovered images, fonts.
   - INP: long tasks, heavy third-party tags, large DOM, unnecessary re-renders.
   - CLS: missing dimensions, injected banners, font swaps, ads/embeds without reserved space.
5. **Platform-specific fixes** for WordPress, Shopify or Next.js from the same reference.

## Output

| Metric | Field (p75) | Status | Main cause (evidence from trace) | Fix | Expected effect |
|---|---|---|---|---|---|

Then exact code or settings changes, highest impact first, and how to verify each (re-trace, then wait for field data to update over about 28 days).

## Rules

- Never call a page "passing" from a Lighthouse score alone.
- Don't promise a specific score. Explain the cause and the fix.
- Lab numbers vary between runs; run the trace at least twice before concluding.
