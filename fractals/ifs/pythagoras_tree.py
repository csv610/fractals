import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def pythagoras_tree(order=10, x=0, y=0, angle=90, length=1):
    lines = []

    def draw(o, x, y, a, l):
        if o == 0:
            return
        x1 = x + l * np.cos(np.radians(a))
        y1 = y + l * np.sin(np.radians(a))
        lines.append((x, y, x1, y1))
        x2 = x1 + l * np.cos(np.radians(a - 90)) * 0.5
        y2 = y1 + l * np.sin(np.radians(a - 90)) * 0.5
        x3 = x1 + l * np.cos(np.radians(a + 90)) * 0.5
        y3 = y1 + l * np.sin(np.radians(a + 90)) * 0.5
        draw(o - 1, x1, y1, a + 45, l / np.sqrt(2))
        draw(o - 1, x2, y2, a - 45, l / np.sqrt(2))

    draw(order, x, y, angle, length)
    return lines

lines = pythagoras_tree(10)

plt.figure(figsize=(10, 10))
for x1, y1, x2, y2 in lines:
    plt.plot([x1, x2], [y1, y2], 'b-', linewidth=0.5)
plt.title('Pythagoras Tree (order 10)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/pythagoras_tree.png", dpi=200)
print("Saved pythagoras_tree.png")
