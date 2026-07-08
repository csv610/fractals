import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def standard_map(K=1.5, n=100000):
    p, theta = 0.1, 0.1
    ps, thetas = [p], [theta]
    for _ in range(n):
        theta = (theta + p) % (2 * np.pi)
        p = (p + K * np.sin(theta)) % (2 * np.pi)
        ps.append(p)
        thetas.append(theta)
    return np.array(ps), np.array(thetas)

ps, thetas = standard_map(1.5)

plt.figure(figsize=(10, 10))
plt.plot(thetas, ps, ',', markersize=0.1, color='steelblue')
plt.title('Chirikov Standard Map (K=1.5)')
plt.xlabel('θ')
plt.ylabel('p')
plt.tight_layout()
plt.savefig("images/standard.png", dpi=200)
print("Saved standard.png")
