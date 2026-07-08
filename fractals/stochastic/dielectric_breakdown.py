import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def dielectric_breakdown(size=201, n_particles=3000, eta=2):
    grid = np.zeros((size, size), dtype=bool)
    cx = cy = size // 2
    grid[cx, cy] = True

    for _ in range(n_particles):
        candidates = []
        for i in range(size):
            for j in range(size):
                if grid[i, j]:
                    for ni, nj in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
                        if 0 <= ni < size and 0 <= nj < size and not grid[ni, nj]:
                            nbrs = 0
                            for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                                vi, vj = ni + di, nj + dj
                                if 0 <= vi < size and 0 <= vj < size and grid[vi, vj]:
                                    nbrs += 1
                            candidates.append((ni, nj, nbrs ** eta))

        if not candidates:
            break
        cand = np.array(candidates)
        probs = cand[:, 2]
        if probs.sum() == 0:
            break
        probs = probs / probs.sum()
        idx = np.random.choice(len(cand), p=probs)
        grid[int(cand[idx, 0]), int(cand[idx, 1])] = True

    return grid

grid = dielectric_breakdown(201, 3000, 2)

plt.figure(figsize=(10, 10))
plt.imshow(grid, cmap='binary', interpolation='none')
plt.title('Dielectric Breakdown Model (η=2)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/dielectric_breakdown.png", dpi=200)
print("Saved dielectric_breakdown.png")
