"""Ifs."""

from __future__ import annotations

import numpy as np

from aifractals.fractals.lsystems import gosper_curve, levy_c_curve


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


def black_spleenwort_fern(
    n: int = 100000, rng: np.random.Generator | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """Return the Barnsley IFS rendering of a black spleenwort fern."""
    return barnsley_fern(n=n, rng=rng)


def general_affine_ifs_attractor(
    maps: np.ndarray,
    n_points: int = 100000,
    probabilities: np.ndarray | None = None,
    burn_in: int = 20,
    rng: np.random.Generator | None = None,
    initial: tuple[float, float] = (0.0, 0.0),
) -> tuple[np.ndarray, np.ndarray]:
    """Sample a planar affine IFS specified by ``(count, 2, 3)`` maps.

    Each map stores ``[[a, b, tx], [c, d, ty]]`` and applies
    ``(x, y) -> (a*x + b*y + tx, c*x + d*y + ty)``. The caller supplies
    contractions to obtain the usual Hutchinson IFS attractor.
    """
    transforms = np.asarray(maps, dtype=np.float64)
    if transforms.ndim != 3 or transforms.shape[1:] != (2, 3) or transforms.shape[0] == 0:
        raise ValueError("maps must have shape (n_maps, 2, 3) with at least one map")
    if not np.all(np.isfinite(transforms)):
        raise ValueError("maps must contain only finite values")
    if n_points < 0 or burn_in < 0:
        raise ValueError("n_points and burn_in must be non-negative")
    if probabilities is None:
        weights = np.full(transforms.shape[0], 1 / transforms.shape[0])
    else:
        weights = np.asarray(probabilities, dtype=np.float64)
        if weights.shape != (transforms.shape[0],) or np.any(weights < 0) or not np.all(np.isfinite(weights)):
            raise ValueError("probabilities must be finite, non-negative, and match the map count")
        if weights.sum() <= 0:
            raise ValueError("probabilities must have positive sum")
        weights = weights / weights.sum()

    rng = np.random.default_rng() if rng is None else rng
    point = np.asarray(initial, dtype=np.float64)
    if point.shape != (2,) or not np.all(np.isfinite(point)):
        raise ValueError("initial must contain two finite coordinates")
    choices = rng.choice(transforms.shape[0], size=n_points + burn_in, p=weights)
    points = np.empty((n_points, 2), dtype=np.float64)
    for index, choice in enumerate(choices):
        matrix = transforms[choice]
        point = matrix[:, :2] @ point + matrix[:, 2]
        if index >= burn_in:
            points[index - burn_in] = point
    return points[:, 0], points[:, 1]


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


def gosper_island(order: int = 3, resolution: int = 401) -> np.ndarray:
    """Rasterize six joined Gosper flowsnake arcs as a filled Gosper island."""
    if order < 0 or resolution < 2:
        raise ValueError("order must be non-negative and resolution at least 2")
    curve_x, curve_y = gosper_curve(order)
    curve = np.column_stack((curve_x, curve_y))
    start, end = curve[0], curve[-1]
    source = end - start
    denom = float(source @ source)
    if denom == 0:
        return np.zeros((resolution, resolution), dtype=bool)
    vertices = []
    for side in range(6):
        angle = side * np.pi / 3
        target_start = np.array([np.cos(angle), np.sin(angle)])
        target_end = np.array([np.cos(angle + np.pi / 3), np.sin(angle + np.pi / 3)])
        target = target_end - target_start
        scale = np.linalg.norm(target) / np.linalg.norm(source)
        source_length, target_length = np.linalg.norm(source), np.linalg.norm(target)
        cosine = float(source @ target) / (source_length * target_length)
        sine = float(source[0] * target[1] - source[1] * target[0]) / (source_length * target_length)
        matrix = scale * np.array([[cosine, -sine], [sine, cosine]])
        mapped = (curve - start) @ matrix.T + target_start
        vertices.extend(mapped[:-1])
    polygon = np.asarray(vertices)
    axis = np.linspace(-1.05, 1.05, resolution)
    xx, yy = np.meshgrid(axis, axis)
    inside = np.zeros_like(xx, dtype=bool)
    x0, y0 = polygon[-1]
    for x1, y1 in polygon:
        crossing = (y1 > yy) != (y0 > yy)
        x_cross = (x0 - x1) * (yy - y1) / (y0 - y1 + np.finfo(float).eps) + x1
        inside ^= crossing & (xx < x_cross)
        x0, y0 = x1, y1
    return inside


def fractal_rep_tile(
    maps: np.ndarray | None = None, n_points: int = 150000, burn_in: int = 30,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Sample a four-copy triangular rep-tile or a custom affine rep-tile."""
    if maps is None:
        maps = np.array(
            [
                [[0.5, 0, 0], [0, 0.5, 0]],
                [[0.5, 0, 0.5], [0, 0.5, 0]],
                [[0.5, 0, 0.25], [0, 0.5, np.sqrt(3) / 4]],
                [[-0.5, 0, 0.75], [0, -0.5, np.sqrt(3) / 4]],
            ]
        )
    return general_affine_ifs_attractor(maps, n_points=n_points, burn_in=burn_in, rng=rng)


def fractal_substitution_tile(
    substitution: dict[str, tuple[str, ...]], seed: str = "A", iterations: int = 5, tile_size: int = 1
) -> np.ndarray:
    """Expand a finite tile substitution system into a categorical raster.

    Each symbol maps to a square tuple of strings. A source tile of symbol ``s``
    is replaced by the matching block ``substitution[s]`` at every iteration.
    """
    if iterations < 0 or tile_size < 1 or len(seed) != 1 or seed not in substitution:
        raise ValueError("invalid substitution, seed, iteration count, or tile size")
    block_size = len(substitution[seed])
    if block_size == 0 or any(len(row) != block_size for row in substitution[seed]):
        raise ValueError("each substitution must be a non-empty square tuple of strings")
    for block in substitution.values():
        if len(block) != block_size or any(len(row) != block_size for row in block):
            raise ValueError("all tile substitutions must share one square block size")
        if any(symbol not in substitution for row in block for symbol in row):
            raise ValueError("every symbol used by a substitution must have a replacement")
    if any(len(symbol) != 1 for symbol in substitution):
        raise ValueError("substitution symbols must be single characters")
    raster = np.array([[seed]], dtype="U1")
    for _ in range(iterations):
        block_size = len(substitution[seed])
        expanded = np.empty((raster.shape[0] * block_size, raster.shape[1] * block_size), dtype="U1")
        for row in range(raster.shape[0]):
            for col in range(raster.shape[1]):
                expanded[row * block_size : (row + 1) * block_size,
                         col * block_size : (col + 1) * block_size] = np.array(
                    [list(symbol_row) for symbol_row in substitution[str(raster[row, col])]]
                )
        raster = expanded
    return np.repeat(np.repeat(raster, tile_size, axis=0), tile_size, axis=1)


def levy_tapestry(order: int = 5, rows: int = 3, columns: int = 3) -> tuple[np.ndarray, np.ndarray]:
    """Arrange alternating scaled Levy C curves in a square tapestry layout."""
    if order < 0 or rows < 1 or columns < 1:
        raise ValueError("order must be non-negative and rows/columns positive")
    base_x, base_y = levy_c_curve(order)
    base_x = (base_x - np.min(base_x)) / max(np.ptp(base_x), np.finfo(float).eps)
    base_y = (base_y - np.min(base_y)) / max(np.ptp(base_y), np.finfo(float).eps)
    x_parts, y_parts = [], []
    for row in range(rows):
        for column in range(columns):
            x = np.asarray(base_x)
            y = np.asarray(base_y)
            if (row + column) % 2:
                x = x[::-1]
                y = 1 - y[::-1]
            x_parts.append((x + column) / columns)
            y_parts.append((y + row) / rows)
            x_parts.append(np.array([np.nan]))
            y_parts.append(np.array([np.nan]))
    return np.concatenate(x_parts), np.concatenate(y_parts)


def schottky_group(
    n: int = 200000, rng: np.random.Generator | None = None, radius: float = 0.28
) -> tuple[np.ndarray, np.ndarray]:
    """Sample a classical Schottky-type limit set from paired circle inversions."""
    if n < 0 or not 0 < radius < 0.5:
        raise ValueError("n must be non-negative and radius in (0, 0.5)")
    rng = np.random.default_rng() if rng is None else rng
    centers = np.array([[-1.0, 0.0], [1.0, 0.0], [0.0, -1.0], [0.0, 1.0]])
    inverse = np.array([1, 0, 3, 2])
    x, y = 0.13, 0.07
    last = -1
    xs = np.empty(n)
    ys = np.empty(n)
    for index in range(n):
        choices = np.arange(4)
        if last >= 0:
            choices = choices[choices != inverse[last]]
        generator = int(rng.choice(choices))
        cx, cy = centers[generator]
        target_x, target_y = centers[inverse[generator]]
        dx, dy = x - cx, y - cy
        distance2 = max(dx * dx + dy * dy, 1e-14)
        x, y = target_x + radius**2 * dx / distance2, target_y + radius**2 * dy / distance2
        xs[index], ys[index] = x, y
        last = generator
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


def binary_fractal_tree(
    order: int = 10,
    x: float = 0,
    y: float = 0,
    angle: float = 90,
    length: float = 1,
    spread: float = 30,
    ratio: float = 0.7,
) -> list:
    """Generate a binary branching tree; a named wrapper for ``fractal_tree``."""
    return fractal_tree(order, x, y, angle, length, spread, ratio)


def ternary_fractal_tree(
    order: int = 8,
    x: float = 0,
    y: float = 0,
    angle: float = 90,
    length: float = 1,
    spread: float = 30,
    ratio: float = 0.62,
) -> list:
    """Generate a deterministic tree with three children at each branch."""
    lines = []

    def branch(depth: int, start_x: float, start_y: float, heading: float, size: float) -> None:
        if depth <= 0 or size < 0.001:
            return
        end_x = start_x + size * np.cos(np.radians(heading))
        end_y = start_y + size * np.sin(np.radians(heading))
        lines.append(((start_x, start_y), (end_x, end_y)))
        for offset in (-spread, 0, spread):
            branch(depth - 1, end_x, end_y, heading + offset, size * ratio)

    branch(order, x, y, angle, length)
    return lines


def cactus_fractal(
    order: int = 5,
    x: float = 0,
    y: float = 0,
    height: float = 1,
    spread: float = 55,
    ratio: float = 0.55,
) -> list:
    """Generate a stylized recursive cactus from a trunk and paired arms.

    This is a geometric cactus drawing construction, not a canonical unique
    cactus fractal. Each level adds a central stem and two upward-curving arms.
    """
    lines = []

    def stem(start_x: float, start_y: float, heading: float, size: float, depth: int) -> None:
        if depth <= 0 or size < 0.001:
            return
        end_x = start_x + size * np.cos(np.radians(heading))
        end_y = start_y + size * np.sin(np.radians(heading))
        lines.append(((start_x, start_y), (end_x, end_y)))
        if depth > 1:
            joint_x = start_x + 0.62 * (end_x - start_x)
            joint_y = start_y + 0.62 * (end_y - start_y)
            stem(joint_x, joint_y, heading + spread, size * ratio, depth - 1)
            stem(joint_x, joint_y, heading - spread, size * ratio, depth - 1)
            stem(end_x, end_y, heading, size * ratio, depth - 1)

    stem(x, y, 90, height, order)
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
