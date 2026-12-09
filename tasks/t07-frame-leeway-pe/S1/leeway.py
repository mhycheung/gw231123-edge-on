"""t07 S1: NRSur7dq4 with smooth leeway in the precession frame and the coprecessing modes.

    h_lw = D(dq(t) q_copr(t)) [ (1 + dA(t)) e^{i dphi(t)} h_cop ],   h_cop = D(q_copr^-1) h

q_copr maps coprecessing to inertial vectors (z_copr = q z q^-1, merger_inclination.frames).
dq(t) is an inertial-frame rotation built from a rotation vector omega(t) (radians), cubic
spline through time nodes (in M from the NRSur peak), held constant outside the node range.
The Wigner-D convention is gwsurrogate's own (rotateWaveform); test_leeway.py checks it.
dA, dphi act on the coprecessing (l, m') and, conjugated, on (l, -m'), so that the
symmetry h_{l,-m} = (-1)^l conj(h_{l,m}) of a non-precessing input is kept.
"""
import numpy as np
from scipy.interpolate import CubicSpline

from gwsurrogate.new.precessing_surrogate import rotateWaveform

from merger_inclination.waveform import Waveform

NODES_M = np.array([-600.0, -300.0, -150.0, -60.0, 0.0, 40.0])
COPR_GROUPS = [(2, 2), (2, 1), (3, 3)]


def quat_mult(a, b):
    """Hamilton product of quaternions (4, ...) (w, x, y, z)."""
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return np.stack([aw * bw - ax * bx - ay * by - az * bz,
                     aw * bx + ax * bw + ay * bz - az * by,
                     aw * by - ax * bz + ay * bw + az * bx,
                     aw * bz + ax * by - ay * bx + az * bw])


def quat_inv(q):
    return q * np.array([1.0, -1.0, -1.0, -1.0]).reshape((4,) + (1,) * (q.ndim - 1))


def quat_from_rotvec(w):
    """Unit quaternions (4, n) from rotation vectors w (n, 3), radians."""
    w = np.atleast_2d(w)
    ang = np.linalg.norm(w, axis=1)
    s = np.where(ang > 1e-15, np.sin(ang / 2) / np.where(ang > 0, ang, 1), 0.5)
    return np.vstack([np.cos(ang / 2), (w * s[:, None]).T])


def rotate_vec(q, v):
    """q v q^-1 for unit quaternions q (4, n) and vectors v (n, 3)."""
    p = np.vstack([np.zeros(len(v)), np.asarray(v).T])
    return quat_mult(q, quat_mult(p, quat_inv(q)))[1:].T


def node_spline(t, nodes_t, vals):
    """Cubic spline through (nodes_t, vals) at t, constant outside the node range."""
    tt = np.clip(t, nodes_t[0], nodes_t[-1])
    return CubicSpline(nodes_t, vals, axis=0, bc_type="natural")(tt)


def mode_index(modes):
    return {lm: i for i, lm in enumerate(modes)}


def copr_modes(wf):
    """Coprecessing-frame modes (n_t, n_modes): D(q_copr^-1) h."""
    return rotateWaveform(quat_inv(wf.q_copr), wf.H.T.copy()).T


def leeway_H(wf, Hcop, omega_nodes=None, dA_nodes=None, dphi_nodes=None, nodes_t=NODES_M):
    """Inertial modes (n_t, n_modes) with leeway, and dq(t) (4, n_t).

    omega_nodes: (K, 3) rotation vector at the nodes (rad); dA_nodes, dphi_nodes:
    (len(COPR_GROUPS), K). None means no leeway of that kind.
    """
    H = Hcop.copy()
    idx = mode_index(wf.modes)
    if dA_nodes is not None or dphi_nodes is not None:
        K = len(nodes_t)
        dA = np.zeros((len(COPR_GROUPS), K)) if dA_nodes is None else np.asarray(dA_nodes)
        dp = np.zeros((len(COPR_GROUPS), K)) if dphi_nodes is None else np.asarray(dphi_nodes)
        A = node_spline(wf.t, nodes_t, dA.T)   # (n_t, n_groups)
        P = node_spline(wf.t, nodes_t, dp.T)
        for g, (l, m) in enumerate(COPR_GROUPS):
            H[:, idx[(l, m)]] *= (1 + A[:, g]) * np.exp(1j * P[:, g])
            H[:, idx[(l, -m)]] *= (1 + A[:, g]) * np.exp(-1j * P[:, g])
    if omega_nodes is None:
        dq = np.tile(np.array([[1.0], [0], [0], [0]]), (1, len(wf.t)))
    else:
        dq = quat_from_rotvec(node_spline(wf.t, nodes_t, np.asarray(omega_nodes)))
    q = quat_mult(dq, wf.q_copr)
    return rotateWaveform(q, H.T.copy()).T, dq


def with_modes(wf, H):
    """A copy of wf with mode data H (the frame q_copr is kept as NRSur's)."""
    return Waveform(t=wf.t, modes=wf.modes, H=H, q_copr=wf.q_copr, orbphase=wf.orbphase,
                    f_ref_geom=wf.f_ref_geom, t_ref=wf.t_ref, model=wf.model)


def draw_leeway(rng, sigma_omega=None, sigma_A=None, sigma_phi=None, nodes_t=NODES_M,
                pin_first=True):
    """One draw of the node values; sigma_omega in rad per component."""
    K = len(nodes_t)
    om = dA = dp = None
    if sigma_omega:
        om = rng.normal(0, sigma_omega, (K, 3))
        if pin_first:
            om[0] = 0.0
    if sigma_A:
        dA = rng.normal(0, sigma_A, (len(COPR_GROUPS), K))
    if sigma_phi:
        dp = rng.normal(0, sigma_phi, (len(COPR_GROUPS), K))
    return om, dA, dp
