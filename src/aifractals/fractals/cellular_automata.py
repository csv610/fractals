"""Cellular Automata."""

from __future__ import annotations

import numpy as np


def brians_brain(size: int = 150, n_steps: int = 200, rng: np.random.Generator | None = None) -> list:
    """Brian's Brain.

    Args:
        size: Side length of the square grid.
        n_steps: Number of simulation steps.

    Returns:
        List of 2D numpy arrays representing each frame.
    """
    rng = np.random.default_rng() if rng is None else rng

    grid = rng.choice([0, 1, 2], (size, size), p=[0.85, 0.1, 0.05])
    frames = [grid.copy()]

    for _ in range(n_steps):
        new = np.zeros_like(grid)
        for i in range(size):
            for j in range(size):
                if grid[i, j] == 1:
                    new[i, j] = 2
                elif grid[i, j] == 2:
                    new[i, j] = 0
                elif grid[i, j] == 0:
                    count = 0
                    for di in (-1, 0, 1):
                        for dj in (-1, 0, 1):
                            if di == 0 and dj == 0:
                                continue
                            ni, nj = (i + di) % size, (j + dj) % size
                            if grid[ni, nj] == 1:
                                count += 1
                    if 0 < count <= 2:
                        new[i, j] = 1
        grid = new
        frames.append(grid.copy())

    return frames


def langtons_ant(n_steps: int = 12000, size: int = 200) -> np.ndarray:
    """Langton's ant.

    Args:
        n_steps: Number of simulation steps.
        size: Side length of the square grid.

    Returns:
        2D boolean array where True marks visited cells.
    """

    grid = np.zeros((size, size), dtype=bool)
    x = y = size // 2
    dx, dy = 0, 1

    for _ in range(n_steps):
        if grid[x, y]:
            dx, dy = -dy, dx
        else:
            dx, dy = dy, -dx
        grid[x, y] = not grid[x, y]
        x = (x + dx) % size
        y = (y + dy) % size

    return grid


def ca_rule(n_rows: int = 300, n_cols: int = 600, rule: int = 30) -> np.ndarray:
    """Cellular automaton rule N.

    Args:
        n_rows: Number of rows in the output grid.
        n_cols: Number of columns in the output grid.
        rule: Elementary CA rule number from 0 through 255.

    Returns:
        2D numpy array of the cellular automaton evolution.
    """

    if n_rows < 1 or n_cols < 1 or not 0 <= rule <= 255:
        raise ValueError("grid dimensions must be positive and rule must be in [0, 255]")
    grid = np.zeros((n_rows, n_cols), dtype=np.uint8)
    grid[0, n_cols // 2] = 1

    for i in range(1, n_rows):
        left = np.roll(grid[i - 1], 1)
        center = grid[i - 1]
        right = np.roll(grid[i - 1], -1)
        neighborhood = (left << 2) | (center << 1) | right
        grid[i] = (rule >> neighborhood) & 1

    return grid


def pascal_triangle_mod(rows: int = 256, modulus: int = 2) -> np.ndarray:
    """Return Pascal's triangle modulo a prime (modulo 2 is Rule 90)."""
    if rows < 1 or modulus < 2:
        raise ValueError("rows must be positive and modulus at least 2")
    for candidate in range(2, int(np.sqrt(modulus)) + 1):
        if modulus % candidate == 0:
            raise ValueError("modulus must be prime")
    triangle = np.zeros((rows, rows), dtype=np.uint64)
    triangle[0, 0] = 1
    for row in range(1, rows):
        triangle[row, 0] = triangle[row, row] = 1
        triangle[row, 1:row] = (triangle[row - 1, : row - 1] + triangle[row - 1, 1:row]) % modulus
    return triangle


def ulam_warburton(generations: int = 7) -> np.ndarray:
    """Generate the Ulam–Warburton automaton with the one-neighbor birth rule."""
    if generations < 0:
        raise ValueError("generations must be non-negative")
    size = 2 * generations + 1
    active = {(generations, generations)}
    for _ in range(generations):
        neighbor_counts: dict[tuple[int, int], int] = {}
        for row, col in active:
            for point in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                neighbor_counts[point] = neighbor_counts.get(point, 0) + 1
        active |= {point for point, count in neighbor_counts.items() if count == 1}
    grid = np.zeros((size, size), dtype=bool)
    for row, col in active:
        if 0 <= row < size and 0 <= col < size:
            grid[row, col] = True
    return grid


def fredkin_replicator(steps: int = 7) -> np.ndarray:
    """Evolve a single seed under the Fredkin XOR-neighborhood replicator rule."""
    if steps < 0:
        raise ValueError("steps must be non-negative")
    size = 2 * steps + 1
    state = np.zeros((size, size), dtype=np.uint8)
    state[steps, steps] = 1
    for _ in range(steps):
        state = np.roll(state, 1, 0) ^ np.roll(state, -1, 0) ^ np.roll(state, 1, 1) ^ np.roll(state, -1, 1)
    return state.astype(bool)


def additive_ca_2d(
    rows: int = 256, cols: int = 256, steps: int = 128,
    neighborhood: tuple[tuple[int, int], ...] = ((-1, 0), (1, 0), (0, -1), (0, 1)),
) -> np.ndarray:
    """Return the union of cells visited by a 2D additive CA over GF(2)."""
    if rows < 1 or cols < 1 or steps < 0 or not neighborhood:
        raise ValueError("positive grid dimensions, non-negative steps, and a non-empty neighborhood required")
    state = np.zeros((rows, cols), dtype=np.uint8)
    state[rows // 2, cols // 2] = 1
    history = np.zeros((steps + 1, rows, cols), dtype=np.uint8)
    history[0] = state
    for time in range(1, steps + 1):
        following = np.zeros_like(state)
        for row_offset, col_offset in neighborhood:
            following ^= np.roll(np.roll(state, row_offset, axis=0), col_offset, axis=1)
        state = following
        history[time] = state
    return np.any(history, axis=0)


def recursive_substitution_automaton(
    iterations: int = 6,
    live_block: tuple[str, ...] = ("010", "111", "010"),
) -> np.ndarray:
    """Expand a live cell into a fixed binary block and a dead cell into zeros."""
    if iterations < 0 or not live_block or any(len(row) != len(live_block) for row in live_block):
        raise ValueError("iterations must be non-negative and live_block must be square")
    if any(value not in "01" for row in live_block for value in row):
        raise ValueError("live_block must contain only '0' and '1'")
    block = np.array([[int(value) for value in row] for row in live_block], dtype=np.uint8)
    state = np.ones((1, 1), dtype=np.uint8)
    for _ in range(iterations):
        size = state.shape[0] * block.shape[0]
        expanded = np.zeros((size, size), dtype=np.uint8)
        for row, col in zip(*np.nonzero(state)):
            expanded[row * block.shape[0] : (row + 1) * block.shape[0],
                     col * block.shape[0] : (col + 1) * block.shape[0]] = block
        state = expanded
    return state.astype(bool)


def cyclic_ca(
    size: int = 200, n_states: int = 6, threshold: int = 3, n_frames: int = 200, rng: np.random.Generator | None = None
) -> list:
    """Cyclic cellular automaton.

    Args:
        size: Side length of the square grid.
        n_states: Number of discrete states.
        threshold: Number of neighbours in the target state required to flip.
        n_frames: Number of frames to generate.

    Returns:
        List of 2D numpy arrays representing each frame.
    """
    rng = np.random.default_rng() if rng is None else rng

    grid = rng.integers(0, n_states, (size, size))
    frames = [grid.copy()]

    for _ in range(n_frames):
        new = grid.copy()
        for i in range(size):
            for j in range(size):
                state = grid[i, j]
                target = (state + 1) % n_states
                ni, nj = i - 1, j - 1
                pi, pj = (i + 1) % size, (j + 1) % size
                neighbors = [
                    grid[ni, j],
                    grid[pi, j],
                    grid[i, nj],
                    grid[i, pj],
                    grid[ni, nj],
                    grid[ni, pj],
                    grid[pi, nj],
                    grid[pi, pj],
                ]
                if neighbors.count(target) >= threshold:
                    new[i, j] = target
        grid = new
        frames.append(grid.copy())

    return frames


def gosper_glider_gun() -> np.ndarray:
    """Gosper glider gun.

    Returns:
        2D numpy array with the Gosper glider gun pattern.
    """

    gun = np.zeros((50, 60), dtype=int)
    cells = [
        (5, 1),
        (5, 2),
        (6, 1),
        (6, 2),
        (3, 13),
        (3, 14),
        (4, 12),
        (4, 16),
        (5, 11),
        (5, 17),
        (6, 11),
        (6, 15),
        (6, 17),
        (6, 18),
        (7, 11),
        (7, 17),
        (8, 12),
        (8, 16),
        (9, 13),
        (9, 14),
        (1, 25),
        (2, 23),
        (2, 25),
        (3, 21),
        (3, 22),
        (4, 21),
        (4, 22),
        (5, 21),
        (5, 22),
        (6, 23),
        (6, 25),
        (7, 25),
        (3, 35),
        (3, 36),
        (4, 35),
        (4, 36),
        (1, 45),
        (2, 45),
        (1, 46),
        (2, 46),
        (3, 45),
        (3, 46),
    ]
    for r, c in cells:
        gun[r, c] = 1
    return gun


def life_step(grid: np.ndarray) -> np.ndarray:
    """Game of Life step.

    Args:
        grid: 2D binary numpy array of the current state.

    Returns:
        2D binary numpy array after one Game of Life generation.
    """

    n = np.zeros(grid.shape, dtype=int)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            n += np.roll(np.roll(grid, di, 0), dj, 1)
    new = np.zeros_like(grid)
    new[(grid == 1) & (n >= 2) & (n <= 3)] = 1
    new[(grid == 0) & (n == 3)] = 1
    return new
