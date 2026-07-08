"""Classic."""

from __future__ import annotations

import numpy as np


def triangle_wave(x: np.ndarray) -> np.ndarray:
    """Triangle wave.

    Args:
        x: Input array of real values.

    Returns:
        Triangle wave values in [0, 0.5].
    """

    return np.abs(x - np.round(x))


def blancmange(x: np.ndarray, n_terms: int = 20) -> np.ndarray:
    """Blancmange curve.

    Args:
        x: Input array of real values.
        n_terms: Number of summation terms.

    Returns:
        Blancmange curve values.
    """

    result = np.zeros_like(x)
    for n in range(n_terms):
        result += triangle_wave(2**n * x) / (2**n)
    return result


def de_rham_curve(
    p0: tuple[float, float] = (0, 0),
    p1: tuple[float, float] = (0, 1),
    p2: tuple[float, float] = (1, 1),
    p3: tuple[float, float] = (1, 0),
    iterations: int = 8,
) -> np.ndarray:
    """De Rham curve.

    Args:
        p0: First control point.
        p1: Second control point.
        p2: Third control point.
        p3: Fourth control point.
        iterations: Number of subdivision iterations.

    Returns:
        (N, 2) numpy array of curve vertices.
    """

    points = [np.array(p0), np.array(p1), np.array(p2), np.array(p3)]

    for _ in range(iterations):
        new_points = []
        for i in range(len(points) - 1):
            a = points[i]
            b = points[i + 1]
            new_points.append(a)
            new_points.append((a + b) / 2)
        new_points.append(points[-1])
        points = new_points

    return np.array(points)


def bifurcation(
    r_min: float = 2.5, r_max: float = 4.0, n_r: int = 10000, n_per_r: int = 1000, discard: int = 200
) -> tuple[np.ndarray, np.ndarray]:
    """Logistic map bifurcation diagram.

    Args:
        r_min: Minimum growth rate.
        r_max: Maximum growth rate.
        n_r: Number of r values to sample.
        n_per_r: Number of iterations to record per r value.
        discard: Transient iterations to discard before recording.

    Returns:
        Tuple (r_values, x_values) of 1D numpy arrays.
    """

    rs = np.linspace(r_min, r_max, n_r)
    xs = []
    ys = []
    for r in rs:
        x = 0.5
        for _ in range(discard):
            x = r * x * (1 - x)
        for _ in range(n_per_r):
            x = r * x * (1 - x)
            xs.append(r)
            ys.append(x)
    return np.array(xs), np.array(ys)


def weierstrass(x: np.ndarray, a: float = 0.5, b: float = 3, n_terms: int = 50) -> np.ndarray:
    """Weierstrass function.

    Args:
        x: Input array of real values.
        a: Amplitude factor (0 < a < 1).
        b: Frequency factor (b > 1).
        n_terms: Number of summation terms.

    Returns:
        Weierstrass function values.
    """

    result = np.zeros_like(x)
    for n in range(n_terms):
        result += a**n * np.cos(b**n * np.pi * x)
    return result
