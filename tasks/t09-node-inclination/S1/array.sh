#!/usr/bin/env bash
# SLURM array task for t09 S1: one chunk of one input file (INPUTS, space-separated, all the
# same chunking), angles at t = 0 with NRSur7dq4 (v1). Run from the repo root.
# Environment: CHUNK, INPUTS (names under data/t09-node-inclination without .npz), SIZES.
#SBATCH -J t09-node
#SBATCH -n 1
#SBATCH -c 1
#SBATCH --mem=3G
set -euo pipefail
: "${CHUNK:?}" "${INPUTS:?}" "${SIZES:?}"
read -r -a IN <<< "$INPUTS"; read -r -a SZ <<< "$SIZES"
id=${SLURM_ARRAY_TASK_ID:?}
for k in "${!IN[@]}"; do
  n=$(( (SZ[k] + CHUNK - 1) / CHUNK ))
  if (( id < n )); then break; fi
  id=$(( id - n ))
done
start=$(( id * CHUNK )); stop=$(( start + CHUNK ))
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=src
pixi run python -m merger_inclination.nodes_batch --model NRSur7dq4 \
  --inp "data/t09-node-inclination/${IN[k]}.npz" --start "$start" --stop "$stop" \
  --out "data/t09-node-inclination/chunks/${IN[k]}"
