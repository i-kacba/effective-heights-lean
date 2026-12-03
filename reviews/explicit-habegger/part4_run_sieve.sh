#!/bin/bash
# Referee replay of the Delta = 4 input list (283 local survivors) and of fibre_plane.py --batch on it.
# Binaries and intermediate files go to $SCRATCH (outside the repository). Waits for load < 16.
set -e
SCRATCH=${SCRATCH:?}
REPO=${REPO:?}
PY=${PY:?}
wait_load() { while [ "$(cut -d' ' -f1 /proc/loadavg | cut -d. -f1)" -ge 16 ]; do sleep 30; done; }
cd "$REPO/classical/coupled-packets"
wait_load
nice -n 19 c++ -std=c++17 -O3 bounded.cpp -o "$SCRATCH/bounded"
nice -n 19 c++ -std=c++17 -O3 local_screen.cpp -o "$SCRATCH/local_screen"
wait_load
nice -n 19 "$SCRATCH/bounded" 4 2 4 > "$SCRATCH/boards4"
nice -n 19 "$SCRATCH/local_screen" 4 5 11 17 23 29 41 47 53 59 71 < "$SCRATCH/boards4" > "$SCRATCH/local4"
echo "boards: $(grep -c '^(' "$SCRATCH/boards4")  local survivors: $(grep -c '^(' "$SCRATCH/local4")"
cd "$REPO/classical/explicit-habegger"
wait_load
nice -n 19 timeout 5400 "$PY" -B fibre_plane.py --batch < "$SCRATCH/local4" > "$SCRATCH/batch_dim.out" 2>&1 || true
tail -1 "$SCRATCH/batch_dim.out"
wait_load
nice -n 19 timeout 3600 "$PY" -B fibre_plane.py --batch --points --start 0 --stop 60 < "$SCRATCH/local4" > "$SCRATCH/batch_points_0_60.out" 2>&1 || true
tail -1 "$SCRATCH/batch_points_0_60.out"
