# NRSur7dq4's internal quantities under smooth tweaks of its fits, GW231123 max-L sample (full surrogate length, $-4300$ to $+100\,M$)

**Question.** What do the tweaks of task t10 do to the quantities NRSur7dq4 [@Varma2019] computes internally, and do the
tweaked versions keep the shape of the original?

**Tweak.** Each group of NRSur7dq4's parameter-space fits (orbital frequency $\omega$; precession rate
$\Omega^{\rm coorb}_{x,y}$; spin derivatives $\dot{\boldsymbol\chi}_A$, $\dot{\boldsymbol\chi}_B$; one group per coorbital mode $(\ell,\lvert m\rvert)$)
is evaluated at a displaced point $x+w\,\boldsymbol\delta_g(t)$ of $x=(\ln q,\boldsymbol\chi_A,\boldsymbol\chi_B)$. Here $\boldsymbol\delta_g(t)$ is a Gaussian process
with correlation length $200\,M$ and standard deviation $\sigma$ per component, independent between groups, and switched on
smoothly between $-1500$ and $-1000\,M$. The weight $w$ is a smooth step in the larger spin magnitude: 0 below 0.6, 1 above 0.8
(the edge of the training range); $w=1$ here, since the spins are 0.96 and 0.99. Draws that break the original's monotonic $\omega$
on $[-1000,0]\,M$, or its single peak of $\lvert h^{\rm coorb}_{22}\rvert$ on $[-1000,+20]\,M$, are rejected: 0%, 0%, 5% and 52% at
$\sigma=0.02$, 0.05, 0.1 and 0.2.

**Panels.** Columns: $\sigma=0.02$, 0.05, 0.1, 0.2. Black: untweaked NRSur7dq4. Coloured: 12 of the 40 accepted tweak
realizations (seeds in `S1/summary_2026-12-02.json`). The horizontal axis is time in units of the detector-frame total mass $M$,
with $t=0$ at the peak of NRSur7dq4's $\sum\lvert h_{\ell m}\rvert^2$ (dotted line). Rows:
1. the fitted coprecessing orbital frequency $\omega$ ($1/M$) at the dynamics nodes;
2. the magnitude of the fitted coorbital precession rate $\lvert\Omega^{\rm coorb}\rvert$ ($1/M$); it is noisy after the peak in
   the original too;
3. the polar angle $\beta$ (deg) of the coprecessing axis from the inertial $\hat z$, which is $\hat L$ at the 10 Hz reference
   epoch ($-195\,M$, where $\beta=0$);
4. and 5. the spin components along the coprecessing axis, $\boldsymbol\chi_A\cdot\hat z_{\rm copr}$ and $\boldsymbol\chi_B\cdot\hat z_{\rm copr}$;
6.–8. the coorbital-frame mode amplitudes $\lvert h_{22}\rvert$, $\lvert h_{21}\rvert$, $\lvert h_{33}\rvert$ (units of $M/r$).

**What to see.** The tweaked curves keep the shape of the original, with no new features, and their spread grows with $\sigma$.
At $\sigma=0.2$ the odd-$m$ modes $(2,1)$ and $(3,3)$ change by up to a factor of about 2 before merger, and the precession angle
after the peak changes by up to $20^\circ$. Code: `S1/plot_tweaks.py`, `S1/tweaked_sur.py`.
