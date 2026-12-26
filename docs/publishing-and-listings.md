# Publishing and Official Listings (maintainer guide)

> Last reviewed: December 2026

No search engine or platform "endorses" third-party checklists, and this repo never claims it is endorsed by Google, Microsoft, GitHub, OpenAI or Anthropic. What we can do is follow each company's official guidelines (every rule links to them) and get listed in the **official directories** they run. This page is the step-by-step for those listings.

[← Back to the playbook](../README.md)

---

## 0. Before any listing

- [ ] PR merged into `main`, CI green (CI, Action self-test)
- [ ] Repo **About**: description, website `https://tekshove.com`, topics (already set; also add `github-action`, `claude-code-plugin`)
- [ ] **Social preview image** (Settings → General → Social preview): upload [`assets/social-preview.png`](../assets/social-preview.png) (1280 × 640)
- [ ] Community profile at 100% (Insights → Community standards)
- [ ] Settings → Code security: secret scanning and push protection on (already on); turn on **Dependabot alerts** and **CodeQL default setup** for Python
- [ ] Settings → Rules: add a tag ruleset that protects `v*` tags (`gh skill publish` checks for tag protection)

## 1. GitHub Release (do this first)

Every directory below reads releases or tags.

```bash
git checkout main && git pull
git tag -a v1.3.0 -m "v1.3.0"
git push origin v1.3.0
```

Then on GitHub: **Releases → Draft a new release → v1.3.0**, paste the 1.3.0 section of the CHANGELOG, and publish. Optionally add a floating major tag so Action users can pin `@v1` (then update the README example to `@v1`):

```bash
git tag -fa v1 -m "v1" && git push origin v1 --force
```

## 2. GitHub CLI skills (`gh skill`)

GitHub's official tool validates skills against the Agent Skills spec and checks repo security settings.

```bash
gh --version              # needs 2.90.0 or later
gh skill publish --dry-run   # validate only
gh skill publish --tag v1.3.0
```

Users can then install with `gh skill install FaizanKhanani/website-growth-playbook`.

## 3. GitHub Marketplace (the Action)

Requirements: public repo, one `action.yml` at the root, a unique `name` (ours: **Website Growth Check**), and acceptance of the GitHub Marketplace Developer Agreement ([GitHub docs](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/publish-in-github-marketplace)).

1. Open `action.yml` on GitHub and click **Draft a release** in the banner
2. Tick **Publish this Action to the GitHub Marketplace**, accept the agreement if asked
3. Primary category: **Continuous integration**. Secondary: **Code quality**
4. Use tag `v1.3.0`, publish

## 4. Anthropic: Claude plugin directory

Paid Claude plans can submit a GitHub repo that bundles skills through the developer portal ([Anthropic docs](https://claude.com/docs/plugins/submit)).

1. Connect GitHub on claude.ai, open **claude.ai/directory/manage → Submit new → Plugin bundle**
2. Repository `FaizanKhanani/website-growth-playbook`, folder `/` (root)
3. Submit from the TekShove organization that should own the listing long term
4. Set up the update webhook so new releases reach the listing

Pre-check locally: `claude plugin validate .` (passes).

## 5. OpenAI: Codex plugin directory

OpenAI accepts a skills-only Claude Code plugin: `.claude-plugin/plugin.json` with a description and at least one `skills/<name>/SKILL.md` ([OpenAI guide](https://developers.openai.com/plugins/guides/submit-claude-plugin)).

1. Zip the repo at the tagged release
2. In the OpenAI plugin submission portal choose **Create plugin → Skills only**, upload, review the generated `.codex-plugin/plugin.json`, submit

## 6. Community directories (pull requests to other repos)

Each has its own contribution rules; read them first and adapt the entry.

| Directory | What to submit |
|---|---|
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | The whole plugin, through its **External plugin submission** issue form (pull requests are not accepted). Needs the root `plugin.json` and a release tag |
| awesome-seo / awesome-generative-engine-optimization lists | One line linking the repo |
| skills.sh and other Agent Skills indexes | Repo URL (they index `skills/*/SKILL.md`) |

## Listing copy (reuse everywhere)

**Short (≤ 125 characters):**
> Source-backed SEO, AI search and launch checks. 6 agent skills, a GitHub Action and zero-dependency scripts.

**Long:**
> Website Growth Playbook turns official Google, Bing, W3C and OWASP guidance into checklists, templates and tools. Install six agent skills (website audit, launch check, AI search readiness, page speed debug, schema generator, Search Console tracking), run 50+ checks with a zero-dependency script or GitHub Action, and measure whether fixes worked with Search Console exports. It flags leaked API keys, exposed .env files, blocked AI search crawlers and deprecated tactics like FAQ rich results. Every rule links to its source. Built by TekShove.

---

<sub>Maintained by [TekShove](https://tekshove.com). Free to use under the MIT license.</sub>
