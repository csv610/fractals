import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def ca_rule(n_rows=300, n_cols=600, rule=30):
    grid = np.zeros((n_rows, n_cols), dtype=int)
    grid[0, n_cols // 2] = 1

    for i in range(1, n_rows):
        left = np.roll(grid[i - 1], 1)
        center = grid[i - 1]
        right = np.roll(grid[i - 1], -1)
        if rule == 30:
            grid[i] = left ^ (center | right)
        elif rule == 90:
            grid[i] = left ^ right
        elif rule == 110:
            grid[i] = (center & ~right) | (~left & center & ~right) | (~left & ~center & right)
        elif rule == 150:
            grid[i] = left ^ center ^ right

    return grid

grid30 = ca_rule(300, 600, 30)
grid90 = ca_rule(300, 600, 90)
grid110 = ca_rule(300, 600, 110)
grid150 = ca_rule(300, 600, 150)

fig, axes = plt.subplots(4, 1, figsize=(12, 10))
for ax, grid, title in zip(axes, [grid30, grid90, grid110, grid150],
                           ['Rule 30', 'Rule 90 (Sierpiński Triangle)',
                            'Rule 110', 'Rule 150']):
    ax.imshow(grid, cmap='binary', interpolation='none', aspect='auto')
    ax.set_title(title)
    ax.axis('off')

plt.tight_layout()
plt.savefig("images/ca_rule30.png", dpi=200)
print("Saved ca_rule30.png")
