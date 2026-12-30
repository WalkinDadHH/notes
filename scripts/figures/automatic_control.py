"""自动控制理论讲义插图。

输出到 docs/major/foundation/automatic-control/imgs/*.svg。
所有曲线都由传递函数直接计算，渐近线按折点公式画。
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import (BLUE, BLUE_FILL, GRAY_FILL, GREEN, GREEN_FILL, GRID, INK, MUTED,  # noqa: E402
                      ORANGE, PURPLE, RED, RED_FILL, W, arrow, clean_axes,
                      mid_arrow, plt, save)
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle  # noqa: E402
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
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc=fc, ec=INK, lw=1.4, zorder=3))
    ax.text(x, y, text, ha="center", va="center", fontsize=13, zorder=4)


def summer(ax, x, y, r=0.22):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.4))
    d = r * 0.7
    ax.plot([x - d, x + d], [y - d, y + d], color=INK, lw=1.0)
    ax.plot([x - d, x + d], [y + d, y - d], color=INK, lw=1.0)


def fig_poles():
    """s 平面上六个（对）极点，围着各自的脉冲响应。"""
    t = np.linspace(0, 6, 800)
    cases = [("1", [-1], lambda: np.exp(-t), "平稳衰减"), ("2", [-4], lambda: np.exp(-4 * t), "衰减更快"),
             ("3", [-0.5 + 4j], lambda: np.exp(-0.5 * t) * np.sin(4 * t), "振荡着衰减"),
             ("4", [4j], lambda: np.sin(4 * t), "等幅振荡"),
             ("5", [0.3 + 4j], lambda: np.exp(0.3 * t) * np.sin(4 * t), "越振越大"),
             ("6", [0.3], lambda: np.exp(0.3 * t), "一直增大")]
    cols = [BLUE, BLUE, BLUE, ORANGE, RED, RED]
    fig = plt.figure(figsize=(W, 6.6))
    gs = fig.add_gridspec(3, 3, height_ratios=[1.75, 0.8, 0.8], hspace=0.62, wspace=0.14)
    ax = fig.add_subplot(gs[0, :])
    ax.axvspan(-5, 0, color=GREEN_FILL, lw=0, zorder=0)
    ax.axvspan(0, 1.6, color=RED_FILL, lw=0, zorder=0)
    ax.axhline(0, color=INK, lw=1)
    ax.axvline(0, color=INK, lw=1)
    off = {"1": (0, 0.95), "2": (0, 0.95), "3": (-0.2, 0), "4": (0.13, 1.05), "5": (0.2, 0), "6": (0.2, 0.85)}
    for (n, ps, _, _), c in zip(cases, cols):
        for q in {ps[0], np.conj(ps[0])}:
            ax.plot(q.real, q.imag, "x", ms=9, mew=2.2, color=c, zorder=5)
        dx, dy = off[n]
        ax.text(ps[0].real + dx, ps[0].imag + dy, n, fontsize=12.5, color=c, ha="center", va="center", fontweight="bold",
                bbox=dict(fc="none", ec="none"))
    ax.text(-3.0, 2.4, "左半平面：会平息", color=GREEN, fontsize=12, ha="center")
    ax.text(0.98, -2.0, "右半平面：\n发散", color=RED, fontsize=12, ha="center", va="center")
    ax.set(xlim=(-5, 1.6), ylim=(-5.4, 5.8), xticks=[-4, -1, 0], yticks=[-4, 0, 4], xlabel=r"实部 $\sigma$", ylabel=r"虚部 $\omega$")
    ax.set_yticklabels(["$-4j$", "0", "$4j$"])
    ax.set_xticklabels(["−4", "−1", "0"])
    for k, ((n, _, y, note), c) in enumerate(zip(cases, cols)):
        a = fig.add_subplot(gs[1 + k // 3, k % 3])
        v = y()
        a.axhline(0, color=MUTED, lw=0.8)
        a.plot(t, v / max(1.0, np.abs(v).max()), color=c, lw=1.9)
        a.set(xlim=(0, 6), ylim=(-1.15, 1.15), xticks=[], yticks=[])
        a.spines["bottom"].set_visible(False)
        a.text(0, 1.33, f"{n}  {note}", fontsize=11.5, color=c)
    save(fig, out("00-poles.svg"))


def fig_feedback():
    fig = plt.figure(figsize=(W, 2.75))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set(xlim=(-0.35, 9.05), ylim=(-2.35, 1.63))
    summer(ax, 1.3, 0)
    summer(ax, 4.6, 0)
    box(ax, 2.95, 0, "$G_1(s)$")
    box(ax, 6.2, 0, "$G_2(s)$")
    box(ax, 4.6, -1.75, "$H(s)$")
    for a, b in ((0.35, 1.08), (1.52, 2.3), (3.6, 4.38), (4.82, 5.55), (6.85, 8.3)):
        arrow(ax, (a, 0), (b, 0))
    arrow(ax, (4.6, 1.15), (4.6, 0.22), color=RED, lw=1.9)
    ax.text(4.6, 1.36, "扰动 $N(s)$", fontsize=12.5, color=RED, ha="center", va="center")
    ax.plot(7.55, 0, "o", color=INK, ms=5.5)
    ax.plot([7.55, 7.55], [0, -1.75], color=INK, lw=1.6)
    arrow(ax, (7.55, -1.75), (5.25, -1.75))
    ax.plot([3.95, 1.3], [-1.75, -1.75], color=INK, lw=1.6)
    arrow(ax, (1.3, -1.75), (1.3, -0.22))
    for x, y, t in ((0.0, 0, "$R(s)$"), (1.92, 0.36, "$E(s)$"), (8.68, 0, "$C(s)$"), (2.5, -1.42, "$B(s)$"),
                    (0.9, 0.34, "+"), (0.98, -0.5, "−"), (4.22, 0.34, "+"), (4.88, 0.48, "+")):
        ax.text(x, y, t, fontsize=12.5, ha="center", va="center")
    save(fig, out("02-feedback.svg"))


def fig_mason():
    fig = plt.figure(figsize=(W, 2.9))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set(xlim=(-0.45, 7.95), ylim=(-1.65, 2.1))
    xs = np.array([0, 1.5, 3, 4.5, 6, 7.5])
    for i, g in enumerate(("$1$", "$a$", "$b$", "$c$", "$d$")):
        ax.plot(xs[i:i + 2], [0, 0], color=INK, lw=1.7)
        arrow(ax, (xs[i] + 0.7, 0), (xs[i] + 0.85, 0), ms=15, lw=0)
        ax.text(xs[i] + 0.75, 0.28, g, ha="center", va="center", fontsize=13)
    for k, (x, n) in enumerate(zip(xs, ("$R$", "$x_1$", "$x_2$", "$x_3$", "$x_4$", "$C$"))):
        ax.plot(x, 0, "o", mfc="white", mec=INK, ms=8, mew=1.7, zorder=5)
        ax.text(x + {1: -0.24, 4: 0.26}.get(k, 0), 0.36, n, ha="center", va="center", fontsize=12.5)
    th = np.linspace(0, np.pi, 80)

    def arc(x0, x1, h, c, lab, dy):
        """从 x0 到 x1 的半椭圆支路，顶点处画方向箭头。"""
        m, r = (x0 + x1) / 2, (x0 - x1) / 2
        ax.plot(m + r * np.cos(th), h * np.sin(th), color=c, lw=1.9, zorder=2)
        d = 0.1 * np.sign(x1 - x0)
        arrow(ax, (m - d, h), (m + d, h), color=c, ms=15, lw=0)
        ax.text(m, h + dy, lab, ha="center", va="center", fontsize=13, color=c)
    for i, lab in ((2, "$f$"), (3, "$g$"), (4, "$h$")):
        arc(xs[i], xs[i - 1], -0.85, RED, lab, -0.32)
    arc(xs[1], xs[4], 1.45, BLUE, "$e$", 0.32)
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
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(W, 7.0), gridspec_kw=dict(hspace=0.42))
    t = np.linspace(0, 14, 1400)
    lab = {0.1: (3.5, 1.76), 0.3: (3.6, 1.405), 0.5: (4.45, 1.2), 0.7: None, 1.0: (3.7, 0.8)}
    for z, c in zip(lab, (RED, ORANGE, GREEN, BLUE, INK)):
        a1.plot(t, step2(z, 1, t), color=c, lw=1.9)
    for z, x, y, c in ((0.1, 4.1, 1.68, RED), (0.3, 9.5, 1.44, None), (1.0, 3.6, 0.72, INK)):
        if c:
            a1.text(x, y, fr"$\zeta={z}$", color=c, fontsize=11.5, va="center")
    a1.annotate(r"$\zeta=0.3$", (3.95, 1.33), (5.35, 1.5), color=ORANGE, fontsize=11.5, va="center",
                arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.8))
    a1.annotate(r"$\zeta=0.5$", (4.35, 1.135), (5.95, 1.3), color=GREEN, fontsize=11.5, va="center",
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.8))
    a1.annotate(r"$\zeta=0.7$", (2.35, 0.79), (0.35, 1.08), color=BLUE, fontsize=11.5, va="center",
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8))
    a1.axhline(1, color=MUTED, lw=0.9, ls="--", zorder=1)
    a1.set(xlim=(0, 14), ylim=(0, 1.85), xlabel=r"$\omega_n t$", ylabel=r"$c(t)$", yticks=[0, 0.5, 1, 1.5])
    a1.set_title("阻尼比越小，振荡越厉害", fontsize=12)
    wn = np.sqrt(1000)
    z = 10 / wn
    wd = wn * np.sqrt(1 - z ** 2)
    t = np.linspace(0, 0.45, 3000)
    c = step2(z, wn, t)
    tp, Mp = np.pi / wd, np.exp(-np.pi * z / np.sqrt(1 - z ** 2))
    tr = (np.pi - np.arccos(z)) / wd
    i = np.where(np.abs(c - 1) > 0.05)[0][-1] + 1
    ts = t[i]
    a2.axhspan(0.95, 1.05, color=BLUE_FILL, lw=0)
    a2.axhline(1, color=MUTED, lw=0.9, ls="--", zorder=1)
    a2.plot(t, c, color=BLUE, lw=2.2)
    for x, y, col in ((tr, 1, INK), (tp, 1 + Mp, RED), (ts, c[i], GREEN)):
        a2.plot([x, x], [0, y], color=col, lw=1, ls=":")
        a2.plot(x, y, "o", color=col, ms=6.5, zorder=5)
    arrow(a2, (tp, 1), (tp, 1 + Mp), color=RED, lw=1.5, ms=10, style="<|-|>")
    a2.text(tp + 0.045, 1.4, f"峰值 {1 + Mp:.3f}，超调 {Mp:.1%}", color=RED, fontsize=11.5, va="center")
    a2.text(tr, 1.16, f"$t_r$={tr:.3f}", fontsize=11.5, ha="right")
    a2.text(tp + 0.005, 0.1, f"$t_p$={tp:.3f}", color=RED, fontsize=11.5)
    a2.text(ts + 0.005, 0.1, f"$t_s$≈{ts:.2f}，此后不出 ±5% 带", color=GREEN, fontsize=11.5)
    a2.set(xlim=(0, 0.45), ylim=(0, 1.55), xlabel="$t$ / s", ylabel=r"$c(t)$", yticks=[0, 0.5, 1, 1.5])
    a2.set_title(r"例：$s^2+20s+1000$，$\zeta=1/\sqrt{10}$", fontsize=12)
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
    fig, ax = plt.subplots(figsize=(W, 6.4))
    Ks = np.concatenate([np.linspace(0, 6.06, 400), np.linspace(6.07, 6.5, 200), np.linspace(6.5, 400, 3000)])
    R = track_roots(lambda K: [1, 7, 12, K], Ks)
    ax.axvspan(0, 3, color=RED_FILL, lw=0, zorder=0)
    ax.axhline(0, color=MUTED, lw=0.8, zorder=1)
    ax.axvline(0, color=INK, lw=1, zorder=1)
    sa, L = -7 / 3, 9
    for ang in np.radians([60, -60]):
        ax.plot([sa, sa + L * np.cos(ang)], [0, L * np.sin(ang)], color=MUTED, lw=1.1, ls="--")
    for k in range(3):
        re, im = R[:, k].real, R[:, k].imag
        m = (re > -8.5) & (np.abs(im) < 6.5)
        ax.plot(re[m], im[m], color=BLUE, lw=2.4)
        for Kt in (4.5, 40, 200):
            i = np.searchsorted(Ks, Kt)
            if -8.5 < re[i] < 2 and abs(im[i]) < 6:
                mid_arrow(ax, re, im, i, color=BLUE, ms=16)
    for q in (0, -3, -4):
        ax.plot(q, 0, "x", color=INK, ms=11, mew=2.4, zorder=5)
    bp, w = (-7 + np.sqrt(13)) / 3, np.sqrt(12)
    ax.plot([bp, 0, 0], [0, w, -w], "o", color=RED, ms=7, zorder=6, ls="none")
    ax.plot(sa, 0, "o", mfc="white", mec=MUTED, ms=6, mew=1.5, zorder=6)
    line = dict(arrowstyle="-", color=MUTED, lw=0.9)
    ax.annotate(f"分离点 {bp:.3f}\n$K^*$≈6.07".replace("-", "−"), (bp, -0.12), (-4.6, -3.2), fontsize=11.5, ha="center", va="center", arrowprops=line)
    ax.annotate("渐近线交点 −7/3", (sa, 0.12), (-5.4, 2.4), fontsize=11.5, color=MUTED, ha="center", va="center", arrowprops=line)
    ax.text(0.3, w - 0.45, "$\\pm j\\sqrt{12}$\n$K^*$=84", fontsize=11.5, va="top")
    ax.text(1.6, -1.0, "右半平面：\n不稳定", fontsize=11.5, color=RED, ha="center", va="center")
    ax.text(-1.5, 5.2, "渐近线 ±60°", fontsize=11.5, color=MUTED, ha="center")
    ax.text(-4.0, -0.62, "−4", ha="center", va="center", fontsize=11.5)
    ax.text(-3.0, -0.62, "−3", ha="center", va="center", fontsize=11.5)
    ax.set(xlim=(-8, 3), ylim=(-6, 6), xlabel=r"$\mathrm{Re}\,s$", ylabel=r"$\mathrm{Im}\,s$")
    ax.set_aspect("equal")
    save(fig, out("04-locus.svg"))


# ---------------------------------------------------------------- 第五章
def logx(ax):
    ax.set_xscale("log")
    plain_log(ax)
    ax.grid(True, which="major", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def bode_axes(h=6.0, ratios=(1.25, 1)):
    fig, (am, ap) = plt.subplots(2, 1, figsize=(W, h), sharex=True,
                                 gridspec_kw={"height_ratios": ratios, "hspace": 0.1})
    for a in (am, ap):
        logx(a)
    am.tick_params(axis="x", which="both", length=0)
    am.set_ylabel(r"$L(\omega)$ / dB")
    ap.set_ylabel(r"$\varphi(\omega)$ / (°)")
    ap.set_xlabel(r"$\omega$ / (rad/s)")
    return fig, am, ap


def slope(ax, w, L, t, dx=1.0, dy=0, c=None):
    ax.text(w * dx, L + dy, t, color=c or BLUE, fontsize=11.5, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1))


def fig_bode():
    den = np.polymul([1, 0, 0], np.polymul([1, 1], [10, 1]))
    w = np.logspace(-2, 1.3, 800)
    mag = 20 * np.log10(np.abs(freq([200], den, w)))
    phi = lambda v: -180 - np.degrees(np.arctan(v)) - np.degrees(np.arctan(10 * v))

    def asym(v):
        return 20 * np.log10(200) - 40 * np.log10(v) - np.where(v > 0.1, 20 * np.log10(v / 0.1), 0) - np.where(v > 1, 20 * np.log10(v), 0)
    fig, am, ap = bode_axes()
    for a in (am, ap):
        for wc in (0.1, 1):
            a.axvline(wc, color=MUTED, lw=0.9, ls=":")
    am.plot(w, asym(w), color=BLUE, lw=2.6)
    am.plot(w, mag, color=INK, lw=1.2, ls="--")
    am.axhline(0, color=INK, lw=1)
    ap.plot(w, phi(w), color=BLUE, lw=2.2)
    for wc, t in ((0.1, "转折 0.1，86.02 dB"), (1, "转折 1，26.02 dB")):
        am.plot(wc, asym(wc), "o", color=RED, ms=6.5, zorder=5)
        am.text(wc * 1.12, asym(wc) + 11, t, fontsize=11.5)
        ap.plot(wc, phi(wc), "o", color=RED, ms=6.5, zorder=5)
        ap.text(wc * 1.12, phi(wc) + 9, f"−{-phi(wc):.1f}°", fontsize=11.5)
    for v, t in ((0.03, "−40"), (0.3, "−60"), (5, "−80")):
        slope(am, v, asym(v), t, 0.62 if v > 0.1 else 0.7, -19)
    am.text(0.0115, -62, "数字是斜率，dB/dec", color=BLUE, fontsize=11)
    am.text(0.0115, 14, "实线：渐近线\n虚线：精确", fontsize=11, bbox=dict(fc="white", ec="none", pad=0.5))
    am.set_ylim(-80, 135)
    ap.set_yticks([-180, -225, -270, -315, -360], labels=["−180", "−225", "−270", "−315", "−360"])
    ap.set(ylim=(-368, -172), xlim=(0.01, 20))
    save(fig, out("05-bode.svg"))


def fig_reverse():
    fig, ax = plt.subplots(figsize=(W, 4.6))
    logx(ax)
    w1, w2, wc = np.sqrt(10), 100 * np.sqrt(10), 10 ** 1.5

    def asym(v):
        return 40 - 40 * np.log10(v) + np.where(v > w1, 20 * np.log10(v / w1), 0) - np.where(v > w2, 20 * np.log10(v / w2), 0)
    w = np.logspace(-0.55, 3.5, 600)
    ax.axhline(0, color=INK, lw=1)
    we = np.logspace(np.log10(w1), 1.25, 50)
    ax.plot(we, 40 - 40 * np.log10(we), color=MUTED, lw=1.5, ls="--")
    ax.plot(w, asym(w), color=BLUE, lw=2.6)
    ax.plot([w1, w2], [20, -20], "o", color=INK, ms=6, ls="none", zorder=5)
    ax.plot(10, 0, "o", mfc="white", mec=INK, ms=8, mew=1.8, zorder=5)
    ax.plot(wc, 0, "o", color=RED, ms=7, zorder=5)
    ax.text(w1 * 1.2, 23, r"$\omega_1=\sqrt{10}$，20 dB", fontsize=11.5)
    ax.text(w2 * 1.15, -17, "$\\omega_2=100\\sqrt{10}$\n−20 dB", fontsize=11.5, va="bottom")
    ax.annotate("延长线在 10 处过 0 dB，\n所以 $K=100$", (10, -1.5), (3.0, -28), fontsize=11.5, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.text(wc * 1.15, 5, "真正的剪切频率 31.6", fontsize=11.5, color=RED)
    for v, t in ((0.95, "−40"), (90, "−20"), (1000, "−40")):
        slope(ax, v, float(asym(np.array(v))), t, 0.62, -5)
    ax.set(xlim=(0.3, 3000), ylim=(-52, 62), xlabel=r"$\omega$ / (rad/s)", ylabel=r"$L(\omega)$ / dB")
    save(fig, out("05-reverse.svg"))


def fig_resonance():
    fig, ax = plt.subplots(figsize=(W, 4.6))
    logx(ax)
    w = np.logspace(-1, 2.3, 3000)
    asym = 20 + 40 * np.log10(np.minimum(w, 1)) - 20 * np.log10(np.maximum(w / 10, 1))
    ax.axhline(0, color=INK, lw=1)
    ax.plot(w, asym, color=BLUE, lw=2.6)
    for z, c in ((0.3, GREEN), (0.1, ORANGE), (0.05, RED)):
        s = 1j * w
        L = 20 * np.log10(np.abs(10 * s ** 2 / ((s ** 2 + 2 * z * s + 1) * (1 + s / 10))))
        ax.plot(w, L, color=c, lw=1.7)
        k = np.argmax(L)
        ax.annotate(fr"$\zeta={z}$", (w[k], L[k]), (0.42, L[k] + (0 if z < 0.3 else 1)), color=c, fontsize=11.5, ha="right", va="center",
                    arrowprops=dict(arrowstyle="-", color=c, lw=0.8))
    arrow(ax, (1.55, 20), (1.55, 40), style="<|-|>", lw=1.4, ms=10)
    ax.plot([1, 1.9], [40, 40], color=MUTED, lw=0.9, ls=":")
    ax.text(1.75, 33.5, "高出平台约 20 dB，\n所以 $M_r$≈10，$\\zeta$≈0.05", fontsize=11.5, va="center")
    for v, L, t in ((0.24, -5, "+40"), (4.0, 20, "0"), (45, 7, "−20")):
        slope(ax, v, L, t, 1.35 if v < 1 else 0.85, -6)
    ax.text(2.2, -14, "蓝线是渐近线，与 $\\zeta$ 无关", fontsize=11.5, color=BLUE, va="center")
    ax.set(xlim=(0.1, 200), ylim=(-25, 46), xlabel=r"$\omega$ / (rad/s)", ylabel=r"$L(\omega)$ / dB")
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
    fig, axes = plt.subplots(4, 3, figsize=(W, 9.4), gridspec_kw=dict(hspace=0.3, wspace=0.04))
    for ax, (lab, P, nu, num, den, Zexp) in zip(axes.flat, COUNT_CASES):
        Z = rhp_closed(num, den)
        assert Z == Zexp, (lab, Z, Zexp)
        c = GREEN if Z == 0 else RED
        w = np.logspace(-3, 3, 6000)
        H = freq(num, den, w)
        Hc = compress(H)
        ax.plot([-3.4, 3.4], [0, 0], color="#C3C9CD", lw=0.9, zorder=0)
        ax.plot([0, 0], [-3.4, 3.4], color="#C3C9CD", lw=0.9, zorder=0)
        ax.plot([-3.4, -1], [0, 0], color=RED, lw=5, alpha=0.28, solid_capstyle="butt", zorder=1)
        ax.plot(Hc.real, Hc.imag, color=BLUE, lw=2.2)
        idx = np.clip(np.argmin(np.abs(np.abs(H) - 1.2)), 3, len(w) - 4)
        mid_arrow(ax, Hc.real, Hc.imag, idx, color=BLUE, ms=15)
        if nu > 0:   # 增补段：从 ω=0 起顺时针补 ν·90° 到 ω=0+
            th0 = np.angle(H[0])
            arc = 3.17 * np.exp(1j * np.linspace(th0 + nu * np.pi / 2, th0, 200))
            ax.plot(arc.real, arc.imag, color=BLUE, lw=1.6, ls="--")
            mid_arrow(ax, arc.real, arc.imag, 100, color=BLUE, ms=14)
        ax.plot(-1, 0, "x", color=INK, ms=8, mew=2.2, zorder=6)
        ax.set(xlim=(-3.5, 3.5), ylim=(-3.5, 3.5))
        ax.set_aspect("equal")
        ax.set_axis_off()
        ax.set_title(f"$P$={P}，$\\nu$={nu}", fontsize=11.5)
        ax.text(3.45, 3.3, "稳定" if Z == 0 else f"不稳定\n$Z$={Z}", ha="right", va="top", fontsize=11.5, color=c,
                bbox=dict(fc="white", ec="none", pad=0.5))
    k = axes[3, 1]
    k.set_axis_off()
    axes[3, 2].set_axis_off()
    k.set(xlim=(0, 10), ylim=(0, 10))
    for y, t, kw in ((8.2, "频率特性，$\\omega>0$", dict(color=BLUE, lw=2.2)), (6.2, "增补段", dict(color=BLUE, lw=1.6, ls="--")),
                     (4.2, "数穿越的 (−∞, −1) 段", dict(color=RED, lw=5, alpha=0.28))):
        k.plot([0.8, 3.0], [y, y], **kw)
        k.text(3.7, y, t, fontsize=11.5, va="center", clip_on=False)
    k.plot(1.9, 2.2, "x", color=INK, ms=8, mew=2.2)
    k.text(3.7, 2.2, "临界点 −1", fontsize=11.5, va="center")
    save(fig, out("05-counting.svg"))


def fig_nyquist():
    fig, ax = plt.subplots(figsize=(W, 5.2))
    T = 2
    w = np.logspace(-1.2, 2, 3000)
    th = np.linspace(0, 2 * np.pi, 300)
    ax.axhline(0, color="#C3C9CD", lw=0.9, zorder=0)
    ax.axvline(0, color="#C3C9CD", lw=0.9, zorder=0)
    ax.plot(np.cos(th), np.sin(th), color=MUTED, lw=1.1, ls="--")
    for K, c, t, x in ((1, BLUE, "$K$=1\n稳定", -1.62), (1.5, ORANGE, "$K$=1.5\n临界", -2.35), (2, RED, "$K$=2\n不稳定", -3.0)):
        H = K / (1j * w * (T * 1j * w + 1) * (1j * w + 1))
        ax.plot(H.real, H.imag, color=c, lw=2.2)
        mid_arrow(ax, H.real, H.imag, np.argmin(np.abs(H.imag + 1.2)), color=c, ms=16)
        ax.plot(-K * T / (T + 1), 0, "o", mfc="white", mec=c, ms=8, mew=2, zorder=6)
    for x, y, t, c in ((-1.4, -1.95, "$K$=1，稳定", BLUE), (-2.75, 0.32, "$K$=2，不稳定", RED)):
        ax.text(x, y, t, color=c, fontsize=11.5, ha="left", va="center")
    ax.annotate("$K$=1.5，临界", (-1.62, -0.5), (-3.2, -0.5), color=ORANGE, fontsize=11.5, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.9))
    ax.plot(-1, 0, "x", color=INK, ms=12, mew=2.6, zorder=7)
    ax.annotate("临界点 −1", (-1, 0.07), (-1.35, 1.08), fontsize=11.5, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    wc = 0.5716
    Hc = 1 / (1j * wc * (2j * wc + 1) * (1j * wc + 1))
    a = np.linspace(np.pi, 2 * np.pi + np.angle(Hc), 40)
    ax.fill(np.r_[0, np.cos(a), 0], np.r_[0, np.sin(a), 0], color=GREEN, alpha=0.3, lw=0)
    ax.plot([0, Hc.real], [0, Hc.imag], color=GREEN, lw=1.8)
    ax.plot(Hc.real, Hc.imag, "o", color=GREEN, ms=7, zorder=6)
    ax.annotate("相角裕度 11.4°（$K$=1）", (-0.7, -0.08), (0.05, -1.35), fontsize=11.5, color=GREEN, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.9))
    ax.text(0.86, 0.98, "单位圆", color=MUTED, fontsize=11.5, ha="left", va="center")
    ax.set(xlim=(-3.3, 1.75), ylim=(-2.25, 1.3), xlabel=r"$\mathrm{Re}\,L(j\omega)$", ylabel=r"$\mathrm{Im}\,L(j\omega)$",
           xticks=[-3, -2, -1, 0, 1], yticks=[-2, -1, 0, 1])
    ax.set_aspect("equal")
    save(fig, out("05-nyquist.svg"))


def fig_margins():
    w = np.logspace(-1, 0.6, 800)
    H = 1 / (1j * w * (2j * w + 1) * (1j * w + 1))
    phi = lambda v: -90 - np.degrees(np.arctan(v)) - np.degrees(np.arctan(2 * v))
    wc, wg, Lg = 0.5716, 1 / np.sqrt(2), 20 * np.log10(2 / 3)
    fig, am, ap = bode_axes(6.0, (1, 1))
    am.axhline(0, color=INK, lw=1.1)
    ap.axhline(-180, color=INK, lw=1.1)
    # 沿 ωc 从 0 dB 往下看相频；沿 ωg 从 −180° 往上看幅频
    am.plot([wc, wc], [0, -22], color=GREEN, lw=1.3, ls="--")
    ap.plot([wc, wc], [phi(wc), -110], color=GREEN, lw=1.3, ls="--")
    am.plot([wg, wg], [Lg, -22], color=RED, lw=1.3, ls="--")
    ap.plot([wg, wg], [-180, -110], color=RED, lw=1.3, ls="--")
    am.plot(w, 20 * np.log10(np.abs(H)), color=BLUE, lw=2.4)
    ap.plot(w, phi(w), color=BLUE, lw=2.4)
    am.plot([wg, wg], [0, Lg], color=RED, lw=5, solid_capstyle="butt", zorder=4)
    ap.plot([wc, wc], [-180, phi(wc)], color=GREEN, lw=5, solid_capstyle="butt", zorder=4)
    am.plot(wc, 0, "o", color=GREEN, ms=7.5, zorder=6)
    ap.plot(wg, -180, "o", color=RED, ms=7.5, zorder=6)
    am.text(0.84, 5, "幅值裕度 $h$=3.52 dB", fontsize=11.5, color=RED)
    ap.text(0.52, -171, "相角裕度 $\\gamma$≈11.4°", fontsize=11.5, color=GREEN, ha="right", va="center")
    am.text(0.53, -17, "$\\omega_c$≈0.572", color=GREEN, fontsize=11.5, ha="right", va="center")
    am.text(0.76, -17, "$\\omega_g$=0.707", color=RED, fontsize=11.5, va="center")
    am.set_ylim(-22, 26)
    am.set_yticks([-20, -10, 0, 10, 20], labels=["−20", "−10", "0", "10", "20"])
    ap.set(ylim=(-230, -110), xlim=(0.1, 4))
    ap.set_yticks([-120, -150, -180, -210], labels=["−120", "−150", "−180", "−210"])
    save(fig, out("05-margins.svg"))


# ---------------------------------------------------------------- 第六章
def fig_compensation():
    w = np.logspace(-2, 2, 800)
    lead = (1 + 1j * w / 0.2) / (1 + 1j * w / 5)
    L, pl = 20 * np.log10(np.abs(lead)), np.degrees(np.angle(lead))
    fig, am, ap = bode_axes(5.8, (1, 1))
    for a, y in ((am, L), (ap, pl)):
        for v in (0.2, 5):
            a.axvline(v, color=MUTED, lw=0.9, ls=":")
        a.axhline(0, color=INK, lw=1)
        a.plot(w, y, color=BLUE, lw=2.3)
        a.plot(w, -y, color=RED, lw=2.3, ls="--")
    am.text(0.013, 21, r"超前 $\frac{1+s/0.2}{1+s/5}$", color=BLUE, fontsize=14, va="center")
    am.text(0.013, -21, r"滞后 $\frac{1+s/5}{1+s/0.2}$", color=RED, fontsize=14, va="center")
    am.text(9, 20, "抬高频", color=BLUE, fontsize=11.5, va="center")
    am.text(9, -20, "压高频", color=RED, fontsize=11.5, va="center")
    phm = np.degrees(np.arcsin(24 / 26))
    ap.plot(1, phm, "o", color=BLUE, ms=7, zorder=5)
    ap.text(1, phm + 7, f"最大超前 {phm:.1f}°", color=BLUE, fontsize=11.5, ha="center", va="bottom")
    ap.plot([1, 1], [0, phm], color=BLUE, lw=1, ls=":")
    ap.text(1.12, 14, r"$\omega=1$", fontsize=11.5, va="center")
    am.set_ylim(-34, 34)
    am.set_yticks([-20, 0, 20], labels=["−20", "0", "20"])
    ap.set(ylim=(-85, 92), xlim=(0.01, 100))
    ap.set_yticks([-60, -30, 0, 30, 60], labels=["−60", "−30", "0", "30", "60"])
    save(fig, out("06-compensation.svg"))


def fig_add():
    """同一对开环极点，加零点或加极点以后根轨迹怎么变。"""
    Ks = np.concatenate([[0], np.logspace(-3, 3, 6000)])
    cases = [("原系统", [], [0, -2], BLUE), ("加零点 −4", [-4], [0, -2], GREEN), ("加极点 −4", [], [0, -2, -4], RED)]
    fig, axs = plt.subplots(1, 3, figsize=(W, 3.9), sharey=True, gridspec_kw={"wspace": 0.08})
    for ax, (name, zs, ps, c) in zip(axs, cases):
        num, den = np.poly(zs), np.poly(ps)
        R = track_roots(lambda K: np.polyadd(den, K * np.atleast_1d(num)), Ks)
        ax.axvspan(0, 2.5, color=RED_FILL, lw=0, zorder=0)
        ax.axhline(0, color=MUTED, lw=0.8, zorder=1)
        ax.axvline(0, color=INK, lw=1, zorder=1)
        for k in range(R.shape[1]):
            re, im = R[:, k].real, R[:, k].imag
            ax.plot(re, im, color=c, lw=2.3)
            hit = np.where(np.abs(im) > 1.9)[0]
            if len(hit):
                mid_arrow(ax, re, im, hit[0], color=c, ms=15)
        ax.plot(ps, [0] * len(ps), "x", color=INK, ms=9, mew=2.2, zorder=5, ls="none")
        if zs:
            ax.plot(zs, [0], "o", mfc="white", mec=INK, ms=8, mew=1.8, zorder=5)
        ax.set_title(name, fontsize=13, color=c)
        ax.set(xlim=(-8, 2.5), ylim=(-5, 5), xlabel=r"$\mathrm{Re}\,s$")
        ax.set_xticks([-8, -4, 0], labels=["−8", "−4", "0"])
        ax.set_yticks([-4, 0, 4], labels=["−4", "0", "4"])
        ax.set_aspect("equal")
    axs[0].set_ylabel(r"$\mathrm{Im}\,s$")
    save(fig, out("04-add.svg"))


def fig_laglead():
    """滞后-超前网络：低频滞后，中频超前。"""
    w = np.logspace(-3, 3.3, 1200)
    s = 1j * w
    H = (1 + s / 0.5) * (1 + s / 5) / ((1 + s / 0.05) * (1 + s / 50))
    L, p = 20 * np.log10(np.abs(H)), np.degrees(np.angle(H))
    w1 = np.sqrt(0.05 * 50)
    fig, am, ap = bode_axes(5.6, (1, 1))
    for a, y in ((am, L), (ap, p)):
        a.axvspan(1e-3, w1, color=RED_FILL, lw=0, zorder=0)
        a.axvspan(w1, 2e3, color=GREEN_FILL, lw=0, zorder=0)
        a.axhline(0, color=INK, lw=1)
        a.plot(w, y, color=BLUE, lw=2.4)
    am.text(0.0016, -17, "滞后部分", color=RED, fontsize=12.5, va="center")
    am.text(900, -17, "超前部分", color=GREEN, fontsize=12.5, va="center", ha="right")
    ap.plot(w1, 0, "o", color=INK, ms=6, zorder=5)
    ap.annotate("相角由负变正", (w1, 0), (0.02, 38), fontsize=11.5, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    am.set_ylim(-25, 6)
    am.set_yticks([-20, -10, 0], labels=["−20", "−10", "0"])
    ap.set(ylim=(-70, 70), xlim=(1e-3, 2e3))
    ap.set_yticks([-60, -30, 0, 30, 60], labels=["−60", "−30", "0", "30", "60"])
    save(fig, out("06-laglead.svg"))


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
    fig_add()
    fig_laglead()
