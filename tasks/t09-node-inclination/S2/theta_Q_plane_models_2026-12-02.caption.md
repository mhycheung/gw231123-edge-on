# Edge-on angles at merger of GW231123 for each waveform-model posterior: quaternion axis and plane of the strain's nodes

**Question.** Is GW231123 edge-on at merger when "edge-on" is measured from the plane of the zeros (nodes) of the strain on the sphere, not from the coprecessing quaternions? And how does that depend on the waveform model that produced the posterior?

**What is plotted.** Normalised histograms (30 bins of $3^\circ$; probability density in 1/deg) of two angles at $t=0$, the peak of the total amplitude of NRSur7dq4 (v1). Every posterior sample's masses, spins (at $f_{\rm ref}=10$ Hz), inclination and phase are evolved with NRSur7dq4 (v1); the line of sight is $\hat N=n(\iota,\pi/2-\phi)$.
- Left: $\theta_Q=\lvert\iota_Q(0)-90^\circ\rvert$, the angle between $\hat N$ and the plane orthogonal to the coprecessing $z$ axis (quaternions).
- Right: $\theta_{\rm plane}$, the angle between $\hat N$ and the plane through the origin that best fits the four zeros of $h=h_+-ih_\times$ on the sphere (normal: eigenvector with the smallest eigenvalue of $\sum_k\hat n_k\hat n_k^{\sf T}$).
- Horizontal axes in degrees, $0^\circ$–$90^\circ$; $0^\circ$ is edge-on in both panels.

**Lines.** Solid: the posterior of each analysis in the GW231123 release (Zenodo 17437902): `C00:NRSur7dq4` (black, 18185 samples), `C00:IMRPhenomTPHM` (blue, 18298), `C00:IMRPhenomXO4a` (orange, 16656), `C00:IMRPhenomXPHM-SpinTaylor` (green, 19774), `C00:SEOBNRv5PHM` (red, 17939). Dashed grey: 5000 prior samples of the NRSur7dq4 analysis. Dotted grey: an isotropic line of sight, density $\cos\theta$. Every sample was evaluated; none failed, and every sample had exactly four nodes.

**What to see.**
- The node plane recovers the quaternion frame: its normal agrees with the coprecessing $z$ axis to $\lvert\hat n\cdot\hat z\rvert>0.99$ in all posterior samples (median 0.9994), and the two panels nearly repeat each other (sample by sample, median difference $0.5^\circ$; `S3/theta_node_vs_Q_2026-12-02.png`).
- Under NRSur7dq4, GW231123 has median $\theta_{\rm plane}=12.5^\circ$ and $P(\theta_{\rm plane}<20^\circ)=0.82$, against 0.33 for the prior ($\theta_Q$: $13.1^\circ$, 0.80).
- The models disagree: XPHM-SpinTaylor is the most edge-on (median $7.0^\circ$), TPHM and SEOBNRv5PHM peak near $25^\circ$, XO4a near $53^\circ$. For the non-NRSur posteriors the line-of-sight convention is unverified (t05 S2), and their parameters are evolved with NRSur7dq4, not their own model.

This plot replaces `theta_models_2026-12-02.png`, which also showed the node-line angle $\theta_{\rm node}$; that angle was dropped (2026-12-02) because it measures closeness to one direction within the node plane, not edge-on.
