# Use the Playbook with AI Agents

> Last reviewed: December 2026

Turn Claude Code, Codex, Cursor, Gemini CLI or Copilot into a website auditor that follows source-backed rules, runs real checks and measures results.

[← Back to the playbook](../README.md)

---

## 1. Install the skills

**Claude Code (plugin, recommended):**

```text
/plugin marketplace add FaizanKhanani/website-growth-playbook
/plugin install website-growth-playbook@tekshove
```

**GitHub Copilot and any agent, via GitHub CLI 2.90+:**

```bash
gh skill install FaizanKhanani/website-growth-playbook
```

**Any agent that supports Agent Skills (Claude Code, Codex, Cursor, Gemini CLI, Copilot and others):**

```bash
npx skills add FaizanKhanani/website-growth-playbook
```

**Manual:** copy any folder from `skills/` into your agent's skills directory (for Claude Code: `~/.claude/skills/`). Each skill folder is self-contained: its `references/` and `scripts/` travel with it.

## 2. The skills

| Skill | Ask your agent | What you get |
|---|---|---|
| `website-audit` | "Audit https://example.com" | Prioritized findings with evidence, copy-paste fixes and sources |
| `launch-check` | "Is example.com ready to launch?" | The 20-point launch pass, with go / no-go |
| `ai-search-readiness` | "Can ChatGPT and Perplexity cite my site?" | AI crawler access, citable content check, entity consistency, optional `llms.txt` draft |
| `page-speed-debug` | "Why is my homepage slow on mobile?" | LCP, INP and CLS causes from a real Chrome trace, with fixes |
| `schema-generator` | "Add the right schema to this page" | Valid JSON-LD that matches visible content |
| `search-console-tracking` | "Did last month's fixes work?" | Before vs after clicks, impressions and position from Search Console exports |

**Lead generation and marketing:** add the companion `marketing-skills` plugin from the same marketplace (`/plugin install marketing-skills@tekshove`). See [Companion skills for lead generation](https://github.com/FaizanKhanani/website-growth-playbook/blob/main/docs/companion-marketing-skills.md).

## 3. Add a real browser (Chrome DevTools MCP)

Static HTML checks miss JavaScript-rendered content and real performance. Google's [Chrome DevTools MCP server](https://developer.chrome.com/docs/devtools/agents/get-started) lets your agent open the page in Chrome, record a performance trace and read the console and network requests. The `page-speed-debug` and `website-audit` skills use it automatically when it's connected.

```bash
# Claude Code
claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest

# Codex
codex mcp add chrome-devtools -- npx chrome-devtools-mcp@latest

# Gemini CLI
gemini mcp add chrome-devtools npx chrome-devtools-mcp@latest
```

Or add it to any MCP client's config:

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    }
  }
}
```

Needs Node.js and a current Chrome. Then ask: *"Check the performance of https://example.com on mobile and fix the LCP."*

> ⚠️ The browser the MCP server opens can see whatever it visits. Don't point it at logged-in admin pages you don't want an agent to read, and review each action it proposes.

## 4. Measure results in Search Console

Export Search Console reports before and after a change and let the `search-console-tracking` skill compare them. No API keys needed. See [Search Console and Bing](../seo/search-console-and-bing.md#4-track-whether-a-fix-worked).

## 5. Rules every agent follows here

From [`AGENTS.md`](../AGENTS.md): follow the linked official sources, report only what was verified, never invent reviews or results, never guarantee rankings, and don't recommend deprecated tactics (FAQ rich results, special "AI schema").

---

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
