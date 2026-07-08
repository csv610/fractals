import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def terdragon(order=8):
    seq = ['F']
    for _ in range(order):
        new = []
        for c in seq:
            if c == 'F':
                new.extend(['F', '+', 'F', '-', 'F'])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    a = 0
    for c in seq:
        if c == 'F':
            x += np.cos(np.radians(a))
            y += np.sin(np.radians(a))
            xs.append(x)
            ys.append(y)
        elif c == '+':
            a = (a + 120) % 360
        elif c == '-':
            a = (a - 120) % 360

    return np.array(xs), np.array(ys)

xs, ys = terdragon(8)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.3)
plt.title('Terdragon Curve (order 8)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/terdragon.png", dpi=200)
print("Saved terdragon.png")
