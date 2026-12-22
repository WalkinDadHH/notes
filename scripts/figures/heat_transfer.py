"""传热学讲义插图，输出到 docs/major/foundation/heat-transfer/imgs/*.svg。

数值图按讲义例题的参数或公式计算；注明“示意”的只表示形状。
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import (BLUE, BLUE_FILL, GRAY_FILL, GREEN, INK, MUTED, ORANGE,  # noqa: E402
                      RED, RED_FILL, arrow, clean_axes, plt, save)
from figstyle import GRID, HEAT, ORANGE_FILL, W  # noqa: E402
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "docs", "major", "foundation", "heat-transfer", "imgs")


def out(name):
    return os.path.join(OUT, name)


def resistor(ax, x0, x1, y, label, color=INK, dy=0.34):
    """水平热阻：导线 + 方框 + 上方文字。"""
    w, m = (x1 - x0) * 0.46, (x0 + x1) / 2
    ax.plot([x0, m - w / 2], [y, y], color=INK, lw=1.5)
    ax.plot([m + w / 2, x1], [y, y], color=INK, lw=1.5)
    ax.add_patch(Rectangle((m - w / 2, y - 0.14), w, 0.28, fc="white", ec=color, lw=1.6))
    ax.text(m, y + dy, label, ha="center", va="center", fontsize=19 if "frac" in label else 12.5, color=color)


def node(ax, x, y, label, dx=0, dy=-0.36, color=INK, **kw):
    ax.plot(x, y, "o", ms=6, mfc="white", mec=color, mew=1.6, zorder=5)
    kw.setdefault("ha", "center")
    ax.text(x + dx, y + dy, label, va="center", fontsize=13, color=color, **kw)


def slant_resistor(ax, p, q, label, off):
    """斜的热阻。"""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    L = np.hypot(*d)
    u = d / L
    n = np.array([-u[1], u[0]])
    a, b = p + u * (L / 2 - 0.42), p + u * (L / 2 + 0.42)
    ax.plot(*zip(p, a), color=INK, lw=1.5)
    ax.plot(*zip(b, q), color=INK, lw=1.5)
    c = np.array([a + n * 0.14, b + n * 0.14, b - n * 0.14, a - n * 0.14, a + n * 0.14])
    ax.plot(c[:, 0], c[:, 1], color=INK, lw=1.6)
    m = (p + q) / 2 + np.array(off)
    ax.text(m[0], m[1], label, ha="center", va="center", fontsize=19)


def deg(v, n=1):
    return f"{v:.{n}f} ℃".replace("-", "−")


def fig_wall():
    """0.10 例题：砖墙剖面 + 温度分布 + 串联热阻，三者横向对齐。"""
    r = np.array([1 / 8, 0.24 / 0.7, 1 / 23])
    q = 25 / r.sum()
    tw1, tw2 = 20 - q * r[0], -5 + q * r[2]
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(W, 5.4), height_ratios=[3.3, 1], gridspec_kw=dict(hspace=0.06))
    # 墙体剖面：砖缝
    ax.add_patch(Rectangle((3, -9), 3, 33, fc="#F4E4D9", ec="none"))
    for k in range(12):
        y = -9 + k * 33 / 11
        ax.plot([3, 6], [y, y], color="white", lw=1.6, gid="bg", zorder=1)
        if k < 11:
            for x in ((3.75, 5.25) if k % 2 else (4.5,)):
                ax.plot([x, x], [y, y + 3], color="white", lw=1.6, gid="bg", zorder=1)
    for x in (3, 6):
        ax.plot([x, x], [-9, 24], color=INK, lw=1.3)
    # 两侧贴壁的空气层
    ax.axvspan(2, 3, ymin=0, ymax=1, color=RED_FILL, lw=0, alpha=0.55)
    ax.axvspan(6, 7, ymin=0, ymax=1, color=BLUE_FILL, lw=0, alpha=0.75)
    s = np.linspace(0, 1, 50)
    ax.plot(np.r_[0, 2 + s], np.r_[20, 20 - (20 - tw1) * s ** 3], color=RED, lw=2.2)
    ax.plot([3, 6], [tw1, tw2], color=INK, lw=2.2)
    ax.plot(np.r_[6 + s, 8.2], np.r_[tw2 + (-5 - tw2) * (1 - (1 - s) ** 3), -5], color=BLUE, lw=2.2)
    for x, y in ((3, tw1), (6, tw2)):
        ax.plot(x, y, "o", ms=6, mfc="white", mec=INK, mew=1.5, zorder=5)
    ax.text(0.1, 21.4, "室内空气 20 ℃", color=RED, ha="left", fontsize=11.5)
    ax.text(6.2, -7.8, "室外空气 −5 ℃", color=BLUE, ha="left", fontsize=11.5)
    ax.text(3.2, tw1 + 1.2, deg(tw1), fontsize=11.5)
    ax.text(5.8, tw2 - 3.0, deg(tw2), fontsize=11.5, ha="right")
    ax.text(4.5, 21.4, "砖墙 0.24 m", ha="center", fontsize=11.5)
    # 右侧：25 ℃ 的总温降是怎么分的（与左轴同一刻度）
    for a, b, c, t in ((20, tw1, RED, "内侧空气层"), (tw1, tw2, INK, "砖墙"), (tw2, -5, BLUE, "外侧空气层")):
        ax.plot([8.75, 8.75], [a - 0.15, b + 0.15], color=c, lw=7, solid_capstyle="butt")
        ax.text(9.05, (a + b) / 2, f"{t}\n降 {a - b:.1f} ℃", color=c, fontsize=11, va="center", linespacing=1.25)
    ax.set_xlim(0, 11)
    ax.set_ylim(-9, 24)
    ax.set_xticks([])
    ax.set_yticks([-5, 0, 5, 10, 15, 20])
    ax.set_ylabel("温度 / ℃")
    ax.spines["bottom"].set_visible(False)
    bx.set_axis_off()
    bx.set_xlim(0, 11)
    bx.set_ylim(-0.75, 0.85)
    for a, b, t in ((0.4, 3, "0.125"), (3, 6, "0.343"), (6, 8.2, "0.043")):
        resistor(bx, a, b, 0, t, dy=0.42)
    for x, t in ((0.4, "20"), (3, f"{tw1:.1f}"), (6, f"−{-tw2:.1f}"), (8.2, "−5")):
        node(bx, x, 0, t)
    bx.text(9.05, 0.42, "热阻", fontsize=11, va="center", color=MUTED)
    bx.text(9.05, 0.0, "m$^2$·K/W", fontsize=11, va="center", color=MUTED)
    bx.text(9.05, -0.42, f"$q$ = {q:.1f} W/m$^2$", fontsize=11, va="center")
    save(fig, out("00-wall.svg"))


def fig_fin():
    """例题的两片肋：剖面按温度着色，曲线与剖面共用横轴；右侧肋效率。"""
    fig = plt.figure(figsize=(W, 4.5))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 2.1], width_ratios=[1.25, 1], hspace=0.08, wspace=0.34)
    fx, ax, bx = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[:, 1])
    x = np.linspace(0, 1, 200)
    for mH, c, n, y in ((0.447, BLUE, "铝", 1.5), (1.633, RED, "不锈钢", 0.5)):
        th = np.cosh(mH * (1 - x)) / np.cosh(mH)
        fx.imshow(th[None, :], extent=(0, 1, y - 0.17, y + 0.17), aspect="auto", cmap=HEAT, vmin=0, vmax=1, zorder=2)
        fx.add_patch(Rectangle((0, y - 0.17), 1, 0.34, fc="none", ec=INK, lw=1, zorder=3))
        fx.text(1.0, y + 0.23, n, ha="right", va="bottom", fontsize=11, color=c)
        ax.plot(x, th, color=c, lw=2.2)
        ax.text(0.97, 1 / np.cosh(mH) - 0.05, f"{n}：肋端剩 {100 / np.cosh(mH):.0f}%", color=c, ha="right", va="top", fontsize=11)
        e = np.tanh(mH) / mH
        bx.plot(mH, e, "o", ms=7, mfc="white", mec=c, mew=1.8, zorder=5)
        bx.text(mH + 0.22, e + 0.02, f"{n} {e:.2f}", color=c, fontsize=11)
    fx.add_patch(Rectangle((-0.09, 0), 0.09, 2, fc=RED, ec=INK, lw=1))
    fx.set(xlim=(-0.09, 1.0), ylim=(-0.02, 2.05))
    fx.set_axis_off()
    fx.set_title("肋片越往外越凉", fontsize=11.5)
    ax.set(xlim=(-0.09, 1.0), ylim=(0, 1.08), xlabel="离肋根的距离 $x/H$", ylabel=r"过余温度 $\theta/\theta_0$")
    ax.set_xticks([0, 0.5, 1])
    m = np.linspace(0.01, 4, 200)
    bx.plot(m, np.tanh(m) / m, color=INK, lw=2)
    bx.set(xlim=(0, 4), ylim=(0, 1.08), xlabel="$mH$", ylabel=r"肋效率 $\eta_f$")
    bx.set_title("$mH$ 越大，效率越低", fontsize=11.5)
    save(fig, out("02-fin.svg"))


def fig_lumped():
    """钢球冷却，时间常数 119.6 s；上排钢球按温度着色，与曲线同一时间轴。"""
    tc = 119.6
    t = np.linspace(0, 560, 300)
    f = lambda s: 20 + 380 * np.exp(-s / tc)
    fig, (tx, ax) = plt.subplots(2, 1, figsize=(W, 4.7), sharex=True, height_ratios=[1, 3.2], gridspec_kw=dict(hspace=0.04))
    for n in range(5):
        x, y = n * tc, f(n * tc)
        tx.scatter(x, 0.42, s=620, color=HEAT((y - 20) / 380), ec=INK, lw=1.1, zorder=4, clip_on=False)
        tx.text(x, 0.92, ["0", r"$\tau_c$", r"$2\tau_c$", r"$3\tau_c$", r"$4\tau_c$"][n], ha="center", va="bottom", fontsize=11.5)
        ax.plot([x, x], [y, 455], color=MUTED, lw=0.8, ls=":", zorder=0, clip_on=False)
        ax.plot(x, y, "o", ms=6.5, mfc="white", mec=RED, mew=1.7, zorder=5, clip_on=False)
        if n:
            ax.text(x + 9, y + 14, f"剩 {np.exp(-n) * 100:.1f}%", fontsize=11.5)
    tx.set_ylim(0, 1.3)
    tx.set_axis_off()
    ax.plot(t, f(t), color=RED, lw=2.3)
    ax.axhline(20, color=BLUE, ls="--", lw=1.3)
    ax.text(8, 27, "空气 20 ℃", color=BLUE, ha="left", va="bottom", fontsize=11.5)
    ax.set(xlim=(0, 560), ylim=(0, 430), xlabel=r"时间 $\tau$ / s", ylabel="钢球温度 / ℃")
    ax.set_yticks([0, 100, 200, 300, 400])
    save(fig, out("03-lumped.svg"))


def fig_nodes():
    """四种节点代表的元体：网格、固体区、元体、导热与对流方向。"""
    fig, axes = plt.subplots(2, 2, figsize=(W, 6.0), gridspec_kw=dict(wspace=0.06, hspace=0.16))
    S = 1.42
    data = [
        ("内部节点", "完整元体", [(-S, -S, 2 * S, 2 * S)], [(-.5, -.5, 1, 1)], [(-1, 0), (1, 0), (0, 1), (0, -1)], [], []),
        ("平直边界", "½ 元体", [(-S, -S, S, 2 * S)], [(-.5, -.5, .5, 1)], [(-1, 0), (0, 1), (0, -1)],
         [((0, -S), (0, S))], [((0.75, y), (0.1, y)) for y in (-.3, .3)]),
        ("外角点", "¼ 元体", [(-S, -S, S, S)], [(-.5, -.5, .5, .5)], [(-1, 0), (0, -1)],
         [((0, -S), (0, 0)), ((-S, 0), (0, 0))], [((.75, -.27), (.1, -.27)), ((-.27, .75), (-.27, .1))]),
        ("内角点", "¾ 元体", [(-S, -S, S, 2 * S), (0, 0, S, S)], [(-.5, -.5, .5, 1), (0, 0, .5, .5)],
         [(-1, 0), (1, 0), (0, 1), (0, -1)], [((0, -S), (0, 0)), ((0, 0), (S, 0))],
         [((.72, -.78), (.1, -.78)), ((.78, -.72), (.78, -.1))]),
    ]
    for ax, (name, sub, solid, cell, nb, bd, conv) in zip(axes.flat, data):
        clean_axes(ax)
        for x, y, w, h in solid:
            ax.add_patch(Rectangle((x, y), w, h, fc="#E9E9E9", ec="none"))
            for g in (-1, 0, 1):   # 网格线只画在固体内
                if x <= g <= x + w:
                    ax.plot([g, g], [y, y + h], color="white", lw=1.6, gid="bg", zorder=1)
                if y <= g <= y + h:
                    ax.plot([x, x + w], [g, g], color="white", lw=1.6, gid="bg", zorder=1)
        for r in cell:
            ax.add_patch(Rectangle(r[:2], r[2], r[3], fc="#F6CF86", ec="none", zorder=2))
        for p, q in bd:
            ax.plot(*zip(p, q), color=INK, lw=2.4, zorder=3, solid_capstyle="projecting")
        for p in nb:
            arrow(ax, (p[0] * 0.84, p[1] * 0.84), (p[0] * 0.17, p[1] * 0.17), color=RED, lw=1.7, ms=11, zorder=4)
            ax.plot(*p, "o", ms=8, mfc="white", mec=INK, mew=1.4, zorder=5)
        for p, q in conv:
            arrow(ax, p, q, color=BLUE, lw=1.7, ms=11, zorder=4)
        if conv:
            ax.text(1.42, -1.3, "流体 $h,\\ t_\\infty$", ha="right", fontsize=11, color=BLUE)
        ax.plot(0, 0, "o", ms=10, color=INK, zorder=6)
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)
        ax.set_title(f"{name}：{sub}", fontsize=12)
    save(fig, out("04-nodes.svg"))


def fig_boundary():
    """热平板：速度剖面、温度场、局部 h 三行共用流向坐标（厚度放大，剖面取三次多项式）。"""
    fig, (ax, bx, cx) = plt.subplots(3, 1, figsize=(W, 6.3), sharex=True, height_ratios=[1.15, 1, 0.95],
                                     gridspec_kw=dict(hspace=0.3))
    x = np.linspace(0, 10, 400)
    d = 0.8 * np.sqrt(x)
    prof = lambda e: 1.5 * np.clip(e, 0, 1) - 0.5 * np.clip(e, 0, 1) ** 3
    for a in (ax, bx):
        a.add_patch(Rectangle((0, -0.22), 10, 0.22, fc=RED, ec=INK, lw=1, zorder=4))
        a.plot(x, d, color=INK, lw=1.2, ls="--")
        a.set_ylim(-0.24, 3.1)
        a.set_axis_off()
    ax.fill_between(x, 0, d, color=BLUE_FILL, lw=0)
    for y in (0.35, 1.05, 1.75, 2.45):
        arrow(ax, (-1.7, y), (-0.35, y), color=BLUE, lw=1.6, ms=11)
    ax.text(-1.75, 2.72, r"来流 $u_\infty,\ t_\infty$", ha="left", fontsize=11.5, color=BLUE)
    for x0 in (1.2, 4.3, 7.9):
        D = 0.8 * np.sqrt(x0)
        y = np.linspace(0, 2.75, 120)
        ax.plot([x0, x0], [0, 2.75], color=MUTED, lw=0.8)
        ax.plot(x0 + 1.25 * prof(y / D), y, color=BLUE, lw=2)
        for yy in np.linspace(0.25, 2.55, 7):
            arrow(ax, (x0, yy), (x0 + 1.25 * prof(yy / D), yy), color=BLUE, lw=0.9, ms=7)
    ax.set_title("速度：贴壁为 0，边界层外恢复到来流", fontsize=11.5)
    X, Y = np.meshgrid(np.linspace(0, 10, 300), np.linspace(0, 2.9, 120))
    T = 1 - prof(Y / np.maximum(0.8 * np.sqrt(X), 1e-6))
    bx.imshow(T, extent=(0, 10, 0, 2.9), origin="lower", aspect="auto", cmap=HEAT, vmin=-1, vmax=1, interpolation="bilinear", zorder=0)
    bx.plot(x, d, color=INK, lw=1.2, ls="--")
    bx.text(3.0, 2.2, "边界层外缘", fontsize=11, ha="center")
    bx.text(-0.25, -0.1, "热壁 $t_w$", fontsize=11.5, color=RED, ha="right", va="center")
    bx.set_title("温度：贴壁最热，热只渗进薄薄一层", fontsize=11.5)
    s = np.linspace(0.12, 10, 300)
    cx.plot(s, 1 / np.sqrt(s), color=RED, lw=2.2)
    cx.set_ylim(0, 2.5)
    cx.set_yticks([])
    cx.set_xticks([])
    cx.spines["left"].set_position(("data", 0))
    cx.spines["bottom"].set_bounds(0, 10)
    cx.text(3.2, 0.95, r"层流：$h_x\propto x^{-1/2}$", fontsize=11.5, color=RED)
    cx.set_xlabel("离前缘的距离 $x$", x=0.58)
    cx.text(-0.25, 1.2, "局部 $h_x$", ha="right", va="center", fontsize=11.5)
    cx.set_title("边界层越厚，换热越弱", fontsize=11.5)
    cx.set_xlim(-2, 10.1)
    for a in (ax, bx, cx):
        a._left_title.set_x(0.165)
    save(fig, out("05-boundary-layer.svg"))


def fig_boiling():
    """大容器沸腾曲线（示意，双对数形状），上排是每个区壁面附近的样子。"""
    X = np.array([0, 0.6, 0.9, 1.15, 1.4, 1.6, 1.85, 2.1, 2.4, 2.8, 3.2])
    Y = np.array([3.0, 3.75, 4.4, 5.1, 5.78, 6.1, 5.35, 4.6, 4.75, 5.25, 5.9])
    h = np.diff(X)
    s = np.diff(Y) / h
    m = np.zeros_like(X)
    m[0], m[-1] = s[0], s[-1]
    for i in range(1, len(X) - 1):  # 单调三次插值，避免过冲
        m[i] = 0 if s[i - 1] * s[i] <= 0 else 2 / (1 / s[i - 1] + 1 / s[i])

    def f(q):
        i = np.clip(np.searchsorted(X, q) - 1, 0, len(h) - 1)
        t = (q - X[i]) / h[i]
        return ((1 + 2 * t) * (1 - t) ** 2 * Y[i] + t * (1 - t) ** 2 * h[i] * m[i]
                + t * t * (3 - 2 * t) * Y[i + 1] + t * t * (t - 1) * h[i] * m[i + 1])
    # 画图坐标：把四个区拉成等宽，示意图放得下
    edges, wide = np.array([0, 0.6, 1.6, 2.1, 3.2]), np.array([0, 0.9, 2.0, 2.9, 4.0])
    g = lambda q: np.interp(q, edges, wide)
    fig, (px, ax) = plt.subplots(2, 1, figsize=(W, 5.7), sharex=True, height_ratios=[1, 2.7], gridspec_kw=dict(hspace=0.05))
    px.set_ylim(0, 1.62)
    px.set_axis_off()
    asp = (4.02 / 1.62) / (5.04 / 1.12)   # 让气泡看起来是圆的
    bub = lambda x, y, r: px.add_patch(Ellipse((x, y), 2 * r * asp * 1.03, 2 * r, fc="white", ec=INK, lw=1, zorder=4))
    names = ("自然对流", "核态沸腾", "过渡沸腾", "膜态沸腾")
    cols = (BLUE, GREEN, ORANGE, RED)
    for k, (n, c) in enumerate(zip(names, cols)):
        a, b = wide[k] + 0.05, wide[k + 1] - 0.05
        px.add_patch(Rectangle((a, 0.14), b - a, 1.06, fc=BLUE_FILL, ec="none"))
        px.add_patch(Rectangle((a, 0), b - a, 0.14, fc=RED, ec=INK, lw=0.8, zorder=5))
        px.text((a + b) / 2, 1.28, n, ha="center", va="bottom", color=c, fontsize=11.5)
        u = np.linspace(0, 1, 60)
        if k == 0:
            for x0 in (0.25, 0.5, 0.75):
                px.plot(a + (b - a) * x0 + 0.03 * np.sin(u * 7), 0.2 + 0.65 * u, color=BLUE, lw=1.3)
                arrow(px, (a + (b - a) * x0 + 0.02, 0.82), (a + (b - a) * x0 + 0.02, 1.05), color=BLUE, lw=1.3, ms=9)
        elif k == 1:
            for i, x0 in enumerate((0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92)):
                for y0, r in ((0.2, 0.05), (0.48 + 0.1 * (i % 2), 0.075), (0.84 + 0.1 * (i % 2), 0.1)):
                    bub(a + (b - a) * x0, y0, r)
        elif k == 2:
            for x0, x1 in ((0.04, 0.36), (0.6, 0.96)):
                v = np.linspace(0, np.pi, 40)
                xx = a + (b - a) * (x0 + (x1 - x0) * v / np.pi)
                px.fill_between(xx, 0.14, 0.14 + 0.3 * np.sin(v) ** 0.6, color="white", ec=INK, lw=1, zorder=4)
            for x0, y0, r in ((0.2, 0.68, 0.11), (0.48, 0.3, 0.06), (0.5, 0.62, 0.08), (0.78, 0.75, 0.12), (0.36, 1.0, 0.08)):
                bub(a + (b - a) * x0, y0, r)
        else:
            xx = np.linspace(a, b, 100)
            px.fill_between(xx, 0.14, 0.36 + 0.07 * np.sin((xx - a) / (b - a) * 6 * np.pi), color="white", ec=INK, lw=1, zorder=4)
            for x0, y0 in ((0.16, 0.72), (0.5, 0.82), (0.84, 0.72)):
                bub(a + (b - a) * x0, y0, 0.14)
        q = np.linspace(edges[k], edges[k + 1], 80)
        ax.plot(g(q), f(q), color=c, lw=2.6)
        if k < 3:
            ax.axvline(wide[k + 1], ymax=0.85, color=MUTED, lw=0.8, ls=":", zorder=0)
    for x0, y0 in ((2.0, 6.1), (2.9, 4.6)):
        ax.plot(x0, y0, "o", ms=7, mfc="white", mec=INK, mew=1.6, zorder=5)
    ax.text(1.95, 6.3, r"临界热流 $q_{\max}$", ha="right", fontsize=11.5)
    ax.text(2.94, 4.18, r"$q_{\min}$", ha="left", fontsize=11.5)
    arrow(ax, (2.08, 6.1), (3.97, 6.1), color=INK, lw=1.4, linestyle="--")
    ax.text(3.0, 6.3, "控制热流：直接跳到这里，烧毁", ha="center", fontsize=11.5)
    ax.plot(3.99, 6.1, "x", ms=9, mew=2.2, color=RED, zorder=6, clip_on=False)
    ax.plot([3.6, 3.99], [5.55, 6.1], color=RED, lw=0)
    ax.set(xlim=(0, 4.02), ylim=(2.8, 6.65), xticks=[], yticks=[],
           xlabel=r"壁面过热度 $\Delta t=t_w-t_s$（对数刻度，各区拉成相近宽度）", ylabel="热流密度 $q$（对数刻度）")
    save(fig, out("07-boiling.svg"))


def fig_planck():
    """黑体光谱辐射力。"""
    c1, c2 = 3.742e8, 1.4388e4  # W·μm⁴/m², μm·K
    lam = np.geomspace(0.15, 60, 600)
    fig, ax = plt.subplots(figsize=(W, 4.6))
    vis = np.linspace(0.38, 0.76, 8)
    for a, b, c in zip(vis[:-1], vis[1:], ("#C9B8E8", "#BCC8F2", "#B9E3EE", "#C3EBC4", "#F3F0B4", "#F8D9A8", "#F5BDB0")):
        ax.axvspan(a, b, color=c, lw=0, alpha=0.75)
    ax.text(0.54, 1.5e9, "可见光", ha="center", va="bottom", fontsize=11, color=MUTED)
    for T, c, n in ((5800, ORANGE, "太阳 5800 K"), (1000, RED, "炉子 1000 K"), (310, BLUE, "人体 310 K")):
        with np.errstate(over="ignore"):
            E = c1 * lam ** -5.0 / np.expm1(c2 / lam / T)
        ax.loglog(lam, E, color=c, lw=2.2)
        lm = 2897.6 / T
        Em = c1 * lm ** -5 / np.expm1(c2 / lm / T)
        ax.plot(lm, Em, "o", ms=6.5, mfc="white", mec=c, mew=1.7, zorder=5)
        if T > 5000:
            ax.text(1.0, 7e7, f"{n}\n峰值在 {lm:.1f} μm", color=c, fontsize=11.5, va="bottom")
        else:
            ax.text(lm * 0.98, Em / (150 if T > 500 else 25), f"{n}\n{lm:.1f} μm", color=c, fontsize=11.5, ha="center", va="center")
    L = np.geomspace(0.5, 9.35, 50)
    ax.loglog(L, c1 * L ** -5 / np.expm1(c2 / 2897.6), color=MUTED, lw=1.1, ls="--", zorder=1)
    ax.text(1.75, 3.5e5, "峰值\n连线", color=MUTED, fontsize=11, ha="left", linespacing=1.2)
    ax.set(xlim=(0.15, 60), ylim=(0.1, 1.2e9), xlabel=r"波长 $\lambda$ / μm",
           ylabel=r"光谱辐射力 $E_{b\lambda}$ / [W/(m$^2$·μm)]")
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}"))
    ax.set_yticks([1, 1e2, 1e4, 1e6, 1e8])
    save(fig, out("08-planck.svg"))


def fig_network():
    """两表面、三表面辐射网络：左边是实物，右边是对应的网络。"""
    fig, axes = plt.subplots(2, 2, figsize=(W, 5.6), width_ratios=[1, 2.65], height_ratios=[1, 1.9],
                             gridspec_kw=dict(wspace=0.02, hspace=0.12))
    (ga, na), (gb, nb) = axes

    def plates(ax, y0, room):
        clean_axes(ax)
        if room:
            ax.add_patch(Rectangle((-0.25, y0 - 1.15), 2.5, 3.9, fc=GRAY_FILL, ec=MUTED, lw=1.1, ls="--"))
            ax.text(1.0, y0 + 2.36, "环境 3", ha="center", va="center", fontsize=11, color=MUTED)
        for x, c, n, f in ((0.3, RED, "1", RED_FILL), (1.5, BLUE, "2", BLUE_FILL)):
            ax.add_patch(Rectangle((x, y0), 0.2, 1.8, fc=f, ec=c, lw=1.6, zorder=3))
            ax.text(x + 0.1, y0 - 0.38, n, ha="center", va="center", fontsize=12, color=c)
        for y in (0.55, 1.25):
            arrow(ax, (0.55, y0 + y), (1.45, y0 + y), color=RED, lw=1.5, ms=10)
        if room:
            arrow(ax, (0.55, y0 + 1.55), (1.05, y0 + 2.12), color=RED, lw=1.3, ms=9)
            arrow(ax, (1.45, y0 + 1.55), (1.15, y0 + 2.12), color=BLUE, lw=1.3, ms=9)
        ax.set_xlim(-0.35, 2.35)

    def rr(ax, a, b, y, lab, name, up=1):
        w, m = 1.25, (a + b) / 2
        ax.plot([a, m - w / 2], [y, y], color=INK, lw=1.4)
        ax.plot([m + w / 2, b], [y, y], color=INK, lw=1.4)
        ax.add_patch(Rectangle((m - w / 2, y - 0.15), w, 0.3, fc="white", ec=INK, lw=1.5))
        ax.text(m, y + 0.62, lab, ha="center", va="center", fontsize=16)
        if name:
            ax.text(m, y - 0.45, name, ha="center", va="center", fontsize=11, color=MUTED)
    plates(ga, 0, False)
    ga.set_ylim(-0.7, 2.0)
    ga.set_title("两个表面", fontsize=12)
    clean_axes(na)
    lab = [r"$\frac{1-\varepsilon_1}{\varepsilon_1A_1}$", r"$\frac{1}{A_1X_{1,2}}$", r"$\frac{1-\varepsilon_2}{\varepsilon_2A_2}$"]
    for k, n in enumerate(("表面", "空间", "表面")):
        rr(na, 2.2 * k, 2.2 * (k + 1), 0, lab[k], n + "热阻")
    P = (("$E_{b1}$", RED), ("$J_1$", INK), ("$J_2$", INK), ("$E_{b2}$", BLUE))
    for k, (t, c) in enumerate(P):
        node(na, 2.2 * k, 0, t, dy=0.4, color=c)
    na.set_xlim(-0.4, 7.0)
    na.set_ylim(-0.9, 1.2)
    plates(gb, 0, True)
    gb.set_ylim(-1.3, 2.85)
    gb.set_title("三个表面", fontsize=12)
    clean_axes(nb)
    for k in range(3):
        rr(nb, 2.2 * k, 2.2 * (k + 1), 3.0, lab[k], "")
    for k, (t, c) in enumerate(P):
        node(nb, 2.2 * k, 3.0, t, dy=0.4, color=c)
    slant_resistor(nb, (2.2, 3.0), (3.3, 0.55), r"$\frac{1}{A_1X_{1,3}}$", (-0.95, -0.12))
    slant_resistor(nb, (4.4, 3.0), (3.3, 0.55), r"$\frac{1}{A_2X_{2,3}}$", (0.95, -0.12))
    node(nb, 3.3, 0.55, "$J_3=E_{b3}$", dy=-0.4)
    nb.text(3.3, -0.35, "环境很大：$E_{b3}$ 已知", fontsize=11, va="center", ha="center")
    nb.text(3.3, -0.8, "绝热面：$E_{b3}$ 未知，节点悬空", fontsize=11, va="center", ha="center")
    nb.set_xlim(-0.4, 7.0)
    nb.set_ylim(-1.1, 4.0)
    for a in (ga, gb):
        a.set_anchor("W")
    save(fig, out("09-network.svg"))


def fig_exchanger():
    """10 章入门例题：热水 80→50，冷水 20→40；上排套管示意，下排温度。"""
    fig, axes = plt.subplots(2, 2, figsize=(W, 4.9), sharex=True, sharey="row", height_ratios=[1, 3.3],
                             gridspec_kw=dict(wspace=0.12, hspace=0.05))
    s = np.linspace(0, 1, 200)
    for (px, ax), par in zip(axes.T, (True, False)):
        px.set_axis_off()
        px.set_ylim(0, 1)
        px.add_patch(Rectangle((0, 0.05), 1, 0.9, fc=BLUE_FILL, ec=INK, lw=1.2))
        px.add_patch(Rectangle((0, 0.34), 1, 0.32, fc=RED_FILL, ec=INK, lw=1.2))
        arrow(px, (0.3, 0.5), (0.7, 0.5), color=RED, lw=1.8, ms=12)
        for y in (0.2, 0.8):
            arrow(px, *(((0.3, y), (0.7, y)) if par else ((0.7, y), (0.3, y))), color=BLUE, lw=1.8, ms=12)
        d0, d1 = (60, 10) if par else (40, 30)
        f = (1 - (d1 / d0) ** s) / (1 - d1 / d0)  # 沿热流体流向已传热量的份额
        th = 80 - 30 * f
        tc = 20 + 20 * f if par else 40 - 20 * f
        ax.fill_between(s, tc, th, color=GRAY_FILL, lw=0)
        ax.plot(s, th, color=RED, lw=2.3)
        ax.plot(s, tc, color=BLUE, lw=2.3)
        arrow(ax, (0.47, np.interp(.47, s, th)), (0.53, np.interp(.53, s, th)), color=RED, lw=0, ms=18)
        a, b = (0.47, 0.53) if par else (0.53, 0.47)
        arrow(ax, (a, np.interp(a, s, tc)), (b, np.interp(b, s, tc)), color=BLUE, lw=0, ms=18)
        for x, y0, y1, ha in ((0.035, tc[7], th[7], "left"), (0.965, tc[-8], th[-8], "right")):
            arrow(ax, (x, y0), (x, y1), color=INK, lw=1.1, ms=8, style="<|-|>")
        ax.text(0.075, 50 if par else 58, f"{d0} ℃", ha="left", va="center", fontsize=11.5)
        ax.text(0.925, 45 if par else 37, f"{d1} ℃", ha="right", va="center", fontsize=11.5)
        lm = (max(d0, d1) - min(d0, d1)) / np.log(max(d0, d1) / min(d0, d1))
        ax.text(0.5, 11.5, f"平均温差 {lm:.1f} ℃", ha="center", va="center", fontsize=11.5)
        px.set_title("顺流" if par else "逆流", fontsize=12)
        ax.text(0.03, 83, "80", color=RED, ha="left", fontsize=11.5)
        ax.text(0.97, 54, "50", color=RED, ha="right", fontsize=11.5)
        ax.text(0.03, tc[0] - 7.5 if not par else 24, f"{tc[0]:.0f}", color=BLUE, ha="left" if not par else "left", fontsize=11.5) if not par else ax.text(0.11, 18.5, "20", color=BLUE, fontsize=11.5)
        ax.text(0.97, tc[-1] - 7.5 if par else 24, f"{tc[-1]:.0f}", color=BLUE, ha="right", fontsize=11.5) if par else ax.text(0.82, 17, "20", color=BLUE, ha="right", fontsize=11.5)
        ax.set(xlim=(0, 1), ylim=(8, 90), xticks=[], xlabel="沿换热面的位置")
    axes[1, 0].set_ylabel("温度 / ℃")
    save(fig, out("10-exchanger.svg"))


if __name__ == "__main__":
    fig_wall()
    fig_fin()
    fig_lumped()
    fig_nodes()
    fig_boundary()
    fig_boiling()
    fig_planck()
    fig_network()
    fig_exchanger()
