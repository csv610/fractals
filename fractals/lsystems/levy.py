import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def levy_c_curve(iterations=14):
    seq = ['F']
    for _ in range(iterations):
        new = []
        for c in seq:
            if c == 'F':
                new.extend(['+', 'F', '-', '-', 'F', '+'])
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
            angle = (angle + 45) % 360
        elif c == '-':
            angle = (angle - 45) % 360

    return np.array(xs), np.array(ys)

xs, ys = levy_c_curve(14)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.3)
plt.title('Lévy C Curve')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/levy.png", dpi=200)
print("Saved levy.png")
