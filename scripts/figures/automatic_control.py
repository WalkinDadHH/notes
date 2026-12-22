"""自动控制理论讲义插图。

输出到 docs/major/foundation/automatic-control/imgs/*.svg。
所有曲线都由传递函数直接计算，渐近线按折点公式画。
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import (BLUE, BLUE_FILL, GRAY_FILL, GREEN, GRID, INK, MUTED,  # noqa: E402
                      ORANGE, PURPLE, RED, RED_FILL, arrow, clean_axes,
                      mid_arrow, plt, save)
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch  # noqa: E402
from matplotlib.ticker import FuncFormatter, NullFormatter  # noqa: E402


def plain_log(ax):
    """对数轴刻度写成 0.01、0.1、1、10，不用 10 的幂。"""
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.xaxis.set_minor_formatter(NullFormatter())

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "docs", "major", "foundation", "automatic-control", "imgs")
os.makedirs(OUT, exist_ok=True)


def out(name):
    return os.path.join(OUT, name)


def freq(num, den, w):
    s = 1j * w
    return np.polyval(num, s) / np.polyval(den, s)


def unwrap_deg(H):
    return np.degrees(np.unwrap(np.angle(H)))


# ---------------------------------------------------------------- 方框图元件
def box(ax, x, y, text, w=1.3, h=0.8, fc="white"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fc, ec=INK, lw=1.4))
    ax.text(x, y, text, ha="center", va="center", fontsize=15)


def summer(ax, x, y, r=0.22):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.4))
    d = r * 0.7
    ax.plot([x - d, x + d], [y - d, y + d], color=INK, lw=1.0)
    ax.plot([x - d, x + d], [y + d, y - d], color=INK, lw=1.0)


def fig_poles():
    """极点位置与脉冲响应形状。"""
    t = np.linspace(0, 6, 800)
    cases = [("$-1$", np.exp(-t), BLUE, "平稳衰减"),
             ("$-4$", np.exp(-4 * t), BLUE, "离虚轴远，衰减更快"),
             (r"$-0.5\pm 4j$", np.exp(-0.5 * t) * np.sin(4 * t), BLUE, "边振荡边衰减"),
             (r"$\pm 4j$", np.sin(4 * t), ORANGE, "一直振荡，临界稳定"),
             (r"$0.3\pm 4j$", np.exp(0.3 * t) * np.sin(4 * t), RED, "越振越大，不稳定"),
             ("$0.3$", np.exp(0.3 * t), RED, "越来越大，不稳定")]
    fig, axes = plt.subplots(2, 3, figsize=(9.6, 5.4))
    for ax, (name, y, c, note) in zip(axes.flat, cases):
        m = max(1.0, np.abs(y).max())
        ax.plot(t, y / m, color=c, lw=2)
        ax.axhline(0, color=MUTED, lw=0.8)
        ax.set_ylim(-1.15, 1.15)
        ax.set_xlim(0, 6)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.spines["bottom"].set_visible(False)
        ax.set_title("极点 " + name, fontsize=14)
        ax.text(3, -1.32, note, ha="center", va="top", fontsize=13, color=c)
    fig.subplots_adjust(hspace=0.55, wspace=0.18)
    save(fig, out("00-poles.svg"))


def fig_feedback():
    fig, ax = plt.subplots(figsize=(8.2, 2.9))
    clean_axes(ax)
    y = 0
    summer(ax, 1.2, y)
    box(ax, 2.9, y, "$G_1(s)$")
    summer(ax, 4.6, y)
    box(ax, 6.3, y, "$G_2(s)$")
    box(ax, 4.6, -1.7, "$H(s)$")
    arrow(ax, (0, y), (0.98, y))
    ax.text(0.05, 0.18, "$R(s)$", fontsize=14)
    arrow(ax, (1.42, y), (2.25, y))
    ax.text(1.55, 0.18, "$E(s)$", fontsize=14)
    arrow(ax, (3.55, y), (4.38, y))
    arrow(ax, (4.82, y), (5.65, y))
    arrow(ax, (6.95, y), (8.6, y))
    ax.text(8.0, 0.18, "$C(s)$", fontsize=14)
    # 扰动
    arrow(ax, (4.6, 1.3), (4.6, 0.22), color=RED)
    ax.text(4.75, 1.05, "$N(s)$  扰动", fontsize=13, color=RED)
    ax.text(4.32, 0.28, "+", fontsize=13)
    # 反馈
    ax.plot(7.6, y, "o", color=INK, ms=5)
    ax.plot([7.6, 7.6, 5.25], [y, -1.7, -1.7], color=INK, lw=1.6)
    ax.plot([3.95, 1.2], [-1.7, -1.7], color=INK, lw=1.6)
    arrow(ax, (7.6, -1.0), (7.6, -1.05), ms=0)
    arrow(ax, (1.2, -1.7), (1.2, -0.22))
    arrow(ax, (6.0, -1.7), (5.3, -1.7))
    ax.text(0.88, -0.55, "−", fontsize=16)
    ax.text(0.78, 0.25, "+", fontsize=13)
    ax.text(1.35, -1.55, "$B(s)$", fontsize=14)
    ax.set_xlim(-0.1, 8.8)
    ax.set_ylim(-2.3, 1.6)
    save(fig, out("02-feedback.svg"))


def fig_mason():
    fig, ax = plt.subplots(figsize=(8.4, 3.4))
    clean_axes(ax)
    xs = [0, 1.5, 3, 4.5, 6, 7.5]
    names = ["$R$", "$x_1$", "$x_2$", "$x_3$", "$x_4$", "$C$"]
    gains = ["$1$", "$a$", "$b$", "$c$", "$d$"]
    for i in range(5):
        arrow(ax, (xs[i], 0), (xs[i + 1], 0), color=INK, ms=14,
              shrinkA=5, shrinkB=5)
        ax.text((xs[i] + xs[i + 1]) / 2, 0.14, gains[i], ha="center",
                fontsize=15)
    for x, n in zip(xs, names):
        ax.plot(x, 0, "o", color=INK, ms=7, zorder=5)
        ax.text(x, -0.32 if n not in ("$R$", "$C$") else 0.18, n,
                ha="center", fontsize=14, color=MUTED if n not in ("$R$", "$C$") else INK)
    # 反馈支路 f g h（下方）
    for (i, lab) in [(2, "$f$"), (3, "$g$"), (4, "$h$")]:
        p = FancyArrowPatch((xs[i], 0), (xs[i - 1], 0),
                            connectionstyle="arc3,rad=-0.55",
                            arrowstyle="-|>", mutation_scale=14, color=RED,
                            lw=1.6, shrinkA=5, shrinkB=5)
        ax.add_patch(p)
        ax.text((xs[i] + xs[i - 1]) / 2, -0.78, lab, ha="center",
                fontsize=15, color=RED)
    # 跨越支路 e（上方）
    p = FancyArrowPatch((xs[1], 0), (xs[4], 0), connectionstyle="arc3,rad=-0.38",
                        arrowstyle="-|>", mutation_scale=14, color=BLUE, lw=1.6,
                        shrinkA=5, shrinkB=5)
    ax.add_patch(p)
    ax.text(3.75, 1.02, "$e$", ha="center", fontsize=15, color=BLUE)
    ax.set_xlim(-0.4, 7.9)
    ax.set_ylim(-1.0, 1.3)
    save(fig, out("02-mason.svg"))


# ---------------------------------------------------------------- 第三章
def step2(zeta, wn, t):
    if zeta < 1:
        wd = wn * np.sqrt(1 - zeta ** 2)
        beta = np.arccos(zeta)
        return 1 - np.exp(-zeta * wn * t) / np.sqrt(1 - zeta ** 2) * np.sin(wd * t + beta)
    if zeta == 1:
        return 1 - np.exp(-wn * t) * (1 + wn * t)
    s1 = -zeta * wn + wn * np.sqrt(zeta ** 2 - 1)
    s2 = -zeta * wn - wn * np.sqrt(zeta ** 2 - 1)
    return 1 + (s2 * np.exp(s1 * t) - s1 * np.exp(s2 * t)) / (s1 - s2)


def fig_step():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 3.9),
                                 gridspec_kw={"width_ratios": [1, 1.15]})
    t = np.linspace(0, 14, 1400)
    cols = [RED, ORANGE, GREEN, BLUE, PURPLE]
    for z, c in zip([0.1, 0.3, 0.5, 0.7, 1.0], cols):
        a1.plot(t, step2(z, 1, t), color=c, lw=1.7, label=fr"$\zeta={z}$")
    a1.axhline(1, color=MUTED, lw=0.8, ls="--")
    a1.set_xlabel(r"$\omega_n t$")
    a1.set_ylabel(r"$c(t)$")
    a1.set_xlim(0, 14)
    a1.set_ylim(0, 1.85)
    a1.legend(loc="upper right", ncol=2, handlelength=1.4)
    a1.set_title("阻尼比越小，振荡越厉害", loc="left")

    wn = np.sqrt(1000)
    z = 10 / wn
    wd = wn * np.sqrt(1 - z ** 2)
    t = np.linspace(0, 0.45, 3000)
    c = step2(z, wn, t)
    a2.axhspan(0.95, 1.05, color=BLUE_FILL, lw=0)
    a2.axhline(1, color=MUTED, lw=0.8, ls="--")
    a2.plot(t, c, color=BLUE, lw=2)
    tp = np.pi / wd
    Mp = np.exp(-np.pi * z / np.sqrt(1 - z ** 2))
    tr = (np.pi - np.arccos(z)) / wd
    out_band = np.where(np.abs(c - 1) > 0.05)[0]
    ts = t[out_band[-1] + 1]
    a2.plot(tp, 1 + Mp, "o", color=RED, ms=6, zorder=5)
    a2.annotate(rf"峰值 $1+M_p={1+Mp:.3f}$" + "\n" + rf"$t_p=\pi/\omega_d={tp:.3f}$ s",
                (tp, 1 + Mp), (0.16, 1.2), fontsize=10.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    a2.plot(tr, 1, "o", color=INK, ms=5, zorder=5)
    a2.annotate(rf"$t_r={tr:.3f}$ s", (tr, 1), (0.005, 1.18), fontsize=10.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    a2.plot(ts, c[out_band[-1] + 1], "o", color=GREEN, ms=6, zorder=5)
    a2.annotate(rf"$t_s\approx{ts:.2f}$ s" + "\n（此后不再离开 ±5% 带）", (ts, c[out_band[-1] + 1]),
                (0.25, 0.62), fontsize=10.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    a2.text(0.44, 1.065, "±5% 误差带", ha="right", fontsize=10, color=BLUE)
    a2.set_xlim(0, 0.45)
    a2.set_ylim(0, 1.55)
    a2.set_xlabel("$t$ / s")
    a2.set_title(r"例：$s^2+20s+1000$，$\zeta=1/\sqrt{10}$", loc="left")
    fig.tight_layout(w_pad=2.5)
    save(fig, out("03-step.svg"))


# ---------------------------------------------------------------- 第四章
def track_roots(den_fn, Ks):
    prev = None
    rows = []
    for K in Ks:
        r = np.roots(den_fn(K))
        if prev is not None:
            order = []
            left = list(range(len(r)))
            for p in prev:
                j = min(left, key=lambda k: abs(r[k] - p))
                order.append(j)
                left.remove(j)
            r = r[order]
        rows.append(r)
        prev = r
    return np.array(rows)


def fig_locus():
    fig, ax = plt.subplots(figsize=(6.6, 5.6))
    Ks = np.concatenate([np.linspace(0, 6.06, 400), np.linspace(6.07, 6.5, 200),
                         np.linspace(6.5, 400, 3000)])
    R = track_roots(lambda K: [1, 7, 12, K], Ks)
    ax.axhline(0, color=GRID, lw=0.9, zorder=0)
    ax.axvline(0, color=GRID, lw=0.9, zorder=0)
    # 渐近线
    sa = -7 / 3
    for ang in (60, -60):
        L = 9
        ax.plot([sa, sa + L * np.cos(np.radians(ang))],
                [0, L * np.sin(np.radians(ang))], color=MUTED, lw=0.9, ls="--")
    ax.annotate(r"$\sigma_a=-7/3$", (sa, 0), (-6.6, 1.6), fontsize=11, color=MUTED,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.text(1.35, 5.4, "渐近线 ±60°", fontsize=10, color=MUTED)
    for k in range(3):
        re, im = R[:, k].real, R[:, k].imag
        m = (re > -8.5) & (np.abs(im) < 6.5)
        ax.plot(re[m], im[m], color=BLUE, lw=2.2)
    # 箭头
    for k in range(3):
        re, im = R[:, k].real, R[:, k].imag
        for Kt in (2.5, 40, 200):
            i = np.searchsorted(Ks, Kt)
            if -8.5 < re[i] < 2 and abs(im[i]) < 6.5:
                mid_arrow(ax, re, im, i, color=BLUE, ms=14)
    for p in (0, -3, -4):
        ax.plot(p, 0, "x", color=INK, ms=10, mew=2.2, zorder=5)
    bp = (-7 + np.sqrt(13)) / 3
    ax.plot(bp, 0, "o", color=RED, ms=6, zorder=6)
    ax.annotate(f"分离点 $s\\approx{bp:.3f}$\n此时 $K^*\\approx6.07$", (bp, 0), (-7.6, -2.4),
                fontsize=10.5, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    w = np.sqrt(12)
    for sgn in (1, -1):
        ax.plot(0, sgn * w, "o", color=RED, ms=6, zorder=6)
    ax.annotate(r"$\pm j\sqrt{12}$，$K^*=84$" + "\n穿过虚轴，此后不稳定", (0, w), (0.25, 2.3),
                fontsize=10.5, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.text(-4.0, -0.6, "$-4$", ha="center", fontsize=12)
    ax.text(-3.0, -0.6, "$-3$", ha="center", fontsize=12)
    ax.text(0.15, -0.45, "$0$", fontsize=11)
    ax.set_xlim(-8, 3)
    ax.set_ylim(-6, 6)
    ax.set_aspect("equal")
    ax.set_xlabel(r"$\mathrm{Re}\,s$")
    ax.set_ylabel(r"$\mathrm{Im}\,s$")
    save(fig, out("04-locus.svg"))


# ---------------------------------------------------------------- 第五章
def bode_axes(figsize=(8.2, 6.0), ratios=(1.25, 1)):
    fig, (am, ap) = plt.subplots(2, 1, figsize=figsize, sharex=True,
                                 gridspec_kw={"height_ratios": ratios, "hspace": 0.12})
    for a in (am, ap):
        a.set_xscale("log")
        plain_log(a)
        a.grid(True, which="major", color=GRID, lw=0.7)
        a.grid(True, which="minor", color=GRID, lw=0.35, alpha=0.6)
    am.set_ylabel(r"$L(\omega)$ / dB")
    ap.set_ylabel(r"$\varphi(\omega)$ / (°)")
    ap.set_xlabel(r"$\omega$ / (rad/s)")
    return fig, am, ap


def fig_bode():
    num = [200]
    den = np.polymul([1, 0, 0], np.polymul([1, 1], [10, 1]))
    w = np.logspace(-2, 1.3, 800)
    H = freq(num, den, w)
    mag = 20 * np.log10(np.abs(H))
    ph = -180 - np.degrees(np.arctan(w)) - np.degrees(np.arctan(10 * w))
    # 渐近线
    def asym(wv):
        L = 20 * np.log10(200) - 40 * np.log10(wv)
        L -= np.where(wv > 0.1, 20 * np.log10(wv / 0.1), 0)
        L -= np.where(wv > 1, 20 * np.log10(wv / 1), 0)
        return L
    fig, am, ap = bode_axes()
    am.plot(w, mag, color=MUTED, lw=1.2, ls="--", label="精确曲线")
    am.plot(w, asym(w), color=BLUE, lw=2.2, label="渐近线")
    am.axhline(0, color=INK, lw=0.9)
    for wc, L in ((0.1, asym(0.1)), (1, asym(1))):
        am.plot(wc, L, "o", color=RED, ms=6, zorder=5)
    am.annotate("(0.1, 86.02 dB)", (0.1, asym(0.1)), (0.13, 100), fontsize=10.5)
    am.annotate("(1, 26.02 dB)", (1, asym(1)), (1.25, 38), fontsize=10.5)
    am.text(0.02, 88, "$-40$", color=BLUE, fontsize=13)
    am.text(0.22, 40, "$-60$", color=BLUE, fontsize=13)
    am.text(4.0, -25, "$-80$", color=BLUE, fontsize=13)
    am.text(0.0115, -55, "斜率单位：dB/dec", color=MUTED, fontsize=10)
    am.set_ylim(-80, 130)
    am.legend(loc="upper right")
    ap.plot(w, ph, color=BLUE, lw=2)
    for wc in (0.1, 1):
        p = -180 - np.degrees(np.arctan(wc)) - np.degrees(np.arctan(10 * wc))
        ap.plot(wc, p, "o", color=RED, ms=6, zorder=5)
        ap.annotate(f"${p:.1f}°$", (wc, p), (wc * 1.25, p + 12), fontsize=11)
    ap.axhline(-180, color=INK, lw=0.9)
    ap.set_yticks([-180, -225, -270, -315, -360])
    ap.set_yticklabels(["$-180$", "$-225$", "$-270$", "$-315$", "$-360$"])
    ap.set_ylim(-365, -170)
    ap.set_xlim(0.01, 20)
    save(fig, out("05-bode.svg"))


def fig_reverse():
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    ax.set_xscale("log")
    plain_log(ax)
    ax.grid(True, which="major", color=GRID, lw=0.7)
    ax.grid(True, which="minor", color=GRID, lw=0.35, alpha=0.6)
    w1, w2 = np.sqrt(10), 100 * np.sqrt(10)
    def asym(w):
        L = 40 - 40 * np.log10(w)
        L += np.where(w > w1, 20 * np.log10(w / w1), 0)
        L -= np.where(w > w2, 20 * np.log10(w / w2), 0)
        return L
    w = np.logspace(-0.5, 3.5, 600)
    ax.plot(w, asym(w), color=BLUE, lw=2.4)
    we = np.logspace(np.log10(w1), 1.25, 50)
    ax.plot(we, 40 - 40 * np.log10(we), color=MUTED, lw=1.3, ls="--")
    ax.axhline(0, color=INK, lw=0.9)
    ax.plot(10, 0, "o", mfc="white", mec=INK, ms=7, mew=1.5, zorder=5)
    ax.annotate("低频延长线在 $\\omega=10$ 处过 0 dB\n所以 $K=100$", (10, 0), (11.5, 16), fontsize=10.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    wc = 10 ** 1.5
    ax.plot(wc, 0, "o", color=RED, ms=6, zorder=5)
    ax.annotate("真正的剪切频率 ≈ 31.6", (wc, 0), (60, 9), fontsize=10.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.plot(w1, 20, "o", color=INK, ms=5)
    ax.plot(w2, -20, "o", color=INK, ms=5)
    ax.annotate(r"$\omega_1=\sqrt{10}$，20 dB", (w1, 20), (0.6, 28), fontsize=10.5)
    ax.annotate(r"$\omega_2=100\sqrt{10}$，$-20$ dB", (w2, -20), (60, -40), fontsize=10.5)
    ax.text(0.55, 52, "$-40$", color=BLUE, fontsize=13)
    ax.text(150, -4, "$-20$", color=BLUE, fontsize=13)
    ax.text(1500, -34, "$-40$", color=BLUE, fontsize=13)
    ax.set_xlim(0.3, 3000)
    ax.set_ylim(-50, 65)
    ax.set_xlabel(r"$\omega$ / (rad/s)")
    ax.set_ylabel(r"$L(\omega)$ / dB")
    save(fig, out("05-reverse.svg"))


def fig_resonance():
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    ax.set_xscale("log")
    plain_log(ax)
    ax.grid(True, which="major", color=GRID, lw=0.7)
    ax.grid(True, which="minor", color=GRID, lw=0.35, alpha=0.6)
    w = np.logspace(-1, 2.3, 1500)
    asym = 20 + 40 * np.log10(np.minimum(w, 1)) - 20 * np.log10(np.maximum(w / 10, 1))
    for z, c in ((0.05, RED), (0.1, ORANGE), (0.3, GREEN)):
        s = 1j * w
        H = 10 * s ** 2 / ((s ** 2 + 2 * z * s + 1) * (1 + s / 10))
        ax.plot(w, 20 * np.log10(np.abs(H)), color=c, lw=1.4, label=fr"精确，$\zeta={z}$")
    ax.plot(w, asym, color=BLUE, lw=2.4, label="渐近线（与 ζ 无关）")
    ax.axhline(0, color=INK, lw=0.9)
    ax.text(0.16, -4, "$+40$", color=BLUE, fontsize=13)
    ax.text(3.0, 22, "$0$", color=BLUE, fontsize=13)
    ax.text(40, 10, "$-20$", color=BLUE, fontsize=13)
    ax.annotate("峰比平台高约 20 dB\n所以 $M_r\\approx10$，$\\zeta\\approx0.05$", (1, 40), (2.2, 36),
                fontsize=10.5, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(0.1, 200)
    ax.set_ylim(-25, 48)
    ax.legend(loc="lower right", fontsize=9.5)
    ax.set_xlabel(r"$\omega$ / (rad/s)")
    ax.set_ylabel(r"$L(\omega)$ / dB")
    save(fig, out("05-resonance.svg"))


# ---------- 题 5-11 的十幅奈氏图
def compress(H, R=3.2):
    """径向压缩：保持辐角和 |L|=1 的位置不变，把无穷远压到半径 R。"""
    r = np.abs(H)
    rp = R * r / (R - 1 + r)
    return rp * np.exp(1j * np.angle(H))


COUNT_CASES = [
    # 标签, P, ν, 分子, 分母, 期望 Z
    ("a", 0, 0, [20], np.polymul(np.polymul([1, 1], [0.5, 1]), [0.25, 1]), 2),
    ("b", 0, 1, [1], np.polymul([1, 0], np.polymul([2, 1], [1, 1])), 0),
    ("c", 0, 2, [1], np.polymul([1, 0, 0], [1, 1]), 2),
    ("d", 0, 2, [1, 1], np.polymul([1, 0, 0], [0.2, 1]), 0),
    ("e", 0, 3, [0.5, 1], [1, 0, 0, 0], 2),
    ("f", 0, 3, np.polymul([1, 1], [1, 1]), np.polymul([1, 0, 0, 0], [0.1, 1]), 0),
    ("g", 0, 1, np.polymul([1, 1], [1, 1]) * 100, np.polymul([1, 0], np.polymul(np.polymul([10, 1], [10, 1]), np.polymul([0.05, 1], [0.05, 1]))), 0),
    ("h", 1, 0, [2], [1, -1], 0),
    ("i", 1, 0, [0.7], [1, -1], 1),
    ("j", 1, 1, [1], np.polymul([1, 0], [1, -1]), 2),
]


def rhp_closed(num, den):
    cl = np.polyadd(den, num)
    return int(np.sum(np.roots(cl).real > 1e-9))


def fig_counting():
    fig, axes = plt.subplots(2, 5, figsize=(13.5, 6.0))
    for ax, (lab, P, nu, num, den, Zexp) in zip(axes.flat, COUNT_CASES):
        Z = rhp_closed(num, den)
        assert Z == Zexp, (lab, Z, Zexp)
        w = np.logspace(-3, 3, 6000)
        H = freq(num, den, w)
        Hc = compress(H)
        ax.axhline(0, color=GRID, lw=0.8, zorder=0)
        ax.axvline(0, color=GRID, lw=0.8, zorder=0)
        ax.plot([-3.4, -1], [0, 0], color=RED, lw=3, alpha=0.25, solid_capstyle="butt")
        ax.plot(Hc.real, Hc.imag, color=BLUE, lw=1.9)
        # 箭头：取曲线中段
        idx = np.argmin(np.abs(np.abs(H) - 1.2))
        idx = max(3, min(len(w) - 4, idx))
        mid_arrow(ax, Hc.real, Hc.imag, idx, color=BLUE, ms=17)
        # 补弧：从 ω=0+ 的方向逆着往回补 ν·90°（画在 ω=0 的方向上）
        if nu > 0:
            th0 = np.angle(H[0])
            ths = np.linspace(th0, th0 + nu * np.pi / 2, 200)
            # 起点（ω=0）在 th0+nu*90°，按 ω 增加方向画：从 th_end 顺时针到 th0
            arc = 3.2 * np.exp(1j * ths[::-1])
            ax.plot(arc.real * 0.99, arc.imag * 0.99, color=BLUE, lw=1.3, ls="--")
            mid_arrow(ax, arc.real * 0.99, arc.imag * 0.99, 100, color=BLUE, ms=15)
        ax.plot(-1, 0, "x", color=RED, ms=8, mew=2, zorder=6)
        ax.set_xlim(-3.5, 3.5)
        ax.set_ylim(-4.2, 3.5)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
        verdict = "稳定" if Z == 0 else f"不稳定，Z={Z}"
        ax.set_title(f"({lab})  P={P}，ν={nu}", fontsize=11.5)
        ax.text(0, -4.1, verdict, ha="center", va="bottom", fontsize=11.5,
                color=GREEN if Z == 0 else RED)
    fig.tight_layout(h_pad=1.2, w_pad=0.6)
    save(fig, out("05-counting.svg"))


def fig_nyquist():
    fig, ax = plt.subplots(figsize=(7.6, 5.4))
    T = 2
    w = np.logspace(-1.2, 2, 3000)
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(th), np.sin(th), color=MUTED, lw=0.9, ls="--")
    ax.axhline(0, color=GRID, lw=0.9, zorder=0)
    ax.axvline(0, color=GRID, lw=0.9, zorder=0)
    for K, c in ((1, BLUE), (1.5, ORANGE), (2, RED)):
        H = K / (1j * w * (T * 1j * w + 1) * (1j * w + 1))
        ax.plot(H.real, H.imag, color=c, lw=2, label=f"$K={K}$，交点 ${-2*K/3:.2f}$")
        i = np.argmin(np.abs(H.imag + 1.5))
        mid_arrow(ax, H.real, H.imag, i, color=c, ms=15)
        xg = -K * T / (T + 1)
        ax.plot(xg, 0, "o", mfc="white", mec=c, ms=7.5, mew=1.8, zorder=6)
    ax.plot(-1, 0, "x", color=INK, ms=11, mew=2.4, zorder=7)
    ax.annotate("临界点 $(-1,\\,j0)$", (-1, 0), (-2.9, 0.75), fontsize=11,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    # K=1 的剪切点与相角裕度
    wc = 0.5716
    Hc = 1 / (1j * wc * (2j * wc + 1) * (1j * wc + 1))
    ax.plot([0, Hc.real], [0, Hc.imag], color=GREEN, lw=1.1)
    ang = np.angle(Hc)
    arc_t = np.linspace(np.pi, 2 * np.pi + ang if ang < 0 else ang, 40)
    ax.plot(0.45 * np.cos(arc_t), 0.45 * np.sin(arc_t), color=GREEN, lw=1.3)
    ax.plot(Hc.real, Hc.imag, "o", color=GREEN, ms=6.5, zorder=6)
    ax.annotate(r"$\gamma\approx11.4°$（$K=1$）", (-0.43, -0.05), (-0.9, -0.9), fontsize=11, color=GREEN,
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.8))
    ax.text(0.62, 0.84, "单位圆", color=MUTED, fontsize=10.5)
    ax.set_xlim(-3.4, 1.3)
    ax.set_ylim(-2.3, 1.25)
    ax.set_aspect("equal")
    ax.set_xlabel(r"$\mathrm{Re}\,L(j\omega)$")
    ax.set_ylabel(r"$\mathrm{Im}\,L(j\omega)$")
    ax.legend(loc="lower left", fontsize=10)
    save(fig, out("05-nyquist.svg"))


def fig_margins():
    T, K = 2, 1
    w = np.logspace(-1, 0.6, 800)
    H = K / (1j * w * (T * 1j * w + 1) * (1j * w + 1))
    mag = 20 * np.log10(np.abs(H))
    ph = -90 - np.degrees(np.arctan(w)) - np.degrees(np.arctan(2 * w))
    fig, am, ap = bode_axes(figsize=(8.2, 5.8), ratios=(1, 1))
    am.plot(w, mag, color=BLUE, lw=2.2)
    am.axhline(0, color=INK, lw=1.0)
    ap.plot(w, ph, color=BLUE, lw=2.2)
    ap.axhline(-180, color=INK, lw=1.0)
    wc, wg = 0.5716, 1 / np.sqrt(2)
    phc = -90 - np.degrees(np.arctan(wc) + np.arctan(2 * wc))
    Lg = 20 * np.log10(2 / 3)
    for a in (am, ap):
        a.axvline(wc, color=GREEN, lw=1.0, ls="--")
        a.axvline(wg, color=RED, lw=1.0, ls="--")
    am.plot(wc, 0, "o", color=GREEN, ms=7, zorder=5)
    am.plot(wg, Lg, "o", color=RED, ms=7, zorder=5)
    arrow(am, (wg, 0), (wg, Lg), color=RED, ms=12, lw=2)
    am.annotate("幅值裕度 $h=-L(\\omega_g)=3.52$ dB", (wg, Lg / 2), (1.05, 6), fontsize=11, color=RED,
                arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
    am.text(wc * 0.96, -13, "$\\omega_c\\approx0.572$\n（过 0 dB）", color=GREEN, fontsize=11, ha="right")
    am.text(wg * 1.04, -13, "$\\omega_g=1/\\sqrt{2}$\n（过 $-180°$）", color=RED, fontsize=11)
    ap.plot(wc, phc, "o", color=GREEN, ms=7, zorder=5)
    arrow(ap, (wc, -180), (wc, phc), color=GREEN, ms=12, lw=2)
    ap.annotate("相角裕度 $\\gamma=180°+\\varphi(\\omega_c)\\approx11.4°$", (wc, -174), (0.11, -150),
                fontsize=11, color=GREEN, arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.8))
    ap.plot(wg, -180, "o", color=RED, ms=7, zorder=5)
    am.set_ylim(-22, 26)
    ap.set_ylim(-230, -110)
    ap.set_yticks([-120, -150, -180, -210])
    ap.set_yticklabels(["$-120$", "$-150$", "$-180$", "$-210$"])
    ap.set_xlim(0.1, 4)
    save(fig, out("05-margins.svg"))


# ---------------------------------------------------------------- 第六章
def fig_compensation():
    w = np.logspace(-2, 2, 800)
    lead = (1 + 1j * w / 0.2) / (1 + 1j * w / 5)
    lag = 1 / lead
    fig, am, ap = bode_axes(figsize=(8.2, 5.4), ratios=(1, 1))
    am.plot(w, 20 * np.log10(np.abs(lead)), color=BLUE, lw=2, label=r"超前 $\dfrac{1+s/0.2}{1+s/5}$")
    am.plot(w, 20 * np.log10(np.abs(lag)), color=RED, lw=2, ls="--", label=r"滞后 $\dfrac{1+s/5}{1+s/0.2}$")
    am.axhline(0, color=INK, lw=0.9)
    am.set_ylim(-34, 34)
    am.legend(loc="upper left", fontsize=10)
    pl = np.degrees(np.angle(lead))
    ap.plot(w, pl, color=BLUE, lw=2)
    ap.plot(w, -pl, color=RED, lw=2, ls="--")
    ap.axhline(0, color=INK, lw=0.9)
    phm = np.degrees(np.arcsin(24 / 26))
    ap.plot(1, phm, "o", color=BLUE, ms=6)
    ap.annotate(rf"最大超前 {phm:.1f}°，在 $\sqrt{{0.2\times5}}=1$ 处", (1, phm), (0.0115, 45), fontsize=10.5,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    for a in (am, ap):
        a.axvline(0.2, color=MUTED, lw=0.8, ls=":")
        a.axvline(5, color=MUTED, lw=0.8, ls=":")
    ap.set_ylim(-80, 80)
    ap.set_yticks([-60, -30, 0, 30, 60])
    ap.set_xlim(0.01, 100)
    save(fig, out("06-compensation.svg"))


if __name__ == "__main__":
    fig_poles()
    fig_feedback()
    fig_mason()
    fig_step()
    fig_locus()
    fig_bode()
    fig_reverse()
    fig_resonance()
    fig_counting()
    fig_nyquist()
    fig_margins()
    fig_compensation()
