#!/bin/sh
# One job of research/paley-196-e9e13-run.sh:  sh research/paley-196-e9e13-job.sh MODE CLASS ORDER
# MODE main: E9 (all depths, single time 48) and E13 (both signs) at the four floors;
# MODE force: slice LP solved directly at tau = 0.05, T = 16; MODE ext: E9 only.
set -e
PY=".venv/bin/python -B research/paley-196-e9e13-compute.py"
TAUS="0.25 0.05 0.01 0.001"
E9D="4 16 48 64 256 1024 4096"
E13D="7 16 32 64 128 256"
mode=$1; cls=$2; o=$3
tag=$(echo "$cls-$o" | tr '^' 'e')
case $mode in
  main)
    $PY "$o" --cls "$cls" --tau $TAUS --e9-depths $E9D --single-times 48 > "$OUT/e9-$tag.jsonl"
    $PY "$o" --cls "$cls" --tau $TAUS --e13-depths $E13D > "$OUT/e13-$tag.jsonl" ;;
  force)
    $PY "$o" --cls force --tau 0.05 --e13-depths 16 --force-lp > "$OUT/force-$tag.jsonl" ;;
  ext)
    $PY "$o" --cls "$cls" --tau $TAUS --e9-depths $E9D --single-times 48 > "$OUT/x9-$tag.jsonl" ;;
esac
echo "done $mode $cls $o"
