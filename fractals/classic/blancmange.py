import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def triangle_wave(x):
    return np.abs(x - np.round(x))

def blancmange(x, n_terms=20):
    result = np.zeros_like(x)
    for n in range(n_terms):
        result += triangle_wave(2**n * x) / (2**n)
    return result

x = np.linspace(0, 1, 10000)
y = blancmange(x)

plt.figure(figsize=(12, 6))
plt.plot(x, y, 'b-', linewidth=0.5)
plt.title('Blancmange Curve')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("images/blancmange.png", dpi=200)
print("Saved blancmange.png")
