#!/usr/bin/env python3
"""Repository quality gate (used in CI, runs offline, standard library only).

Checks:
  1. Internal Markdown links point to files and headings that exist
  2. Every JSON and JSON-LD code block in Markdown parses
  3. JSON templates parse
  4. Each skill follows the Agent Skills spec (name rules, matches folder, description 1-1024 chars)
  6. action.yml has the fields GitHub Marketplace needs (name, description, branding)
  5. Each guide has a "Last reviewed" line no older than MAX_AGE_MONTHS (warning only)

    python3 scripts/validate.py
"""
import datetime
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_AGE_MONTHS = 9
MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july",
                                      "august", "september", "october", "november", "december"], 1)}
errors, warnings = [], []


def gh_slug(heading):
    h = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading).strip().lower()
    h = re.sub(r"[`*_]", "", h)
    h = "".join(c for c in h if c.isalnum() or c in " -")
    return h.replace(" ", "-")


def md_files():
    for p in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True):
        rel = os.path.relpath(p, ROOT)
        if rel.startswith(("node_modules", ".git")) or "/references/" in rel:
            continue  # skill references are synced copies of checked files
        yield rel


def anchors_of(rel):
    text = open(os.path.join(ROOT, rel), encoding="utf-8").read()
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    seen, out = {}, set()
    for h in re.findall(r"^#{1,6} (.+)$", text, re.M):
        s = gh_slug(h)
        n = seen.get(s, 0)
        out.add(s if n == 0 else f"{s}-{n}")
        seen[s] = n + 1
    return out


def check_links():
    cache = {}
    for rel in md_files():
        text = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if target.startswith(("http://", "https://", "mailto:")) or target.startswith("../../issues"):
                continue
            path, _, anchor = target.partition("#")
            dest = os.path.normpath(os.path.join(os.path.dirname(rel), path)) if path else rel
            if not os.path.exists(os.path.join(ROOT, dest)):
                errors.append(f"{rel}: broken link -> {target}")
                continue
            if anchor and dest.endswith(".md"):
                cache.setdefault(dest, anchors_of(dest))
                if anchor not in cache[dest]:
                    errors.append(f"{rel}: missing heading #{anchor} in {dest}")


def check_code_blocks():
    for rel in md_files():
        text = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        for lang, body in re.findall(r"```(\w*)\n(.*?)```", text, flags=re.S):
            blocks = []
            if lang == "json":
                blocks = [body]
            elif lang == "html":
                blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, flags=re.S)
            for b in blocks:
                try:
                    json.loads(b)
                except json.JSONDecodeError as e:
                    errors.append(f"{rel}: invalid {lang or 'json'} block: {e.msg} (line {e.lineno})")


def check_json_files():
    for p in glob.glob(os.path.join(ROOT, "templates", "*.json")) + glob.glob(os.path.join(ROOT, "templates", "*.webmanifest")) \
            + glob.glob(os.path.join(ROOT, ".claude-plugin", "*.json")) \
            + glob.glob(os.path.join(ROOT, "plugin.json")):
        try:
            json.load(open(p, encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{os.path.relpath(p, ROOT)}: invalid JSON: {e.msg}")


def check_versions():
    read = lambda *p: open(os.path.join(ROOT, *p), encoding="utf-8").read()
    code = re.search(r'__version__ = "([^"]+)"', read("skills", "website-audit", "scripts", "site_check.py")).group(1)
    for path in ("plugin.json", ".claude-plugin/plugin.json"):
        found = json.loads(read(path)).get("version")
        if found != code:
            errors.append(f"{path}: version {found} does not match site_check.py {code}")


def check_skills():
    for skill_md in glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")):
        folder = os.path.basename(os.path.dirname(skill_md))
        text = open(skill_md, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"skills/{folder}/SKILL.md: missing frontmatter")
            continue
        fm = dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))
        name = fm.get("name", "")
        # Agent Skills spec (agentskills.io): 1-64 chars, lowercase letters, digits and
        # single hyphens, no leading/trailing hyphen, must match the folder name.
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            errors.append(f"skills/{folder}/SKILL.md: name '{name}' breaks the Agent Skills naming rules")
        if fm.get("name") != folder:
            errors.append(f"skills/{folder}/SKILL.md: name '{fm.get('name')}' must match folder '{folder}'")
        desc = fm.get("description", "")
        if not desc or len(desc) > 1024:
            errors.append(f"skills/{folder}/SKILL.md: description missing or over 1024 chars ({len(desc)})")
        for ref in re.findall(r"`((?:references|scripts)/[^`\s]+)`", text):
            if not os.path.exists(os.path.join(os.path.dirname(skill_md), ref)):
                errors.append(f"skills/{folder}/SKILL.md: references missing file {ref}")


def check_freshness():
    today = datetime.date.today()
    for rel in md_files():
        if not re.match(r"^(seo|schema|performance|security|design|conversion|launch|analytics|email|docs)/", rel) and rel != "QUICK-WINS.md":
            continue
        text = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        m = re.search(r"Last reviewed:\s*(\w+)\s+(\d{4})", text)
        if not m:
            errors.append(f"{rel}: missing 'Last reviewed: Month YYYY' line")
            continue
        month = MONTHS.get(m.group(1).lower())
        if not month:
            errors.append(f"{rel}: can't read month '{m.group(1)}'")
            continue
        age = (today.year - int(m.group(2))) * 12 + (today.month - month)
        if age > MAX_AGE_MONTHS:
            warnings.append(f"{rel}: last reviewed {age} months ago, re-check its sources")


def check_action():
    p = os.path.join(ROOT, "action.yml")
    if not os.path.exists(p):
        return
    text = open(p, encoding="utf-8").read()
    for key in ("name:", "description:", "author:", "branding:", "icon:", "color:", "runs:"):
        if key not in text:
            errors.append(f"action.yml: missing '{key}' (required for GitHub Marketplace)")
    m = re.search(r"^description:\s*(.+)$", text, re.M)
    if m and len(m.group(1)) > 125:
        warnings.append("action.yml: keep the description under 125 characters so listings show it in full")


def main():
    check_action()
    check_links()
    check_code_blocks()
    check_json_files()
    check_versions()
    check_skills()
    check_freshness()
    for w in warnings:
        print(f"::warning::{w}" if os.environ.get("GITHUB_ACTIONS") else f"WARN  {w}")
    for e in errors:
        print(f"::error::{e}" if os.environ.get("GITHUB_ACTIONS") else f"ERROR {e}")
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
