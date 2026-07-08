import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def kleinian_group(n=300000):
    centers = [(-1.5, 0), (1.5, 0), (0, -1.5), (0, 1.5)]
    r = 0.5
    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        cx, cy = centers[np.random.randint(4)]
        dx, dy = x - cx, y - cy
        d2 = dx * dx + dy * dy
        if d2 < 1e-10:
            d2 = 1e-10
        fac = r * r / d2
        x = cx + dx * fac
        y = cy + dy * fac
        if np.hypot(x, y) < 10:
            xs.append(x)
            ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = kleinian_group(200000)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.05, color='steelblue')
plt.title('Kleinian Group Limit Set (Schottky Group)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/kleinian.png", dpi=200)
print("Saved kleinian.png")
