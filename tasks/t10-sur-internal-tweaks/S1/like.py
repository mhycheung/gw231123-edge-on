"""t10: Whittle likelihood of GW231123 H1/L1 data for (tweaked) NRSur7dq4, and its maximisation.

Settings from the C00:NRSur7dq4 release analysis config: 8 s segment ending 2 s after the trigger,
1024 Hz, 20-448 Hz, Tukey roll-off 1 s, release PSDs, f_ref = 10 Hz, full surrogate length (100 M
taper at its start). H1: LVK glitch-subtracted frame; L1: GWOSC. No calibration model (the release
sampled one); the distance is maximised analytically, every other parameter numerically.
"""
import sys

import h5py
import lal
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
from scipy.signal.windows import tukey

from merger_inclination.frames import angle_between, angles, line_of_sight, quat_rotate_z
from merger_inclination.waveform import MTSUN_SI, evaluate, sYlm

PE = "data/t01-merger-inclination/posterior_samples.h5"
LABEL = "C00:NRSur7dq4"
DATA = "data/t07-frame-leeway-pe"
TRIGGER = 1384782888.634277
SEG = (-6.0, 2.0)
FS = 1024.0
BAND = (20.0, 448.0)
DETS = ("H1", "L1")
F_REF = 10.0
DT_M = 0.5
D_REF = 1000.0  # Mpc, reference distance of the template before the analytic maximisation
SPIN_MAX = 0.99
MODES = [(l, m) for l in range(2, 5) for m in range(-l, l + 1)]


def load_data_fd():
    """{det: (d~, 1/S on the band)}, freqs."""
    sys.path.insert(0, "tasks/t07-frame-leeway-pe/S1")
    import band_plots as t07  # noqa: E402  (data reader of t07 S1)
    raw = t07.load_data()
    n = int((SEG[1] - SEG[0]) * FS)
    f = np.fft.rfftfreq(n, 1 / FS)
    win = tukey(n, 2 * 1.0 / (SEG[1] - SEG[0]))
    mask = (f >= BAND[0]) & (f <= BAND[1])
    out = {}
    with h5py.File(PE, "r") as fh:
        for d in DETS:
            a = fh[LABEL]["psds"][d][()]
            S = np.interp(f, a[:, 0], a[:, 1], left=np.inf, right=np.inf)
            dfd = np.fft.rfft(raw[d] * win) / FS
            out[d] = (dfd[mask], 1.0 / S[mask])
    return out, f[mask], win, n


class Like:
    def __init__(self):
        self.D, self.f, self.win, self.n = load_data_fd()
        self.df = FS / self.n
        self.t_gps = TRIGGER + SEG[0] + np.arange(self.n) / FS
        i0 = int(round(BAND[0] / self.df))
        self.sl = slice(i0, i0 + len(self.f))

    def inner(self, a, b, d):
        return 4 * self.df * np.real(np.sum(a * np.conj(b) * self.D[d][1]))

    def template(self, p, wf=None):
        """{det: h~ on the band} at distance D_REF, the waveform object, and peak-frame info."""
        if wf is None:
            wf = evaluate(p, model="NRSur7dq4", dt=DT_M)
        M_s = (p["mass_1"] + p["mass_2"]) * MTSUN_SI
        amp = M_s * lal.C_SI / (D_REF * 1e6 * lal.PC_SI)
        N = line_of_sight(p["iota"], p["phase"])
        th, ph = angles(N)
        Y = np.array([sYlm(-2, l, m, th, ph) for l, m in wf.modes])
        h = wf.H @ Y
        taper = np.clip((wf.t - wf.t[0]) / 100.0, 0, 1)
        h = h * (0.5 - 0.5 * np.cos(np.pi * taper))
        spl = CubicSpline(wf.t, h)
        gps = lal.LIGOTimeGPS(p["geocent_time"])
        gmst = lal.GreenwichMeanSiderealTime(gps)
        out = {}
        for d in DETS:
            det = lal.cached_detector_by_prefix[d]
            fp, fx = lal.ComputeDetAMResponse(det.response, p["ra"], p["dec"], p["psi"], gmst)
            dt = lal.TimeDelayFromEarthCenter(det.location, p["ra"], p["dec"], gps)
            tM = (self.t_gps - p["geocent_time"] - dt) / M_s
            ins = (tM >= wf.t[0]) & (tM <= wf.t[-1])
            hs = np.zeros(self.n, complex)
            hs[ins] = amp * spl(tM[ins])
            x = fp * hs.real - fx * hs.imag
            out[d] = (np.fft.rfft(x * self.win) / FS)[self.sl]
        return out, wf

    def logL_parts(self, p, wf=None):
        H, wf = self.template(p, wf)
        dh = sum(self.inner(self.D[d][0], H[d], d) for d in DETS)
        hh = sum(self.inner(H[d], H[d], d) for d in DETS)
        return dh, hh, wf

    def logL_at_distance(self, p, wf=None):
        dh, hh, _ = self.logL_parts(p, wf)
        s = D_REF / p["luminosity_distance"]
        return s * dh - 0.5 * s * s * hh

    def logL_max_distance(self, p, wf=None):
        """max over d_L; returns (logL, d_L)."""
        dh, hh, wf = self.logL_parts(p, wf)
        if dh <= 0:
            return 0.0, np.inf
        return 0.5 * dh * dh / hh, D_REF * hh / dh


# --- parameter vector <-> dict ---------------------------------------------------------------
NAMES = ["lnM", "qv", "u1x", "u1y", "u1z", "u2x", "u2y", "u2z", "iota", "phase", "psi", "ra", "dec", "dtc"]


def _u_from_chi(c):
    a = np.linalg.norm(c)
    if a < 1e-12:
        return np.zeros(3)
    return c / a * np.arctanh(min(a / SPIN_MAX, 1 - 1e-9))


def _chi_from_u(u):
    r = np.linalg.norm(u)
    if r < 1e-12:
        return np.zeros(3)
    return u / r * SPIN_MAX * np.tanh(r)


def vec_from_p(p):
    M = p["mass_1"] + p["mass_2"]
    q = p["mass_1"] / p["mass_2"]
    c1 = np.array([p["spin_1x"], p["spin_1y"], p["spin_1z"]])
    c2 = np.array([p["spin_2x"], p["spin_2y"], p["spin_2z"]])
    return np.concatenate([[np.log(M), np.sqrt(max(q - 1, 0.0))], _u_from_chi(c1), _u_from_chi(c2),
                           [p["iota"], p["phase"], p["psi"], p["ra"], p["dec"],
                            (p["geocent_time"] - TRIGGER) * 1e3]])


def p_from_vec(v):
    M, q = np.exp(v[0]), 1 + v[1] ** 2
    m1, m2 = M * q / (1 + q), M / (1 + q)
    c1, c2 = _chi_from_u(v[2:5]), _chi_from_u(v[5:8])
    return {"mass_1": m1, "mass_2": m2, "spin_1x": c1[0], "spin_1y": c1[1], "spin_1z": c1[2],
            "spin_2x": c2[0], "spin_2y": c2[1], "spin_2z": c2[2], "iota": v[8], "phase": v[9],
            "psi": v[10], "ra": v[11], "dec": v[12], "geocent_time": TRIGGER + v[13] * 1e-3,
            "f_ref": F_REF, "luminosity_distance": D_REF}


def iota_Q_peak(wf, p):
    """iota_Q at the peak of sum |h_lm|^2 of this waveform (deg), and that peak time (M)."""
    A = np.sum(np.abs(wf.H) ** 2, axis=1)
    k = int(np.argmax(A))
    tp = wf.t[k]
    if 0 < k < len(A) - 1:  # parabolic refinement
        a, b, c = A[k - 1], A[k], A[k + 1]
        tp = tp + 0.5 * (a - c) / (a - 2 * b + c) * (wf.t[1] - wf.t[0])
    z = quat_rotate_z(wf.quat_at(tp))
    N = line_of_sight(p["iota"], p["phase"])
    return float(np.degrees(angle_between(z, N))), float(tp)


def neg_logL(v, L, stats=None):
    p = p_from_vec(v)
    if not (60 < p["mass_1"] + p["mass_2"] < 400) or p["mass_1"] / p["mass_2"] > 6:
        return 1e3
    try:
        dh, hh, _ = L.logL_parts(p)
    except Exception:
        return 1e3
    ll = 0.5 * dh * abs(dh) / hh  # max over d_L when dh > 0; signed below so the optimiser can leave dh < 0
    if stats is not None:
        stats["n"] += 1
    return -ll


SCALES = np.array([0.01, 0.1, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.1, 0.2, 0.1, 0.05, 0.05, 1.0])


PREALIGN_BELOW = 150.0


def maximise(L, v0, maxfev=6000, rounds=3):
    """Nelder-Mead (adaptive), restarted `rounds` times from its best point."""
    stats = {"n": 0}
    v = np.array(v0, float)
    best = neg_logL(v, L, stats)
    if -best < PREALIGN_BELOW:  # poor start (a strongly tweaked model dephases): grid in t_c and phase first
        for dt in np.arange(-25.0, 25.01, 0.5):
            for ph in np.linspace(0, 2 * np.pi, 16, endpoint=False):
                w = v.copy()
                w[13] += dt
                w[9] = v0[9] + ph
                f = neg_logL(w, L, stats)
                if f < best:
                    best, v = f, w
    for _ in range(rounds):
        sim = np.vstack([v] + [v + SCALES[i] * np.eye(len(v))[i] for i in range(len(v))])
        r = minimize(neg_logL, v, args=(L, stats), method="Nelder-Mead",
                     options=dict(maxfev=maxfev, initial_simplex=sim, adaptive=True,
                                  xatol=1e-4, fatol=1e-3))
        if r.fun > best - 0.01:
            v = r.x if r.fun < best else v
            best = min(best, r.fun)
            break
        v, best = r.x, r.fun
    return v, -best, stats["n"]


EXTRA = ["ra", "dec", "psi", "geocent_time"]


def read_sample(index=None):
    """A release sample (default max-L) with the extrinsic fields too."""
    from merger_inclination.params import read_pe_sample
    p = read_pe_sample(PE, LABEL, index=index)
    with h5py.File(PE, "r") as fh:
        ps = fh[LABEL]["posterior_samples"]
        for k in EXTRA:
            p[k] = float(ps[k][p["index"]])
    return p
