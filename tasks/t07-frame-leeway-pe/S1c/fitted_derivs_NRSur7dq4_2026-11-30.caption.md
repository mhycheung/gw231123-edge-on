# The nine quantities NRSur7dq4's dynamics surrogate fits, for the GW231123 max-L sample and four neighbours

**Question.** What do the parametric fits of NRSur7dq4's dynamics surrogate return along the evolution? These fits are what the surrogate actually interpolates in parameter space. The ODE integrator turns them into $y(t)$ (see `state_y_NRSur7dq4_2026-11-30.png`).

**What is plotted.** At each of the 230 dynamics nodes (dots), each fit is evaluated at the state $y$ there, with the mass ratio. Same samples, columns, time axis and vertical lines as `state_y_NRSur7dq4_2026-11-30.png`. Thick lines with dots: the max-L sample. Thin lines: the four neighbours.

Rows:
1. The orbital frequency $\omega=d\varphi/dt$, in rad/$M$, on a log scale.
2. The $x$ (blue) and $y$ (orange) components of the angular velocity of the coprecessing frame, expressed in the coorbital frame, $\Omega^{\rm coorb}_{x,y}$, in rad/$M$. $\Omega^{\rm coorb}_z=0$ by the minimal-rotation condition and is not fitted.
3. The time derivative of the heavier black hole's spin in the coprecessing frame, expressed in coorbital components, $\dot{\vec\chi}^{\rm coorb}_A$, in $1/M$: $x$ blue, $y$ orange, $z$ green.
4. The same for the lighter black hole.

In the left column, rows 2–4 use a symlog scale (linear within $\pm10^{-4}$) so that the inspiral values are visible. The right column is linear.

**What to see.**
- In the inspiral, $\Omega^{\rm coorb}_{x,y}$ and the in-plane spin derivatives oscillate at the orbital period, with amplitudes of about $10^{-4}$ and $10^{-3}$. They oscillate because the coorbital frame rotates with the orbit: a slowly varying vector in the coprecessing frame looks like a rotating one in the coorbital frame. They grow by one to two orders of magnitude towards merger.
- After the peak, all the derivatives are large and irregular, and the neighbouring samples differ most there.
- $\omega$ rises from 0.016 to about 0.3 rad/$M$ and is nearly flat after the peak.

Script: `internals.py`.
