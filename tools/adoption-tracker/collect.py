#!/usr/bin/env python3
"""Collect daily GitHub repository adoption metrics and archive them as JSON."""
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OWNER = "FaizanKhanani"
REPO = "website-growth-playbook"
API = f"https://api.github.com/repos/{OWNER}/{REPO}"
TOKEN = os.environ.get("GH_TRAFFIC_STATS_TOKEN") or os.environ.get("GITHUB_TOKEN")
if not TOKEN:
    raise SystemExit("Set GH_TRAFFIC_STATS_TOKEN (recommended) or GITHUB_TOKEN.")

def get(path):
    req = urllib.request.Request(
        API + path,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {TOKEN}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "website-growth-playbook-adoption-tracker",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

today = datetime.now(timezone.utc).date().isoformat()
repo = get("")
views = get("/traffic/views")
clones = get("/traffic/clones")
referrers = get("/traffic/popular/referrers")
popular_paths = get("/traffic/popular/paths")
releases = get("/releases?per_page=100")

release_assets = []
for release in releases:
    for asset in release.get("assets", []):
        release_assets.append({
            "release": release.get("tag_name"),
            "asset": asset.get("name"),
            "download_count": asset.get("download_count", 0),
        })

record = {
    "collected_at": datetime.now(timezone.utc).isoformat(),
    "repository": f"{OWNER}/{REPO}",
    "repository_metrics": {
        "stars": repo.get("stargazers_count", 0),
        "forks": repo.get("forks_count", 0),
        "watchers": repo.get("subscribers_count", 0),
        "open_issues": repo.get("open_issues_count", 0),
    },
    "traffic_last_14_days": {
        "views_total": views.get("count", 0),
        "unique_visitors": views.get("uniques", 0),
        "views_by_day": views.get("views", []),
        "clones_total": clones.get("count", 0),
        "unique_cloners": clones.get("uniques", 0),
        "clones_by_day": clones.get("clones", []),
        "top_referrers": referrers,
        "popular_paths": popular_paths,
    },
    "release_asset_downloads": release_assets,
    "interpretation_note": (
        "Clones are not confirmed installations. Views and clones are rolling "
        "14-day metrics; this daily archive preserves each collection snapshot. "
        "Release download counts are cumulative per asset."
    ),
}

out = Path("metrics/adoption") / f"{today}.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(f"Saved {out}")
print(json.dumps({
    "stars": record["repository_metrics"]["stars"],
    "forks": record["repository_metrics"]["forks"],
    "views_14d": views.get("count", 0),
    "unique_visitors_14d": views.get("uniques", 0),
    "clones_14d": clones.get("count", 0),
    "unique_cloners_14d": clones.get("uniques", 0),
    "release_assets": len(release_assets),
}, indent=2))
