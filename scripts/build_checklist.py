#!/usr/bin/env python3
"""Build data/checklist.json: every checklist item in the playbook as structured data.

Each item gets a stable id, its guide, section, text, links and (for Quick Wins)
a priority. Agents, dashboards and task tools can consume this instead of
parsing Markdown.

    python3 scripts/build_checklist.py          # write data/checklist.json
    python3 scripts/build_checklist.py --check  # exit 1 if the file is out of date (CI)
"""
import argparse
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "checklist.json")
GUIDES = [
    ("launch", "launch/website-launch-checklist.md"),
    ("technical-seo", "seo/technical-seo-checklist.md"),
    ("on-page-seo", "seo/on-page-seo-checklist.md"),
    ("local-seo", "seo/local-seo-google-business-profile.md"),
    ("ecommerce-seo", "seo/ecommerce-seo.md"),
    ("shopify", "platforms/shopify.md"),
    ("wordpress", "platforms/wordpress.md"),
    ("mern", "platforms/mern.md"),
    ("ai-search", "seo/ai-search-aeo-geo.md"),
    ("search-console", "seo/search-console-and-bing.md"),
    ("performance", "performance/core-web-vitals.md"),
    ("security", "security/security-headers.md"),
    ("accessibility", "design/accessibility-checklist.md"),
    ("ui-ux", "design/ui-ux-checklist.md"),
    ("conversion", "conversion/landing-page-checklist.md"),
    ("analytics", "analytics/analytics-and-consent.md"),
    ("email", "email/email-deliverability.md"),
]
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def slug(text):
    text = LINK.sub(r"\1", text).strip().lower()
    text = re.sub(r"[`*_]", "", text)
    return "".join(c for c in text if c.isalnum() or c in " -").replace(" ", "-")


def plain(text):
    return re.sub(r"[`*]", "", LINK.sub(r"\1", text)).strip()


def items_from(area, path):
    out, section = [], ""
    for line in open(os.path.join(ROOT, path), encoding="utf-8"):
        h = re.match(r"^(#{2,3}) (.+)", line)
        if h:
            section = h.group(2).strip()
            continue
        m = re.match(r"^\s*- \[ \] (.+)", line)
        if not m:
            continue
        raw = m.group(1).strip()
        text = plain(raw)
        digest = hashlib.sha1(f"{path}|{text}".encode()).hexdigest()[:8]
        out.append({
            "id": f"{area}-{digest}",
            "area": area,
            "guide": path,
            "section": plain(section),
            "anchor": f"{path}#{slug(section)}" if section else path,
            "text": text,
            "links": [u for _, u in LINK.findall(raw) if u.startswith("http")],
        })
    return out


def quick_wins():
    out, prio = [], None
    for line in open(os.path.join(ROOT, "QUICK-WINS.md"), encoding="utf-8"):
        h = re.match(r"^## \S+ (Critical|High|Medium)", line)
        if h:
            prio = h.group(1)
            continue
        m = re.match(r"^\| (\d+) \| (.+?) \| (.+?) \| \[.+?\]\((.+?)\) \|", line)
        if m and prio:
            out.append({"rank": int(m.group(1)), "priority": prio, "fix": plain(m.group(2)),
                        "how_to_check": plain(m.group(3)), "guide": m.group(4)})
    return out


def build():
    items = []
    for area, path in GUIDES:
        items += items_from(area, path)
    return {
        "name": "Website Growth Playbook checklist",
        "source": "https://github.com/FaizanKhanani/website-growth-playbook",
        "license": "MIT",
        "generated_by": "scripts/build_checklist.py",
        "quick_wins": quick_wins(),
        "item_count": len(items),
        "items": items,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    data = json.dumps(build(), indent=2, ensure_ascii=False) + "\n"
    if args.check:
        current = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
        if current != data:
            sys.exit("data/checklist.json is out of date. Run: python3 scripts/build_checklist.py")
        print("data/checklist.json is up to date.")
        return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(data)
    print(f"Wrote {OUT} ({json.loads(data)['item_count']} items, {len(json.loads(data)['quick_wins'])} quick wins)")


if __name__ == "__main__":
    main()
