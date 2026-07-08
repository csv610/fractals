import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def h_fractal(order=6, x=0, y=0, size=1):
    lines = []

    def draw(o, cx, cy, s):
        if o == 0:
            return
        hs = s / 2
        lines.append((cx - hs, cy, cx + hs, cy))
        lines.append((cx - hs, cy - hs, cx - hs, cy + hs))
        lines.append((cx + hs, cy - hs, cx + hs, cy + hs))
        draw(o - 1, cx - hs, cy - hs, s / 2)
        draw(o - 1, cx - hs, cy + hs, s / 2)
        draw(o - 1, cx + hs, cy - hs, s / 2)
        draw(o - 1, cx + hs, cy + hs, s / 2)

    draw(order, x, y, size)
    return lines

lines = h_fractal(6)

plt.figure(figsize=(10, 10))
for x1, y1, x2, y2 in lines:
    plt.plot([x1, x2], [y1, y2], 'b-', linewidth=0.5)
plt.title('H-Fractal (order 6)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/h_fractal.png", dpi=200)
print("Saved h_fractal.png")
