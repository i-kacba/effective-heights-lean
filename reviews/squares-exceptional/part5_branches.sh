#!/usr/bin/env bash
# Branch places and base genera for all single-axis profiles of PART5 §4 (three workers, niced, 2.5 GiB).
# Usage: bash part5_branches.sh PYTHON_WITH_SYMPY SINGULAR
here=$(cd -- "$(dirname -- "$0")" && pwd); cd "$here" || exit 1
work() { out=$1; shift
    (ulimit -v 2621440; nice -n 19 timeout 5400 "$PY" -B part5_branches.py "$SING" "$@" > "$out" 2>&1
     echo "EXIT $?" >> "$out"); }
PY=$1; SING=$2
work part5_branches_a.out 012 021 102 111 112 121 &
work part5_branches_b.out 122 212 123 &
work part5_branches_c.out 132 213 &
wait
