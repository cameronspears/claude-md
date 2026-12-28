#!/bin/sh
# Owner only. Keep private paths and retired commands out of the public copy.
set -eu
cd "$(dirname "$0")"
python3 - "$HOME/.claude/CLAUDE.md" <<'PY'
import re, sys
s = open(sys.argv[1]).read()
s = re.sub(r"(?m)^- (?:IMPORTANT: )?For (?:anything visual|any writing).*\n", "", s)
s = re.sub(r"# Design rules\n\n@~/.claude/DESIGN.md\n\n", "", s)
s = re.sub(r"\bweft\b", "kempt", s)
if "/Users/" in s or "/home/" in s:
    sys.exit("Found a local path. Review the source before copying it.")
open("CLAUDE.md", "w").write(s)
PY
git --no-pager diff --stat
