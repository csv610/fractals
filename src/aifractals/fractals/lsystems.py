"""Lsystems."""

from __future__ import annotations

import numpy as np


def cesaro_curve(order: int = 6, angle: float = 85) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Cesaro curve.

    Args:
        order: Recursion depth for the L-system expansion.
        angle: Turning angle in degrees for the "+" and "-" symbols.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["F"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "F":
                new.extend(["F", "-", "F", "+", "+", "F", "-", "F"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    a = 0
    for c in seq:
        if c == "F":
            x += np.cos(np.radians(a))
            y += np.sin(np.radians(a))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            a = (a + angle) % 360
        elif c == "-":
            a = (a - angle) % 360

    return np.array(xs), np.array(ys)


def dragon_curve(iterations: int = 12) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Dragon curve.

    Args:
        iterations: Number of L-system production rule iterations.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["X"]
    for _ in range(iterations):
        new_seq = []
        for c in seq:
            if c == "X":
                new_seq.extend(["X", "+", "Y", "F", "+"])
            elif c == "Y":
                new_seq.extend(["-", "F", "X", "-", "Y"])
            else:
                new_seq.append(c)
        seq = new_seq

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0

    for c in seq:
        if c == "F":
            x += np.cos(np.radians(angle))
            y += np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            angle = (angle + 90) % 360
        elif c == "-":
            angle = (angle - 90) % 360

    return np.array(xs), np.array(ys)


def gosper_curve(order: int = 4) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Gosper curve.

    Args:
        order: Recursion depth for the L-system expansion.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["A"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "A":
                new.extend(["A", "-", "B", "-", "-", "B", "+", "A", "+", "+", "A", "A", "+", "B", "-"])
            elif c == "B":
                new.extend(["+", "A", "-", "B", "B", "-", "-", "B", "-", "A", "+", "+", "A", "+", "B"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    for c in seq:
        if c in ("A", "B"):
            x += np.cos(np.radians(angle))
            y += np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            angle = (angle + 60) % 360
        elif c == "-":
            angle = (angle - 60) % 360

    return np.array(xs), np.array(ys)


def hilbert_curve(order: int = 5) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Hilbert curve.

    Args:
        order: Recursion depth for the L-system expansion.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["L"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "L":
                new.extend(["+", "R", "F", "-", "L", "F", "L", "-", "F", "R", "+"])
            elif c == "R":
                new.extend(["-", "L", "F", "+", "R", "F", "R", "+", "F", "L", "-"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    for c in seq:
        if c == "F":
            x += np.cos(np.radians(angle))
            y += np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            angle = (angle + 90) % 360
        elif c == "-":
            angle = (angle - 90) % 360

    return np.array(xs), np.array(ys)


def koch_snowflake(iterations: int = 5) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Koch snowflake.

    Args:
        iterations: Number of L-system production rule iterations.

    Returns:
        Arrays of x- and y-coordinates tracing the snowflake perimeter.
    """

    seq = ["F", "+", "+", "F", "+", "+", "F"]

    for _ in range(iterations):
        new_seq = []
        for c in seq:
            if c == "F":
                new_seq.extend(["F", "-", "F", "+", "+", "F", "-", "F"])
            else:
                new_seq.append(c)
        seq = new_seq

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    step = 1.0

    for c in seq:
        if c == "F":
            x += step * np.cos(np.radians(angle))
            y += step * np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            angle = (angle + 60) % 360
        elif c == "-":
            angle = (angle - 60) % 360

    return np.array(xs), np.array(ys)


def koch_antisnowflake(order: int = 5) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Koch antisnowflake.

    Args:
        order: Recursion depth for the L-system expansion.

    Returns:
        Arrays of x- and y-coordinates tracing the antisnowflake perimeter.
    """

    seq = ["F", "+", "+", "F", "+", "+", "F"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "F":
                new.extend(["F", "+", "F", "-", "-", "F", "+", "F"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    a = 0
    for c in seq:
        if c == "F":
            x += np.cos(np.radians(a))
            y += np.sin(np.radians(a))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            a = (a + 60) % 360
        elif c == "-":
            a = (a - 60) % 360

    return np.array(xs), np.array(ys)


def koch_curve(order: int = 6) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Koch curve.

    Args:
        order: Recursion depth for the L-system expansion.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["F"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "F":
                new.extend(["F", "-", "F", "+", "+", "F", "-", "F"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    for c in seq:
        if c == "F":
            x += np.cos(np.radians(angle))
            y += np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            angle = (angle + 60) % 360
        elif c == "-":
            angle = (angle - 60) % 360

    return np.array(xs), np.array(ys)


def levy_c_curve(iterations: int = 14) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Levy C curve.

    Args:
        iterations: Number of L-system production rule iterations.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["F"]
    for _ in range(iterations):
        new = []
        for c in seq:
            if c == "F":
                new.extend(["+", "F", "-", "-", "F", "+"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    for c in seq:
        if c == "F":
            x += np.cos(np.radians(angle))
            y += np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            angle = (angle + 45) % 360
        elif c == "-":
            angle = (angle - 45) % 360

    return np.array(xs), np.array(ys)


def minkowski(order: int = 5) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Minkowski sausage.

    Args:
        order: Recursion depth for the L-system expansion.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["F"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "F":
                new.extend(["F", "-", "F", "+", "F", "+", "F", "F", "-", "F", "-", "F", "+", "F"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    a = 0
    for c in seq:
        if c == "F":
            x += np.cos(np.radians(a))
            y += np.sin(np.radians(a))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            a = (a + 90) % 360
        elif c == "-":
            a = (a - 90) % 360

    return np.array(xs), np.array(ys)


def moore_curve(order: int = 5) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Moore curve.

    Args:
        order: Recursion depth for the L-system expansion.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["L", "F", "L", "+", "F", "+", "L", "F", "L"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "L":
                new.extend(["+", "R", "F", "-", "L", "F", "L", "-", "F", "R", "+"])
            elif c == "R":
                new.extend(["-", "L", "F", "+", "R", "F", "R", "+", "F", "L", "-"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    a = 0
    for c in seq:
        if c == "F":
            x += np.cos(np.radians(a))
            y += np.sin(np.radians(a))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            a = (a + 90) % 360
        elif c == "-":
            a = (a - 90) % 360

    return np.array(xs), np.array(ys)


def paperfolding_sequence(n: int = 15) -> list:
    """Generate the paperfolding sequence.

    Args:
        n: Number of iterations to expand the sequence.

    Returns:
        List of 0s and 1s representing the regular paperfolding sequence.
    """

    seq = [1]
    for _ in range(n):
        new = []
        for i, v in enumerate(seq):
            new.append(v)
            if i % 2 == 0:
                new.append(1)
            else:
                new.append(0)
        seq = new
    return seq


def paperfolding_curve(n: int = 15, step: float = 1) -> tuple[np.ndarray, np.ndarray]:
    """Generate the paperfolding curve.

    Args:
        n: Number of iterations for the underlying paperfolding sequence.
        step: Step length per segment of the curve.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = paperfolding_sequence(n)
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    direction = 0
    for b in seq:
        if b == 1:
            direction = (direction + 90) % 360
        else:
            direction = (direction - 90) % 360
        x += step * np.cos(np.radians(direction))
        y += step * np.sin(np.radians(direction))
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def peano_curve(order: int = 3, x: float = 0, y: float = 0, size: float = 1) -> np.ndarray:
    """Generate the Peano curve.

    Args:
        order: Recursion depth for the curve (produces a 3^order x 3^order grid).
        x: Starting x-coordinate.
        y: Starting y-coordinate.
        size: Side length of the curve's bounding square.

    Returns:
        Array of (x, y) points along the Peano curve.
    """

    points = []

    def peano(n, x, y, dx, dy, sign):
        if n == 0:
            points.append((x + dx / 2, y + dy / 2))
            return
        step = 3 ** (n - 1)
        peano(n - 1, x, y, dx, dy, sign)
        peano(n - 1, x + step * dx, y + step * dy, dx, dy, -sign)
        peano(n - 1, x + 2 * step * dx, y + 2 * step * dy, dx, dy, sign)

        peano(n - 1, x + 2 * step * dx, y + 2 * step * dy, sign * dy, -sign * dx, sign)
        peano(n - 1, x + step * dx, y + step * dy, sign * dy, -sign * dx, -sign)
        peano(n - 1, x, y, sign * dy, -sign * dx, sign)

        peano(n - 1, x, y, -dx, -dy, sign)
        peano(n - 1, x + step * dx, y + step * dy, -dx, -dy, -sign)
        peano(n - 1, x + 2 * step * dx, y + 2 * step * dy, -dx, -dy, sign)

    peano(order, x, y, size, 0, 1)
    return np.array(points)


def sierpinski_arrowhead(order: int = 7) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Sierpinski arrowhead curve.

    Args:
        order: Recursion depth for the L-system expansion.

    Returns:
        Arrays of x- and y-coordinates tracing the arrowhead.
    """

    seq = ["A"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "A":
                new.extend(["B", "-", "A", "-", "B"])
            elif c == "B":
                new.extend(["A", "+", "B", "+", "A"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    for c in seq:
        if c in ("A", "B"):
            step = 1.0
            x += step * np.cos(np.radians(angle))
            y += step * np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            angle = (angle + 60) % 360
        elif c == "-":
            angle = (angle - 60) % 360

    return np.array(xs), np.array(ys)


def terdragon(order: int = 8) -> tuple[np.ndarray, np.ndarray]:
    """Generate the Terdragon curve.

    Args:
        order: Recursion depth for the L-system expansion.

    Returns:
        Arrays of x- and y-coordinates tracing the curve.
    """

    seq = ["F"]
    for _ in range(order):
        new = []
        for c in seq:
            if c == "F":
                new.extend(["F", "+", "F", "-", "F"])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    a = 0
    for c in seq:
        if c == "F":
            x += np.cos(np.radians(a))
            y += np.sin(np.radians(a))
            xs.append(x)
            ys.append(y)
        elif c == "+":
            a = (a + 120) % 360
        elif c == "-":
            a = (a - 120) % 360

    return np.array(xs), np.array(ys)
