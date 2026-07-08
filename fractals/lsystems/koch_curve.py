import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def koch_curve(order=6):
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
    angle = 0
    for c in seq:
        if c == 'F':
            x += np.cos(np.radians(angle))
            y += np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == '+':
            angle = (angle + 60) % 360
        elif c == '-':
            angle = (angle - 60) % 360

    return np.array(xs), np.array(ys)

xs, ys = koch_curve(6)

plt.figure(figsize=(12, 4))
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Koch Curve (order 6)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/koch_curve.png", dpi=200)
print("Saved koch_curve.png")
