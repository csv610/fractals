import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def stern_brocot_tree(order=7):
    def mediant(a, b, c, d):
        return a + c, b + d

    lines = []

    def draw(l, r, x, y, width, depth):
        if depth >= order:
            return
        a, b = l
        c, d = r
        m_n, m_d = mediant(a, b, c, d)
        nx = a / b + (c / d - a / b) * 0.5
        ny = y - 1
        lines.append(((x, y), (nx, ny)))
        draw(l, (m_n, m_d), a / b, y - 1, width / 2, depth + 1)
        draw((m_n, m_d), r, m_n / m_d, y - 1, width / 2, depth + 1)

    draw((0, 1), (1, 1), 0.5, 0, 1, 0)
    return lines

lines = stern_brocot_tree(7)

plt.figure(figsize=(12, 8))
for (x1, y1), (x2, y2) in lines:
    plt.plot([x1, x2], [y1, y2], 'b-', linewidth=0.5)
plt.title('Stern-Brocot Tree')
plt.axis('off')
plt.tight_layout()
plt.savefig("images/stern_brocot.png", dpi=200)
print("Saved stern_brocot.png")
