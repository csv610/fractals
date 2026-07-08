import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def mandelbulb_slice(res=800, power=8, max_iter=50, z_slice=0, x_min=-1.5, x_max=1.5, y_min=-1.5, y_max=1.5):
    x = np.linspace(x_min, x_max, res)
    y = np.linspace(y_min, y_max, res)
    X, Y = np.meshgrid(x, y)
    c = X + 1j * Y
    zx, zy, zz = X, Y, np.full_like(X, z_slice)
    div = np.full(X.shape, max_iter, dtype=int)

    for i in range(max_iter):
        r = np.sqrt(zx**2 + zy**2 + zz**2)
        r = np.maximum(r, 1e-10)
        th = np.arccos(np.clip(zz / r, -1, 1))
        ph = np.arctan2(zy, zx)
        rn = r ** power
        zx = rn * np.sin(th * power) * np.cos(ph * power) + np.real(c)
        zy = rn * np.sin(th * power) * np.sin(ph * power) + np.imag(c)
        zz = rn * np.cos(th * power)
        diverged = r > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i

    return div

img = mandelbulb_slice()

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='inferno', extent=[-1.5, 1.5, -1.5, 1.5])
plt.title('Mandelbulb (power 8, z=0 slice)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/mandelbulb.png", dpi=200)
print("Saved mandelbulb.png")
