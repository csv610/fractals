"""Stochastic."""

from __future__ import annotations

import heapq

import numpy as np


def fractal_coastline(
    x1: float = 0,
    y1: float = 0,
    x2: float = 10,
    y2: float = 0,
    roughness: float = 0.5,
    iterations: int = 8,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Fractal coastline (midpoint displacement).

    Args:
        x1: x-coordinate of the left endpoint.
        y1: y-coordinate of the left endpoint.
        x2: x-coordinate of the right endpoint.
        y2: y-coordinate of the right endpoint.
        roughness: Roughness parameter controlling displacement amplitude.
        iterations: Number of subdivision iterations.

    Returns:
        (N, 2) numpy array of coastline vertices.
    """
    rng = np.random.default_rng() if rng is None else rng

    points = [(x1, y1), (x2, y2)]

    for _ in range(iterations):
        new_points = [points[0]]
        for i in range(len(points) - 1):
            xa, ya = points[i]
            xb, yb = points[i + 1]
            mx = (xa + xb) / 2
            my = (ya + yb) / 2
            dx = -(yb - ya)
            dy = xb - xa
            length = np.hypot(dx, dy)
            if length > 0:
                dx /= length
                dy /= length
            displace = rng.uniform(-roughness, roughness) * length
            mx += dx * displace
            my += dy * displace
            new_points.append((mx, my))
            new_points.append(points[i + 1])
        points = new_points

    return np.array(points)


def dielectric_breakdown(
    size: int = 201, n_particles: int = 3000, eta: float = 2, rng: np.random.Generator | None = None
) -> np.ndarray:
    """Dielectric breakdown model.

    Args:
        size: Side length of the square grid.
        n_particles: Number of particles to add.
        eta: Exponent controlling attachment probability bias.

    Returns:
        2D boolean array marking the discharge pattern.
    """
    rng = np.random.default_rng() if rng is None else rng

    grid = np.zeros((size, size), dtype=bool)
    cx = cy = size // 2
    grid[cx, cy] = True

    for _ in range(n_particles):
        candidates = []
        for i in range(size):
            for j in range(size):
                if grid[i, j]:
                    for ni, nj in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
                        if 0 <= ni < size and 0 <= nj < size and not grid[ni, nj]:
                            nbrs = 0
                            for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                                vi, vj = ni + di, nj + dj
                                if 0 <= vi < size and 0 <= vj < size and grid[vi, vj]:
                                    nbrs += 1
                            candidates.append((ni, nj, nbrs**eta))

        if not candidates:
            break
        cand = np.array(candidates)
        probs = cand[:, 2]
        if probs.sum() == 0:
            break
        probs = probs / probs.sum()
        idx = rng.choice(len(cand), p=probs)
        grid[int(cand[idx, 0]), int(cand[idx, 1])] = True

    return grid


def dla(n_particles: int = 5000, size: int = 401, rng: np.random.Generator | None = None) -> np.ndarray:
    """Diffusion-limited aggregation (DLA).

    Args:
        n_particles: Number of walker particles.
        size: Side length of the square grid.

    Returns:
        2D boolean array marking the aggregate.
    """
    rng = np.random.default_rng() if rng is None else rng

    grid = np.zeros((size, size), dtype=bool)
    cx = cy = size // 2
    grid[cx, cy] = True
    max_radius = 3

    for _ in range(n_particles):
        angle = rng.random() * 2 * np.pi
        r = max_radius + 5
        x = int(cx + r * np.cos(angle))
        y = int(cy + r * np.sin(angle))
        x = np.clip(x, 1, size - 2)
        y = np.clip(y, 1, size - 2)

        while True:
            x += rng.choice([-1, 0, 1])
            y += rng.choice([-1, 0, 1])
            x = np.clip(x, 1, size - 2)
            y = np.clip(y, 1, size - 2)

            if (
                grid[x - 1, y]
                or grid[x + 1, y]
                or grid[x, y - 1]
                or grid[x, y + 1]
                or grid[x - 1, y - 1]
                or grid[x - 1, y + 1]
                or grid[x + 1, y - 1]
                or grid[x + 1, y + 1]
            ):
                grid[x, y] = True
                d = np.hypot(x - cx, y - cy)
                max_radius = max(max_radius, d)
                break

            d = np.hypot(x - cx, y - cy)
            if d > max_radius + 10:
                break

    return grid


def fractional_brownian(
    n: int = 10000, H: float = 0.7, rng: np.random.Generator | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """Fractional Brownian motion.

    Args:
        n: Number of sample points.
        H: Hurst exponent controlling roughness.

    Returns:
        Tuple (x, y) of 1D numpy arrays.
    """
    rng = np.random.default_rng() if rng is None else rng

    n_pow2 = 2 ** int(np.ceil(np.log2(n)))
    phases = rng.uniform(0, 2 * np.pi, n_pow2 // 2 + 1)
    f = np.arange(n_pow2 // 2 + 1, dtype=float)
    f[0] = 1
    ampl = 0.5 * (f ** (-(H + 0.5)))
    ampl[0] = 0
    F = np.zeros(n_pow2, dtype=complex)
    F[0] = ampl[0] * np.exp(1j * phases[0])
    for i in range(1, n_pow2 // 2):
        F[i] = ampl[i] * np.exp(1j * phases[i])
        F[n_pow2 - i] = ampl[i] * np.exp(-1j * phases[i])
    if n_pow2 % 2 == 0:
        F[n_pow2 // 2] = ampl[n_pow2 // 2] * np.exp(1j * phases[n_pow2 // 2])
    series = np.fft.ifft(F).real
    series = series[:n]
    series = (series - series.min()) / (series.max() - series.min())
    return np.arange(n), series


def brownian_motion(
    n: int = 10000, dt: float = 1.0, rng: np.random.Generator | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """Sample a one-dimensional standard Brownian path on an evenly spaced grid."""
    if n < 1 or dt <= 0:
        raise ValueError("n must be positive and dt must be positive")
    rng = np.random.default_rng() if rng is None else rng
    values = np.concatenate(([0.0], np.cumsum(rng.normal(0.0, np.sqrt(dt), n))))
    return np.arange(n + 1, dtype=float) * dt, values


def brownian_sheet(size: int = 129, rng: np.random.Generator | None = None) -> np.ndarray:
    """Sample a Brownian sheet on a square grid using cumulative Gaussian increments."""
    if size < 2:
        raise ValueError("size must be at least 2")
    rng = np.random.default_rng() if rng is None else rng
    increments = rng.normal(size=(size - 1, size - 1))
    sheet = np.zeros((size, size), dtype=float)
    sheet[1:, 1:] = np.cumsum(np.cumsum(increments, axis=0), axis=1)
    return sheet


def levy_flight(
    n: int = 10000, alpha: float = 1.5, scale: float = 1.0, rng: np.random.Generator | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """Generate a planar isotropic Levy flight with Pareto-tailed step lengths."""
    if n < 0 or not 0 < alpha < 2 or scale <= 0:
        raise ValueError("n must be non-negative, alpha in (0, 2), and scale positive")
    rng = np.random.default_rng() if rng is None else rng
    angles = rng.uniform(0, 2 * np.pi, n)
    lengths = scale * (1 + rng.pareto(alpha, n))
    xs = np.concatenate(([0.0], np.cumsum(lengths * np.cos(angles))))
    ys = np.concatenate(([0.0], np.cumsum(lengths * np.sin(angles))))
    return xs, ys


def random_cantor_set(
    iterations: int = 7, keep_probability: float = 0.7, rng: np.random.Generator | None = None
) -> list[tuple[float, float]]:
    """Build a random middle-thirds Cantor set as surviving interval endpoints."""
    if iterations < 0 or not 0 <= keep_probability <= 1:
        raise ValueError("iterations must be non-negative and keep_probability in [0, 1]")
    rng = np.random.default_rng() if rng is None else rng
    intervals = [(0.0, 1.0)]
    for _ in range(iterations):
        children = []
        for left, right in intervals:
            width = (right - left) / 3
            for child_left in (left, left + 2 * width):
                if rng.random() < keep_probability:
                    children.append((child_left, child_left + width))
        intervals = children
    return intervals


def random_koch_curve(
    iterations: int = 5,
    angle: float = np.pi / 3,
    angle_jitter: float = 0.12,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Generate a randomized Koch-like curve by perturbing each bump angle."""
    if iterations < 0 or not 0 < angle < np.pi or angle_jitter < 0:
        raise ValueError("iterations must be non-negative, angle in (0, pi), and jitter non-negative")
    rng = np.random.default_rng() if rng is None else rng
    points = np.array([[0.0, 0.0], [1.0, 0.0]])
    for _ in range(iterations):
        refined = [points[0]]
        for start, end in zip(points[:-1], points[1:]):
            vector = (end - start) / 3
            peak_angle = rng.uniform(angle - angle_jitter, angle + angle_jitter)
            peak = start + vector + np.array(
                [np.cos(peak_angle) * vector[0] - np.sin(peak_angle) * vector[1],
                 np.sin(peak_angle) * vector[0] + np.cos(peak_angle) * vector[1]]
            )
            refined.extend((start + vector, peak, start + 2 * vector, end))
        points = np.asarray(refined)
    return points[:, 0], points[:, 1]


def random_sierpinski_carpet(
    iterations: int = 5, keep_probability: float = 0.8, rng: np.random.Generator | None = None
) -> np.ndarray:
    """Create a random carpet by independently retaining noncentral child squares."""
    if iterations < 0 or not 0 <= keep_probability <= 1:
        raise ValueError("iterations must be non-negative and keep_probability in [0, 1]")
    rng = np.random.default_rng() if rng is None else rng
    carpet = np.ones((1, 1), dtype=bool)
    for _ in range(iterations):
        size = carpet.shape[0] * 3
        refined = np.zeros((size, size), dtype=bool)
        for row, col in zip(*np.nonzero(carpet)):
            for i in range(3):
                for j in range(3):
                    if (i, j) != (1, 1) and rng.random() < keep_probability:
                        refined[row * 3 + i, col * 3 + j] = True
        carpet = refined
    return carpet


def critical_percolation_cluster(
    size: int = 301, probability: float = 0.592746, rng: np.random.Generator | None = None
) -> np.ndarray:
    """Return the occupied site cluster connected to the grid center."""
    if size < 3 or not 0 <= probability <= 1:
        raise ValueError("size must be at least 3 and probability in [0, 1]")
    rng = np.random.default_rng() if rng is None else rng
    occupied = rng.random((size, size)) < probability
    center = (size // 2, size // 2)
    occupied[center] = True
    cluster = np.zeros_like(occupied)
    stack = [center]
    cluster[center] = True
    while stack:
        i, j = stack.pop()
        for ni, nj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if 0 <= ni < size and 0 <= nj < size and occupied[ni, nj] and not cluster[ni, nj]:
                cluster[ni, nj] = True
                stack.append((ni, nj))
    return cluster


def invasion_percolation_cluster(
    size: int = 301, n_sites: int = 10000, rng: np.random.Generator | None = None
) -> np.ndarray:
    """Grow an invasion-percolation cluster by occupying the lowest-weight frontier site."""
    if size < 3 or n_sites < 1:
        raise ValueError("size must be at least 3 and n_sites positive")
    rng = np.random.default_rng() if rng is None else rng
    weights = rng.random((size, size))
    center = (size // 2, size // 2)
    cluster = np.zeros((size, size), dtype=bool)
    cluster[center] = True
    frontier = []
    for ni, nj in ((center[0] - 1, center[1]), (center[0] + 1, center[1]),
                   (center[0], center[1] - 1), (center[0], center[1] + 1)):
        heapq.heappush(frontier, (weights[ni, nj], ni, nj))
    while frontier and int(cluster.sum()) < n_sites:
        _, i, j = heapq.heappop(frontier)
        if cluster[i, j]:
            continue
        cluster[i, j] = True
        for ni, nj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if 0 < ni < size - 1 and 0 < nj < size - 1 and not cluster[ni, nj]:
                heapq.heappush(frontier, (weights[ni, nj], ni, nj))
    return cluster


def fractal_percolation(
    levels: int = 5, subdivisions: int = 3, keep_probability: float = 0.65, rng: np.random.Generator | None = None
) -> np.ndarray:
    """Generate a planar Mandelbrot (fractal) percolation raster."""
    if levels < 0 or subdivisions < 2 or not 0 <= keep_probability <= 1:
        raise ValueError("levels must be non-negative, subdivisions >= 2, and probability in [0, 1]")
    rng = np.random.default_rng() if rng is None else rng
    occupied = np.ones((1, 1), dtype=bool)
    for _ in range(levels):
        side = occupied.shape[0] * subdivisions
        refined = np.zeros((side, side), dtype=bool)
        for row, col in zip(*np.nonzero(occupied)):
            block = rng.random((subdivisions, subdivisions)) < keep_probability
            refined[row * subdivisions : (row + 1) * subdivisions,
                    col * subdivisions : (col + 1) * subdivisions] = block
        occupied = refined
    return occupied


def sle_curve(
    kappa: float = 6.0, n: int = 2000, dt: float = 0.002, rng: np.random.Generator | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """Approximate a chordal SLE(kappa) trace with iterated Loewner slit maps."""
    if kappa < 0 or n < 1 or dt <= 0:
        raise ValueError("kappa must be non-negative, n positive, and dt positive")
    rng = np.random.default_rng() if rng is None else rng
    driving = np.concatenate(([0.0], np.cumsum(np.sqrt(kappa * dt) * rng.normal(size=n))))
    tip = 0j
    trace = np.empty(n + 1, dtype=complex)
    trace[0] = tip
    for index in range(1, n + 1):
        offset = tip - driving[index - 1]
        root = np.sqrt(offset * offset - 4 * dt + 0j)
        if root.imag < 0:
            root = -root
        tip = driving[index - 1] + root
        trace[index] = tip
    return trace.real, trace.imag


def random_recursive_fractal(
    generations: int = 9, branching: int = 2, scale: float = 0.62, jitter: float = 0.18,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Generate a random recursive branching set of segment endpoints."""
    if generations < 0 or branching < 1 or not 0 < scale < 1 or jitter < 0:
        raise ValueError("invalid recursive-fractal parameters")
    rng = np.random.default_rng() if rng is None else rng
    points = [np.array([0.0, 0.0])]
    frontier = [(np.array([0.0, 0.0]), np.pi / 2, 1.0)]
    for _ in range(generations):
        following = []
        for origin, angle, length in frontier:
            for child in range(branching):
                child_angle = angle + (child - (branching - 1) / 2) * 0.75 + rng.normal(0, jitter)
                endpoint = origin + length * scale * np.array([np.cos(child_angle), np.sin(child_angle)])
                points.append(endpoint)
                following.append((endpoint, child_angle, length * scale))
        frontier = following
    array = np.asarray(points)
    return array[:, 0], array[:, 1]


def random_multiplicative_cascade(
    levels: int = 10, branching: int = 2, sigma: float = 0.7, rng: np.random.Generator | None = None
) -> np.ndarray:
    """Construct a conservative lognormal multiplicative cascade measure."""
    if levels < 0 or branching < 2 or sigma < 0:
        raise ValueError("levels must be non-negative, branching >= 2, and sigma non-negative")
    rng = np.random.default_rng() if rng is None else rng
    masses = np.ones(1)
    for _ in range(levels):
        multipliers = rng.lognormal(mean=0.0, sigma=sigma, size=(len(masses), branching))
        multipliers /= multipliers.sum(axis=1, keepdims=True)
        masses = (masses[:, None] * multipliers).reshape(-1)
    return masses


def bedford_mcmullen_carpet(
    columns: int = 3, rows: int = 2, digits: tuple[tuple[int, int], ...] | None = None,
    n_points: int = 100000, rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Sample a Bedford–McMullen carpet from its allowed rectangular digits."""
    if columns < 2 or rows < 2 or n_points < 0:
        raise ValueError("columns and rows must be at least 2 and n_points non-negative")
    allowed = digits or tuple((i, j) for i in range(columns) for j in range(rows) if (i, j) != (columns - 1, rows - 1))
    if not allowed or any(not 0 <= i < columns or not 0 <= j < rows for i, j in allowed):
        raise ValueError("digits must be non-empty pairs within the rectangular grid")
    rng = np.random.default_rng() if rng is None else rng
    choices = rng.integers(len(allowed), size=(n_points, 12))
    xs = np.zeros(n_points)
    ys = np.zeros(n_points)
    for level in range(12):
        pairs = np.asarray(allowed)[choices[:, level]]
        xs = (xs + pairs[:, 0]) / columns
        ys = (ys + pairs[:, 1]) / rows
    return xs, ys


def baranski_carpet(
    rectangles: tuple[tuple[float, float, float, float], ...], n_points: int = 100000,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Sample a Barański carpet from diagonal rectangle maps (sx, sy, tx, ty)."""
    maps = np.asarray(rectangles, dtype=float)
    if maps.ndim != 2 or maps.shape[1] != 4 or len(maps) == 0 or n_points < 0:
        raise ValueError("rectangles must be non-empty (sx, sy, tx, ty) rows and n_points non-negative")
    if np.any(maps[:, :2] <= 0) or np.any(maps[:, :2] >= 1):
        raise ValueError("each rectangle contraction must be strictly between 0 and 1")
    if np.any(maps[:, 2:] < 0) or np.any(maps[:, 2] + maps[:, 0] > 1) or np.any(maps[:, 3] + maps[:, 1] > 1):
        raise ValueError("each affine rectangle must map the unit square into itself")
    rng = np.random.default_rng() if rng is None else rng
    points = np.zeros((n_points, 2))
    for _ in range(16):
        selected = maps[rng.integers(len(maps), size=n_points)]
        points[:, 0] = selected[:, 0] * points[:, 0] + selected[:, 2]
        points[:, 1] = selected[:, 1] * points[:, 1] + selected[:, 3]
    return points[:, 0], points[:, 1]


def lalley_gatzouras_carpet(
    columns: int = 3, rows: int = 2, vertical_scale: float = 0.5,
    digits: tuple[tuple[int, int], ...] | None = None, n_points: int = 100000,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Sample a Lalley–Gatzouras carpet with stronger horizontal contractions."""
    if columns < 2 or rows < 2 or not 0 < vertical_scale < 1 or n_points < 0:
        raise ValueError("invalid grid size, vertical_scale, or n_points")
    horizontal_scale = 1 / columns
    if horizontal_scale >= vertical_scale:
        raise ValueError("Lalley–Gatzouras construction requires horizontal_scale < vertical_scale")
    allowed = digits or tuple(
        (i, j)
        for i in range(columns)
        for j in range(rows)
        if not (i == columns - 1 and j == rows - 1)
    )
    if not allowed or any(not 0 <= i < columns or not 0 <= j < rows for i, j in allowed):
        raise ValueError("digits must be non-empty pairs within the rectangular grid")
    rng = np.random.default_rng() if rng is None else rng
    choices = np.asarray(allowed)[rng.integers(len(allowed), size=(n_points, 16))]
    xs = np.zeros(n_points)
    ys = np.zeros(n_points)
    for level in range(16):
        xs = (xs + choices[:, level, 0]) / columns
        ys = vertical_scale * ys + (choices[:, level, 1] / rows) * (1 - vertical_scale)
    return xs, ys


def binomial_multifractal_measure(
    levels: int = 10, p: float = 0.65
) -> np.ndarray:
    """Return the level-n binomial multiplicative measure on dyadic intervals."""
    if levels < 0 or not 0 < p < 1:
        raise ValueError("levels must be non-negative and p must be in (0, 1)")
    masses = np.ones(1)
    for _ in range(levels):
        masses = np.column_stack((masses * p, masses * (1 - p))).reshape(-1)
    return masses


def multifractal_random_walk(
    n: int = 10000, intermittency: float = 0.35, H: float = 0.5,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Generate a discrete multifractal random-walk approximation with lognormal volatility."""
    if n < 2 or intermittency < 0 or not 0 < H < 1:
        raise ValueError("n must be at least 2, intermittency non-negative, and H in (0, 1)")
    rng = np.random.default_rng() if rng is None else rng
    frequencies = np.fft.rfftfreq(n)
    spectrum = np.zeros_like(frequencies)
    spectrum[1:] = 1 / np.sqrt(frequencies[1:])
    noise = rng.normal(size=n)
    log_volatility = np.fft.irfft(np.fft.rfft(noise) * spectrum, n=n)
    log_volatility -= log_volatility.mean()
    log_volatility /= max(log_volatility.std(), np.finfo(float).eps)
    volatility = np.exp(intermittency * log_volatility - intermittency**2 / 2)
    increments = rng.normal(size=n) * volatility * n ** (-H)
    return np.arange(n + 1, dtype=float) / n, np.concatenate(([0.0], np.cumsum(increments)))


def plasma(size: int = 257, roughness: float = 0.7, rng: np.random.Generator | None = None) -> np.ndarray:
    """Plasma fractal (Diamond-Square).

    Args:
        size: Side length of the square grid (should be 2^n + 1).
        roughness: Roughness parameter controlling height variation.

    Returns:
        2D numpy array of height values normalised to [0, 1].
    """
    rng = np.random.default_rng() if rng is None else rng

    grid = np.zeros((size, size))
    grid[0, 0] = rng.random()
    grid[0, -1] = rng.random()
    grid[-1, 0] = rng.random()
    grid[-1, -1] = rng.random()

    step = size - 1
    scale = roughness
    while step > 1:
        half = step // 2

        for i in range(0, size - 1, step):
            for j in range(0, size - 1, step):
                avg = (grid[i, j] + grid[i, j + step] + grid[i + step, j] + grid[i + step, j + step]) / 4
                grid[i + half, j + half] = avg + rng.uniform(-1, 1) * scale

        for i in range(0, size, half):
            for j in range((i + half) % step, size, step):
                n = 0
                s = 0
                for dx, dy in [(-half, 0), (half, 0), (0, -half), (0, half)]:
                    ni, nj = i + dx, j + dy
                    if 0 <= ni < size and 0 <= nj < size:
                        s += grid[ni, nj]
                        n += 1
                grid[i, j] = s / n + rng.uniform(-1, 1) * scale

        step //= 2
        scale *= roughness

    return (grid - grid.min()) / (grid.max() - grid.min())
