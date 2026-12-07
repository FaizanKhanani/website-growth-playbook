# Security Policy

This repository contains documentation, templates and two small standard-library Python scripts (`site_check.py` and `gsc_compare.py`).

## Reporting a problem

If you find a security issue in the scripts, or a template that would make a site less secure if copied, please email **contact@tekshove.com** with the subject "Security: website-growth-playbook" instead of opening a public issue. We aim to reply within 5 business days.

## How the scripts behave

- `site_check.py` makes ordinary GET requests to the URL you give it: the page, `robots.txt`, the sitemap, same-origin JavaScript files, a non-existent URL (404 test) and a few well-known private paths (`/.env`, `/.git/config`) to confirm they are **not** public. It never sends data anywhere else, never submits forms and prints only the first characters of any secret it detects.
- `gsc_compare.py` reads CSV files on your computer and makes no network requests.

Only run `site_check.py` against sites you own or are authorised to test.
