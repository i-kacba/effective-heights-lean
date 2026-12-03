#!/usr/bin/env bash
# Replay of the PART5 scripts (read-only use of the author's folder, committed versions).
# Usage: bash part5_replay.sh SAGE_PYTHON
# Every job: nice 19, 2.5 GiB address space, single-threaded BLAS, outputs part5_author_*.out here.
set -u
here=$(cd -- "$(dirname -- "$0")" && pwd)
src="$here/../../squares/exceptional"
py=$1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# The two scripts edited after commit 933098b are replayed from the commit.
for f in quartic_sign_orbits.py pure_quartic_gluing.py; do
    git -C "$src" show "933098b:squares/exceptional/$f" > "$tmp/$f"
done
peak='import resource, subprocess, sys, time
t0 = time.time(); code = subprocess.call(sys.argv[1:])
print("TIME %.1f s, peak RSS %d kB" % (time.time() - t0,
      resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss), flush=True)
sys.exit(code)'
run() {  # name, then command
    local name=$1; shift
    (ulimit -v 2621440; cd "$src" && python3 -c "$peak" \
        nice -n 19 timeout -k 5 3600 "$@" > "$here/part5_author_$name.out" 2>&1
     echo "EXIT $?" >> "$here/part5_author_$name.out")
}
run symmetric_bound python3 -B symmetric_bound.py &
run root_genus "$py" -B root_genus.py &
run conic_contacts "$py" -B root_conic_contacts.py --witnesses &
wait
run conic_elimination "$py" -B root_conic_elimination.py &
run rank_112 "$py" -B profile_root_rank.py 1 1 2 &
run rank_123 "$py" -B profile_root_rank.py 1 2 3 &
wait
run branches_112 "$py" -B profile_contact_branches.py 1 1 2 &
run branches_123 "$py" -B profile_contact_branches.py 1 2 3 &
run sign_orbits env PYTHONPATH="$src" "$py" -B "$tmp/quartic_sign_orbits.py" &
wait
run gluing_block0 env PYTHONPATH="$src" "$py" -B "$tmp/pure_quartic_gluing.py" --start 0 --count 65536 &
run gluing_block15 env PYTHONPATH="$src" "$py" -B "$tmp/pure_quartic_gluing.py" --start 983040 --count 65536 &
wait
