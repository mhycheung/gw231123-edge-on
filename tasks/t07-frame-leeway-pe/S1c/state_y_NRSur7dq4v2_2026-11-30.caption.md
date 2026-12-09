# NRSur7dq4v2's ODE state $y(t)$ for the GW231123 max-L sample and four neighbours

**Question.** What does the state vector that NRSur7dq4v2's dynamics surrogate integrates look like for parameters near GW231123's maximum likelihood? This is the frame and spin evolution that the t07 leeway perturbs.

**What is plotted.** The state $y=(\hat q,\varphi,\vec\chi_A^{\rm copr},\vec\chi_B^{\rm copr})$, 11 numbers, on the 230 dynamics nodes of NRSur7dq4v2 [arXiv:2609.07873]. It comes from gwsurrogate's `DynamicsSurrogate`, called directly. Left column: the full surrogate length, $-4300\,M$ to $+100\,M$. Right column: $-600\,M$ to $+100\,M$. $x$: time in units of the detector-frame total mass $M$, with $t=0$ at the peak of $\sum_{\ell m}\lvert h_{\ell m}\rvert^2$. For the max-L sample, $M=299.7\,M_\odot$, so $1\,M=1.48$ ms.

Rows:
1. The four components of the unit quaternion $\hat q(t)$ that rotates the coprecessing frame into the inertial frame: $q_0$ (blue), $q_x$ (orange), $q_y$ (green), $q_z$ (red). Dimensionless.
2. The polar angle $\beta$, in degrees, of the coprecessing $\hat z$ axis measured from the inertial $\hat z$. This angle is computed from $\hat q$.
3. The orbital phase $\varphi(t)$ in the coprecessing frame, in rad.
4. The dimensionless spin of the heavier black hole in the coprecessing frame: $x$ (blue), $y$ (orange), $z$ (green).
5. The same for the lighter black hole.

Thick lines: the max-L sample of the `C00:NRSur7dq4` release analysis (index 6096, $\ln\mathcal L=218.15$, $q=1.10$, $\chi_A=0.96$, $\chi_B=0.99$, both nearly in-plane). Thin lines: the next four samples by $\ln\mathcal L$ (217.1 to 217.5). Their parameters are in `summary_NRSur7dq4v2_2026-11-30.json`.

Vertical lines:
- magenta dash-dot: the reference epoch, where $f_{\rm ref}=10$ Hz. Here $\hat q=1$, the coprecessing frame equals the inertial frame, and $\varphi=0$. It lies at $-195\,M$ (or $-183\,M$ for two neighbours).
- grey dashed: $-100\,M$. In the NR training data, the spins after this time are PN extrapolations, not horizon measurements [Blackman et al. 2017, Sec. III].
- black dotted: the peak, $t=0$.

**What to see.**
- The reference epoch is only about $195\,M$ before the peak. The surrogate integrates backward from there to $-4300\,M$, so most of the left column lies before the data constrain anything.
- The coprecessing axis tilts slowly during the inspiral, by up to $22^\circ$ (max-L) and $35^\circ$ (neighbours) from its direction at the reference epoch. It turns faster near the peak and stops at about $+17\,M$: $\hat q$ and $eta$ are constant from there on.
- The spins are constant after about $+48\,M$.
- The in-plane spin components in the coprecessing frame rotate over about $1000$–$1500\,M$ early in the inspiral. This rotation speeds up towards merger. Between $0$ and $+48\,M$ they oscillate fast; there the spins are the PN-extended parametrisation and are not physical.
- $\varphi$ is smooth. Its slope rises through merger and stays constant after it.


The freezing comes from the fitted derivatives, which are zero to $<10^{-9}$ after these times (`fitted_derivs_NRSur7dq4v2_2026-11-30.png`). NRSur7dq4 does not freeze: compare `state_y_NRSur7dq4_2026-11-30.png`.

Script: `internals.py NRSur7dq4v2`.
