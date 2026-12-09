"""t07 S1b: precession-frame and coprecessing diagnostics of a waveform, by one algorithm for
SXS NR, NRSur7dq4 and the S1 leeway draws.

The coprecessing frame is sxs's `to_coprecessing_frame` (dominant eigenvector of <L_(a L_b)>
over all modes, then minimal rotation). Diagnostics, time in M from the peak of the total
norm:
  zhat(t)   coprecessing axis in the inertial frame;
  beta(t)   angle between zhat(t) and zhat_f = zhat(t_f), t_f = +40 M;
  alpha(t)  azimuth of zhat(t) about zhat_f (unwrapped), and alpha_dot;
  zspeed    |d zhat / dt|;
  A_lm      |h^cop_lm| for (2,2), (2,1), (3,3);
  w_lm      -d arg h^cop_lm / dt.
"""
import numpy as np
import quaternionic
import sxs

T_F = 40.0
GROUPS = [(2, 2), (2, 1), (3, 3)]


def sxs_from_modes(t, modes, H):
    """sxs.WaveformModes from (t, [(l, m)], H (n_t, n_modes)) with all modes 2 <= l <= lmax."""
    lmax = max(l for l, _ in modes)
    idx = {lm: i for i, lm in enumerate(modes)}
    order = [(l, m) for l in range(2, lmax + 1) for m in range(-l, l + 1)]
    data = np.stack([H[:, idx[lm]] for lm in order], axis=1)
    return sxs.WaveformModes(data, time=t, time_axis=0, modes_axis=1, ell_min=2, ell_max=lmax,
                             spin_weight=-2, frame_type="inertial", data_type="h")


def diagnostics(w, window=(-1000.0, 60.0), t_peak=None):
    """Diagnostics dict for an inertial sxs.WaveformModes w (time in M)."""
    if t_peak is None:
        t_peak = w.max_norm_time()
    t0, t1 = t_peak + window[0], t_peak + window[1]
    w = w[np.argmin(np.abs(w.t - t0)):np.argmin(np.abs(w.t - t1)) + 1]
    wc = w.to_coprecessing_frame()
    t = w.t - t_peak
    R = quaternionic.array(wc.frame)
    zhat = (R * quaternionic.z * R.inverse).vector
    zf = zhat[np.argmin(np.abs(t - T_F))]
    beta = np.arccos(np.clip(zhat @ zf, -1, 1))
    e1 = np.cross(zf, [0.0, 0.0, 1.0] if abs(zf[2]) < 0.9 else [1.0, 0.0, 0.0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(zf, e1)
    alpha = np.unwrap(np.arctan2(zhat @ e2, zhat @ e1))
    out = dict(t=t, zhat=zhat, beta=beta, alpha=alpha,
               alpha_dot=np.gradient(alpha, t),
               zspeed=np.linalg.norm(np.gradient(zhat, t, axis=0), axis=1))
    for l, m in GROUPS:
        if l > wc.ell_max:
            continue
        h = wc.data[:, wc.index(l, m)]
        out[f"A{l}{m}"] = np.abs(h)
        out[f"w{l}{m}"] = -np.gradient(np.unwrap(np.angle(h)), t)
    return out
