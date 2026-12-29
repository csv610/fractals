"""Ifs."""

from __future__ import annotations

import numpy as np


def apollonian_gasket(n: int = 300000, rng: np.random.Generator | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Generate an Apollonian gasket via circle inversion.

    Args:
        n: Number of points to sample.

    Returns:
        A tuple ``(xs, ys)`` of 1-D arrays containing the sampled point coordinates.
    """
    rng = np.random.default_rng() if rng is None else rng

    r = 1.0
    centers = [(0.0, 0.0), (2.0 * r, 0.0), (r, np.sqrt(3) * r)]
    x, y = 0.5, 0.5
    xs, ys = [], []
    for _ in range(n):
        cx, cy = centers[rng.integers(3)]
        dx, dy = x - cx, y - cy
        d2 = dx * dx + dy * dy
        d2 = max(d2, 1e-10)
        fac = r * r / d2
        x = cx + dx * fac
        y = cy + dy * fac
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def barnsley_fern(n: int = 100000, rng: np.random.Generator | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Generate a Barnsley fern by an iterated function system.

    Args:
        n: Number of points to sample.

    Returns:
        A tuple ``(xs, ys)`` of 1-D arrays containing the sampled point coordinates.
    """
    rng = np.random.default_rng() if rng is None else rng

    x, y = 0.0, 0.0
    xs, ys = [x], [y]

    for _ in range(n):
        r = rng.random()
        if r < 0.01:
            x, y = 0.0, 0.16 * y
        elif r < 0.86:
            x, y = 0.85 * x + 0.04 * y, -0.04 * x + 0.85 * y + 1.6
        elif r < 0.93:
            x, y = 0.2 * x - 0.26 * y, 0.23 * x + 0.22 * y + 1.6
        else:
            x, y = -0.15 * x + 0.28 * y, 0.26 * x + 0.24 * y + 0.44
        xs.append(x)
        ys.append(y)

    return np.array(xs), np.array(ys)


def twin_dragon(n_points: int = 150000, rng: np.random.Generator | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Sample the twin-dragon tile using its two-map iterated function system.

    The maps are ``z -> (1+i)z/2 + 1`` and ``z -> (1+i)z/2 - 1``. Each is a
    contraction by ``1/sqrt(2)`` followed by a 45-degree rotation.

    Args:
        n_points: Number of IFS points to return.
        rng: Optional NumPy generator for reproducible sampling.

    Returns:
        Arrays of x- and y-coordinates sampling the filled twin-dragon tile.
    """
    if n_points < 0:
        raise ValueError("n_points must be non-negative")
    rng = np.random.default_rng() if rng is None else rng

    x = y = 0.0
    xs = np.empty(n_points, dtype=np.float64)
    ys = np.empty(n_points, dtype=np.float64)
    for index in range(n_points):
        translation = 1.0 if rng.integers(2) == 0 else -1.0
        x, y = (x - y) / 2 + translation, (x + y) / 2
        xs[index], ys[index] = x, y
    return xs, ys


def fractal_canopy(
    order: int = 10,
    x: float = 0,
    y: float = 0,
    angle: float = 90,
    length: float = 4,
    spread: float = 35,
    ratio: float = 0.72,
    rng: np.random.Generator | None = None,
) -> list:
    """Generate a fractal canopy with stochastic branch variation.

    Args:
        order: Maximum recursion depth.
        x: X-coordinate of the root point.
        y: Y-coordinate of the root point.
        angle: Initial branch angle in degrees (measured from the positive
            y-axis).
        length: Length of the trunk segment.
        spread: Angular spread between child branches in degrees.
        ratio: Length scaling factor between successive branch generations.

    Returns:
        A list of ``((x1, y1), (x2, y2))`` tuples representing line segments.
    """
    rng = np.random.default_rng() if rng is None else rng

    lines = []

    def branch(o, x, y, a, l):
        if o == 0 or l < 0.005:
            return
        x2 = x + l * np.cos(np.radians(a))
        y2 = y + l * np.sin(np.radians(a))
        lines.append(((x, y), (x2, y2)))
        s = spread + rng.uniform(-10, 10)
        r = ratio + rng.uniform(-0.05, 0.05)
        branch(o - 1, x2, y2, a + s, l * r)
        branch(o - 1, x2, y2, a - s, l * r)

    branch(order, x, y, angle, length)
    return lines


def fractal_tree(
    order: int = 10,
    x: float = 0,
    y: float = 0,
    angle: float = 90,
    length: float = 1,
    spread: float = 30,
    ratio: float = 0.7,
) -> list:
    """Generate a deterministic fractal tree.

    Args:
        order: Maximum recursion depth.
        x: X-coordinate of the root point.
        y: Y-coordinate of the root point.
        angle: Initial branch angle in degrees (measured from the positive
            y-axis).
        length: Length of the trunk segment.
        spread: Angular spread between child branches in degrees.
        ratio: Length scaling factor between successive branch generations.

    Returns:
        A list of ``((x1, y1), (x2, y2))`` tuples representing line segments.
    """

    lines = []

    def branch(o, x, y, a, l):
        if o == 0 or l < 0.001:
            return
        x2 = x + l * np.cos(np.radians(a))
        y2 = y + l * np.sin(np.radians(a))
        lines.append(((x, y), (x2, y2)))
        branch(o - 1, x2, y2, a + spread, l * ratio)
        branch(o - 1, x2, y2, a - spread, l * ratio)

    branch(order, x, y, angle, length)
    return lines


def chaos_game_polygon(
    n: int = 100000, sides: int = 5, r: float = 0.5, rng: np.random.Generator | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """Generate a chaos-game polygon fractal.

    Args:
        n: Number of points to sample.
        sides: Number of polygon vertices.
        r: Fractional distance to move toward the chosen vertex at each
            iteration.

    Returns:
        A tuple ``(xs, ys)`` of 1-D arrays containing the sampled point
        coordinates.
    """
    rng = np.random.default_rng() if rng is None else rng

    verts = np.array([[np.cos(2 * np.pi * k / sides), np.sin(2 * np.pi * k / sides)] for k in range(sides)])
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        v = verts[rng.integers(sides)]
        x = x + (v[0] - x) * r
        y = y + (v[1] - y) * r
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def ifs_coral(n: int = 200000, rng: np.random.Generator | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Generate an IFS coral fractal.

    Args:
        n: Number of points to sample.

    Returns:
        A tuple ``(xs, ys)`` of 1-D arrays containing the sampled point
        coordinates (points with ``y >= 1.5`` are discarded).
    """
    rng = np.random.default_rng() if rng is None else rng

    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        r = rng.random()
        if r < 0.25:
            x, y = 0.05 * x, 0.6 * y + 0.2
        elif r < 0.50:
            x, y = -0.05 * x, -0.5 * y + 0.4
        elif r < 0.75:
            x, y = 0.46 * x - 0.15 * y, 0.39 * x + 0.38 * y + 0.6
        else:
            x, y = 0.47 * x - 0.15 * y, 0.17 * x + 0.42 * y + 1.1
        if y < 1.5:
            xs.append(x)
            ys.append(y)
    return np.array(xs), np.array(ys)


def kleinian_group(n: int = 300000, rng: np.random.Generator | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Generate a Kleinian group limit-set fractal via circle inversion.

    Args:
        n: Number of points to sample.

    Returns:
        A tuple ``(xs, ys)`` of 1-D arrays containing the sampled point
        coordinates (points with radius ``>= 10`` are discarded).
    """
    rng = np.random.default_rng() if rng is None else rng

    centers = [(-1.5, 0), (1.5, 0), (0, -1.5), (0, 1.5)]
    r = 0.5
    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        cx, cy = centers[rng.integers(4)]
        dx, dy = x - cx, y - cy
        d2 = dx * dx + dy * dy
        d2 = max(d2, 1e-10)
        fac = r * r / d2
        x = cx + dx * fac
        y = cy + dy * fac
        if np.hypot(x, y) < 10:
            xs.append(x)
            ys.append(y)
    return np.array(xs), np.array(ys)


def pentaplexity(
    n: int = 200000, scale: float = 0.4, rng: np.random.Generator | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """Generate a Pentaplexity fractal via circle inversion on five centres.

    Args:
        n: Number of points to sample.
        scale: Radius scaling factor for the inversion circles.

    Returns:
        A tuple ``(xs, ys)`` of 1-D arrays containing the sampled point
        coordinates (points with radius ``>= 5`` are discarded).
    """
    rng = np.random.default_rng() if rng is None else rng

    phi = (1 + np.sqrt(5)) / 2
    angles = np.array([2 * np.pi * k / 5 for k in range(5)])
    dirs = np.array([[np.cos(a), np.sin(a)] for a in angles])
    centers = dirs * phi
    radii = np.full(5, scale)

    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        idx = rng.integers(5)
        cx, cy = centers[idx]
        r = radii[idx]
        dx, dy = x - cx, y - cy
        d2 = dx * dx + dy * dy
        d2 = max(d2, 1e-10)
        fac = r * r / d2
        x = cx + dx * fac
        y = cy + dy * fac
        if np.hypot(x, y) < 5:
            xs.append(x)
            ys.append(y)
    return np.array(xs), np.array(ys)


def pythagoras_tree(order: int = 10, x: float = 0, y: float = 0, angle: float = 90, length: float = 1) -> list:
    """Generate a Pythagoras tree fractal.

    Args:
        order: Maximum recursion depth.
        x: X-coordinate of the root point.
        y: Y-coordinate of the root point.
        angle: Initial branch angle in degrees (measured from the positive
            y-axis).
        length: Length of the trunk segment.

    Returns:
        A list of ``(x1, y1, x2, y2)`` tuples representing line segments.
    """

    lines = []

    def draw(o, x, y, a, l):
        if o == 0:
            return
        x1 = x + l * np.cos(np.radians(a))
        y1 = y + l * np.sin(np.radians(a))
        lines.append((x, y, x1, y1))
        x2 = x1 + l * np.cos(np.radians(a - 90)) * 0.5
        y2 = y1 + l * np.sin(np.radians(a - 90)) * 0.5
        draw(o - 1, x1, y1, a + 45, l / np.sqrt(2))
        draw(o - 1, x2, y2, a - 45, l / np.sqrt(2))

    draw(order, x, y, angle, length)
    return lines


def sierpinski_triangle(n_points: int = 50000, rng: np.random.Generator | None = None) -> np.ndarray:
    """Generate a Sierpinski triangle via the chaos game.

    Args:
        n_points: Number of points to sample.

    Returns:
        An ``(n_points, 2)`` array of sampled point coordinates.
    """
    rng = np.random.default_rng() if rng is None else rng

    vertices = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
    point = np.array([0.0, 0.0])
    points = np.zeros((n_points, 2))

    for i in range(n_points):
        v = vertices[rng.integers(3)]
        point = (point + v) / 2
        points[i] = point

    return points


def spiral_ifr(
    n: int = 200000, a: float = 0.4, b: float = 0.9, rng: np.random.Generator | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """Generate a spiral IFR (Iterated Function System) fractal.

    Args:
        n: Number of points to sample.
        a: X-axis scaling / rotation coefficient.
        b: Y-axis scaling / rotation coefficient.

    Returns:
        A tuple ``(xs, ys)`` of 1-D arrays containing the sampled point
        coordinates.
    """
    rng = np.random.default_rng() if rng is None else rng

    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        r = rng.random()
        if r < 0.25:
            x, y = -a * x + b * y, -b * x - a * y + 1
        elif r < 0.50:
            x, y = a * x - b * y, b * x + a * y + 1
        elif r < 0.75:
            x, y = -a * x - b * y + 1, b * x - a * y
        else:
            x, y = a * x + b * y, -b * x + a * y + 1
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)
