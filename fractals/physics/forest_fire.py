import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def forest_fire(size=200, p_lightning=0.0001, p_growth=0.01, n_steps=500):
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
                        if np.random.random() < p_lightning:
                            new[i, j] = 0
                elif grid[i, j] == 1:
                    if np.random.random() < 0.1:
                        new[i, j] = 0
                elif grid[i, j] == 0:
                    if np.random.random() < p_growth:
                        new[i, j] = 1
        grid = new

    return grid

grid = forest_fire(200, 0.0001, 0.01, 500)

plt.figure(figsize=(10, 10))
plt.imshow(grid, cmap='binary', interpolation='none')
plt.title('Forest Fire Model')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/forest_fire.png", dpi=200)
print("Saved forest_fire.png")
