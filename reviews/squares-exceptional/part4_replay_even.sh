#!/usr/bin/env bash
# Replay of the even-quartic eliminations of PART4 section 4 (read-only use of the author's folder).
# Usage: bash part4_replay_even.sh SAGE_PYTHON
# Waits until the 1-minute load is <= 16 and >= 4 GB are available, then runs the two systems in
# parallel, niced, 3.5 GiB address space each, 2 h time limit each.
set -u
here=$(cd -- "$(dirname -- "$0")" && pwd)
src="$here/../../squares/exceptional"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for i in $(seq 1 360); do
    load=$(cut -d' ' -f1 /proc/loadavg)
    avail=$(awk '/MemAvailable/ {print int($2/1048576)}' /proc/meminfo)
    if awk -v l="$load" -v a="$avail" 'BEGIN{exit !(l<=16 && a>=4)}'; then break; fi
    sleep 10
done
echo "start $(date -u +%H:%M:%S) load $(cut -d' ' -f1 /proc/loadavg)"
cd "$src" || exit 1
(ulimit -v 3670016; nice -n 19 timeout -k 5 7200 "$1" -B even_quartics.py axes \
    > "$here/part4_even_axes.out" 2>&1; echo "EXIT $?" >> "$here/part4_even_axes.out") &
(ulimit -v 3670016; nice -n 19 timeout -k 5 7200 "$1" -B even_quartics.py center --pure --fibres \
    > "$here/part4_even_pure.out" 2>&1; echo "EXIT $?" >> "$here/part4_even_pure.out") &
wait
echo "done $(date -u +%H:%M:%S)"
