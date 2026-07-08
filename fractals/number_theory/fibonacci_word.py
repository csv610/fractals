import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def fibonacci_word_fractal(iterations=15, segment_length=5):
    s = '0'
    t = '01'
    for _ in range(iterations):
        s, t = t, t + s
    word = s

    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    direction = 0
    turn = 90

    for c in word:
        if c == '0':
            x += segment_length * np.cos(np.radians(direction))
            y += segment_length * np.sin(np.radians(direction))
            xs.append(x)
            ys.append(y)
        elif c == '1':
            direction = (direction + turn) % 360
            turn = -turn

    return np.array(xs), np.array(ys)

xs, ys = fibonacci_word_fractal(15)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Fibonacci Word Fractal')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/fibonacci_word.png", dpi=200)
print("Saved fibonacci_word.png")
