import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def sierpinski_triangle(n_points=50000):
    vertices = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
    point = np.array([0.0, 0.0])
    points = np.zeros((n_points, 2))

    for i in range(n_points):
        v = vertices[np.random.randint(3)]
        point = (point + v) / 2
        points[i] = point

    return points

pts = sierpinski_triangle(50000)

plt.figure(figsize=(10, 10))
plt.plot(pts[:, 0], pts[:, 1], '.', markersize=0.3, color='steelblue')
plt.title('Sierpiński Triangle (Chaos Game)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/sierpinski.png", dpi=200)
print("Saved sierpinski.png")
