import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def paperfolding_sequence(n=15):
    seq = [1]
    for _ in range(n):
        new = []
        for i, v in enumerate(seq):
            new.append(v)
            if i % 2 == 0:
                new.append(1)
            else:
                new.append(0)
        seq = new
    return seq

def paperfolding_curve(n=15, step=1):
    seq = paperfolding_sequence(n)
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    direction = 0
    for b in seq:
        if b == 1:
            direction = (direction + 90) % 360
        else:
            direction = (direction - 90) % 360
        x += step * np.cos(np.radians(direction))
        y += step * np.sin(np.radians(direction))
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

xs, ys = paperfolding_curve(14)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.3)
plt.title('Paperfolding Curve (Dragon Curve variant)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/paperfolding.png", dpi=200)
print("Saved paperfolding.png")
