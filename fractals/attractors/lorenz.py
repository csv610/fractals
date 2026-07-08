import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def lorenz(sigma=10, rho=28, beta=8/3, dt=0.01, n_steps=10000):
    x, y, z = 1.0, 1.0, 1.0
    xs, ys, zs = [x], [y], [z]

    for _ in range(n_steps):
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z
        x += dx * dt
        y += dy * dt
        z += dz * dt
        xs.append(x)
        ys.append(y)
        zs.append(z)

    return np.array(xs), np.array(ys), np.array(zs)

xs, ys, zs = lorenz()

fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')
ax.plot(xs, ys, zs, linewidth=0.3, color='steelblue')
ax.set_title('Lorenz Attractor ($\\sigma=10, \\rho=28, \\beta=8/3$)')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
plt.tight_layout()
plt.savefig("images/lorenz.png", dpi=200)
print("Saved lorenz.png")
