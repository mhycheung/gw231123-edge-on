#!/usr/bin/env bash
# t08 S2 on Typhon (IAS): one node, 90 workers of S2/ias_worker.sh. Account and partition per
# the IAS rules; submitted from the IAS clone's root with --export=NAME,NTOT,CHUNK.
#SBATCH -J t08-inj
#SBATCH -N 1
#SBATCH --ntasks=1
#SBATCH -c 96
#SBATCH --mem=300G
#SBATCH -t 06:00:00
for i in $(seq 1 90); do bash tasks/t08-population-surprise/S2/ias_worker.sh "$NAME" "$NTOT" "$CHUNK" & done
wait
