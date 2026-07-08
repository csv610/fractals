import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def quaternion_julia_slice(res=800, c=-0.7+0.27j, max_iter=50, slice_dim='w', slice_val=0,
                           x_min=-1.5, x_max=1.5, y_min=-1.5, y_max=1.5):
    x = np.linspace(x_min, x_max, res)
    y = np.linspace(y_min, y_max, res)
    X, Y = np.meshgrid(x, y)
    zx, zy = X, Y
    zw = np.full_like(X, slice_val)
    zz = np.zeros_like(X)
    div = np.full(X.shape, max_iter, dtype=int)

    cr, ci = np.real(c), np.imag(c)

    for i in range(max_iter):
        nx = zx*zx - zy*zy - zz*zz - zw*zw + cr
        ny = 2*zx*zy + ci
        nz = 2*zx*zz
        nw = 2*zx*zw
        zx, zy, zz, zw = nx, ny, nz, nw
        r2 = zx*zx + zy*zy + zz*zz + zw*zw
        diverged = r2 > 4
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i

    return div

img = quaternion_julia_slice()

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='inferno', extent=[-1.5, 1.5, -1.5, 1.5])
plt.title('Quaternion Julia Slice (c=-0.7+0.27i, w=0)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/quaternion_julia.png", dpi=200)
print("Saved quaternion_julia.png")
