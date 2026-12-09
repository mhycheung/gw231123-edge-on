# Precession-frame and coprecessing diagnostics of seven strongly precessing SXS simulations and of the NRSur7dq4 GW231123 max-L waveform

**Question.** What do real (numerical-relativity) precessing waveforms look like in the precession frame and in the coprecessing frame, so that a waveform-error model for NRSur7dq4 can be checked against them?

**What is plotted.** Six panels, each against time from the peak of the total mode norm, $t-t_{\rm peak}$ in units of the total mass $M$ (dotted line at 0). Coloured lines: seven SXS simulations (catalog v3.0.0, highest resolution, extrapolation order 2), labelled by mass ratio $q=m_1/m_2$ and $\chi_{\rm eff}$. All seven have both spins of magnitude about 0.95 and mostly in the orbital plane: they are the runs with the largest in-plane spin $\chi_p$ at $q\le2.5$. SXS:BBH:4048 is the nearest to the GW231123 max-L intrinsics ($q=1.1$, spins 0.96 and 0.99 in-plane). Black dashed: NRSur7dq4 at the GW231123 max-L sample (index 6096 of `C00:NRSur7dq4`), whose spins are outside NRSur's training range ($\chi\le0.8$).

**How the diagnostics are computed** (`features.py`, the same for every curve). The coprecessing frame is the `sxs` package's `to_coprecessing_frame`. It takes the dominant eigenvector of $\langle L_{(a}L_{b)}\rangle$ as the axis $\hat z(t)$ [@OShaughnessy2011] and fixes the rotation about it by the minimal-rotation condition [@Boyle2011].
- $\beta_0$: the angle in degrees between $\hat z(t)$ and its direction at the peak, $\hat z(0)$. It shows how far the precession axis is from where it ends up at merger.
- $\lvert d\hat z/dt\rvert$: the angular speed of the axis, in rad/$M$.
- $\lvert h^{\rm cop}_{22}\rvert\,r/M$: the coprecessing $(2,2)$ amplitude.
- $\lvert h^{\rm cop}_{21}\rvert/\lvert h^{\rm cop}_{22}\rvert$ and $\lvert h^{\rm cop}_{33}\rvert/\lvert h^{\rm cop}_{22}\rvert$: amplitude ratios.
- $\omega_{22}=-d\arg h^{\rm cop}_{22}/dt$ in rad/$M$.

The window ends at $+15\,M$. Later, the eigenvector axis of the NR data swings by up to $70^\circ$ by $+30\,M$ and flips, so it no longer gives a usable frame.

**What to see.**
- The axis moves slowly: $\beta_0$ changes by tens of degrees over hundreds of $M$, without sudden turns, until the last $\sim50\,M$.
- On top of that slow motion is a nutation: the axis speed oscillates at about twice the orbital frequency and drops nearly to zero at each minimum. Its amplitude grows toward merger.
- $\omega_{22}$ increases monotonically in every run, and $\lvert h^{\rm cop}_{22}\rvert$ has a single peak near $t=0$.
- The NRSur max-L axis speed shows no nutation. Its spins differ from all seven runs; `nr_vs_nrsur_2026-11-27.png` compares NRSur with NR at the same parameters.

Script: `nr_features.py`; data: `data/t07-frame-leeway-pe/S1b/nr_features_2026-11-27.npz` (not tracked), `nr_sims_2026-11-27.json`.
