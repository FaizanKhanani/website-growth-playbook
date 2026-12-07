# Copilot instructions

This repository is the Website Growth Playbook. Follow [AGENTS.md](../AGENTS.md) for how to audit websites with it and how to edit it.

Key points:
- Guides are the source of truth; `skills/*/references/` are generated copies. After editing a guide or template run `python3 scripts/sync_skills.py`, `python3 scripts/build_checklist.py`, `python3 scripts/validate.py` and `python3 -m unittest discover -s tests`.
- Every factual rule needs a link to official documentation and an updated "Last reviewed" line.
- Scripts stay Python standard library only (3.10+). Never commit realistic-looking secrets, even in tests.
