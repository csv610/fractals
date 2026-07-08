import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def burke_shaw(s=10, r=4.272, dt=0.005, n=30000):
    x, y, z = 1.0, 1.0, 1.0
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = -s * (x + y)
        dy = -x * z - y
        dz = x * y + r
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = burke_shaw()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title('Burke-Shaw Attractor (s=10, r=4.272)')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/burke_shaw.png", dpi=200)
print("Saved burke_shaw.png")
