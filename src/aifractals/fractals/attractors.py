"""Attractors."""

from __future__ import annotations

import numpy as np


def aizawa(
    a: float = 0.95,
    b: float = 0.7,
    c: float = 0.6,
    d: float = 3.5,
    e: float = 0.25,
    f: float = 0.1,
    dt: float = 0.01,
    n: int = 30000,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Aizawa attractor.

    Args:
        a: Parameter controlling the linear decay of the z dynamics.
        b: Parameter controlling the coupling of z into the x and y dynamics.
        c: Constant offset in the z dynamics.
        d: Parameter scaling the linear coupling between x and y.
        e: Parameter modulating the influence of z on the quadratic coupling term.
        f: Strength of the x-cubic term in the z dynamics.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = (z - b) * x - d * y
        dy = d * x + (z - b) * y
        dz = c + a * z - z**3 / 3 - (x**2 + y**2) * (1 + e * z) + f * z * x**3
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def arnold_cat(n: int = 50000, rng: np.random.Generator | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Arnold's cat map.

    Args:
        n: Number of points to generate.

    Returns:
        Tuple of two arrays (x, y) containing the transformed coordinates.
    """
    rng = np.random.default_rng() if rng is None else rng

    xs = rng.random(n)
    ys = rng.random(n)
    for _ in range(50):
        xs, ys = (xs + ys) % 1, (xs + 2 * ys) % 1
    return xs, ys


def bakers_map(n: int = 50000) -> tuple[np.ndarray, np.ndarray]:
    """Baker's map.

    Args:
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.5, 0.5
    xs, ys = [x], [y]
    for _ in range(n):
        if x < 0.5:
            x, y = 2 * x, y / 2
        else:
            x, y = 2 * x - 1, (y + 1) / 2
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def chen(
    a: float = 35, b: float = 3, c: float = 28, dt: float = 0.005, n: int = 30000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Chen attractor.

    Args:
        a: Parameter controlling the timescale separation between x and y.
        b: Parameter controlling the decay of z.
        c: Parameter controlling the strength of the y feedback.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = a * (y - x)
        dy = (c - a) * x - x * z + c * y
        dz = x * y - b * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def chua(
    alpha: float = 15, beta: float = 28, m0: float = -1.143, m1: float = -0.714, dt: float = 0.005, n: int = 30000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Chua attractor.

    Args:
        alpha: Parameter controlling the timescale of the x dynamics.
        beta: Parameter controlling the coupling strength of y into z.
        m0: Inner slope of the piecewise-linear nonlinearity.
        m1: Outer slope of the piecewise-linear nonlinearity.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    def pwl(x):
        return m1 * x + 0.5 * (m0 - m1) * (np.abs(x + 1) - np.abs(x - 1))

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = alpha * (y - pwl(x))
        dy = x - y + z
        dz = -beta * y
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def dadras(
    a: float = 3, b: float = 2.7, c: float = 1.7, d: float = 2, e: float = 9, dt: float = 0.005, n: int = 30000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Dadras attractor.

    Args:
        a: Coefficient for the linear x feedback in the x dynamics.
        b: Coefficient for the y--z coupling term in the x dynamics.
        c: Coefficient for the y feedback in the y dynamics.
        d: Coefficient for the x--y coupling term in the z dynamics.
        e: Coefficient for the linear z decay.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = y - a * x + b * y * z
        dy = c * y - x * z + z
        dz = d * x * y - e * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def dejong(
    a: float = -2, b: float = -2, c: float = -1.2, d: float = 2, n: int = 200000
) -> tuple[np.ndarray, np.ndarray]:
    """De Jong attractor.

    Args:
        a: First coefficient in the sinusoidal coupling.
        b: Second coefficient in the sinusoidal coupling.
        c: Third coefficient in the sinusoidal coupling.
        d: Fourth coefficient in the sinusoidal coupling.
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = np.sin(a * y) - np.cos(b * x), np.sin(c * x) - np.cos(d * y)
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def flame(
    n: int = 300000,
    width: int = 800,
    height: int = 800,
    x_min: float = -2,
    x_max: float = 2,
    y_min: float = -2,
    y_max: float = 2,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Flame fractal (IFS).

    Args:
        n: Number of iterations.
        width: Width of the output histogram in pixels.
        height: Height of the output histogram in pixels.
        x_min: Minimum x-coordinate of the rendering window.
        x_max: Maximum x-coordinate of the rendering window.
        y_min: Minimum y-coordinate of the rendering window.
        y_max: Maximum y-coordinate of the rendering window.

    Returns:
        A 2D array of shape (height, width) containing the log-scaled point density histogram.
    """
    rng = np.random.default_rng() if rng is None else rng

    def var_linear(x, y):
        return x, y

    def var_sinusoidal(x, y):
        return np.sin(x), np.sin(y)

    def var_spherical(x, y):
        r2 = x * x + y * y
        if r2 < 1e-10:
            return 0.0, 0.0
        return x / r2, y / r2

    def var_swirl(x, y):
        r2 = x * x + y * y
        c, s = np.cos(r2), np.sin(r2)
        return x * c - y * s, x * s + y * c

    def var_petal(x, y):
        r = np.sqrt(x * x + y * y)
        return np.cos(y) * np.sin(x + r), np.sin(x) * np.cos(y + r)

    transforms = [
        (0.5, 0, 0, 0, 0.5, 0),
        (0.5, 0, 0.8, 0, 0.5, 0),
        (0.5, 0, -0.8, 0, 0.5, 0),
        (0.5, 0, 0, 0, 0.5, 0.8),
    ]
    variations = [var_linear, var_swirl, var_sinusoidal, var_petal]

    hist = np.zeros((height, width), dtype=np.float64)
    x, y = 0.0, 0.0

    for _ in range(n):
        a, b, c, d, e, f = transforms[rng.integers(4)]
        x, y = a * x + b * y + c, d * x + e * y + f
        x, y = variations[rng.integers(4)](x, y)
        if x_min <= x <= x_max and y_min <= y <= y_max:
            ix = int((x - x_min) / (x_max - x_min) * width)
            iy = int((y - y_min) / (y_max - y_min) * height)
            if 0 <= ix < width and 0 <= iy < height:
                hist[iy, ix] += 1

    hist = np.log1p(hist)
    return hist


def halvorsen(a: float = 1.89, dt: float = 0.01, n: int = 30000) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Halvorsen attractor.

    Args:
        a: Parameter controlling the linear decay rate.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = -a * x - 4 * y - 4 * z - y * y
        dy = -a * y - 4 * z - 4 * x - z * z
        dz = -a * z - 4 * x - 4 * y - x * x
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def henon(a: float = 1.4, b: float = 0.3, n: int = 50000) -> tuple[np.ndarray, np.ndarray]:
    """Henon map.

    Args:
        a: Parameter controlling the folding strength of the map.
        b: Parameter controlling the dissipation (contraction) of the map.
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = 1 - a * x * x + y, b * x
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def hopalong(a: float = 5, b: float = 3, c: float = 0.5, n: int = 200000) -> tuple[np.ndarray, np.ndarray]:
    """Hopalong attractor.

    Args:
        a: Parameter controlling the step size and pattern morphology.
        b: Parameter scaling the square-root term in the x update.
        c: Offset subtracted inside the square-root term.
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = y - np.sign(x) * np.sqrt(np.abs(b * x - c)), a - x
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def lorenz(
    sigma: float = 10, rho: float = 28, beta: float = 8 / 3, dt: float = 0.01, n_steps: int = 10000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Lorenz attractor.

    Args:
        sigma: Prandtl number, controlling the rate of momentum diffusion.
        rho: Rayleigh number, controlling the strength of convective driving.
        beta: Aspect ratio parameter of the convective rolls.
        dt: Time step for numerical integration.
        n_steps: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 1.0, 1.0, 1.0
    xs, ys, zs = [x], [y], [z]

    for _ in range(n_steps):
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)

    return np.array(xs), np.array(ys), np.array(zs)


def double_pendulum(
    L1: float = 1,
    L2: float = 1,
    m1: float = 1,
    m2: float = 1,
    g: float = 9.81,
    th1_0: float = np.radians(120),
    th2_0: float = np.radians(0),
    dt: float = 0.01,
    n: int = 30000,
) -> tuple[np.ndarray, np.ndarray]:
    """Double pendulum.

    Args:
        L1: Length of the first pendulum arm.
        L2: Length of the second pendulum arm.
        m1: Mass at the end of the first arm.
        m2: Mass at the end of the second arm.
        g: Gravitational acceleration.
        th1_0: Initial angle of the first arm (radians).
        th2_0: Initial angle of the second arm (radians).
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of two arrays (x, y) containing the Cartesian coordinates of the second mass over time.
    """

    th1, th2 = th1_0, th2_0
    w1, w2 = 0.0, 0.0
    xs, ys = [], []

    for _ in range(n):
        c = np.cos(th1 - th2)
        s = np.sin(th1 - th2)
        den = 2 * m1 + m2 - m2 * np.cos(2 * th1 - 2 * th2)

        a1 = (
            -g * (2 * m1 + m2) * np.sin(th1)
            - m2 * g * np.sin(th1 - 2 * th2)
            - 2 * s * m2 * (w2 * w2 * L2 + w1 * w1 * L1 * c)
        ) / (L1 * den)

        a2 = (2 * s * (w1 * w1 * L1 * (m1 + m2) + g * (m1 + m2) * np.cos(th1) + w2 * w2 * L2 * m2 * c)) / (L2 * den)

        w1 += a1 * dt
        w2 += a2 * dt
        th1 += w1 * dt
        th2 += w2 * dt

        x = L1 * np.sin(th1) + L2 * np.sin(th2)
        y = -L1 * np.cos(th1) - L2 * np.cos(th2)
        xs.append(x)
        ys.append(y)

    return np.array(xs), np.array(ys)


def rossler(
    a: float = 0.2, b: float = 0.2, c: float = 5.7, dt: float = 0.01, n: int = 20000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Rossler attractor.

    Args:
        a: Parameter controlling the linear y feedback in the y dynamics.
        b: Constant offset injected into the z dynamics.
        c: Threshold parameter for the z dynamics.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 1.0, 1.0, 1.0
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = -y - z
        dy = x + a * y
        dz = b + z * (x - c)
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def sprott(a: float = 1, dt: float = 0.01, n: int = 30000) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sprott attractor.

    Args:
        a: Constant offset subtracted from the squared y term in the z dynamics.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = y
        dy = -x + y * z
        dz = a - y * y
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def sprott_family(
    system: str = "B", dt: float = 0.01, n: int = 30000, initial: tuple[float, float, float] = (0.1, 0.1, 0.1)
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate one of Sprott's 19 simple chaotic flows, cases A through S."""
    fields = {
        "A": lambda x, y, z: (y, -x + y * z, 1 - y**2),
        "B": lambda x, y, z: (y * z, x - y, 1 - x * y),
        "C": lambda x, y, z: (y * z, x - y, 1 - x**2),
        "D": lambda x, y, z: (-y, x + z, x * z + 3 * y**2),
        "E": lambda x, y, z: (y * z, x**2 - y, 1 - 4 * x),
        "F": lambda x, y, z: (y + z, -x + 0.5 * y, x**2 - z),
        "G": lambda x, y, z: (0.4 * x + z, x * z - y, -x + y),
        "H": lambda x, y, z: (-y + z**2, x + 0.5 * y, x - z),
        "I": lambda x, y, z: (-0.2 * y, x + z, x + y**2 - z),
        "J": lambda x, y, z: (2 * z, -2 * y + z, -x + y + y**2),
        "K": lambda x, y, z: (x * y - z, x - y, x + 0.3 * z),
        "L": lambda x, y, z: (y + 3.9 * z, 0.9 * x**2 - y, 1 - x),
        "M": lambda x, y, z: (-z, -x**2 - y, 1.7 + 1.7 * x + y),
        "N": lambda x, y, z: (-2 * y, x + z**2, 1 + y - 2 * z),
        "O": lambda x, y, z: (y, x - z, x + x * z + 2.7 * y),
        "P": lambda x, y, z: (2.7 * y + z, -x + y**2, x + y),
        "Q": lambda x, y, z: (-z, x - y, 3.1 * x + y**2 + 0.5 * z),
        "R": lambda x, y, z: (0.9 - y, 0.4 + z, x * y - z),
        "S": lambda x, y, z: (-x - 4 * y, x + z**2, 1 + x),
    }
    key = system.upper()
    if key not in fields:
        raise ValueError("system must be a letter from 'A' through 'S'")
    if dt <= 0 or n < 0 or len(initial) != 3:
        raise ValueError("dt must be positive, n non-negative, and initial must have three values")

    field = fields[key]
    state = np.asarray(initial, dtype=np.float64)
    trajectory = np.empty((n + 1, 3), dtype=np.float64)
    trajectory[0] = state
    for index in range(n):
        k1 = np.asarray(field(*state))
        k2 = np.asarray(field(*(state + dt * k1 / 2)))
        k3 = np.asarray(field(*(state + dt * k2 / 2)))
        k4 = np.asarray(field(*(state + dt * k3)))
        state = state + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        trajectory[index + 1] = state
    return trajectory[:, 0], trajectory[:, 1], trajectory[:, 2]


def rucklidge(
    kappa: float = 2.0,
    lam: float = 6.7,
    dt: float = 0.01,
    n: int = 30000,
    initial: tuple[float, float, float] = (1.0, 0.0, 4.5),
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate the Rucklidge system using a fourth-order Runge–Kutta step."""
    if dt <= 0 or n < 0 or len(initial) != 3:
        raise ValueError("dt must be positive, n non-negative, and initial must have three values")

    def field(x: float, y: float, z: float) -> tuple[float, float, float]:
        return -kappa * x + lam * y - y * z, x, -z + y**2

    state = np.asarray(initial, dtype=np.float64)
    trajectory = np.empty((n + 1, 3), dtype=np.float64)
    trajectory[0] = state
    for index in range(n):
        k1 = np.asarray(field(*state))
        k2 = np.asarray(field(*(state + dt * k1 / 2)))
        k3 = np.asarray(field(*(state + dt * k2 / 2)))
        k4 = np.asarray(field(*(state + dt * k3)))
        state = state + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        trajectory[index + 1] = state
    return trajectory[:, 0], trajectory[:, 1], trajectory[:, 2]


def smale_williams_solenoid(
    n: int = 50000,
    burn_in: int = 100,
    contraction: float = 0.25,
    tube_radius: float = 0.5,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sample a geometric Smale–Williams solenoid from its solid-torus map."""
    if n < 0 or burn_in < 0 or not 0 < contraction < 0.5 or not 0 < tube_radius <= 1 - contraction:
        raise ValueError("invalid sample counts or solenoid geometry")
    rng = np.random.default_rng() if rng is None else rng
    theta = float(rng.random())
    cross_section = 0.0j
    points = np.empty((n, 3), dtype=np.float64)
    for index in range(n + burn_in):
        cross_section = contraction * cross_section + tube_radius * np.exp(2j * np.pi * theta)
        theta = (2 * theta) % 1.0
        if index >= burn_in:
            angle = 2 * np.pi * theta
            points[index - burn_in] = (
                (1 + cross_section.real) * np.cos(angle),
                (1 + cross_section.real) * np.sin(angle),
                cross_section.imag,
            )
    return points[:, 0], points[:, 1], points[:, 2]


def zaslavskii_map(
    epsilon: float = 5.0,
    nu: float = 0.2,
    r: float = 2.0,
    n: int = 50000,
    x0: float = 0.1,
    y0: float = 0.1,
) -> tuple[np.ndarray, np.ndarray]:
    """Iterate the dissipative Zaslavskii map and return its 2D trajectory."""
    if r == 0 or n < 0:
        raise ValueError("r must be nonzero and n non-negative")
    mu = (1 - np.exp(-r)) / r
    x, y = float(x0), float(y0)
    xs = np.empty(n + 1, dtype=np.float64)
    ys = np.empty(n + 1, dtype=np.float64)
    xs[0], ys[0] = x, y
    decay = np.exp(-r)
    for index in range(n):
        forcing = np.cos(2 * np.pi * x)
        x, y = (x + nu * (1 + mu * y) + epsilon * nu * mu * forcing) % 1.0, decay * (y + epsilon * forcing)
        xs[index + 1], ys[index + 1] = x, y
    return xs, ys


def standard_map(K: float = 1.5, n: int = 100000) -> tuple[np.ndarray, np.ndarray]:
    """Standard map.

    Args:
        K: Kick strength parameter controlling the degree of chaos.
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (p, theta) containing the action--angle trajectory coordinates.
    """

    p, theta = 0.1, 0.1
    ps, thetas = [p], [theta]
    for _ in range(n):
        theta = (theta + p) % (2 * np.pi)
        p = (p + K * np.sin(theta)) % (2 * np.pi)
        ps.append(p)
        thetas.append(theta)
    return np.array(ps), np.array(thetas)


def thomas(b: float = 0.18, dt: float = 0.02, n: int = 30000) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Thomas attractor.

    Args:
        b: Damping coefficient controlling the exponential contraction rate.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = np.sin(y) - b * x
        dy = np.sin(z) - b * y
        dz = np.sin(x) - b * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def lu(
    a: float = 36, b: float = 3, c: float = 20, dt: float = 0.005, n: int = 30000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Lue attractor.

    Bridges the Lorenz and Chen systems --- when a=c the system reduces to Lorenz,
    when c-a=a the system reduces to Chen.

    Args:
        a: Parameter controlling the timescale of x dynamics.
        b: Parameter controlling the decay of z.
        c: Parameter controlling the y feedback.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = a * (y - x)
        dy = -x * z + c * y
        dz = x * y - b * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def rabinovich_fabrikant(
    a: float = 1.1, b: float = 0.803, dt: float = 0.01, n: int = 30000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Rabinovich-Fabrikant attractor.

    A chaotic system originally used to model the interaction of waves in
    a plasma.

    Args:
        a: Parameter controlling the linear damping strength.
        b: Parameter controlling the nonlinear coupling in the z dynamics.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = -1.0, 0.0, 0.5
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = y * (z - 1 + x**2) + a * x
        dy = x * (3 * z + 1 - x**2) + a * y
        dz = -2 * z * (b + x * y)
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def newton_leipnik(
    a: float = 0.4, b: float = 0.175, dt: float = 0.01, n: int = 30000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Newton-Leipnik attractor.

    Notable for having two coexisting strange attractors --- the system is
    invariant under rotation by pi about the z-axis.

    Args:
        a: Parameter controlling the linear decay of x and damping of y.
        b: Parameter controlling the growth of z.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = -a * x + y + 10 * y * z
        dy = -x - 0.4 * y + 5 * x * z
        dz = b * z - 5 * x * y
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def burke_shaw(
    s: float = 10, r: float = 4.272, dt: float = 0.005, n: int = 30000
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Burke-Shaw attractor.

    Derived from the Lorenz system by a coordinate transformation. Exhibits
    a characteristic folded-band strange attractor.

    Args:
        s: Parameter controlling the linear damping of x.
        r: Constant offset injected into the z dynamics.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of three arrays (x, y, z) containing the trajectory coordinates.
    """

    x, y, z = 1.0, 1.0, 1.0
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = -s * (x + y)
        dy = -x * z - y
        dz = x * y + r
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)


def lozi(a: float = 1.7, b: float = 0.5, n: int = 50000) -> tuple[np.ndarray, np.ndarray]:
    """Lozi map.

    A piecewise-linear variant of the Henon map, replacing the quadratic term
    with an absolute value. Exhibits a strange attractor with a simpler
    analytical structure than Henon.

    Args:
        a: Parameter controlling the folding strength.
        b: Parameter controlling the dissipation (contraction).
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = 1 - a * abs(x) + y, b * x
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def ikeda(u: float = 0.9, n: int = 50000) -> tuple[np.ndarray, np.ndarray]:
    """Ikeda map.

    A model of the phase dynamics of a laser in an optical cavity (ring
    resonator). The map displays a rich variety of periodic and chaotic
    attractors.

    Args:
        u: Dissipation parameter controlling the contraction rate.
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        t = 0.4 - 6 / (1 + x**2 + y**2)
        c, s = np.cos(t), np.sin(t)
        x, y = 1 + u * (x * c - y * s), u * (x * s + y * c)
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def tinkerbell(
    a: float = 0.9, b: float = -0.6013, c: float = 2.0, d: float = 0.5, n: int = 50000
) -> tuple[np.ndarray, np.ndarray]:
    """Tinkerbell map.

    A 2D quadratic map producing a striking strange attractor with folded
    ribbon and loop structures.

    Args:
        a: Coefficient of the linear x term.
        b: Coefficient of the linear y term in the x update.
        c: Coefficient of the linear x term in the y update.
        d: Coefficient of the linear y term.
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.1, 0.1
    xs, ys = [x], [y]
    for _ in range(n):
        xn = x * x - y * y + a * x + b * y
        yn = 2 * x * y + c * x + d * y
        x, y = xn, yn
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def gingerbreadman(n: int = 50000) -> tuple[np.ndarray, np.ndarray]:
    """Gingerbreadman map.

    A piecewise-linear 2D map with a striking hexagonal chaotic region in
    phase space. All trajectories within the chaotic region are dense on
    the attractor.

    Args:
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.5, 0.5
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = 1 - y + abs(x), x
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def circle_map(omega: float = 0.5, K: float = 1.0, n: int = 50000) -> tuple[np.ndarray, np.ndarray]:
    """Circle map.

    A model of coupled oscillators exhibiting frequency locking and the
    transition to chaos via the quasiperiodic route.

    Args:
        omega: The natural frequency ratio (bare winding number).
        K: Coupling strength controlling the nonlinearity.
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (theta_n, theta_{n+1}) showing the return map.
    """

    theta = 0.0
    thetas = [theta]
    for _ in range(n):
        theta = (theta + omega + K * np.sin(theta)) % (2 * np.pi)
        thetas.append(theta)
    return np.array(thetas[:-1]), np.array(thetas[1:])


def kaplan_yorke(a: float = 0.2, n: int = 50000) -> tuple[np.ndarray, np.ndarray]:
    """Kaplan-Yorke map.

    One of the first maps rigorously proven to exhibit a strange attractor.
    Combines an expanding map on the circle with a contracting map in the
    orthogonal direction.

    Args:
        a: Parameter controlling the contraction in the y direction.
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x, y) containing the trajectory coordinates.
    """

    x, y = 0.5, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x_old = x
        x = (2 * x_old) % 1
        y = a * y + np.cos(2 * np.pi * x_old)
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def tent_map(
    mu: float = 2.0,
    n: int = 50000,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Tent map.

    A canonical 1D chaotic map with a uniform invariant density when mu=2.
    Topologically conjugate to the logistic map, but simpler to analyze.

    Args:
        mu: Slope parameter controlling the expansion rate (1 < mu <= 2).
        n: Number of iteration steps.

    Returns:
        Tuple of two arrays (x_n, x_{n+1}) showing the return map.
    """
    rng = np.random.default_rng() if rng is None else rng

    x = rng.random()
    xs = [x]
    for _ in range(n):
        x = mu * min(x, 1 - x)
        xs.append(x)
    return np.array(xs[:-1]), np.array(xs[1:])


def duffing(
    delta: float = 0.5,
    gamma: float = 8.0,
    omega: float = 1.0,
    dt: float = 0.01,
    n: int = 30000,
) -> tuple[np.ndarray, np.ndarray]:
    """Duffing oscillator.

    The canonical forced chaotic oscillator describing a damped, driven
    double-well system. Exhibits period-doubling route to chaos, chaotic
    transients, and crisis phenomena.

    Args:
        delta: Damping coefficient.
        gamma: Driving amplitude.
        omega: Driving frequency.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of two arrays (x, y) containing the phase portrait coordinates.
    """

    x, y = 0.1, 0.1
    xs, ys = [x], [y]
    t = 0.0
    for _ in range(n):
        dx = y
        dy = -delta * y + x - x**3 + gamma * np.cos(omega * t)
        x += dx * dt
        y += dy * dt
        t += dt
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)


def van_der_pol(
    mu: float = 0.8,
    F: float = 0.8,
    omega: float = 0.5,
    dt: float = 0.01,
    n: int = 30000,
) -> tuple[np.ndarray, np.ndarray]:
    """Van der Pol oscillator.

    A forced nonlinear oscillator with nonlinear damping. Originally
    developed to model vacuum tube circuits, it exhibits a rich variety
    of periodic, quasiperiodic, and chaotic dynamics.

    Args:
        mu: Nonlinear damping parameter.
        F: Driving amplitude.
        omega: Driving frequency.
        dt: Time step for numerical integration.
        n: Number of integration steps.

    Returns:
        Tuple of two arrays (x, y) containing the phase portrait coordinates.
    """

    x, y = 0.1, 0.1
    xs, ys = [x], [y]
    t = 0.0
    for _ in range(n):
        dx = y
        dy = mu * (1 - x * x) * y - x + F * np.cos(omega * t)
        x += dx * dt
        y += dy * dt
        t += dt
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)
