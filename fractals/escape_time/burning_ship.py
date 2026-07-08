import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def burning_ship(h=800, w=1000, max_iter=256, x_min=-2, x_max=1, y_min=-2, y_max=1):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)

    for i in range(max_iter):
        Z = (np.abs(Z.real) + 1j * np.abs(Z.imag)) ** 2 + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2

    return div

img = burning_ship()
plt.figure(figsize=(12, 10))
plt.imshow(img, cmap='hot', extent=[-2, 1, -2, 1])
plt.title('Burning Ship Fractal')
plt.xlabel('Re')
plt.ylabel('Im')
plt.tight_layout()
plt.savefig("images/burning_ship.png", dpi=200)
print("Saved burning_ship.png")
