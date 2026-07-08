import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def percolation(size=400, p=0.5927):
    grid = np.random.random((size, size)) < p
    labels = np.zeros((size, size), dtype=int)
    label = 1
    cluster_sizes = {}

    def flood_fill(i, j, l):
        stack = [(i, j)]
        while stack:
            x, y = stack.pop()
            if 0 <= x < size and 0 <= y < size and grid[x, y] and labels[x, y] == 0:
                labels[x, y] = l
                stack.extend([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)])

    for i in range(size):
        for j in range(size):
            if grid[i, j] and labels[i, j] == 0:
                flood_fill(i, j, label)
                label += 1

    return labels

labels = percolation(400)
img = labels % 20

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='tab20', interpolation='none')
plt.title(f'Percolation Clusters (p=0.5927)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/percolation.png", dpi=200)
print("Saved percolation.png")
