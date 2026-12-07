# A cantilever beam has a length of L = 4m fixed into a wall at the left end (x = 0), with a downward point load of P = 10kN acting at the free right end (x = 4m). Ignore the beam's own weight.

import matplotlib.pyplot as plt
import numpy as np

L = 4.0
P = 10.0
x = np.linspace(0.0, L, 200)

# Shear force V(x) = +10 kN (constant) and bending moment M(x) = -10*(4 - x) (hogging negative)
V = np.full_like(x, P)
M = P * (L - x)

fig, (ax_beam, ax_v, ax_m) = plt.subplots(3, 1, sharex=True, figsize=(7, 6.5))

# --- 1. Beam schematic (line + fixed support hatch + load arrow) ---
ax_beam.plot([0, L], [0, 0], color="black", linewidth=3)  # beam as a line
ax_beam.plot([0, 0], [-0.45, 0.45], color="black", linewidth=2.5)  # wall line at x = 0

for y in [-0.4, -0.25, -0.1, 0.05, 0.2, 0.35]:
    ax_beam.plot([-0.15, 0.0], [y - 0.1, y], color="black", linewidth=1)  # fixed hatch

ax_beam.annotate(
    f"P = {P:.0f} kN",
    xy=(L, 0),
    xytext=(L, 0.55),
    ha="center",
    color="crimson",
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color="crimson", lw=1.8),
)
ax_beam.set_ylim(-0.6, 0.9)
ax_beam.set_yticks([])
ax_beam.spines[["top", "right", "left", "bottom"]].set_visible(False)
ax_beam.set_title("Cantilever Beam, Shear Force V(x), and Bending Moment M(x)")

# --- 2. Shear Force Diagram V(x) ---
ax_v.plot(x, V, color="royalblue", linewidth=2)
ax_v.fill_between(x, V, 0, color="royalblue", alpha=0.15)
ax_v.axhline(0, color="black", linewidth=0.8)
ax_v.set_ylabel("V (kN)")
ax_v.set_ylim(-2, 14)
ax_v.grid(True)

# --- 3. Bending Moment Diagram M(x) (sagging/hogging convention: hogging negative) ---
ax_m.plot(x, M, color="crimson", linewidth=2)
ax_m.fill_between(x, M, 0, color="crimson", alpha=0.15)
ax_m.axhline(0, color="black", linewidth=0.8)
ax_m.set_ylabel("M (kN*m)")
ax_m.set_xlabel("x (m)")
ax_m.set_ylim(-15, 45)
ax_m.grid(True)

plt.tight_layout()
plt.show()