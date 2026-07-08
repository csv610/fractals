import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def gosper_curve(order=4):
    seq = ['A']
    for _ in range(order):
        new = []
        for c in seq:
            if c == 'A':
                new.extend(['A', '-', 'B', '-', '-', 'B', '+', 'A', '+', '+', 'A', 'A', '+', 'B', '-'])
            elif c == 'B':
                new.extend(['+', 'A', '-', 'B', 'B', '-', '-', 'B', '-', 'A', '+', '+', 'A', '+', 'B'])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    for c in seq:
        if c in ('A', 'B'):
            x += np.cos(np.radians(angle))
            y += np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == '+':
            angle = (angle + 60) % 360
        elif c == '-':
            angle = (angle - 60) % 360

    return np.array(xs), np.array(ys)

xs, ys = gosper_curve(4)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.3)
plt.title('Gosper Curve (Flowsnake, order 4)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/gosper.png", dpi=200)
print("Saved gosper.png")
