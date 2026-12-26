#!/usr/bin/env python3
"""Compare Google Search Console performance before and after a fix.

Works with the CSV files Search Console exports from Performance > Search results
> Export (Pages.csv or Queries.csv). No API keys, no OAuth, standard library only.

Two ways to use it:

  1. Two exports (recommended): export the same report for the period BEFORE the
     fix and the same-length period AFTER it.
         python3 gsc_compare.py before/Pages.csv after/Pages.csv

  2. One "Compare" export: in Search Console pick Date > Compare, then export.
     The CSV then has two columns per metric (for example "Last 28 days Clicks"
     and "Previous 28 days Clicks").
         python3 gsc_compare.py Pages.csv

Options:
    --filter /blog/     only rows whose page or query contains this text
    --top 20            rows to show per table (default 15)
    --min-impressions 50  ignore rows with fewer impressions in both periods

Maintained by TekShove: https://github.com/FaizanKhanani/website-growth-playbook
License: MIT
"""

from __future__ import annotations

import argparse
import csv
import io
import re
import sys

METRICS = ("clicks", "impressions", "ctr", "position")


def _num(value: str) -> float:
    v = (value or "").strip().replace(",", "")
    if v.endswith("%"):
        v = v[:-1]
    try:
        return float(v)
    except ValueError:
        return 0.0


def _read(path: str):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        text = fh.read()
    return list(csv.DictReader(io.StringIO(text)))


def _metric_columns(headers):
    """Map metric -> list of header names containing it (case-insensitive)."""
    out = {m: [h for h in headers if re.search(rf"\b{m}\b", h, re.I)] for m in METRICS}
    return out


def _key_column(headers):
    for h in headers:
        if re.search(r"page|quer|country|device|search appearance|date", h, re.I):
            return h
    return headers[0]


def load_single(path):
    rows = _read(path)
    if not rows:
        sys.exit(f"{path}: no rows")
    headers = list(rows[0].keys())
    key = _key_column(headers)
    cols = _metric_columns(headers)
    data = {}
    for r in rows:
        data[r[key]] = {m: _num(r[cols[m][0]]) if cols[m] else 0.0 for m in METRICS}
    return key, data


def load_compare(path):
    """Split a Search Console 'Compare' export into (before, after)."""
    rows = _read(path)
    headers = list(rows[0].keys())
    key = _key_column(headers)
    cols = _metric_columns(headers)
    if not all(len(cols[m]) >= 2 for m in ("clicks", "impressions")):
        return None
    # Search Console lists the newer period first.
    after, before = {}, {}
    for r in rows:
        after[r[key]] = {m: _num(r[cols[m][0]]) if cols[m] else 0.0 for m in METRICS}
        before[r[key]] = {m: _num(r[cols[m][1]]) if len(cols[m]) > 1 else 0.0 for m in METRICS}
    labels = (cols["clicks"][1].replace("Clicks", "").strip(), cols["clicks"][0].replace("Clicks", "").strip())
    return key, before, after, labels


def compare(before, after, flt=None, min_impr=0):
    rows = []
    for k in set(before) | set(after):
        if flt and flt.lower() not in k.lower():
            continue
        b = before.get(k, {m: 0.0 for m in METRICS})
        a = after.get(k, {m: 0.0 for m in METRICS})
        if max(b["impressions"], a["impressions"]) < min_impr:
            continue
        rows.append({
            "key": k,
            "clicks_b": b["clicks"], "clicks_a": a["clicks"], "clicks_d": a["clicks"] - b["clicks"],
            "impr_b": b["impressions"], "impr_a": a["impressions"], "impr_d": a["impressions"] - b["impressions"],
            "pos_b": b["position"], "pos_a": a["position"],
            "ctr_b": b["ctr"], "ctr_a": a["ctr"],
        })
    return rows


def _pct(new, old):
    if old == 0:
        return "new" if new else "0%"
    return f"{(new - old) / old * 100:+.0f}%"


def _pos(p):
    return f"{p:.1f}" if p else "–"


def report(rows, key, labels=("Before", "After"), top=15):
    tb = sum(r["clicks_b"] for r in rows)
    ta = sum(r["clicks_a"] for r in rows)
    ib = sum(r["impr_b"] for r in rows)
    ia = sum(r["impr_a"] for r in rows)
    out = ["# Search Console: before vs after", "",
           f"Periods: **{labels[0]}** vs **{labels[1]}** · Rows compared: {len(rows)} ({key})", "",
           "| Metric | Before | After | Change |", "|---|---|---|---|",
           f"| Clicks | {tb:,.0f} | {ta:,.0f} | {_pct(ta, tb)} |",
           f"| Impressions | {ib:,.0f} | {ia:,.0f} | {_pct(ia, ib)} |",
           f"| CTR | {(tb / ib * 100 if ib else 0):.2f}% | {(ta / ia * 100 if ia else 0):.2f}% | |", ""]

    def table(title, data):
        lines = [f"## {title}", "", f"| {key} | Clicks before | Clicks after | Change | Impr. after | Position before → after |",
                 "|---|---|---|---|---|---|"]
        for r in data[:top]:
            lines.append(f"| {r['key'][:90]} | {r['clicks_b']:,.0f} | {r['clicks_a']:,.0f} | {r['clicks_d']:+,.0f} "
                         f"({_pct(r['clicks_a'], r['clicks_b'])}) | {r['impr_a']:,.0f} | {_pos(r['pos_b'])} → {_pos(r['pos_a'])} |")
        return lines + [""]

    out += table("Biggest gains", sorted([r for r in rows if r["clicks_d"] > 0], key=lambda r: -r["clicks_d"]))
    out += table("Biggest losses", sorted([r for r in rows if r["clicks_d"] < 0], key=lambda r: r["clicks_d"]))
    opp = sorted([r for r in rows if r["impr_a"] > 0 and 4 <= r["pos_a"] <= 15], key=lambda r: -r["impr_a"])
    out += table("Opportunities: high impressions, positions 4 to 15", opp)
    out += ["## How to read this", "",
            "- Compare periods of the **same length** and the same weekdays. Seasonality can look like a win or a loss.",
            "- Search Console data is delayed by about two days, and Google needs time to recrawl. "
            "Judge a fix after 2 to 4 weeks, not 2 days.",
            "- A change in clicks with flat impressions usually means the title or snippet changed CTR. "
            "A change in impressions means rankings or coverage moved.",
            "- Correlation is not proof. Note other changes (seasonality, campaigns, Google updates) next to these numbers.", ""]
    return "\n".join(out)


def main(argv=None):
    # Windows consoles and pipes often default to cp1252, which can't print every character
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Compare Search Console exports before and after a change.")
    ap.add_argument("files", nargs="+", help="before.csv after.csv, or one Compare export")
    ap.add_argument("--filter", help="Only rows containing this text")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--min-impressions", type=float, default=0)
    ap.add_argument("--output", "-o")
    args = ap.parse_args(argv)
    if len(args.files) == 2:
        key, before = load_single(args.files[0])
        _, after = load_single(args.files[1])
        labels = ("Before", "After")
    elif len(args.files) == 1:
        res = load_compare(args.files[0])
        if not res:
            sys.exit("This file has one column per metric. Export with Date > Compare, or pass before.csv after.csv.")
        key, before, after, labels = res
    else:
        sys.exit("Pass one Compare export, or two exports (before then after).")
    rows = compare(before, after, args.filter, args.min_impressions)
    text = report(rows, key, labels, args.top)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        print(f"Report written to {args.output}")
    else:
        print(text)


if __name__ == "__main__":
    main()
