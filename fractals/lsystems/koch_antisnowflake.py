import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def koch_antisnowflake(order=5):
    seq = ['F', '+', '+', 'F', '+', '+', 'F']
    for _ in range(order):
        new = []
        for c in seq:
            if c == 'F':
                new.extend(['F', '+', 'F', '-', '-', 'F', '+', 'F'])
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
            a = (a + 60) % 360
        elif c == '-':
            a = (a - 60) % 360

    return np.array(xs), np.array(ys)

xs, ys = koch_antisnowflake(5)

plt.figure(figsize=(10, 10))
plt.fill(xs, ys, color='steelblue', alpha=0.5)
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Koch Antisnowflake (order 5)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/koch_antisnowflake.png", dpi=200)
print("Saved koch_antisnowflake.png")
