import math
import matplotlib.pyplot as plt
from mohr_solver import mohr


def plotCircleOnly(sigma_x, sigma_y, tau_xy, theta_deg=0.0):
    # call mohr solver to get center, radius, and principal stresses
    res = mohr(sigma_x, sigma_y, tau_xy, theta_deg)
    c = float(res["c"])
    r = float(res["R"])
    s1 = float(res["s1"])
    s2 = float(res["s2"])

    # create a square figure so the circle looks right
    fig, ax = plt.subplots(figsize=(6, 6))

    # draw horizontal and vertical axes through 0
    ax.axhline(0.0, color="gray", linewidth=0.8)
    ax.axvline(0.0, color="gray", linewidth=0.8)

    # draw the circle by looping over angles from 0 to 360 degrees
    circle_x = []
    circle_y = []
    for deg in range(0, 361):
        rad = math.radians(deg)
        x = c + r * math.cos(rad)
        y = r * math.sin(rad)
        circle_x.append(x)
        circle_y.append(y)

    ax.plot(circle_x, circle_y, linewidth=2.0)

    # plot center and principal stress points one by one
    ax.plot(c, 0.0, "ko")
    ax.plot(s1, 0.0, "ro")
    ax.plot(s2, 0.0, "bo")

    # add text labels near each point
    offset = max(r * 0.08, 2.0)
    ax.text(c, -offset, f"C ({c:.1f}, 0)", ha="center", va="top")
    ax.text(s1, offset, f"s1={s1:.1f}", ha="center", va="bottom")
    ax.text(s2, offset, f"s2={s2:.1f}", ha="center", va="bottom")

    # set axis limits with padding and equal aspect ratio
    pad = max(r * 0.3, 10.0)
    ax.set_xlim(c - r - pad, c + r + pad)
    ax.set_ylim(-r - pad, r + pad)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("Normal Stress σ (MPa)")
    ax.set_ylabel("Shear Stress τ (MPa)")
    ax.set_title("Mohr's Circle")
    ax.grid(True, linestyle=":", alpha=0.5)

    plt.tight_layout()
    return fig


if __name__ == "__main__":
    plotCircleOnly(80, -20, 30, 30)
    plt.show()