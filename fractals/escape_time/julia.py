import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def julia(h, w, c=-0.7 + 0.27j, max_iter=256, x_min=-1.5, x_max=1.5, y_min=-1.5, y_max=1.5):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    div = np.full(Z.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = Z * Z + c
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2

    return div

img = julia(1000, 1500)
plt.figure(figsize=(12, 8))
plt.imshow(img, cmap='inferno', extent=[-1.5, 1.5, -1.5, 1.5])
plt.colorbar(label='Iterations')
plt.title('Julia Set (c = -0.7 + 0.27i)')
plt.xlabel('Re')
plt.ylabel('Im')
plt.tight_layout()
plt.savefig("images/julia.png", dpi=200)
print("Saved julia.png")
