---
status: done
---

# t08 S2: $\theta_Q$, $\theta_{\rm node}$, $\theta_{\rm plane}$ for the found O4a+O4b injections

Run 2026-12-02 at IAS: Typhon array 17831951 (12 nodes, 90 workers each, `S2/typhon.sbatch`) plus workers on proteus (16), nereid (12) and neso (12) under `nice -n 19` (`S2/ias_worker.sh`), sharing chunk claims by atomic `mkdir`. Runner `merger_inclination.nodes_batch` with NRSur7dq4 (v1), angles at $t=0$; input `data/t08-population-surprise/S1/found_M60_sorted.npz` (found injections with $M_{\rm src}\ge60\,M_\odot$, heaviest first, 500 per chunk). Chunks copied to `data/t08-population-surprise/S2/`.

MEASURED (aggregation of the chunk files):

| set | samples | failed | CPU-h |
|---|---|---|---|
| `found_M60_sorted` (file phase) | 711541 | 1842 | 136.0 |
| `found_M128_phase-35_sorted` (phase $-35^\circ$, heaviest 142000) | 142000 | 519 | 24.6 |

Failures by source-frame total mass (file phase): $60$–$100\,M_\odot$ 0.29%; $100$–$150$ 0.07%; $150$–$200$ 0.08%; $200$–$300$ 0.09%; $300$–$400$ 0.38%; $>400$ 20%. The failures are gwsurrogate refusals, $\omega_{\rm ref}=\pi f_{\rm ref}M_{\rm det}>0.201$ (heaviest) and the surrogate's limits; every evaluated sample had four nodes.

The injections were made with IMRPhenomXPHM at $f_{\rm ref}=16$ Hz; their parameters are evolved here with NRSur7dq4. For XPHM-SpinTaylor posteriors of GW231123, t05 S2 found that NRSur reproduces the XPHM signal best with phase offset $-25^\circ$ to $-45^\circ$; the phase variant tests the effect of a $-35^\circ$ offset on the result. Which XPHM precession version the injections used is not recorded in the file read here.
