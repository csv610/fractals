import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def euclids_orchard(limit=50):
    xs, ys = [], []
    for a in range(1, limit + 1):
        for b in range(1, limit + 1):
            if np.gcd(a, b) == 1:
                m = max(a, b)
                for k in range(1, m + 1):
                    if a % k == 0 and b % k == 0 and k > 1:
                        break
                else:
                    xs.append(a)
                    ys.append(b)
    return np.array(xs), np.array(ys)

xs, ys = euclids_orchard(100)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, '.', markersize=1, color='steelblue')
plt.plot([0, 0], [0, 0], 'ro')
plt.title("Euclid's Orchard (visible lattice points, n=100)")
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/euclids_orchard.png", dpi=200)
print("Saved euclids_orchard.png")
