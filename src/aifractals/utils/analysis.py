"""Fractal analysis and dimension estimation utilities.

Provides algorithms for computing the box-counting dimension,
correlation dimension, and Lyapunov exponents of sets and
dynamical systems.  These functions connect the theoretical
dimension formulae in Chapter 1 to measured data from the
fractal generators in this package.
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


def box_counting(
    points: ArrayLike,
    epsilons: ArrayLike | None = None,
    n_eps: int = 50,
) -> tuple[np.ndarray, np.ndarray, float]:
    """Estimate the box-counting dimension of a 2-D point set.

    Covers the set with square boxes of side ``epsilon`` at multiple
    scales and counts the number of non-empty boxes.  The box-counting
    dimension is the negative slope of ``log(N)`` vs ``log(epsilon)``.

    Args:
        points: Array of shape ``(n, 2)``  ---  the (x, y) coordinates
            of the point set.
        epsilons: Array of box sizes to evaluate.  If ``None``,
            ``n_eps`` logarithmically spaced values spanning the
            bounding-box diagonal are generated.
        n_eps: Number of epsilon values (used only when ``epsilons``
            is ``None``).

    Returns:
        Tuple ``(epsilons, counts, dimension)`` where ``dimension`` is
        the slope of the best-fit line through
        ``log(1/epsilons)`` vs ``log(counts)``.
    """
    pts = np.asarray(points, dtype=np.float64)
    if pts.ndim != 2 or pts.shape[1] != 2:
        raise ValueError(f"Expected (n, 2) array, got {pts.shape}")

    lo = pts.min(axis=0)
    hi = pts.max(axis=0)
    diag = float(np.linalg.norm(hi - lo))

    if epsilons is None:
        epsilons = np.logspace(np.log10(diag * 1e-6), np.log10(diag), n_eps)

    epsilons = np.asarray(epsilons, dtype=np.float64)
    counts = np.empty_like(epsilons)

    for i, eps in enumerate(epsilons):
        ix = np.floor((pts[:, 0] - lo[0]) / eps).astype(np.int64)
        iy = np.floor((pts[:, 1] - lo[1]) / eps).astype(np.int64)
        unique = len(np.unique(np.column_stack([ix, iy]), axis=0))
        counts[i] = unique

    valid = counts > 0
    if valid.sum() < 2:
        return epsilons, counts, 0.0

    x = np.log(1.0 / epsilons[valid])
    y = np.log(counts[valid])
    slope, _ = np.polyfit(x, y, 1)

    return epsilons, counts, float(slope)


def correlation_dimension(
    points: ArrayLike,
    rs: ArrayLike | None = None,
    n_r: int = 50,
    sample_size: int | None = None,
) -> tuple[np.ndarray, np.ndarray, float]:
    """Estimate the correlation dimension D2 of a point set.

    Computes the correlation sum C(r) = fraction of point pairs
    within distance r.  The correlation dimension is the slope of
    ``log(C)`` vs ``log(r)`` in the scaling region.

    For large point sets a random subsample is used to keep the
    O(N\\^2) computation tractable.

    Args:
        points: Array of shape ``(n, d)``.
        rs: Array of distance thresholds.  If ``None``, ``n_r``
            logarithmically spaced values are generated.
        n_r: Number of r values (used when ``rs`` is ``None``).
        sample_size: Maximum number of points to use.  If ``None``,
            all points are used (may be slow beyond ~5000 points).

    Returns:
        Tuple ``(rs, counts, dimension)`` where ``dimension`` is
        the slope of ``log(C)`` vs ``log(r)``.
    """
    pts = np.asarray(points, dtype=np.float64)
    n = pts.shape[0]

    if sample_size is not None and n > sample_size:
        idx = np.random.choice(n, size=sample_size, replace=False)
        pts = pts[idx]
        n = sample_size

    dists = np.sqrt(np.sum((pts[:, None, :] - pts[None, :, :]) ** 2, axis=-1))
    triu = np.triu_indices(n, k=1)
    all_d = dists[triu]

    if all_d.min() == all_d.max():
        return np.array([all_d.min()]), np.array([1.0]), 0.0

    if rs is None:
        lo, hi = float(all_d.min()), float(all_d.max())
        if hi <= lo:
            hi = lo + 1.0
        rs = np.logspace(np.log10(lo), np.log10(hi), n_r)

    rs = np.asarray(rs, dtype=np.float64)
    cs = np.empty_like(rs)

    for i, r in enumerate(rs):
        cs[i] = np.mean(all_d < r)

    valid = (cs > 0) & (cs < 1)
    if valid.sum() < 2:
        return rs, cs, 0.0

    x = np.log(rs[valid])
    y = np.log(cs[valid])
    slope, _ = np.polyfit(x, y, 1)

    return rs, cs, float(slope)


def lyapunov_exponent(
    ts: ArrayLike,
    dt: float = 1.0,
    min_distance: float = 1e-8,
    evolution_time: int = 10,
) -> float:
    """Estimate the largest Lyapunov exponent from a scalar time series.

    Uses the algorithm of Rosenstein et al. (1993): for each reference
    point, find the nearest neighbour that is temporally separated,
    track how the log-distance evolves, and take the mean slope.

    Args:
        ts: 1-D time-series array.
        dt: Time step between successive samples.
        min_distance: Pairs closer than this are discarded as
            numerical duplicates.
        evolution_time: Number of steps over which to track
            pair divergence.

    Returns:
        Estimated largest Lyapunov exponent (bits per unit time).
        A positive value indicates chaos.
    """
    ts = np.asarray(ts, dtype=np.float64)
    n = len(ts)

    dists = np.abs(ts[:, None] - ts[None, :])
    np.fill_diagonal(dists, np.inf)

    mean_log = np.zeros(evolution_time)
    count = 0

    for i in range(n - evolution_time):
        j = int(np.argmin(dists[i]))
        if dists[i, j] < min_distance:
            continue
        d0 = dists[i, j]
        traj = []
        for k in range(evolution_time):
            if i + k >= n or j + k >= n:
                break
            dk = abs(ts[i + k] - ts[j + k])
            traj.append(np.log(dk / d0) if dk > 0 else -np.inf)
        valid_k = [v for v in traj if np.isfinite(v)]
        if valid_k:
            for k, v in enumerate(valid_k):
                mean_log[k] += v
            count += 1

    if count == 0:
        return 0.0

    mean_log /= count
    x = np.arange(1, evolution_time + 1)[: len(mean_log)]
    y = mean_log[: len(mean_log)]

    finite = np.isfinite(y)
    if finite.sum() < 2:
        return 0.0

    slope, _ = np.polyfit(x[finite], y[finite], 1)
    return float(slope) / dt
