import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def newton_leipnik(a=0.4, b=0.175, dt=0.01, n=30000):
    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = -a * x + y + 10 * y * z
        dy = -x - 0.4 * y + 5 * x * z
        dz = b * z - 5 * x * y
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = newton_leipnik()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title('Newton-Leipnik Attractor (a=0.4, b=0.175)')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/newton_leipnik.png", dpi=200)
print("Saved newton_leipnik.png")
