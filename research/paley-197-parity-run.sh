#!/bin/sh
# Round 197 review of research/iteration-parity.md: replay of the control computations.
# Run from the repository root.  Writes research/paley-197-parity-*.jsonl.
set -e
PY=".venv/bin/python -B"
CHECK="research/paley-197-parity-check.py"

PRIMES="13 29 53 101 229 509 1009 2017 4001 8009 16001 32009 64013 128021 256021 512009 1000033 2000029"
SQUARES="5^2 7^2 3^4 11^2 13^2 17^2 23^2 5^4 3^6 31^2 41^2 43^2 7^4 67^2 3^8 97^2 103^2 5^6 151^2 227^2 229^2 383^2 389^2 691^2 701^2 1009^2 1019^2 1399^2 1409^2"
OTHERS="5^3 13^3 5^5 17^3 29^3 37^3 5^7 53^3 13^5 73^3 101^3 17^5 113^3 5^9"

# 1. acceptance records that name the draft (bookkeeping)
$PY research/paley-197-parity-records.py > research/paley-197-parity-records.jsonl

# 2. interval enclosures of the first five Picard and averaged updates (small fields)
$PY $CHECK picard 13 29 53 101 229 5^2 7^2 3^4 11^2 13^2 17^2 5^3 --tau 1/20 > research/paley-197-parity-picard.jsonl
$PY $CHECK picard 13 101 7^2 11^2 5^3 --tau 1/100 >> research/paley-197-parity-picard.jsonl

# 3. word means: exact integers for n <= 6000, floating beyond
$PY $CHECK words $PRIMES > research/paley-197-parity-words-primes.jsonl
$PY $CHECK words $SQUARES > research/paley-197-parity-words-squares.jsonl
$PY $CHECK words $OTHERS > research/paley-197-parity-words-others.jsonl

# 4. floating ladders: Picard marks, bulk model, averaged marks
$PY $CHECK ladder $PRIMES --tau 0.05 > research/paley-197-parity-ladder-primes.jsonl
$PY $CHECK ladder $SQUARES --tau 0.05 > research/paley-197-parity-ladder-squares.jsonl
$PY $CHECK ladder $OTHERS --tau 0.05 > research/paley-197-parity-ladder-others.jsonl

# 5. the draft's two depth-1024 numbers, with its norm identity and residual bound
$PY $CHECK deep 9413 97^2 --tau 0.05 --depth 1024 > research/paley-197-parity-deep.jsonl
