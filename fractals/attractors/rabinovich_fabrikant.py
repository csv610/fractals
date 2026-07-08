import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def rabinovich_fabrikant(a=1.1, b=0.803, dt=0.01, n=30000):
    x, y, z = -1.0, 0.0, 0.5
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = y * (z - 1 + x**2) + a * x
        dy = x * (3 * z + 1 - x**2) + a * y
        dz = -2 * z * (b + x * y)
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = rabinovich_fabrikant()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title('Rabinovich-Fabrikant Attractor')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/rabinovich_fabrikant.png", dpi=200)
print("Saved rabinovich_fabrikant.png")
