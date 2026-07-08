import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def farey_sunburst(n=80):
    lines = []
    for q in range(1, n + 1):
        for p in range(0, q + 1):
            theta = np.pi * p / q
            r = 1.0
            color_val = q / n
            lines.append((theta, r, color_val))
    return lines

data = farey_sunburst(80)

plt.figure(figsize=(10, 10))
ax = plt.subplot(111, projection='polar')
for theta, r, color_val in data:
    plt.plot([0, theta], [0, r], color=plt.cm.plasma(color_val), linewidth=0.3, alpha=0.5)
ax.set_title('Farey Sunburst', y=1.08)
ax.axis('off')
plt.tight_layout()
plt.savefig("images/farey_sunburst.png", dpi=200)
print("Saved farey_sunburst.png")
