import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def sierpinski_carpet(order=5):
    size = 3 ** order
    carpet = np.ones((size, size), dtype=bool)

    def carve(o, l):
        if l == 0:
            return
        step = 3 ** (l - 1)
        ox, oy = o
        carpet[ox + step : ox + 2 * step, oy + step : oy + 2 * step] = False
        for i in range(3):
            for j in range(3):
                if i != 1 or j != 1:
                    carve((ox + i * step, oy + j * step), l - 1)

    carve((0, 0), order)
    return carpet

carpet = sierpinski_carpet(5)

plt.figure(figsize=(10, 10))
plt.imshow(carpet, cmap='gray', interpolation='none')
plt.title('Sierpiński Carpet (order 5)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/sierpinski_carpet.png", dpi=200)
print("Saved sierpinski_carpet.png")
