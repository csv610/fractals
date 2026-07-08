import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def kaplan_yorke(a=0.2, n=50000):
    x, y = 0.5, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        x = (2 * x) % 1
        y = a * y + np.cos(2 * np.pi * x)
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = kaplan_yorke()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.3, color='steelblue')
plt.title('Kaplan-Yorke Map (a=0.2)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/kaplan_yorke.png", dpi=200)
print("Saved kaplan_yorke.png")
