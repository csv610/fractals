import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def circle_map(omega=0.5, K=1.0, n=50000):
    theta = 0.0
    thetas = [theta]
    for _ in range(n):
        theta = (theta + omega + K * np.sin(theta)) % (2 * np.pi)
        thetas.append(theta)
    return np.array(thetas[:-1]), np.array(thetas[1:])

xs, ys = circle_map()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Circle Map ($\\omega=0.5$, K=1.0)')
plt.xlabel('$\\theta_n$')
plt.ylabel('$\\theta_{n+1}$')
plt.axis('equal')
plt.tight_layout()
plt.savefig("images/circle_map.png", dpi=200)
print("Saved circle_map.png")
