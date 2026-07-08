import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def chaos_game_polygon(n=100000, sides=5, r=0.5):
    verts = np.array([[np.cos(2 * np.pi * k / sides),
                       np.sin(2 * np.pi * k / sides)] for k in range(sides)])
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    for _ in range(n):
        v = verts[np.random.randint(sides)]
        x = x + (v[0] - x) * r
        y = y + (v[1] - y) * r
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
for ax, side, ratio in zip(axes.flat, [3, 4, 5, 6, 7, 8], [0.5, 0.5, 0.618, 0.5, 0.5, 0.5]):
    if side == 5:
        ratio = 0.618
    xs, ys = chaos_game_polygon(50000, side, ratio)
    ax.plot(xs, ys, ',', markersize=0.1, color='steelblue')
    ax.set_title(f'{side}-gon (r={ratio})')
    ax.axis('equal')
    ax.axis('off')
plt.tight_layout()
plt.savefig("images/ifs_chaos_game_polygon.png", dpi=200)
print("Saved ifs_chaos_game_polygon.png")
