# GitHub Adoption Tracker

> Last reviewed: December 2026

This tracker archives adoption signals for
[FaizanKhanani/website-growth-playbook](https://github.com/FaizanKhanani/website-growth-playbook).

## What it measures

- Repository stars, forks, watchers and open issues.
- GitHub page views and unique visitors.
- Git clones and unique cloners.
- Top GitHub referrers and popular repository paths.
- Cumulative download counts for GitHub Release assets.

## Use it in your own repository

1. Copy these two files into your repository, keeping the same paths:
   - [`.github/workflows/adoption-tracker.yml`](../.github/workflows/adoption-tracker.yml)
   - [`tools/adoption-tracker/collect.py`](../tools/adoption-tracker/collect.py)
2. Follow the one-time setup below. There is nothing to edit: the script tracks
   whichever repository it runs in and needs only the Python standard library.

In a public repository, the saved snapshots are public too, including views,
clones and referrers. Use a private repository, or skip the token, if you don't
want to share them.

## Important limitations

GitHub's traffic API exposes a rolling 14-day window. The scheduled workflow
stores one dated JSON snapshot per day under `metrics/adoption/`, preserving
the observations going forward. It cannot recover traffic from before tracking
was enabled.

A clone is not proof that someone installed, deployed or actively uses the
playbook. GitHub does not expose a definitive installation count for a normal
repository. Confirmed implementations need voluntary reporting, such as a
GitHub issue template or an opt-in form.

Release asset download counts are cumulative counters, not a count of installs.
Files downloaded directly from the repository's Code/ZIP links are not reported
as individual release asset downloads.

## One-time setup

1. Create a fine-grained GitHub Personal Access Token restricted to this
   repository.
2. Grant **Repository permissions → Administration → Read-only**.
3. In this repository, open **Settings → Secrets and variables → Actions**.
4. Add a repository secret named exactly `GH_TRAFFIC_STATS_TOKEN`.
5. Open **Actions → GitHub adoption tracker → Run workflow** for the first
   collection. It will then run daily at 03:17 UTC.

Without the secret the workflow still runs, but it records only the public
metrics (stars, forks, watchers, open issues and release downloads). Traffic
fields are saved as `null`, never as zero, and the run shows a warning.

The workflow also needs the repository Actions setting to allow workflows to
write to the repository (Settings → Actions → General → Workflow permissions).

## Reading the data

Each run creates:

`metrics/adoption/YYYY-MM-DD.json`

The `traffic_last_14_days` section is a rolling snapshot. Do not sum daily
unique visitor or unique cloner values to estimate unique people across months;
the same person can appear on multiple days.

## Manual run

From the repository root:

```bash
GITHUB_REPOSITORY=owner/repo GH_TRAFFIC_STATS_TOKEN=your_token python tools/adoption-tracker/collect.py
```
