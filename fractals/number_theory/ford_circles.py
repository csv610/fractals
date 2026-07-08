import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def farey_sequence(n):
    farey = [(0, 1)]
    a, b, c, d = 0, 1, 1, n
    while c <= n:
        k = (n + b) // d
        a, b, c, d = c, d, k * c - a, k * d - b
        farey.append((a, b))
    return farey

def ford_circles(n=100, x_min=0, x_max=1):
    farey = farey_sequence(n)
    circles = []
    for p, q in farey:
        if q > 0:
            x = p / q
            r = 1 / (2 * q * q)
            if x_min <= x <= x_max:
                circles.append((x, r, r))
    return circles

circles = ford_circles(60)

plt.figure(figsize=(14, 4))
for x, y, r in circles:
    circle = plt.Circle((x, y), r, color='steelblue', fill=False, linewidth=0.5)
    plt.gca().add_patch(circle)
plt.title('Ford Circles (Farey Fractions)')
plt.xlim(0, 1)
plt.ylim(0, 0.5)
plt.gca().set_aspect('equal')
plt.tight_layout()
plt.savefig("images/ford_circles.png", dpi=200)
print("Saved ford_circles.png")
