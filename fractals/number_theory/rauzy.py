import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def rauzy_fractal(iterations=12):
    a, b, c = '0', '01', '0102'
    for _ in range(iterations):
        a, b, c = b, c, c + b + a
    word = c

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    direction = 0
    step = 3.0

    for ch in word:
        if ch == '0':
            x += step * np.cos(np.radians(direction))
            y += step * np.sin(np.radians(direction))
            xs.append(x)
            ys.append(y)
        elif ch == '1':
            direction = (direction + 120) % 360
        elif ch == '2':
            direction = (direction - 120) % 360

    return np.array(xs), np.array(ys)

xs, ys = rauzy_fractal(12)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.3)
plt.title('Rauzy Fractal (Tribonacci Word)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/rauzy.png", dpi=200)
print("Saved rauzy.png")
