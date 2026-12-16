# Companion Skills for Lead Generation and Marketing

> Last reviewed: December 2026

The playbook finds and fixes what stops a website from ranking, loading fast and converting. To turn that traffic into leads, pair it with [Marketing Skills by Corey Haines](https://github.com/coreyhaines31/marketingskills): 53 MIT-licensed agent skills for outbound, copy, offers and conversion. Both follow the [Agent Skills](https://agentskills.io) format, so they install side by side in Claude Code, Codex, Cursor, Gemini CLI and Copilot.

[← Back to the playbook](../README.md)

---

## 1. Install both

**Claude Code (one marketplace, two plugins):**

```text
/plugin marketplace add FaizanKhanani/website-growth-playbook
/plugin install website-growth-playbook@tekshove
/plugin install marketing-skills@tekshove
```

The `marketing-skills` entry in this marketplace is pinned to a commit we reviewed. To follow Corey's latest releases instead, install from his marketplace: `/plugin marketplace add coreyhaines31/marketingskills`.

**Any Agent Skills client:**

```bash
npx skills add FaizanKhanani/website-growth-playbook
npx skills add coreyhaines31/marketingskills
```

Install only the skills you need with `npx skills add coreyhaines31/marketingskills --skill cold-email prospecting lead-magnets`.

## 2. Which skill to use for what

| Goal | Skill | Ask your agent |
|---|---|---|
| Find who to contact | `prospecting` | "Who should we target first for our web design offer in Texas?" |
| Write outreach that gets replies | `cold-email` | "Write a 3-step cold email sequence for dental clinics with slow websites" |
| Collect emails from site visitors | `lead-magnets` | "Plan a free website audit checklist we can give away for emails" |
| Make the offer easier to buy | `offers` | "Package our SEO service into three tiers with a guarantee" |
| Rewrite a page that does not convert | `copywriting`, `cro` | "Why is our services page not getting enquiries?" |
| Follow up automatically | `emails` | "Write a 5-email welcome sequence for new leads" |
| Post on LinkedIn and Instagram | `social`, `content-strategy` | "Plan a month of LinkedIn posts that bring enquiries" |
| Get listed and linked | `directory-submissions`, `link-building` | "Which directories are worth listing an agency in?" |
| Plan the whole funnel | `marketing-plan` | "Build a 90-day lead generation plan for a new client" |

## 3. A workflow that uses both

1. **Fix the site first.** Run `website-audit` and fix every Critical and High finding. Leads sent to a page that is slow, broken or invisible to search engines are wasted.
2. **Check AI search.** Run `ai-search-readiness` so ChatGPT, Perplexity and Google AI features can read and cite the site.
3. **Sharpen the page.** Use `copywriting` and `cro` on the landing page, then check it against the [landing page checklist](../conversion/landing-page-checklist.md).
4. **Bring people in.** Use `prospecting`, `cold-email`, `lead-magnets` and `social`.
5. **Measure.** Track form submissions as key events ([analytics guide](../analytics/analytics-and-consent.md)) and compare Search Console before and after with `search-console-tracking`.

## 4. Where the two overlap

Marketing Skills includes its own `seo-audit`, `ai-seo` and `schema` skills. For technical SEO, AI crawler access and structured data, this playbook's skills link every rule to official documentation, so prefer them when the two disagree. In particular, FAQ and HowTo rich results no longer show in Google ([Google Search Central](https://developers.google.com/search/blog/2023/08/howto-faq-changes)), and blocking AI training bots does not remove a site from AI answers ([AI search guide](../seo/ai-search-aeo-geo.md)).

## 5. Rules that apply to both

- Follow each platform's outreach rules and the email laws where your recipients live, such as the US CAN-SPAM Act ([FTC compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- Never invent reviews, testimonials, statistics or results.
- Never guarantee rankings, traffic or sales.

Marketing Skills is a separate project by Corey Haines under the [MIT License](https://github.com/coreyhaines31/marketingskills/blob/main/LICENSE). TekShove lists it as a companion and does not maintain it.
