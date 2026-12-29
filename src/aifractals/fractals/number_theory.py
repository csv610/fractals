"""Number Theory."""

from __future__ import annotations

import numpy as np


def calkin_wilf_tree(order: int = 6) -> list:
    """Generate the Calkin-Wilf tree fractal.

    Args:
        order: Recursion depth of the tree (default 6).

    Returns:
        List of line segment tuples, each containing a pair of (x, y) coordinates.
    """

    lines = []

    def draw(o, n, d, x, y, w):
        if o == 0:
            return
        lines.append(((x, y), (x - w / 2, y - 1)))
        lines.append(((x, y), (x + w / 2, y - 1)))
        draw(o - 1, n, n + d, x - w / 2, y - 1, w / 2)
        draw(o - 1, n + d, d, x + w / 2, y - 1, w / 2)

    draw(order, 1, 1, 0, 0, 1)
    return lines


def cantor_set(iterations: int = 8, x: float = 0, y: float = 0, length: float = 1, height: float = 0.1) -> list:
    """Generate the Cantor set fractal.

    Args:
        iterations: Number of subdivision iterations (default 8).
        x: Starting x-coordinate of the initial interval (default 0).
        y: Starting y-coordinate of the initial interval (default 0).
        length: Length of the initial interval (default 1).
        height: Vertical spacing between interval rows (default 0.1).

    Returns:
        List of (x, y, length) tuples representing each remaining interval.
    """

    intervals = [(x, y, length)]
    for _ in range(iterations):
        new_intervals = []
        for ix, iy, ilen in intervals:
            new_intervals.append((ix, iy - height * 2, ilen / 3))
            new_intervals.append((ix + 2 * ilen / 3, iy - height * 2, ilen / 3))
        intervals = new_intervals
    return intervals


def generalized_cantor_set(
    iterations: int = 8,
    keep_ratio: float = 0.25,
    x: float = 0,
    y: float = 0,
    length: float = 1,
    height: float = 0.1,
) -> list:
    """Generate a symmetric generalized middle-interval Cantor set.

    ``keep_ratio`` is the fraction of each interval retained at both ends.
    The standard middle-thirds Cantor set is obtained with ``keep_ratio=1/3``.

    Args:
        iterations: Number of removal stages.
        keep_ratio: Fraction retained on each side, strictly between 0 and 1/2.
        x: Starting x-coordinate.
        y: Starting y-coordinate.
        length: Length of the initial interval.
        height: Vertical spacing between displayed stages.

    Returns:
        List of ``(x, y, length)`` tuples for the remaining intervals.
    """
    if iterations < 0:
        raise ValueError("iterations must be non-negative")
    if not 0 < keep_ratio < 0.5:
        raise ValueError("keep_ratio must be between 0 and 0.5")

    intervals = [(x, y, length)]
    for _ in range(iterations):
        next_intervals = []
        for ix, iy, interval_length in intervals:
            child_length = interval_length * keep_ratio
            next_intervals.append((ix, iy - 2 * height, child_length))
            next_intervals.append((ix + interval_length - child_length, iy - 2 * height, child_length))
        intervals = next_intervals
    return intervals


def smith_volterra_cantor(
    iterations: int = 8,
    x: float = 0,
    y: float = 0,
    length: float = 1,
    height: float = 0.1,
) -> list:
    """Generate a finite-stage Smith–Volterra–Cantor (fat Cantor) set.

    At stage ``k`` the middle open interval of length ``length / 4**k`` is
    removed from every remaining interval. The limiting set has measure
    ``length / 2``.

    Args:
        iterations: Number of removal stages.
        x: Starting x-coordinate.
        y: Starting y-coordinate.
        length: Length of the initial interval.
        height: Vertical spacing between displayed stages.

    Returns:
        List of ``(x, y, length)`` tuples for the remaining intervals.
    """
    if iterations < 0:
        raise ValueError("iterations must be non-negative")
    if length <= 0:
        raise ValueError("length must be positive")

    intervals = [(x, y, length)]
    for stage in range(1, iterations + 1):
        gap = length / (4**stage)
        next_intervals = []
        for ix, iy, interval_length in intervals:
            child_length = (interval_length - gap) / 2
            next_intervals.append((ix, iy - 2 * height, child_length))
            next_intervals.append((ix + interval_length - child_length, iy - 2 * height, child_length))
        intervals = next_intervals
    return intervals


def cantor_dust(order: int = 5) -> np.ndarray:
    """Return a raster approximation of the Cartesian product Cantor dust.

    Both coordinates use the middle-thirds Cantor construction, so a pixel
    survives exactly when neither coordinate has a base-3 digit equal to 1.

    Args:
        order: Number of middle-third removal stages; output side is ``3**order``.

    Returns:
        A ``(3**order, 3**order)`` boolean mask of the Cantor dust.
    """
    if order < 0:
        raise ValueError("order must be non-negative")

    side = 3**order
    indices = np.arange(side)
    keep = np.ones(side, dtype=bool)
    for power in range(order):
        keep &= (indices // (3**power)) % 3 != 1
    return keep[:, None] & keep[None, :]


def cantor_square(order: int = 5) -> np.ndarray:
    """Return the square-grid representation of the Cantor dust.

    ``Cantor square`` is commonly used for the same Cartesian product
    construction as Cantor dust.

    Args:
        order: Number of middle-third removal stages; output side is ``3**order``.

    Returns:
        A ``(3**order, 3**order)`` boolean mask.
    """
    return cantor_dust(order)


def cantor_function(iterations: int = 12, resolution: int = 10000) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Cantor function (devil's staircase).

    Args:
        iterations: Number of iterations for the ternary expansion (default 12).
        resolution: Number of sample points in the output array (default 10000).

    Returns:
        Tuple of (x, y) numpy arrays representing the Cantor function.
    """

    x = np.linspace(0, 1, resolution)
    y = np.zeros_like(x)

    for i, v in enumerate(x):
        t = v
        for _ in range(iterations):
            if t < 1 / 3:
                t = 3 * t
            elif t > 2 / 3:
                t = 3 * (t - 2 / 3)
                y[i] += 0.5 ** (_ + 1)
            else:
                y[i] += 0.5 ** (_ + 1)
                break

    return x, y


def euclids_orchard(limit: int = 50) -> tuple[np.ndarray, np.ndarray]:
    """Generate Euclid's orchard fractal.

    Args:
        limit: Maximum integer coordinate value (default 50).

    Returns:
        Tuple of (xs, ys) numpy arrays containing the coordinates of visible lattice points.
    """

    xs, ys = [], []
    for a in range(1, limit + 1):
        for b in range(1, limit + 1):
            if np.gcd(a, b) == 1:
                m = max(a, b)
                for k in range(1, m + 1):
                    if a % k == 0 and b % k == 0 and k > 1:
                        break
                else:
                    xs.append(a)
                    ys.append(b)
    return np.array(xs), np.array(ys)


def farey_sunburst(n: int = 80) -> list:
    """Generate the Farey sunburst fractal.

    Args:
        n: Maximum denominator for Farey fractions (default 80).

    Returns:
        List of (theta, r, color_val) tuples representing rays in polar coordinates.
    """

    lines = []
    for q in range(1, n + 1):
        for p in range(0, q + 1):
            theta = np.pi * p / q
            r = 1.0
            color_val = q / n
            lines.append((theta, r, color_val))
    return lines


def fibonacci_word_fractal(iterations: int = 15, segment_length: float = 5) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Fibonacci word fractal.

    Args:
        iterations: Number of Fibonacci word iterations (default 15).
        segment_length: Length of each forward segment (default 5).

    Returns:
        Tuple of (xs, ys) numpy arrays representing the fractal curve.
    """

    s = "0"
    t = "01"
    for _ in range(iterations):
        s, t = t, t + s
    word = s

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    direction = 0
    turn = 90

    for c in word:
        if c == "0":
            x += segment_length * np.cos(np.radians(direction))
            y += segment_length * np.sin(np.radians(direction))
            xs.append(x)
            ys.append(y)
        elif c == "1":
            direction = (direction + turn) % 360
            turn = -turn

    return np.array(xs), np.array(ys)


def farey_sequence(n: int) -> list:
    """Generate the Farey sequence of order n.

    Args:
        n: Order of the Farey sequence.

    Returns:
        List of (numerator, denominator) tuples sorted in ascending order.
    """

    farey = [(0, 1)]
    a, b, c, d = 0, 1, 1, n
    while c <= n:
        k = (n + b) // d
        a, b, c, d = c, d, k * c - a, k * d - b
        farey.append((a, b))
    return farey


def ford_circles(n: int = 100, x_min: float = 0, x_max: float = 1) -> list:
    """Generate Ford circles.

    Args:
        n: Maximum denominator for the underlying Farey sequence (default 100).
        x_min: Minimum x-coordinate for included circles (default 0).
        x_max: Maximum x-coordinate for included circles (default 1).

    Returns:
        List of (x, r, r) tuples where x is the center x-coordinate and r is the radius.
    """

    farey = farey_sequence(n)
    circles = []
    for p, q in farey:
        if q > 0:
            x = p / q
            r = 1 / (2 * q * q)
            if x_min <= x <= x_max:
                circles.append((x, r, r))
    return circles


def gaussian_prime_spiral(limit: int = 200) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Gaussian prime spiral.

    Args:
        limit: Maximum absolute value for Gaussian integer coordinates (default 200).

    Returns:
        Tuple of (xs, ys) numpy arrays of Gaussian prime coordinates.
    """

    def is_gaussian_prime(a, b):
        if a == 0 and b == 0:
            return False
        if a == 0 or b == 0:
            p = abs(a) or abs(b)
            if p < 2:
                return False
            if p % 4 != 3:
                return False
            i = 3
            while i * i <= p:
                if p % i == 0:
                    return False
                i += 2
            return True
        norm = a * a + b * b
        if norm < 2:
            return False
        i = 2
        while i * i <= norm:
            if norm % i == 0:
                return False
            i += 1
        return True

    xs, ys = [], []
    for a in range(-limit, limit + 1):
        for b in range(-limit, limit + 1):
            if is_gaussian_prime(a, b):
                xs.append(a)
                ys.append(b)

    return np.array(xs), np.array(ys)


def minkowski_question(x: np.ndarray, iterations: int = 20) -> np.ndarray:
    """Compute Minkowski's question mark function.

    Args:
        x: Input numpy array of values in [0, 1].
        iterations: Number of binary expansion iterations (default 20).

    Returns:
        Numpy array with the question mark function applied element-wise.
    """

    result = np.zeros_like(x)
    for i, val in np.ndenumerate(x):
        if val < 0 or val > 1:
            result[i] = val
            continue
        p = int(val * (2**iterations))
        p = min(p, 2**iterations)
        a, b, c, d = 0, 1, 1, 0
        for k in range(iterations - 1, -1, -1):
            bit = (p >> k) & 1
            if bit == 1:
                a, b = a + c, b + d
            else:
                c, d = a + c, b + d
        if b + d > 0:
            result[i] = (a + c) / (b + d)
        else:
            result[i] = val
    return result


def rauzy_fractal(iterations: int = 12) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Rauzy fractal.

    Args:
        iterations: Number of substitution iterations (default 12).

    Returns:
        Tuple of (xs, ys) numpy arrays representing the fractal curve.
    """

    a, b, c = "0", "01", "0102"
    for _ in range(iterations):
        a, b, c = b, c, c + b + a
    word = c

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    direction = 0
    step = 3.0

    for ch in word:
        if ch == "0":
            x += step * np.cos(np.radians(direction))
            y += step * np.sin(np.radians(direction))
            xs.append(x)
            ys.append(y)
        elif ch == "1":
            direction = (direction + 120) % 360
        elif ch == "2":
            direction = (direction - 120) % 360

    return np.array(xs), np.array(ys)


def stern_brocot_tree(order: int = 7) -> list:
    """Generate the Stern-Brocot tree fractal.

    Args:
        order: Depth of the tree (default 7).

    Returns:
        List of line segment tuples, each containing a pair of (x, y) coordinates.
    """

    def mediant(a, b, c, d):
        return a + c, b + d

    lines = []

    def draw(l, r, x, y, width, depth):
        if depth >= order:
            return
        a, b = l
        c, d = r
        m_n, m_d = mediant(a, b, c, d)
        nx = a / b + (c / d - a / b) * 0.5
        ny = y - 1
        lines.append(((x, y), (nx, ny)))
        draw(l, (m_n, m_d), a / b, y - 1, width / 2, depth + 1)
        draw((m_n, m_d), r, m_n / m_d, y - 1, width / 2, depth + 1)

    draw((0, 1), (1, 1), 0.5, 0, 1, 0)
    return lines


def thue_morse_fractal(n_terms: int = 100000, step: float = 3) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Thue-Morse fractal.

    Args:
        n_terms: Number of Thue-Morse sequence terms to generate (default 100000).
        step: Step length for each forward movement (default 3).

    Returns:
        Tuple of (xs, ys) numpy arrays representing the fractal curve.
    """

    seq = []
    for i in range(n_terms):
        seq.append(bin(i).count("1") % 2)

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    direction = 0
    for b in seq:
        if b == 0:
            x += step * np.cos(np.radians(direction))
            y += step * np.sin(np.radians(direction))
            xs.append(x)
            ys.append(y)
        else:
            direction = (direction + 90) % 360

    return np.array(xs), np.array(ys)


def ulam_spiral(n: int = 200000) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Ulam spiral.

    Args:
        n: Maximum integer to check for primality (default 200000).

    Returns:
        Tuple of (xs, ys) numpy arrays of prime number coordinates.
    """

    def is_prime(x):
        if x < 2:
            return False
        if x == 2:
            return True
        if x % 2 == 0:
            return False
        i = 3
        while i * i <= x:
            if x % i == 0:
                return False
            i += 2
        return True

    x, y = 0, 0
    dx, dy = 1, 0
    xs, ys = [], []
    step = 1
    step_count = 0
    turn_count = 0

    for num in range(1, n + 1):
        if is_prime(num):
            xs.append(x)
            ys.append(y)
        x += dx
        y += dy
        step_count += 1
        if step_count == step:
            step_count = 0
            turn_count += 1
            dx, dy = -dy, dx
            if turn_count % 2 == 0:
                step += 1

    return np.array(xs), np.array(ys)
