"""GWTC-4/5 default BBH population (BROKEN POWER LAW + 2 PEAKS, iid Gaussian spin
magnitudes, iid isotropic + Gaussian tilts, power-law redshift), as unnormalised log-densities.

Written from the model names and hyperparameters stored in the LVK popsummary files
(model_names: final-mass-models.TwoPeakBrokenPowerLawSmoothedMassDistribution,
final-spin-mag-model.iid_spin_magnitude_gaussian,
gwpopulation.models.spin.iid_spin_orientation_gaussian_isotropic,
gwpopulation.models.redshift.PowerLawRedshift). Every factor is checked against the
popsummary `rates_on_grids` in tasks/t08-population-surprise/S3/check_model.py.

Densities are in (m1_source, q, a1, a2, cos_tilt1, cos_tilt2, z). Overall constants per
hyperparameter draw are dropped: t08 uses only ratios within one draw. The q-normalisation,
which depends on m1, is kept.
"""

import numpy as np
from scipy.special import erf
from scipy.integrate import cumulative_trapezoid

from astropy.cosmology import Planck15


def smoothing(m, mlow, delta):
    """Planck-taper low-mass smoothing: 0 below mlow, 1 above mlow + delta."""
    m = np.asarray(m, float)
    out = np.zeros_like(m)
    out[m >= mlow + delta] = 1.0
    w = (m > mlow) & (m < mlow + delta)
    if delta > 0 and np.any(w):
        x = m[w] - mlow
        with np.errstate(over="ignore"):
            out[w] = 1.0 / (1.0 + np.exp(delta / x + delta / (x - delta)))
    return out


def _norm_pdf(x, mu, sig):
    return np.exp(-0.5 * ((x - mu) / sig) ** 2) / (np.sqrt(2 * np.pi) * sig)


def _trunc_norm(x, mu, sig, lo, hi):
    z = 0.5 * (erf((hi - mu) / (np.sqrt(2) * sig)) - erf((lo - mu) / (np.sqrt(2) * sig)))
    out = _norm_pdf(x, mu, sig) / z
    return np.where((x >= lo) & (x <= hi), out, 0.0)


def _bpl(m, a1, a2, mb, lo, hi):
    """Normalised broken power law on [lo, hi], continuous at mb."""
    m = np.asarray(m, float)
    p = np.where(m < mb, (m / mb) ** (-a1), (m / mb) ** (-a2))
    def seg(a, x0, x1):  # integral of (m/mb)^-a dm from x0 to x1
        if abs(a - 1) < 1e-10:
            return mb * np.log(x1 / x0)
        return mb * ((x1 / mb) ** (1 - a) - (x0 / mb) ** (1 - a)) / (1 - a)
    norm = seg(a1, lo, mb) + seg(a2, mb, hi)
    return np.where((m >= lo) & (m <= hi), p / norm, 0.0)


M_GRID = np.linspace(2.0, 305.0, 6000)
Q_GRID = np.linspace(1e-3, 1.0, 1000)


def p_m1_unnorm(m1, L):
    """lam_0 BPL + lam_1 N(mpp_1, sigpp_1) + (1 - lam_0 - lam_1) N(mpp_2, sigpp_2), times the
    low-mass smoothing. Weight convention fitted to the popsummary m1 grid (S3/check_model.py):
    a free fit of the three weights reproduces the grid to 6e-4 and gives these ratios."""
    lo, hi = L["mlow_1"], L["mmax"]
    lam0, lam1 = L["lam_0"], L["lam_1"]
    bpl = _bpl(m1, L["alpha_1"], L["alpha_2"], L["break_mass"], lo, hi)
    g1 = _trunc_norm(m1, L["mpp_1"], L["sigpp_1"], lo, hi)
    g2 = _trunc_norm(m1, L["mpp_2"], L["sigpp_2"], lo, hi)
    p = lam0 * bpl + lam1 * g1 + (1 - lam0 - lam1) * g2
    p = np.where((np.asarray(m1) >= lo) & (np.asarray(m1) <= hi), p, 0.0)
    return p * smoothing(m1, lo, L["delta_m_1"])


def log_p_m1(m1, L):
    """log p(m1), normalised on M_GRID (normalisation needed only for the m1 check)."""
    pg = p_m1_unnorm(M_GRID, L)
    norm = np.trapezoid(pg, M_GRID)
    with np.errstate(divide="ignore"):
        return np.log(p_m1_unnorm(m1, L) / norm)


def log_p_q_given_m1(q, m1, L):
    """log p(q | m1) = q^beta S(q m1 | mlow_2, delta_m_2) / Z(m1); Z from a grid in q."""
    q, m1 = np.broadcast_arrays(np.asarray(q, float), np.asarray(m1, float))
    m1u = np.unique(np.round(m1, 3))
    # Z(m1) on a grid of m1, interpolated
    mg = np.linspace(max(L["mlow_2"], 2.0), 305.0, 600)
    f = Q_GRID[None, :] ** L["beta"] * smoothing((Q_GRID[None, :] * mg[:, None]).ravel(),
                                                 L["mlow_2"], L["delta_m_2"]).reshape(len(mg), -1)
    Z = np.trapezoid(f, Q_GRID, axis=1)
    Zm = np.interp(m1, mg, Z)
    S = smoothing(q * m1, L["mlow_2"], L["delta_m_2"])
    ok = (S > 0) & (Zm > 0) & (q > 0) & (q <= 1)
    out = np.full(q.shape, -np.inf)
    out[ok] = L["beta"] * np.log(q[ok]) + np.log(S[ok]) - np.log(Zm[ok])
    return out


def log_p_spin(a1, a2, ct1, ct2, L):
    amax = L.get("amax", 1.0)
    pa = _trunc_norm(a1, L["mu_chi"], L["sigma_chi"], 0.0, amax) * \
        _trunc_norm(a2, L["mu_chi"], L["sigma_chi"], 0.0, amax)
    xi = L["xi_spin"]
    tilt = lambda c: xi * _trunc_norm(c, L["mu_spin"], L["sigma_spin"], -1.0, 1.0) + (1 - xi) / 2
    with np.errstate(divide="ignore"):
        return np.log(pa) + np.log(tilt(ct1)) + np.log(tilt(ct2))


_ZG = np.linspace(1e-4, 3.0, 3000)
_DVC = Planck15.differential_comoving_volume(_ZG).value * 4 * np.pi  # Mpc^3 per unit z


def log_p_z(z, L):
    """(1+z)^(lamb - 1) dVc/dz, unnormalised (Planck15). The popsummary redshift grid holds the
    rate R(z) proportional to (1+z)^lamb (checked in S3/check_model.py)."""
    return (L["lamb"] - 1) * np.log1p(z) + np.log(np.interp(z, _ZG, _DVC))


def log_p_pop(m1, q, a1, a2, ct1, ct2, z, L):
    """Unnormalised log density in (m1_source, q, a1, a2, cos t1, cos t2, z)."""
    return (log_p_m1(m1, L) + log_p_q_given_m1(q, m1, L) + log_p_spin(a1, a2, ct1, ct2, L)
            + log_p_z(z, L))


def hyper_dict(names, row):
    return {str(n): float(v) for n, v in zip(names, row)}
