#!/bin/bash
# t10 S2 at IAS Typhon: the job lines listed in ${LINES:-ias_lines.txt} (anvil array tasks 21-83 were cancelled for these),
# spread round-robin over NA array tasks x 16 workers. Account and partition on the sbatch command line.
#SBATCH --job-name=t10-ml
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=24G
#SBATCH --time=03:00:00
#SBATCH --output=data/t10-sur-internal-tweaks/S2/slurm/ias_%A_%a.out
NA=${NA:?}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH=$PWD/src:$PYTHONPATH  # merger_inclination is not installed in the IAS environment
mapfile -t L < tasks/t10-sur-internal-tweaks/S2/${LINES:-ias_lines.txt}
for w in $(seq 0 15); do
  sub=()
  for ((i=SLURM_ARRAY_TASK_ID*16+w; i<${#L[@]}; i+=NA*16)); do sub+=(${L[$i]}); done
  [ ${#sub[@]} -gt 0 ] && nice -n 10 .pixi/envs/default/bin/python tasks/t10-sur-internal-tweaks/S2/run_ml.py tasks/t10-sur-internal-tweaks/S2/jobs.txt ${sub[@]} &
done
wait
