# NRSur7dq4v2's coorbital-frame waveform and its datapieces, GW231123 max-L sample

**Question.** What does the waveform look like in the coorbital frame, where NRSur7dq4v2 builds its waveform model, and which smooth functions does it actually interpolate?

**What is plotted.** Only the max-L sample of `C00:NRSur7dq4` (index 6096). It is evaluated on the surrogate's 2000 coorbital time samples by gwsurrogate's `DomainDecomposedCoorbitalWaveformSurrogate`, which is fed the spins from the dynamics surrogate. The inertial modes rebuilt from these pieces equal gwsurrogate's own output exactly (control, `summary_NRSur7dq4v2_2026-11-30.json`). Time axis and vertical lines are the same as in `state_y_NRSur7dq4v2_2026-11-30.png`. Columns: the full length, $-600\,M$ to $+100\,M$, and $-60\,M$ to $+60\,M$.

**The two time subdomains of v2.** Every datapiece has two surrogates: one for the inspiral (subdomain 0) and one for the ringdown (subdomain 1). The stored masks blend them over $-9.0\,M$ to $+9.3\,M$ (grey band), where the two masks sum to one [arXiv:2609.07873]. Before the band, the inspiral surrogate alone is used; after it, the ringdown surrogate alone. Strain is in units of $r/M$: multiply by $M/r$ for the strain at distance $r$.

Rows:
1. $\mathrm{Re}\,h_{22}$ in three frames:
   - inertial (black dashed);
   - coprecessing (blue), $h^{\rm copr}_{22}=h^{\rm coorb}_{22}e^{-2i\varphi}$;
   - coorbital (red).
2. $\lvert h^{\rm coorb}_{\ell m}\rvert$ for every mode with $m\ge0$, $\ell\le5$, on a log scale. Solid lines: $\ell=2$. Dashed: $\ell=3$. Dotted: $\ell=4$. Dash-dot: $\ell=5$. In the coorbital frame, $\lvert h_{\ell,-m}\rvert$ is not identical to $\lvert h_{\ell m}\rvert$ but is similar.
3. The unwrapped phase $\arg h^{\rm coorb}_{\ell m}$, in rad, for $(2,2)$, $(2,1)$, $(3,3)$, $(3,2)$ and $(4,4)$.
4. The four datapieces of the $(2,\pm2)$ pair that the surrogate models: $\mathrm{Re}$ and $\mathrm{Im}$ of $h^\pm=\tfrac12(h_{2,-2}\pm h^*_{22})$, all in the coorbital frame. Solid: the blended datapiece. Thin dashed and dotted lines: the inspiral and ringdown surrogates where their masks are nonzero. These are visible only in the grey band. Circles and squares: the empirical-interpolation time nodes of the inspiral and ringdown surrogates, where the parametric fits are evaluated. Between the nodes, a reduced basis reconstructs the curve.
5. The same for the $(2,\pm1)$ pair.

**What to see.**
- The inertial and coprecessing $h_{22}$ oscillate twice per orbit and nearly coincide here.
- The coorbital $h_{22}$ is nearly non-oscillatory. Its real part is almost its modulus, and it rises smoothly to the peak. This is why the surrogate models it in this frame.
- In the coorbital frame, $(2,2)$ dominates by a factor of about 30–100 in the inspiral. The $(2,0)$ mode oscillates at twice the orbital frequency even in this frame. This is measured; the mechanism was not tested.
- The $(2,\pm2)$ pair is almost entirely $\mathrm{Re}\,h^+$. The other three pieces are small and oscillate. The ringdown surrogates add nodes after the peak. For $(2,2)$ `Re+` there are 64 inspiral nodes and 6 ringdown nodes.

Script: `internals.py NRSur7dq4v2`.
