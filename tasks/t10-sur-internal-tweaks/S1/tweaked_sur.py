"""t10: NRSur7dq4 with smooth tweaks of its internal fits.

NRSur7dq4 [@Varma2019] evaluates parameter-space fits f_k(x) at fixed times: in the dynamics surrogate the
orbital frequency omega, the coorbital precession rate Omega^coorb_{x,y} and the spin derivatives
dchi_A/dt, dchi_B/dt at each dynamics node; in the coorbital surrogate the empirical-node values of each
mode datapiece. x = (q, chi_A, chi_B) with the spins in the coorbital frame at that time.

Tweak (one realization): every group g of fits is evaluated at a displaced point,
    f_k(x)  ->  f_k(x + w(x) delta_g(t)),   q -> q exp(w delta_g,0),  chi -> chi + w delta_g,1..6,
where delta_g(t) is a 7-vector Gaussian process in t (squared-exponential, correlation length ELL M,
standard deviation sigma per component; switched on smoothly over T_ON), independent between groups, and w(x) a smooth step in the
larger spin magnitude, 0 below A_LO and 1 above A_HI, so the tweak acts only in the high-spin regime.
Each tweaked fit at each time is NRSur7dq4's own fit for a nearby binary, so it keeps the qualitative
shape of the original (monotonic stays monotonic unless delta varies faster than the fit; checked in
S1). The groups get different displacements, so the tweaked waveform is not an NRSur7dq4 waveform of
any one binary and a parameter shift cannot absorb the tweak.

Groups: dynamics 'omega', 'Omega' (both components), 'chiA', 'chiB'; coorbital one group per
(ell, |m|) covering every datapiece of the +-m pair.
"""
import numpy as np
from scipy.interpolate import CubicSpline

from gwsurrogate.precessing_utils import _utils
from gwsurrogate.new.precessing_surrogate import _assemble_mode_pair

from merger_inclination.waveform import load_surrogate

MODEL = "NRSur7dq4"
ELL = 200.0           # GP correlation length, M
A_LO, A_HI = 0.6, 0.8  # smooth step of w in max(|chi_A|, |chi_B|); NRSur7dq4 trained to 0.8
T_SPAN = (-4600.0, 200.0)
T_ON = (-1500.0, -1000.0)  # the tweak is switched on smoothly over this interval (zero before). The 10 Hz
# reference epoch of the GW231123 max-L sample is at -195 M, so the data see only t > ~-300 M; before
# -1000 M the inspiral changes so slowly that displaced fits can make omega(t) non-monotonic (S1).
DYN_GROUPS = ("omega", "Omega", "chiA", "chiB")


def coorb_groups(lmax=4):
    return [(l, m) for l in range(2, lmax + 1) for m in range(0, l + 1)]


def weight(x):
    a = max(np.linalg.norm(x[1:4]), np.linalg.norm(x[4:7]))
    s = np.clip((a - A_LO) / (A_HI - A_LO), 0.0, 1.0)
    return s * s * (3 - 2 * s)


def displace(x, d):
    """x = (q, chiA, chiB) displaced by d (7) times w(x)."""
    w = weight(x)
    if w == 0.0:
        return x
    y = x + w * d
    y[0] = x[0] * np.exp(w * d[0])
    return y


class Tweak:
    """One realization: smooth delta_g(t) for every group, from a seed and a width sigma."""

    def __init__(self, sigma, seed, ell=ELL, groups=None):
        self.sigma, self.seed, self.ell = sigma, seed, ell
        groups = groups or list(DYN_GROUPS) + coorb_groups()
        tk = np.arange(T_SPAN[0], T_SPAN[1] + 1e-9, min(ell / 4, 200.0))
        K = np.exp(-0.5 * ((tk[:, None] - tk[None]) / ell) ** 2)
        lam, U = np.linalg.eigh(K)
        L = U * np.sqrt(np.clip(lam, 0, None))
        rng = np.random.default_rng(seed)
        self.splines = {}
        for g in groups:
            z = rng.standard_normal((len(tk), 7))
            v = sigma * (L @ z) if sigma > 0 else np.zeros((len(tk), 7))
            self.splines[g] = CubicSpline(tk, v, axis=0)

    def __call__(self, g, t):
        s = np.clip((np.asarray(t) - T_ON[0]) / (T_ON[1] - T_ON[0]), 0.0, 1.0)
        return self.splines[g](t) * (s * s * (3 - 2 * s))[..., None]


class TweakedNRSur:
    """Installs a Tweak into the loaded NRSur7dq4 instance (methods patched on the instance).

    Use as a context manager; outside it the surrogate is the original. Not thread safe.
    """

    def __init__(self, tweak, model=MODEL):
        self.sur = load_surrogate(model)
        self.ps = self.sur._sur_dimless
        self.ds, self.cs = self.ps.dynamics_sur, self.ps.coorb_sur
        self.tweak = tweak
        ds, cs = self.ds, self.cs
        self.d_dyn = {g: tweak(g, ds.t) for g in DYN_GROUPS}
        tc = cs.t
        self.d_coorb = {g: tweak(g, tc) for g in coorb_groups(cs.ellMax)}

    # dynamics -------------------------------------------------------------
    def _fp(self, g, i0, x):
        return self.ds._get_fit_params(displace(x.copy(), self.d_dyn[g][i0]))

    def get_time_deriv_from_index(self, i0, q, y):
        ds = self.ds
        x = np.asarray(_utils.get_ds_fit_x(y, q), float)
        fs = ds._fit_settings
        bat = ds.fit_data_batch[i0]  # [ooxy0, ooxy1, omega, cAx, cAy, cAz, cBx, cBy, cBz]
        ev = lambda k, fp: _utils.eval_fit(bat[k][0], bat[k][1], fp, *fs)  # noqa: E731
        fpO = self._fp("Omega", i0, x)
        fpw = self._fp("omega", i0, x)
        fpA = self._fp("chiA", i0, x)
        fpB = self._fp("chiB", i0, x)
        ooxy = np.array([ev(0, fpO), ev(1, fpO)])
        omega = ev(2, fpw)
        cA = np.array([ev(3, fpA), ev(4, fpA), ev(5, fpA)])
        cB = np.array([ev(6, fpB), ev(7, fpB), ev(8, fpB)])
        return _utils.assemble_dydt(y, ooxy, omega, cA, cB)

    def get_omega(self, i0, q, y):
        ds = self.ds
        x = np.asarray(_utils.get_ds_fit_x(y, q), float)
        d = ds.fit_data[i0]["omega"]
        return _utils.eval_fit(d["bfOrders"], d["coefs"], self._fp("omega", i0, x), *ds._fit_settings)

    # coorbital ------------------------------------------------------------
    def _comp(self, data, q, chiA, chiB, dg):
        cs = self.cs
        fs = cs._fit_settings
        nodes = np.empty(len(data["nodeIndices"]))
        x = np.empty(7)
        for k, (orders, coefs, ni) in enumerate(zip(data["orders"], data["coefs"], data["nodeIndices"])):
            x[0] = q
            x[1:4] = chiA[ni]
            x[4:7] = chiB[ni]
            fp = cs._get_fit_params(displace(x.copy(), dg[ni]))
            nodes[k] = _utils.eval_fit(orders, coefs, fp, *fs)
        return nodes.dot(data["EI_basis"])

    def coorb_call(self, q, chiA, chiB, ellMax=4):
        cs = self.cs
        nmodes = ellMax * ellMax + 2 * ellMax - 3
        modes = np.zeros((nmodes, len(cs.t)), dtype=complex)
        for ell in range(2, ellMax + 1):
            if (ell, 0) in cs.mode_list:
                dg = self.d_coorb[(ell, 0)]
                re = self._comp(cs.data[f"{ell}_0_real"], q, chiA, chiB, dg)
                im = self._comp(cs.data[f"{ell}_0_imag"], q, chiA, chiB, dg)
                modes[ell * (ell + 1) - 4] = re + 1j * im
            for m in range(1, ell + 1):
                if (ell, m) in cs.mode_list:
                    dg = self.d_coorb[(ell, m)]
                    pc = [self._comp(cs.data[f"{ell}_{m}_{p}"], q, chiA, chiB, dg)
                          for p in ("Re+", "Re-", "Im+", "Im-")]
                    hp, hn = _assemble_mode_pair(*pc)
                    modes[ell * (ell + 1) - 4 + m] = hp
                    modes[ell * (ell + 1) - 4 - m] = hn
        return modes

    def __enter__(self):
        self.ds.get_time_deriv_from_index = self.get_time_deriv_from_index
        self.ds.get_omega = self.get_omega
        self.cs.__call__ = self.coorb_call  # instance attribute is ignored by call syntax;
        self._cs_cls = type(self.cs)        # so swap the bound object's class call below
        outer = self

        class _CS(self._cs_cls):
            def __call__(self, q, chiA, chiB, ellMax=4):
                return outer.coorb_call(q, chiA, chiB, ellMax)
        self.cs.__class__ = _CS
        return self

    def __exit__(self, *a):
        del self.ds.get_time_deriv_from_index
        del self.ds.get_omega
        del self.cs.__call__
        self.cs.__class__ = self._cs_cls
