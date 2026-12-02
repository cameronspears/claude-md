#!/bin/sh
# Copy CLAUDE.md into ~/.claude, backing up the one already there.
set -e
cd "$(dirname "$0")"; C="$HOME/.claude"; mkdir -p "$C"
if [ -f "$C/CLAUDE.md" ]; then B="$C/backups/CLAUDE.md.$(date +%Y-%m-%d-%H%M%S)"; mkdir -p "$C/backups"; cp "$C/CLAUDE.md" "$B"; echo "Backed up your old file to $B"; fi
cp CLAUDE.md "$C/CLAUDE.md"
echo "Installed. Edit the 'My gear' section in ~/.claude/CLAUDE.md, then start a new Claude Code session."
