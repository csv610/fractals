import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def plasma(size=257, roughness=0.7):
    grid = np.zeros((size, size))
    grid[0, 0] = np.random.random()
    grid[0, -1] = np.random.random()
    grid[-1, 0] = np.random.random()
    grid[-1, -1] = np.random.random()

    step = size - 1
    scale = roughness
    while step > 1:
        half = step // 2

        for i in range(0, size - 1, step):
            for j in range(0, size - 1, step):
                avg = (grid[i, j] + grid[i, j + step] + grid[i + step, j] + grid[i + step, j + step]) / 4
                grid[i + half, j + half] = avg + np.random.uniform(-1, 1) * scale

        for i in range(0, size, half):
            for j in range((i + half) % step, size, step):
                n = 0
                s = 0
                for dx, dy in [(-half, 0), (half, 0), (0, -half), (0, half)]:
                    ni, nj = i + dx, j + dy
                    if 0 <= ni < size and 0 <= nj < size:
                        s += grid[ni, nj]
                        n += 1
                grid[i, j] = s / n + np.random.uniform(-1, 1) * scale

        step //= 2
        scale *= roughness

    return (grid - grid.min()) / (grid.max() - grid.min())

grid = plasma(257, 0.7)

plt.figure(figsize=(10, 10))
plt.imshow(grid, cmap='terrain')
plt.title('Fractal Terrain (Diamond-Square, roughness=0.7)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/plasma.png", dpi=200)
print("Saved plasma.png")
