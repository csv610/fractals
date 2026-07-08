import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def mandelbox_slice(res=800, max_iter=50, scale=2, z_slice=0, x_min=-2, x_max=2, y_min=-2, y_max=2):
    x = np.linspace(x_min, x_max, res)
    y = np.linspace(y_min, y_max, res)
    X, Y = np.meshgrid(x, y)
    cx, cy = X, Y
    zx, zy, zz = X, Y, np.full_like(X, z_slice)
    div = np.full(X.shape, max_iter, dtype=int)
    fixed_radius = 1
    min_radius = 0.5

    for i in range(max_iter):
        zx = np.where(zx > 1, 2 - zx, np.where(zx < -1, -2 - zx, zx))
        zy = np.where(zy > 1, 2 - zy, np.where(zy < -1, -2 - zy, zy))
        zz = np.where(zz > 1, 2 - zz, np.where(zz < -1, -2 - zz, zz))
        r2 = np.maximum(zx**2 + zy**2 + zz**2, 1e-10)
        m = np.where(r2 < min_radius**2, 4, np.where(r2 < fixed_radius**2, 1 / r2, 1))
        zx *= m * scale
        zy *= m * scale
        zz *= m * scale
        zx += cx
        zy += cy
        diverged = r2 > 4
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i

    return div

img = mandelbox_slice()

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='inferno', extent=[-2, 2, -2, 2])
plt.title('Mandelbox (z=0 slice, scale=2)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/mandelbox.png", dpi=200)
print("Saved mandelbox.png")
