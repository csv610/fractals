import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def ifs_coral(n=200000):
    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        r = np.random.random()
        if r < 0.25:
            x, y = 0.05 * x, 0.6 * y + 0.2
        elif r < 0.50:
            x, y = -0.05 * x, -0.5 * y + 0.4
        elif r < 0.75:
            x, y = 0.46 * x - 0.15 * y, 0.39 * x + 0.38 * y + 0.6
        else:
            x, y = 0.47 * x - 0.15 * y, 0.17 * x + 0.42 * y + 1.1
        if y < 1.5:
            xs.append(x)
            ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = ifs_coral()

plt.figure(figsize=(8, 12))
plt.plot(xs, ys, ',', markersize=0.1, color='coral')
plt.title('Coral IFS')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/ifs_coral.png", dpi=200)
print("Saved ifs_coral.png")
