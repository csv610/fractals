import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def cyclic_ca(size=200, n_states=6, threshold=3, n_frames=200):
    grid = np.random.randint(0, n_states, (size, size))
    frames = [grid.copy()]

    for _ in range(n_frames):
        new = grid.copy()
        for i in range(size):
            for j in range(size):
                state = grid[i, j]
                target = (state + 1) % n_states
                ni, nj = i - 1, j - 1
                pi, pj = (i + 1) % size, (j + 1) % size
                neighbors = [grid[ni, j], grid[pi, j], grid[i, nj], grid[i, pj],
                             grid[ni, nj], grid[ni, pj], grid[pi, nj], grid[pi, pj]]
                if neighbors.count(target) >= threshold:
                    new[i, j] = target
        grid = new
        frames.append(grid.copy())

    return frames

frames = cyclic_ca(200, 6, 3, 200)

fig, axes = plt.subplots(2, 3, figsize=(12, 8))
for ax, t in zip(axes.flat, [0, 20, 50, 100, 150, 199]):
    ax.imshow(frames[t], cmap='tab10', interpolation='none')
    ax.set_title(f'Frame {t}')
    ax.axis('off')
plt.tight_layout()
plt.savefig("images/cyclic_ca.png", dpi=200)
print("Saved cyclic_ca.png")
