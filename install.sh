#!/bin/sh
set -eu
cd "$(dirname "$0")"
config="${HOME:?}/.claude"
rules="$config/CLAUDE.md"
skill="$config/skills/ship"
source_dir="$(pwd -P)/ship"

case "$#:${1-}" in
  0:) mode=rules ;;
  1:--with-ship) mode=both ;;
  1:--ship-only) mode=skill ;;
  *) echo "Usage: ./install.sh [--with-ship | --ship-only]" >&2; exit 2 ;;
esac

# Check both destinations before changing either one.
if [ "$mode" != rules ]; then
  if [ ! -f "$source_dir/SKILL.md" ]; then
    echo "Missing ship/SKILL.md. Run this from a complete copy of claude-md." >&2
    exit 1
  fi
  if [ -e "$skill" ] || [ -L "$skill" ]; then
    if [ ! -L "$skill" ] || [ "$(readlink "$skill")" != "$source_dir" ]; then
      echo "You already have $skill. Move it outside the skills folder first. Nothing changed." >&2
      exit 1
    fi
  fi
fi
if [ "$mode" != skill ]; then
  if [ -L "$rules" ] || { [ -e "$rules" ] && [ ! -f "$rules" ]; }; then
    echo "Move the link or folder at $rules before installing. Nothing changed." >&2
    exit 1
  fi
  if [ ! -f CLAUDE.md ]; then
    echo "Missing CLAUDE.md. Run this from a complete copy of claude-md." >&2
    exit 1
  fi
fi

staged=
new_link=
cleanup() {
  if [ -n "$staged" ] && [ -f "$staged" ]; then
    if [ -n "$new_link" ] && [ "$(readlink "$new_link")" = "$source_dir" ]; then
      unlink "$new_link"
    fi
    rm -f "$staged"
  fi
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM

# Finish both copies before linking Ship. A rename in the same folder replaces
# only this name, even if a second hard link points to the old instructions.
if [ "$mode" != skill ]; then
  mkdir -p "$config"
  if ! cmp -s CLAUDE.md "$rules"; then
    staged=$(mktemp "$config/.CLAUDE.md.XXXXXXXX")
    cp CLAUDE.md "$staged"
    if [ -f "$rules" ]; then
      mkdir -p "$config/backups"
      backup=$(mktemp "$config/backups/CLAUDE.md.XXXXXXXX")
      if ! cp "$rules" "$backup"; then
        rm -f "$backup"
        exit 1
      fi
      echo "Saved your previous rules in $backup."
    fi
  fi
fi
if [ "$mode" != rules ]; then
  mkdir -p "$config/skills"
  if [ ! -L "$skill" ]; then
    ln -s "$source_dir" "$skill"
    new_link=$skill
  fi
fi
if [ -n "$staged" ]; then
  mv "$staged" "$rules"
  staged=
fi
if [ "$mode" != rules ]; then
  echo "Linked /ship to $source_dir. Keep this folder in place."
fi
if [ "$mode" != skill ]; then
  echo "Review 'My gear' in $rules."
fi
echo "Start a new Claude Code session."
