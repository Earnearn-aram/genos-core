"""Render Genos for every runtime from soul.md, skills/ and your profile.

Usage: python3 scripts/build.py [--quiet]
Needs Python 3.11+ (tomllib), no other dependencies.

Reads profile.toml (falls back to profile.example.toml with a warning) and
fills the {{section.key}} placeholders in soul.md and skills/*/SKILL.md.

Outputs (git-ignored, rebuilt on every install / `genos` launch):
  dist/skills/<member>/SKILL.md     every member, incl. genos (Claude app, Claude Code, Gemini)
  dist/claude/agents/<member>.md    Claude Code subagents + the genos main agent
  dist/gemini/genos/                Antigravity / Gemini plugin bundle
"""

import sys

if sys.version_info < (3, 11):
    sys.exit("Genos needs Python 3.11+ (found %d.%d). Install a newer python3 and re-run." % sys.version_info[:2])

import json
import re
import shutil
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
OUT = ROOT / "dist.tmp"  # built here, then swapped into dist/
QUIET = "--quiet" in sys.argv

# Members that need their own context run as subagents (soul.md section 4):
# reviewers, parallel engineers, verbose analysis. The others are skills in
# Genos's own loop. name -> (tier, tools). tier picks the model from the profile;
# tools=None inherits every tool, including MCP connectors.
SUBAGENTS: dict[str, tuple[str, str | None]] = {
    "engineer": ("default", None),
    "data-scientist": ("default", None),
    # Critics report, they don't edit (design tools stay available to view designs).
    "design-critic": ("default", None),
    # Reviews must catch problems and stay read-only. Genos passes the critical
    # model per call for T3 work.
    "tech-lead": ("default", "Read, Grep, Glob, WebSearch, WebFetch"),
}

GENOS_DESCRIPTION = (
    "Act as Genos, {{owner.name}}'s assistant team lead. Use when {{owner.title}} addresses Genos, "
    "asks for a brief or status across projects, or wants work delegated to the AI team "
    "(pm, tech-lead, strategist, researcher, designer, engineer)."
)

CLAUDE_RUNTIME = """## 0. Runtime (Claude Code)

You run as the main session (`claude --agent genos`), usually inside one of {{owner.title}}'s project repos.

- **Core** is not the current directory: use `~/genos`, else an added working dir holding `soul.md` + `memory/growth/status.md`; use absolute paths. Run `git -C ~/genos pull --ff-only` once per session; commit + push Core memory once per session with `memory: ...`.
- **Skills** `pm`, `strategist`, `researcher`, `designer` load in your own loop (Skill tool). **Subagents** (Agent tool, only per the rules in section 4): `tech-lead` (read-only; pass `model: "{{models.claude_critical}}"` only for T3), `design-critic`, `data-scientist`, `engineer` (one per ticket).
- {{owner.title}} can switch your model with `/model`. Suggest `/clear` between unrelated tickets; your memory is in git, so nothing is lost.
- The current repo's CLAUDE.md still applies. A Stop hook occasionally asks for the silent self-review in section 8; usually nothing is new and you simply finish.

"""

GEMINI_RUNTIME = """## 0. Runtime (Gemini / Antigravity)

- Core lives at `~/genos`; read memory from there with absolute paths and commit + push Core memory once per session with `memory: ...`.
- All members are available as skills; `tech-lead`, `design-critic`, `data-scientist` and `engineer` are also subagents for fresh-context or parallel work.
- Default model `{{models.gemini_default}}`; use `{{models.gemini_critical}}` for T3 when available and say which one ran.

"""

PLACEHOLDER = re.compile(r"\{\{\s*([a-z_]+)\.([a-z_]+)\s*\}\}")


def log(msg: str) -> None:
    if not QUIET:
        print(msg)


def load_profile() -> dict:
    path = ROOT / "profile.toml"
    if not path.exists():
        path = ROOT / "profile.example.toml"
        print("warning: no profile.toml, using profile.example.toml "
              "(cp profile.example.toml profile.toml and edit it)", file=sys.stderr)
    with path.open("rb") as f:
        profile = tomllib.load(f)
    # Optional keys.
    profile.setdefault("owner", {}).setdefault("background", "")
    return profile


def render(text: str, profile: dict, where: str) -> str:
    def sub(m: re.Match) -> str:
        section, key = m.group(1), m.group(2)
        try:
            return str(profile[section][key])
        except KeyError:
            raise SystemExit(f"{where}: unknown placeholder {m.group(0)} (add it to your profile)")
    return PLACEHOLDER.sub(sub, text)


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with frontmatter")
    _, fm, body = text.split("---\n", 2)
    meta = {}
    for line in fm.strip().splitlines():
        key, _, value = line.partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = json.loads(value) if value[0] == '"' else value[1:-1]
        meta[key.strip()] = value
    return meta, body.strip()


def frontmatter(**fields: str) -> str:
    # Descriptions contain ": " and come from the profile, so quote every value
    # (a JSON string is a valid YAML double-quoted scalar).
    return "---\n" + "".join(
        f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in fields.items() if v
    ) + "---\n"


def soul_body(profile: dict) -> str:
    text = render((ROOT / "soul.md").read_text(encoding="utf-8"), profile, "soul.md")
    lines = text.splitlines()
    # Drop the header note ('>' lines right after the title).
    kept = [ln for i, ln in enumerate(lines) if not (i < 6 and ln.startswith(">"))]
    text = "\n".join(kept).strip()
    while "\n\n\n" in text:
        text = text.replace("\n\n\n", "\n\n")
    return text


def with_runtime(body: str, runtime: str) -> str:
    title, _, rest = body.partition("\n")
    return f"{title}\n\n{runtime}{rest.strip()}\n"


def members(profile: dict) -> dict[str, tuple[str, str]]:
    """name -> (description, body), rendered."""
    out = {"genos": (render(GENOS_DESCRIPTION, profile, "genos"), soul_body(profile))}
    for d in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").exists()):
        where = f"skills/{d.name}/SKILL.md"
        meta, body = split_frontmatter(render((d / "SKILL.md").read_text(encoding="utf-8"), profile, where))
        out[d.name] = (meta["description"], body)
    return out


def note(source: str) -> str:
    return f"<!-- GENERATED from {source} by scripts/build.py. Do not edit by hand. -->\n\n"


def source_of(name: str) -> str:
    return "soul.md" if name == "genos" else f"skills/{name}/SKILL.md"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    log(f"wrote {path.relative_to(OUT)}")


def build_skills(team: dict) -> None:
    for name, (desc, body) in team.items():
        write(OUT / "skills" / name / "SKILL.md",
              frontmatter(name=name, description=desc) + "\n" + note(source_of(name)) + body + "\n")


def build_claude(team: dict, profile: dict) -> None:
    models = profile["models"]
    agents = OUT / "claude" / "agents"
    desc, body = team["genos"]
    write(agents / "genos.md",
          frontmatter(name="genos", description=desc, model=models["claude_default"]) + "\n"
          + note("soul.md") + with_runtime(body, render(CLAUDE_RUNTIME, profile, "runtime")))
    for name, (tier, tools) in SUBAGENTS.items():
        desc, body = team[name]
        write(agents / f"{name}.md",
              frontmatter(name=name, description=desc, model=models[f"claude_{tier}"], tools=tools or "")
              + "\n" + note(source_of(name)) + body + "\n")


def build_gemini(team: dict, profile: dict) -> None:
    models = profile["models"]
    plugin = OUT / "gemini" / "genos"
    manifest = {
        "name": "genos",
        "displayName": "Genos",
        "description": render("Genos — {{owner.name}}'s assistant team lead, with team skills, "
                              "subagents and a memory protocol.", profile, "plugin.json"),
        "suggestedPrompts": [
            "Genos, status across all projects",
            "Genos, review the board",
            "Genos, kick off research on a new idea",
        ],
    }
    write(plugin / "plugin.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    _, body = team["genos"]
    write(plugin / "rules" / "AGENTS.md",
          note("soul.md") + with_runtime(body, render(GEMINI_RUNTIME, profile, "runtime")))
    hooks = {"genos-self-review": {"Stop": [{
        "type": "command",
        "command": 'python3 "$HOME/genos/scripts/hooks/self_review.py"',
        "timeout": 10,
    }]}}
    write(plugin / "hooks.json", json.dumps(hooks, indent=2) + "\n")
    for name in team:
        shutil.copytree(OUT / "skills" / name, plugin / "skills" / name, dirs_exist_ok=True)
    for name, (tier, _) in SUBAGENTS.items():
        desc, body = team[name]
        write(plugin / "agents" / f"{name}.md",
              frontmatter(name=name, description=desc, model=models[f"gemini_{tier}"]) + "\n"
              + note(source_of(name)) + body + "\n")


def main() -> None:
    profile = load_profile()
    team = members(profile)
    if OUT.exists():
        shutil.rmtree(OUT)
    build_skills(team)
    build_claude(team, profile)
    build_gemini(team, profile)
    # Swap only after a complete build. Installed symlinks point at stable paths
    # inside dist/, so they resolve again as soon as the swap is done.
    old = ROOT / "dist.old"
    if old.exists():
        shutil.rmtree(old)
    if DIST.exists():
        DIST.rename(old)
    OUT.rename(DIST)
    if old.exists():
        shutil.rmtree(old)
    log(f"Genos built for {profile['owner']['name']} -> dist/")


if __name__ == "__main__":
    main()
