import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def cantor_set(iterations=8, x=0, y=0, length=1, height=0.1):
    intervals = [(x, y, length)]
    for _ in range(iterations):
        new_intervals = []
        for ix, iy, ilen in intervals:
            new_intervals.append((ix, iy - height * 2, ilen / 3))
            new_intervals.append((ix + 2 * ilen / 3, iy - height * 2, ilen / 3))
        intervals = new_intervals
    return intervals

intervals = cantor_set(8)

plt.figure(figsize=(12, 4))
for x, y, length in intervals:
    plt.fill([x, x + length, x + length, x], [y, y, y + 0.08, y + 0.08], color='steelblue')
plt.title('Cantor Set (level 8)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/cantor.png", dpi=200)
print("Saved cantor.png")
