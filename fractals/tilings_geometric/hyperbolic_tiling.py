import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def moebius_reflect(z, a, b):
    T = (a * z - np.conj(b)) / (b * z - np.conj(a))
    T_bar = np.conj(T)
    return (b * T_bar - np.conj(a)) / (a * T_bar - np.conj(b))

def hyperbolic_tiling(p=7, q=3, rings=2):
    cosh_rho = np.cos(np.pi / p) / np.sin(np.pi / q)
    rho = np.arccosh(cosh_rho)
    r = np.tanh(rho / 2)

    cents = [np.exp(2j * np.pi * k / p) * r for k in range(p)]
    poly = cents.copy()
    polys = [poly]

    seen = {tuple(np.round(p, 6) for p in poly)}

    for _ in range(rings):
        new_polys = []
        for poly in polys:
            for i in range(p):
                a, b = poly[i], poly[(i + 1) % p]
                reflected = tuple(moebius_reflect(v, a, b) for v in poly)
                key = tuple(np.round(v, 6) for v in reflected)
                if key not in seen:
                    seen.add(key)
                    new_polys.append(list(reflected))
        polys = new_polys

    all_polys = polys
    # Rebuild from the first ring only
    cents = [np.exp(2j * np.pi * k / p) * r for k in range(p)]
    poly = cents.copy()
    all_verts = [poly]
    seen = {tuple(np.round(v, 6) for v in poly)}

    polys = [poly]
    for _ in range(rings):
        new_polys = []
        for poly in polys:
            for i in range(p):
                a, b = poly[i], poly[(i + 1) % p]
                reflected = [moebius_reflect(v, a, b) for v in poly]
                key = tuple(np.round(v, 6) for v in reflected)
                if key not in seen:
                    seen.add(key)
                    new_polys.append(reflected)
        polys = new_polys
        all_verts.extend(polys)

    return all_verts, p

polys, p = hyperbolic_tiling(7, 3, 2)

fig, ax = plt.subplots(figsize=(10, 10))
theta = np.linspace(0, 2 * np.pi, 200)
ax.plot(np.cos(theta), np.sin(theta), 'k-', linewidth=2)

for poly in polys:
    xy = np.array([(v.real, v.imag) for v in poly] + [(poly[0].real, poly[0].imag)])
    ax.plot(xy[:, 0], xy[:, 1], 'b-', linewidth=0.5)

ax.set_title(f'Hyperbolic Tiling (p={p}, q=3)')
ax.axis('equal')
ax.axis('off')
plt.tight_layout()
plt.savefig("images/hyperbolic_tiling.png", dpi=200)
print("Saved hyperbolic_tiling.png")
