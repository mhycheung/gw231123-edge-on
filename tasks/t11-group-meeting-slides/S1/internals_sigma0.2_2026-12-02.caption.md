# NRSur7dq4's internal fits at GW231123's max-L sample, with the widest tweaks ($\sigma=0.2$)

**Question.** How much do the largest smooth tweaks of t10 change what NRSur7dq4 computes internally?

**What is plotted.** The $\sigma=0.2$ column of t10's `tweaked_internals_zoom_2026-12-02.png`, rearranged as $2\times4$ panels. Black: untweaked NRSur7dq4 at the max-L sample of `C00:NRSur7dq4`. Red: 12 tweaked models (the first 12 accepted seeds at $\sigma=0.2$: 4, 6, 10, 12, 13, 14, 15, 18, 21, 22, 24, 25). $x$ in every panel: time $t$ in units of total mass $M$, 0 at the NRSur7dq4 peak (dotted line), from $-600\,M$ to $80\,M$. Panels: fitted orbital frequency $\omega$ [$1/M$]; fitted precession rate $\lvert\Omega^{\rm coorb}\rvert$ [$1/M$]; polar angle $\beta$ of the coprecessing axis [deg]; $\chi_A\cdot\hat z_{\rm copr}$; $\chi_B\cdot\hat z_{\rm copr}$; $\lvert h^{\rm coorb}_{22}\rvert$, $\lvert h^{\rm coorb}_{21}\rvert$, $\lvert h^{\rm coorb}_{33}\rvert$ (dimensionless mode amplitudes).

**What to see.** The tweaks leave the inspiral nearly unchanged and change the precession rate, $\beta$, the spins and the subdominant modes strongly near merger.

Script: `internals_sigma02.py` (functions of `tasks/t10-sur-internal-tweaks/S1/plot_tweaks.py`).
