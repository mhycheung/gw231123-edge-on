"""Which posterior samples NRSur7dq4 can evaluate from the event's own f_ref.

gwsurrogate refuses a sample in exactly these cases (gwsurrogate/surrogate.py,
_check_params, and new/precessing_surrogate.py, DynamicsSurrogate._get_t_from_omega):
  - q > q_max + grace or q < 0.99, or |chi_i| > chi_max + grace (hard_param_lims);
  - omega_ref > omega_ref_max_model;
  - omega_ref < omega_0, the orbital frequency of the surrogate's first node for this
    (q, chiA, chiB), with omega_ref = pi f_ref M.
covered() repeats these checks with the surrogate's own fit and limits, read from the loaded
model (R04), without integrating the dynamics. t04 S2 validates it against full calls.
Samples beyond the soft limits (q > 4.01 or |chi_i| > 0.801) are evaluated with a warning;
extrapolated() flags them.
"""

import numpy as np

from .waveform import MTSUN_SI, load_surrogate

GRACE = 1e-14  # gwsurrogate's tolerance on the hard limits (surrogate.py, _check_params)


def _parts(model):
    sur = load_surrogate(model)
    dyn = sur._sur_dimless.dynamics_sur
    return sur, dyn


def limits(model="NRSur7dq4v2"):
    sur, dyn = _parts(model)
    return {"soft": list(sur.soft_param_lims), "hard": list(sur.hard_param_lims),
            "omega_ref_max": float(dyn.omega_ref_max_model)}


def omega0(q, chiA, chiB, model="NRSur7dq4v2"):
    """Orbital frequency (1/M) at the surrogate's first node, as gwsurrogate computes it."""
    _, dyn = _parts(model)
    y0 = np.concatenate([[1.0, 0.0, 0.0, 0.0, 0.0], chiA, chiB])  # init_quat=identity, orbphase 0
    return float(dyn.get_omega(0, q, y0))


def covered(S, model="NRSur7dq4v2"):
    """Boolean array: can the surrogate be called for each sample of S at S['f_ref']?

    S: dict of arrays mass_1, mass_2, spin_{1,2}{x,y,z} and a scalar f_ref (Hz), in the LAL
    frame at f_ref (see params.py). Also returns omega_ref and omega_0 per sample.
    """
    lim = limits(model)
    m1, m2 = np.asarray(S["mass_1"], float), np.asarray(S["mass_2"], float)
    q = m1 / m2
    chiA = np.stack([S["spin_1x"], S["spin_1y"], S["spin_1z"]], axis=-1)
    chiB = np.stack([S["spin_2x"], S["spin_2y"], S["spin_2z"]], axis=-1)
    omega_ref = np.pi * S["f_ref"] * (m1 + m2) * MTSUN_SI
    ok = (q <= lim["hard"][0] + GRACE) & (q >= 0.99)
    ok &= (np.linalg.norm(chiA, axis=1) <= lim["hard"][1] + GRACE)
    ok &= (np.linalg.norm(chiB, axis=1) <= lim["hard"][1] + GRACE)
    ok &= omega_ref <= lim["omega_ref_max"]
    om0 = np.full(q.shape, np.nan)
    for i in np.flatnonzero(ok):
        om0[i] = omega0(q[i], chiA[i], chiB[i], model)
    ok &= omega_ref >= np.nan_to_num(om0, nan=np.inf)
    return ok, omega_ref, om0


def extrapolated(S, model="NRSur7dq4v2"):
    """Boolean array: sample outside the surrogate's training range (soft limits)."""
    lim = limits(model)
    q = np.asarray(S["mass_1"], float) / np.asarray(S["mass_2"], float)
    a1 = np.linalg.norm(np.stack([S["spin_1x"], S["spin_1y"], S["spin_1z"]], -1), axis=1)
    a2 = np.linalg.norm(np.stack([S["spin_2x"], S["spin_2y"], S["spin_2z"]], -1), axis=1)
    return (q > lim["soft"][0]) | (a1 > lim["soft"][1]) | (a2 > lim["soft"][1])
