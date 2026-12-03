#!/usr/bin/env bash
set -u
# Arguments: Sage/passagemath Python, seconds per chart, then chart indices.
cd -- "$(dirname -- "$0")" || exit
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3670016
for lead in "${@:3}"; do
    {
        printf 'SYSTEM degree 4 lead %s, %ss, 3.5 GiB\n' "$lead" "$2"
        nice -n 19 timeout -k 2 "$2" "$1" -B wronskian_system.py --system 4 "$lead" --remove-reducible
        printf 'EXIT %s\n' "$?"
    } > "quartic_long_$lead.out" 2>&1 &
done
wait
