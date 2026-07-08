import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def bakers_map(n=50000):
    x, y = 0.5, 0.5
    xs, ys = [x], [y]
    for _ in range(n):
        if x < 0.5:
            x, y = 2 * x, y / 2
        else:
            x, y = 2 * x - 1, (y + 1) / 2
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = bakers_map()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.2, color='steelblue')
plt.title("Baker's Map")
plt.xlabel('x')
plt.ylabel('y')
plt.tight_layout()
plt.savefig("images/bakers.png", dpi=200)
print("Saved bakers.png")
