import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def penrose_tiling(order=4):
    phi = (1 + np.sqrt(5)) / 2
    angles = np.pi * np.array([0, 2, 4, 1, 3]) / 5
    dirs = np.array([[np.cos(a), np.sin(a)] for a in angles])

    lines = []
    for k in range(5):
        for n in range(-order * 3, order * 3):
            offset = n + 0.5 * k / 5
            d = dirs[k]
            p = d * offset
            lines.append((d[0], d[1], p[0], p[1]))

    verts = set()
    eps = 1e-6
    for i in range(5):
        for j in range(i + 1, 5):
            d1 = dirs[i]
            d2 = dirs[j]
            det = d1[0] * d2[1] - d1[1] * d2[0]
            if abs(det) < eps:
                continue
            for ni in range(-order * 2, order * 2):
                for nj in range(-order * 2, order * 2):
                    o1 = ni + 0.5 * i / 5
                    o2 = nj + 0.5 * j / 5
                    x = (d2[1] * o1 - d1[1] * o2) / det
                    y = (-d2[0] * o1 + d1[0] * o2) / det
                    if np.hypot(x, y) < order * 1.5:
                        verts.add((round(x, 8), round(y, 8)))

    verts = np.array(list(verts))
    return verts

verts = penrose_tiling(5)

plt.figure(figsize=(10, 10))
plt.plot(verts[:, 0], verts[:, 1], '.', markersize=1, color='steelblue')
plt.title('Penrose Tiling (Pentagrid Method)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/penrose.png", dpi=200)
print("Saved penrose.png")
