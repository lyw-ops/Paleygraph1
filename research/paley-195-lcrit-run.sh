#!/bin/sh
# Round 195 l-criteria-field-test: full grid (six parallel jobs). Run from the repository root.
S=research/paley-195-lcrit-compute.py
run() { out=$1; shift; .venv/bin/python -B $S "$@" > research/paley-195-lcrit-raw-$out.jsonl 2> research/paley-195-lcrit-raw-$out.err; }
run sq1 41^2 73^2 157^2 229^2 281^2 389^2 557^2 701^2 &
run sq3 43^2 71^2 151^2 227^2 283^2 383^2 547^2 691^2 &
run ns 13^3 5^5 17^3 29^3 37^3 41^3 5^7 53^3 61^3 13^5 73^3 &
run pr-a 1693 1861 2213 3137 4933 5077 5333 22817 24413 24677 50741 51577 52453 &
run pr-b 68993 78137 78977 80141 146701 148913 151337 227053 299213 310273 371321 389029 477497 491417 &
run ns-5_9 5^9 &
wait
# Extension (run after the grid): r ~ 850-1020, E1 norm and E15 only.
run ext-sq --skip-drift 853^2 &
run ext-sq-archive --skip-drift --square-archive 1009^2 859^2 1019^2 &
run ext-pr --skip-drift 727613 1018097 &
wait
