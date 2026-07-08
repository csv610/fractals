import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def koch_tetrahedron(order=3):
    s = np.sqrt(2 / 3)
    v = np.array([
        [0, 0, 0],
        [1, 0, 0],
        [0.5, np.sqrt(3) / 2, 0],
        [0.5, np.sqrt(3) / 6, s],
    ])

    faces_idx = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    tris = [(v[f[0]], v[f[1]], v[f[2]]) for f in faces_idx]
    all_tris = []

    for _ in range(order):
        new_tris = []
        for tri in tris:
            a, b, c = tri
            mab, mbc, mca = (a + b) / 2, (b + c) / 2, (c + a) / 2
            n = np.cross(b - a, c - a)
            n = n / np.linalg.norm(n)
            height = np.linalg.norm(mab - a) * np.sqrt(2/3)
            apex = (a + b + c) / 3 + n * height * 0.6
            new_tris.extend([
                (a, mab, mca),
                (b, mbc, mab),
                (c, mca, mbc),
                (mab, mbc, mca),
                (mab, mbc, apex),
                (mbc, mca, apex),
                (mca, mab, apex),
            ])
        tris = new_tris

    all_tris = tris
    return all_tris

tris = koch_tetrahedron(3)

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')
coll = Poly3DCollection(tris, alpha=0.3, facecolor='steelblue', edgecolor='grey', linewidth=0.1)
ax.add_collection3d(coll)
ax.set_title('Koch Tetrahedron (order 3)')
ax.set_box_aspect((1, 1, 1))
ax.axis('off')
plt.tight_layout()
plt.savefig("images/koch_tetrahedron.png", dpi=200)
print("Saved koch_tetrahedron.png")
