import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def magnet(h=800, w=1000, max_iter=256, x_min=-2, x_max=2, y_min=-2, y_max=2):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = ((Z**2 + C - 1) / (2 * Z + C - 2)) ** 2
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2
        Z[np.isnan(Z)] = 2

    return div

img = magnet()

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='inferno', extent=[-2, 2, -2, 2])
plt.title('Magnet Fractal (Type 1)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/magnet.png", dpi=200)
print("Saved magnet.png")
