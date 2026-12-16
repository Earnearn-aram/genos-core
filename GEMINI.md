# Working in the genos repo (Gemini / Antigravity)

This repo is Genos Core: the identity, skills and memory of an assistant team lead.

- Never add employer or client data (names, people, numbers, schemas, documents). If in doubt, it belongs in the Workspace, not here.
- Never commit secrets or `profile.toml` to a public copy.
- `soul.md` and `skills/*/SKILL.md` are the sources. `{{section.key}}` placeholders come from `profile.toml`. After changing them run `python3 scripts/build.py`; never edit `dist/` by hand (it is git-ignored and rebuilt).
- Changes to `soul.md` or `skills/` go through a PR the owner reviews.
- Files under `memory/journal/` and `memory/growth/xp-log/` are append-only, one file per ISO week.
- Commit messages: `memory: ...`, `soul: ...`, `skills: ...`, `scripts: ...`, `docs: ...`.
