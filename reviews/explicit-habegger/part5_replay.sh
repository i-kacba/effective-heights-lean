#!/bin/bash
# Referee replay of the PART5 scripts, unchanged, one process at a time, each capped near 1.8 GB of address space.
# Needs REPO (repository root), LOCAL4 (Delta = 4 local survivors from part4_run_sieve.sh), PY and SINGULAR.
set -u
OUT="$(cd "$(dirname "$0")" && pwd)/author_replay"
cd "$REPO/classical/explicit-habegger"
wait_load() { while [ "$(cut -d' ' -f1 /proc/loadavg | cut -d. -f1)" -ge 24 ]; do sleep 30; done; }
run() {  # name, command...
  local name=$1; shift
  wait_load
  local start=$SECONDS
  ( ulimit -v 1800000; nice -n 19 timeout 3600 "$@" ) > "$OUT/$name.out" 2>&1
  echo "$name exit $? after $((SECONDS - start)) s" >> "$OUT/$name.out"
}
run rank2_bounds "$PY" -B rank2_bounds.py
run torus_fibres "$PY" -B torus_fibres.py "$LOCAL4"
run torus_fibres_singular "$PY" -B torus_fibres.py "$LOCAL4" --singular "$SINGULAR"
run fibre_points_229 "$PY" -B fibre_points.py "$LOCAL4" 229 --singular "$SINGULAR"
