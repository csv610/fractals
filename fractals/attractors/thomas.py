import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def thomas(b=0.18, dt=0.02, n=30000):
    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = np.sin(y) - b * x
        dy = np.sin(z) - b * y
        dz = np.sin(x) - b * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = thomas()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title("Thomas' Cyclically Symmetric Attractor (b=0.18)")
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/thomas.png", dpi=200)
print("Saved thomas.png")
