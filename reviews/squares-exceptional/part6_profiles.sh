#!/usr/bin/env bash
# PART6 §4: modular ranks, Singular genus and Hamburger-Noether branch data for profiles 134 and 314.
# Usage: bash part6_profiles.sh PYTHON_WITH_SYMPY_AND_FLINT SINGULAR   (needs part6_profiles_equations.out)
here=$(cd -- "$(dirname -- "$0")" && pwd); cd "$here" || exit 1
py=$1; sing=$2
for prof in 134 314; do
    (ulimit -v 2621440; nice -n 19 timeout 5400 "$py" -B part5_profiles.py rank "$prof" 200003 300007 \
        > "part6_profiles_rank_$prof.out" 2>&1; echo "EXIT $?" >> "part6_profiles_rank_$prof.out") &
done
wait
for prof in 134 314; do
    (ulimit -v 2621440; nice -n 19 timeout 5400 "$py" -B part5_branches.py "$sing" "$prof" \
        > "part6_branches_$prof.out" 2>&1; echo "EXIT $?" >> "part6_branches_$prof.out") &
done
wait
