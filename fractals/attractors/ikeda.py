import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def ikeda(u=0.9, n=50000):
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        t = 0.4 - 6 / (1 + x**2 + y**2)
        c, s = np.cos(t), np.sin(t)
        x, y = 1 + u * (x * c - y * s), u * (x * s + y * c)
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = ikeda()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Ikeda Map (u=0.9)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/ikeda.png", dpi=200)
print("Saved ikeda.png")
