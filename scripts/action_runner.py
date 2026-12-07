#!/usr/bin/env python3
"""Runner for the "Website Growth Check" GitHub Action (action.yml).

Checks each URL with site_check.py, writes one combined report to the job
summary, sets outputs (critical, high, medium, report) and fails the job when
an issue at or above the `fail-on` priority is found.

Environment (set by action.yml):
    INPUT_URLS     URLs separated by spaces or new lines
    INPUT_FAIL_ON  critical | high | medium | none
    SCRIPT         path to site_check.py
"""
import importlib.util
import os
import sys

LEVELS = {"critical": ["Critical"], "high": ["Critical", "High"],
          "medium": ["Critical", "High", "Medium"], "none": []}


def load_site_check(path):
    spec = importlib.util.spec_from_file_location("site_check", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["site_check"] = mod
    spec.loader.exec_module(mod)
    return mod


def write_output(name, value):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"{name}={value}\n")


def main():
    urls = os.environ.get("INPUT_URLS", "").split()
    fail_on = os.environ.get("INPUT_FAIL_ON", "critical").strip().lower()
    if fail_on not in LEVELS:
        print(f"::error::fail-on must be one of {', '.join(LEVELS)}; got '{fail_on}'")
        return 2
    if not urls:
        print("::error::Input 'urls' is empty")
        return 2
    sc = load_site_check(os.environ["SCRIPT"])
    counts = {"Critical": 0, "High": 0, "Medium": 0}
    sections = []
    fetch_failed = False
    for url in urls:
        audit = sc.Auditor(url).run()
        for f in audit.findings:
            if f.status in ("fail", "warn") and f.priority in counts:
                counts[f.priority] += 1
                level = "error" if f.priority == "Critical" else "warning"
                print(f"::{level} title={f.priority}: {f.title}::{url} | {f.evidence[:180]}")
        if any(f.id == "fetch" for f in audit.findings):
            fetch_failed = True
        sections.append(sc.to_markdown(audit).replace("# Site check report", f"## {url}", 1))

    header = (f"# Website Growth Check\n\n**{counts['Critical']} critical · {counts['High']} high · "
              f"{counts['Medium']} medium** across {len(urls)} URL(s). Failing on: `{fail_on}`.\n\n"
              "Guides: https://github.com/FaizanKhanani/website-growth-playbook\n\n")
    report = header + "\n\n---\n\n".join(sections)
    path = os.path.join(os.environ.get("RUNNER_TEMP", "."), "website-growth-check.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(report + "\n")
    else:
        print(report)
    write_output("critical", counts["Critical"])
    write_output("high", counts["High"])
    write_output("medium", counts["Medium"])
    write_output("report", path)

    if fetch_failed:
        print("::error::At least one URL could not be fetched")
        return 1
    if any(counts[p] for p in LEVELS[fail_on]):
        print(f"::error::Found issues at or above '{fail_on}'. See the job summary for details and fixes.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
