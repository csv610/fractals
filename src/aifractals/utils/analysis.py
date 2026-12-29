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
    rng: np.random.Generator | None = None,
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
    rng = np.random.default_rng() if rng is None else rng
    pts = np.asarray(points, dtype=np.float64)
    n = pts.shape[0]

    if sample_size is not None and n > sample_size:
        idx = rng.choice(n, size=sample_size, replace=False)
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
    embedding_dim: int = 5,
    delay: int = 1,
    theiler_window: int | None = None,
) -> float:
    """Estimate the largest Lyapunov exponent from a scalar time series.

    Uses a time-delay embedding and a Rosenstein-style nearest-neighbour
    estimate. Neighbours within ``theiler_window`` samples are excluded to
    avoid selecting adjacent points from the same trajectory.

    Args:
        ts: 1-D time-series array.
        dt: Time step between successive samples.
        min_distance: Pairs closer than this are discarded as
            numerical duplicates.
        evolution_time: Number of steps over which to track
            pair divergence.
        embedding_dim: Number of delayed coordinates in each embedded point.
        delay: Sample delay between adjacent embedding coordinates.
        theiler_window: Number of samples to exclude around each reference
            point when searching for a neighbour. Defaults to
            ``embedding_dim * delay``.

    Returns:
        Estimated largest Lyapunov exponent (nats per unit time).
        A positive value indicates chaos.
    """
    ts = np.asarray(ts, dtype=np.float64)
    if ts.ndim != 1:
        raise ValueError(f"Expected a 1-D time series, got shape {ts.shape}")
    if not np.all(np.isfinite(ts)):
        raise ValueError("Time series must contain only finite values")
    if dt <= 0 or min_distance <= 0:
        raise ValueError("dt and min_distance must be positive")
    if embedding_dim < 2 or delay < 1 or evolution_time < 2:
        raise ValueError("embedding_dim must be >= 2, delay >= 1, and evolution_time >= 2")

    if theiler_window is None:
        theiler_window = embedding_dim * delay
    if theiler_window < 0:
        raise ValueError("theiler_window must be non-negative")

    n_embedded = len(ts) - (embedding_dim - 1) * delay
    n_reference = n_embedded - evolution_time + 1
    if n_reference < 2:
        return 0.0

    embedded = np.column_stack([ts[offset * delay : offset * delay + n_embedded] for offset in range(embedding_dim)])
    mean_log = np.zeros(evolution_time, dtype=np.float64)
    counts = np.zeros(evolution_time, dtype=np.int64)

    valid_indices = np.arange(n_reference)
    for i in valid_indices:
        candidates = valid_indices[np.abs(valid_indices - i) > theiler_window]
        if candidates.size == 0:
            continue
        d0s = np.linalg.norm(embedded[candidates] - embedded[i], axis=1)
        nearest = int(np.argmin(d0s))
        d0 = float(d0s[nearest])
        if d0 <= min_distance:
            continue
        j = int(candidates[nearest])
        for step in range(evolution_time):
            dk = float(np.linalg.norm(embedded[i + step] - embedded[j + step]))
            mean_log[step] += np.log(max(dk, min_distance) / d0)
            counts[step] += 1

    valid = counts > 0
    if valid.sum() < 2:
        return 0.0

    mean_log[valid] /= counts[valid]
    times = np.arange(evolution_time, dtype=np.float64) * dt
    slope, _ = np.polyfit(times[valid], mean_log[valid], 1)
    return float(slope)
