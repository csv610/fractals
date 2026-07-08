import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def dragon_curve(iterations=12):
    seq = ['X']
    for _ in range(iterations):
        new_seq = []
        for c in seq:
            if c == 'X':
                new_seq.extend(['X', '+', 'Y', 'F', '+'])
            elif c == 'Y':
                new_seq.extend(['-', 'F', 'X', '-', 'Y'])
            else:
                new_seq.append(c)
        seq = new_seq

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

xs, ys = dragon_curve(12)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Dragon Curve')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/dragon.png", dpi=200)
print("Saved dragon.png")
