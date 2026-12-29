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


def fractal_dendrite(
    h: int = 800,
    w: int = 1000,
    max_iter: int = 256,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
) -> np.ndarray:
    """Render the quadratic Julia dendrite for ``z**2 + i``."""
    return julia(h, w, 1j, max_iter, x_min, x_max, y_min, y_max)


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


def mandelbox_volume(
    res: int = 48, max_iter: int = 24, scale: float = 2.0, bound: float = 1.5
) -> np.ndarray:
    """Return a voxel mask for a 3D Mandelbox parameter-space approximation."""
    if res < 2 or max_iter < 1 or bound <= 0:
        raise ValueError("res must be at least 2, max_iter positive, and bound positive")
    axis = np.linspace(-bound, bound, res)
    cx, cy, cz = np.meshgrid(axis, axis, axis, indexing="ij")
    zx, zy, zz = cx.copy(), cy.copy(), cz.copy()
    active = np.ones(cx.shape, dtype=bool)
    for _ in range(max_iter):
        zx = np.where(zx > 1, 2 - zx, np.where(zx < -1, -2 - zx, zx))
        zy = np.where(zy > 1, 2 - zy, np.where(zy < -1, -2 - zy, zy))
        zz = np.where(zz > 1, 2 - zz, np.where(zz < -1, -2 - zz, zz))
        radius_sq = zx**2 + zy**2 + zz**2
        fold = np.where(radius_sq < 0.25, 4.0, np.where(radius_sq < 1.0, 1.0 / np.maximum(radius_sq, 1e-12), 1.0))
        next_x, next_y, next_z = scale * fold * zx + cx, scale * fold * zy + cy, scale * fold * zz + cz
        next_active = np.sqrt(next_x**2 + next_y**2 + next_z**2) <= 100.0
        zx, zy, zz = np.where(active, next_x, zx), np.where(active, next_y, zy), np.where(active, next_z, zz)
        active &= next_active
    return active


def amazing_box_volume(res: int = 48, max_iter: int = 24, bound: float = 1.5) -> np.ndarray:
    """Render an Amazing Box variant using the Mandelbox map at scale ``-1.5``."""
    return mandelbox_volume(res=res, max_iter=max_iter, scale=-1.5, bound=bound)


def mandelbulb_volume(res: int = 48, power: int = 8, max_iter: int = 24, bound: float = 1.5) -> np.ndarray:
    """Return a voxel mask approximating the 3D Mandelbulb parameter set."""
    if res < 2 or power < 2 or max_iter < 1 or bound <= 0:
        raise ValueError("res and power must be at least 2, max_iter and bound positive")
    axis = np.linspace(-bound, bound, res)
    cx, cy, cz = np.meshgrid(axis, axis, axis, indexing="ij")
    zx = np.zeros_like(cx)
    zy = np.zeros_like(cy)
    zz = np.zeros_like(cz)
    active = np.ones(cx.shape, dtype=bool)
    for _ in range(max_iter):
        radius = np.sqrt(zx**2 + zy**2 + zz**2)
        theta = np.arccos(np.clip(np.divide(zz, radius, out=np.zeros_like(zz), where=radius > 0), -1, 1))
        phi = np.arctan2(zy, zx)
        radius_power = np.where(active, np.minimum(radius, 2.0) ** power, 0.0)
        with np.errstate(over="ignore", invalid="ignore"):
            next_x = radius_power * np.sin(power * theta) * np.cos(power * phi) + cx
            next_y = radius_power * np.sin(power * theta) * np.sin(power * phi) + cy
            next_z = radius_power * np.cos(power * theta) + cz
        next_active = active & (np.sqrt(next_x**2 + next_y**2 + next_z**2) <= 2.0)
        zx = np.where(next_active, next_x, zx)
        zy = np.where(next_active, next_y, zy)
        zz = np.where(next_active, next_z, zz)
        active = next_active
    return active


def quaternion_julia_3d_slice(
    res: int = 40,
    max_iter: int = 24,
    w_slice: float = 0.0,
    c: tuple[float, float, float, float] = (-0.2, 0.7, 0.0, 0.0),
    bound: float = 1.5,
) -> np.ndarray:
    """Return a 3D voxel slice of a quaternion Julia set at fixed fourth coordinate."""
    if res < 2 or max_iter < 1 or bound <= 0 or len(c) != 4:
        raise ValueError("res, max_iter, bound, or quaternion parameter is invalid")
    axis = np.linspace(-bound, bound, res)
    x, y, z = np.meshgrid(axis, axis, axis, indexing="ij")
    w = np.full_like(x, w_slice)
    ca, cb, cc, cd = c
    active = np.ones(x.shape, dtype=bool)
    for _ in range(max_iter):
        a2 = x**2 - y**2 - z**2 - w**2 + ca
        b2 = 2 * x * y + cb
        c2 = 2 * x * z + cc
        d2 = 2 * x * w + cd
        norm = np.sqrt(a2**2 + b2**2 + c2**2 + d2**2)
        active &= norm <= 2.0
        x, y, z, w = np.where(active, a2, x), np.where(active, b2, y), np.where(active, c2, z), np.where(active, d2, w)
    return active


def bicomplex_mandelbrot_slice(
    res: int = 500,
    max_iter: int = 100,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
    j_slice: float = 0.0,
    ij_slice: float = 0.0,
) -> np.ndarray:
    """Render a 2D slice of the 4D bicomplex Mandelbrot parameter set."""
    x_axis = np.linspace(x_min, x_max, res)
    y_axis = np.linspace(y_min, y_max, res)
    ca, cb = np.meshgrid(x_axis, y_axis)
    cc = np.full_like(ca, j_slice)
    cd = np.full_like(ca, ij_slice)
    a = np.zeros_like(ca)
    b = np.zeros_like(cb)
    c = np.zeros_like(cc)
    d = np.zeros_like(cd)
    div = np.full(ca.shape, max_iter, dtype=np.int32)
    active = np.ones(ca.shape, dtype=bool)
    for index in range(max_iter):
        a2 = a**2 - b**2 - c**2 + d**2 + ca
        b2 = 2 * (a * b - c * d) + cb
        c2 = 2 * (a * c - b * d) + cc
        d2 = 2 * (a * d + b * c) + cd
        escaped = active & (np.sqrt(a2**2 + b2**2 + c2**2 + d2**2) > 2.0)
        div[escaped & (div == max_iter)] = index
        active &= ~escaped
        a, b, c, d = np.where(active, a2, a), np.where(active, b2, b), np.where(active, c2, c), np.where(active, d2, d)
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


_CUBIC_ROOTS = np.exp(2j * np.pi * np.arange(3) / 3)


def _cubic_method_step(method: str, z: np.ndarray, previous: np.ndarray, relaxation: float) -> np.ndarray:
    value = z**3 - 1
    first = 3 * z**2
    second = 6 * z
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        if method == "newton":
            return value / first
        if method == "relaxed_newton":
            return relaxation * value / first
        if method == "halley":
            return 2 * value * first / (2 * first**2 - value * second)
        if method == "chebyshev":
            return value / first + (value / first) ** 2 * second / (2 * first)
        if method == "schroder":
            return value * first / (first**2 - value * second)
        if method == "householder":
            numerator = 6 * value * first**2 - 3 * value**2 * second
            denominator = 6 * first**3 - 6 * value * first * second + value**2 * 6
            return numerator / denominator
        if method == "laguerre":
            radical = np.sqrt(2 * (2 * first**2 - 3 * value * second))
            plus = first + radical
            minus = first - radical
            denominator = np.where(np.abs(plus) >= np.abs(minus), plus, minus)
            return 3 * value / denominator
        if method == "secant":
            return value * (z - previous) / (value - (previous**3 - 1))
    raise ValueError(f"Unknown root-finding method: {method}")


def _root_basin(
    method: str,
    h: int,
    w: int,
    max_iter: int,
    x_min: float,
    x_max: float,
    y_min: float,
    y_max: float,
    relaxation: float = 1.0,
    tolerance: float = 1e-8,
) -> np.ndarray:
    """Render the convergence basins for a method applied to ``z**3 - 1``."""
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    Z = (x[None, :] + 1j * y[:, None]).astype(np.complex128)
    active = np.ones(Z.shape, dtype=bool)
    previous = Z + (1e-4 + 1e-4j)

    for _ in range(max_iter):
        safe = active & (np.abs(Z**3 - 1) > tolerance)
        step = _cubic_method_step(method, Z, previous, relaxation)
        candidate = Z - step
        finite = np.isfinite(candidate.real) & np.isfinite(candidate.imag)
        if method == "secant":
            previous = np.where(safe, Z, previous)
        Z = np.where(safe & finite, candidate, Z)
        active &= finite & (np.abs(Z**3 - 1) > tolerance)
        if not np.any(active):
            break

    distances = np.abs(Z[..., None] - _CUBIC_ROOTS)
    nearest = np.argmin(distances, axis=-1) + 1
    converged = np.min(distances, axis=-1) <= max(tolerance * 10, 1e-6)
    return np.where(converged, nearest, 0).astype(np.int8)


def _root_fractal(method: str, h: int, w: int, max_iter: int, x_min: float,
                  x_max: float, y_min: float, y_max: float, **kwargs: float) -> np.ndarray:
    return _root_basin(method, h, w, max_iter, x_min, x_max, y_min, y_max, **kwargs)


def newton_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -2, x_max: float = 2, y_min: float = -2, y_max: float = 2,
) -> np.ndarray:
    """Generate Newton basins for ``z**3 - 1``; zero marks nonconvergence."""
    return _root_fractal("newton", h, w, max_iter, x_min, x_max, y_min, y_max)


def halley_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -2, x_max: float = 2, y_min: float = -2, y_max: float = 2,
) -> np.ndarray:
    """Generate Halley-method basins for ``z**3 - 1``."""
    return _root_fractal("halley", h, w, max_iter, x_min, x_max, y_min, y_max)


def householder_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -2, x_max: float = 2, y_min: float = -2, y_max: float = 2,
) -> np.ndarray:
    """Generate fourth-order Householder-method basins for ``z**3 - 1``."""
    return _root_fractal("householder", h, w, max_iter, x_min, x_max, y_min, y_max)


def schroder_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -2, x_max: float = 2, y_min: float = -2, y_max: float = 2,
) -> np.ndarray:
    """Generate Schröder-method basins for ``z**3 - 1``."""
    return _root_fractal("schroder", h, w, max_iter, x_min, x_max, y_min, y_max)


def chebyshev_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -2, x_max: float = 2, y_min: float = -2, y_max: float = 2,
) -> np.ndarray:
    """Generate Chebyshev-method basins for ``z**3 - 1``."""
    return _root_fractal("chebyshev", h, w, max_iter, x_min, x_max, y_min, y_max)


def laguerre_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -2, x_max: float = 2, y_min: float = -2, y_max: float = 2,
) -> np.ndarray:
    """Generate Laguerre-method basins for the cubic ``z**3 - 1``."""
    return _root_fractal("laguerre", h, w, max_iter, x_min, x_max, y_min, y_max)


def secant_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -2, x_max: float = 2, y_min: float = -2, y_max: float = 2,
) -> np.ndarray:
    """Generate a secant-method basin construction using a fixed small seed offset."""
    return _root_fractal("secant", h, w, max_iter, x_min, x_max, y_min, y_max)


def relaxed_newton_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -2, x_max: float = 2, y_min: float = -2, y_max: float = 2,
    relaxation: float = 0.8,
) -> np.ndarray:
    """Generate relaxed-Newton basins; ``relaxation`` scales each Newton step."""
    if not 0 < relaxation < 2:
        raise ValueError("relaxation must be between 0 and 2")
    return _root_fractal("relaxed_newton", h, w, max_iter, x_min, x_max, y_min, y_max,
                         relaxation=relaxation)


def transcendental_newton_fractal(
    h: int = 800, w: int = 1000, max_iter: int = 50,
    x_min: float = -7, x_max: float = 7, y_min: float = -2, y_max: float = 2,
    tolerance: float = 1e-8,
    function: str = "sin",
) -> np.ndarray:
    """Render Newton basins for a transcendental function's zero set.

    ``function`` may be ``"sin"`` (roots ``n*pi``), ``"cos"`` (roots
    ``pi/2+n*pi``), or ``"exp_minus_one"`` (roots ``2*pi*i*n``).
    """
    if function not in {"sin", "cos", "exp_minus_one"}:
        raise ValueError("function must be 'sin', 'cos', or 'exp_minus_one'")
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    Z = x[None, :] + 1j * y[:, None]
    for _ in range(max_iter):
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            if function == "sin":
                correction = np.tan(Z)
            elif function == "cos":
                correction = -1 / np.tan(Z)
            else:
                correction = 1 - np.exp(-Z)
            candidate = Z - correction
        finite = np.isfinite(candidate.real) & np.isfinite(candidate.imag)
        Z = np.where(finite, candidate, Z)
        if not np.any(finite):
            break
    if function == "sin":
        root_index = np.rint(Z.real / np.pi).astype(np.int64)
        roots = root_index * np.pi
        first_root = int(np.ceil(x_min / np.pi))
        last_root = int(np.floor(x_max / np.pi))
        converged = (np.abs(Z - roots) < tolerance) & (root_index >= first_root) & (root_index <= last_root)
    elif function == "cos":
        root_index = np.rint(Z.real / np.pi - 0.5).astype(np.int64)
        roots = (root_index + 0.5) * np.pi
        first_root = int(np.ceil(x_min / np.pi - 0.5))
        last_root = int(np.floor(x_max / np.pi - 0.5))
        converged = (np.abs(Z - roots) < tolerance) & (root_index >= first_root) & (root_index <= last_root)
    else:
        root_index = np.rint(Z.imag / (2 * np.pi)).astype(np.int64)
        roots = 2j * np.pi * root_index
        first_root = int(np.ceil(y_min / (2 * np.pi)))
        last_root = int(np.floor(y_max / (2 * np.pi)))
        converged = (np.abs(Z - roots) < tolerance) & (root_index >= first_root) & (root_index <= last_root)
    return np.where(converged, root_index - first_root + 1, 0).astype(np.int16)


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
