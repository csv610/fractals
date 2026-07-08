import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def mandelbrot(h, w, max_iter=256, x_min=-2.5, x_max=1.5, y_min=-2, y_max=2):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = Z * Z + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2

    return div

img = mandelbrot(2000, 3000, max_iter=512)

edges = np.zeros_like(img, dtype=bool)
edges[1:, :] |= img[1:, :] != img[:-1, :]
edges[:-1, :] |= img[1:, :] != img[:-1, :]
edges[:, 1:] |= img[:, 1:] != img[:, :-1]
edges[:, :-1] |= img[:, 1:] != img[:, :-1]

plt.figure(figsize=(12, 8))
plt.imshow(edges, cmap='binary', extent=[-2.5, 1.5, -2, 2])
plt.title('Boundary of the Mandelbrot Set')
plt.xlabel('Re')
plt.ylabel('Im')
plt.tight_layout()
plt.savefig("images/mandelbrot_boundary.png", dpi=200)
print("Saved mandelbrot_boundary.png")
