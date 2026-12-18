# -*- coding: utf-8 -*-
"""
Generate 3 publication-grade technical figures (300 DPI) matching Mẫu format.pdf style.
"""
import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle, FancyArrowPatch, Arc

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Times New Roman"],
    "font.size": 10,
    "axes.edgecolor": "#000000",
    "axes.linewidth": 0.9,
})

BLUE = "#0000B3"
RED = "#B00020"
GREEN = "#2E7D32"
DARK = "#000000"
GRAY = "#555555"
LIGHT_BLUE = "#EEF2FF"
LIGHT_GRAY = "#F4F6F9"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE_DIR, "figures")
os.makedirs(OUT_DIR, exist_ok=True)

with open(os.path.join(BASE_DIR, "output", "calc_results.json"), "r", encoding="utf-8") as f:
    R = json.load(f)


def fmt_vn(val, dec=2):
    s = f"{val:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def fmt_vn_math(val, dec=2):
    s = f"{val:,.{dec}f}"
    return s.replace(",", "X").replace(".", "{,}").replace("X", ".")


# ==============================================================================
# FIGURE 1: PFD (Sơ đồ quy trình công nghệ)
# ==============================================================================
def make_fig1():
    fig, ax = plt.subplots(figsize=(11.5, 6.2), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 56)
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    def box(x, y, w, h, title, sub="", fc="#FFFFFF", ec=DARK, lw=1.3, ls="-", tc=DARK):
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=0.8",
                           facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=3)
        ax.add_patch(p)
        if sub:
            ax.text(x + w/2, y + h*0.64, title, ha="center", va="center", fontsize=9.5, fontweight="bold", color=tc, zorder=4)
            ax.text(x + w/2, y + h*0.30, sub, ha="center", va="center", fontsize=7.8, color=GRAY, zorder=4)
        else:
            ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=9.0, fontweight="bold", color=tc, zorder=4)

    def circle_eq(cx, cy, r, lbl, sub="", ec=DARK, fc="#FFFFFF", ls="-"):
        c = plt.Circle((cx, cy), r, facecolor=fc, edgecolor=ec, linewidth=1.2, linestyle=ls, zorder=3)
        ax.add_patch(c)
        ax.text(cx, cy + (0.45 if sub else 0), lbl, ha="center", va="center", fontsize=8.5, fontweight="bold", color=DARK, zorder=4)
        if sub:
            ax.text(cx, cy - 1.35, sub, ha="center", va="center", fontsize=7.3, color=GRAY, zorder=4)

    def arrow(pts, color=DARK, lw=1.3, ls="-"):
        for i in range(len(pts) - 2):
            ax.plot([pts[i][0], pts[i+1][0]], [pts[i][1], pts[i+1][1]], color=color, lw=lw, ls=ls, zorder=2)
        arr = FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>,head_length=5,head_width=3",
                              color=color, linewidth=lw, linestyle=ls, zorder=2)
        ax.add_patch(arr)

    def tag(x, y, text, color=DARK, fc="#FFFFFF", ec="#CCCCCC"):
        ax.text(x, y, text, ha="center", va="center", fontsize=7.6, color=color,
                bbox=dict(boxstyle="round,pad=0.25", fc=fc, ec=ec, lw=0.7), zorder=5)

    # Title inside plot frame? No, report has caption below; put a clean border frame
    ax.add_patch(Rectangle((0.6, 0.6), 98.8, 54.8, fill=False, edgecolor="#CCCCCC", lw=0.8))

    # T-101 Absorption Column
    box(14.5, 16, 11.0, 28, "T-101", "Tháp hấp thu\nMellapak 250Y\nD = 2,3 m; Z = 9,0 m", fc=LIGHT_BLUE, ec=BLUE, lw=1.6, tc=BLUE)
    # E-101 Intercooler (dashed recommended)
    circle_eq(7.2, 30, 3.6, "E-101", "Giải nhiệt\ntrung gian", ec=RED, ls="--")
    arrow([(14.5, 32), (10.8, 32)], color=RED, ls="--", lw=1.1)
    arrow([(10.8, 28), (14.5, 28)], color=RED, ls="--", lw=1.1)
    ax.text(7.2, 24.4, "(Khuyến nghị thực tế)", ha="center", va="center", fontsize=7.0, color=RED, style="italic")

    # Gas inlet (bottom left -> T-101)
    arrow([(1.5, 18.5), (14.5, 18.5)], color=DARK, lw=1.5)
    tag(9.4, 12.6, f"Khí vào (y₁ = 2,5% mol)\n18.000 Nm³/h | 30 °C; 1,2 bar")

    # Gas outlet (T-101 top -> up to y=52 -> right)
    arrow([(20, 44), (20, 52.0), (26.5, 52.0)], color=DARK, lw=1.5)
    tag(33.5, 52.0, f"Khí sạch ra (y₂ = 0,1% mol)\n{fmt_vn(R['balance']['G_2'], 1)} kmol/h | η = {fmt_vn(R['column']['eta_Y'], 1)}%")

    # P-101 Bottom pump
    circle_eq(34, 13, 2.3, "P-101", "")
    ax.text(34, 9.2, "Bơm dịch đáy", ha="center", va="center", fontsize=7.5, color=GRAY)
    arrow([(20, 16), (20, 13), (31.7, 13)], color=BLUE, lw=1.4)
    tag(25.5, 5.2, f"Dung dịch đáy ({fmt_vn(R['balance']['wt_pct'], 2)}% kl MeOH)\n{fmt_vn(R['balance']['L_1_kg'], 0)} kg/h | x₁ = 5,97% mol", color=BLUE, fc=LIGHT_BLUE, ec=BLUE)

    # E-102 Feed/Bottoms Heat Exchanger
    circle_eq(47, 13, 2.7, "E-102", "")
    ax.text(47, 17.5, "TĐN hồi nhiệt", ha="center", va="center", fontsize=7.5, color=GRAY,
            bbox=dict(boxstyle="round,pad=0.18", fc="#FFFFFF", ec="none"), zorder=5)
    arrow([(36.3, 13), (44.3, 13)], color=BLUE, lw=1.4)

    # T-102 Distillation Column
    box(61, 14, 10, 27, "T-102", "Tháp chưng cất\ntái sinh\n(~12–15 bậc)", fc=LIGHT_GRAY, ec=DARK, lw=1.5)
    arrow([(49.7, 13), (55, 13), (55, 25), (61, 25)], color=BLUE, lw=1.4)
    tag(55, 19.5, "Gia nhiệt\n~70–75 °C", color=DARK)

    # E-103 Condenser & Reflux/Product
    circle_eq(82, 43, 2.5, "E-103", "")
    ax.text(85.2, 39.5, "Ngưng tụ đỉnh", ha="left", va="center", fontsize=7.5, color=GRAY)
    arrow([(66, 41), (66, 43), (79.5, 43)], color=DARK, lw=1.4)
    # Product MeOH
    arrow([(84.5, 43), (95, 43)], color=GREEN, lw=1.5)
    tag(89.5, 48.2, f"MeOH thu hồi (≥ 99,5% kl)\n{fmt_vn(R['regen']['D_dist_kg'], 1)} kg/h → Sản xuất", color=GREEN, fc="#EEF8EE", ec=GREEN)
    # Reflux
    arrow([(82, 40.5), (82, 35.5), (71, 35.5)], color=DARK, lw=1.1)
    ax.text(76.5, 34.0, "Hồi lưu (R ≈ 1,2)", ha="center", va="center", fontsize=7.2, color=GRAY)

    # E-104 Reboiler
    circle_eq(78, 12, 2.4, "E-104", "")
    ax.text(78, 8.2, "Nồi đun (~0,48 MW)", ha="center", va="center", fontsize=7.5, color=GRAY)
    arrow([(71, 16), (78, 16), (78, 14.4)], color=DARK, lw=1.2)
    arrow([(75.6, 12), (68.5, 12), (68.5, 14)], color=DARK, lw=1.2)

    # Bottoms water recycle: T-102 -> E-102 -> E-105 -> P-102 -> T-101 top
    arrow([(66, 14), (66, 4.5), (47, 4.5), (47, 10.3)], color=BLUE, lw=1.4)
    circle_eq(47, 46, 2.5, "E-105", "")
    ax.text(50.2, 46.0, "Làm mát\n30 °C", ha="left", va="center", fontsize=7.5, color=GRAY)
    circle_eq(34, 46, 2.3, "P-102", "")
    ax.text(34, 42.3, "Bơm tuần hoàn", ha="center", va="center", fontsize=7.5, color=GRAY)

    arrow([(47, 15.7), (47, 43.5)], color=BLUE, lw=1.4)
    arrow([(44.5, 46), (36.3, 46)], color=BLUE, lw=1.4)
    arrow([(31.7, 46), (17.5, 46), (17.5, 44)], color=BLUE, lw=1.5)
    tag(35.0, 36.8, f"Nước tái sinh (≤ 0,02% kl)\n{fmt_vn(R['balance']['L_tr_kg'], 0)} kg/h | 30 °C", color=BLUE, fc=LIGHT_BLUE, ec=BLUE)

    # Make-up water
    arrow([(40.5, 52.0), (40.5, 46)], color=GREEN, lw=1.2, ls="--")
    ax.text(42.0, 52.0, "Nước bù (~0,5%)", ha="left", va="center", fontsize=7.3, color=GREEN)

    plt.tight_layout(pad=0.3)
    p = os.path.join(OUT_DIR, "hinh_1_pfd.png")
    fig.savefig(p, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return p


# ==============================================================================
# FIGURE 2: Column Cutaway Schematic (Sơ đồ cấu tạo tháp T-101)
# ==============================================================================
def make_fig2():
    fig, ax = plt.subplots(figsize=(9.5, 8.8), dpi=300)
    ax.set_xlim(-10, 14)
    ax.set_ylim(-2.9, 18.0)
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    # Column shell: center x=0, width=3.2 (-1.6 to +1.6), cylinder y=1.5 to 14.5
    W = 3.2
    xL, xR = -W/2, W/2
    y_bot, y_top = 1.5, 14.5

    # Shell walls
    ax.plot([xL, xL], [y_bot, y_top], color=DARK, lw=2.0)
    ax.plot([xR, xR], [y_bot, y_top], color=DARK, lw=2.0)
    # Dished heads
    top_head = Arc((0, y_top), W, 1.8, angle=0, theta1=0, theta2=180, color=DARK, lw=2.0)
    bot_head = Arc((0, y_bot), W, 1.8, angle=0, theta1=180, theta2=360, color=DARK, lw=2.0)
    ax.add_patch(top_head)
    ax.add_patch(bot_head)

    # Packed Bed 1 (bottom): y=3.0 to 7.5 (4.5 m)
    # Packed Bed 2 (top): y=8.8 to 13.3 (4.5 m)
    for yb, yt, lbl in [(3.0, 7.5, "Lớp đệm dưới\nMellapak 250Y\nZ₁ = 4,5 m"),
                        (8.8, 13.3, "Lớp đệm trên\nMellapak 250Y\nZ₂ = 4,5 m")]:
        rect = Rectangle((xL+0.06, yb), W-0.12, yt-yb, facecolor="#EDF2FF", edgecolor=BLUE, lw=1.2, hatch="xxx", zorder=2)
        ax.add_patch(rect)
        ax.text(0, (yb+yt)/2, lbl, ha="center", va="center", fontsize=8.3, fontweight="bold", color=BLUE,
                bbox=dict(boxstyle="round,pad=0.25", fc="#FFFFFF", ec=BLUE, lw=0.8), zorder=4)
        # Support grid & hold-down grid
        ax.plot([xL, xR], [yb, yb], color=DARK, lw=2.2, zorder=3)
        ax.plot([xL, xR], [yt, yt], color=DARK, lw=1.5, ls="--", zorder=3)

    # Top liquid distributor (y=13.75)
    ax.add_patch(Rectangle((xL+0.25, 13.65), W-0.5, 0.25, facecolor=BLUE, edgecolor=DARK, lw=0.9, zorder=3))
    # Drip lines
    for dx in np.linspace(-1.1, 1.1, 7):
        ax.plot([dx, dx], [13.65, 13.35], color=BLUE, lw=0.9, ls=":")

    # Mid-column collector + redistributor (y=8.0 to 8.4)
    ax.add_patch(Rectangle((xL+0.2, 8.05), W-0.4, 0.3, facecolor="#D0DCF5", edgecolor=DARK, lw=1.0, zorder=3))
    for dx in np.linspace(-1.1, 1.1, 7):
        ax.plot([dx, dx], [8.05, 7.55], color=BLUE, lw=0.9, ls=":")

    # Wire-mesh demister at top (y=14.65, thickness 0.3)
    ax.add_patch(Rectangle((xL+0.15, 14.55), W-0.3, 0.32, facecolor="#E8E8E8", edgecolor=DARK, lw=1.0, hatch="///", zorder=3))

    # Gas distributor at bottom (y=2.25)
    ax.plot([xL+0.3, xR-0.3], [2.3, 2.3], color=DARK, lw=2.0, zorder=3)
    # Liquid sump level (y=1.35) clipped to bottom elliptical head
    theta = np.linspace(np.pi, 2*np.pi, 120)
    ex = (W/2 - 0.04) * np.cos(theta)
    ey = y_bot + 0.88 * np.sin(theta)
    mask = ey <= 1.35
    ax.fill_between(ex[mask], ey[mask], 1.35, color=LIGHT_BLUE, alpha=0.85, zorder=1)
    ax.plot([ex[mask][0], ex[mask][-1]], [1.35, 1.35], color=BLUE, lw=1.4, ls="-.", zorder=2)

    # Nozzles & Arrows
    def nozzle(x1, y1, x2, y2, text, ha_t="left", color=DARK, ls="-"):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", color=color, lw=1.5, ls=ls))
        tx = x1 - 0.2 if ha_t == "right" else x1 + 0.2
        if x1 == x2:
            tx = x1
        ax.text(tx, y1 + (0.35 if x1 == x2 and y1 > y2 else (-0.4 if x1 == x2 else 0)),
                text, ha=("center" if x1 == x2 else ha_t), va="center", fontsize=8.3, color=color, fontweight="bold")

    # Top gas out
    ax.annotate("", xy=(0, 16.6), xytext=(0, 15.4),
                arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", color=DARK, lw=1.5))
    ax.text(0, 17.2, "Khí sạch ra (y₂ = 0,1% mol)\nw₂ = 1,10 m/s",
            ha="center", va="center", fontsize=8.3, color=DARK, fontweight="bold")

    # Top water in
    ax.annotate("", xy=(xL, 13.78), xytext=(-4.5, 13.78),
                arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", color=BLUE, lw=1.5))
    ax.text(-4.7, 13.78, f"Nước sạch vào (X₂ = 0)\n{fmt_vn(R['balance']['Q_L2_m3h'], 2)} m³/h (30 °C)",
            ha="right", va="center", fontsize=8.3, color=BLUE, fontweight="bold")

    # Bottom gas in
    ax.annotate("", xy=(xL, 2.3), xytext=(-4.5, 2.3),
                arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", color=DARK, lw=1.5))
    ax.text(-4.7, 2.3, f"Khí thải vào (y₁ = 2,5% mol)\n{fmt_vn(R['column']['Q_G1_m3h'], 0)} m³/h | w₁ = 1,13 m/s",
            ha="right", va="center", fontsize=8.3, color=DARK, fontweight="bold")

    # Bottom liquid out
    ax.annotate("", xy=(0, -1.6), xytext=(0, 0.6),
                arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", color=BLUE, lw=1.5))
    ax.text(0, -2.18, f"Dung dịch MeOH {fmt_vn(R['balance']['wt_pct'], 2)}% kl ra ({fmt_vn(R['balance']['Q_L1_m3h'], 2)} m³/h)",
            ha="center", va="center", fontsize=8.3, color=BLUE, fontweight="bold")

    # Mid-column optional cooling loop (dashed, with return arrow)
    ax.annotate("", xy=(-3.8, 8.38), xytext=(xL, 8.38),
                arrowprops=dict(arrowstyle="-|>,head_length=0.4,head_width=0.25", color=RED, lw=1.1, ls="--"))
    ax.annotate("", xy=(xL, 7.98), xytext=(-3.8, 7.98),
                arrowprops=dict(arrowstyle="-|>,head_length=0.4,head_width=0.25", color=RED, lw=1.1, ls="--"))
    ax.text(-4.0, 8.18, "Trích lỏng giải nhiệt\ntrung gian (khuyến nghị)", ha="right", va="center", fontsize=7.8, color=RED, style="italic")

    # Right-side callout labels for internals
    callouts = [
        (14.71, "Bộ tách giọt lưới đan SS316L\n(dày 150 mm; 38,4% $v_{\\mathrm{max}}$)"),
        (13.85, f"Bộ phân phối lỏng máng lỗ\n(288 lỗ Ø2,5 mm; 69,3 điểm/m²)"),
        (13.20, "Lưới chặn đệm trên"),
        (8.80,  "Lưới đỡ đệm (≥ 85% diện tích tự do)"),
        (8.20,  "Khay thu & tái phân phối lỏng"),
        (3.00,  "Lưới đỡ đệm dưới"),
        (2.30,  "Bộ phân phối khí vào"),
    ]
    for yc, txt in callouts:
        ax.annotate(txt, xy=(xR, yc), xytext=(3.1, yc),
                    ha="left", va="center", fontsize=8.0, color=DARK,
                    arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))

    # Dimension lines on far right / bottom
    # D = 2,3 m (with witness lines and white mask above pipe)
    ax.plot([xL, xL], [0.55, -0.50], color=GRAY, lw=0.6, ls=":")
    ax.plot([xR, xR], [0.55, -0.50], color=GRAY, lw=0.6, ls=":")
    ax.annotate("", xy=(xL, -0.35), xytext=(xR, -0.35),
                arrowprops=dict(arrowstyle="<->", color=DARK, lw=1.1), zorder=4)
    ax.text(0, -0.35, "D = 2,3 m", ha="center", va="center", fontsize=8.3, fontweight="bold", color=DARK,
            bbox=dict(boxstyle="round,pad=0.20", fc="#FFFFFF", ec="none"), zorder=5)

    # Total height dimension on far right (x=10.8)
    ax.plot([xR, 11.2], [15.4, 15.4], color=GRAY, lw=0.6, ls=":")
    ax.plot([xR, 11.2], [0.6, 0.6], color=GRAY, lw=0.6, ls=":")
    ax.annotate("", xy=(10.9, 15.4), xytext=(10.9, 0.6),
                arrowprops=dict(arrowstyle="<->", color=DARK, lw=1.2))
    ax.text(11.2, 8.0, "$H_{\\mathrm{tổng}} \\approx 15{,}0$ m\n($Z_{\\mathrm{đệm}} = 9{,}0$ m)", ha="left", va="center", fontsize=8.5, fontweight="bold", color=DARK)

    plt.tight_layout(pad=0.3)
    p = os.path.join(OUT_DIR, "hinh_2_cau_tao_thap.png")
    fig.savefig(p, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return p


# ==============================================================================
# FIGURE 3: Equilibrium & Operating Lines (Đồ thị Y - X)
# ==============================================================================
def make_fig3():
    fig, ax = plt.subplots(figsize=(8.2, 5.8), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    m = R["eq"]["m"]
    X_1 = R["balance"]["X_1"]
    X_2 = 0.0
    Y_1 = R["balance"]["Y_1"]
    Y_2 = R["balance"]["Y_2"]
    X_1_max = R["balance"]["X_1_max"]

    X_vals = np.linspace(0, 0.102, 200)
    x_vals = X_vals / (1.0 + X_vals)
    y_star = m * x_vals
    Y_star = y_star / (1.0 - y_star)

    # Curves
    ax.plot(X_vals, Y_star, color=DARK, lw=2.0, label="Đường cân bằng $Y^*(X)$ (30 °C, 1,2 bar)")
    ax.plot([X_2, X_1], [Y_2, Y_1], color=BLUE, lw=2.2, label=f"Đường làm việc ($f = 1{{,}}5;\\ L_{{tr}}/G_{{tr}} = {fmt_vn_math(R['balance']['L_tr_over_G_tr'], 3)}$)")
    ax.plot([X_2, X_1_max], [Y_2, Y_1], color=RED, lw=1.6, ls="--", label=f"Đường làm việc tối thiểu ($(L_{{tr}}/G_{{tr}})_{{\\min}} = {fmt_vn_math(R['balance']['ratio_min'], 3)}$)")

    # Key points
    pts = [
        (X_2, Y_2, BLUE, f"Đỉnh tháp $(X_2; Y_2)$\n$(0;\\ {fmt_vn_math(Y_2, 4)})$", (0.015, 0.0125)),
        (X_1, Y_1, BLUE, f"Đáy tháp $(X_1; Y_1)$\n$({fmt_vn_math(X_1, 4)};\\ {fmt_vn_math(Y_1, 4)})$", (0.041, 0.0228)),
        (X_1_max, Y_1, RED, f"Điểm cân bằng cực đại\n$({fmt_vn_math(X_1_max, 4)};\\ {fmt_vn_math(Y_1, 4)})$", (0.089, 0.0165)),
    ]
    for px, py, col, txt, txy in pts:
        ax.scatter([px], [py], color=col, s=48, zorder=5)
        ax.annotate(txt, xy=(px, py), xytext=txy, fontsize=8.3, color=col, fontweight="bold",
                    ha="center", va="center",
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.0),
                    bbox=dict(boxstyle="round,pad=0.2", fc="#FFFFFF", ec=col, lw=0.6))

    # Driving force vertical segment at X_1
    Ys_at_X1 = R["curve_table"][-1]["Y_star"]
    ax.plot([X_1, X_1], [Ys_at_X1, Y_1], color=GREEN, lw=1.6, ls=":")
    ax.scatter([X_1], [Ys_at_X1], color=DARK, s=36, zorder=5)
    ax.text(X_1 + 0.002, (Y_1 + Ys_at_X1)/2, f"$\\Delta Y_1 = {fmt_vn_math(Y_1 - Ys_at_X1, 4)}$",
            fontsize=8.3, color=GREEN, fontweight="bold", va="center")

    # Fine dashed green gridlines (matching Mẫu format.pdf)
    ax.grid(True, which="major", linestyle="--", linewidth=0.55, color="#81C784", alpha=0.65)
    ax.minorticks_on()
    ax.grid(True, which="minor", linestyle=":", linewidth=0.35, color="#A5D6A7", alpha=0.45)

    ax.set_xlim(-0.002, 0.105)
    ax.set_ylim(-0.0005, 0.031)
    ax.set_xlabel("Tỉ số mol MeOH trong pha lỏng, $X$ (kmol MeOH / kmol nước)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Tỉ số mol MeOH trong pha khí, $Y$ (kmol MeOH / kmol khí trơ)", fontsize=10, fontweight="bold")

    # Comma formatting on tick labels
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: fmt_vn(v, 2)))
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: fmt_vn(v, 3)))

    ax.legend(loc="upper left", frameon=True, facecolor="#FFFFFF", edgecolor="#CCCCCC", fontsize=8.8)
    plt.tight_layout()
    p = os.path.join(OUT_DIR, "hinh_3_can_bang_lam_viec.png")
    fig.savefig(p, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return p


if __name__ == "__main__":
    print("Generated:", make_fig1())
    print("Generated:", make_fig2())
    print("Generated:", make_fig3())
