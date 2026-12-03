#!/usr/bin/env bash
set -u
# Arguments: Sage/passagemath Python, seconds per chart, starting and ending degree.
cd -- "$(dirname -- "$0")" || exit
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 2097152
printf 'CONTROLS, %ss, 2 GiB\n' "$2"
nice -n 19 timeout -k 2 "$2" "$1" -B wronskian_system.py --controls
printf 'EXIT %s\n' "$?"
for ((degree=$3; degree<=$4; degree++)); do
    for ((lead=0; lead<=degree; lead++)); do
        printf 'SYSTEM degree %s lead %s, %ss, 2 GiB\n' "$degree" "$lead" "$2"
        nice -n 19 timeout -k 2 "$2" "$1" -B wronskian_system.py --system "$degree" "$lead"
        printf 'EXIT %s\n' "$?"
    done
done
