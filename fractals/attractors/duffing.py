import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def duffing(delta=0.5, gamma=8.0, omega=1.0, dt=0.01, n=30000):
    x, y = 0.1, 0.1
    xs, ys = [x], [y]
    t = 0.0
    for _ in range(n):
        dx = y
        dy = -delta * y + x - x**3 + gamma * np.cos(omega * t)
        x += dx * dt
        y += dy * dt
        t += dt
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = duffing()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Duffing Oscillator ($\\delta=0.5$, $\\gamma=8.0$, $\\omega=1.0$)')
plt.xlabel('x')
plt.ylabel('y')
plt.axis('equal')
plt.tight_layout()
plt.savefig("images/duffing.png", dpi=200)
print("Saved duffing.png")
