"""Tilings Geometric."""

from __future__ import annotations

import numpy as np


def h_fractal(order: int = 6, x: float = 0, y: float = 0, size: float = 1) -> list:
    """H-fractal.

    Args:
        order: Recursion depth of the fractal.
        x: Centre x-coordinate.
        y: Centre y-coordinate.
        size: Overall size of the fractal.

    Returns:
        List of (x1, y1, x2, y2) line segment tuples.
    """

    lines = []

    def draw(o, cx, cy, s):
        if o == 0:
            return
        hs = s / 2
        lines.append((cx - hs, cy, cx + hs, cy))
        lines.append((cx - hs, cy - hs, cx - hs, cy + hs))
        lines.append((cx + hs, cy - hs, cx + hs, cy + hs))
        draw(o - 1, cx - hs, cy - hs, s / 2)
        draw(o - 1, cx - hs, cy + hs, s / 2)
        draw(o - 1, cx + hs, cy - hs, s / 2)
        draw(o - 1, cx + hs, cy + hs, s / 2)

    draw(order, x, y, size)
    return lines


def hexaflake(order: int = 5, size: int = 729) -> np.ndarray:
    """Hexaflake.

    Args:
        order: Recursion depth of the fractal.
        size: Side length of the square output image.

    Returns:
        2D boolean array with the hexaflake pattern.
    """

    grid = np.ones((size, size), dtype=bool)

    def draw_hex(o, cx, cy, r):
        if o == 0:
            return
        dr = r // 3
        # Center
        draw_hex(o - 1, cx, cy, dr)
        # 6 around
        for i in range(6):
            a = np.pi / 3 * i
            nx = int(cx + 2 * dr * np.cos(a))
            ny = int(cy + 2 * dr * np.sin(a))
            draw_hex(o - 1, nx, ny, dr)
        # Remove center-area (not a true hex but an approximation)
        grid[cx - dr : cx + dr, cy - dr : cy + dr] = False

    draw_hex(order, size // 2, size // 2, size // 2)
    return grid


def pentaflake(order: int = 4, size: int = 512) -> np.ndarray:
    """Rasterize the standard six-copy pentaflake.

    Each regular pentagon is replaced by a central pentagon and five
    surrounding pentagons. Their common scale ratio is ``1 / (1 + phi)``,
    where ``phi`` is the golden ratio.

    Args:
        order: Number of recursive replacement stages.
        size: Side length of the square boolean output image.

    Returns:
        A ``(size, size)`` boolean mask containing the filled pentaflake.
    """
    if order < 0:
        raise ValueError("order must be non-negative")
    if size < 1:
        raise ValueError("size must be positive")

    grid = np.zeros((size, size), dtype=bool)
    phi = (1 + np.sqrt(5)) / 2
    scale = 1 / (1 + phi)

    def fill_polygon(cx: float, cy: float, radius: float) -> None:
        angles = np.pi / 2 + np.arange(5) * (2 * np.pi / 5)
        vertices = np.column_stack((cx + radius * np.cos(angles), cy + radius * np.sin(angles)))

        col_start = max(0, int(np.floor((vertices[:, 0].min() + 1) * size / 2)))
        col_stop = min(size, int(np.ceil((vertices[:, 0].max() + 1) * size / 2)))
        row_start = max(0, int(np.floor((1 - vertices[:, 1].max()) * size / 2)))
        row_stop = min(size, int(np.ceil((1 - vertices[:, 1].min()) * size / 2)))
        if col_start >= col_stop or row_start >= row_stop:
            return

        xs = -1 + (np.arange(col_start, col_stop) + 0.5) * (2 / size)
        ys = 1 - (np.arange(row_start, row_stop) + 0.5) * (2 / size)
        xx, yy = np.meshgrid(xs, ys)
        inside = np.zeros(xx.shape, dtype=bool)
        for index in range(5):
            x1, y1 = vertices[index]
            x2, y2 = vertices[(index + 1) % 5]
            if y1 != y2:
                crosses = (y1 > yy) != (y2 > yy)
                crossing_x = (x2 - x1) * (yy - y1) / (y2 - y1) + x1
                inside ^= crosses & (xx < crossing_x)
        grid[row_start:row_stop, col_start:col_stop] |= inside

    def draw(cx: float, cy: float, radius: float, level: int) -> None:
        if level == 0:
            fill_polygon(cx, cy, radius)
            return
        child_radius = radius * scale
        center_distance = phi * child_radius
        draw(cx, cy, child_radius, level - 1)
        for index in range(5):
            angle = np.pi / 2 + index * (2 * np.pi / 5)
            draw(
                cx + center_distance * np.cos(angle),
                cy + center_distance * np.sin(angle),
                child_radius,
                level - 1,
            )

    draw(0.0, 0.0, 1.0, order)
    return grid


def moebius_reflect(z: complex, a: complex, b: complex) -> complex:
    """Mobius reflection.

    Args:
        z: Point to reflect.
        a: First parameter of the reflection circle.
        b: Second parameter of the reflection circle.

    Returns:
        Reflected complex point.
    """

    T = (a * z - np.conj(b)) / (b * z - np.conj(a))
    T_bar = np.conj(T)
    return (b * T_bar - np.conj(a)) / (a * T_bar - np.conj(b))


def hyperbolic_tiling(p: int = 7, q: int = 3, rings: int = 2) -> tuple[list, int]:
    """Hyperbolic tiling.

    Args:
        p: Number of sides per polygon.
        q: Number of polygons meeting at each vertex.
        rings: Number of concentric rings to generate.

    Returns:
        Tuple of (vertex list, p) where each vertex is a list of complex points.
    """

    cosh_rho = np.cos(np.pi / p) / np.sin(np.pi / q)
    rho = np.arccosh(cosh_rho)
    r = np.tanh(rho / 2)

    cents = [np.exp(2j * np.pi * k / p) * r for k in range(p)]
    poly = cents.copy()
    polys = [poly]

    seen = {tuple(np.round(p, 6) for p in poly)}

    for _ in range(rings):
        new_polys = []
        for poly in polys:
            for i in range(p):
                a, b = poly[i], poly[(i + 1) % p]
                reflected = tuple(moebius_reflect(v, a, b) for v in poly)
                key = tuple(np.round(v, 6) for v in reflected)
                if key not in seen:
                    seen.add(key)
                    new_polys.append(list(reflected))
        polys = new_polys

    # Rebuild from the first ring only
    cents = [np.exp(2j * np.pi * k / p) * r for k in range(p)]
    poly = cents.copy()
    all_verts = [poly]
    seen = {tuple(np.round(v, 6) for v in poly)}

    polys = [poly]
    for _ in range(rings):
        new_polys = []
        for poly in polys:
            for i in range(p):
                a, b = poly[i], poly[(i + 1) % p]
                reflected = [moebius_reflect(v, a, b) for v in poly]
                key = tuple(np.round(v, 6) for v in reflected)
                if key not in seen:
                    seen.add(key)
                    new_polys.append(reflected)
        polys = new_polys
        all_verts.extend(polys)

    return all_verts, p


def penrose_tiling(order: int = 4) -> np.ndarray:
    """Penrose tiling.

    Args:
        order: Size order controlling the extent of the tiling.

    Returns:
        (N, 2) numpy array of intersection vertices.
    """

    angles = np.pi * np.array([0, 2, 4, 1, 3]) / 5
    dirs = np.array([[np.cos(a), np.sin(a)] for a in angles])

    lines = []
    for k in range(5):
        for n in range(-order * 3, order * 3):
            offset = n + 0.5 * k / 5
            d = dirs[k]
            p = d * offset
            lines.append((d[0], d[1], p[0], p[1]))

    verts = set()
    eps = 1e-6
    for i in range(5):
        for j in range(i + 1, 5):
            d1 = dirs[i]
            d2 = dirs[j]
            det = d1[0] * d2[1] - d1[1] * d2[0]
            if abs(det) < eps:
                continue
            for ni in range(-order * 2, order * 2):
                for nj in range(-order * 2, order * 2):
                    o1 = ni + 0.5 * i / 5
                    o2 = nj + 0.5 * j / 5
                    x = (d2[1] * o1 - d1[1] * o2) / det
                    y = (-d2[0] * o1 + d1[0] * o2) / det
                    if np.hypot(x, y) < order * 1.5:
                        verts.add((round(x, 8), round(y, 8)))

    verts = np.array(list(verts))
    return verts


def sierpinski_carpet(order: int = 5) -> np.ndarray:
    """Sierpinski carpet.

    Args:
        order: Recursion depth (final size is 3**order).

    Returns:
        2D boolean array with the carpet pattern.
    """

    size = 3**order
    carpet = np.ones((size, size), dtype=bool)

    def carve(o, l):
        if l == 0:
            return
        step = 3 ** (l - 1)
        ox, oy = o
        carpet[ox + step : ox + 2 * step, oy + step : oy + 2 * step] = False
        for i in range(3):
            for j in range(3):
                if i != 1 or j != 1:
                    carve((ox + i * step, oy + j * step), l - 1)

    carve((0, 0), order)
    return carpet


def t_square(order: int = 7, x: float = 0, y: float = 0, size: float = 1) -> list:
    """T-square fractal.

    Args:
        order: Recursion depth of the fractal.
        x: Centre x-coordinate.
        y: Centre y-coordinate.
        size: Overall size of the fractal.

    Returns:
        List of (cx, cy, side_length) square tuples.
    """

    squares = []

    def draw(o, cx, cy, s):
        if o == 0:
            return
        squares.append((cx - s / 2, cy - s / 2, s))
        draw(o - 1, cx - s / 2, cy - s / 2, s / 2)
        draw(o - 1, cx + s / 2, cy - s / 2, s / 2)
        draw(o - 1, cx - s / 2, cy + s / 2, s / 2)
        draw(o - 1, cx + s / 2, cy + s / 2, s / 2)

    draw(order, x, y, size)
    return squares


def vicsek(order: int = 5) -> np.ndarray:
    """Vicsek fractal.

    Args:
        order: Recursion depth (final size is 3**order).

    Returns:
        2D boolean array with the Vicsek pattern.
    """

    size = 3**order
    grid = np.zeros((size, size), dtype=bool)
    center = size // 2
    grid[center, center] = True

    def fill(o, l):
        if l == 0:
            return
        step = 3 ** (l - 1)
        ox, oy = o
        cx, cy = ox + step, oy + step
        grid[cx - step : cx + step + 1, cy] = True
        grid[cx, cy - step : cy + step + 1] = True
        for dx, dy in [(-step, -step), (-step, step), (step, -step), (step, step)]:
            fill((ox + dx + step, oy + dy + step), l - 1)

    fill((0, 0), order)
    return grid
