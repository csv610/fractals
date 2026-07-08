import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def tent_map(mu=2.0, n=50000):
    x = np.random.random()
    xs = [x]
    for _ in range(n):
        x = mu * min(x, 1 - x)
        xs.append(x)
    return np.array(xs[:-1]), np.array(xs[1:])

xs, ys = tent_map()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Tent Map ($\\mu=2.0$)')
plt.xlabel('$x_n$')
plt.ylabel('$x_{n+1}$')
plt.axis('equal')
plt.tight_layout()
plt.savefig("images/tent_map.png", dpi=200)
print("Saved tent_map.png")
