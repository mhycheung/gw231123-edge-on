"""Nodes of h(t, n) on the sphere and the node-based edge-on angles (t09).

Near merger h = h_+ - i h_x vanishes at (generically) four directions n_k. For a dominant
(2, +-2) pair in the coprecessing frame they lie on the frame's equator, so they carry the
frame's orientation without the quaternions.

theta_node:  angle between the line of sight N and the line through the two closest nodes,
             in [0, 90] deg; 0 means N lies along that line (edge-on). iota_node = 90 - theta_node.
theta_plane: angle between N and the best-fit plane through the origin and all nodes,
             in [0, 90] deg (0 = N in the plane), comparable to |iota_Q - 90 deg|.
"""

from functools import lru_cache

import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree

from .frames import angles, fibonacci_sphere, tangent_basis
from .waveform import sYlm

N_GRID = 20000        # Fibonacci points (~1.6 deg spacing)
K_NEIGH = 8           # neighbours for the grid local-minimum test
NODE_REL_TOL = 1e-4   # |h(node)| / max |h| below which a refined minimum counts as a node
MERGE_ANGLE = 1e-3    # rad; refined minima closer than this are the same node


@lru_cache(maxsize=4)
def _grid(modes):
    G = fibonacci_sphere(N_GRID)
    th, ph = angles(G)
    Y = np.stack([sYlm(-2, l, m, th, ph) for l, m in modes], axis=-1)
    nb = cKDTree(G).query(G, K_NEIGH + 1)[1][:, 1:]
    return G, Y, nb


def _h2(modes, hvec, n):
    th, ph = angles(n)
    Y = np.stack([sYlm(-2, l, m, th, ph) for l, m in modes], axis=-1)
    return np.abs(Y @ hvec) ** 2


def _refine_min(modes, hvec, n0, scale):
    u, v = tangent_basis(n0)

    def vec(x):
        n = n0 + x[0] * u + x[1] * v
        return n / np.linalg.norm(n)

    r = minimize(lambda x: _h2(modes, hvec, vec(x)[None])[0] / scale, np.zeros(2),
                 method="Nelder-Mead",
                 options={"xatol": 1e-9, "fatol": 1e-30, "maxiter": 4000,
                          "initial_simplex": [[0, 0], [0.02, 0], [0, 0.02]]})
    return vec(r.x), float(np.sqrt(r.fun * scale))


def find_nodes(modes, hvec):
    """Zeros of h(n) = sum hvec_lm -2Y_lm(n). Returns (nodes (k, 3), |h| at nodes, max |h|)."""
    modes = tuple(map(tuple, modes))
    G, Y, nb = _grid(modes)
    a2 = np.abs(Y @ hvec) ** 2
    amax2 = a2.max()
    cand = np.where(np.all(a2[:, None] <= a2[nb], axis=1))[0]
    nodes, vals = [], []
    for i in cand[np.argsort(a2[cand])]:
        n, hv = _refine_min(modes, hvec, G[i], amax2)
        if hv / np.sqrt(amax2) > NODE_REL_TOL:
            continue
        if any(np.arccos(np.clip(n @ m, -1, 1)) < MERGE_ANGLE for m in nodes):
            continue
        nodes.append(n)
        vals.append(hv)
    return np.array(nodes).reshape(-1, 3), np.array(vals), float(np.sqrt(amax2))


def node_angles(nodes, N):
    """theta_node, theta_plane (rad), the closest-pair separation and the plane residual."""
    N = np.asarray(N, float)
    k = len(nodes)
    out = {"n_nodes": k, "theta_node": np.nan, "theta_plane": np.nan,
           "pair_sep": np.nan, "plane_rms": np.nan}
    if k < 2:
        return out
    C = np.clip(nodes @ nodes.T, -1, 1)
    np.fill_diagonal(C, -2)
    i, j = np.unravel_index(np.argmax(C), C.shape)
    d = nodes[i] - nodes[j]
    d /= np.linalg.norm(d)
    out["theta_node"] = float(np.arccos(min(1.0, abs(d @ N))))
    out["pair_sep"] = float(np.arccos(C[i, j]))
    if k >= 3:
        w, V = np.linalg.eigh(nodes.T @ nodes)
        nrm = V[:, 0]  # normal of the plane through the origin closest to all nodes
        out["theta_plane"] = float(np.arcsin(min(1.0, abs(nrm @ N))))
        out["plane_rms"] = float(np.sqrt(np.mean((nodes @ nrm) ** 2)))
        out["plane_normal"] = nrm
    return out
