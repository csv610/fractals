import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def sierpinski_pyramid(order=4):
    s = np.sqrt(2)
    base = np.array([
        [-1, -1, 0], [1, -1, 0], [1, 1, 0], [-1, 1, 0]
    ])
    apex = np.array([0, 0, s])
    verts = [base[0], base[1], base[2], base[3], apex]
    face_idx = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 1, 2, 3)]
    pyramids = [vert for vert in verts]
    all_faces = []

    def draw(o, cx, cy, cz, s):
        if o == 0:
            verts = [
                [cx - s, cy - s, cz],
                [cx + s, cy - s, cz],
                [cx + s, cy + s, cz],
                [cx - s, cy + s, cz],
                [cx, cy, cz + s],
            ]
            for fi in face_idx:
                pts = [verts[i] for i in fi]
                all_faces.append(np.array(pts))
            return
        hs = s / 2
        hs2 = s / 2
        draw(o - 1, cx - hs, cy - hs, cz, hs)
        draw(o - 1, cx + hs, cy - hs, cz, hs)
        draw(o - 1, cx - hs, cy + hs, cz, hs)
        draw(o - 1, cx + hs, cy + hs, cz, hs)
        draw(o - 1, cx, cy, cz + hs, hs)

    draw(order, 0, 0, 0, 1)
    return all_faces

faces = sierpinski_pyramid(4)

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')
coll = Poly3DCollection(faces, alpha=0.3, facecolor='steelblue', edgecolor='grey', linewidth=0.1)
ax.add_collection3d(coll)
ax.set_title('Sierpiński Pyramid (order 4)')
ax.set_box_aspect((1, 1, 1))
ax.axis('off')
plt.tight_layout()
plt.savefig("images/sierpinski_pyramid.png", dpi=200)
print("Saved sierpinski_pyramid.png")
