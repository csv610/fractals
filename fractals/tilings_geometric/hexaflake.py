import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def hexaflake(order=5, size=729):
    grid = np.ones((size, size), dtype=bool)

    def draw_hex(o, cx, cy, r):
        if o == 0:
            return
        dr = r // 3
        # Center
        draw_hex(o - 1, cx, cy, dr)
        # 6 around
        for i in range(6):
            a = np.pi / 3 * i
            nx = int(cx + 2 * dr * np.cos(a))
            ny = int(cy + 2 * dr * np.sin(a))
            draw_hex(o - 1, nx, ny, dr)
        # Remove center-area (not a true hex but an approximation)
        grid[cx - dr:cx + dr, cy - dr:cy + dr] = False

    draw_hex(order, size // 2, size // 2, size // 2)
    return grid

grid = hexaflake(5)

plt.figure(figsize=(10, 10))
plt.imshow(grid, cmap='binary', interpolation='none')
plt.title('Hexaflake (order 5)')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/hexaflake.png", dpi=200)
print("Saved hexaflake.png")
