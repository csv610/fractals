import os, sys, time, math
os.environ["OPENBLAS_NUM_THREADS"] = "4"

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "images", "hq")
os.makedirs(OUT, exist_ok=True)

def timer(fn):
    def wrapped(*a, **kw):
        t0 = time.time()
        r = fn(*a, **kw)
        print(f"  [{time.time()-t0:.1f}s] {fn.__name__}")
        return r
    return wrapped

plt.ioff()


# ── Escape Time ──────────────────────────────────────────────

@timer
def hq_mandelbrot():
    h, w, max_iter = 4000, 6000, 2000
    x = np.linspace(-2.5, 1.5, w)
    y = np.linspace(-2, 2, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=np.float32)
    for i in range(max_iter):
        Z = Z * Z + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i + 1 - np.log2(np.log2(np.abs(Z[div_changed])))
        Z[diverged] = 2
    plt.figure(figsize=(24, 16))
    plt.imshow(div, cmap='inferno', extent=[-2.5, 1.5, -2, 2])
    plt.title('Mandelbrot Set (6000×4000)', fontsize=18)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, 'mandelbrot.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_julia():
    h, w, max_iter = 4000, 4000, 1000
    x = np.linspace(-1.5, 1.5, w)
    y = np.linspace(-1.5, 1.5, h)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    c = -0.7 + 0.27j
    div = np.full(Z.shape, max_iter, dtype=np.float32)
    for i in range(max_iter):
        Z = Z * Z + c
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i + 1 - np.log2(np.log2(np.abs(Z[div_changed])))
        Z[diverged] = 2
    plt.figure(figsize=(24, 24))
    plt.imshow(div, cmap='inferno', extent=[-1.5, 1.5, -1.5, 1.5])
    plt.title(f'Julia Set (c = {c})', fontsize=18)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, 'julia.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_burning_ship():
    h, w, max_iter = 3000, 4000, 1500
    x = np.linspace(-1.8, -1.2, w)
    y = np.linspace(-0.2, 0.8, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=np.float32)
    for i in range(max_iter):
        Z = (np.abs(Z.real) + 1j * np.abs(Z.imag)) ** 2 + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i + 1 - np.log2(np.log2(np.abs(Z[div_changed])))
        Z[diverged] = 2
    plt.figure(figsize=(24, 18))
    plt.imshow(div, cmap='hot', extent=[x.min(), x.max(), y.min(), y.max()])
    plt.title('Burning Ship Fractal (zoomed)', fontsize=18)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, 'burning_ship.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_newton():
    h, w, max_iter = 3000, 3000, 200
    x = np.linspace(-2, 2, w)
    y = np.linspace(-2, 2, h)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    roots = np.array([1, -0.5 + 0.866j, -0.5 - 0.866j])
    idx = np.zeros(Z.shape, dtype=np.float32)
    for i in range(max_iter):
        Z = Z - (Z**3 - 1) / (3 * Z**2)
        Z[np.isnan(Z) | np.isinf(Z)] = 0
    for k, r in enumerate(roots):
        mask = np.abs(Z - r) < 0.01
        idx[mask] = k + 1
    plt.figure(figsize=(24, 24))
    plt.imshow(idx, cmap='plasma', interpolation='bilinear', extent=[-2, 2, -2, 2])
    plt.title('Newton Fractal (z³ − 1 = 0)', fontsize=18)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, 'newton.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_tricorn():
    h, w, max_iter = 2500, 3000, 1000
    x = np.linspace(-2, 1, w)
    y = np.linspace(-2, 2, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div = np.full(C.shape, max_iter, dtype=np.float32)
    for i in range(max_iter):
        Z = np.conj(Z) ** 2 + C
        diverged = np.abs(Z) > 2
        div_changed = diverged & (div == max_iter)
        div[div_changed] = i + 1 - np.log2(np.log2(np.abs(Z[div_changed])))
        Z[diverged] = 2
    plt.figure(figsize=(24, 20))
    plt.imshow(div, cmap='inferno', extent=[-2, 1, -2, 2])
    plt.title('Tricorn (Mandelbar)', fontsize=18)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, 'tricorn.png'), dpi=300, bbox_inches='tight')
    plt.close()

# ── L‑Systems ────────────────────────────────────────────────

def lsystem(axiom, rules, angle, iterations, step=1):
    seq = list(axiom)
    for _ in range(iterations):
        new = []
        for c in seq:
            new.extend(rules.get(c, c))
        seq = new
    x, y = 0.0, 0.0
    xs, ys = [x], [y]
    a = 0.0
    for c in seq:
        if c == 'F':
            x += step * np.cos(np.radians(a))
            y += step * np.sin(np.radians(a))
            xs.append(x)
            ys.append(y)
        elif c == '+':
            a = (a + angle) % 360
        elif c == '-':
            a = (a - angle) % 360
    return np.array(xs), np.array(ys)

@timer
def hq_dragon():
    xs, ys = lsystem('FX', {'X': 'X+YF+', 'Y': '-FX-Y'}, 90, 14)
    plt.figure(figsize=(24, 24))
    plt.plot(xs, ys, 'b-', linewidth=0.2)
    plt.title('Dragon Curve (order 14)', fontsize=18)
    plt.axis('equal')
    plt.axis('off')
    plt.savefig(os.path.join(OUT, 'dragon.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_koch():
    xs, ys = lsystem('F++F++F', {'F': 'F-F++F-F'}, 60, 6)
    plt.figure(figsize=(24, 24))
    plt.fill(xs, ys, color='steelblue', alpha=0.4)
    plt.plot(xs, ys, 'b-', linewidth=0.3)
    plt.title('Koch Snowflake (order 6)', fontsize=18)
    plt.axis('equal')
    plt.axis('off')
    plt.savefig(os.path.join(OUT, 'koch.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_gosper():
    xs, ys = lsystem('A', {'A': 'A-B--B+A++AA+B-', 'B': '+A-BB--B-A++A+B'}, 60, 5)
    plt.figure(figsize=(24, 24))
    plt.plot(xs, ys, 'b-', linewidth=0.2)
    plt.title('Gosper Curve (order 5)', fontsize=18)
    plt.axis('equal')
    plt.axis('off')
    plt.savefig(os.path.join(OUT, 'gosper.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_hilbert():
    xs, ys = lsystem('L', {'L': '+RF-LFL-FR+', 'R': '-LF+RFR+FL-'}, 90, 6)
    plt.figure(figsize=(24, 24))
    plt.plot(xs, ys, 'b-', linewidth=0.3)
    plt.title('Hilbert Curve (order 6)', fontsize=18)
    plt.axis('equal')
    plt.axis('off')
    plt.savefig(os.path.join(OUT, 'hilbert.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_levy():
    xs, ys = lsystem('F', {'F': '+F--F+'}, 45, 16)
    plt.figure(figsize=(24, 24))
    plt.plot(xs, ys, 'b-', linewidth=0.2)
    plt.title('Lévy C Curve (order 16)', fontsize=18)
    plt.axis('equal')
    plt.axis('off')
    plt.savefig(os.path.join(OUT, 'levy.png'), dpi=300, bbox_inches='tight')
    plt.close()

# ── IFS ──────────────────────────────────────────────────────

@timer
def hq_barnsley_fern():
    n = 5000000
    x, y = 0.0, 0.0
    xs, ys = [], []
    for _ in range(n):
        r = np.random.random()
        if r < 0.01:
            x, y = 0.0, 0.16 * y
        elif r < 0.86:
            x, y = 0.85 * x + 0.04 * y, -0.04 * x + 0.85 * y + 1.6
        elif r < 0.93:
            x, y = 0.2 * x - 0.26 * y, 0.23 * x + 0.22 * y + 1.6
        else:
            x, y = -0.15 * x + 0.28 * y, 0.26 * x + 0.24 * y + 0.44
        xs.append(x)
        ys.append(y)
    plt.figure(figsize=(16, 24))
    plt.plot(xs, ys, ',', markersize=0.02, color='forestgreen')
    plt.title('Barnsley Fern (5M points)', fontsize=18)
    plt.axis('equal')
    plt.axis('off')
    plt.savefig(os.path.join(OUT, 'barnsley_fern.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_sierpinski():
    n = 2000000
    v = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
    p = np.array([0.0, 0.0])
    pts = np.zeros((n, 2))
    for i in range(n):
        p = (p + v[np.random.randint(3)]) / 2
        pts[i] = p
    plt.figure(figsize=(24, 20))
    plt.plot(pts[:, 0], pts[:, 1], '.', markersize=0.05, color='steelblue')
    plt.title('Sierpiński Triangle (2M points)', fontsize=18)
    plt.axis('equal')
    plt.axis('off')
    plt.savefig(os.path.join(OUT, 'sierpinski.png'), dpi=300, bbox_inches='tight')
    plt.close()

# ── Attractors ─────────────────────────────────────────────

@timer
def hq_lorenz():
    sigma, rho, beta, dt, n = 10, 28, 8/3, 0.01, 50000
    x, y, z = 1.0, 1.0, 1.0
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        x += (sigma * (y - x)) * dt
        y += (x * (rho - z) - y) * dt
        z += (x * y - beta * z) * dt
        xs.append(x); ys.append(y); zs.append(z)
    fig = plt.figure(figsize=(20, 18))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot(xs, ys, zs, linewidth=0.2, color='steelblue')
    ax.set_title('Lorenz Attractor', fontsize=18)
    ax.set_facecolor('black')
    fig.patch.set_facecolor('black')
    ax.xaxis.pane.fill = False; ax.yaxis.pane.fill = False; ax.zaxis.pane.fill = False
    plt.savefig(os.path.join(OUT, 'lorenz.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_thomas():
    b, dt, n = 0.18, 0.02, 50000
    x, y, z = 0.1, 0.1, 0.1
    xs, ys, zs = [x], [y], [z]
    for _ in range(n):
        x += (np.sin(y) - b * x) * dt
        y += (np.sin(z) - b * y) * dt
        z += (np.sin(x) - b * z) * dt
        xs.append(x); ys.append(y); zs.append(z)
    fig = plt.figure(figsize=(20, 18))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot(xs, ys, zs, linewidth=0.2, color='steelblue')
    ax.set_title("Thomas' Attractor", fontsize=18)
    ax.set_facecolor('black')
    fig.patch.set_facecolor('black')
    for a in [ax.xaxis, ax.yaxis, ax.zaxis]: a.pane.fill = False
    plt.savefig(os.path.join(OUT, 'thomas.png'), dpi=300, bbox_inches='tight')
    plt.close()

# ── Stochastic ─────────────────────────────────────────────

@timer
def hq_plasma():
    size, roughness = 513, 0.7
    grid = np.zeros((size, size))
    grid[0, 0] = np.random.random()
    grid[0, -1] = np.random.random()
    grid[-1, 0] = np.random.random()
    grid[-1, -1] = np.random.random()
    step = size - 1
    scale = roughness
    while step > 1:
        half = step // 2
        for i in range(0, size - 1, step):
            for j in range(0, size - 1, step):
                avg = (grid[i, j] + grid[i, j+step] + grid[i+step, j] + grid[i+step, j+step]) / 4
                grid[i+half, j+half] = avg + np.random.uniform(-1, 1) * scale
        for i in range(0, size, half):
            for j in range((i+half) % step, size, step):
                s, n = 0, 0
                for di, dj in [(-half, 0), (half, 0), (0, -half), (0, half)]:
                    ni, nj = i+di, j+dj
                    if 0 <= ni < size and 0 <= nj < size:
                        s += grid[ni, nj]; n += 1
                grid[i, j] = s / n + np.random.uniform(-1, 1) * scale
        step //= 2
        scale *= roughness
    grid = (grid - grid.min()) / (grid.max() - grid.min())
    plt.figure(figsize=(24, 24))
    plt.imshow(grid, cmap='terrain')
    plt.title('Fractal Terrain (Diamond-Square)', fontsize=18)
    plt.axis('off')
    plt.savefig(os.path.join(OUT, 'plasma.png'), dpi=300, bbox_inches='tight')
    plt.close()

# ── 3D ──────────────────────────────────────────────────────

@timer
def hq_menger():
    level = 4
    size = 3 ** level
    v = np.ones((size, size, size), dtype=bool)
    def carve(l, ox, oy, oz):
        if l == 0: return
        s = 3 ** (l - 1)
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if (i==1 and j==1) or (i==1 and k==1) or (j==1 and k==1):
                        if not (i==1 and j==1 and k==1):
                            v[ox+i*s:ox+(i+1)*s, oy+j*s:oy+(j+1)*s, oz+k*s:oz+(k+1)*s] = False
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if not ((i==1 and j==1) or (i==1 and k==1) or (j==1 and k==1)):
                        carve(l-1, ox+i*s, oy+j*s, oz+k*s)
    carve(level, 0, 0, 0)
    fig = plt.figure(figsize=(20, 20))
    ax = fig.add_subplot(111, projection='3d')
    ax.voxels(v, edgecolor='grey', linewidth=0.05, facecolor='steelblue', alpha=0.6)
    ax.set_title('Menger Sponge (level 4)', fontsize=18)
    ax.set_box_aspect((1, 1, 1))
    ax.axis('off')
    plt.savefig(os.path.join(OUT, 'menger.png'), dpi=300, bbox_inches='tight')
    plt.close()

# ── Classic ────────────────────────────────────────────────

@timer
def hq_weierstrass():
    x = np.linspace(-2, 2, 100000)
    y = np.zeros_like(x)
    a, b = 0.5, 3
    for n in range(80):
        y += a**n * np.cos(b**n * np.pi * x)
    plt.figure(figsize=(30, 10))
    plt.plot(x, y, 'b-', linewidth=0.15)
    plt.title('Weierstrass Function (a=0.5, b=3, 80 terms)', fontsize=18)
    plt.xlabel('x'); plt.ylabel('W(x)')
    plt.grid(alpha=0.2)
    plt.savefig(os.path.join(OUT, 'weierstrass.png'), dpi=300, bbox_inches='tight')
    plt.close()

@timer
def hq_logistic():
    rs = np.linspace(2.5, 4.0, 20000)
    xs, ys = [], []
    for r in rs:
        x = 0.5
        for _ in range(500):
            x = r * x * (1 - x)
        for _ in range(500):
            x = r * x * (1 - x)
            xs.append(r); ys.append(x)
    plt.figure(figsize=(30, 15))
    plt.plot(xs, ys, ',', markersize=0.02, color='steelblue')
    plt.title('Logistic Map Bifurcation Diagram', fontsize=18)
    plt.xlabel('r'); plt.ylabel('x')
    plt.savefig(os.path.join(OUT, 'logistic.png'), dpi=300, bbox_inches='tight')
    plt.close()


# ── Run ─────────────────────────────────────────────────────

ALL = [
    hq_mandelbrot, hq_julia, hq_burning_ship, hq_newton, hq_tricorn,
    hq_dragon, hq_koch, hq_gosper, hq_hilbert, hq_levy,
    hq_barnsley_fern, hq_sierpinski,
    hq_lorenz, hq_thomas,
    hq_plasma, hq_menger,
    hq_weierstrass, hq_logistic,
]

if __name__ == "__main__":
    total = len(ALL)
    t_start = time.time()
    for i, fn in enumerate(ALL, 1):
        print(f"\n[{i}/{total}] {fn.__name__}")
        try:
            fn()
        except Exception as e:
            print(f"  ERROR: {e}")
    print(f"\nDone in {time.time()-t_start:.0f}s — {total} HQ images saved to {OUT}")
