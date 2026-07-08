import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def sierpinski_tetrahedron(order=4):
    s = np.sqrt(2 / 3)
    v = np.array([
        [0, 0, 0],
        [1, 0, 0],
        [0.5, np.sqrt(3) / 2, 0],
        [0.5, np.sqrt(3) / 6, s],
    ])
    faces_idx = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    tetrahedra = [(v[0], v[1], v[2], v[3])]
    all_faces = []

    for _ in range(order - 1):
        new = []
        for t in tetrahedra:
            m01 = (t[0] + t[1]) / 2
            m02 = (t[0] + t[2]) / 2
            m03 = (t[0] + t[3]) / 2
            m12 = (t[1] + t[2]) / 2
            m13 = (t[1] + t[3]) / 2
            m23 = (t[2] + t[3]) / 2
            new.append((t[0], m01, m02, m03))
            new.append((m01, t[1], m12, m13))
            new.append((m02, m12, t[2], m23))
            new.append((m03, m13, m23, t[3]))
        tetrahedra = new

    for t in tetrahedra:
        for f in faces_idx:
            tri = np.array([t[i] for i in f])
            all_faces.append(tri)

    return all_faces

faces = sierpinski_tetrahedron(4)

fig = plt.figure(figsize=(10, 10))
ax = fig.add_subplot(111, projection='3d')
coll = Poly3DCollection(faces, alpha=0.3, facecolor='steelblue', edgecolor='grey', linewidth=0.1)
ax.add_collection3d(coll)
ax.set_title('Sierpiński Tetrahedron (order 4)')
ax.set_box_aspect((1, 1, 1))
ax.axis('off')
plt.tight_layout()
plt.savefig("images/sierpinski_tetrahedron.png", dpi=200)
print("Saved sierpinski_tetrahedron.png")
