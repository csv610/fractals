import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def gray_scott(size=200, Du=0.16, Dv=0.08, F=0.035, k=0.065, n_steps=10000):
    u = np.ones((size, size), dtype=np.float64)
    v = np.zeros((size, size), dtype=np.float64)
    cx, cy = size // 2, size // 2
    u[cx - 10:cx + 10, cy - 10:cy + 10] = 0.5
    v[cx - 10:cx + 10, cy - 10:cy + 10] = 0.25

    for step in range(n_steps):
        lapl_u = (np.roll(u, 1, 0) + np.roll(u, -1, 0) +
                  np.roll(u, 1, 1) + np.roll(u, -1, 1) - 4 * u)
        lapl_v = (np.roll(v, 1, 0) + np.roll(v, -1, 0) +
                  np.roll(v, 1, 1) + np.roll(v, -1, 1) - 4 * v)
        uvv = u * v * v
        u += Du * lapl_u - uvv + F * (1 - u)
        v += Dv * lapl_v + uvv - (F + k) * v

    return v

v = gray_scott(200, 0.16, 0.08, 0.035, 0.065, 10000)

plt.figure(figsize=(10, 10))
plt.imshow(v, cmap='inferno', interpolation='bilinear')
plt.title('Gray-Scott Reaction-Diffusion')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/gray_scott.png", dpi=200)
print("Saved gray_scott.png")
