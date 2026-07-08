import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def hopalong(a=5, b=3, c=0.5, n=200000):
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = y - np.sign(x) * np.sqrt(np.abs(b * x - c)), a - x
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = hopalong()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.1, color='steelblue')
plt.title('Hopalong Attractor (a=5, b=3, c=0.5)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/hopalong.png", dpi=200)
print("Saved hopalong.png")
