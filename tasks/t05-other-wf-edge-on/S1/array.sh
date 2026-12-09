#!/usr/bin/env bash
# SLURM array task for t05 S1: one chunk of a random subset of N_SUB posterior samples of one
# waveform-model label, evolved with NRSur7dq4v2 by the t02 batch code. Run from the repo root.
# Account, partition, time and array range at submission (S1/run.md). Environment: CHUNK, N_SUB.
#SBATCH -J t05-incl
#SBATCH -n 1
#SBATCH -c 1
#SBATCH --mem=2G
set -euo pipefail
: "${CHUNK:?}" "${N_SUB:?}"
LABELS=(C00:IMRPhenomTPHM C00:IMRPhenomXO4a C00:IMRPhenomXPHM-SpinTaylor C00:SEOBNRv5PHM)
id=${SLURM_ARRAY_TASK_ID:?}
per=$(( (N_SUB + CHUNK - 1) / CHUNK ))
label=${LABELS[$(( id / per ))]}
start=$(( (id % per) * CHUNK )); stop=$(( start + CHUNK ))
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
pixi run python -m merger_inclination.batch \
  --pe data/t01-merger-inclination/posterior_samples.h5 --label "$label" \
  --set post --start "$start" --stop "$stop" --n-sub "$N_SUB" --seed 0 \
  --out "data/t05-other-wf-edge-on/chunks/${label#C00:}"
