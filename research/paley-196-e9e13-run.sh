#!/bin/sh
# Round 196, call l-criteria-e9-e13: full grid.  Run from the repository root:
#   OUT=/some/tmp/dir sh research/paley-196-e9e13-run.sh
# Jobs (research/paley-196-e9e13-job.sh) write to $OUT and are then concatenated
# into research/paley-196-e9e13-raw-*.jsonl.  About 30-60 min wall on 10 workers.
set -e
OUT=${OUT:-$(mktemp -d)}
export OUT
J="sh research/paley-196-e9e13-job.sh"

SQ1="5^2 13^2 17^2 29^2 37^2 41^2 53^2 61^2"
SQ3="7^2 11^2 19^2 23^2 31^2 43^2 47^2 59^2 67^2"
NS="5^3 13^3 5^5 17^3"
# Rule 1 (matched primes): least prime p = 1 mod 4 above each square / NS order q < 5000.
PM="29 173 293 853 1373 1693 2833 3733 53 137 373 541 977 1861 2213 3517 4493 3137 4933"
# Rule 2 (E13 and E9): the 20 primes of data/theta-certified.csv (29 is already in rule 1).
PC="5 13 17 37 41 61 73 89 97 101 193 257 401 509 613 809 1009 1601 1997"
# Extension (E9 only, benchmark exact or from research/paley-194-nsuniv-table.csv).
XSQ1="73^2 97^2 157^2 229^2 389^2 701^2"
XSQ3="71^2 79^2 103^2 151^2 227^2 383^2 691^2"
XNS="29^3 37^3 41^3 5^7"

{
  for o in $SQ1; do echo "main Sq1 $o"; done
  for o in $SQ3; do echo "main Sq3 $o"; done
  for o in $NS; do echo "main NS $o"; done
  for o in $PM; do echo "main P $o"; done
  for o in $PC; do echo "main Pc $o"; done
  for o in $SQ1 $SQ3; do echo "force force $o"; done
  for o in $XSQ1; do echo "ext Sq1 $o"; done
  for o in $XSQ3; do echo "ext Sq3 $o"; done
  for o in $XNS; do echo "ext NS $o"; done
} | xargs -n 3 -P 10 $J

cat "$OUT"/e9-*.jsonl > research/paley-196-e9e13-raw-e9.jsonl
cat "$OUT"/e13-*.jsonl > research/paley-196-e9e13-raw-e13.jsonl
cat "$OUT"/force-*.jsonl > research/paley-196-e9e13-raw-e13-forcelp.jsonl
cat "$OUT"/x9-*.jsonl > research/paley-196-e9e13-raw-e9-ext.jsonl
echo "all done: $OUT"
