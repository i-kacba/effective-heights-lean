#!/usr/bin/env bash
# Replay of the PART6 scripts at commit c235dee (read-only use of the author's folder).
# Usage: bash part6_replay.sh PYTHON SINGULAR
# Each job: nice 19, 2.5 GiB address space, outputs part6_author_*.out here with time and peak RSS.
set -u
here=$(cd -- "$(dirname -- "$0")" && pwd)
src="$here/../../squares/exceptional"
py=$1; sing=$2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
peak='import resource, subprocess, sys, time
t0 = time.time(); code = subprocess.call(sys.argv[1:])
print("TIME %.1f s, peak RSS %d kB" % (time.time() - t0,
      resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss), flush=True)
sys.exit(code)'
run() {  # name, then arguments of the author's Python
    local name=$1; shift
    (ulimit -v 2621440; cd "$src" && python3 -c "$peak" nice -n 19 timeout -k 5 3600 "$py" -B "$@" \
        > "$here/part6_author_$name.out" 2>&1; echo "EXIT $?" >> "$here/part6_author_$name.out")
}
run linear_gluing quartic_linear_gluing.py --witnesses &
run root_checks quartic_root_checks.py --singular "$sing" &
wait
run linear_verify quartic_linear_verify.py &
run mixed_masks quartic_mixed_masks.py &
run zero_mixed quartic_zero_mixed.py &
wait
run mixed_screen quartic_mixed_screen.py --cap 262144 --witnesses &
run branch_masks root_branch_masks.py &
run cubic_contacts root_cubic_contacts.py &
wait
run mixed_jet quartic_mixed_jet.py &
run cubic_elimination root_cubic_elimination.py --singular "$sing" &
run three_branches root_quartic_three_branches.py --singular "$sing" &
wait
run mixed_exact quartic_mixed_exact.py --singular "$sing" &
run mixed_factor quartic_mixed_factor.py &
run axis134 axis_base_genus.py 1 3 4 &
wait
run mixed_wronskian quartic_mixed_wronskian.py --singular "$sing" &
run axis314 axis_base_genus.py 3 1 4 &
run crosschecks part6_crosschecks.py --singular "$sing" &
wait
for omit in 0 1 4; do
    run "omit_checks_$omit" quartic_omit_checks.py --omit "$omit" --singular "$sing" &
done
wait
