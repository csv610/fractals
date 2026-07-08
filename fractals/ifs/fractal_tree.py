import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def fractal_tree(order=10, x=0, y=0, angle=90, length=1, spread=30, ratio=0.7):
    lines = []

    def branch(o, x, y, a, l):
        if o == 0 or l < 0.001:
            return
        x2 = x + l * np.cos(np.radians(a))
        y2 = y + l * np.sin(np.radians(a))
        lines.append(((x, y), (x2, y2)))
        branch(o - 1, x2, y2, a + spread, l * ratio)
        branch(o - 1, x2, y2, a - spread, l * ratio)

    branch(order, x, y, angle, length)
    return lines

lines = fractal_tree(10, 0, -5, 90, 4, 25, 0.67)

plt.figure(figsize=(8, 12))
for (x1, y1), (x2, y2) in lines:
    plt.plot([x1, x2], [y1, y2], 'b-', linewidth=0.5)
plt.title('Fractal Tree (order 10)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/fractal_tree.png", dpi=200)
print("Saved fractal_tree.png")
