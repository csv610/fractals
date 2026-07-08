import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def fractal_coastline(x1, y1, x2, y2, roughness=0.5, iterations=8):
    points = [(x1, y1), (x2, y2)]

    for _ in range(iterations):
        new_points = [points[0]]
        for i in range(len(points) - 1):
            xa, ya = points[i]
            xb, yb = points[i + 1]
            mx = (xa + xb) / 2
            my = (ya + yb) / 2
            dx = -(yb - ya)
            dy = xb - xa
            length = np.hypot(dx, dy)
            if length > 0:
                dx /= length
                dy /= length
            displace = np.random.uniform(-roughness, roughness) * length
            mx += dx * displace
            my += dy * displace
            new_points.append((mx, my))
            new_points.append(points[i + 1])
        points = new_points

    return np.array(points)

np.random.seed(42)
pts = fractal_coastline(0, 0, 10, 0)

plt.figure(figsize=(14, 4))
plt.plot(pts[:, 0], pts[:, 1], 'b-', linewidth=0.5)
plt.fill_between(pts[:, 0], pts[:, 1], -2, alpha=0.3, color='steelblue')
plt.title('Fractal Coastline')
plt.xlabel('x')
plt.ylabel('y')
plt.axis('equal')
plt.tight_layout()
plt.savefig("images/coastline.png", dpi=200)
print("Saved coastline.png")
