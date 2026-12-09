# The nine quantities NRSur7dq4v2's dynamics surrogate fits, for the GW231123 max-L sample and four neighbours

**Question.** What do the parametric fits of NRSur7dq4v2's dynamics surrogate return along the evolution? These fits are what the surrogate actually interpolates in parameter space. The ODE integrator turns them into $y(t)$ (see `state_y_NRSur7dq4v2_2026-11-30.png`).

**What is plotted.** At each of the 230 dynamics nodes (dots), each fit is evaluated at the state $y$ there, with the mass ratio. Same samples, columns, time axis and vertical lines as `state_y_NRSur7dq4v2_2026-11-30.png`. Thick lines with dots: the max-L sample. Thin lines: the four neighbours.

Rows:
1. The orbital frequency $\omega=d\varphi/dt$, in rad/$M$, on a log scale.
2. The $x$ (blue) and $y$ (orange) components of the angular velocity of the coprecessing frame, expressed in the coorbital frame, $\Omega^{\rm coorb}_{x,y}$, in rad/$M$. $\Omega^{\rm coorb}_z=0$ by the minimal-rotation condition and is not fitted.
3. The time derivative of the heavier black hole's spin in the coprecessing frame, expressed in coorbital components, $\dot{\vec\chi}^{\rm coorb}_A$, in $1/M$: $x$ blue, $y$ orange, $z$ green.
4. The same for the lighter black hole.

In the left column, rows 2–4 use a symlog scale (linear within $\pm10^{-4}$) so that the inspiral values are visible. The right column is linear.

**What to see.**
- In the inspiral, $\Omega^{\rm coorb}_{x,y}$ and the in-plane spin derivatives oscillate at the orbital period, with amplitudes of about $10^{-4}$ and $10^{-3}$. They oscillate because the coorbital frame rotates with the orbit: a slowly varying vector in the coprecessing frame looks like a rotating one in the coorbital frame. They grow by one to two orders of magnitude towards merger.
- After the peak, the derivatives grow to about 0.01 ($\Omega$) and 0.15 ($\dot\chi$), then stop. MEASURED for all five samples: $\lvert\Omega^{\rm coorb}_{x,y}\rvert<6\times10^{-10}$ after $+16.7\,M$, and $\lvert\dot{\vec\chi}^{\rm coorb}\rvert<3\times10^{-15}$ after $+48.3\,M$. In NRSur7dq4 they stay large and irregular up to $+100\,M$. This behaviour is built into the v2 fits; why it was built that way (arXiv:2609.07873) has not been checked.
- $\omega$ is not set to zero: it stays near 0.29 rad/$M$ after the peak.

Script: `internals.py NRSur7dq4v2`.
