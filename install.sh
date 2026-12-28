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

if [ "$mode" != rules ]; then
  mkdir -p "$config/skills"
  if [ ! -L "$skill" ]; then
    ln -s "$source_dir" "$skill"
  fi
  echo "Linked /ship to $source_dir. Keep this folder in place."
fi
if [ "$mode" != skill ]; then
  mkdir -p "$config"
  if [ -f "$rules" ] && ! cmp -s CLAUDE.md "$rules"; then
    mkdir -p "$config/backups"
    backup=$(mktemp "$config/backups/CLAUDE.md.XXXXXXXX")
    cp "$rules" "$backup"
    echo "Saved your previous rules in $backup."
  fi
  if ! cmp -s CLAUDE.md "$rules"; then
    cp CLAUDE.md "$rules"
  fi
  echo "Review 'My gear' in $rules."
fi
echo "Start a new Claude Code session."
