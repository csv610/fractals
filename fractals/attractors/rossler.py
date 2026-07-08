import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def rossler(a=0.2, b=0.2, c=5.7, dt=0.01, n=20000):
    x, y, z = 1.0, 1.0, 1.0
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = -y - z
        dy = x + a * y
        dz = b + z * (x - c)
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = rossler()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title('Rössler Attractor (a=0.2, b=0.2, c=5.7)')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/rossler.png", dpi=200)
print("Saved rossler.png")
