import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def calkin_wilf_tree(order=6):
    lines = []

    def draw(o, n, d, x, y, w):
        if o == 0:
            return
        lines.append(((x, y), (x - w / 2, y - 1)))
        lines.append(((x, y), (x + w / 2, y - 1)))
        draw(o - 1, n, n + d, x - w / 2, y - 1, w / 2)
        draw(o - 1, n + d, d, x + w / 2, y - 1, w / 2)

    draw(order, 1, 1, 0, 0, 1)
    return lines

lines = calkin_wilf_tree(6)

plt.figure(figsize=(12, 8))
for (x1, y1), (x2, y2) in lines:
    plt.plot([x1, x2], [y1, y2], 'b-', linewidth=0.5)
plt.title('Calkin-Wilf Tree (order 6)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/calkin_wilf.png", dpi=200)
print("Saved calkin_wilf.png")
