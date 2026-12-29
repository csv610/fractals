"""Escape Time."""

from __future__ import annotations

import numpy as np


def biomorph(
    h: int = 800, w: int = 1000, max_iter: int = 100, threshold: float = 10
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Generate the Biomorph fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        threshold: Divergence threshold for the real and imaginary components.

    Returns:
        Tuple of (iteration count array, X meshgrid, Y meshgrid).
    """

    x = np.linspace(-2, 2, w)
    y = np.linspace(-2, 2, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = Z * Z + C
        diverged = (np.abs(Z.real) > threshold) & (np.abs(Z.imag) > threshold)
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 0

    return div, X, Y


def buddhabrot(
    samples: int = 2000000,
    max_iter: int = 200,
    res: int = 500,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Generate the Buddhabrot fractal.

    Args:
        samples: Number of random sample points to trace.
        max_iter: Maximum number of iterations per point.
        res: Resolution of the output image in pixels.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of log-scaled orbit density values.
    """
    rng = np.random.default_rng() if rng is None else rng

    hist = np.zeros((res, res), dtype=np.float64)

    for _ in range(samples // 2):
        cx = rng.uniform(-2, 2)
        cy = rng.uniform(-2, 2)
        zx, zy = 0.0, 0.0
        orbit = []
        for i in range(max_iter):
            zx2, zy2 = zx * zx, zy * zy
            if zx2 + zy2 > 4:
                for ox, oy in orbit:
                    ix = int((ox - x_min) / (x_max - x_min) * res)
                    iy = int((oy - y_min) / (y_max - y_min) * res)
                    if 0 <= ix < res and 0 <= iy < res:
                        hist[iy, ix] += 1
                break
            zy = 2 * zx * zy + cy
            zx = zx2 - zy2 + cx
            orbit.append((zx, zy))

    hist = np.log1p(hist)
    hist = np.maximum(hist, 0)
    return hist


def burning_ship(
    h: int = 800,
    w: int = 1000,
    max_iter: int = 256,
    x_min: float = -2,
    x_max: float = 1,
    y_min: float = -2,
    y_max: float = 1,
) -> np.ndarray:
    """Generate the Burning Ship fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = (np.abs(Z.real) + 1j * np.abs(Z.imag)) ** 2 + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2

    return div


def julia(
    h: int = 1000,
    w: int = 1500,
    c: complex = -0.7 + 0.27j,
    max_iter: int = 256,
    x_min: float = -1.5,
    x_max: float = 1.5,
    y_min: float = -1.5,
    y_max: float = 1.5,
) -> np.ndarray:
    """Generate the Julia set fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        c: Complex constant for the Julia iteration.
        max_iter: Maximum number of iterations per point.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    div = np.full(Z.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = Z * Z + c
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2

    return div


def lyapunov(res: int = 500, seq: str = "AB", n_iter: int = 500, discard: int = 100) -> np.ndarray:
    """Generate the Lyapunov fractal.

    Args:
        res: Resolution of the output image in pixels.
        seq: Sequence of A and B values defining the logistic map switching pattern.
        n_iter: Number of iterations for the Lyapunov exponent calculation.
        discard: Number of initial iterations to discard before exponent calculation.

    Returns:
        2D array of Lyapunov exponent values.
    """

    A_min, A_max = 2, 4
    B_min, B_max = 2, 4
    A_vals = np.linspace(A_min, A_max, res)
    B_vals = np.linspace(B_min, B_max, res)
    AA, BB = np.meshgrid(A_vals, B_vals)
    lyap = np.zeros_like(AA)
    n_seq = len(seq)

    for i in range(res):
        for j in range(res):
            x = 0.5
            r_vals = np.array([AA[i, j] if s == "A" else BB[i, j] for s in seq])
            ly = 0
            for k in range(n_iter + discard):
                r = r_vals[k % n_seq]
                x = r * x * (1 - x)
                if k >= discard:
                    ly += np.log(np.abs(r * (1 - 2 * x)))
            lyap[i, j] = ly / n_iter

    return lyap


def magnet(
    h: int = 800,
    w: int = 1000,
    max_iter: int = 256,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
) -> np.ndarray:
    """Generate the Magnet type 1 fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = ((Z**2 + C - 1) / (2 * Z + C - 2)) ** 2
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2
        Z[np.isnan(Z)] = 2

    return div


def mandelbox_slice(
    res: int = 800,
    max_iter: int = 50,
    scale: float = 2,
    z_slice: float = 0,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
) -> np.ndarray:
    """Generate a 2D slice of the Mandelbox fractal.

    Args:
        res: Resolution of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        scale: Scale factor applied after the box fold operation.
        z_slice: Fixed z-coordinate value for the 2D slice.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, res)
    y = np.linspace(y_min, y_max, res)
    X, Y = np.meshgrid(x, y)
    cx, cy = X, Y
    zx, zy, zz = X, Y, np.full_like(X, z_slice)
    div = np.full(X.shape, max_iter, dtype=int)
    fixed_radius = 1
    min_radius = 0.5

    for i in range(max_iter):
        zx = np.where(zx > 1, 2 - zx, np.where(zx < -1, -2 - zx, zx))
        zy = np.where(zy > 1, 2 - zy, np.where(zy < -1, -2 - zy, zy))
        zz = np.where(zz > 1, 2 - zz, np.where(zz < -1, -2 - zz, zz))
        r2 = np.maximum(zx**2 + zy**2 + zz**2, 1e-10)
        m = np.where(r2 < min_radius**2, 4, np.where(r2 < fixed_radius**2, 1 / r2, 1))
        zx *= m * scale
        zy *= m * scale
        zz *= m * scale
        zx += cx
        zy += cy
        diverged = r2 > 4
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i

    return div


def mandelbrot(
    h: int = 1000,
    w: int = 1500,
    max_iter: int = 256,
    x_min: float = -2.5,
    x_max: float = 1.5,
    y_min: float = -2,
    y_max: float = 2,
) -> np.ndarray:
    """Generate the Mandelbrot set fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = Z * Z + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2

    return div


def mandelbulb_slice(
    res: int = 800,
    power: int = 8,
    max_iter: int = 50,
    z_slice: float = 0,
    x_min: float = -1.5,
    x_max: float = 1.5,
    y_min: float = -1.5,
    y_max: float = 1.5,
) -> np.ndarray:
    """Generate a 2D slice of the Mandelbulb fractal.

    Args:
        res: Resolution of the output image in pixels.
        power: Power exponent for the Mandelbulb iteration.
        max_iter: Maximum number of iterations per point.
        z_slice: Fixed z-coordinate value for the 2D slice.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, res)
    y = np.linspace(y_min, y_max, res)
    X, Y = np.meshgrid(x, y)
    c = X + 1j * Y
    zx, zy, zz = X, Y, np.full_like(X, z_slice)
    div = np.full(X.shape, max_iter, dtype=int)

    for i in range(max_iter):
        r = np.sqrt(zx**2 + zy**2 + zz**2)
        r = np.maximum(r, 1e-10)
        th = np.arccos(np.clip(zz / r, -1, 1))
        ph = np.arctan2(zy, zx)
        rn = r**power
        zx = rn * np.sin(th * power) * np.cos(ph * power) + np.real(c)
        zy = rn * np.sin(th * power) * np.sin(ph * power) + np.imag(c)
        zz = rn * np.cos(th * power)
        diverged = r > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i

    return div


def multibrot(
    h: int = 400,
    w: int = 500,
    max_iter: int = 256,
    power: int = 3,
    x_min: float = -1.5,
    x_max: float = 1.5,
    y_min: float = -1.5,
    y_max: float = 1.5,
) -> np.ndarray:
    """Generate the Multibrot fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        power: Power exponent for the Multibrot iteration.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)
    for i in range(max_iter):
        Z = Z**power + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2
    return div


def nebulabrot(
    samples: int = 2000000,
    res: int = 500,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Generate the Nebulabrot fractal.

    Args:
        samples: Number of random sample points to trace.
        res: Resolution of the output image in pixels.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        3D array of shape (res, res, 3) representing an RGB color image.
    """
    rng = np.random.default_rng() if rng is None else rng

    hist = [np.zeros((res, res), dtype=np.float64) for _ in range(3)]
    bands = [(0, 20), (20, 100), (100, 500)]

    for _ in range(samples // 2):
        cx = rng.uniform(-2, 2)
        cy = rng.uniform(-2, 2)
        zx, zy = 0.0, 0.0
        orbit = []
        for i in range(500):
            zx2, zy2 = zx * zx, zy * zy
            if zx2 + zy2 > 4:
                for ox, oy in orbit:
                    ix = int((ox - x_min) / (x_max - x_min) * res)
                    iy = int((oy - y_min) / (y_max - y_min) * res)
                    if 0 <= ix < res and 0 <= iy < res:
                        for b, (lo, hi) in enumerate(bands):
                            if lo <= len(orbit) < hi:
                                hist[b][iy, ix] += 1
                break
            zy = 2 * zx * zy + cy
            zx = zx2 - zy2 + cx
            orbit.append((zx, zy))

    rgb = np.zeros((res, res, 3))
    for b in range(3):
        h = np.log1p(hist[b])
        h = h / np.max(h) if np.max(h) > 0 else h
        rgb[:, :, b] = h
    return rgb


def newton_fractal(
    h: int = 800,
    w: int = 1000,
    max_iter: int = 50,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
) -> np.ndarray:
    """Generate Newton's fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of root indices indicating convergence basin for each pixel.
    """

    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y

    roots = np.array([1, -0.5 + 0.866j, -0.5 - 0.866j])
    idx = np.zeros(Z.shape, dtype=int)

    for i in range(max_iter):
        Z = Z - (Z**3 - 1) / (3 * Z**2)
        Z[np.isnan(Z)] = 0

    for k, r in enumerate(roots):
        mask = np.abs(Z - r) < 0.01
        idx[mask] = k + 1

    return idx


def nova_fractal(
    h: int = 800,
    w: int = 1000,
    max_iter: int = 50,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
) -> np.ndarray:
    """Generate the Nova fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of convergence iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.ones_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z2 = Z - (Z**3 - 1) / (3 * Z**2) + C
        diff = np.abs(Z2 - Z)
        Z = Z2
        converged = diff < 1e-6
        div_changed = converged & (div == max_iter)
        div[div_changed] = i
        Z[converged | np.isnan(Z)] = 1

    return div


def quaternion_julia_slice(
    res: int = 800,
    c: complex = -0.7 + 0.27j,
    max_iter: int = 50,
    slice_dim: str = "w",
    slice_val: float = 0,
    x_min: float = -1.5,
    x_max: float = 1.5,
    y_min: float = -1.5,
    y_max: float = 1.5,
) -> np.ndarray:
    """Generate a 2D slice of the Quaternion Julia set.

    Args:
        res: Resolution of the output image in pixels.
        c: Complex constant for the quaternion Julia iteration.
        max_iter: Maximum number of iterations per point.
        slice_dim: Quaternion dimension to slice through (e.g., "w").
        slice_val: Fixed coordinate value for the chosen slice dimension.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, res)
    y = np.linspace(y_min, y_max, res)
    X, Y = np.meshgrid(x, y)
    zx, zy = X, Y
    zw = np.full_like(X, slice_val)
    zz = np.zeros_like(X)
    div = np.full(X.shape, max_iter, dtype=int)

    cr, ci = np.real(c), np.imag(c)

    for i in range(max_iter):
        nx = zx * zx - zy * zy - zz * zz - zw * zw + cr
        ny = 2 * zx * zy + ci
        nz = 2 * zx * zz
        nw = 2 * zx * zw
        zx, zy, zz, zw = nx, ny, nz, nw
        r2 = zx * zx + zy * zy + zz * zz + zw * zw
        diverged = r2 > 4
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i

    return div


def tricorn(
    h: int = 800,
    w: int = 1000,
    max_iter: int = 256,
    x_min: float = -2,
    x_max: float = 1,
    y_min: float = -2,
    y_max: float = 2,
) -> np.ndarray:
    """Generate the Tricorn fractal.

    Args:
        h: Height of the output image in pixels.
        w: Width of the output image in pixels.
        max_iter: Maximum number of iterations per point.
        x_min: Minimum x bound of the complex plane.
        x_max: Maximum x bound of the complex plane.
        y_min: Minimum y bound of the complex plane.
        y_max: Maximum y bound of the complex plane.

    Returns:
        2D array of iteration counts at each pixel.
    """

    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = np.conj(Z) ** 2 + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2

    return div
