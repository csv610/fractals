import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def double_pendulum(L1=1, L2=1, m1=1, m2=1, g=9.81, th1_0=np.radians(120),
                    th2_0=np.radians(0), dt=0.01, n=30000):
    th1, th2 = th1_0, th2_0
    w1, w2 = 0.0, 0.0
    xs, ys = [], []

    for _ in range(n):
        c = np.cos(th1 - th2)
        s = np.sin(th1 - th2)
        den = 2 * m1 + m2 - m2 * np.cos(2 * th1 - 2 * th2)

        a1 = (-g * (2 * m1 + m2) * np.sin(th1) - m2 * g * np.sin(th1 - 2 * th2)
              - 2 * s * m2 * (w2 * w2 * L2 + w1 * w1 * L1 * c)) / (L1 * den)

        a2 = (2 * s * (w1 * w1 * L1 * (m1 + m2) + g * (m1 + m2) * np.cos(th1)
                       + w2 * w2 * L2 * m2 * c)) / (L2 * den)

        w1 += a1 * dt
        w2 += a2 * dt
        th1 += w1 * dt
        th2 += w2 * dt

        x = L1 * np.sin(th1) + L2 * np.sin(th2)
        y = -L1 * np.cos(th1) - L2 * np.cos(th2)
        xs.append(x)
        ys.append(y)

    return np.array(xs), np.array(ys)

xs, ys = double_pendulum()

plt.figure(figsize=(10, 10))
plt.plot(xs, ys, 'b-', linewidth=0.5)
plt.title('Double Pendulum Trajectory (Chaotic)')
plt.axis('equal')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/pendulum.png", dpi=200)
print("Saved pendulum.png")
