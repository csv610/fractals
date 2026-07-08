import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def sierpinski_arrowhead(order=7):
    seq = ['A']
    for _ in range(order):
        new = []
        for c in seq:
            if c == 'A':
                new.extend(['B', '-', 'A', '-', 'B'])
            elif c == 'B':
                new.extend(['A', '+', 'B', '+', 'A'])
            else:
                new.append(c)
        seq = new

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    for c in seq:
        if c in ('A', 'B'):
            step = 1.0
            x += step * np.cos(np.radians(angle))
            y += step * np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == '+':
            angle = (angle + 60) % 360
        elif c == '-':
            angle = (angle - 60) % 360

    return np.array(xs), np.array(ys)

xs, ys = sierpinski_arrowhead(7)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Sierpiński Arrowhead Curve (order 7)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/sierpinski_arrowhead.png", dpi=200)
print("Saved sierpinski_arrowhead.png")
