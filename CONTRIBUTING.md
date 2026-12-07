# Contributing

Thank you for helping keep this playbook accurate and useful.

## What we welcome

- Corrections to outdated or wrong information
- New checklist items that are practical and specific
- New templates (schema, config, code snippets) that are tested
- Clearer wording, fixed typos and broken links

## Rules

1. **Cite a source for every factual claim.** Prefer official documentation: Google Search Central, web.dev, W3C, MDN, schema.org or the platform's own docs.
2. **No promotional links** to tools, agencies or affiliate offers.
3. **No guarantees.** Avoid phrases like "rank #1" or "double your traffic".
4. **Keep items actionable.** Each checklist item should be something a person can do and verify.
5. **Update the "Last reviewed" date** at the top of any guide you change.
6. **Log factual changes** in [CHANGELOG.md](CHANGELOG.md).

## How to contribute

1. Fork the repository
2. Create a branch: `git checkout -b fix/describe-your-change`
3. Make your changes to the guides or templates (never to `skills/*/references/`, which are generated)
4. Run the checks (Python 3.10+, no installs needed):
   ```bash
   python3 scripts/sync_skills.py
   python3 scripts/build_checklist.py
   python3 scripts/validate.py
   python3 -m unittest discover -s tests
   ```
5. Open a pull request explaining what changed and linking your sources

### Changing the scripts

- `site_check.py` and `gsc_compare.py` must use only the Python standard library.
- Add a test in `tests/` for every new check. Plant the problem in the demo site and assert it is found, and make sure the clean demo site still passes.
- Never commit real or realistic-looking secrets, even as test data. Build fake values at runtime.

For larger changes, open an issue first so we can discuss them.

## Questions

Open an issue, or contact [TekShove](https://tekshove.com) at [contact@tekshove.com](mailto:contact@tekshove.com).
