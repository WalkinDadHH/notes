"""工程流体力学（甲）Ⅱ讲义插图。

输出到 docs/major/foundation/fluid-mechanics-2/imgs/*.svg，曲线都按公式计算。
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import (BLUE, BLUE_FILL, GRAY_FILL, GREEN, GRID, INK, MUTED,  # noqa: E402
                      ORANGE, PURPLE, RED, arrow, clean_axes, plt, save)
from matplotlib.patches import Circle, Rectangle  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "docs", "major", "foundation", "fluid-mechanics-2", "imgs")
os.makedirs(OUT, exist_ok=True)
G = 1.4


def out(name):
    return os.path.join(OUT, name)


def area_ratio(M):
    return ((1 + 0.2 * M * M) / 1.2) ** 3 / M


def p_ratio(M):
    return (1 + 0.2 * M * M) ** -3.5


def solve_M(ar, sup):
    lo, hi = (1.0, 6.0) if sup else (1e-4, 1.0)
    for _ in range(80):
        m = (lo + hi) / 2
        if (area_ratio(m) > ar) == sup:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


def shock(M):
    M2 = np.sqrt((1 + 0.2 * M * M) / (G * M * M - 0.2))
    p = 1 + 2 * G / (G + 1) * (M * M - 1)
    d = 2.4 * M * M / (0.4 * M * M + 2)
    return M2, p, d, d ** 3.5 * p ** -2.5


def fig_laval():
    x = np.linspace(0, 1, 401)
    xt = 0.4
    A = np.where(x < xt, 1 + 1.2 * ((xt - x) / xt) ** 2, 1 + ((x - xt) / (1 - xt)) ** 2)
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 6.4), sharex=True,
                               gridspec_kw=dict(height_ratios=[1, 2.3], hspace=0.08))
    r = A / 2
    a.fill_between(x, -r, r, color=BLUE_FILL)
    a.plot(x, r, color=INK)
    a.plot(x, -r, color=INK)
    a.axvline(xt, color=MUTED, ls="--", lw=1)
    arrow(a, (0.03, 0), (0.17, 0), BLUE)
    a.text(0.10, 0.18, r"$p_0,\ T_0$", ha="center")
    a.text(xt + 0.012, 0, "喉部", va="center")
    a.text(0.985, 0, "出口", ha="right", va="center")
    a.set_ylim(-1.2, 1.2)
    a.axis("off")

    def curve(ar_star, sup_after):
        M = np.array([solve_M(max(k * ar_star, 1.0), sup_after and xi > xt)
                      for k, xi in zip(A, x)])
        return p_ratio(M)

    b.plot(x, curve(1.25, False), color=GREEN)
    b.text(1.01, curve(1.25, False)[-1] + 0.03, "① 全程亚声速", color=GREEN, va="center")
    p2 = curve(1.0, False)
    b.plot(x, p2, color=BLUE)
    b.text(1.01, p2[-1] - 0.02, "② 喉部刚到声速", color=BLUE, va="center")
    p4 = curve(1.0, True)
    b.plot(x, p4, color=RED)
    b.text(1.01, p4[-1], "④ 设计工况", color=RED, va="center")
    i = int(np.argmin(abs(x - 0.75)))
    M1 = solve_M(A[i], True)
    _, pr, _, p0r = shock(M1)
    # 波后总压下降，等效临界面积增大为原来的 1/p0r
    tail = np.array([p_ratio(solve_M(k * p0r, False)) * p0r for k in A[i:]])
    b.plot([x[i], x[i]], [p4[i], tail[0]], color=ORANGE, ls=":", lw=2)
    b.plot(x[i:], tail, color=ORANGE)
    b.text(1.01, tail[-1], "③ 扩张段内有正激波", color=ORANGE, va="center")
    b.axvline(xt, color=MUTED, ls="--", lw=1)
    b.axhline(1.2 ** -3.5, color=GRID, lw=1)
    b.text(0.01, 1.2 ** -3.5 + 0.015, r"$p^*/p_0=0.528$", color=MUTED)
    b.set_xlim(0, 1)
    b.set_ylim(0, 1.03)
    b.set_xticks([])
    b.set_xlabel("沿喷管轴线")
    b.set_ylabel(r"$p/p_0$")
    save(fig, out("07-laval.svg"))


def fig_basic():
    y, x = np.mgrid[-2:2:240j, -2:2:240j]
    r2 = x * x + y * y + 1e-9
    data = [("均匀直线流", x, y), ("点源", 0.5 * np.log(r2), np.arctan2(y, x)),
            ("点涡（逆时针）", np.arctan2(y, x), -0.5 * np.log(r2)),
            ("偶极流", x / r2, -y / r2)]
    fig, axs = plt.subplots(1, 4, figsize=(11, 3.1))
    for ax, (name, phi, psi) in zip(axs, data):
        if name == "偶极流":
            lp = ls = np.array([-2.4, -1.5, -0.9, -0.5, -0.25, 0.25, 0.5, 0.9, 1.5, 2.4])
        elif name == "均匀直线流":
            lp = ls = np.linspace(-1.5, 1.5, 7)
        else:
            lin, ang = np.log([0.3, 0.55, 0.9, 1.3, 1.8]), np.arange(-11, 12, 2) * np.pi / 12
            lp, ls = (lin, ang) if name == "点源" else (ang, np.sort(-lin))
        def cut(f):
            # arctan2 在负 x 轴跳变，断开避免多画一条线
            return np.ma.masked_where((x < 0) & (abs(y) < 0.02), f) if "点" in name else f
        ax.contour(x, y, cut(phi), levels=lp, colors=MUTED, linewidths=0.9, linestyles="dashed")
        ax.contour(x, y, cut(psi), levels=ls, colors=BLUE, linewidths=1.5, linestyles="solid")
        ax.set_title(name)
        ax.set_aspect("equal")
        ax.axis("off")
    arrow(axs[0], (-0.2, 0), (0.3, 0), BLUE)
    for t in np.arange(0, 12, 3) * np.pi / 6 + np.pi / 12:
        arrow(axs[1], (0.9 * np.cos(t), 0.9 * np.sin(t)), (1.2 * np.cos(t), 1.2 * np.sin(t)), BLUE)
    arrow(axs[2], (1.3, -0.08), (1.29, 0.15), BLUE)
    arrow(axs[2], (-1.3, 0.08), (-1.29, -0.15), BLUE)
    # 偶极（源在左、汇在右）：轴线上流体向左
    arrow(axs[3], (0.1, 1.11), (0.24, 1.09), BLUE)
    arrow(axs[3], (0.1, -1.11), (0.24, -1.09), BLUE)
    fig.text(0.5, -0.02, "蓝实线：流线（$\\psi$ = 常数）　灰虚线：等势线（$\\varphi$ = 常数）",
             ha="center", color=MUTED)
    save(fig, out("08-basic-flows.svg"))


def fig_cylinder():
    y, x = np.mgrid[-2.6:2.6:420j, -3:3:480j]
    r = np.hypot(x, y)
    th = np.arctan2(y, x)
    fig, axs = plt.subplots(2, 2, figsize=(9, 7.6))
    for ax, k, name in zip(axs.flat, [0, 0.5, 1, 1.25],
                           [r"$\Gamma=0$", r"$\Gamma<4\pi RV_\infty$",
                            r"$\Gamma=4\pi RV_\infty$", r"$\Gamma>4\pi RV_\infty$"]):
        rr = np.maximum(r, 0.98)
        psi = np.ma.masked_where(r < 0.98, (rr - 1 / rr) * np.sin(th) + 2 * k * np.log(rr))
        ax.contour(x, y, psi, levels=np.arange(-3.3, 6.5, 0.3), colors=BLUE, linewidths=1.1,
                   linestyles="solid")
        ax.add_patch(Circle((0, 0), 1, fc=GRAY_FILL, ec=INK, lw=1.4, zorder=3))
        if k <= 1:
            t = np.arcsin(-k)
            pts = [(np.cos(t), np.sin(t)), (-np.cos(t), np.sin(t))]
        else:
            pts = [(0, -(k + np.sqrt(k * k - 1)))]
            # 过驻点的闭合流线，把绕圆柱打转的流体和外流分开
            rs = -pts[0][1]
            ax.contour(x, y, psi, levels=[-(rs - 1 / rs) + 2 * k * np.log(rs)],
                       colors=RED, linewidths=1.3, linestyles="solid")
        for p in pts:
            ax.plot(*p, "o", color=RED, ms=7, zorder=5)
        if k:
            arrow(ax, (-0.45, 0.25), (0.45, 0.25), ORANGE, connectionstyle="arc3,rad=-0.5", zorder=4)
            arrow(ax, (0, 1.05), (0, 2.1), RED, lw=2.2, ms=16, zorder=6)
            ax.text(0.12, 1.75, r"$F_y$", color=RED, zorder=7,
                    bbox=dict(fc="white", ec="none", pad=1))
        ax.set_title(name)
        ax.set_xlim(-3, 3)
        ax.set_ylim(-2.6, 2.6)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.text(0.5, 0.06, "来流自左向右，Γ 以顺时针为正；红点为滞止点", ha="center", color=MUTED)
    save(fig, out("08-cylinder.svg"))


def fig_plates():
    e = np.linspace(0, 1, 200)
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.9), sharey=True)
    a, b = axs
    for P, c in [(-2, RED), (-1, ORANGE), (0, INK), (1, GREEN), (2, BLUE)]:
        u = e + P * e * (1 - e)
        a.plot(u, e, color=c, label=f"$P={P}$")
    a.axvline(0, color=MUTED, lw=0.8)
    a.set_xlabel(r"$u/U$")
    a.set_ylabel(r"$y/h$")
    a.set_title("库埃特流动（上板以 $U$ 移动）")
    a.legend(loc="upper left", fontsize=9)
    u = 4 * e * (1 - e)
    b.plot(u, e, color=BLUE)
    b.fill_betweenx(e, 0, u, color=BLUE_FILL)
    for k in np.arange(0.1, 0.95, 0.1):
        arrow(b, (0, k), (4 * k * (1 - k), k), BLUE, lw=1, ms=9)
    b.axvline(2 / 3, color=RED, ls="--", lw=1.2)
    b.text(0.655, 0.04, r"平均 $V=\frac{2}{3}u_{\max}$", color=RED, ha="right",
           bbox=dict(fc="white", ec="none", pad=1), zorder=6)
    b.set_xlabel(r"$u/u_{\max}$")
    b.set_title("平板泊肃叶流动（两板固定）")
    b.set_xlim(0, 1.08)
    save(fig, out("09-plates.svg"))


def blasius(n=4000, H=8.0):
    f = np.array([0, 0, 0.332057])
    h = H / n
    def F(v):
        return np.array([v[1], v[2], -0.5 * v[0] * v[2]])
    eta, u = [0], [0]
    for i in range(n):
        k1 = F(f); k2 = F(f + h / 2 * k1); k3 = F(f + h / 2 * k2); k4 = F(f + h * k3)
        f = f + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        eta.append((i + 1) * h)
        u.append(f[1])
    return np.array(eta), np.array(u)


def fig_bl():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4), gridspec_kw=dict(width_ratios=[1.55, 1]))
    x = np.linspace(0, 1, 400)
    xc = 0.4
    lam = 0.16 * np.sqrt(x / xc)
    turb = 0.16 + 0.62 * ((np.clip(x - xc, 0, 1) + 0.03) ** 0.8 - 0.03 ** 0.8)
    d = np.where(x < xc, lam, turb)
    a.fill_between(x, 0, d, color=BLUE_FILL)
    a.plot(x[x < xc], d[x < xc], color=BLUE)
    a.plot(x[x >= xc], d[x >= xc], color=RED)
    a.add_patch(Rectangle((0, -0.03), 1, 0.03, fc=INK, ec="none"))
    a.plot([xc, xc], [0, 0.5], color=MUTED, ls="--", lw=1)
    for k in (0.12, 0.3, 0.48):
        arrow(a, (-0.17, k), (-0.04, k), INK, lw=1.3)
    a.text(-0.105, 0.52, r"$U$", ha="center")
    a.text(0.2, 0.2, "层流\n$\\delta\\propto x^{1/2}$", color=BLUE, ha="center")
    a.text(0.62, 0.45, "湍流\n$\\delta\\propto x^{4/5}$", color=RED, ha="center")
    a.text(xc, -0.05, r"$x_c$（转捩）", ha="center", va="top")
    a.set_xlim(-0.2, 1.02)
    a.set_ylim(-0.13, 0.66)
    a.axis("off")
    a.set_title("混合边界层（纵向放大）")
    eta, u = blasius()
    e = np.linspace(0, 1, 300)
    b.plot(u, eta / 4.91, color=BLUE, label="层流（布拉修斯）")
    b.plot(e ** (1 / 7), e, color=RED, label="湍流 1/7 次方律")
    b.set_xlim(0, 1.05)
    b.set_ylim(0, 1.15)
    b.set_xlabel(r"$u/U$")
    b.set_ylabel(r"$y/\delta$")
    b.legend(loc="upper left")
    save(fig, out("09-boundary-layer.svg"))


def fig_shock():
    M = np.linspace(1, 4, 300)
    M2, p, d, p0 = shock(M)
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4))
    a.plot(M, p, color=RED)
    a.text(2.85, 10.6, r"$p_2/p_1$", color=RED, ha="right")
    a.plot(M, d, color=BLUE)
    a.text(3.9, 5.0, r"$\rho_2/\rho_1$", color=BLUE, ha="right")
    a.plot(M, p / d, color=ORANGE)
    a.text(3.9, 2.6, r"$T_2/T_1$", color=ORANGE, ha="right")
    a.axhline(6, color=BLUE, ls="--", lw=1)
    a.text(1.05, 6.25, r"密度比上限 $\frac{\gamma+1}{\gamma-1}=6$", color=BLUE)
    a.set_ylim(0, 19)
    a.set_title("跳升的量")
    b.plot(M, M2, color=GREEN)
    b.text(3.9, 0.49, r"$Ma_2$", color=GREEN, ha="right")
    b.plot(M, p0, color=PURPLE)
    b.text(3.9, 0.22, r"$p_{02}/p_{01}$", color=PURPLE, ha="right")
    b.axhline(np.sqrt(0.4 / 2.8), color=GREEN, ls="--", lw=1)
    b.text(1.05, 0.31, r"$Ma_2$ 下限 0.378", color=GREEN)
    b.set_ylim(0, 1.05)
    b.set_title("下降的量")
    for ax in (a, b):
        ax.set_xlabel(r"波前马赫数 $Ma_1$")
        ax.set_xlim(1, 4)
        ax.grid(color=GRID, lw=0.5)
    save(fig, out("10-shock.svg"))


if __name__ == "__main__":
    fig_laval()
    fig_basic()
    fig_cylinder()
    fig_plates()
    fig_bl()
    fig_shock()
