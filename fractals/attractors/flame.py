import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def flame(n=300000, width=800, height=800, x_min=-2, x_max=2, y_min=-2, y_max=2):
    def var_linear(x, y):
        return x, y

    def var_sinusoidal(x, y):
        return np.sin(x), np.sin(y)

    def var_spherical(x, y):
        r2 = x * x + y * y
        if r2 < 1e-10:
            return 0.0, 0.0
        return x / r2, y / r2

    def var_swirl(x, y):
        r2 = x * x + y * y
        c, s = np.cos(r2), np.sin(r2)
        return x * c - y * s, x * s + y * c

    def var_petal(x, y):
        r = np.sqrt(x * x + y * y)
        return np.cos(y) * np.sin(x + r), np.sin(x) * np.cos(y + r)

    transforms = [
        (0.5, 0, 0, 0, 0.5, 0),
        (0.5, 0, 0.8, 0, 0.5, 0),
        (0.5, 0, -0.8, 0, 0.5, 0),
        (0.5, 0, 0, 0, 0.5, 0.8),
    ]
    variations = [var_linear, var_swirl, var_sinusoidal, var_petal]

    hist = np.zeros((height, width), dtype=np.float64)
    x, y = 0.0, 0.0

    for _ in range(n):
        a, b, c, d, e, f = transforms[np.random.randint(4)]
        x, y = a * x + b * y + c, d * x + e * y + f
        x, y = variations[np.random.randint(4)](x, y)
        if x_min <= x <= x_max and y_min <= y <= y_max:
            ix = int((x - x_min) / (x_max - x_min) * width)
            iy = int((y - y_min) / (y_max - y_min) * height)
            if 0 <= ix < width and 0 <= iy < height:
                hist[iy, ix] += 1

    hist = np.log1p(hist)
    return hist

img = flame()

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap='inferno', interpolation='bilinear')
plt.title('Fractal Flame')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/flame.png", dpi=200)
print("Saved flame.png")
