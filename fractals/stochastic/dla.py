import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def dla(n_particles=5000, size=401):
    grid = np.zeros((size, size), dtype=bool)
    cx = cy = size // 2
    grid[cx, cy] = True
    max_radius = 3

    for _ in range(n_particles):
        angle = np.random.random() * 2 * np.pi
        r = max_radius + 5
        x = int(cx + r * np.cos(angle))
        y = int(cy + r * np.sin(angle))
        x = np.clip(x, 1, size - 2)
        y = np.clip(y, 1, size - 2)

        while True:
            x += np.random.choice([-1, 0, 1])
            y += np.random.choice([-1, 0, 1])
            x = np.clip(x, 1, size - 2)
            y = np.clip(y, 1, size - 2)

            if (grid[x - 1, y] or grid[x + 1, y] or grid[x, y - 1] or grid[x, y + 1] or
                grid[x - 1, y - 1] or grid[x - 1, y + 1] or grid[x + 1, y - 1] or grid[x + 1, y + 1]):
                grid[x, y] = True
                d = np.hypot(x - cx, y - cy)
                if d > max_radius:
                    max_radius = d
                break

            d = np.hypot(x - cx, y - cy)
            if d > max_radius + 10:
                break

    return grid

grid = dla(3000, 401)

plt.figure(figsize=(10, 10))
plt.imshow(grid, cmap='binary', interpolation='none')
plt.title('Diffusion-Limited Aggregation')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/dla.png", dpi=200)
print("Saved dla.png")
