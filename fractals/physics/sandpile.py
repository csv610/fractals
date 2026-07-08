import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def sandpile(size=100, n_grains=10000):
    grid = np.zeros((size, size), dtype=int)
    for _ in range(n_grains):
        i = np.random.randint(0, size)
        j = np.random.randint(0, size)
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

grid = sandpile(100, 5000)

plt.figure(figsize=(10, 10))
plt.imshow(grid, cmap='viridis', interpolation='none')
plt.title('Abelian Sandpile Model (5000 grains)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/sandpile.png", dpi=200)
print("Saved sandpile.png")
