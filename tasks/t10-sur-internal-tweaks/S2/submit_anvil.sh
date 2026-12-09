#!/bin/bash
# t10 S2 on the site SLURM: array task k runs job lines k, k+NT, k+2NT, ... of jobs.txt on NCPU cores.
# Account and partition come from config/site.local.yaml (passed on the sbatch command line).
#SBATCH --job-name=t10-ml
#SBATCH --cpus-per-task=4
#SBATCH --mem-per-cpu=1900M
#SBATCH --time=03:00:00
#SBATCH --output=data/t10-sur-internal-tweaks/S2/slurm/%A_%a.out
NT=${NT:?}
NJ=$(wc -l < tasks/t10-sur-internal-tweaks/S2/jobs.txt)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
k=$SLURM_ARRAY_TASK_ID
lines=()
for ((j=k; j<NJ; j+=NT)); do lines+=($j); done
# round-robin the lines over 4 worker processes
for w in 0 1 2 3; do
  sub=()
  for ((i=w; i<${#lines[@]}; i+=4)); do sub+=(${lines[$i]}); done
  [ ${#sub[@]} -gt 0 ] && pixi run python tasks/t10-sur-internal-tweaks/S2/run_ml.py tasks/t10-sur-internal-tweaks/S2/jobs.txt ${sub[@]} &
done
wait
