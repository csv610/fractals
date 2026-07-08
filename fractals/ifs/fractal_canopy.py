import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def fractal_canopy(order=10, x=0, y=0, angle=90, length=4, spread=35, ratio=0.72):
    lines = []

    def branch(o, x, y, a, l):
        if o == 0 or l < 0.005:
            return
        x2 = x + l * np.cos(np.radians(a))
        y2 = y + l * np.sin(np.radians(a))
        lines.append(((x, y), (x2, y2)))
        s = spread + np.random.uniform(-10, 10)
        r = ratio + np.random.uniform(-0.05, 0.05)
        branch(o - 1, x2, y2, a + s, l * r)
        branch(o - 1, x2, y2, a - s, l * r)

    np.random.seed(42)
    branch(order, x, y, angle, length)
    return lines

lines = fractal_canopy(10, 0, -5, 90, 4, 30, 0.7)

plt.figure(figsize=(10, 10))
for (x1, y1), (x2, y2) in lines:
    w = max(0.1, (y2 + 5) / 10)
    plt.plot([x1, x2], [y1, y2], 'b-', linewidth=w, alpha=0.7)
plt.title('Fractal Canopy')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/fractal_canopy.png", dpi=200)
print("Saved fractal_canopy.png")
