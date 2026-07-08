import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def gosper_glider_gun():
    gun = np.zeros((50, 60), dtype=int)
    cells = [(5, 1), (5, 2), (6, 1), (6, 2),
             (3, 13), (3, 14), (4, 12), (4, 16),
             (5, 11), (5, 17), (6, 11), (6, 15), (6, 17), (6, 18),
             (7, 11), (7, 17), (8, 12), (8, 16), (9, 13), (9, 14),
             (1, 25), (2, 23), (2, 25), (3, 21), (3, 22),
             (4, 21), (4, 22), (5, 21), (5, 22), (6, 23), (6, 25), (7, 25),
             (3, 35), (3, 36), (4, 35), (4, 36),
             (1, 45), (2, 45), (1, 46), (2, 46), (3, 45), (3, 46)]
    for r, c in cells:
        gun[r, c] = 1
    return gun

def life_step(grid):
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

grid = gosper_glider_gun()
width = 200
full = np.zeros((50, width), dtype=int)
full[:, :60] = grid
frames = [full.copy()]

for _ in range(200):
    full = life_step(full)
    frames.append(full.copy())

fig, axes = plt.subplots(2, 3, figsize=(15, 6))
for ax, t in zip(axes.flat, [0, 30, 60, 90, 120, 150]):
    ax.imshow(frames[t][:, :120], cmap='binary', interpolation='none')
    ax.set_title(f'Generation {t}')
    ax.axis('off')
plt.tight_layout()
plt.savefig("images/game_of_life.png", dpi=200)
print("Saved game_of_life.png")
