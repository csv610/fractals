import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def pentaplexity(n=200000, scale=0.4):
    phi = (1 + np.sqrt(5)) / 2
    angles = np.array([2 * np.pi * k / 5 for k in range(5)])
    dirs = np.array([[np.cos(a), np.sin(a)] for a in angles])
    centers = dirs * phi
    radii = np.full(5, scale)

    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        idx = np.random.randint(5)
        cx, cy = centers[idx]
        r = radii[idx]
        dx, dy = x - cx, y - cy
        d2 = dx * dx + dy * dy
        if d2 < 1e-10:
            d2 = 1e-10
        fac = r * r / d2
        x = cx + dx * fac
        y = cy + dy * fac
        if np.hypot(x, y) < 5:
            xs.append(x)
            ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = pentaplexity(200000)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.05, color='steelblue')
plt.title('Pentaplexity (5-Fold Circle Inversion)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/pentaplexity.png", dpi=200)
print("Saved pentaplexity.png")
