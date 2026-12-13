import matplotlib.pyplot as plt
import numpy as np
from mohr_solver import mohr

SIGMA_MAX, TAU_MAX = 200, 150
START = dict(sx=60, sy=-20, txy=30)

BG, FG = "#0f1117", "#e6e6e6"
C_CIRCLE, C_PT, C_PRIN, C_SHEAR = "#4cc9f0", "#f72585", "#ffd166", "#06d6a0"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "axes.edgecolor": FG,
    "axes.labelcolor": FG,
    "text.color": FG,
    "xtick.color": FG,
    "ytick.color": FG,
    "font.size": 12,
})

fig = plt.figure(figsize=(14, 7.5))
ax = fig.add_axes([0.06, 0.28, 0.50, 0.66])
ax_el = fig.add_axes([0.58, 0.36, 0.40, 0.58])
ax_el.axis("off")
ax_txt = fig.add_axes([0.60, 0.20, 0.38, 0.14])
ax_txt.axis("off")


def draw_circle_preview(sx, sy, txy, theta=0.0):
    m = mohr(sx, sy, txy, theta)
    c, R = m["c"], m["R"]

    ax.clear()
    angles = np.linspace(0.0, 2.0 * np.pi, 400)
    ax.plot(c + R * np.cos(angles), R * np.sin(angles), color=C_CIRCLE, lw=2.5)
    ax.axhline(0.0, color=FG, lw=0.8)
    ax.axvline(0.0, color=FG, lw=0.8)

    # Original x-face and y-face reference points on Mohr's circle
    ax.plot([sx, sy], [txy, -txy], "--", color="#888")
    ax.plot(sx, txy, "o", color="#888")
    ax.text(sx, txy, "  A (x-face)", color="#aaa", va="bottom")
    ax.plot(sy, -txy, "o", color="#888")
    ax.text(sy, -txy, "  B (y-face)", color="#aaa", va="top")

    # Principal stresses and max-shear points
    ax.plot([m["s1"], m["s2"]], [0.0, 0.0], "s", color=C_PRIN, ms=9)
    ax.text(m["s1"], 0.0, "  σ1", color=C_PRIN, va="bottom")
    ax.text(m["s2"], 0.0, "σ2  ", color=C_PRIN, va="bottom", ha="right")
    ax.plot([c, c], [R, -R], "^", color=C_SHEAR, ms=9)
    ax.plot(c, 0.0, "+", color=FG, ms=12)

    lim = max(abs(c) + R, R) * 1.25 + 5.0
    ax.set_xlim(c - lim, c + lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.invert_yaxis()  # Display convention: +tau downward
    ax.set_xlabel("Normal stress σ (MPa)")
    ax.set_ylabel("Shear stress τ (MPa)   ↓ positive")
    ax.set_title("Mohr's Circle")
    ax.grid(alpha=0.15)


if __name__ == "__main__":
    draw_circle_preview(START["sx"], START["sy"], START["txy"], theta=0.0)
    plt.show()