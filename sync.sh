#!/bin/sh
# Owner only: copy the live ~/.claude/CLAUDE.md here, minus the private design rules, and show what changed.
cd "$(dirname "$0")"
python3 - "$HOME/.claude/CLAUDE.md" <<'PY'
import re, sys
s = open(sys.argv[1]).read()
s = re.sub(r"- IMPORTANT: For anything visual.*\n", "", s)
s = re.sub(r"# Design rules\n\n@~/.claude/DESIGN.md\n\n", "", s)
open("CLAUDE.md", "w").write(s)
PY
git --no-pager diff --stat
