import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def ulam_spiral(n=200000):
    def is_prime(x):
        if x < 2:
            return False
        if x == 2:
            return True
        if x % 2 == 0:
            return False
        i = 3
        while i * i <= x:
            if x % i == 0:
                return False
            i += 2
        return True

    x, y = 0, 0
    dx, dy = 1, 0
    xs, ys = [], []
    step = 1
    step_count = 0
    turn_count = 0

    for num in range(1, n + 1):
        if is_prime(num):
            xs.append(x)
            ys.append(y)
        x += dx
        y += dy
        step_count += 1
        if step_count == step:
            step_count = 0
            turn_count += 1
            dx, dy = -dy, dx
            if turn_count % 2 == 0:
                step += 1

    return np.array(xs), np.array(ys)

xs, ys = ulam_spiral(200000)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, '.', markersize=0.5, color='steelblue')
plt.title('Ulam Spiral (n=200000)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/ulam_spiral.png", dpi=200)
print("Saved ulam_spiral.png")
