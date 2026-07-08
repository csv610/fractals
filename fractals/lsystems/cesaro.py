import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def cesaro_curve(order=6, angle=85):
    seq = ['F']
    for _ in range(order):
        new = []
        for c in seq:
            if c == 'F':
                new.extend(['F', '-', 'F', '+', '+', 'F', '-', 'F'])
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
            a = (a + angle) % 360
        elif c == '-':
            a = (a - angle) % 360

    return np.array(xs), np.array(ys)

xs, ys = cesaro_curve(6, 85)

plt.figure(figsize=(10, 8))
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title(f'Cesàro Curve (order 6, angle 85°)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/cesaro.png", dpi=200)
print("Saved cesaro.png")
