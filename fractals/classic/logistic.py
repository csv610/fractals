import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def bifurcation(r_min=2.5, r_max=4.0, n_r=10000, n_per_r=1000, discard=200):
    rs = np.linspace(r_min, r_max, n_r)
    xs = []
    ys = []
    for r in rs:
        x = 0.5
        for _ in range(discard):
            x = r * x * (1 - x)
        for _ in range(n_per_r):
            x = r * x * (1 - x)
            xs.append(r)
            ys.append(x)
    return np.array(xs), np.array(ys)

xs, ys = bifurcation()

plt.figure(figsize=(14, 8))
plt.plot(xs, ys, ',', markersize=0.05, color='steelblue')
plt.title('Logistic Map Bifurcation Diagram')
plt.xlabel('r')
plt.ylabel('x')
plt.tight_layout()
plt.savefig("images/logistic.png", dpi=200)
print("Saved logistic.png")
