#!/bin/sh
# Round 196, call l2-criterion-necessity: all computations of the report.
# From the repository root:  sh research/paley-196-l2nec-run.sh [job ...]
# Jobs: ladder-small ladder-5e6a ladder-5e6b ladder-5e6c ladder-1e7a ladder-1e7b ladder-1e7c pipeline ns squares-norms
#       parity-ns parity-ladder parity-squares models models-random models-planted models-planted-boundary checks seesaw tables
# Without arguments every job runs in sequence (several hours; the report ran them in parallel,
# one process per job; each process uses one core).
set -e
PY=".venv/bin/python -B"
R=research
run() {
  case "$1" in
    pipeline)   $PY $R/paley-196-l2nec-norms.py 9413 491417 1018097 --tau 0.2 0.05 0.01 > $R/paley-196-l2nec-norms-pipeline.jsonl
                $PY $R/paley-196-l2nec-parity.py 43^2 389^2 9413 151337 --tau 0.05 --depths 128 512 1024 --drift --solver anderson > $R/paley-196-l2nec-parity-pipeline.jsonl ;;
    ladder-small) $PY $R/paley-196-l2nec-norms.py 2017 2029 2053 20021 20029 20089 200009 200017 200029 2000029 2000081 2000093 4000037 4000081 4000093 > $R/paley-196-l2nec-norms-ladder-small.jsonl ;;
    ladder-5e6a) $PY $R/paley-196-l2nec-norms.py 10000121 > $R/paley-196-l2nec-norms-ladder-5e6a.jsonl ;;
    ladder-5e6b) $PY $R/paley-196-l2nec-norms.py 10000141 > $R/paley-196-l2nec-norms-ladder-5e6b.jsonl ;;
    ladder-5e6c) $PY $R/paley-196-l2nec-norms.py 10000169 > $R/paley-196-l2nec-norms-ladder-5e6c.jsonl ;;
    ladder-1e7a) $PY $R/paley-196-l2nec-norms.py 20000033 > $R/paley-196-l2nec-norms-ladder-1e7a.jsonl ;;
    ladder-1e7b) $PY $R/paley-196-l2nec-norms.py 20000069 > $R/paley-196-l2nec-norms-ladder-1e7b.jsonl ;;
    ladder-1e7c) $PY $R/paley-196-l2nec-norms.py 20000077 > $R/paley-196-l2nec-norms-ladder-1e7c.jsonl ;;
    ns)         $PY $R/paley-196-l2nec-norms.py 5^9 1953157 1953233 1953253 17^5 1419877 1419961 1419973 113^3 1442921 1442941 1442989 > $R/paley-196-l2nec-norms-ns.jsonl ;;
    squares-norms) $PY $R/paley-196-l2nec-norms.py 41^2 97^2 229^2 389^2 701^2 1009^2 1409^2 43^2 103^2 227^2 383^2 691^2 1019^2 1399^2 --solver anderson > $R/paley-196-l2nec-norms-squares.jsonl ;;
    parity-ns)  $PY $R/paley-196-l2nec-parity.py 5^9 1953157 1953233 1953253 17^5 1419877 1419961 1419973 113^3 1442921 1442941 1442989 --drift > $R/paley-196-l2nec-parity-ns.jsonl ;;
    parity-ladder) $PY $R/paley-196-l2nec-parity.py 2017 2029 2053 20021 20029 20089 200009 200017 200029 2000029 2000081 2000093 --drift > $R/paley-196-l2nec-parity-ladder.jsonl ;;
    parity-squares) $PY $R/paley-196-l2nec-parity.py 41^2 97^2 229^2 389^2 701^2 1009^2 1409^2 43^2 103^2 227^2 383^2 691^2 1019^2 1399^2 --drift --solver anderson > $R/paley-196-l2nec-parity-squares.jsonl ;;
    models)     $PY $R/paley-196-l2nec-models.py cliques:10 cliques:30 cliques:100 cliques:300 cliques:1000 \
                    balanced:10 balanced:30 balanced:100 balanced:300 balanced:1000 flip:cliques:100 flip:balanced:100 \
                    twocopies:41 twocopies:97 twocopies:229 twocopies:389 twocopies:701 twocopies:43 twocopies:103 twocopies:227 twocopies:383 twocopies:691 \
                    lex:41 lex:97 lex:229 lex:389 lex:701 lex:43 lex:103 lex:227 lex:383 lex:691 flip:twocopies:389 \
                    --depths 2 8 32 128 512 --lp > $R/paley-196-l2nec-models.jsonl ;;
    models-random) $PY $R/paley-196-l2nec-models.py random:1000:1 random:1000:2 random:1000:3 random:10000:1 random:10000:2 random:10000:3 \
                    random:100000:1 random:100000:2 random:100000:3 random:1000000:1 random:1000000:2 random:1000000:3 \
                    --depths 2 8 32 128 512 --lp --solver picard > $R/paley-196-l2nec-models-random.jsonl ;;
    models-planted) $PY $R/paley-196-l2nec-models.py planted:100:278:1 planted:100:123:1 planted:100:100:1 planted:100:83:1 planted:100:59:1 \
                    planted:200:556:1 planted:200:247:1 planted:200:200:1 planted:200:165:1 planted:200:118:1 \
                    planted:400:1111:1 planted:400:494:1 planted:400:400:1 planted:400:331:1 planted:400:237:1 \
                    --tau 0.05 0.002 --depths 8 128 512 --solver anderson > $R/paley-196-l2nec-models-planted.jsonl ;;
    models-planted-boundary) $PY $R/paley-196-l2nec-models.py planted:400:363:1 \
                    --tau 0.05 0.002 --depths 8 128 512 --solver anderson > $R/paley-196-l2nec-models-planted-boundary.jsonl ;;
    checks)     $PY $R/paley-196-l2nec-reduction-check.py > $R/paley-196-l2nec-reduction-check.jsonl ;;
    seesaw)     $PY $R/paley-196-l2nec-seesaw-check.py > $R/paley-196-l2nec-seesaw-check.jsonl ;;
    tables)     $PY $R/paley-196-l2nec-tables.py > $R/paley-196-l2nec-tables.md ;;
    *) echo "unknown job $1"; exit 1 ;;
  esac
}
if [ $# -eq 0 ]; then
  set -- pipeline checks seesaw ladder-small ns squares-norms parity-ns parity-ladder parity-squares models models-random models-planted models-planted-boundary ladder-5e6a ladder-5e6b ladder-5e6c ladder-1e7a ladder-1e7b ladder-1e7c tables
fi
for job in "$@"; do run "$job"; done
