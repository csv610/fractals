import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def chua(alpha=15, beta=28, m0=-1.143, m1=-0.714, dt=0.005, n=30000):
    def pwl(x):
        return m1 * x + 0.5 * (m0 - m1) * (np.abs(x + 1) - np.abs(x - 1))

    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        dx = alpha * (y - pwl(x))
        dy = x - y + z
        dz = -beta * y
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)
    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = chua()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title("Chua's Circuit Attractor")
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/chua.png", dpi=200)
print("Saved chua.png")
