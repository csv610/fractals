import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def barnsley_fern(n=100000):
    x, y = 0.0, 0.0
    xs, ys = [x], [y]

    for _ in range(n):
        r = np.random.random()
        if r < 0.01:
            x, y = 0.0, 0.16 * y
        elif r < 0.86:
            x, y = 0.85 * x + 0.04 * y, -0.04 * x + 0.85 * y + 1.6
        elif r < 0.93:
            x, y = 0.2 * x - 0.26 * y, 0.23 * x + 0.22 * y + 1.6
        else:
            x, y = -0.15 * x + 0.28 * y, 0.26 * x + 0.24 * y + 0.44
        xs.append(x)
        ys.append(y)

    return np.array(xs), np.array(ys)

xs, ys = barnsley_fern()

plt.figure(figsize=(8, 12))
plt.plot(xs, ys, ',', markersize=0.1, color='forestgreen')
plt.title('Barnsley Fern')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/barnsley_fern.png", dpi=200)
print("Saved barnsley_fern.png")
