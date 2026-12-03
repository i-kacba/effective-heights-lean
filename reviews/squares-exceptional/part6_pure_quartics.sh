#!/usr/bin/env bash
# All 2^20 sign classes of the pure-block quartic gluing, in four niced slices (2 GiB each).
# Usage: bash part6_pure_quartics.sh PYTHON_WITH_SYMPY_AND_FLINT
here=$(cd -- "$(dirname -- "$0")" && pwd); cd "$here" || exit 1
for k in 0 1 2 3; do
    s=$((k*262144)); e=$((s+262144))
    (ulimit -v 2097152; nice -n 19 timeout 7200 "$1" -B part6_pure_quartics.py $s $e \
        > "part6_pure_quartics_$k.out" 2>&1; echo "EXIT $?" >> "part6_pure_quartics_$k.out") &
done
wait
