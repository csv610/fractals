import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def aizawa(a=0.95, b=0.7, c=0.6, d=3.5, e=0.25, f=0.1, dt=0.01, n=30000):
    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = (z - b) * x - d * y
        dy = d * x + (z - b) * y
        dz = c + a * z - z**3 / 3 - (x**2 + y**2) * (1 + e * z) + f * z * x**3
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = aizawa()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title('Aizawa Attractor')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/aizawa.png", dpi=200)
print("Saved aizawa.png")
