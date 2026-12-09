#!/usr/bin/env bash
# SLURM array task for t04 S3: chunk SLURM_ARRAY_TASK_ID of the selection. Run from the repo
# root. Account, partition, time and array range are given at submission (see S3/run.md),
# from config/site.local.yaml. Environment: SELECTION (npz), CHUNK (samples per chunk).
#SBATCH -J t04-incl
#SBATCH -n 1
#SBATCH -c 1
#SBATCH --mem=2G
set -euo pipefail
: "${SELECTION:?}" "${CHUNK:?}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
pixi run python -m merger_inclination.gwtc --selection "$SELECTION" \
  --chunk "${SLURM_ARRAY_TASK_ID:?}" --size "$CHUNK" --out data/t04-gwtc-merger-incl/chunks
