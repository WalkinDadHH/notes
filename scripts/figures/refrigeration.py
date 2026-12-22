"""制冷原理讲义插图。

输出到 docs/major/foundation/refrigeration/imgs/*.svg。
压焓图、温熵图的饱和线和状态点用 CoolProp 计算（pip install CoolProp），
原理图用 matplotlib 的基本图元拼出来。
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import (BLUE, BLUE_FILL, GRAY_FILL, GREEN, GRID, INK, MUTED,  # noqa: E402
                      ORANGE, RED, RED_FILL, arrow, clean_axes, mid_arrow, plt,
                      save)
from matplotlib.patches import (Circle, FancyArrowPatch, FancyBboxPatch,  # noqa: E402
                                Polygon, Rectangle)

try:
    import CoolProp.CoolProp as CP
except ImportError:  # 兼容本机把 CoolProp 装在 .tmp/ref/cool 的情况
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".tmp", "ref", "cool"))
    import CoolProp.CoolProp as CP

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "docs", "major", "foundation", "refrigeration", "imgs")
os.makedirs(OUT, exist_ok=True)
K0 = 273.15


def out(name):
    return os.path.join(OUT, name)


# ============================================================ 物性工具
def P(out_, a, va, b, vb, fl):
    return CP.PropsSI(out_, a, va, b, vb, fl)


def dome(fl, tmin, npts=160):
    """返回饱和液线、饱和汽线 (h kJ/kg, p MPa, s kJ/kgK, T ℃)。"""
    tc = CP.PropsSI("Tcrit", fl) - 0.05
    T = np.linspace(tmin + K0, tc, npts)
    hl = np.array([P("H", "T", t, "Q", 0, fl) for t in T]) / 1e3
    hv = np.array([P("H", "T", t, "Q", 1, fl) for t in T]) / 1e3
    sl = np.array([P("S", "T", t, "Q", 0, fl) for t in T]) / 1e3
    sv = np.array([P("S", "T", t, "Q", 1, fl) for t in T]) / 1e3
    p = np.array([P("P", "T", t, "Q", 0, fl) for t in T]) / 1e6
    h = np.concatenate([hl, hv[::-1]])
    s = np.concatenate([sl, sv[::-1]])
    pp = np.concatenate([p, p[::-1]])
    TT = np.concatenate([T, T[::-1]]) - K0
    return h, pp, s, TT


class State:
    def __init__(self, fl, **kw):
        (a, va), (b, vb) = kw.items()
        conv = {"T": lambda v: v + K0, "P": lambda v: v * 1e6, "H": lambda v: v * 1e3,
                "S": lambda v: v * 1e3, "Q": lambda v: v}
        A, B = a.upper(), b.upper()
        va, vb = conv[A](va), conv[B](vb)
        self.p = P("P", A, va, B, vb, fl) / 1e6
        self.T = P("T", A, va, B, vb, fl) - K0
        self.h = P("H", A, va, B, vb, fl) / 1e3
        self.s = P("S", A, va, B, vb, fl) / 1e3


def isobar_ph(fl, p, h1, h2, n=60):
    hs = np.linspace(h1, h2, n)
    return hs, np.full_like(hs, p)


def isobar_Ts(fl, p, h1, h2, n=120):
    hs = np.linspace(h1, h2, n)
    T = np.array([P("T", "P", p * 1e6, "H", h * 1e3, fl) for h in hs]) - K0
    s = np.array([P("S", "P", p * 1e6, "H", h * 1e3, fl) for h in hs]) / 1e3
    return s, T


def isentrope_ph(fl, s, p1, p2, n=40):
    ps = np.geomspace(p1, p2, n)
    h = np.array([P("H", "P", p * 1e6, "S", s * 1e3, fl) for p in ps]) / 1e3
    return h, ps


def ph_axes(ax, title=None, xlabel=True):
    ax.set_yscale("log")
    ax.set_yticks([])
    ax.set_yticks([], minor=True)
    ax.set_xticks([])
    if xlabel:
        ax.set_xlabel(r"比焓 $h$")
    ax.set_ylabel(r"压力 $\lg p$")
    if title:
        ax.set_title(title, loc="left")


def draw_dome_ph(ax, fl, tmin):
    h, p, _, _ = dome(fl, tmin)
    ax.plot(h, p, color=MUTED, lw=1.2)
    return h, p


def lbl(ax, x, y, t, dx=0, dy=0, **kw):
    kw.setdefault("fontsize", 12)
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    ax.text(x + dx, y + dy, t, **kw)


def dot(ax, x, y, c=INK):
    ax.plot(x, y, "o", ms=5.5, mfc="white", mec=c, mew=1.5, zorder=6)


def path(ax, xs, ys, color=INK, lw=2, arrow_at=0.5, ls="-", ms=18):
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_capstyle="round")
    if arrow_at is not None:
        xs, ys = np.asarray(xs, float), np.asarray(ys, float)
        if len(xs) == 2:
            xs = np.linspace(xs[0], xs[1], 21)
            ys = np.linspace(ys[0], ys[1], 21) if ax.get_yscale() != "log" else np.geomspace(ys[0], ys[1], 21)
        i = int(np.clip(round(arrow_at * (len(xs) - 1)), 1, len(xs) - 2))
        mid_arrow(ax, xs, ys, i, color=color, ms=ms)


# ============================================================ 原理图元件
def hx(ax, x, y, w, h, color, label=None, fc="white", lab_pos="top", fs=12.5, lab_dx=0.0):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                fc=fc, ec=INK, lw=1.4, zorder=3))
    n = 6
    xs = np.linspace(x - w / 2 + 0.25, x + w / 2 - 0.25, 2 * n + 1)
    ys = y + np.array([(-1) ** i for i in range(2 * n + 1)]) * h * 0.22
    ax.plot(xs, ys, color=color, lw=1.4, zorder=4)
    if label:
        if lab_pos == "top":
            ax.text(x + lab_dx, y + h / 2 + 0.22, label, ha="center", va="bottom", fontsize=fs)
        elif lab_pos == "bottom":
            ax.text(x + lab_dx, y - h / 2 - 0.22, label, ha="center", va="top", fontsize=fs)


def vessel(ax, x, y, w, h, label, fc="white", fs=12.5, lab_pos="top", level=None, liq=BLUE_FILL, lab_dx=0.0):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.12",
                                fc=fc, ec=INK, lw=1.4, zorder=3))
    if level is not None:
        ax.add_patch(Rectangle((x - w / 2 + 0.04, y - h / 2 + 0.04), w - 0.08, (h - 0.08) * level,
                               fc=liq, ec="none", zorder=3.5))
    if label:
        if lab_pos == "top":
            ax.text(x + lab_dx, y + h / 2 + 0.2, label, ha="center", va="bottom", fontsize=fs)
        elif lab_pos == "bottom":
            ax.text(x + lab_dx, y - h / 2 - 0.2, label, ha="center", va="top", fontsize=fs)
        elif lab_pos == "center":
            ax.text(x, y, label, ha="center", va="center", fontsize=fs, zorder=5)


def compressor(ax, x, y, r=0.42, label="压缩机", lab_dx=0.6, fs=12.5, ha="left"):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.4, zorder=4))
    ax.plot([x - r * 0.75, x + r * 0.75], [y - r * 0.62, y - r * 0.3], color=INK, lw=1.2, zorder=5)
    ax.plot([x - r * 0.75, x + r * 0.75], [y + r * 0.62, y + r * 0.3], color=INK, lw=1.2, zorder=5)
    if label:
        ax.text(x + lab_dx, y, label, ha=ha, va="center", fontsize=fs)


def pump(ax, x, y, r=0.3, label="泵", lab_dx=-0.45, fs=12):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.4, zorder=4))
    ax.add_patch(Polygon([[x - r * 0.6, y - r * 0.5], [x + r * 0.6, y - r * 0.5], [x, y + r * 0.75]],
                         closed=True, fc=INK, ec=INK, zorder=5))
    if label:
        ax.text(x + lab_dx, y, label, ha="right" if lab_dx < 0 else "left", va="center", fontsize=fs)


def valve(ax, x, y, vertical=True, s=0.22, label=None, lab_dx=0.35, fs=12, ha="left"):
    if vertical:
        pts1 = [[x - s, y + s], [x + s, y + s], [x, y]]
        pts2 = [[x - s, y - s], [x + s, y - s], [x, y]]
    else:
        pts1 = [[x - s, y - s], [x - s, y + s], [x, y]]
        pts2 = [[x + s, y - s], [x + s, y + s], [x, y]]
    for pts in (pts1, pts2):
        ax.add_patch(Polygon(pts, closed=True, fc="white", ec=INK, lw=1.4, zorder=5))
    if label:
        ax.text(x + lab_dx, y, label, ha=ha, va="center", fontsize=fs)


def pipe(ax, pts, color=INK, lw=1.8, arrows=(), ms=13, z=2):
    pts = np.asarray(pts, float)
    ax.plot(pts[:, 0], pts[:, 1], color=color, lw=lw, zorder=z, solid_joinstyle="round")
    for seg, frac in arrows:
        p0, p1 = pts[seg], pts[seg + 1]
        m = p0 + (p1 - p0) * frac
        d = (p1 - p0) / np.linalg.norm(p1 - p0) * 0.01
        a = FancyArrowPatch(m - d, m + d, arrowstyle="-|>", mutation_scale=ms, color=color,
                            lw=0, shrinkA=0, shrinkB=0, zorder=z + 3)
        ax.add_patch(a)


def heat(ax, p0, p1, color, text=None, tx=0, ty=0, fs=12.5, ha="center"):
    a = FancyArrowPatch(p0, p1, arrowstyle="simple,head_length=0.9,head_width=1.1,tail_width=0.45",
                        mutation_scale=16, fc=color, ec="none", alpha=0.9, zorder=6)
    ax.add_patch(a)
    if text:
        ax.text(p1[0] + tx if False else (p0[0] + p1[0]) / 2 + tx, (p0[1] + p1[1]) / 2 + ty, text,
                ha=ha, va="center", fontsize=fs, color=color)


def tag(ax, x, y, t, fs=12, color=INK):
    ax.text(x, y, t, ha="center", va="center", fontsize=fs, color=color, zorder=8,
            bbox=dict(boxstyle="circle,pad=0.12", fc="white", ec=color, lw=1.0))


# ============================================================ 第零章
def fig_heating():
    """1 kg 水在 1 atm 下加热：温度–焓。"""
    p0 = 101325
    h20 = P("H", "T", 20 + K0, "P", p0, "Water") / 1e3
    hf = P("H", "P", p0, "Q", 0, "Water") / 1e3
    hg = P("H", "P", p0, "Q", 1, "Water") / 1e3
    hs = np.linspace(hg, hg + 240, 40)
    Ts = [P("T", "P", p0, "H", x * 1e3, "Water") - K0 for x in hs[1:]]
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    ax.plot([h20, hf], [20, 100], color=BLUE, lw=2.6)
    ax.plot([hf, hg], [100, 100], color=ORANGE, lw=2.6)
    ax.plot(hs, [100] + Ts, color=RED, lw=2.6)
    dot(ax, hf, 100)
    dot(ax, hg, 100)
    ax.text(40, 122, "过冷液\n（没沸腾）", color=BLUE, fontsize=12.5, ha="left", va="center")
    ax.text((hf + hg) / 2, 107, "湿蒸气：温度不变，液体逐渐变成蒸气", color=ORANGE, fontsize=12.5, ha="center", va="bottom")
    ax.text(hg + 60, 172, "过热蒸气", color=RED, fontsize=12.5, ha="right", va="center")
    ax.annotate("饱和液\n干度 0", (hf, 100), (hf + 210, 72), fontsize=12, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=MUTED, shrinkB=4))
    ax.annotate("饱和蒸气\n干度 1", (hg, 100), (hg - 210, 72), fontsize=12, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=MUTED, shrinkB=4))
    y = 32
    arrow(ax, (hf, y), (hg, y), color=INK, lw=1.2, style="<|-|>")
    ax.text((hf + hg) / 2, y + 3, f"汽化潜热 {hg - hf:.0f} kJ/kg", fontsize=12, ha="center", va="bottom")
    for x in (hf, hg):
        ax.plot([x, x], [10, 98], color=MUTED, lw=0.8, ls=":", zorder=0)
    ax.set_xlim(0, 3000)
    ax.set_ylim(10, 220)
    ax.set_xlabel("比焓 $h$ / (kJ/kg)")
    ax.set_ylabel("温度 $t$ / ℃")
    save(fig, out("00-heating.svg"))


def fig_ph_guide():
    """压焓图三个区 + 饱和循环四个过程（R134a，0/40 ℃）。"""
    fl = "R134a"
    s1 = State(fl, T=0, Q=1)
    s4 = State(fl, T=40, Q=0)
    s2 = State(fl, P=s4.p, S=s1.s)
    fig, ax = plt.subplots(figsize=(8.6, 5.4))
    ph_axes(ax)
    draw_dome_ph(ax, fl, -35)
    hh, pp = isentrope_ph(fl, s1.s, s1.p, s4.p)
    path(ax, hh, pp, color=INK, lw=2.4)
    path(ax, [s2.h, s4.h], [s4.p, s4.p], color=RED, lw=2.4)
    path(ax, [s4.h, s4.h], [s4.p, s1.p], color=INK, lw=2.4)
    path(ax, [s4.h, s1.h], [s1.p, s1.p], color=BLUE, lw=2.4)
    for h_, p_, t, dx in ((s1.h, s1.p, "1", 8), (s2.h, s4.p, "2", 8), (s4.h, s4.p, "4", -8), (s4.h, s1.p, "5", -8)):
        dot(ax, h_, p_)
        ax.text(h_ + dx, p_, t, fontsize=14, ha="center", va="center")
    ax.text(335, s4.p * 1.1, "冷凝：放热", color=RED, fontsize=12.5, ha="center", va="bottom")
    ax.text(328, s1.p * 0.9, "蒸发：吸热制冷", color=BLUE, fontsize=12.5, ha="center", va="top")
    ax.text(s4.h + 6, 0.56, "节流：焓不变", fontsize=12.5, ha="left", va="center")
    ax.text(436, 0.56, "压缩：耗功", fontsize=12.5, ha="left", va="center")
    ax.text(182, 1.5, "过冷液", color=MUTED, fontsize=13, ha="center")
    ax.text(365, 2.1, "气液混合区", color=MUTED, fontsize=13, ha="center")
    ax.text(465, 1.5, "过热蒸气", color=MUTED, fontsize=13, ha="center")
    ax.set_xlim(150, 500)
    ax.set_ylim(0.1, 5.2)
    save(fig, out("00-ph.svg"))


# ============================================================ 第一章
def fig_ts():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.3), sharey=True)
    TH, TL = 1.0, 0.0
    # 逆卡诺
    s1, s2 = 1.0, 3.0
    a1.add_patch(Rectangle((s1, TL), s2 - s1, TH - TL, fc=GRAY_FILL, ec="none"))
    a1.axhline(TH + 0.12, color=RED, lw=1.2, ls="--")
    a1.axhline(TL - 0.12, color=BLUE, lw=1.2, ls="--")
    a1.text(3.4, TH + 0.17, "$T_H$ 高温热源", color=RED, va="bottom", fontsize=11)
    a1.text(3.4, TL - 0.17, "$T_L$ 低温热源", color=BLUE, va="top", fontsize=11)
    path(a1, [s1, s2], [TL, TL], color=BLUE)
    path(a1, [s2, s2], [TL, TH], color=INK)
    path(a1, [s2, s1], [TH, TH], color=RED)
    path(a1, [s1, s1], [TH, TL], color=INK)
    for (x, y, t, dx, dy) in [(s2, TL, "1", 0.13, -0.1), (s2, TH, "2", 0.13, 0.1),
                              (s1, TH, "3", -0.13, 0.1), (s1, TL, "4", -0.13, -0.1)]:
        dot(a1, x, y)
        lbl(a1, x, y, t, dx, dy)
    a1.text(2.0, 0.5, "净输入功 $w$", ha="center", fontsize=11.5)
    a1.text(2.0, -0.4, "吸热 $q_L=T_L\\Delta s$", ha="center", color=BLUE, fontsize=11)
    a1.set_title("(a) 逆卡诺循环：两个恒温热源", loc="left")
    # 洛伦茨
    k = 0.25
    a2.add_patch(Polygon([[s1, TL - 0.0], [s2, TL + 2 * k], [s2, TH + 2 * k + 0.0], [s1, TH]],
                         closed=True, fc=GRAY_FILL, ec="none"))
    a2.plot([s1 - 0.25, s2 + 0.25], [TL - 0.12 - k * 0.25, TL - 0.12 + 2 * k + k * 0.25], color=BLUE, lw=1.2, ls="--")
    a2.plot([s1 - 0.25, s2 + 0.25], [TH + 0.12 - k * 0.25, TH + 0.12 + 2 * k + k * 0.25], color=RED, lw=1.2, ls="--")
    a2.text(3.4, TH + 0.12 + 2 * k + 0.12, "被加热的流体", color=RED, fontsize=11)
    a2.text(3.4, TL - 0.12 + 2 * k + 0.1, "被冷却的流体", color=BLUE, fontsize=11)
    path(a2, [s1, s2], [TL, TL + 2 * k], color=BLUE)
    path(a2, [s2, s2], [TL + 2 * k, TH + 2 * k], color=INK)
    path(a2, [s2, s1], [TH + 2 * k, TH], color=RED)
    path(a2, [s1, s1], [TH, TL], color=INK)
    for (x, y, t, dx, dy) in [(s2, TL + 2 * k, "1", 0.13, -0.1), (s2, TH + 2 * k, "2", 0.13, 0.1),
                              (s1, TH, "3", -0.13, 0.1), (s1, TL, "4", -0.13, -0.1)]:
        dot(a2, x, y)
        lbl(a2, x, y, t, dx, dy)
    a2.text(2.0, 0.75, "净输入功 $w$", ha="center", fontsize=11.5)
    a2.set_title("(b) 洛伦茨循环：热源温度沿程变化", loc="left")
    for a in (a1, a2):
        a.set_xticks([])
        a.set_yticks([])
        a.set_xlabel("比熵 $s$")
        a.set_xlim(0.5, 4.6)
        a.set_ylim(-0.6, 1.8)
    a1.set_ylabel("温度 $T$")
    fig.tight_layout(w_pad=2)
    save(fig, out("01-ts.svg"))


def fig_vortex():
    fig, ax = plt.subplots(figsize=(9.6, 3.4))
    clean_axes(ax)
    L, R = 0, 8
    ax.add_patch(Rectangle((L, -0.5), R - L, 1.0, fc=GRAY_FILL, ec=INK, lw=1.4))
    # 冷端孔板
    ax.plot([L, L], [-0.5, -0.12], color=INK, lw=3)
    ax.plot([L, L], [0.12, 0.5], color=INK, lw=3)
    # 热端调节阀（锥体）
    ax.add_patch(Polygon([[R - 0.05, -0.32], [R - 0.05, 0.32], [R - 0.7, 0]], closed=True, fc="white", ec=INK, lw=1.4))
    ax.plot([R - 0.05, R + 0.6], [0, 0], color=INK, lw=1.4)
    # 外层螺旋流：向热端
    x = np.linspace(0.9, R - 0.8, 400)
    ax.plot(x, 0.38 * np.sin(2 * np.pi * x / 0.9), color=RED, lw=1.3, alpha=0.85)
    for xi in (2.5, 4.5, 6.3):
        arrow(ax, (xi - 0.3, 0.44), (xi + 0.3, 0.44), color=RED, ms=12)
    # 内层回流：向冷端
    arrow(ax, (R - 1.0, 0), (L + 0.4, 0), color=BLUE, ms=14, lw=2)
    # 进口
    ax.add_patch(Rectangle((0.55, -1.4), 0.45, 0.9, fc="white", ec=INK, lw=1.4))
    arrow(ax, (0.78, -1.9), (0.78, -0.65), color=INK, ms=14, lw=2)
    ax.text(1.15, -1.55, "压缩空气切向射入", fontsize=12, va="center")
    # 出口
    arrow(ax, (L - 0.05, 0), (L - 1.2, 0), color=BLUE, ms=15, lw=2.4)
    ax.text(L - 0.7, 0.35, "冷气流", color=BLUE, fontsize=12.5, ha="center")
    arrow(ax, (R - 0.05, 0.42), (R + 1.0, 0.95), color=RED, ms=15, lw=2.4)
    arrow(ax, (R - 0.05, -0.42), (R + 1.0, -0.95), color=RED, ms=15, lw=2.4)
    ax.text(R + 1.1, 1.15, "热气流", color=RED, fontsize=12.5)
    ax.text(R - 0.4, -0.85, "调节阀", fontsize=11.5, ha="center")
    ax.text(L + 0.05, 0.8, "冷端孔板", fontsize=11.5, ha="center")
    ax.text(4.0, 0.82, "外层旋流 → 热端", color=RED, fontsize=11.5, ha="center")
    ax.text(4.5, -0.62, "内层回流 → 冷端", color=BLUE, fontsize=11.5, ha="center", va="top")
    ax.set_xlim(-1.6, 9.9)
    ax.set_ylim(-2.1, 1.5)
    save(fig, out("01-vortex.svg"))


# ============================================================ 第二章
def fig_phase():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.2, 4.4))
    pA, pB = 300.0, 100.0
    x = np.linspace(0, 1, 200)
    pb = x * pA + (1 - x) * pB
    yv = x * pA / pb
    a1.fill_between(x, pb, 340, color=BLUE_FILL, lw=0)
    a1.plot(x, pb, color=BLUE, lw=2, label="泡点线（读液相组成 $x$）")
    a1.plot(yv, pb, color=ORANGE, lw=2, label="露点线（读气相组成 $y$）")
    a1.hlines(180, 0.4, 2 / 3, color=INK, lw=1.2, ls="--")
    dot(a1, 0.4, 180)
    dot(a1, 2 / 3, 180)
    a1.text(0.4, 188, "$x=0.40$", ha="right", fontsize=11)
    a1.text(2 / 3 + 0.02, 170, "$y=0.67$", ha="left", fontsize=11)
    a1.text(0.1, 300, "液相", fontsize=13)
    a1.text(0.72, 120, "气相", fontsize=13)
    a1.text(0.76, 226, "两相", fontsize=12, color=MUTED, ha="center")
    a1.set_xlim(0, 1)
    a1.set_ylim(80, 340)
    a1.set_xlabel("组分 A 的摩尔分数（A 更易挥发）")
    a1.set_ylabel("压力 $p$ / kPa")
    a1.set_title("(a) 定温：压力高的一侧是液体", loc="left")
    a1.legend(loc="upper left", bbox_to_anchor=(0.0, 0.86), fontsize=9.5)
    a1.text(0.005, 304, "$p_B^*$", fontsize=11)
    a1.text(0.93, 304, "$p_A^*$", fontsize=11)
    a1.set_yticks([100, 180, 300])
    # 定压：用克劳修斯-克拉珀龙给两种组分的蒸气压
    TbA, TbB, dh = 300.0, 340.0, 30e3
    T = np.linspace(TbA, TbB, 300)
    R = 8.314
    psA = np.exp(-dh / R * (1 / T - 1 / TbA))
    psB = np.exp(-dh / R * (1 / T - 1 / TbB))
    xb = (1 - psB) / (psA - psB)
    yd = xb * psA
    a2.fill_between(yd, T - K0, 75, color=RED_FILL, lw=0)
    a2.fill_between(xb, T - K0, 20, color=BLUE_FILL, lw=0)
    a2.plot(xb, T - K0, color=BLUE, lw=2)
    a2.plot(yd, T - K0, color=ORANGE, lw=2)
    Tm = 318.0
    i = np.argmin(abs(T - Tm))
    a2.hlines(T[i] - K0, xb[i], yd[i], color=INK, lw=1.2, ls="--")
    dot(a2, xb[i], T[i] - K0)
    dot(a2, yd[i], T[i] - K0)
    a2.text(0.12, 30, "液相", fontsize=13)
    a2.text(0.72, 61, "气相", fontsize=13)
    a2.text(xb[i] - 0.02, T[i] - K0 - 2, "$x$", ha="right", fontsize=12)
    a2.text(yd[i] + 0.02, T[i] - K0 + 1, "$y$", ha="left", fontsize=12)
    a2.text(0.35, 61, "露点线", color=ORANGE, fontsize=11)
    a2.text(0.5, 33, "泡点线", color=BLUE, fontsize=11)
    a2.set_xlim(0, 1)
    a2.set_ylim(22, 72)
    a2.set_xlabel("组分 A 的摩尔分数")
    a2.set_ylabel("温度 $t$ / ℃")
    a2.set_yticks([])
    a2.set_title("(b) 定压：温度高的一侧是气体", loc="left")
    fig.tight_layout(w_pad=2.5)
    save(fig, out("02-phase.svg"))


def fig_deviation():
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0), sharey=True)
    p1, p2 = 150.0, 100.0
    x = np.linspace(0, 1, 400)
    for ax, A, title in ((axes[0], 1.3, "(a) 强正偏差：出现最高压力"),
                         (axes[1], -1.3, "(b) 强负偏差：出现最低压力")):
        g1 = np.exp(A * (1 - x) ** 2)
        g2 = np.exp(A * x ** 2)
        pb = x * g1 * p1 + (1 - x) * g2 * p2
        y = x * g1 * p1 / pb
        ax.plot(x, x * p1 + (1 - x) * p2, color=MUTED, lw=1.1, ls="--", label="理想溶液（拉乌尔定律）")
        ax.plot(x, pb, color=BLUE, lw=2, label="泡点线")
        ax.plot(y, pb, color=ORANGE, lw=2, label="露点线")
        k = np.argmax(pb) if A > 0 else np.argmin(pb)
        ax.plot(x[k], pb[k], "o", color=RED, ms=7, zorder=6)
        ax.annotate("共沸点：$x=y$", (x[k], pb[k]), (x[k] - 0.05, pb[k] + (18 if A > 0 else -22)),
                    fontsize=11, color=RED, ha="center")
        ax.set_title(title, loc="left")
        ax.set_xlabel("组分 1 的摩尔分数")
        ax.set_xlim(0, 1)
    axes[0].set_ylabel("压力 $p$（定温）")
    axes[0].set_yticks([])
    axes[0].set_ylim(35, 235)
    axes[1].legend(loc="upper left", fontsize=9.5)
    fig.tight_layout(w_pad=2)
    save(fig, out("02-deviation.svg"))


# ============================================================ 第三章：原理图
def fig_loop():
    fig, ax = plt.subplots(figsize=(7.4, 5.4))
    clean_axes(ax)
    hx(ax, 3, 4, 3.2, 0.8, RED, "冷凝器", fc=RED_FILL, lab_dx=-0.9)
    hx(ax, 3, 0, 3.2, 0.8, BLUE, "蒸发器", fc=BLUE_FILL, lab_pos="bottom", lab_dx=-0.9)
    compressor(ax, 6, 2, label=None)
    ax.text(6.55, 2.55, "压缩机", fontsize=12.5, ha="left", va="bottom")
    valve(ax, 0, 2, label="节流阀", lab_dx=-0.4, ha="right")
    pipe(ax, [(4.6, 0), (6, 0), (6, 1.58)], arrows=[(0, 0.6), (1, 0.5)])
    pipe(ax, [(6, 2.42), (6, 4), (4.6, 4)], arrows=[(0, 0.5), (1, 0.6)])
    pipe(ax, [(1.4, 4), (0, 4), (0, 2.22)], arrows=[(0, 0.6), (1, 0.5)])
    pipe(ax, [(0, 1.78), (0, 0), (1.4, 0)], arrows=[(0, 0.5), (1, 0.6)])
    tag(ax, 6, 0.8, "1")
    tag(ax, 6, 3.2, "2")
    tag(ax, 0, 3.2, "4")
    tag(ax, 0, 0.8, "5")
    heat(ax, (3.9, 4.5), (3.9, 5.5), RED)
    ax.text(4.15, 5.1, "$Q_k$ 放给环境", color=RED, fontsize=12.5, va="center")
    heat(ax, (3.9, -1.35), (3.9, -0.5), BLUE)
    ax.text(4.15, -1.0, "$Q_0$ 从冷库取走", color=BLUE, fontsize=12.5, va="center", ha="left")
    heat(ax, (7.6, 2), (6.5, 2), INK)
    ax.text(7.7, 2, "$W$", fontsize=13, va="center")
    ax.text(3, 2.55, "高压侧 $p_k$", ha="center", fontsize=11.5, color=RED)
    ax.text(3, 1.45, "低压侧 $p_0$", ha="center", fontsize=11.5, color=BLUE)
    ax.plot([0.5, 5.5], [2, 2], color=MUTED, lw=0.8, ls=":")
    ax.set_xlim(-1.7, 8.2)
    ax.set_ylim(-2.0, 5.9)
    save(fig, out("03-loop.svg"))


def fig_regenerator():
    fig, ax = plt.subplots(figsize=(8.6, 5.8))
    clean_axes(ax)
    hx(ax, 3.5, 4.6, 3.0, 0.8, RED, "冷凝器", fc=RED_FILL)
    hx(ax, 3.5, -0.6, 3.0, 0.8, BLUE, "蒸发器", fc=BLUE_FILL, lab_pos="bottom")
    compressor(ax, 7.6, 3.4, label=None)
    ax.text(8.15, 3.4, "压缩机", fontsize=12.5, va="center")
    valve(ax, 0.0, 0.0, label="节流阀", lab_dx=-0.35, ha="right")
    ax.add_patch(FancyBboxPatch((5.35, 0.9), 1.1, 2.0, boxstyle="round,pad=0,rounding_size=0.08",
                                fc=GRAY_FILL, ec=INK, lw=1.4, zorder=3))
    ax.text(6.6, 1.2, "回热器", ha="left", va="center", fontsize=12.5)
    # 排气 2 → 冷凝器
    pipe(ax, [(7.6, 3.82), (7.6, 4.6), (5.0, 4.6)], color=INK, arrows=[(1, 0.5)], z=4)
    # 高压液体 3 → 回热器（向下）→ 4 → 节流阀
    pipe(ax, [(2.0, 4.6), (1.2, 4.6), (1.2, 3.6), (5.65, 3.6), (5.65, 0.4), (0.0, 0.4), (0.0, 0.22)], color=RED,
         arrows=[(2, 0.5), (3, 0.5), (4, 0.4)], z=4)
    pipe(ax, [(0.0, -0.22), (0.0, -0.6), (2.0, -0.6)], color=INK, arrows=[(1, 0.5)], z=4)
    # 低压蒸气 0 → 回热器（向上）→ 1 → 压缩机
    pipe(ax, [(5.0, -0.6), (6.15, -0.6), (6.15, 3.4), (7.18, 3.4)], color=BLUE,
         arrows=[(0, 0.5), (1, 0.62), (2, 0.5)], z=4)
    heat(ax, (5.72, 1.9), (6.08, 1.9), ORANGE)
    tag(ax, 1.2, 4.1, "3", color=RED)
    tag(ax, 2.6, 0.4, "4", color=RED)
    tag(ax, 0.0, -0.45, "5")
    tag(ax, 5.55, -0.6, "0", color=BLUE)
    tag(ax, 6.7, 3.4, "1", color=BLUE)
    tag(ax, 7.6, 4.2, "2")
    ax.text(3.4, 3.8, "高压液体：3→4 放热（过冷）", color=RED, fontsize=11, ha="center", va="bottom")
    ax.text(6.35, -0.25, "低压蒸气：0→1 吸热（过热）", color=BLUE, fontsize=11, ha="left")
    ax.set_xlim(-1.8, 10.2)
    ax.set_ylim(-1.7, 5.5)
    save(fig, out("03-regenerator.svg"))


def fig_interstage():
    fig, ax = plt.subplots(figsize=(8.6, 6.0))
    clean_axes(ax)
    hx(ax, 3.0, 6.0, 3.2, 0.8, RED, "冷凝器", fc=RED_FILL)
    hx(ax, 3.0, -0.6, 3.2, 0.8, BLUE, "蒸发器", fc=BLUE_FILL, lab_pos="bottom")
    vessel(ax, 3.0, 2.7, 2.2, 1.3, "", level=0.38)
    ax.text(3.0, 3.2, "中间冷却器", ha="center", fontsize=12, zorder=6)
    ax.text(3.0, 2.25, "中间压力 $p_m$", ha="center", fontsize=10.5, color=MUTED, zorder=6)
    compressor(ax, 7.0, 4.5, label="高压级", lab_dx=0.55)
    compressor(ax, 7.0, 1.0, label="低压级", lab_dx=0.55)
    valve(ax, 0.0, 4.4, label="阀 1", lab_dx=-0.35, ha="right")
    valve(ax, 0.0, 1.0, label="阀 2", lab_dx=-0.35, ha="right")
    # 高压循环 g→e→d→a
    pipe(ax, [(3.6, 3.35), (3.6, 4.0), (6.0, 4.0), (6.0, 4.5), (6.58, 4.5)], color=RED, arrows=[(1, 0.5)])
    pipe(ax, [(7.0, 4.92), (7.0, 6.0), (4.6, 6.0)], color=RED, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(1.4, 6.0), (0.0, 6.0), (0.0, 4.62)], color=RED, arrows=[(0, 0.5), (1, 0.4)])
    pipe(ax, [(0.0, 4.18), (0.0, 3.6), (1.9, 3.6), (1.9, 3.1)], color=RED, arrows=[(1, 0.5)])
    # 低压循环 f→j→c→b
    pipe(ax, [(2.4, 2.1), (2.4, 1.6), (0.0, 1.6), (0.0, 1.22)], color=BLUE, arrows=[(1, 0.5)])
    pipe(ax, [(0.0, 0.78), (0.0, -0.6), (1.4, -0.6)], color=BLUE, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(4.6, -0.6), (7.0, -0.6), (7.0, 0.58)], color=BLUE, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(7.0, 1.42), (7.0, 2.0), (4.4, 2.0), (4.4, 2.3), (4.1, 2.3)], color=BLUE, arrows=[(1, 0.5)])
    for (x, y, t, c) in [(4.8, 4.0, "g", RED), (7.0, 5.5, "e", RED), (0.0, 5.35, "d", RED), (1.0, 3.6, "a", RED),
                         (1.3, 1.6, "f", BLUE), (0.0, 0.0, "j", BLUE), (5.8, -0.6, "c", BLUE), (5.6, 2.0, "b", BLUE)]:
        tag(ax, x, y, t, color=c)
    ax.text(7.3, 5.6, "高压级流量 $\\dot m_H$", color=RED, fontsize=11.5, ha="left")
    ax.text(7.3, -0.15, "低压级流量 $\\dot m_L$", color=BLUE, fontsize=11.5, ha="left")
    ax.set_xlim(-1.6, 9.0)
    ax.set_ylim(-1.7, 7.0)
    save(fig, out("03-interstage.svg"))


def fig_cascade():
    fig, ax = plt.subplots(figsize=(8.8, 6.2))
    clean_axes(ax)
    # 高温级（上）
    hx(ax, 3.0, 6.0, 3.0, 0.75, RED, "冷凝器", fc=RED_FILL, lab_dx=-0.8)
    compressor(ax, 6.0, 4.4, label="高温级压缩机", lab_dx=0.55)
    valve(ax, 0.0, 4.4, label="", lab_dx=-0.35)
    # 冷凝蒸发器
    ax.add_patch(FancyBboxPatch((1.3, 2.35), 3.4, 1.3, boxstyle="round,pad=0,rounding_size=0.1",
                                fc=GRAY_FILL, ec=INK, lw=1.4, zorder=3))
    ax.plot([1.45, 4.55], [3.0, 3.0], color=INK, lw=1.0, ls="--", zorder=4)
    ax.text(3.0, 3.3, "高温级在这里蒸发", ha="center", fontsize=10.5, color=ORANGE, zorder=5)
    ax.text(3.0, 2.65, "低温级在这里冷凝", ha="center", fontsize=10.5, color=BLUE, zorder=5)
    ax.text(5.0, 3.0, "冷凝蒸发器", ha="left", fontsize=12.5, va="center")
    # 低温级（下）
    hx(ax, 3.0, 0.0, 3.0, 0.75, BLUE, "蒸发器", fc=BLUE_FILL, lab_pos="bottom", lab_dx=-0.8)
    compressor(ax, 6.0, 1.6, label="低温级压缩机", lab_dx=0.55)
    valve(ax, 0.0, 1.6, label="", lab_dx=-0.35)
    H = ORANGE
    pipe(ax, [(4.7, 3.3), (6.0, 3.3), (6.0, 3.98)], color=H, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(6.0, 4.82), (6.0, 6.0), (4.5, 6.0)], color=H, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(1.5, 6.0), (0.0, 6.0), (0.0, 4.62)], color=H, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(0.0, 4.18), (0.0, 3.3), (1.3, 3.3)], color=H, arrows=[(0, 0.5), (1, 0.5)])
    L = BLUE
    pipe(ax, [(4.5, 0.0), (6.0, 0.0), (6.0, 1.18)], color=L, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(6.0, 2.02), (6.0, 2.7), (4.7, 2.7)], color=L, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(1.3, 2.7), (0.0, 2.7), (0.0, 1.82)], color=L, arrows=[(0, 0.5), (1, 0.5)])
    pipe(ax, [(0.0, 1.38), (0.0, 0.0), (1.5, 0.0)], color=L, arrows=[(0, 0.5), (1, 0.5)])
    ax.text(-0.35, 5.2, "高温级\n（如 R134a）", color=H, fontsize=11.5, ha="right", va="center")
    ax.text(-0.35, 0.9, "低温级\n（如 R744）", color=L, fontsize=11.5, ha="right", va="center")
    heat(ax, (3.8, 6.45), (3.8, 7.25), RED)
    ax.text(4.05, 6.9, "向环境放热", color=RED, fontsize=11.5, va="center")
    heat(ax, (3.8, -1.25), (3.8, -0.45), BLUE)
    ax.text(4.05, -0.85, "从冷库吸热", color=BLUE, fontsize=11.5, va="center")
    ax.set_xlim(-2.4, 9.0)
    ax.set_ylim(-1.8, 7.4)
    save(fig, out("03-cascade.svg"))


# ============================================================ 第三章：压焓图
FL = "R134a"


def base_cycle(t0=-10, tk=40):
    p0 = State(FL, T=t0, Q=1).p
    pk = State(FL, T=tk, Q=0).p
    return p0, pk


def fig_four():
    fig, axes = plt.subplots(2, 2, figsize=(10, 7.6), sharex=True, sharey=True)
    t0, tk = -10, 40
    p0, pk = base_cycle(t0, tk)
    s0 = State(FL, P=p0, Q=1)
    s3 = State(FL, P=pk, Q=0)
    sh = State(FL, P=p0, T=t0 + 20)
    sc = State(FL, P=pk, T=tk - 12)
    titles = ["(a) 饱和循环", "(b) 吸气过热", "(c) 液体过冷", "(d) 回热循环"]
    for ax, ti in zip(axes.flat, titles):
        draw_dome_ph(ax, FL, -40)
        ph_axes(ax, ti, xlabel=False)
    for ax in axes[1]:
        ax.set_xlabel("比焓 $h$")

    def cyc(ax, s1, s4, extra=None):
        s2 = State(FL, P=pk, S=s1.s)
        h2, p2 = isentrope_ph(FL, s1.s, p0, pk)
        path(ax, h2, p2, color=INK)
        path(ax, [s2.h, s4.h], [pk, pk], color=RED, arrow_at=0.5)
        path(ax, [s4.h, s4.h], [pk, p0], color=INK)
        path(ax, [s4.h, s1.h], [p0, p0], color=BLUE, arrow_at=0.5)
        return s2

    # a
    ax = axes[0, 0]
    s2 = cyc(ax, s0, s3)
    for (h, p, t, dx, dy) in [(s0.h, p0, "1", 6, 0), (s2.h, pk, "2", 7, 0), (s3.h, pk, "4", -8, 0), (s3.h, p0, "5", -8, 0)]:
        dot(ax, h, p)
        lbl(ax, h, p, t, dx, 0)
    # b
    ax = axes[0, 1]
    s2 = cyc(ax, sh, s3)
    for (h, p, t, dx) in [(s0.h, p0, "0", 0), (sh.h, p0, "1", 6), (s2.h, pk, "2", 7), (s3.h, pk, "4", -8), (s3.h, p0, "5", -8)]:
        dot(ax, h, p)
        if t == "0":
            lbl(ax, h, p * 0.86, t)
        else:
            lbl(ax, h, p, t, dx)
    ax.text((s0.h + sh.h) / 2, p0 * 1.18, "过热", color=BLUE, ha="center", fontsize=11)
    # c
    ax = axes[1, 0]
    s2 = cyc(ax, s0, sc)
    for (h, p, t, dx) in [(s0.h, p0, "1", 6), (s2.h, pk, "2", 7), (sc.h, pk, "4", -8), (sc.h, p0, "5", -8)]:
        dot(ax, h, p)
        lbl(ax, h, p, t, dx)
    dot(ax, s3.h, pk)
    lbl(ax, s3.h, pk * 1.16, "3")
    ax.text(sc.h - 4, pk * 0.72, "过冷", color=RED, ha="right", fontsize=11)
    # d：回热，过热焓差 = 过冷焓差
    ax = axes[1, 1]
    dh = sh.h - s0.h
    s4r = State(FL, P=pk, H=s3.h - dh)
    s2 = cyc(ax, sh, s4r)
    for (h, p, t, dx) in [(sh.h, p0, "1", 6), (s2.h, pk, "2", 7), (s4r.h, pk, "4", -8), (s4r.h, p0, "5", -8)]:
        dot(ax, h, p)
        lbl(ax, h, p, t, dx)
    dot(ax, s0.h, p0)
    lbl(ax, s0.h, p0 * 0.86, "0")
    dot(ax, s3.h, pk)
    lbl(ax, s3.h, pk * 1.16, "3")
    ax.text(300, 0.55, "回热器里：\n$h_1-h_0=h_3-h_4$", color=MUTED, ha="center", fontsize=11)
    for ax in axes.flat:
        ax.set_xlim(160, 475)
        ax.set_ylim(0.1, 5.2)
    fig.tight_layout(h_pad=1.5, w_pad=1.5)
    save(fig, out("03-four.svg"))


def fig_shift():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.4), sharey=True)
    for ax in (a1, a2):
        draw_dome_ph(ax, FL, -40)
        ph_axes(ax)

    def cycle(ax, t0, tk, color, ls, lw=2, labels=False):
        p0, pk = base_cycle(t0, tk)
        s1 = State(FL, P=p0, Q=1)
        s4 = State(FL, P=pk, Q=0)
        h2, p2 = isentrope_ph(FL, s1.s, p0, pk)
        xs = list(h2) + [s4.h, s4.h, s1.h]
        ys = list(p2) + [pk, p0, p0]
        ax.plot(xs, ys, color=color, ls=ls, lw=lw)
        return s1, s4, h2[-1], p0, pk

    o = cycle(a1, -10, 35, MUTED, "--", 1.5)
    n = cycle(a1, -10, 50, RED, "-")
    a1.annotate("", (n[1].h, n[4]), (o[1].h, o[4]), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.2))
    a1.text(n[1].h + 3, (n[3]) * 1.25, "单位制冷量 $q_0$ 变小", color=RED, fontsize=11)
    a1.text(n[2] - 5, n[4] * 1.15, "压缩功变大", color=RED, fontsize=11, ha="right")
    a1.set_title("(a) 冷凝温度升高（蒸发温度不变）", loc="left")
    o = cycle(a2, -5, 40, MUTED, "--", 1.5)
    n = cycle(a2, -25, 40, BLUE, "-")
    a2.annotate("", (n[0].h, n[3]), (o[0].h, o[3]), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2))
    a2.text(320, 0.42, "吸气压力降低，比体积 $v_1$ 变大\n同一台压缩机每转吸进的质量变少", color=BLUE, fontsize=10.5, ha="center", va="center")
    a2.set_title("(b) 蒸发温度降低（冷凝温度不变）", loc="left")
    for ax in (a1, a2):
        ax.set_xlim(160, 475)
        ax.set_ylim(0.08, 5.2)
    a1.plot([], [], color=MUTED, ls="--", label="原循环")
    a1.plot([], [], color=INK, label="改变后")
    a1.legend(loc="upper left")
    fig.tight_layout(w_pad=1.5)
    save(fig, out("03-shift.svg"))


def fig_real():
    """25–26 第 9 题（R22，t0=12，tk=50，过热 15 K，过冷 5 K）的真实压焓图。"""
    fl = "R22"
    fig, ax = plt.subplots(figsize=(8.6, 5.6))
    h, p, _, _ = dome(fl, -30)
    ax.plot(h, p, color=MUTED, lw=1.2)
    p0 = State(fl, T=12, Q=1).p
    pk = State(fl, T=50, Q=0).p
    s0 = State(fl, P=p0, Q=1)
    s1 = State(fl, P=p0, T=27)
    s2s = State(fl, P=pk, S=s1.s)
    h2 = 452.53
    s2 = State(fl, P=pk, H=h2)
    s2v = State(fl, P=pk, Q=1)
    s3 = State(fl, P=pk, Q=0)
    s4 = State(fl, P=pk, T=45)
    hh, pp = isentrope_ph(fl, s1.s, p0, pk)
    ax.plot(hh, pp, color=MUTED, lw=1.3, ls="--")
    ax.plot([s1.h, s2.h], [p0, pk], color=INK, lw=2)
    mid_arrow(ax, np.linspace(s1.h, s2.h, 21), np.geomspace(p0, pk, 21), 10, color=INK, ms=14)
    path(ax, [s2.h, s4.h], [pk, pk], color=RED, arrow_at=0.35)
    path(ax, [s4.h, s4.h], [pk, p0], color=INK)
    path(ax, [s4.h, s0.h], [p0, p0], color=BLUE, arrow_at=0.5)
    ax.plot([s0.h, s1.h], [p0, p0], color=BLUE, lw=2)
    pts = [(s0, "0", 0, -0.09), (s1, "1", 0, -0.09), (s2s, "2s", -6, 0.06), (s2, "2", 6, 0.06), (s2v, "2v", 0, 0.07),
           (s3, "3", 0, 0.07), (s4, "4", -6, 0.06), ]
    for st, t, dx, dyr in pts:
        dot(ax, st.h, st.p)
        ax.text(st.h + dx, st.p * (1 + dyr), t, ha="center", va="center", fontsize=12.5)
    dot(ax, s4.h, p0)
    ax.text(s4.h - 6, p0 * 0.92, "5", ha="center", fontsize=12.5)
    ax.text(265, p0 * 0.9, f"$p_0={p0:.3f}$ MPa（$t_0=12$ ℃）", color=BLUE, fontsize=11, va="top")
    ax.text(300, pk * 1.12, f"$p_k={pk:.3f}$ MPa（$t_k=50$ ℃）", color=RED, fontsize=11)
    ax.annotate("吸气过热 15 K", ((s0.h + s1.h) / 2, p0), (420, 0.52), fontsize=10.5, color=BLUE,
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.7))
    ax.annotate("液体过冷 5 K", ((s3.h + s4.h) / 2, pk), (205, 2.45), fontsize=10.5, color=RED,
                arrowprops=dict(arrowstyle="-", color=RED, lw=0.7))
    ax.annotate("实际压缩（虚线为等熵）", ((s1.h + s2.h) / 2 + 2, np.sqrt(p0 * pk)), (450, 1.0),
                fontsize=10.5, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7))
    ax.set_yscale("log")
    ax.set_xlim(190, 480)
    ax.set_ylim(0.35, 3.2)
    ax.set_xlabel("比焓 $h$ / (kJ/kg)")
    ax.set_ylabel("压力 $p$ / MPa")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}"))
    ax.yaxis.set_minor_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}" if v in (0.5, 2, 3) else ""))
    ax.grid(True, which="both", color=GRID, lw=0.4)
    save(fig, out("03-real.svg"))


def fig_r134a():
    """3.4 节三组 R134a 工况（饱和吸气、等熵压缩、饱和液节流），同一刻度便于对比。"""
    fl = "R134a"
    h, p, _, _ = dome(fl, -30)

    def states(t0, tk):
        s1 = State(fl, T=t0, Q=1)
        s4 = State(fl, T=tk, Q=0)
        s2 = State(fl, P=s4.p, S=s1.s)
        return s1, s2, s4

    base = states(0, 40)
    cases = [("03-r134a-base.svg", 0, 40, "基准：0 ℃ 蒸发，40 ℃ 冷凝", None),
             ("03-r134a-hot.svg", 0, 50, "冷凝温度升到 50 ℃（蒸发仍 0 ℃）", RED),
             ("03-r134a-cold.svg", -10, 40, "蒸发温度降到 −10 ℃（冷凝仍 40 ℃）", BLUE)]
    for name, t0, tk, title, hl in cases:
        fig, ax = plt.subplots(figsize=(8.2, 5.0))
        ax.plot(h, p, color=MUTED, lw=1.2)
        s1, s2, s4 = states(t0, tk)
        if hl is not None:
            b1, b2, b4 = base
            xs = [b1.h, b2.h, b4.h, b4.h, b1.h]
            ys = [b1.p, b2.p, b4.p, b1.p, b1.p]
            ax.plot(xs, ys, color=MUTED, ls="--", lw=1.3, label="基准循环")
        hh, pp = isentrope_ph(fl, s1.s, s1.p, s4.p)
        path(ax, hh, pp, color=INK)
        path(ax, [s2.h, s4.h], [s4.p, s4.p], color=RED, arrow_at=0.5)
        path(ax, [s4.h, s4.h], [s4.p, s1.p], color=INK)
        path(ax, [s4.h, s1.h], [s1.p, s1.p], color=BLUE, arrow_at=0.5)
        for st, t, dx, py in [(s1, "1", 7, s1.p), (s2, "2", 7, s4.p), (s4, "4", -8, s4.p), (s4, "5", -8, s1.p)]:
            dot(ax, st.h, py)
            ax.text(st.h + dx, py, t, ha="center", va="center", fontsize=12.5)
        q0, w0 = s1.h - s4.h, s2.h - s1.h
        ax.text((s1.h + s4.h) / 2, s1.p * 0.86, f"$q_0={q0:.1f}$ kJ/kg", color=BLUE, ha="center", va="top", fontsize=11)
        ax.text(s2.h + 4, np.sqrt(s1.p * s4.p), f"$w_0={w0:.1f}$\nkJ/kg", fontsize=11, va="center")
        ax.text(s4.h + 8, s4.p * 1.07, f"{s4.p:.3f} MPa（{tk} ℃）", color=RED, fontsize=10.5)
        ax.text(s4.h + 8, s1.p * 1.07, f"{s1.p:.3f} MPa（{t0} ℃）".replace("-", "−"), color=BLUE, fontsize=10.5)
        ax.set_title(title, loc="left")
        ax.set_yscale("log")
        ax.set_xlim(190, 470)
        ax.set_ylim(0.13, 2.6)
        ax.set_xlabel("比焓 $h$ / (kJ/kg)")
        ax.set_ylabel("压力 $p$ / MPa")
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}"))
        ax.yaxis.set_minor_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}" if v in (0.2, 0.5, 2) else ""))
        ax.grid(True, which="both", color=GRID, lw=0.4)
        if hl is not None:
            ax.legend(loc="upper left")
        save(fig, out(name))


def fig_twoph():
    """复叠：R744 低温级与 R134a 高温级画在同一条温度轴上。"""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.8), sharey=True)
    specs = [(a1, "CO2", -50, -10, BLUE, "低温级 R744（−50 ℃ 蒸发，−10 ℃ 冷凝）", -55),
             (a2, "R134a", -15, 40, ORANGE, "高温级 R134a（−15 ℃ 蒸发，40 ℃ 冷凝）", -45)]
    for ax, fl, t0, tk, c, title, tmin in specs:
        _, _, s, T = dome(fl, tmin)
        ax.plot(s, T, color=MUTED, lw=1.2)
        p0 = State(fl, T=t0, Q=1).p
        pk = State(fl, T=tk, Q=0).p
        s1 = State(fl, P=p0, Q=1)
        s2 = State(fl, P=pk, S=s1.s)
        s4 = State(fl, P=pk, Q=0)
        s5 = State(fl, P=p0, H=s4.h)
        path(ax, [s1.s, s1.s], [s1.T, s2.T], color=INK)
        ss, TT = isobar_Ts(fl, pk, s2.h, s4.h)
        path(ax, ss, TT, color=RED, arrow_at=0.3)
        ax.plot([s4.s, s5.s], [s4.T, s5.T], color=INK, lw=1.6, ls="--")
        path(ax, [s5.s, s1.s], [s5.T, s1.T], color=BLUE)
        for st, t, dx, dy in [(s1, "1", 0.06, -3), (s2, "2", 0.06, 3), (s4, "4", -0.06, 3), (s5, "5", -0.05, -4)]:
            dot(ax, st.s, st.T)
            ax.text(st.s + dx, st.T + dy, t, ha="center", va="center", fontsize=12)
        ax.set_title(title, loc="left", fontsize=11.5)
        ax.set_xlabel("比熵 $s$ / (kJ/(kg·K))")
        ax.grid(True, color=GRID, lw=0.5)
    for ax in (a1, a2):
        ax.axhspan(-15, -10, color=GREEN, alpha=0.12, lw=0)
    a2.text(1.45, -7, "冷凝蒸发器：低温级在 −10 ℃ 放热，\n高温级在 −15 ℃ 吸热", ha="center",
            va="bottom", fontsize=10, color=GREEN)
    a1.axhline(-45, color=BLUE, lw=1, ls=":")
    a1.text(0.98, -43, "冷库 −45 ℃", transform=a1.get_yaxis_transform(), ha="right", fontsize=10, color=BLUE)
    a2.axhline(35, color=RED, lw=1, ls=":")
    a2.text(0.02, 31, "环境 < 40 ℃", transform=a2.get_yaxis_transform(), fontsize=10, color=RED)
    a1.set_ylabel("温度 $t$ / ℃")
    a1.set_ylim(-60, 75)
    fig.tight_layout(w_pad=1.5)
    save(fig, out("03-twots.svg"))


# ============================================================ 第四章
def fig_absorb():
    fig, ax = plt.subplots(figsize=(9.4, 6.4))
    clean_axes(ax)
    vessel(ax, 1.6, 5.0, 2.6, 1.1, "发生器", level=0.45, liq=RED_FILL, lab_pos="top", lab_dx=-0.7)
    vessel(ax, 1.6, 0.0, 2.6, 1.1, "吸收器", level=0.45, liq=BLUE_FILL, lab_pos="bottom", lab_dx=-0.7)
    hx(ax, 7.0, 5.0, 2.6, 0.9, RED, "冷凝器", fc=RED_FILL, lab_dx=-0.7)
    hx(ax, 7.0, 0.0, 2.6, 0.9, BLUE, "蒸发器", fc=BLUE_FILL, lab_pos="bottom", lab_dx=-0.7)
    # 溶液热交换器
    ax.add_patch(FancyBboxPatch((0.55, 2.1), 2.1, 0.9, boxstyle="round,pad=0,rounding_size=0.08",
                                fc=GRAY_FILL, ec=INK, lw=1.4, zorder=3))
    ax.text(-0.35, 2.55, "溶液\n热交换器", ha="right", va="center", fontsize=11.5)
    pump(ax, 1.0, 1.2, label="溶液泵", lab_dx=-0.42)
    valve(ax, 2.2, 1.2, label="溶液阀", lab_dx=0.35)
    valve(ax, 9.0, 2.5, label="节流阀", lab_dx=0.35)
    # 稀溶液上行（左）
    pipe(ax, [(1.0, 0.55), (1.0, 0.9)], color=BLUE)
    pipe(ax, [(1.0, 1.5), (1.0, 4.45)], color=BLUE, arrows=[(0, 0.75)])
    # 浓溶液下行（右）
    pipe(ax, [(2.2, 4.45), (2.2, 1.42)], color=RED, arrows=[(0, 0.2)])
    pipe(ax, [(2.2, 0.98), (2.2, 0.55)], color=RED, arrows=[(0, 0.6)])
    ax.text(0.85, 3.6, "稀溶液", ha="right", fontsize=11, color=BLUE)
    ax.text(2.35, 3.6, "浓溶液", ha="left", fontsize=11, color=RED)
    # 冷剂水蒸气
    pipe(ax, [(2.9, 5.25), (5.7, 5.25)], color=RED, arrows=[(0, 0.5)])
    ax.text(4.3, 5.45, "高压水蒸气", ha="center", fontsize=11, color=RED)
    pipe(ax, [(8.3, 5.0), (9.0, 5.0), (9.0, 2.72)], color=INK, arrows=[(1, 0.5)])
    pipe(ax, [(9.0, 2.28), (9.0, 0.0), (8.3, 0.0)], color=INK, arrows=[(0, 0.5)])
    ax.text(9.2, 3.8, "冷剂水", fontsize=11, ha="left")
    pipe(ax, [(5.7, -0.25), (2.9, -0.25)], color=BLUE, arrows=[(0, 0.5)])
    ax.text(4.3, -0.05, "低压水蒸气", ha="center", fontsize=11, color=BLUE)
    # 高低压分界
    ax.plot([-1.2, 10.2], [2.5 + 0.0, 2.5], color=MUTED, lw=0.8, ls=":", zorder=0)
    ax.text(5.0, 2.7, "高压侧", ha="center", fontsize=10.5, color=RED)
    ax.text(5.0, 2.3, "低压侧", ha="center", va="top", fontsize=10.5, color=BLUE)
    # 热量
    heat(ax, (2.3, 6.75), (2.3, 5.65), RED)
    ax.text(2.55, 6.3, "$Q_g$ 驱动热源", color=RED, fontsize=12)
    heat(ax, (7.7, 5.5), (7.7, 6.5), RED)
    ax.text(7.95, 6.1, "$Q_k$ 冷却水带走", color=RED, fontsize=12)
    heat(ax, (7.7, -1.55), (7.7, -0.5), BLUE)
    ax.text(7.95, -1.1, "$Q_0$ 冷冻水放热", color=BLUE, fontsize=12)
    heat(ax, (2.3, -0.6), (2.3, -1.6), BLUE)
    ax.text(2.55, -1.15, "$Q_a$ 冷却水带走", color=BLUE, fontsize=12)
    ax.set_xlim(-1.6, 10.4)
    ax.set_ylim(-2.0, 7.1)
    save(fig, out("04-absorb.svg"))


def _box(ax, x, y, text, color, fc, w=2.5, h=0.95):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                fc=fc, ec=color, lw=1.6, zorder=3))
    ax.text(x, y, text, ha="center", va="center", fontsize=13, color=INK, zorder=4)


def fig_effect():
    """两级吸收（分段升压）与双效吸收（热量再用一次）。"""
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.6, 6.2))
    for ax in (a, b):
        clean_axes(ax)
        ax.set_xlim(-0.6, 8.6)
        ax.set_ylim(-1.5, 8.2)
    # (a) 两级：横线是压力等级
    a.text(-0.4, 7.7, "(a) 两级吸收：分两段升压", fontsize=14, ha="left")
    for y, t in ((0, "蒸发\n压力"), (3, "中间\n压力"), (6, "冷凝\n压力")):
        a.plot([0.7, 8.4], [y, y], color=MUTED, lw=0.9, ls=":", zorder=0)
        a.text(0.5, y, t, ha="right", va="center", fontsize=11.5, color=MUTED)
    _box(a, 2.6, 0, "低压吸收器", BLUE, BLUE_FILL)
    _box(a, 2.6, 3, "低压发生器", RED, RED_FILL)
    _box(a, 6.6, 3, "高压吸收器", BLUE, BLUE_FILL)
    _box(a, 6.6, 6, "高压发生器", RED, RED_FILL)
    arrow(a, (2.6, 0.5), (2.6, 2.5), lw=2, ms=16)
    a.text(2.8, 1.5, "泵送溶液", fontsize=11.5, va="center")
    arrow(a, (3.87, 3), (5.33, 3), color=RED, lw=2, ms=16)
    a.text(4.6, 3.2, "蒸气", fontsize=11.5, color=RED, ha="center")
    arrow(a, (6.6, 3.5), (6.6, 5.5), lw=2, ms=16)
    a.text(6.8, 4.5, "泵送溶液", fontsize=11.5, va="center")
    arrow(a, (5.33, 6), (3.6, 6), color=RED, lw=2, ms=16)
    a.text(3.5, 6, "去冷凝器", fontsize=12, color=RED, ha="right", va="center",
           bbox=dict(fc="white", ec="none", pad=1.5))
    arrow(a, (5.6, 0), (3.87, 0), color=BLUE, lw=2, ms=16)
    a.text(5.7, 0, "蒸发器来汽", fontsize=12, color=BLUE, ha="left", va="center",
           bbox=dict(fc="white", ec="none", pad=1.5))
    heat(a, (2.6, 4.7), (2.6, 3.55), RED)
    a.text(2.6, 4.85, "低温热源", fontsize=12, color=RED, ha="center")
    heat(a, (6.6, 7.55), (6.6, 6.55), RED)
    a.text(6.95, 7.1, "低温热源", fontsize=12, color=RED, ha="left", va="center")
    # (b) 双效：一份外热用两次
    b.text(-0.4, 7.7, "(b) 双效吸收：一份热用两次", fontsize=14, ha="left")
    _box(b, 2.6, 5.6, "高温发生器", RED, RED_FILL)
    _box(b, 2.6, 2.7, "低温发生器", ORANGE, "#fff1e5")
    _box(b, 6.8, 2.7, "冷凝器", BLUE, BLUE_FILL, w=2.0)
    heat(b, (0.0, 5.6), (1.3, 5.6), RED)
    b.text(0.1, 6.25, "外部热源", fontsize=12, color=RED, ha="center")
    arrow(b, (2.6, 5.1), (2.6, 3.2), color=RED, lw=2, ms=16)
    b.text(2.85, 4.15, "第一股蒸气，在下面\n凝结，放出的热再用一次", fontsize=11.5,
           color=RED, va="center", ha="left")
    arrow(b, (3.87, 2.85), (5.78, 2.85), color=ORANGE, lw=2, ms=16)
    b.text(4.82, 3.05, "第二股蒸气", fontsize=11.5, color=ORANGE, ha="center")
    pipe(b, [(2.6, 2.22), (2.6, 1.2), (6.8, 1.2), (6.8, 2.2)], color=INK, lw=2,
         arrows=[(1, 0.5)])
    b.text(4.7, 0.85, "第一股蒸气凝成的水", fontsize=11.5, ha="center", va="top")
    b.text(4.0, -0.6, "两股制冷剂都去蒸发器制冷", fontsize=12.5, ha="center", color=BLUE)
    fig.subplots_adjust(wspace=0.04)
    save(fig, out("04-effect.svg"))


# ============================================================ 第五章
def fig_co2():
    fl = "CO2"
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.6))
    h, p, s, T = dome(fl, -40)
    a1.plot(h, p, color=MUTED, lw=1.2)
    a2.plot(s, T, color=MUTED, lw=1.2)
    p0 = State(fl, T=0, Q=1).p
    ph = 10.0
    s1 = State(fl, P=p0, T=5)
    s2 = State(fl, P=ph, S=s1.s)
    s3 = State(fl, P=ph, T=35)
    s4 = State(fl, P=p0, H=s3.h)
    hh, pp = isentrope_ph(fl, s1.s, p0, ph)
    path(a1, hh, pp, color=INK)
    path(a1, [s2.h, s3.h], [ph, ph], color=RED)
    path(a1, [s3.h, s3.h], [ph, p0], color=INK)
    path(a1, [s4.h, s1.h], [p0, p0], color=BLUE)
    pc = CP.PropsSI("Pcrit", fl) / 1e6
    a1.axhline(pc, color=MUTED, lw=0.8, ls=":")
    a1.text(160, pc * 0.92, f"临界压力 {pc:.2f} MPa", fontsize=10, color=MUTED, va="top")
    for st, t, dx, dyr in [(s1, "1", 10, 0), (s2, "2", 10, 0), (s3, "3", -10, 0), (s4, "4", -10, 0)]:
        dot(a1, st.h, st.p)
        a1.text(st.h + dx, st.p * (1 + dyr), t, ha="center", va="center", fontsize=12)
    a1.text((s2.h + s3.h) / 2, ph * 1.12, "气体冷却器：不凝结，只降温", color=RED, ha="center", fontsize=10.5)
    a1.set_yscale("log")
    a1.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}"))
    a1.yaxis.set_minor_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}" if round(v) in (2, 3, 5) else ""))
    a1.set_xlim(150, 520)
    a1.set_ylim(1.5, 15)
    a1.set_xlabel("比焓 $h$ / (kJ/kg)")
    a1.set_ylabel("压力 $p$ / MPa")
    a1.set_title("(a) 压焓图", loc="left")
    a1.grid(True, which="both", color=GRID, lw=0.4)
    # T-s
    path(a2, [s1.s, s2.s], [s1.T, s2.T], color=INK)
    ss, TT = isobar_Ts(fl, ph, s2.h, s3.h)
    path(a2, ss, TT, color=RED, arrow_at=0.4)
    a2.plot([s3.s, s4.s], [s3.T, s4.T], color=INK, lw=1.6, ls="--")
    ss, TT = isobar_Ts(fl, p0, s4.h, s1.h)
    path(a2, ss, TT, color=BLUE)
    for st, t, dx, dy in [(s1, "1", 0.05, -3), (s2, "2", 0.05, 3), (s3, "3", -0.05, 3), (s4, "4", -0.04, -5)]:
        dot(a2, st.s, st.T)
        a2.text(st.s + dx, st.T + dy, t, ha="center", va="center", fontsize=12)
    # 水的升温线（逆流）
    a2.plot([s3.s - 0.02, s2.s - 0.12], [s3.T - 5, s2.T - 25], color=GREEN, lw=1.4, ls="-.")
    a2.text(1.25, 85, "点划线：被加热的水\n（逆流，两者温度贴得近）", color=GREEN, fontsize=10.5)
    tc = CP.PropsSI("Tcrit", fl) - K0
    a2.axhline(tc, color=MUTED, lw=0.8, ls=":")
    a2.text(0.93, tc + 2, f"临界温度 {tc:.1f} ℃", fontsize=10, color=MUTED)
    a2.set_xlabel("比熵 $s$ / (kJ/(kg·K))")
    a2.set_ylabel("温度 $t$ / ℃")
    a2.set_title("(b) 温熵图", loc="left")
    a2.set_xlim(0.9, 2.15)
    a2.set_ylim(-15, 120)
    a2.grid(True, color=GRID, lw=0.4)
    fig.tight_layout(w_pad=2)
    save(fig, out("05-co2.svg"))


def psat_w(t):
    """水的饱和蒸气压，kPa（马格努斯式，0–50 ℃ 足够准）。"""
    return 0.61094 * np.exp(17.625 * t / (t + 243.04))


def fig_air():
    pa = 101.325
    t = np.linspace(5, 45, 300)
    ds = 622 * psat_w(t) / (pa - psat_w(t))
    fig, ax = plt.subplots(figsize=(8.4, 5.0))
    ax.plot(t, ds, color=INK, lw=1.8)
    ax.text(14.6, 11.0, "饱和线\n（相对湿度 100%）", fontsize=10.5, ha="right", va="center")
    for phi in (0.2, 0.4, 0.6, 0.8):
        d = 622 * phi * psat_w(t) / (pa - phi * psat_w(t))
        ax.plot(t, d, color=GRID, lw=1)
        if d[-1] < 29:
            ax.text(45.3, d[-1], f"{int(phi*100)}%", fontsize=9, color=MUTED, va="center")
    # 等焓线（≈等湿球）
    def h_of(tt, d):
        return 1.006 * tt + d / 1000 * (2501 + 1.86 * tt)
    for hv in (40, 50, 60, 70, 80, 90):
        tt = np.linspace(5, 45, 200)
        d = (hv - 1.006 * tt) / (2501 + 1.86 * tt) * 1000
        sat = 622 * psat_w(tt) / (pa - psat_w(tt))
        m = (d > 0) & (d <= sat)
        ax.plot(tt[m], d[m], color=MUTED, lw=0.7, ls="--")
    # 过程
    tA, dA = 38.0, 10.0
    hA = h_of(tA, dA)
    tt = np.linspace(tA, 5, 400)
    d = (hA - 1.006 * tt) / (2501 + 1.86 * tt) * 1000
    sat = 622 * psat_w(tt) / (pa - psat_w(tt))
    iwb = np.argmax(d >= sat)
    twb, dwb = tt[iwb], d[iwb]
    tB = tA - 0.85 * (tA - twb)
    dB = (hA - 1.006 * tB) / (2501 + 1.86 * tB) * 1000
    path(ax, [tA, tB], [dA, dB], color=BLUE, lw=2.4)
    dot(ax, twb, dwb, c=MUTED)
    ax.text(twb - 0.5, dwb + 1.0, f"湿球温度 ≈ {twb:.0f} ℃", ha="right", fontsize=10.5, color=MUTED)
    tC, dC = tA, 5.0
    path(ax, [tA, tC], [dA, dC], color=ORANGE, lw=2.4)
    hC = h_of(tC, dC)
    tt = np.linspace(tC, 5, 400)
    d2 = (hC - 1.006 * tt) / (2501 + 1.86 * tt) * 1000
    sat2 = 622 * psat_w(tt) / (pa - psat_w(tt))
    iwb2 = np.argmax(d2 >= sat2)
    tD = tC - 0.85 * (tC - tt[iwb2])
    dD = (hC - 1.006 * tD) / (2501 + 1.86 * tD) * 1000
    path(ax, [tC, tD], [dC, dD], color=GREEN, lw=2.4)
    for (x, y, l, dx, dy) in [(tA, dA, "A", 0.8, 0.6), (tB, dB, "B", -0.2, 1.3), (tC, dC, "C", 0.9, -0.4), (tD, dD, "D", -0.5, -1.2)]:
        dot(ax, x, y)
        ax.text(x + dx, y + dy, l, fontsize=13, ha="center", va="center")
    ax.text(31, 14.6, "A→B 直接蒸发：\n降温、加湿，焓近似不变", color=BLUE, fontsize=10.5)
    ax.text(39, 7.2, "A→C\n先除湿", color=ORANGE, fontsize=10.5)
    ax.text(16.5, 4.2, "C→D 再蒸发：\n能降到更低温度", color=GREEN, fontsize=10.5)
    ax.text(6, 27.5, "虚线：等焓线（≈ 等湿球温度线）", fontsize=10, color=MUTED)
    ax.set_xlim(5, 46)
    ax.set_ylim(0, 30)
    ax.set_xlabel("干球温度 $t$ / ℃")
    ax.set_ylabel("含湿量 $d$ / (g/kg 干空气)")
    save(fig, out("05-air.svg"))


def fig_cdu():
    fig, ax = plt.subplots(figsize=(10.6, 5.0))
    clean_axes(ax)
    ys = (3.3, 2.1, 0.9)
    for y in ys:
        ax.add_patch(Rectangle((0.0, y - 0.35), 1.6, 0.7, fc=GRAY_FILL, ec=INK, lw=1.2, zorder=3))
        ax.add_patch(Rectangle((0.35, y - 0.18), 0.9, 0.36, fc="#57606a", ec="none", zorder=4))
        ax.text(0.8, y, "芯片", color="white", ha="center", va="center", fontsize=9.5, zorder=5)
        pipe(ax, [(2.4, y + 0.15), (1.6, y + 0.15)], color=BLUE, arrows=[(0, 0.5)], lw=1.6)
        pipe(ax, [(1.6, y - 0.15), (3.0, y - 0.15)], color=RED, arrows=[(0, 0.35)], lw=1.6)
    ax.text(0.8, 3.85, "冷板 ×3（并联）", ha="center", fontsize=11.5)
    # 二次侧：回液 → 二次泵 → 板换上端；板换下端 → 供液
    pipe(ax, [(3.0, 0.75), (3.0, 4.4), (5.5, 4.4), (5.5, 3.75)], color=RED, lw=2.2, arrows=[(0, 0.85), (2, 0.5)])
    pump(ax, 4.2, 4.4, r=0.24, label=None)
    ax.text(4.2, 4.05, "二次泵", ha="center", va="top", fontsize=10.5)
    pipe(ax, [(5.5, 0.85), (5.5, -0.3), (2.4, -0.3), (2.4, 3.45)], color=BLUE, lw=2.2, arrows=[(1, 0.5), (2, 0.15)])
    ax.text(3.95, -0.55, "二次侧供液 35 ℃", color=BLUE, fontsize=11, ha="center", va="top")
    ax.text(3.0, 4.95, "二次侧回液 45 ℃", color=RED, fontsize=11, ha="center")
    # 板式换热器
    ax.add_patch(Rectangle((5.15, 0.85), 0.7, 2.9, fc=GRAY_FILL, ec=INK, lw=1.4, zorder=3))
    for yy in np.linspace(1.05, 3.55, 9):
        ax.plot([5.2, 5.8], [yy, yy], color=MUTED, lw=0.7, zorder=4)
    ax.text(6.05, 2.3, "板式\n换热器", ha="left", va="center", fontsize=10.5)
    ax.add_patch(FancyBboxPatch((3.7, -1.15), 3.3, 6.6, boxstyle="round,pad=0,rounding_size=0.15",
                                fc="none", ec=MUTED, lw=1.2, ls="--", zorder=1))
    ax.text(6.9, 5.2, "CDU", ha="right", fontsize=12, color=MUTED)
    # 一次侧：板换上端出 40 ℃ → 干冷器 → 30 ℃ 回板换下端
    pipe(ax, [(5.85, 3.5), (8.9, 3.5), (8.9, 3.15)], color=RED, lw=2.2, arrows=[(0, 0.6)])
    pipe(ax, [(8.9, 1.85), (8.9, 1.1), (5.85, 1.1)], color=BLUE, lw=2.2, arrows=[(1, 0.75)])
    pump(ax, 7.6, 1.1, r=0.24, label=None)
    ax.text(7.6, 1.45, "一次泵", ha="center", va="bottom", fontsize=10.5)
    ax.text(7.35, 3.7, "一次侧回水 40 ℃", color=RED, fontsize=11, ha="center")
    ax.text(7.2, 0.75, "一次侧供水 30 ℃", color=BLUE, fontsize=11, ha="center", va="top")
    ax.add_patch(FancyBboxPatch((8.2, 1.85), 1.4, 1.3, boxstyle="round,pad=0,rounding_size=0.08",
                                fc=GRAY_FILL, ec=INK, lw=1.4, zorder=3))
    for xx in np.linspace(8.35, 9.45, 9):
        ax.plot([xx, xx], [1.95, 3.05], color=MUTED, lw=0.7, zorder=4)
    ax.text(8.9, 2.5, "干冷器", ha="center", va="center", fontsize=11, zorder=5,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))
    heat(ax, (9.7, 2.5), (10.6, 2.5), RED)
    ax.text(10.15, 2.1, "排到\n室外空气", color=RED, fontsize=10.5, ha="center", va="top")
    ax.set_xlim(-0.3, 11.0)
    ax.set_ylim(-1.3, 5.6)
    save(fig, out("05-cdu.svg"))


if __name__ == "__main__":
    fig_heating()
    fig_ph_guide()
    fig_ts()
    fig_vortex()
    fig_phase()
    fig_deviation()
    fig_loop()
    fig_regenerator()
    fig_interstage()
    fig_cascade()
    fig_four()
    fig_shift()
    fig_real()
    fig_r134a()
    fig_twoph()
    fig_absorb()
    fig_effect()
    fig_co2()
    fig_air()
    fig_cdu()
