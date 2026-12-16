#!/usr/bin/env bash
# Make Genos and the team available in every Claude Code session on this machine.
#
#   git clone https://github.com/<you>/<your-private-copy> ~/genos
#   cp ~/genos/profile.example.toml ~/genos/profile.toml   # then edit it
#   ~/genos/scripts/install.sh
#
# Builds dist/ from your profile, links dist/claude/agents/*.md into
# ~/.claude/agents/ and the in-loop member skills into ~/.claude/skills/
# (symlinks, so a rebuild updates them), adds a `genos` shell alias that
# rebuilds and launches, and registers the self-review Stop hook. Safe to re-run.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 "$REPO/scripts/build.py"

TARGET="$HOME/.claude/agents"
mkdir -p "$TARGET"
for f in "$REPO"/dist/claude/agents/*.md; do
  dest="$TARGET/$(basename "$f")"
  if [ -e "$dest" ] && [ ! -L "$dest" ]; then
    echo "skip $dest (a real file already exists; move it away to let Genos manage it)"
    continue
  fi
  ln -sfn "$f" "$dest"
  echo "linked $dest"
done

# Skills that run in Genos's own loop: every member without a subagent file.
SKILLS_DIR="$HOME/.claude/skills"
mkdir -p "$SKILLS_DIR"
for d in "$REPO"/dist/skills/*/; do
  name="$(basename "$d")"
  [ "$name" = "genos" ] && continue
  [ -e "$REPO/dist/claude/agents/$name.md" ] && continue
  dest="$SKILLS_DIR/$name"
  if [ -e "$dest" ] && [ ! -L "$dest" ]; then
    echo "skip $dest (a real folder already exists)"
    continue
  fi
  ln -sfn "${d%/}" "$dest"
  echo "linked $dest"
done

# Remove our own links that point at members that no longer exist.
for l in "$TARGET"/*.md "$SKILLS_DIR"/*; do
  if [ -L "$l" ] && [ ! -e "$l" ] && [[ "$(readlink "$l")" == "$REPO"/* ]]; then
    rm "$l"; echo "removed stale link $l"
  fi
done

ALIAS="alias genos='python3 \"$REPO/scripts/build.py\" --quiet && GENOS=1 claude --agent genos --add-dir \"$REPO\"'"
# Make sure the rc file of the user's login shell exists, so a fresh machine gets the alias.
case "${SHELL:-}" in
  */zsh) touch "$HOME/.zshrc" ;;
  */bash) touch "$HOME/.bashrc" ;;
esac
added=0
for rc in "$HOME/.zshrc" "$HOME/.bashrc"; do
  [ -f "$rc" ] || continue
  if grep -q "alias genos=" "$rc"; then
    if ! grep -qF "$ALIAS" "$rc"; then
      echo "note: $rc has a different genos alias; to point it at this repo, replace it with:"
      echo "  $ALIAS"
    fi
    added=1
  else
    printf '\n# Genos (Claude Code main session as Genos)\n%s\n' "$ALIAS" >> "$rc"
    echo "added alias to $rc"
    added=1
  fi
done
if [ "$added" = 0 ]; then
  echo "note: no shell rc file found; add this line to your shell config:"
  echo "  $ALIAS"
fi

# Register the self-review Stop hook in ~/.claude/settings.json (it only acts
# when the session runs as Genos). Idempotent; keeps all other settings.
HOOK_CMD="python3 \"$REPO/scripts/hooks/self_review.py\""
python3 - "$HOME/.claude/settings.json" "$HOOK_CMD" <<'PY'
import json, sys
from pathlib import Path
path, cmd = Path(sys.argv[1]), sys.argv[2]
try:
    settings = json.loads(path.read_text()) if path.exists() and path.read_text().strip() else {}
except json.JSONDecodeError as e:
    sys.exit(f"{path} is not valid JSON ({e}); fix or move it, then re-run install.sh")
stop = settings.setdefault("hooks", {}).setdefault("Stop", [])
if any("self_review.py" in h.get("command", "") for group in stop for h in group.get("hooks", [])):
    print("self-review hook already registered")
else:
    stop.append({"hooks": [{"type": "command", "command": cmd, "timeout": 10}]})
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(settings, indent=2) + "\n")
    print(f"registered self-review hook in {path}")
PY

if [ "$REPO" != "$HOME/genos" ] && [ "$(readlink "$HOME/genos" 2>/dev/null)" != "$REPO" ]; then
  if [ -e "$HOME/genos" ] || [ -L "$HOME/genos" ]; then
    echo "note: ~/genos exists and is not this repo ($REPO); left it alone"
  else
    ln -s "$REPO" "$HOME/genos"
    echo "linked ~/genos -> $REPO"
  fi
fi

echo
echo "Done. Open a new terminal, cd into any project, and run: genos"
