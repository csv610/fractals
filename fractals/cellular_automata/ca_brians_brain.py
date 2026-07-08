import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def brians_brain(size=150, n_steps=200):
    grid = np.random.choice([0, 1, 2], (size, size), p=[0.85, 0.1, 0.05])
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

frames = brians_brain(150, 200)

fig, axes = plt.subplots(2, 3, figsize=(12, 8))
for ax, t in zip(axes.flat, [0, 30, 60, 100, 150, 199]):
    ax.imshow(frames[t], cmap='plasma', interpolation='none')
    ax.set_title(f'Step {t}')
    ax.axis('off')
plt.tight_layout()
plt.savefig("images/ca_brians_brain.png", dpi=200)
print("Saved ca_brians_brain.png")
