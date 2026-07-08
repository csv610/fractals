import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def peano_curve(order, x=0, y=0, size=1):
    points = []

    def peano(n, x, y, dx, dy, sign):
        if n == 0:
            points.append((x + dx / 2, y + dy / 2))
            return
        step = 3 ** (n - 1)
        peano(n - 1, x, y, dx, dy, sign)
        peano(n - 1, x + step * dx, y + step * dy, dx, dy, -sign)
        peano(n - 1, x + 2 * step * dx, y + 2 * step * dy, dx, dy, sign)

        peano(n - 1, x + 2 * step * dx, y + 2 * step * dy, sign * dy, -sign * dx, sign)
        peano(n - 1, x + step * dx, y + step * dy, sign * dy, -sign * dx, -sign)
        peano(n - 1, x, y, sign * dy, -sign * dx, sign)

        peano(n - 1, x, y, -dx, -dy, sign)
        peano(n - 1, x + step * dx, y + step * dy, -dx, -dy, -sign)
        peano(n - 1, x + 2 * step * dx, y + 2 * step * dy, -dx, -dy, sign)

    peano(order, x, y, size, 0, 1)
    return np.array(points)

pts = peano_curve(3, 0, 0, 1)

plt.figure(figsize=(10, 10))
plt.plot(pts[:, 0], pts[:, 1], 'b-', linewidth=0.3)
plt.title('Peano Curve (order 3)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/peano.png", dpi=200)
print("Saved peano.png")
