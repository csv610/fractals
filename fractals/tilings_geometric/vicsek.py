import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def vicsek(order=5):
    size = 3 ** order
    grid = np.zeros((size, size), dtype=bool)
    center = size // 2
    grid[center, center] = True

    def fill(o, l):
        if l == 0:
            return
        step = 3 ** (l - 1)
        ox, oy = o
        cx, cy = ox + step, oy + step
        grid[cx - step : cx + step + 1, cy] = True
        grid[cx, cy - step : cy + step + 1] = True
        for dx, dy in [(-step, -step), (-step, step), (step, -step), (step, step)]:
            fill((ox + dx + step, oy + dy + step), l - 1)

    fill((0, 0), order)
    return grid

grid = vicsek(5)

plt.figure(figsize=(10, 10))
plt.imshow(grid, cmap='gray', interpolation='none')
plt.title('Vicsek Fractal (Box Fractal, order 5)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/vicsek.png", dpi=200)
print("Saved vicsek.png")
