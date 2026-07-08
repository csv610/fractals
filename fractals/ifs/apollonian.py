import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def apollonian_gasket(n=300000):
    r = 1.0
    centers = [(0.0, 0.0), (2.0 * r, 0.0), (r, np.sqrt(3) * r)]
    x, y = 0.5, 0.5
    xs, ys = [], []
    for _ in range(n):
        cx, cy = centers[np.random.randint(3)]
        dx, dy = x - cx, y - cy
        d2 = dx * dx + dy * dy
        if d2 < 1e-10:
            d2 = 1e-10
        fac = r * r / d2
        x = cx + dx * fac
        y = cy + dy * fac
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = apollonian_gasket(200000)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.05, color='steelblue')
plt.title('Apollonian Gasket (Circle Inversion IFS)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/apollonian.png", dpi=200)
print("Saved apollonian.png")
