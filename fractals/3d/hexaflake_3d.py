import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def hexaflake_3d(level=3):
    size = 3 ** level
    voxels = np.zeros((size, size, size), dtype=bool)
    cx = cy = size // 2
    voxels[cx, cy, 1:-1] = True

    def remove(o, ox, oy, oz, w):
        if o == 0:
            return
        step = 3 ** (o - 1)
        cx, cy, cz = ox + step, oy + step, oz + step
        voxels[ox:ox+w, cy, cz] = False
        voxels[cx, oy:oy+w, cz] = False
        voxels[cx, cy, oz:oz+w] = False
        for di in (-step, step):
            for dj in (-step, step):
                if di == 0 and dj == 0:
                    continue
                remove(o - 1, ox + step + di, oy + step + dj, oz, step)

    remove(level, 0, 0, 0, size)
    return voxels

voxels = hexaflake_3d(3)

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')
ax.voxels(voxels, edgecolor='grey', linewidth=0.1, facecolor='steelblue', alpha=0.5)
ax.set_title('Hexaflake 3D (level 3)')
ax.set_box_aspect((1, 1, 1))
ax.axis('off')
plt.tight_layout()
plt.savefig("images/hexaflake_3d.png", dpi=200)
print("Saved hexaflake_3d.png")
