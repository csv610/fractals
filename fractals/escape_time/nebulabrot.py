import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def nebulabrot(samples=2000000, res=500, x_min=-2, x_max=2, y_min=-2, y_max=2):
    hist = [np.zeros((res, res), dtype=np.float64) for _ in range(3)]
    bands = [(0, 20), (20, 100), (100, 500)]

    for _ in range(samples // 2):
        cx = np.random.uniform(-2, 2)
        cy = np.random.uniform(-2, 2)
        zx, zy = 0.0, 0.0
        orbit = []
        for i in range(500):
            zx2, zy2 = zx * zx, zy * zy
            if zx2 + zy2 > 4:
                for ox, oy in orbit:
                    ix = int((ox - x_min) / (x_max - x_min) * res)
                    iy = int((oy - y_min) / (y_max - y_min) * res)
                    if 0 <= ix < res and 0 <= iy < res:
                        for b, (lo, hi) in enumerate(bands):
                            if lo <= len(orbit) < hi:
                                hist[b][iy, ix] += 1
                break
            zy = 2 * zx * zy + cy
            zx = zx2 - zy2 + cx
            orbit.append((zx, zy))

    rgb = np.zeros((res, res, 3))
    for b in range(3):
        h = np.log1p(hist[b])
        h = h / np.max(h) if np.max(h) > 0 else h
        rgb[:, :, b] = h
    return rgb

img = nebulabrot(2000000)

plt.figure(figsize=(10, 10))
plt.imshow(img, extent=[-2, 2, -2, 2])
plt.title('Nebulabrot')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/nebulabrot.png", dpi=200)
print("Saved nebulabrot.png")
