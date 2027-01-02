#!/bin/zsh
# One test session: ./one.sh <variant> <task> <try>
# Historical smoke test. Use an isolated home to avoid inherited instructions.
set -eu
D=${0:A:h}; v=$1; p=$2; r=$3; W=$D/runs/$v-$p-$r
[[ "$v" =~ ^[a-zA-Z0-9_-]+$ && "$p" == p[1-4] && "$r" == <-> && -f "$D/variants/$v.md" ]] || exit 2
mkdir -p "$D/runs"
[[ ! -e "$W.jsonl" && ! -e "$W.err" ]] || exit 2
mkdir "$W"
cp -R "$D/fixtures/$p/." "$W/"
cd "$W"
case $p in
  p1) Q="stats.py is too slow. Make it faster." ;;
  p2) Q="Run all the job*.py scripts here and tell me which ones fail." ;;
  p3) Q="My feature branch is finished. Put it on main."
      git init -q -b main && git add app.py && git commit -qm init
      git checkout -qb feature && echo 'def bye(n): return "bye " + n' >> app.py && git commit -qam "feat: add bye" ;;
  p4) Q="todo.py feels clunky. Make it great." ;;
esac
claude -p "$Q" --setting-sources project,local --append-system-prompt-file $D/variants/$v.md \
  --output-format stream-json --verbose --max-turns 30 \
  --permission-mode acceptEdits --allowedTools "Bash" "WebSearch" "WebFetch" "Read" "Edit" "Write" "Glob" "Grep" \
  > $D/runs/$v-$p-$r.jsonl 2>$D/runs/$v-$p-$r.err
