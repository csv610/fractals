import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def spiral_ifr(n=200000, a=0.4, b=0.9):
    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        r = np.random.random()
        if r < 0.25:
            x, y = -a * x + b * y, -b * x - a * y + 1
        elif r < 0.50:
            x, y = a * x - b * y, b * x + a * y + 1
        elif r < 0.75:
            x, y = -a * x - b * y + 1, b * x - a * y
        else:
            x, y = a * x + b * y, -b * x + a * y + 1
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = spiral_ifr()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.05, color='steelblue')
plt.title('Spiral IFS')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/spiral_ifr.png", dpi=200)
print("Saved spiral_ifr.png")
