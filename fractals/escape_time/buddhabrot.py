import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def buddhabrot(samples=2000000, max_iter=200, res=500, x_min=-2, x_max=2, y_min=-2, y_max=2):
    hist = np.zeros((res, res), dtype=np.float64)

    for _ in range(samples // 2):
        cx = np.random.uniform(-2, 2)
        cy = np.random.uniform(-2, 2)
        zx, zy = 0.0, 0.0
        orbit = []
        for i in range(max_iter):
            zx2, zy2 = zx * zx, zy * zy
            if zx2 + zy2 > 4:
                for ox, oy in orbit:
                    ix = int((ox - x_min) / (x_max - x_min) * res)
                    iy = int((oy - y_min) / (y_max - y_min) * res)
                    if 0 <= ix < res and 0 <= iy < res:
                        hist[iy, ix] += 1
                break
            zy = 2 * zx * zy + cy
            zx = zx2 - zy2 + cx
            orbit.append((zx, zy))

    hist = np.log1p(hist)
    hist = np.maximum(hist, 0)
    return hist

img = buddhabrot(2000000)

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='inferno', extent=[-2, 2, -2, 2])
plt.title('Buddhabrot')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/buddhabrot.png", dpi=200)
print("Saved buddhabrot.png")
