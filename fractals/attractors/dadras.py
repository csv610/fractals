import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def dadras(a=3, b=2.7, c=1.7, d=2, e=9, dt=0.005, n=30000):
    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = y - a * x + b * y * z
        dy = c * y - x * z + z
        dz = d * x * y - e * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = dadras()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title('Dadras Attractor')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/dadras.png", dpi=200)
print("Saved dadras.png")
