import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def van_der_pol(mu=0.8, F=0.8, omega=0.5, dt=0.01, n=30000):
    x, y = 0.1, 0.1
    xs, ys = [x], [y]
    t = 0.0
    for _ in range(n):
        dx = y
        dy = mu * (1 - x * x) * y - x + F * np.cos(omega * t)
        x += dx * dt
        y += dy * dt
        t += dt
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = van_der_pol()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Van der Pol Oscillator ($\\mu=0.8$, F=0.8, $\\omega=0.5$)')
plt.xlabel('x')
plt.ylabel('y')
plt.axis('equal')
plt.tight_layout()
plt.savefig("images/van_der_pol.png", dpi=200)
print("Saved van_der_pol.png")
