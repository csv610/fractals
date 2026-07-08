import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def moore_curve(order=5):
    seq = ['L', 'F', 'L', '+', 'F', '+', 'L', 'F', 'L']
    for _ in range(order):
        new = []
        for c in seq:
            if c == 'L':
                new.extend(['+', 'R', 'F', '-', 'L', 'F', 'L', '-', 'F', 'R', '+'])
            elif c == 'R':
                new.extend(['-', 'L', 'F', '+', 'R', 'F', 'R', '+', 'F', 'L', '-'])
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
            a = (a + 90) % 360
        elif c == '-':
            a = (a - 90) % 360

    return np.array(xs), np.array(ys)

xs, ys = moore_curve(5)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Moore Curve (order 5)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/moore.png", dpi=200)
print("Saved moore.png")
