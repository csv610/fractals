import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def ising_metropolis(size=100, n_steps=50000, T=2.27):
    J = 1.0
    kb = 1.0
    beta = 1.0 / (kb * T)
    spins = np.random.choice([-1, 1], (size, size))

    for _ in range(n_steps):
        i = np.random.randint(0, size)
        j = np.random.randint(0, size)
        s = spins[i, j]
        ni = spins[(i + 1) % size, j] + spins[(i - 1) % size, j]
        nj = spins[i, (j + 1) % size] + spins[i, (j - 1) % size]
        dE = 2 * J * s * (ni + nj)
        if dE < 0 or np.random.random() < np.exp(-dE * beta):
            spins[i, j] = -s

    return spins

spins = ising_metropolis(100, 50000, 2.27)

plt.figure(figsize=(10, 10))
plt.imshow(spins, cmap='binary', interpolation='none')
plt.title('Ising Model (T=2.27, near critical)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/ising.png", dpi=200)
print("Saved ising.png")
