import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def dejong(a=-2, b=-2, c=-1.2, d=2, n=200000):
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = np.sin(a * y) - np.cos(b * x), np.sin(c * x) - np.cos(d * y)
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = dejong()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.1, color='steelblue')
plt.title('de Jong Attractor (a=-2, b=-2, c=-1.2, d=2)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/dejong.png", dpi=200)
print("Saved dejong.png")
