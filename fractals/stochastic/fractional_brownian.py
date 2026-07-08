import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def fractional_brownian(n=10000, H=0.7):
    n_pow2 = 2 ** int(np.ceil(np.log2(n)))
    phases = np.random.uniform(0, 2 * np.pi, n_pow2 // 2 + 1)
    f = np.arange(n_pow2 // 2 + 1, dtype=float)
    f[0] = 1
    ampl = 0.5 * (f ** (-(H + 0.5)))
    ampl[0] = 0
    F = np.zeros(n_pow2, dtype=complex)
    F[0] = ampl[0] * np.exp(1j * phases[0])
    for i in range(1, n_pow2 // 2):
        F[i] = ampl[i] * np.exp(1j * phases[i])
        F[n_pow2 - i] = ampl[i] * np.exp(-1j * phases[i])
    if n_pow2 % 2 == 0:
        F[n_pow2 // 2] = ampl[n_pow2 // 2] * np.exp(1j * phases[n_pow2 // 2])
    series = np.fft.ifft(F).real
    series = series[:n]
    series = (series - series.min()) / (series.max() - series.min())
    return np.arange(n), series

x, y = fractional_brownian(10000, 0.7)

plt.figure(figsize=(12, 6))
plt.plot(x, y, 'b-', linewidth=0.5)
plt.title('Fractional Brownian Motion (H=0.7)')
plt.xlabel('t')
plt.ylabel('B_H(t)')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("images/fractional_brownian.png", dpi=200)
print("Saved fractional_brownian.png")
