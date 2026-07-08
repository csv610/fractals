import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def biomorph(h=800, w=1000, max_iter=100, threshold=10):
    x = np.linspace(-2, 2, w)
    y = np.linspace(-2, 2, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = Z * Z + C
        diverged = (np.abs(Z.real) > threshold) & (np.abs(Z.imag) > threshold)
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 0

    return div, X, Y

img, X, Y = biomorph()

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='inferno', extent=[-2, 2, -2, 2])
plt.title('Biomorph (Pickover Stalks)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/biomorph.png", dpi=200)
print("Saved biomorph.png")
