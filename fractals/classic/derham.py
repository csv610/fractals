import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def de_rham_curve(p0, p1, p2, p3, iterations=8):
    points = [np.array(p0), np.array(p1), np.array(p2), np.array(p3)]

    for _ in range(iterations):
        new_points = []
        for i in range(len(points) - 1):
            a = points[i]
            b = points[i + 1]
            new_points.append(a)
            new_points.append((a + b) / 2)
        new_points.append(points[-1])
        points = new_points

    return np.array(points)

pts = de_rham_curve((0, 0), (0, 1), (1, 1), (1, 0), iterations=10)

plt.figure(figsize=(8, 8))
plt.plot(pts[:, 0], pts[:, 1], 'b-', linewidth=0.5)
plt.title('De Rham Curve')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/derham.png", dpi=200)
print("Saved derham.png")
