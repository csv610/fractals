import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def arnold_cat(n=50000):
    xs = np.random.random(n)
    ys = np.random.random(n)
    for _ in range(50):
        xs, ys = (xs + ys) % 1, (xs + 2 * ys) % 1
    return xs, ys

xs, ys = arnold_cat()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, ',', markersize=0.2, color='steelblue')
plt.title("Arnold's Cat Map")
plt.xlabel('x')
plt.ylabel('y')
plt.tight_layout()
plt.savefig("images/arnold_cat.png", dpi=200)
print("Saved arnold_cat.png")
