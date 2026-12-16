# Genos

**A portable AI team lead, defined in plain Markdown.**

Genos gives your AI coding assistant a stable identity, a small team of specialists, rules
about what it may do on its own, and a memory that improves over time. You talk to one
lead; the lead plans, delegates, reviews and reports back.

- **Runtime-agnostic.** The same sources render for Claude Code, the Claude app and
  Google Antigravity / Gemini. Adding another runtime means adding one output to the build.
- **Tool-agnostic.** Your tracker, docs tool and code host are settings, not assumptions.
  Use any of them, or none.
- **No infrastructure.** Markdown files and a few dependency-free Python scripts. No
  server, no database, no account.

## How it works

### One lead, specialists on demand
You talk only to the lead. It loads a specialist's skill into its own context when needed,
and starts a separate subagent only for:
- **independent review**, which needs a fresh context (reviewers never check their own work),
- **parallel work** (one engineer per ticket),
- **long, self-contained work** that would flood the lead's context.

| Member | Runs as | Use for |
|---|---|---|
| `genos` (lead) | main session | planning, delegation, decisions, reporting |
| `pm` | skill | board review, breakdown, estimates, dependencies, status |
| `strategist` | skill | stakeholder communication, meeting prep, storytelling |
| `researcher` | skill | research and quick proofs of concept before planning |
| `designer` | skill | UX/UI: a few small directions first, then one polished design |
| `tech-lead` | subagent, read-only | design, code and plan review |
| `design-critic` | subagent, never edits | usability, accessibility and consistency review |
| `data-scientist` | subagent | data exploration, statistics, baselines; reviews other analyses |
| `engineer` | subagent, one per ticket | one ticket = one branch = one pull request |

Every member is one `SKILL.md`. Add, remove or rewrite members to fit your work.

### Autonomy is earned, hard lines never move
The lead starts at **level 1**: it proposes and prepares, you decide each step. It gains
XP only for outcomes you confirm, and higher levels unlock more independence (routine
work, dispatching engineers, re-planning). A short list of **hard lines** needs your
explicit approval at every level: sending messages outside the team, merging, deploying,
deleting, spending money, granting access, and touching real customer data.

Each project also runs in a **mode** you choose: *Delegate* (the lead runs it and reports),
*Co-pilot* (the lead proposes, you approve) or *Owner-led* (you run it, the lead tracks).

### Core and Workspace are kept apart
- **Core** is this repo: identity, skills, playbooks and anonymised lessons. It belongs to
  you and moves with you from project to project.
- **Workspace** is where project details live (briefs, decisions, people, notes), in
  whatever docs tool the project uses. It may belong to someone else.

Nothing that identifies a customer, employer or private project goes into Core.

### It learns without being asked
At natural checkpoints (work finished, work sent back, a correction, a stated preference)
the lead asks itself whether it learned something **reusable, new and safe to keep**.
Usually it didn't, and it does nothing. When it did, it writes a short `provisional`
lesson and commits it. A lesson becomes `confirmed` when it proves useful again. Changes
to the lead's own rules or skills go through a pull request you review.

### Cost-aware routing
Work is sorted into four tiers, from T0 (trivial) to T3 (critical). Only T3 work
(architecture, security, production, irreversible decisions) goes to the expensive model.
Delegated work ends with a one-line cost summary.

### Research before planning
Uncertain work starts with a research phase: desk research, options, and at most a
half-day proof of concept. It ends with a go / pivot / stop brief before any planning.

## Quick start

> **Keep your copy private.** The lead writes lessons, a journal and notes about how you
> work into `memory/`. Use **Use this template → Private repository** to make your own
> copy, rather than a public fork.

Requirements: Python 3.11+ and git. Genos expects its Core at `~/genos`; the installers
create that link if you clone somewhere else.

```bash
git clone https://github.com/<you>/<your-private-copy> ~/genos
cd ~/genos
cp profile.example.toml profile.toml   # then edit it
```

**Claude Code**
```bash
~/genos/scripts/install.sh     # links agents and skills into ~/.claude and adds a `genos` alias
cd ~/any/project && genos      # rebuilds, then starts Claude Code as the lead
```

**Google Antigravity / Gemini**
```bash
~/genos/scripts/install_gemini.sh   # installs the plugin into ~/.gemini/config/plugins/genos
```

**Claude app**: run `python3 scripts/build.py`, upload each folder in `dist/skills/` as a
skill, and talk to the lead in a project.

To update, run `git -C ~/genos pull`. The `genos` alias rebuilds on every launch; for
Gemini, re-run `install_gemini.sh`.

## Configure

`profile.toml` fills the `{{section.key}}` placeholders in `soul.md` and the skills. It is
git-ignored by default.

```toml
[owner]
name = "Sam"              # your name
title = "Sam"             # how the lead addresses you, e.g. your name, "Boss", "Chief"
language = "English"      # reply language; technical terms stay in English
background = "Runs a small product studio."

[tools]
tracker = "Linear"        # any tracker, or "none"
docs = "Notion"           # any docs tool, or "none"
code_host = "GitLab"      # any code host

[models]
claude_default = "sonnet"
claude_critical = "opus"
gemini_default = "flash"
gemini_critical = "pro"
```

The lead uses whatever connector or CLI your runtime provides for these tools. If one
isn't connected, or is set to `"none"`, it keeps tickets as a table in the project brief
and docs in a `docs/` folder, and tells you so. It never guesses the state of a board.

Other things you can change:
- **Personality and rules:** edit `soul.md`.
- **Team:** add a folder under `skills/` with a `SKILL.md`. To run a member as a subagent
  instead of an in-context skill, add it to `SUBAGENTS` in `scripts/build.py`.
- **Process:** edit the playbooks in `memory/playbooks/` and the templates in `templates/`.
- **Self-review frequency:** set `GENOS_REVIEW_EVERY` (turns, default 15) and
  `GENOS_REVIEW_MIN_MINUTES` (default 45).

After any change, run `python3 scripts/build.py`. Never edit `dist/` by hand.

## Layout

```
soul.md                 # the lead: character, tools, team, routing, modes, autonomy, memory, safety
profile.example.toml    # copy to profile.toml
skills/<member>/        # one SKILL.md per team member
memory/
  about-owner.md        # how you like to work (the lead fills it in)
  workspace.md          # where the current Workspace lives
  design-taste.md       # design likes and dislikes
  playbooks/            # kickoff, research, design, dispatch, merge, self-review, after-action review
  lessons/              # lessons learned (starter-*.md are general examples)
  growth/               # level and XP, XP rules, weekly stats, xp-log/
  journal/              # weekly journal (no customer data)
templates/              # project, kickoff, research and design briefs; decisions; portfolio; review
scripts/
  build.py              # sources + profile -> dist/ (skills, Claude agents, Gemini plugin)
  install.sh            # Claude Code setup
  install_gemini.sh     # Antigravity / Gemini setup
  hooks/self_review.py  # end-of-turn hook that prompts the silent self-review
dist/                   # generated, git-ignored
CLAUDE.md, GEMINI.md    # rules for agents editing this repo (AGENTS.md links to GEMINI.md)
LICENSE
```

## License

MIT. See [LICENSE](LICENSE).
