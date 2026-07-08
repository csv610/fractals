import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def henon(a=1.4, b=0.3, n=50000):
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = 1 - a * x * x + y, b * x
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = henon()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Hénon Map (a=1.4, b=0.3)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/henon.png", dpi=200)
print("Saved henon.png")
