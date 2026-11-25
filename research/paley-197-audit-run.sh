#!/bin/sh
# Round 197 audit: replay of the audit's own controls.  Run from the repository root.
# Writes research/paley-197-audit-*.jsonl.  Stage names: small, large, all (default all).
set -e
PY=".venv/bin/python -B"
C="research/paley-197-audit-controls.py"
STAGE="${1:-all}"

if [ "$STAGE" = "small" ] || [ "$STAGE" = "all" ]; then
$PY research/paley-197-audit-records.py > research/paley-197-audit-records.jsonl
$PY $C selftest 13 29 101 5^2 7^2 13^2 17^2 3^4 5^3 > research/paley-197-audit-selftest.jsonl
$PY $C words 17 61 157 401 1109 3109 7001 21001 50021 130021 300017 700001 1500041 1009 2017 > research/paley-197-audit-words-primes.jsonl
$PY $C words 13^2 37^2 61^2 109^2 241^2 409^2 733^2 1013^2 11^2 43^2 67^2 107^2 239^2 419^2 739^2 1019^2 3^4 5^4 97^2 > research/paley-197-audit-words-squares.jsonl
$PY $C words 5^3 13^3 5^5 17^3 29^3 41^3 5^7 61^3 13^5 89^3 109^3 > research/paley-197-audit-words-others.jsonl
$PY $C marks 17 61 157 401 1109 3109 7001 21001 50021 130021 300017 1009 2017 9413 --tau 0.05 > research/paley-197-audit-marks-primes.jsonl
$PY $C marks 13^2 37^2 61^2 109^2 241^2 409^2 11^2 43^2 67^2 107^2 239^2 419^2 97^2 229^2 227^2 --tau 0.05 > research/paley-197-audit-marks-squares.jsonl
$PY $C marks 5^3 13^3 5^5 17^3 29^3 41^3 5^7 61^3 13^5 --tau 0.05 > research/paley-197-audit-marks-others.jsonl
$PY $C deep 9413 97^2 --tau 0.05 --depth 1024 > research/paley-197-audit-deep.jsonl
fi

if [ "$STAGE" = "large" ] || [ "$STAGE" = "all" ]; then
# orders shared with Round 196 and with the review (n up to 10^6, depth 512)
$PY $C marks 700001 1500041 1953157 733^2 739^2 701^2 691^2 1013^2 1019^2 89^3 109^3 17^5 113^3 5^9 --tau 0.05 > research/paley-197-audit-marks-large.jsonl
# a second weight at a few orders
$PY $C marks 1109 21001 300017 109^2 107^2 409^2 419^2 13^3 5^7 13^5 --tau 0.01 > research/paley-197-audit-marks-tau001.jsonl
fi
