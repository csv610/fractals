import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def weierstrass(x, a=0.5, b=3, n_terms=50):
    result = np.zeros_like(x)
    for n in range(n_terms):
        result += a**n * np.cos(b**n * np.pi * x)
    return result

x = np.linspace(-2, 2, 20000)
y = weierstrass(x)

plt.figure(figsize=(12, 6))
plt.plot(x, y, 'b-', linewidth=0.3)
plt.title('Weierstrass Function (a=0.5, b=3)')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("images/weierstrass.png", dpi=200)
print("Saved weierstrass.png")
