import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def lyapunov(res=500, seq='AB', n_iter=500, discard=100):
    A_min, A_max = 2, 4
    B_min, B_max = 2, 4
    A_vals = np.linspace(A_min, A_max, res)
    B_vals = np.linspace(B_min, B_max, res)
    AA, BB = np.meshgrid(A_vals, B_vals)
    lyap = np.zeros_like(AA)
    n_seq = len(seq)

    for i in range(res):
        for j in range(res):
            x = 0.5
            r_vals = np.array([AA[i, j] if s == 'A' else BB[i, j] for s in seq])
            ly = 0
            for k in range(n_iter + discard):
                r = r_vals[k % n_seq]
                x = r * x * (1 - x)
                if k >= discard:
                    ly += np.log(np.abs(r * (1 - 2 * x)))
            lyap[i, j] = ly / n_iter

    return lyap

img = lyapunov()

plt.figure(figsize=(10, 8))
plt.imshow(img, cmap='seismic', aspect='auto', extent=[2, 4, 2, 4])
plt.colorbar(label='Lyapunov exponent')
plt.title('Lyapunov Fractal (sequence: AB)')
plt.xlabel('A')
plt.ylabel('B')
plt.tight_layout()
plt.savefig("images/lyapunov.png", dpi=200)
print("Saved lyapunov.png")
