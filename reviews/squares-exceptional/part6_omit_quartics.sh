#!/usr/bin/env bash
# Eight-line gluing for the corner (0), side (1) and centre (4) omissions; niced, 2 GiB each.
# Usage: bash part6_omit_quartics.sh PYTHON_WITH_SYMPY_AND_FLINT [OMIT...]
here=$(cd -- "$(dirname -- "$0")" && pwd); cd "$here" || exit 1
py=$1; shift
for omit in "${@:-0 1 4}"; do
    (ulimit -v 2097152; nice -n 19 timeout 7200 "$py" -B part6_omit_quartics.py "$omit" \
        > "part6_omit_quartics_$omit.out" 2>&1; echo "EXIT $?" >> "part6_omit_quartics_$omit.out") &
done
wait
