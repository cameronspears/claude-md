#!/bin/sh
# Check the shared rule without copying private text into the public checkout.
set -eu
cd "$(dirname "$0")"
python3 - "$HOME/.claude/CLAUDE.md" <<'PY'
import sys
from pathlib import Path

def rule(path):
    text = Path(path).read_text()
    start = text.index('# Prove the change\n')
    return text[start:text.index('\n# Code\n', start)]

if rule(sys.argv[1]) != rule('CLAUDE.md'):
    sys.exit('Verification rules differ. Review them manually. No files changed.')
print('Verification rules match. No files changed.')
PY
