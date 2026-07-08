import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def thue_morse(n=512):
    seq = [0]
    while len(seq) < n:
        seq += [1 - x for x in seq]
    return seq[:n]

def thue_morse_fractal(n_terms=100000, step=3):
    seq = []
    for i in range(n_terms):
        seq.append(bin(i).count('1') % 2)

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    direction = 0
    for b in seq:
        if b == 0:
            x += step * np.cos(np.radians(direction))
            y += step * np.sin(np.radians(direction))
            xs.append(x)
            ys.append(y)
        else:
            direction = (direction + 90) % 360

    return np.array(xs), np.array(ys)

xs, ys = thue_morse_fractal(120000)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.3)
plt.title('Thue-Morse Fractal')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/thue_morse.png", dpi=200)
print("Saved thue_morse.png")
