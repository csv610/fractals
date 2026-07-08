import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def t_square(order=7, x=0, y=0, size=1):
    squares = []

    def draw(o, cx, cy, s):
        if o == 0:
            return
        squares.append((cx - s / 2, cy - s / 2, s))
        draw(o - 1, cx - s / 2, cy - s / 2, s / 2)
        draw(o - 1, cx + s / 2, cy - s / 2, s / 2)
        draw(o - 1, cx - s / 2, cy + s / 2, s / 2)
        draw(o - 1, cx + s / 2, cy + s / 2, s / 2)

    draw(order, x, y, size)
    return squares

squares = t_square(7)

plt.figure(figsize=(10, 10))
for x, y, s in squares:
    plt.fill([x, x + s, x + s, x], [y, y, y + s, y + s], color='steelblue', edgecolor='white', linewidth=0.2)
plt.title('T-Square Fractal (order 7)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/t_square.png", dpi=200)
print("Saved t_square.png")
