"""Stochastic."""

from __future__ import annotations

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
