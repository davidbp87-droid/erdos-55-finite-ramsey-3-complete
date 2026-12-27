#!/bin/sh
set -e
cd "$(dirname "$0")"
gcc -O3 -o cover cover.c
gcc -O3 -o adv adv.c
for k in 12 13 14 15 16 17 18; do nice -n 10 ./cover 3 $k; done
nice -n 10 python3 verify_independent.py
# witness: interval [1..20] covers [1,20] in 3 colours (empty output = no bad colouring)
out=$(nice -n 10 timeout 900 ./adv 3 20 3 $(seq 1 20)); test -z "$out"; echo "interval20 covers 20: OK"
for M in 11 12 13 14 15 16 17 18 19 20; do echo "CEGAR $M 3 $((M-1))"; out=$(nice -n 10 timeout 900 python3 cegar.py $M 3 $((M-1)) | tail -2); echo "$out"; echo "$out" | grep -q "INFEASIBLE.*status=2" || { echo "CEGAR NOT PROVEN INFEASIBLE: $M"; exit 1; }; done
sha256sum -c SHA256SUMS
echo "RUN PASS"
