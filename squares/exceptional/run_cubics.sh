#!/usr/bin/env bash
set -u
# Pass the Python executable of a Sage/passagemath installation.
cd -- "$(dirname -- "$0")" || exit
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 2097152
for orbit in "${@:2}"; do
    printf 'SYSTEM %s degree 3 stages 1 and 2, 20s and 60s, 2 GiB\n' "$orbit"
    output=$(nice -n 19 timeout -k 2 20 "$1" -B cubic_incidence.py --system "$orbit")
    status=$?
    printf '%s\nINCIDENCE EXIT %s\n' "$output" "$status"
    if ((status != 0)); then
        continue
    fi
    nice -n 19 timeout -k 2 60 "$1" -B cubic_elimination.py "$orbit" --stdin <<< "$output"
    printf 'ELIMINATION EXIT %s\n' "$?"
done
