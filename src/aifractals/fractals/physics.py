"""Physics."""

from __future__ import annotations

import numpy as np


def forest_fire(
    size: int = 200,
    p_lightning: float = 0.0001,
    p_growth: float = 0.01,
    n_steps: int = 500,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Forest fire cellular automaton.

    Args:
        size: Side length of the square grid.
        p_lightning: Probability of a tree igniting without a neighbour.
        p_growth: Probability of an empty cell growing a tree.
        n_steps: Number of simulation steps.

    Returns:
        2D integer array (0 = empty, 1 = tree) after the final step.
    """
    rng = np.random.default_rng() if rng is None else rng

    grid = np.zeros((size, size), dtype=int)

    for step in range(n_steps):
        new = grid.copy()
        for i in range(size):
            for j in range(size):
                if grid[i, j] == 1:
                    for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < size and 0 <= nj < size and grid[ni, nj] == 1:
                            new[i, j] = 0
                            break
                    else:
                        if rng.random() < p_lightning:
                            new[i, j] = 0
                elif grid[i, j] == 0:
                    if rng.random() < p_growth:
                        new[i, j] = 1
        grid = new

    return grid


def gray_scott(
    size: int = 200, Du: float = 0.16, Dv: float = 0.08, F: float = 0.035, k: float = 0.065, n_steps: int = 10000
) -> np.ndarray:
    """Gray-Scott reaction-diffusion.

    Args:
        size: Side length of the square grid.
        Du: Diffusion coefficient of U.
        Dv: Diffusion coefficient of V.
        F: Feed rate.
        k: Kill rate.
        n_steps: Number of integration steps.

    Returns:
        2D numpy array of the V concentration field.
    """

    u = np.ones((size, size), dtype=np.float64)
    v = np.zeros((size, size), dtype=np.float64)
    cx, cy = size // 2, size // 2
    u[cx - 10 : cx + 10, cy - 10 : cy + 10] = 0.5
    v[cx - 10 : cx + 10, cy - 10 : cy + 10] = 0.25

    for step in range(n_steps):
        lapl_u = np.roll(u, 1, 0) + np.roll(u, -1, 0) + np.roll(u, 1, 1) + np.roll(u, -1, 1) - 4 * u
        lapl_v = np.roll(v, 1, 0) + np.roll(v, -1, 0) + np.roll(v, 1, 1) + np.roll(v, -1, 1) - 4 * v
        uvv = u * v * v
        u += Du * lapl_u - uvv + F * (1 - u)
        v += Dv * lapl_v + uvv - (F + k) * v

    return v


def ising_metropolis(
    size: int = 100, n_steps: int = 50000, T: float = 2.27, rng: np.random.Generator | None = None
) -> np.ndarray:
    """Ising model (Metropolis).

    Args:
        size: Side length of the square grid.
        n_steps: Number of Monte Carlo steps.
        T: Temperature (units of J/k_B).

    Returns:
        2D integer array of spins (+1 or -1).
    """
    rng = np.random.default_rng() if rng is None else rng

    J = 1.0
    kb = 1.0
    beta = 1.0 / (kb * T)
    spins = rng.choice([-1, 1], (size, size))

    for _ in range(n_steps):
        i = rng.integers(0, size)
        j = rng.integers(0, size)
        s = spins[i, j]
        ni = spins[(i + 1) % size, j] + spins[(i - 1) % size, j]
        nj = spins[i, (j + 1) % size] + spins[i, (j - 1) % size]
        dE = 2 * J * s * (ni + nj)
        if dE < 0 or rng.random() < np.exp(-dE * beta):
            spins[i, j] = -s

    return spins


def percolation(size: int = 400, p: float = 0.5927, rng: np.random.Generator | None = None) -> np.ndarray:
    """Percolation (union-find).

    Args:
        size: Side length of the square grid.
        p: Site occupation probability.

    Returns:
        2D integer array of cluster labels (0 = empty).
    """
    rng = np.random.default_rng() if rng is None else rng

    grid = rng.random((size, size)) < p
    labels = np.zeros((size, size), dtype=int)
    label = 1

    def flood_fill(i, j, l):
        stack = [(i, j)]
        while stack:
            x, y = stack.pop()
            if 0 <= x < size and 0 <= y < size and grid[x, y] and labels[x, y] == 0:
                labels[x, y] = l
                stack.extend([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)])

    for i in range(size):
        for j in range(size):
            if grid[i, j] and labels[i, j] == 0:
                flood_fill(i, j, label)
                label += 1

    return labels


def sandpile(size: int = 100, n_grains: int = 10000, rng: np.random.Generator | None = None) -> np.ndarray:
    """Abelian sandpile model.

    Args:
        size: Side length of the square grid.
        n_grains: Number of grains to drop.

    Returns:
        2D integer array of grain counts after stabilisation.
    """
    rng = np.random.default_rng() if rng is None else rng

    grid = np.zeros((size, size), dtype=int)
    for _ in range(n_grains):
        i = rng.integers(0, size)
        j = rng.integers(0, size)
        grid[i, j] += 1

    stable = False
    while not stable:
        stable = True
        for i in range(size):
            for j in range(size):
                if grid[i, j] >= 4:
                    stable = False
                    grid[i, j] -= 4
                    if i > 0:
                        grid[i - 1, j] += 1
                    if i < size - 1:
                        grid[i + 1, j] += 1
                    if j > 0:
                        grid[i, j - 1] += 1
                    if j < size - 1:
                        grid[i, j + 1] += 1
    return grid
