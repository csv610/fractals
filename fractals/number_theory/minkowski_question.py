import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def minkowski_question(x, iterations=20):
    result = np.zeros_like(x)
    for i, val in np.ndenumerate(x):
        if val < 0 or val > 1:
            result[i] = val
            continue
        p, q = int(val * (2 ** iterations)), 2 ** iterations
        p = int(val * (2 ** iterations))
        if p > 2 ** iterations:
            p = 2 ** iterations
        a, b, c, d = 0, 1, 1, 0
        for k in range(iterations - 1, -1, -1):
            bit = (p >> k) & 1
            if bit == 1:
                a, b = a + c, b + d
            else:
                c, d = a + c, b + d
        if b + d > 0:
            result[i] = (a + c) / (b + d)
        else:
            result[i] = val
    return result

x = np.linspace(0, 1, 10000)
y = minkowski_question(x)

plt.figure(figsize=(12, 6))
plt.plot(x, y, 'b-', linewidth=1)
plt.title("Minkowski Question-Mark Function ?(x)")
plt.xlabel('x')
plt.ylabel('?(x)')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("images/minkowski_question.png", dpi=200)
print("Saved minkowski_question.png")
