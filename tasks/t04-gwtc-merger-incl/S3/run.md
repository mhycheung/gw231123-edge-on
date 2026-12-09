---
status: done
---

# t04 S3: full run

- Submitted 2026-09-27: job array **20931461**, 43 tasks (0-42), 4000 samples each, 1 CPU, 2 GB, 1 h limit; account and partition from `config/site.local.yaml`.
- Command (repo root): `sbatch -A <account> -p <partition> -t 01:00:00 --array=0-42 -o data/t04-gwtc-merger-incl/slurm/%A_%a.out --export=ALL,SELECTION=data/t04-gwtc-merger-incl/selection_2026-09-27.npz,CHUNK=4000 tasks/t04-gwtc-merger-incl/S2/array.sh`
- Check: `squeue -j 20931461`; `ls data/t04-gwtc-merger-incl/chunks | wc -l` (43 when done); `sacct -j 20931461 --format=JobID,State,Elapsed,CPUTimeRAW`.
- Finished 2026-09-27: 43/43 tasks COMPLETED (start 15:21, last end 15:50); 170000 samples, **0 failed**; no resubmission needed.
- CPU time (`sacct -j 20931461 -X -n --format=CPUTimeRAW`, summed): **32.8 CPU-h**, as SLURM charges it (2 CPUs allocated per task, one used; summed elapsed time 16.4 h). Mean 0.35 s per sample on the compute nodes, against 0.20 s in the S2 test on the interactive node (cause not investigated).
