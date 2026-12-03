#!/bin/bash
# Referee batch: independent eliminations for PART4 (sequential, one process, waits for load < 16).
# The chord-chain eliminations of the witness (34 variables) and the survivor (31 variables) exceed 4 GB and are
# not run here; both boards are checked by part4_witness_cayley.py instead.
export SINGULAR=${SINGULAR:-Singular}
PY=${PY:-python3}
wait_load() { while [ "$(cut -d' ' -f1 /proc/loadavg | cut -d. -f1)" -ge 16 ]; do sleep 30; done; }
wait_load; nice -n 19 $PY -B part4_fibres.py --prime 1000003 --board part3 --timeout 5400
for args in "1000003 survivor" "0 survivor" "1000003 witness" "0 witness"; do
  wait_load; nice -n 19 $PY -B part4_witness_cayley.py $args
done
# Optional and heavy: order-two shift vectors passing every inert prime (only the zero vector finished).
if [ -n "$ORDER_TWO" ]; then
  for v in "(0,0,0,0,0,0,0,0,0)" "(0,0,0,0,0,0,0,1,0)" "(0,0,0,0,0,0,1,0,0)" "(0,1,0,0,0,0,0,0,0)" \
           "(0,1,0,0,0,0,1,0,0)" "(1,0,0,0,0,0,0,0,0)" "(1,0,0,0,0,0,0,1,0)"; do
    wait_load; nice -n 19 $PY -B part4_fibres.py --prime 1000037 --board part3 --two-torsion "$v" --timeout 3000
  done
fi
