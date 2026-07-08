import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def multibrot(h=400, w=500, max_iter=256, power=3, x_min=-1.5, x_max=1.5, y_min=-1.5, y_max=1.5):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=int)
    for i in range(max_iter):
        Z = Z ** power + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i
        Z[diverged] = 2
    return div

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
for ax, p in zip(axes.flat, [2, 3, 4, 5, 6, 8]):
    img = multibrot(power=p)
    ax.imshow(img, cmap='inferno', extent=[-1.5, 1.5, -1.5, 1.5])
    ax.set_title(f'z^{p} + c')
    ax.axis('off')
plt.tight_layout()
plt.savefig("images/multibrot.png", dpi=200)
print("Saved multibrot.png")
