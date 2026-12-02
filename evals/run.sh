#!/bin/zsh
# Run every variant on every task, twice, then score.
# Usage: ./run.sh [variants...]   (default: before final)
D=${0:A:h}; V=(${@:-before final})
for v in $V; do for p in p1 p2 p3 p4; do for r in 1 2; do echo "$D/one.sh $v $p $r"; done; done; done > $D/runs.txt
if command -v headroom >/dev/null; then headroom run -j 4 < $D/runs.txt; else zsh $D/runs.txt; fi
python3 $D/score.py
