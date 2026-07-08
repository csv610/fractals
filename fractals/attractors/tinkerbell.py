import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def tinkerbell(a=0.9, b=-0.6013, c=2.0, d=0.5, n=50000):
    x, y = 0.1, 0.1
    xs, ys = [x], [y]
    for _ in range(n):
        xn = x * x - y * y + a * x + b * y
        yn = 2 * x * y + c * x + d * y
        x, y = xn, yn
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = tinkerbell()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Tinkerbell Map')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/tinkerbell.png", dpi=200)
print("Saved tinkerbell.png")
