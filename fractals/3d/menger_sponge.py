import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def menger_sponge(level=3):
    size = 3 ** level
    voxel = np.ones((size, size, size), dtype=bool)

    def carve(l, offset):
        if l == 0:
            return
        step = 3 ** (l - 1)
        ox, oy, oz = offset
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if (i == 1 and j == 1) or (i == 1 and k == 1) or (j == 1 and k == 1):
                        if not (i == 1 and j == 1 and k == 1):
                            voxel[
                                ox + i * step : ox + (i + 1) * step,
                                oy + j * step : oy + (j + 1) * step,
                                oz + k * step : oz + (k + 1) * step,
                            ] = False
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if not ((i == 1 and j == 1) or (i == 1 and k == 1) or (j == 1 and k == 1)):
                        carve(l - 1, (ox + i * step, oy + j * step, oz + k * step))

    carve(level, (0, 0, 0))
    return voxel

voxels = menger_sponge(3)

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')
ax.voxels(voxels, edgecolor='grey', linewidth=0.1, facecolor='steelblue', alpha=0.8)
ax.set_title('Menger Sponge (level 3)')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_box_aspect((1, 1, 1))
plt.tight_layout()
plt.savefig("images/menger_sponge.png", dpi=200)
print("Saved menger_sponge.png")
