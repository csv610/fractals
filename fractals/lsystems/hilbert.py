import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def hilbert_curve(order=5):
    seq = ['L']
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
    angle = 0
    for c in seq:
        if c == 'F':
            x += np.cos(np.radians(angle))
            y += np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == '+':
            angle = (angle + 90) % 360
        elif c == '-':
            angle = (angle - 90) % 360

    return np.array(xs), np.array(ys)

xs, ys = hilbert_curve(5)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Hilbert Curve (order 5)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/hilbert.png", dpi=200)
print("Saved hilbert.png")
