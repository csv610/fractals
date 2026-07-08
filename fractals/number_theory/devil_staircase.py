import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def cantor_function(iterations=12, resolution=10000):
    x = np.linspace(0, 1, resolution)
    y = np.zeros_like(x)

    for i, val in enumerate(x):
        for _ in range(iterations):
            if val < 1 / 3:
                val = 3 * val
            elif val > 2 / 3:
                val = 3 * (val - 2 / 3)
                y[i] += 0.5 ** (_ + 1)
            else:
                y[i] += 0.5 ** (_ + 1)
                break

    return x, y

x, y = cantor_function(12, 10000)

plt.figure(figsize=(12, 6))
plt.plot(x, y, 'b-', linewidth=1)
plt.title("Devil's Staircase (Cantor Function)")
plt.xlabel('x')
plt.ylabel('C(x)')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("images/devil_staircase.png", dpi=200)
print("Saved devil_staircase.png")
