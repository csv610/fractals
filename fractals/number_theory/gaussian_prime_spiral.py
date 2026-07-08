import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def gaussian_prime_spiral(limit=200):
    def is_gaussian_prime(a, b):
        if a == 0 and b == 0:
            return False
        if a == 0 or b == 0:
            p = abs(a) or abs(b)
            if p < 2:
                return False
            if p % 4 != 3:
                return False
            i = 3
            while i * i <= p:
                if p % i == 0:
                    return False
                i += 2
            return True
        norm = a * a + b * b
        if norm < 2:
            return False
        i = 2
        while i * i <= norm:
            if norm % i == 0:
                return False
            i += 1
        return True

    xs, ys = [], []
    for a in range(-limit, limit + 1):
        for b in range(-limit, limit + 1):
            if is_gaussian_prime(a, b):
                xs.append(a)
                ys.append(b)

    return np.array(xs), np.array(ys)

xs, ys = gaussian_prime_spiral(150)

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, '.', markersize=1, color='steelblue')
plt.title('Gaussian Primes (radius 150)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/gaussian_prime_spiral.png", dpi=200)
print("Saved gaussian_prime_spiral.png")
