#!/usr/bin/env python3
"""Copy playbook guides, templates and shared scripts into each skill folder.

The guides in the repo are the single source of truth. Skills get copies so that
each skill folder is self-contained when installed on its own (for example by
copying it into ~/.claude/skills/ or via `npx skills add`).

    python3 scripts/sync_skills.py          # update copies
    python3 scripts/sync_skills.py --check  # exit 1 if any copy is out of date (CI)
"""
import argparse
import filecmp
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_CHECK = "skills/website-audit/scripts/site_check.py"
GSC = "skills/search-console-tracking/scripts/gsc_compare.py"

ALL_GUIDES = [
    "QUICK-WINS.md",
    "seo/technical-seo-checklist.md",
    "seo/on-page-seo-checklist.md",
    "seo/local-seo-google-business-profile.md",
    "seo/ecommerce-seo.md",
    "seo/ai-search-aeo-geo.md",
    "seo/search-console-and-bing.md",
    "schema/json-ld-templates.md",
    "performance/core-web-vitals.md",
    "security/security-headers.md",
    "design/accessibility-checklist.md",
    "design/ui-ux-checklist.md",
    "conversion/landing-page-checklist.md",
    "launch/website-launch-checklist.md",
    "analytics/analytics-and-consent.md",
    "email/email-deliverability.md",
    "platforms/shopify.md",
    "platforms/wordpress.md",
    "platforms/mern.md",
]
ALL_TEMPLATES = [
    "templates/robots.txt", "templates/meta-tags.html", "templates/llms.txt",
    "templates/sitemap.xml", "templates/security.txt", "templates/site.webmanifest",
    "templates/htaccess-redirects.txt", "templates/redirects-nginx.conf",
    "templates/redirects-netlify.txt", "templates/vercel.json",
]

SKILLS = {
    "website-audit": {"references": ALL_GUIDES, "templates": ALL_TEMPLATES, "scripts": []},
    "launch-check": {
        "references": ["QUICK-WINS.md", "launch/website-launch-checklist.md", "security/security-headers.md",
                       "seo/technical-seo-checklist.md", "seo/search-console-and-bing.md",
                       "analytics/analytics-and-consent.md", "email/email-deliverability.md"],
        "templates": ["templates/robots.txt", "templates/meta-tags.html", "templates/sitemap.xml",
                      "templates/security.txt", "templates/site.webmanifest", "templates/htaccess-redirects.txt",
                      "templates/redirects-nginx.conf", "templates/redirects-netlify.txt", "templates/vercel.json"],
        "scripts": [SITE_CHECK],
    },
    "ai-search-readiness": {
        "references": ["seo/ai-search-aeo-geo.md", "schema/json-ld-templates.md", "seo/search-console-and-bing.md",
                       "seo/local-seo-google-business-profile.md", "seo/on-page-seo-checklist.md"],
        "templates": ["templates/robots.txt", "templates/llms.txt"],
        "scripts": [SITE_CHECK],
    },
    "page-speed-debug": {
        "references": ["performance/core-web-vitals.md", "docs/ai-agent-setup.md"],
        "templates": ["templates/meta-tags.html"],
        "scripts": [SITE_CHECK],
    },
    "schema-generator": {
        "references": ["schema/json-ld-templates.md"],
        "templates": [],
        "scripts": [SITE_CHECK],
    },
    "search-console-tracking": {
        "references": ["seo/search-console-and-bing.md", "seo/on-page-seo-checklist.md"],
        "templates": [],
        "scripts": [],
    },
}


def planned():
    """Yield (source, destination) pairs relative to ROOT."""
    for skill, spec in SKILLS.items():
        base = f"skills/{skill}"
        for src in spec["references"]:
            yield src, f"{base}/references/{os.path.basename(src)}"
        for src in spec["templates"]:
            yield src, f"{base}/references/templates/{os.path.basename(src)}"
        for src in spec["scripts"]:
            yield src, f"{base}/scripts/{os.path.basename(src)}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    stale = []
    wanted = set()
    for src, dst in planned():
        s, d = os.path.join(ROOT, src), os.path.join(ROOT, dst)
        wanted.add(os.path.normpath(d))
        if not os.path.exists(s):
            sys.exit(f"missing source: {src}")
        if os.path.normpath(s) == os.path.normpath(d):
            continue
        if not os.path.exists(d) or not filecmp.cmp(s, d, shallow=False):
            stale.append(dst)
            if not args.check:
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copy2(s, d)
    # remove references nobody asked for
    extra = []
    for skill in SKILLS:
        ref = os.path.join(ROOT, "skills", skill, "references")
        for dirpath, _, files in os.walk(ref):
            for f in files:
                p = os.path.normpath(os.path.join(dirpath, f))
                if p not in wanted:
                    extra.append(os.path.relpath(p, ROOT))
                    if not args.check:
                        os.remove(p)
    if args.check:
        if stale or extra:
            print("Skill copies are out of date. Run: python3 scripts/sync_skills.py")
            for f in stale + extra:
                print("  ", f)
            sys.exit(1)
        print("Skill references and scripts are in sync.")
    else:
        print(f"Synced {len(stale)} file(s), removed {len(extra)} stale file(s).")


if __name__ == "__main__":
    main()
