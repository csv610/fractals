import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def nova_fractal(h=800, w=1000, max_iter=50, x_min=-2, x_max=2, y_min=-2, y_max=2):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.ones_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z2 = Z - (Z**3 - 1) / (3 * Z**2) + C
        diff = np.abs(Z2 - Z)
        Z = Z2
        converged = diff < 1e-6
        div_changed = converged & (div == max_iter)
        div[div_changed] = i
        Z[converged | np.isnan(Z)] = 1

    return div

img = nova_fractal()

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='viridis', extent=[-2, 2, -2, 2])
plt.title('Nova Fractal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/nova.png", dpi=200)
print("Saved nova.png")
