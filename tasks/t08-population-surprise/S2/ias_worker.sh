#!/usr/bin/env bash
# t08 S2 at IAS: claim chunk ids (ascending: the input is sorted by source-frame total mass,
# heaviest first) with an atomic mkdir; run each with merger_inclination.nodes_batch.
# Usage: ias_worker.sh INPUT_NAME N_TOTAL CHUNK  (INPUT under data/t08-population-surprise/S1/)
set -u
cd "$(dirname "$0")/../../.."  # the repo root of the checkout
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PATH=$HOME/.pixi/bin:$PATH PYTHONPATH=src
name=$1; n=$2; chunk=$3
base=data/t08-population-surprise/S2/$name
mkdir -p $base/claims $base/logs $base/chunks
nchunks=$(( (n + chunk - 1) / chunk ))
for id in $(seq 0 $(( nchunks - 1 ))); do
  [ -f $base/stop ] && break
  mkdir $base/claims/$id 2>/dev/null || continue
  start=$(( id * chunk )); stop=$(( start + chunk ))
  pixi run python -m merger_inclination.nodes_batch --model NRSur7dq4 \
    --inp data/t08-population-surprise/S1/$name.npz --start $start --stop $stop \
    --out $base/chunks > $base/logs/$id.out 2>&1
done
