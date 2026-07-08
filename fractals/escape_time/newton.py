import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def newton_fractal(h=800, w=1000, max_iter=50, x_min=-2, x_max=2, y_min=-2, y_max=2):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y

    roots = np.array([1, -0.5 + 0.866j, -0.5 - 0.866j])
    idx = np.zeros(Z.shape, dtype=int)

    for i in range(max_iter):
        Z = Z - (Z**3 - 1) / (3 * Z**2)
        Z[np.isnan(Z)] = 0

    for k, r in enumerate(roots):
        mask = np.abs(Z - r) < 0.01
        idx[mask] = k + 1

    return idx

img = newton_fractal()
cmap = plt.cm.colors.ListedColormap(['black', 'red', 'lime', 'blue'])

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap=cmap, interpolation='none', extent=[-2, 2, -2, 2])
plt.title('Newton Fractal ($z^3 - 1 = 0$)')
plt.xlabel('Re')
plt.ylabel('Im')
plt.tight_layout()
plt.savefig("images/newton.png", dpi=200)
print("Saved newton.png")
