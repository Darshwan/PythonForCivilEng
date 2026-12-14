import matplotlib.pyplot as plt
import numpy as np
from mohr_solver import mohr
from matplotlib.patches import Polygon
from matplotlib.widgets import Slider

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

def draw_element(m, theta, scale):
    """Draw the rotated stress element, normal/shear arrows, and axis labels."""
    ax_el.clear()
    ax_el.set_aspect("equal")
    ax_el.axis("off")
    ax_el.set_xlim(-3.3, 3.3)
    ax_el.set_ylim(-3.0, 3.0)

    th_rad = np.radians(theta)
    rot = np.array([
        [np.cos(th_rad), -np.sin(th_rad)],
        [np.sin(th_rad), np.cos(th_rad)],
    ])
    to_screen = lambda vec: rot @ np.asarray(vec, dtype=float)

    # Rotated square element from [-1, 1] x [-1, 1]
    square_pts = np.array([[-1.0, -1.0], [1.0, -1.0], [1.0, 1.0], [-1.0, 1.0]]) @ rot.T
    ax_el.add_patch(Polygon(square_pts, closed=True, fc="none", ec=C_CIRCLE, lw=2.5))

    def draw_arrow(p_start, p_end, color):
        ax_el.annotate(
            "",
            xy=to_screen(p_end),
            xytext=to_screen(p_start),
            arrowprops=dict(arrowstyle="-|>", color=color, lw=2.2, mutation_scale=14),
        )

    def arrow_len(val, lo=0.4, hi=1.3):
        ratio = min(abs(val) / scale, 1.0) if scale > 0 else 0.0
        return lo + (hi - lo) * ratio

    eps = 5e-3 * scale

    # Normal stresses on x' (axis=0) and y' (axis=1) faces
    for axis, val, col in ((0, m["sx_p"], C_PT), (1, m["sy_p"], C_PRIN)):
        if abs(val) < eps:
            continue
        length = arrow_len(val, lo=0.4, hi=1.3)
        for sign in (+1.0, -1.0):
            face = np.zeros(2)
            face[axis] = sign
            tip_out = face.copy()
            tip_out[axis] = sign * (1.0 + length)
            if val > 0:
                draw_arrow(face, tip_out, col)   # Tension: outward
            else:
                draw_arrow(tip_out, face, col)   # Compression: inward

        label_pt = np.zeros(2)
        label_pt[axis] = 1.0 + length + 0.35
        ax_el.text(*to_screen(label_pt), f"{val:.1f}", color=col, ha="center", va="center", fontsize=11)

    # Shear stresses on x' and y' faces
    tau_val = m["t_p"]
    if abs(tau_val) > eps:
        t_len = arrow_len(tau_val, lo=0.45, hi=0.8)
        sgn = np.sign(tau_val)
        off = 0.16
        for sign in (+1.0, -1.0):
            # +/- x' faces: shear along +/- y'
            d_x = np.array([0.0, sign * sgn])
            p_x = np.array([sign * (1.0 + off), sign * 0.55])
            draw_arrow(p_x - d_x * t_len / 2.0, p_x + d_x * t_len / 2.0, C_SHEAR)

            # +/- y' faces: shear along +/- x'
            d_y = np.array([sign * sgn, 0.0])
            p_y = np.array([sign * 0.55, sign * (1.0 + off)])
            draw_arrow(p_y - d_y * t_len / 2.0, p_y + d_y * t_len / 2.0, C_SHEAR)

        ax_el.text(*to_screen([1.5, 0.55]), f"{abs(tau_val):.1f}", color=C_SHEAR, ha="left", va="center", fontsize=11)

    ax_el.text(*to_screen([0.5, 0.0]), "x'", color=C_PT, ha="center", va="center", fontsize=14)
    ax_el.text(*to_screen([0.0, 0.5]), "y'", color=C_PRIN, ha="center", va="center", fontsize=14)
    ax_el.set_title("Stress element  (pink = x' faces, yellow = y' faces, green = shear)", fontsize=11)

def render_static_view(sx, sy, txy, theta=25.0):
    """Render both panels and the monospace text readout for a chosen angle."""
    m = mohr(sx, sy, txy, theta)
    c, R = m["c"], m["R"]

    ax.clear()
    angles = np.linspace(0.0, 2.0 * np.pi, 400)
    ax.plot(c + R * np.cos(angles), R * np.sin(angles), color=C_CIRCLE, lw=2.5)
    ax.axhline(0.0, color=FG, lw=0.8)
    ax.axvline(0.0, color=FG, lw=0.8)

    # Original X and Y face reference points
    ax.plot([sx, sy], [txy, -txy], "--", color="#888")
    ax.plot(sx, txy, "o", color="#888")
    ax.text(sx, txy, "  A (x-face)", color="#aaa", va="bottom")
    ax.plot(sy, -txy, "o", color="#888")
    ax.text(sy, -txy, "  B (y-face)", color="#aaa", va="top")

    # Current rotated X' and Y' diameter points
    ax.plot([m["sx_p"], m["sy_p"]], [m["t_p"], -m["t_p"]], "-", color=C_PT, lw=2)
    ax.plot(m["sx_p"], m["t_p"], "o", color=C_PT, ms=10)
    ax.plot(m["sy_p"], -m["t_p"], "o", color=C_PRIN, ms=10)

    # Principal and max-shear markers
    ax.plot([m["s1"], m["s2"]], [0.0, 0.0], "s", color=C_PRIN, ms=9)
    ax.text(m["s1"], 0.0, "  σ1", color=C_PRIN, va="bottom")
    ax.text(m["s2"], 0.0, "σ2  ", color=C_PRIN, va="bottom", ha="right")
    ax.plot([c, c], [R, -R], "^", color=C_SHEAR, ms=9)
    ax.plot(c, 0.0, "+", color=FG, ms=12)

    lim = max(abs(c) + R, R) * 1.25 + 5.0
    ax.set_xlim(c - lim, c + lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.invert_yaxis()
    ax.set_xlabel("Normal stress σ (MPa)")
    ax.set_ylabel("Shear stress τ (MPa)   ↓ positive")
    ax.set_title("Mohr's Circle")
    ax.grid(alpha=0.15)

    scale = max(abs(m["s1"]), abs(m["s2"]), R, 1e-9)
    draw_element(m, theta, scale)

    ax_txt.clear()
    ax_txt.axis("off")
    ax_txt.text(
        0.0,
        1.0,
        f"σx' = {m['sx_p']:7.2f}   σy' = {m['sy_p']:7.2f}   τx'y' = {m['t_p']:7.2f}\n"
        f"σ1  = {m['s1']:7.2f}   σ2  = {m['s2']:7.2f}   τmax  = {m['tmax']:7.2f}\n"
        f"θp1 = {m['theta_p1']:6.2f}° → σ1    θp2 = {m['theta_p2']:6.2f}° → σ2\n"
        f"θs  = {m['theta_s']:6.2f}° (max shear)    centre = {c:.1f}   R = {R:.1f}",
        va="top",
        family="monospace",
        fontsize=10,
    )

# Sliders placed below the circle and element panels
s_sx = Slider(
    fig.add_axes([0.10, 0.17, 0.35, 0.03]),
    "σx (MPa)",
    -SIGMA_MAX,
    SIGMA_MAX,
    valinit=START["sx"],
    color=C_CIRCLE,
)
s_sy = Slider(
    fig.add_axes([0.10, 0.12, 0.35, 0.03]),
    "σy (MPa)",
    -SIGMA_MAX,
    SIGMA_MAX,
    valinit=START["sy"],
    color=C_CIRCLE,
)
s_t = Slider(
    fig.add_axes([0.10, 0.07, 0.35, 0.03]),
    "τxy (MPa)",
    -TAU_MAX,
    TAU_MAX,
    valinit=START["txy"],
    color=C_CIRCLE,
)
s_th = Slider(
    fig.add_axes([0.64, 0.12, 0.30, 0.03]),
    "θ (deg)",
    -90.0,
    90.0,
    valinit=0.0,
    color=C_PT,
)


def update(_=None):
    """Read current slider values and redraw the circle, element, and readout."""
    sx = s_sx.val
    sy = s_sy.val
    txy = s_t.val
    theta = s_th.val

    m = mohr(sx, sy, txy, theta)
    c, R = m["c"], m["R"]

    ax.clear()
    angles = np.linspace(0.0, 2.0 * np.pi, 400)
    ax.plot(c + R * np.cos(angles), R * np.sin(angles), color=C_CIRCLE, lw=2.5)
    ax.axhline(0.0, color=FG, lw=0.8)
    ax.axvline(0.0, color=FG, lw=0.8)

    # Original X and Y face reference points
    ax.plot([sx, sy], [txy, -txy], "--", color="#888")
    ax.plot(sx, txy, "o", color="#888")
    ax.text(sx, txy, "  A (x-face)", color="#aaa", va="bottom")
    ax.plot(sy, -txy, "o", color="#888")
    ax.text(sy, -txy, "  B (y-face)", color="#aaa", va="top")

    # Current rotated X' and Y' diameter points
    ax.plot([m["sx_p"], m["sy_p"]], [m["t_p"], -m["t_p"]], "-", color=C_PT, lw=2)
    ax.plot(m["sx_p"], m["t_p"], "o", color=C_PT, ms=10)
    ax.plot(m["sy_p"], -m["t_p"], "o", color=C_PRIN, ms=10)

    # Principal and max-shear markers
    ax.plot([m["s1"], m["s2"]], [0.0, 0.0], "s", color=C_PRIN, ms=9)
    ax.text(m["s1"], 0.0, "  σ1", color=C_PRIN, va="bottom")
    ax.text(m["s2"], 0.0, "σ2  ", color=C_PRIN, va="bottom", ha="right")
    ax.plot([c, c], [R, -R], "^", color=C_SHEAR, ms=9)
    ax.plot(c, 0.0, "+", color=FG, ms=12)

    lim = max(abs(c) + R, R) * 1.25 + 5.0
    ax.set_xlim(c - lim, c + lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.invert_yaxis()
    ax.set_xlabel("Normal stress σ (MPa)")
    ax.set_ylabel("Shear stress τ (MPa)   ↓ positive")
    ax.set_title("Mohr's Circle")
    ax.grid(alpha=0.15)

    scale = max(abs(m["s1"]), abs(m["s2"]), R, 1e-9)
    draw_element(m, theta, scale)

    ax_txt.clear()
    ax_txt.axis("off")
    ax_txt.text(
        0.0,
        1.0,
        f"σx' = {m['sx_p']:7.2f}   σy' = {m['sy_p']:7.2f}   τx'y' = {m['t_p']:7.2f}\n"
        f"σ1  = {m['s1']:7.2f}   σ2  = {m['s2']:7.2f}   τmax  = {m['tmax']:7.2f}\n"
        f"θp1 = {m['theta_p1']:6.2f}° → σ1    θp2 = {m['theta_p2']:6.2f}° → σ2\n"
        f"θs  = {m['theta_s']:6.2f}° (max shear)    centre = {c:.1f}   R = {R:.1f}",
        va="top",
        family="monospace",
        fontsize=10,
    )
    fig.canvas.draw_idle()


for slider in (s_sx, s_sy, s_t, s_th):
    slider.on_changed(update)

if __name__ == "__main__":
    draw_circle_preview(START["sx"], START["sy"], START["txy"], theta=0.0)
    plt.show()