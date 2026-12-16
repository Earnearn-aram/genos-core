#!/usr/bin/env bash
# Make Genos available in Google Antigravity / Gemini on this machine.
#
#   git clone https://github.com/<you>/<your-private-copy> ~/genos
#   cp ~/genos/profile.example.toml ~/genos/profile.toml   # then edit it
#   ~/genos/scripts/install_gemini.sh
#
# Builds dist/ from your profile, links the plugin into
# ~/.gemini/config/plugins/genos and the skills into ~/.gemini/config/skills/,
# and makes sure ~/genos points to Core. Re-run (or run scripts/build.py)
# after editing soul.md, a skill or your profile. Safe to re-run.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 "$REPO/scripts/build.py"

PLUGIN_TARGET="$HOME/.gemini/config/plugins"
mkdir -p "$PLUGIN_TARGET"
if [ -e "$PLUGIN_TARGET/genos" ] && [ ! -L "$PLUGIN_TARGET/genos" ]; then
  echo "skip $PLUGIN_TARGET/genos (a real folder already exists; move it away to let Genos manage it)"
else
  ln -sfn "$REPO/dist/gemini/genos" "$PLUGIN_TARGET/genos"
  echo "linked plugin $PLUGIN_TARGET/genos"
fi

SKILLS_TARGET="$HOME/.gemini/config/skills"
mkdir -p "$SKILLS_TARGET"
for d in "$REPO"/dist/skills/*/; do
  name="$(basename "$d")"
  dest="$SKILLS_TARGET/$name"
  if [ -e "$dest" ] && [ ! -L "$dest" ]; then
    echo "skip $dest (a real folder already exists)"
    continue
  fi
  ln -sfn "${d%/}" "$dest"
  echo "linked skill $dest"
done

if [ "$REPO" != "$HOME/genos" ] && [ "$(readlink "$HOME/genos" 2>/dev/null)" != "$REPO" ]; then
  if [ -e "$HOME/genos" ] || [ -L "$HOME/genos" ]; then
    echo "note: ~/genos exists and is not this repo ($REPO); left it alone"
  else
    ln -s "$REPO" "$HOME/genos"
    echo "linked ~/genos -> $REPO"
  fi
fi

echo
echo "Done. Genos is installed as an Antigravity plugin and available in all workspaces."
