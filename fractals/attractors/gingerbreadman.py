import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def gingerbreadman(n=50000):
    x, y = 0.5, 0.5
    xs, ys = [x], [y]
    for _ in range(n):
        x, y = 1 - y + abs(x), x
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = gingerbreadman()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Gingerbreadman Map')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/gingerbreadman.png", dpi=200)
print("Saved gingerbreadman.png")
