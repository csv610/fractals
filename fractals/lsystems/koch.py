import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def koch_snowflake(iterations=5):
    seq = ['F', '+', '+', 'F', '+', '+', 'F']

    for _ in range(iterations):
        new_seq = []
        for c in seq:
            if c == 'F':
                new_seq.extend(['F', '-', 'F', '+', '+', 'F', '-', 'F'])
            else:
                new_seq.append(c)
        seq = new_seq

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    angle = 0
    step = 1.0

    for c in seq:
        if c == 'F':
            x += step * np.cos(np.radians(angle))
            y += step * np.sin(np.radians(angle))
            xs.append(x)
            ys.append(y)
        elif c == '+':
            angle = (angle + 60) % 360
        elif c == '-':
            angle = (angle - 60) % 360

    return np.array(xs), np.array(ys)

xs, ys = koch_snowflake(5)

plt.figure(figsize=(10, 10))
plt.fill(xs, ys, color='steelblue', alpha=0.5)
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Koch Snowflake')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/koch.png", dpi=200)
print("Saved koch.png")
