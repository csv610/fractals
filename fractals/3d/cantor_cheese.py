import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def cantor_cheese(order=3):
    size = 3 ** order
    voxels = np.ones((size, size, size), dtype=bool)

    def carve(o, ox, oy, oz):
        if o == 0:
            return
        step = 3 ** (o - 1)
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    cx = ox + i * step
                    cy = oy + j * step
                    cz = oz + k * step
                    if i == 1 or j == 1 or k == 1:
                        voxels[cx:cx + step, cy:cy + step, cz:cz + step] = False
                    if i != 1 and j != 1 and k != 1:
                        carve(o - 1, cx, cy, cz)

    carve(order, 0, 0, 0)
    return voxels

voxels = cantor_cheese(3)

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')
ax.voxels(voxels, edgecolor='grey', linewidth=0.1, facecolor='steelblue', alpha=0.5)
ax.set_title('Cantor Cheese (level 3)')
ax.set_box_aspect((1, 1, 1))
ax.axis('off')
plt.tight_layout()
plt.savefig("images/cantor_cheese.png", dpi=200)
print("Saved cantor_cheese.png")
