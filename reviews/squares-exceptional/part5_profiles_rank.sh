#!/usr/bin/env bash
# Modular Kummer ranks for the single-axis profiles (three parallel workers, niced, 2.5 GiB each).
# Usage: bash part5_profiles_rank.sh PYTHON_WITH_SYMPY_AND_FLINT
here=$(cd -- "$(dirname -- "$0")" && pwd); cd "$here" || exit 1
work() { for prof in "$@"; do
    (ulimit -v 2621440; nice -n 19 timeout 3600 "$PY" -B part5_profiles.py rank "$prof" 200003 300007 \
        > "part5_profiles_rank_$prof.out" 2>&1; echo "EXIT $?" >> "part5_profiles_rank_$prof.out"); done; }
PY=$1
work 123 012 021 102 &
work 132 112 121 &
work 213 122 212 &
wait
