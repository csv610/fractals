import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def langtons_ant(n_steps=12000, size=200):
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

grid = langtons_ant(12000, 200)

plt.figure(figsize=(10, 10))
plt.imshow(grid, cmap='binary', interpolation='none')
plt.title("Langton's Ant (12000 steps)")
plt.axis('off')
plt.tight_layout()
plt.savefig("images/ca_langtons_ant.png", dpi=200)
print("Saved ca_langtons_ant.png")
