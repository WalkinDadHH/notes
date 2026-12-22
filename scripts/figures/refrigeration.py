"""制冷原理讲义插图。

输出到 docs/major/foundation/refrigeration/imgs/*.svg。
压焓图、温熵图的饱和线和状态点用 CoolProp 计算（pip install CoolProp），
原理图用本文件的元件拼：换热器是带翅片的蛇形管，两端直接接管路；
颜色固定为朱红 = 高压 / 放热，蓝 = 低压 / 吸热。
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import (BLUE, BLUE_FILL, GRAY_FILL, GREEN, GRID, HEAT, INK,  # noqa: E402
                      MUTED, ORANGE, ORANGE_FILL, RED, RED_FILL, W, arrow,
                      mid_arrow, plt, save)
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
    if ax.get_yscale() != "log":   # 先设对数轴，箭头才会落在线上
        ax.set_yscale("log")
    ax.fill(h, p, color=GRAY_FILL, lw=0, zorder=0)
    ax.plot(h, p, color=MUTED, lw=1.2, zorder=1)
    return h, p


def lbl(ax, x, y, t, dx=0, dy=0, **kw):
    kw.setdefault("fontsize", 11.5)
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    ax.text(x + dx, y + dy, t, **kw)


def dot(ax, x, y, c=INK):
    ax.plot(x, y, "o", ms=5.5, mfc="white", mec=c, mew=1.5, zorder=6)


def path(ax, xs, ys, color=INK, lw=2.1, arrow_at=0.5, ls="-", ms=14):
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_capstyle="round")
    if arrow_at is not None:
        xs, ys = np.asarray(xs, float), np.asarray(ys, float)
        if len(xs) == 2:
            xs = np.linspace(xs[0], xs[1], 21)
            ys = np.linspace(ys[0], ys[1], 21) if ax.get_yscale() != "log" else np.geomspace(ys[0], ys[1], 21)
        i = int(np.clip(round(arrow_at * (len(xs) - 1)), 1, len(xs) - 2))
        mid_arrow(ax, xs, ys, i, color=color, ms=ms)


# ============================================================ 原理图元件
FS = 11.5


def canvas(x0, x1, y0, y1):
    """画布：坐标单位与英寸成固定比例，横向正好占满统一宽度。"""
    fig = plt.figure(figsize=(W, W * (y1 - y0) / (x1 - x0)))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_axis_off()
    return fig, ax


def coil(x0, x1, y, amp, n=5, lead=0.25):
    """从 (x0, y) 到 (x1, y) 的蛇形管中心线，两端水平接管。"""
    a, b = x0 + lead, x1 - lead
    r = (b - a) / (2 * n) / 2
    xs, ys = [x0, a], [y, y]
    up = 1
    for k in range(2 * n + 1):
        x = a + 2 * r * k
        if k < 2 * n:
            th = np.linspace(np.pi, 0, 12)
            cy = y + up * (amp - r)
            xs += list(x + r + r * np.cos(th))
            ys += list(cy + up * r * np.sin(th))
        up = -up
    return np.array(xs + [b, x1]), np.array(ys + [y, y])


def hx(ax, x, y, w=3.4, h=1.1, color=INK, name=None, side="bottom", n=5, fc="white"):
    """带翅片的蛇形管换热器，左右两端在高度 y 处接管。"""
    ax.add_patch(Rectangle((x - w / 2 + 0.12, y - h / 2), w - 0.24, h, fc=fc, ec=INK, lw=1.2, zorder=3))
    for xx in np.linspace(x - w / 2 + 0.3, x + w / 2 - 0.3, int(w * 6)):
        ax.plot([xx, xx], [y - h / 2 + 0.07, y + h / 2 - 0.07], color="#C9CDD0", lw=0.8, zorder=3.2, gid="bg")
    xs, ys = coil(x - w / 2, x + w / 2, y, h * 0.36, n)
    ax.plot(xs, ys, color=color, lw=2.1, zorder=4, solid_joinstyle="round", solid_capstyle="butt")
    if name:
        d = h / 2 + 0.3
        ax.text(x, y - d if side == "bottom" else y + d, name, ha="center", va="center", fontsize=FS)


def vessel(ax, x, y, w, h, level=0.45, liq=BLUE_FILL, coil_color=None, stub=0.5):
    """卧式容器：下半液体、上半蒸气；可带一根穿过液体的盘管。返回盘管高度。"""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.18",
                                fc="white", ec="none", zorder=3))
    clip = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.18",
                          fc="none", ec=INK, lw=1.4, zorder=5)
    ax.add_patch(clip)
    xs = np.linspace(x - w / 2, x + w / 2, 80)
    top = y - h / 2 + h * level
    f = ax.fill_between(xs, y - h / 2, top + 0.03 * np.sin((xs - x) * 9), color=liq, lw=0, zorder=3.3)
    f.set_clip_path(clip)
    ln, = ax.plot(xs, top + 0.03 * np.sin((xs - x) * 9), color=MUTED, lw=0.8, zorder=3.4, gid="bg")
    ln.set_clip_path(clip)
    yc = y - h / 2 + h * level * 0.5
    if coil_color:
        a, b = x - w / 2 - stub, x + w / 2 + stub
        ci, cj = coil(x - w / 2, x + w / 2, yc, h * level * 0.36, 5, 0.35)
        ax.plot(np.r_[a, ci, b], np.r_[yc, cj, yc], color=coil_color, lw=2, zorder=4)
    return yc


def compressor(ax, x, y, r=0.45):
    """压缩机，向上排气：两条斜线朝排气端收拢。"""
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.5, zorder=4))
    for s in (-1, 1):
        ax.plot([x + s * r * 0.8, x + s * r * 0.42], [y - r * 0.6, y + r * 0.9], color=INK, lw=1.3, zorder=5)


def pump(ax, x, y, r=0.3, d=(0, 1)):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.5, zorder=4))
    u = np.array(d, float)
    n = np.array([-u[1], u[0]])
    c = np.array([x, y])
    ax.add_patch(Polygon([c + r * u, c - r * 0.45 * u + r * 0.85 * n, c - r * 0.45 * u - r * 0.85 * n],
                         closed=True, fc=INK, ec=INK, lw=0.5, zorder=5))


def valve(ax, x, y, s=0.25):
    for k in (1, -1):
        ax.add_patch(Polygon([[x - s * 0.85, y + k * s], [x + s * 0.85, y + k * s], [x, y]],
                             closed=True, fc="white", ec=INK, lw=1.5, zorder=5))


def pipe(ax, pts, color=INK, arrows=(), lw=2.1, ms=13, z=2):
    pts = np.asarray(pts, float)
    ax.plot(pts[:, 0], pts[:, 1], color=color, lw=lw, zorder=z, solid_joinstyle="round")
    for seg, frac in arrows:
        p0, p1 = pts[seg], pts[seg + 1]
        u = (p1 - p0) / np.linalg.norm(p1 - p0)
        m = p0 + (p1 - p0) * frac
        ax.add_patch(FancyArrowPatch(m - u * 0.01, m + u * 0.12, arrowstyle="-|>", mutation_scale=ms, color=color,
                                     lw=0, shrinkA=0, shrinkB=0, zorder=z + 3))


def heat(ax, p0, p1, color):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="simple,head_length=0.6,head_width=1.0,tail_width=0.42",
                                 mutation_scale=17, fc=color, ec="none", shrinkA=0, shrinkB=0, zorder=6))


def tag(ax, x, y, t, color=INK):
    ax.add_patch(Circle((x, y), 0.24, fc="white", ec=color, lw=1.3, zorder=7))
    ax.text(x, y - 0.01, t, ha="center", va="center", fontsize=11, color=color, zorder=8,
            bbox=dict(fc="none", ec="none", pad=0))


def note(ax, x, y, t, color=INK, ha="center", va="center", fs=FS, **kw):
    ax.text(x, y, t, ha=ha, va=va, fontsize=fs, color=color, linespacing=1.3, **kw)


# ============================================================ 原理图
def fig_vortex():
    fig, ax = canvas(-1.75, 9.9, -2.3, 1.75)
    L, R = 0.0, 8.0
    ax.add_patch(Rectangle((L, -0.62), R - L, 1.24, fc=RED_FILL, ec="none"))
    ax.add_patch(Rectangle((L + 0.3, -0.2), R - 1.5, 0.4, fc=BLUE_FILL, ec="none"))
    for y in (-0.62, 0.62):   # 管壁剖面
        ax.add_patch(Rectangle((L, y - (0.12 if y < 0 else 0)), R - L, 0.12, fc=INK, ec=INK, lw=0.5, zorder=4))
    ax.add_patch(Rectangle((0.5, -0.76), 0.5, 0.16, fc=RED_FILL, ec="none", zorder=5))
    for x in (0.5, 1.0):
        ax.plot([x, x], [-1.45, -0.62], color=INK, lw=2.4, zorder=5)
    for y in (-0.42, 0.42):   # 冷端孔板
        ax.add_patch(Rectangle((L - 0.06, y - 0.24), 0.14, 0.48, fc=INK, ec="none", zorder=5))
    ax.add_patch(Polygon([[R + 0.1, -0.42], [R + 0.1, 0.42], [R - 0.75, 0]], closed=True, fc="white", ec=INK, lw=1.4, zorder=5))
    # 外层旋流：前半圈深、后半圈浅
    t = np.linspace(0, 7 * 2 * np.pi, 1400)
    x = 0.75 + t / t[-1] * 6.3
    y = -0.45 * np.cos(t)
    front = np.sin(t) > 0
    for m, lw, al in ((~front, 1.3, 0.35), (front, 2.2, 1.0)):
        ax.plot(np.where(m, x, np.nan), np.where(m, y, np.nan), color=RED, lw=lw, alpha=al, zorder=3 if lw > 2 else 1)
    arrow(ax, (R - 1.05, 0), (L + 0.35, 0), color=BLUE, ms=15, lw=2.6, zorder=6)
    arrow(ax, (L - 0.15, 0), (L - 1.5, 0), color=BLUE, ms=16, lw=2.8)
    arrow(ax, (0.75, -1.95), (0.75, -0.8), color=INK, ms=15, lw=2.4, zorder=6)
    for s in (1, -1):
        arrow(ax, (R + 0.12, s * 0.52), (R + 1.3, s * 0.92), color=RED, ms=15, lw=2.4)
    note(ax, -0.95, 0.42, "冷气流", BLUE)
    note(ax, 9.15, 0.0, "热气流", RED)
    note(ax, 7.2, -1.15, "调节阀")
    ax.plot([7.55, 7.8], [-0.95, -0.2], color=MUTED, lw=0.9, zorder=6)
    note(ax, 0.05, 1.15, "冷端孔板")
    note(ax, 3.9, 1.15, "外层：贴壁旋向热端", RED)
    note(ax, 4.0, -1.15, "内层：沿管心折回冷端", BLUE)
    note(ax, 1.2, -1.85, "压缩空气切向射入", ha="left")
    save(fig, out("01-vortex.svg"))


def fig_loop():
    fig, ax = canvas(-2.1, 8.9, -1.9, 6.0)
    ax.add_patch(Rectangle((-0.75, 2.0), 7.6, 2.75, fc=RED_FILL, ec="none", alpha=0.55, zorder=0))
    ax.add_patch(Rectangle((-0.75, -0.75), 7.6, 2.75, fc=BLUE_FILL, ec="none", alpha=0.6, zorder=0))
    hx(ax, 3, 4, color=RED, name="冷凝器")
    hx(ax, 3, 0, color=BLUE, name="蒸发器", side="top")
    pipe(ax, [(4.7, 0), (6, 0), (6, 1.55)], BLUE, [(0, 0.5), (1, 0.62)])
    pipe(ax, [(6, 2.45), (6, 4), (4.7, 4)], RED, [(0, 0.25), (1, 0.5)])
    pipe(ax, [(1.3, 4), (0, 4), (0, 2.25)], RED, [(0, 0.5), (1, 0.72)])
    pipe(ax, [(0, 1.75), (0, 0), (1.3, 0)], BLUE, [(0, 0.3), (1, 0.6)])
    compressor(ax, 6, 2)
    valve(ax, 0, 2)
    for x, y, t, c in ((6, 0.75, "1", BLUE), (6, 3.25, "2", RED), (0, 3.25, "4", RED), (0, 0.75, "5", BLUE)):
        tag(ax, x, y, t, c)
    note(ax, 3, 2.42, "高压侧 $p_k$", RED)
    note(ax, 3, 1.58, "低压侧 $p_0$", BLUE)
    note(ax, 7.05, 2.75, "压缩机", ha="left")
    note(ax, -0.95, 2.0, "节流阀", ha="right")
    heat(ax, (3, 4.62), (3, 5.7), RED)
    note(ax, 3.4, 5.3, "放热 $Q_k$ 给环境", RED, ha="left")
    heat(ax, (3, -1.7), (3, -0.62), BLUE)
    note(ax, 3.4, -1.3, "从冷库吸热 $Q_0$", BLUE, ha="left")
    heat(ax, (7.7, 2), (6.55, 2), INK)
    note(ax, 7.85, 2, "功 $W$", ha="left")
    save(fig, out("03-loop.svg"))


def fig_regenerator():
    fig, ax = canvas(-1.9, 9.6, -1.85, 5.9)
    hx(ax, 3.0, 4.8, 3.2, color=RED, name="冷凝器", side="top")
    hx(ax, 3.0, -0.6, 3.2, color=BLUE, name="蒸发器")
    # 回热器：两根管隔壁逆流
    ax.add_patch(Rectangle((4.75, 0.9), 1.9, 2.0, fc="white", ec=INK, lw=1.4, zorder=1))
    ax.add_patch(Rectangle((4.75, 0.9), 0.95, 2.0, fc=RED_FILL, ec="none", zorder=1.1))
    ax.add_patch(Rectangle((5.7, 0.9), 0.95, 2.0, fc=BLUE_FILL, ec="none", zorder=1.1))
    ax.plot([5.7, 5.7], [0.9, 2.9], color=INK, lw=1.4, zorder=3)
    for y in (1.35, 1.9, 2.45):
        arrow(ax, (5.3, y), (6.1, y), color=ORANGE, lw=2, ms=12, zorder=6)
    pipe(ax, [(7.8, 3.85), (7.8, 4.8), (4.6, 4.8)], RED, [(1, 0.5)])
    pipe(ax, [(1.4, 4.8), (0, 4.8), (0, 3.4), (5.1, 3.4), (5.1, 0.4), (0, 0.4), (0, 0.1)], RED,
         [(2, 0.6), (4, 0.3)], z=4)
    pipe(ax, [(0, -0.35), (0, -0.6), (1.4, -0.6)], BLUE, [(1, 0.5)])
    pipe(ax, [(4.6, -0.6), (6.3, -0.6), (6.3, 2.95), (7.8, 2.95)], BLUE, [(1, 0.2)], z=4)
    compressor(ax, 7.8, 3.4)
    valve(ax, 0, -0.12)
    for x, y, t, c in ((0, 4.1, "3", RED), (1.6, 0.4, "4", RED), (0.75, -0.6, "5", BLUE), (5.4, -0.6, "0", BLUE),
                       (7.0, 2.95, "1", BLUE), (6.6, 4.8, "2", RED)):
        tag(ax, x, y, t, c)
    note(ax, 8.4, 3.4, "压缩机", ha="left")
    note(ax, -0.4, -0.12, "节流阀", ha="right")
    note(ax, 6.85, 1.9, "回热器", ha="left")
    note(ax, 2.7, 3.02, "高压液体 3→4：放热，过冷", RED)
    note(ax, 6.55, 0.25, "低压蒸气 0→1：\n吸热，过热", BLUE, ha="left")
    save(fig, out("03-regenerator.svg"))


def fig_interstage():
    fig, ax = canvas(-1.6, 9.6, -1.95, 7.1)
    hx(ax, 3.0, 6.0, color=RED, name="冷凝器", side="top")
    hx(ax, 3.0, -1.0, color=BLUE, name="蒸发器")
    vessel(ax, 3.0, 2.7, 3.0, 1.9, level=0.42)
    note(ax, 3.0, 3.18, "中间冷却器", zorder=6)
    note(ax, 3.0, 2.2, "中间压力 $p_m$", zorder=6)
    # 高压级 g→e→d→a（朱红），低压级 f→j→c→b（蓝）
    pipe(ax, [(3.0, 3.65), (3.0, 4.1), (7.0, 4.1), (7.0, 4.2)], RED, [(1, 0.35)])
    pipe(ax, [(7.0, 5.0), (7.0, 6.0), (4.7, 6.0)], RED, [(1, 0.6)])
    pipe(ax, [(1.3, 6.0), (0, 6.0), (0, 4.65)], RED, [(0, 0.5)])
    pipe(ax, [(0, 4.15), (0, 3.2), (1.5, 3.2)], RED, [(1, 0.75)])
    pipe(ax, [(3.0, 1.75), (3.0, 1.2), (0, 1.2), (0, 0.85)], BLUE, [(1, 0.35)])
    pipe(ax, [(0, 0.35), (0, -1.0), (1.3, -1.0)], BLUE, [(1, 0.6)])
    pipe(ax, [(4.7, -1.0), (7.0, -1.0), (7.0, 0.3)], BLUE, [(1, 0.6)])
    pipe(ax, [(7.0, 1.1), (7.0, 2.2), (4.5, 2.2)], BLUE, [(1, 0.7)])
    compressor(ax, 7.0, 4.6)
    compressor(ax, 7.0, 0.7)
    valve(ax, 0, 4.4)
    valve(ax, 0, 0.6)
    for x, y, t, c in ((5.6, 4.1, "g", RED), (7.0, 5.55, "e", RED), (0, 5.4, "d", RED), (0.45, 3.2, "a", RED),
                       (1.2, 1.2, "f", BLUE), (0, -0.4, "j", BLUE), (5.8, -1.0, "c", BLUE), (6.3, 2.2, "b", BLUE)):
        tag(ax, x, y, t, c)
    note(ax, 7.65, 4.6, "高压级\n流量 $\\dot m_H$", RED, ha="left")
    note(ax, 7.65, 0.7, "低压级\n流量 $\\dot m_L$", BLUE, ha="left")
    note(ax, -0.4, 4.4, "阀 1", ha="right")
    note(ax, -0.4, 0.6, "阀 2", ha="right")
    save(fig, out("03-interstage.svg"))


def fig_cascade():
    fig, ax = canvas(-2.4, 9.0, -2.0, 8.1)
    ax.add_patch(Rectangle((-0.6, 3.0), 7.6, 3.85, fc=ORANGE_FILL, ec="none", alpha=0.45, zorder=0))
    ax.add_patch(Rectangle((-0.6, -0.8), 7.6, 3.8, fc=BLUE_FILL, ec="none", alpha=0.6, zorder=0))
    H, L = ORANGE, BLUE
    hx(ax, 3.0, 6.0, color=H, name="冷凝器")
    hx(ax, 3.0, 0.0, color=L, name="蒸发器", side="top")
    # 冷凝蒸发器：上下两组盘管隔着一块壁
    ax.add_patch(Rectangle((1.42, 2.0), 3.16, 2.0, fc="white", ec=INK, lw=1.4, zorder=3))
    ax.plot([1.42, 4.58], [3.0, 3.0], color=INK, lw=2, zorder=5)
    for y, c in ((3.5, H), (2.5, L)):
        ax.plot(*coil(1.3, 4.7, y, 0.33, 5), color=c, lw=2.1, zorder=4)
    pipe(ax, [(4.7, 3.5), (6.2, 3.5), (6.2, 4.2)], H, [(0, 0.5)])
    pipe(ax, [(6.2, 5.0), (6.2, 6.0), (4.7, 6.0)], H, [(1, 0.5)])
    pipe(ax, [(1.3, 6.0), (0, 6.0), (0, 5.0)], H, [(0, 0.5)])
    pipe(ax, [(0, 4.5), (0, 3.5), (1.3, 3.5)], H, [(1, 0.5)])
    pipe(ax, [(4.7, 0), (6.2, 0), (6.2, 1.0)], L, [(0, 0.5)])
    pipe(ax, [(6.2, 1.8), (6.2, 2.5), (4.7, 2.5)], L, [(1, 0.5)])
    pipe(ax, [(1.3, 2.5), (0, 2.5), (0, 1.5)], L, [(0, 0.5)])
    pipe(ax, [(0, 1.0), (0, 0), (1.3, 0)], L, [(1, 0.5)])
    compressor(ax, 6.2, 4.6)
    compressor(ax, 6.2, 1.4)
    valve(ax, 0, 4.75)
    valve(ax, 0, 1.25)
    note(ax, 3.0, 4.32, "冷凝蒸发器")
    note(ax, 7.2, 4.6, "高温级\n压缩机", ha="left")
    note(ax, 7.2, 1.4, "低温级\n压缩机", ha="left")
    note(ax, -0.8, 4.75, "高温级\nR134a", H, ha="right")
    note(ax, -0.8, 1.25, "低温级\nR744", L, ha="right")
    heat(ax, (3.0, 6.62), (3.0, 7.75), RED)
    note(ax, 3.4, 7.35, "向环境放热", RED, ha="left")
    heat(ax, (3.0, -1.8), (3.0, -0.62), BLUE)
    note(ax, 3.4, -1.4, "从冷库吸热", BLUE, ha="left")
    for x in (2.3, 3.7):
        arrow(ax, (x, 2.72), (x, 3.3), color=RED, lw=2, ms=11, zorder=6)
    save(fig, out("03-cascade.svg"))


# ============================================================ 吸收式与热泵、液冷
def fig_absorb():
    fig, ax = canvas(-1.75, 10.6, -2.1, 7.6)
    ax.add_patch(Rectangle((-1.7, 2.75), 12.2, 3.35, fc=RED_FILL, ec="none", alpha=0.45, zorder=0))
    ax.add_patch(Rectangle((-1.7, -0.95), 12.2, 3.7, fc=BLUE_FILL, ec="none", alpha=0.55, zorder=0))
    yg = vessel(ax, 2.0, 5.0, 3.0, 1.5, level=0.55, liq=ORANGE_FILL, coil_color=RED)
    ya = vessel(ax, 2.0, 0.0, 3.0, 1.5, level=0.55, liq=ORANGE_FILL, coil_color=BLUE)
    note(ax, 2.0, 6.42, "发生器")
    note(ax, 2.0, -1.3, "吸收器")
    note(ax, -0.95, yg, "热源\n$Q_g$", RED)
    note(ax, -0.95, ya, "冷却水\n$Q_a$", BLUE)
    hx(ax, 7.4, 5.35, 3.0, color=RED, name="冷凝器", side="bottom")
    hx(ax, 7.4, 0.35, 3.0, color=BLUE, name="蒸发器", side="bottom")
    # 溶液热交换器：两根管隔壁换热
    ax.add_patch(Rectangle((0.75, 2.2), 2.5, 1.1, fc="white", ec=INK, lw=1.4, zorder=3))
    ax.plot([2.0, 2.0], [2.2, 3.3], color=INK, lw=1.4, zorder=4)
    arrow(ax, (2.45, 2.75), (1.55, 2.75), color=RED, lw=2, ms=11, zorder=6)
    pipe(ax, [(1.3, -0.35), (1.3, 0.9), (1.3, 1.2)], ORANGE, z=2)
    pipe(ax, [(1.3, 1.7), (1.3, 4.3)], ORANGE, [(0, 0.8)], z=4)
    pipe(ax, [(2.7, 4.3), (2.7, 1.7)], INK, [(0, 0.2)], z=4)
    pipe(ax, [(2.7, 1.2), (2.7, 0.75)], INK, z=4)
    pump(ax, 1.3, 1.45)
    valve(ax, 2.7, 1.45)
    note(ax, 0.75, 1.45, "溶液泵", ha="right")
    note(ax, 3.1, 1.45, "溶液阀", ha="left")
    note(ax, 1.05, 3.8, "稀溶液", ORANGE, ha="right")
    note(ax, 2.95, 3.8, "浓溶液", ha="left")
    note(ax, 3.45, 2.75, "溶液热\n交换器", ha="left")
    pipe(ax, [(3.5, 5.35), (5.9, 5.35)], RED, [(0, 0.5)])
    note(ax, 4.7, 5.68, "水蒸气", RED)
    pipe(ax, [(8.9, 5.35), (9.6, 5.35), (9.6, 3.0)], RED, [(1, 0.55)])
    pipe(ax, [(9.6, 2.5), (9.6, 0.35), (8.9, 0.35)], BLUE, [(0, 0.55)])
    valve(ax, 9.6, 2.75)
    note(ax, 9.2, 3.0, "节流阀", ha="right")
    pipe(ax, [(5.9, 0.35), (3.5, 0.35)], BLUE, [(0, 0.5)])
    note(ax, 4.7, 0.68, "水蒸气", BLUE)
    note(ax, 6.6, 3.15, "高压", RED)
    note(ax, 6.6, 2.35, "低压", BLUE)
    heat(ax, (7.4, 5.97), (7.4, 7.05), RED)
    note(ax, 7.8, 6.6, "冷却水带走 $Q_k$", RED, ha="left", fs=11)
    heat(ax, (7.4, -1.9), (7.4, -0.85), BLUE)
    note(ax, 7.8, -1.45, "冷冻水放热 $Q_0$", BLUE, ha="left", fs=11)
    save(fig, out("04-absorb.svg"))


def fig_effect():
    """两级吸收（分段升压）与双效吸收（热量再用一次）。"""
    fig = plt.figure(figsize=(W, 8.6))
    a = fig.add_axes([0, 0.49, 1, 0.48])
    b = fig.add_axes([0, 0.0, 1, 0.455])
    for ax, y0, y1 in ((a, -0.9, 7.2), (b, -1.25, 6.42)):
        ax.set_axis_off()
        ax.set_xlim(-0.5, 10.5)
        ax.set_ylim(y0, y1)
    a.set_title("两级吸收：两次外热，分两段升压", fontsize=12.5)
    b.set_title("双效吸收：一次外热，用两遍", fontsize=12.5)
    for y, t, c in ((0, "蒸发\n压力", BLUE_FILL), (2.65, "中间\n压力", GRAY_FILL), (5.3, "冷凝\n压力", RED_FILL)):
        a.add_patch(Rectangle((-0.5, y - 0.8), 11, 1.6, fc=c, ec="none", alpha=0.6, zorder=0))
        note(a, 0.0, y, t, MUTED, fs=11)
    kw = dict(w=2.2, h=1.2, level=0.5, liq=ORANGE_FILL, stub=0.0)
    for x, y, c, n, tx, ha in ((3.6, 0, BLUE, "低压\n吸收器", 2.3, "right"), (3.6, 2.65, RED, "低压\n发生器", 2.3, "right"),
                               (7.4, 2.65, BLUE, "高压\n吸收器", 8.7, "left"), (7.4, 5.3, RED, "高压\n发生器", 8.7, "left")):
        vessel(a, x, y, coil_color=c, **kw)
        note(a, tx, y, n, ha=ha)
    for x, y in ((3.6, 0.6), (7.4, 3.25)):
        pipe(a, [(x, y), (x, y + 1.45)], ORANGE, [(0, 0.86)])
        pump(a, x, y + 0.62, r=0.27)
        note(a, x + 0.45, y + 0.72, "泵送溶液", ORANGE, ha="left", fs=11)
    pipe(a, [(4.7, 2.9), (6.3, 2.9)], RED, [(0, 0.5)])
    note(a, 5.5, 3.2, "蒸气", RED, fs=11)
    pipe(a, [(6.3, 5.55), (4.6, 5.55)], RED, [(0, 0.6)])
    note(a, 4.45, 5.55, "去冷凝器", RED, ha="right", fs=11)
    pipe(a, [(6.4, 0.2), (4.7, 0.2)], BLUE, [(0, 0.6)])
    note(a, 6.55, 0.2, "蒸发器来的蒸气", BLUE, ha="left", fs=11)
    heat(a, (3.6, 4.45), (3.6, 3.35), RED)
    note(a, 3.25, 4.0, "外部热源", RED, ha="right", fs=11)
    heat(a, (7.4, 7.1), (7.4, 6.0), RED)
    note(a, 7.75, 6.65, "外部热源", RED, ha="left", fs=11)
    # 双效
    vessel(b, 3.6, 4.1, coil_color=RED, **{**kw, "w": 2.8, "h": 1.4})
    y2 = vessel(b, 3.6, 1.0, coil_color=RED, **{**kw, "w": 2.8, "h": 1.4})
    note(b, 5.25, 4.1, "高温发生器", ha="left")
    note(b, 3.6, 2.02, "低温发生器")
    heat(b, (3.6, 5.95), (3.6, 4.8), RED)
    note(b, 3.95, 5.5, "外部热源", RED, ha="left", fs=11)
    pipe(b, [(2.2, 4.4), (1.2, 4.4), (1.2, y2), (2.2, y2)], RED, [(1, 0.5)])
    note(b, 1.45, 2.95, "第一股蒸气：在低温发生器的管里凝结，放出热量", RED, ha="left", fs=11)
    hx(b, 8.0, 1.3, 2.6, 1.1, color=BLUE, name="冷凝器", side="top", n=4)
    pipe(b, [(5.0, 1.3), (6.7, 1.3)], ORANGE, [(0, 0.55)])
    note(b, 5.85, 1.62, "第二股蒸气", ORANGE, fs=11)
    pipe(b, [(5.0, y2), (5.35, y2), (5.35, -0.5), (10.2, -0.5)], BLUE, [(2, 0.35)])
    pipe(b, [(9.3, 1.3), (9.75, 1.3), (9.75, -0.5)], BLUE, [(1, 0.6)])
    b.plot(9.75, -0.5, "o", ms=6, color=BLUE, zorder=6)
    arrow(b, (9.8, -0.5), (10.4, -0.5), color=BLUE, lw=2.1, ms=14)
    note(b, 7.9, -0.9, "两股冷剂水都去蒸发器制冷", BLUE, fs=11)
    save(fig, out("04-effect.svg"))


def _gradient(ax, x0, x1, y, h, c0, c1, z=4):
    ax.imshow(np.linspace(c0, c1, 200)[None, :], extent=(x0, x1, y - h / 2, y + h / 2), cmap=HEAT, vmin=0, vmax=1,
              aspect="auto", zorder=z)


def fig_heatpump():
    fig, ax = canvas(-2.0, 9.3, -1.55, 6.3)
    # 气体冷却器：上面水，下面 CO2，逆流；颜色表示温度
    x0, x1 = 1.0, 6.0
    _gradient(ax, x0, x1, 4.85, 0.7, 0.05, 0.92)
    _gradient(ax, x0, x1, 4.05, 0.7, 0.2, 1.0)
    for y in (4.85, 4.05):
        ax.add_patch(Rectangle((x0, y - 0.35), x1 - x0, 0.7, fc="none", ec=INK, lw=1.4, zorder=5))
    arrow(ax, (2.4, 4.85), (4.6, 4.85), color=INK, lw=1.8, ms=13, zorder=6)
    arrow(ax, (4.6, 4.05), (2.4, 4.05), color=INK, lw=1.8, ms=13, zorder=6)
    note(ax, 3.5, 5.6, "气体冷却器（逆流）")
    arrow(ax, (-0.6, 4.85), (x0 - 0.05, 4.85), color=BLUE, lw=2.1, ms=14)
    note(ax, -0.75, 4.85, "冷水", BLUE, ha="right")
    arrow(ax, (x1 + 0.05, 4.85), (7.6, 4.85), color=RED, lw=2.1, ms=14)
    note(ax, 7.75, 4.85, "热水", RED, ha="left")
    ax.set_xlim(-2.0, 9.3)
    ax.set_ylim(-1.55, 6.3)
    hx(ax, 3.5, 0, 3.4, color=BLUE, name="蒸发器", side="top")
    pipe(ax, [(5.2, 0), (7.0, 0), (7.0, 1.6)], BLUE, [(0, 0.3)])
    pipe(ax, [(7.0, 2.4), (7.0, 4.05), (6.0, 4.05)], RED)
    pipe(ax, [(1.0, 4.05), (0, 4.05), (0, 2.25)], ORANGE)
    pipe(ax, [(0, 1.75), (0, 0), (1.8, 0)], BLUE, [(1, 0.7)])
    compressor(ax, 7.0, 2.0)
    valve(ax, 0, 2.0)
    for x, y, t, c in ((7, 0.8, "1", BLUE), (7, 3.25, "2", RED), (0, 3.25, "3", ORANGE), (0, 0.8, "4", BLUE)):
        tag(ax, x, y, t, c)
    note(ax, 7.6, 2.0, "压缩机", ha="left")
    note(ax, -0.4, 2.0, "节流阀", ha="right")
    note(ax, 3.5, 2.75, "CO$_2$ 高压侧：不凝结，一路降温", RED)
    note(ax, 3.5, 1.6, "低压侧：蒸发吸热", BLUE)
    heat(ax, (3.5, -1.45), (3.5, -0.6), BLUE)
    note(ax, 3.9, -1.15, "从环境空气吸热", BLUE, ha="left")
    save(fig, out("05-heatpump.svg"))


def fig_cdu():
    fig, ax = canvas(-0.6, 12.2, -1.5, 5.95)
    for y in (3.35, 2.1, 0.85):   # 冷板 + 芯片
        _gradient(ax, 0.0, 1.9, y + 0.1, 0.46, 0.15, 0.85)
        ax.add_patch(Rectangle((0, y - 0.13), 1.9, 0.46, fc="none", ec=INK, lw=1.3, zorder=5))
        ax.add_patch(Rectangle((0.35, y - 0.48), 1.2, 0.35, fc=INK, ec=INK, zorder=5))
        note(ax, 0.95, y - 0.315, "芯片", "white", fs=9.5, zorder=6)
        pipe(ax, [(-0.45, y + 0.1), (0, y + 0.1)], BLUE)
        pipe(ax, [(1.9, y + 0.1), (3.0, y + 0.1)], RED)
    ax.add_patch(FancyBboxPatch((3.65, -1.0), 3.75, 6.35, boxstyle="round,pad=0,rounding_size=0.15",
                                fc=GRAY_FILL, ec=MUTED, lw=1.2, ls="--", zorder=0))
    note(ax, 5.5, 5.65, "液冷分配单元 CDU")
    note(ax, 0.95, 4.15, "冷板 ×3，并联")
    pipe(ax, [(3.0, 0.95), (3.0, 4.6), (5.75, 4.6), (5.75, 3.7)], RED, [(0, 0.85)])
    pipe(ax, [(5.75, 0.9), (5.75, -0.4), (-0.45, -0.4), (-0.45, 3.45)], BLUE, [(1, 0.2), (2, 0.18)])
    # 板式换热器
    ax.add_patch(Rectangle((5.4, 0.9), 0.7, 2.8, fc="white", ec=INK, lw=1.4, zorder=3))
    for k, yy in enumerate(np.linspace(1.08, 3.52, 9)):
        ax.plot([5.45, 5.75, 6.05], [yy - 0.08, yy + 0.08, yy - 0.08], color=MUTED, lw=1, zorder=4)
    note(ax, 5.25, 2.3, "板式\n换热器", ha="right")
    pump(ax, 4.45, 4.6, d=(1, 0))
    note(ax, 4.45, 4.02, "二次泵", fs=11)
    note(ax, 3.45, 4.95, "回液 45 ℃", RED, ha="right")
    note(ax, 3.45, -0.8, "供液 35 ℃", BLUE, ha="right")
    pipe(ax, [(6.1, 3.4), (10.0, 3.4), (10.0, 2.95)], RED, [(0, 0.55)])
    pipe(ax, [(10.0, 1.65), (10.0, 1.2), (6.1, 1.2)], BLUE, [(1, 0.25)])
    pump(ax, 6.75, 1.2, d=(-1, 0))
    note(ax, 6.72, 1.75, "一次泵", fs=11)
    note(ax, 8.6, 3.75, "回水 40 ℃", RED)
    note(ax, 8.6, 0.85, "供水 30 ℃", BLUE)
    # 干冷器：翅片盘管 + 风机
    ax.add_patch(Rectangle((9.2, 1.65), 1.6, 1.3, fc="white", ec=INK, lw=1.4, zorder=3))
    for xx in np.linspace(9.32, 10.68, 12):
        ax.plot([xx, xx], [1.72, 2.88], color="#C9CDD0", lw=0.9, zorder=3.2, gid="bg")
    yy = np.linspace(2.95, 1.65, 200)
    ax.plot(10 + 0.55 * np.sin((yy - 1.65) / 1.3 * 6 * np.pi), yy, color=INK, lw=1.8, zorder=4)
    heat(ax, (10.95, 2.3), (12.05, 2.3), RED)
    note(ax, 11.5, 2.85, "散到室外", RED, fs=11)
    note(ax, 8.95, 2.3, "干冷器", ha="right")
    ax.set_xlim(-0.6, 12.2)
    ax.set_ylim(-1.5, 5.95)
    save(fig, out("05-cdu.svg"))


# ============================================================ 热力图
def log_p(ax, ticks):
    ax.set_yscale("log")
    ax.set_yticks(ticks, labels=[f"{t:g}" for t in ticks])
    ax.yaxis.set_minor_formatter(plt.NullFormatter())
    ax.yaxis.set_minor_locator(plt.NullLocator())


def span(ax, x0, x1, y, color, text=None, dy=0.86, lw=5, fs=11, ha="center", tx=None):
    """水平标尺：横轴是焓，长度就是焓差。"""
    ax.plot([x0, x1], [y, y], color=color, lw=lw, solid_capstyle="butt", zorder=4)
    if text:
        ax.text((x0 + x1) / 2 if tx is None else tx, y * dy, text, color=color, fontsize=fs, ha=ha, va="top")


def fig_heating():
    """1 kg 水在 1 atm 下加热：温度–焓，上排是活塞缸里的样子。"""
    p0 = 101325
    h20 = P("H", "T", 20 + K0, "P", p0, "Water") / 1e3
    hf = P("H", "P", p0, "Q", 0, "Water") / 1e3
    hg = P("H", "P", p0, "Q", 1, "Water") / 1e3
    hs = np.linspace(hg, hg + 240, 40)
    Ts = [P("T", "P", p0, "H", x * 1e3, "Water") - K0 for x in hs[1:]]
    fig, (px, ax) = plt.subplots(2, 1, figsize=(W, 5.6), sharex=True, height_ratios=[1, 2.3], gridspec_kw=dict(hspace=0.04))
    ax.plot([h20, hf], [20, 100], color=BLUE, lw=2.4)
    ax.plot([hf, hg], [100, 100], color=ORANGE, lw=2.4)
    ax.plot(hs, [100] + Ts, color=RED, lw=2.4)
    dot(ax, hf, 100)
    dot(ax, hg, 100)
    # 活塞缸：液体份额、活塞高度（示意，气体体积没有按比例）
    px.set_axis_off()
    px.set_ylim(-0.42, 1.18)
    w = 330
    for x, xt, liq, top, name, c in ((60, h20, 0.2, 0.2, "过冷液", BLUE), (580, hf, 0.2, 0.22, "饱和液", INK),
                                     ((hf + hg) / 2, None, 0.11, 0.55, "湿蒸气", ORANGE),
                                     (2520, hg, 0.0, 0.8, "饱和蒸气", INK), (3040, hg + 240, 0.0, 0.98, "过热蒸气", RED)):
        px.add_patch(Rectangle((x - w / 2, 0), w, top, fc="#F7F7F7", ec="none"))
        px.add_patch(Rectangle((x - w / 2, 0), w, liq, fc="#9CC7E3", ec="none"))
        px.plot([x - w / 2, x - w / 2, x + w / 2, x + w / 2], [1.12, 0, 0, 1.12], color=INK, lw=1.4)
        px.add_patch(Rectangle((x - w / 2, top), w, 0.08, fc=MUTED, ec=INK, lw=0.8, zorder=4))
        if liq < top - 0.1:
            r = np.random.default_rng(int(x))
            n = 9 if liq else 14
            px.scatter(x + (r.random(n) - 0.5) * w * 0.8, liq + 0.05 + r.random(n) * (top - liq - 0.1), s=5, color="#5A9BC4", zorder=3)
        px.text(x, -0.1, name, ha="center", va="top", fontsize=11.5, color=c)
    ax.text(330, 45, "液体升温", color=BLUE, fontsize=11.5)
    ax.text((hf + hg) / 2, 107, "温度停在 100 ℃，液体逐渐变成蒸气", color=ORANGE, fontsize=11.5, ha="center", va="bottom")
    ax.text(hg + 20, 165, "蒸气升温", color=RED, fontsize=11.5, ha="right", va="center")
    for x, t in ((hf, "干度 0"), (hg, "干度 1")):
        ax.plot([x, x], [10, 97], color=MUTED, lw=0.9, ls=":", zorder=0)
        ax.text(x + (50 if x == hf else -50), 82, t, fontsize=11.5, ha="left" if x == hf else "right", va="center")
    arrow(ax, (hf, 45), (hg, 45), color=INK, lw=1.3, style="<|-|>", gid="bg")
    ax.text((hf + hg) / 2, 50, f"汽化潜热 {hg - hf:.0f} kJ/kg", fontsize=11.5, ha="center", va="bottom")
    ax.texts[0].set_position((hf - 215, 125))
    ax.texts[0].set_ha("center")
    ax.set_xlim(-130, 3230)
    ax.set_ylim(10, 220)
    ax.set_xticks([0, 500, 1000, 1500, 2000, 2500, 3000])
    ax.set_xlabel("比焓 $h$ / (kJ/kg)")
    ax.set_ylabel("温度 $t$ / ℃")
    save(fig, out("00-heating.svg"))


def cycle_ph(ax, fl, s1, s2, s4, p0, pk, lw=2.1, ghost=False):
    hh, pp = isentrope_ph(fl, s1.s, p0, pk)
    if ghost:
        ax.plot(list(hh) + [s4.h, s4.h, s1.h], list(pp) + [pk, p0, p0], color=MUTED, ls="--", lw=1.3, zorder=2)
        return
    path(ax, hh, pp, color=INK, lw=lw)
    path(ax, [s2.h, s4.h], [pk, pk], color=RED, lw=lw)
    path(ax, [s4.h, s4.h], [pk, p0], color=INK, lw=lw)
    path(ax, [s4.h, s1.h], [p0, p0], color=BLUE, lw=lw)


def points(ax, items, d=9):
    for h_, p_, t, dx, k in items:
        dot(ax, h_, p_)
        ax.text(h_ + dx * d, p_ * k, t, fontsize=12, ha="center", va="center")


def fig_ph_guide():
    """压焓图三个区 + 饱和循环四个过程（R134a，0/40 ℃）。"""
    fl = "R134a"
    s1, s4 = State(fl, T=0, Q=1), State(fl, T=40, Q=0)
    s2 = State(fl, P=s4.p, S=s1.s)
    fig, ax = plt.subplots(figsize=(W, 4.6))
    ph_axes(ax)
    draw_dome_ph(ax, fl, -35)
    cycle_ph(ax, fl, s1, s2, s4, s1.p, s4.p, lw=2.5)
    points(ax, [(s1.h, s1.p, "1", 1.1, 0.96), (s2.h, s4.p, "2", 1.1, 1), (s4.h, s4.p, "4", -1.1, 1.07), (s4.h, s1.p, "5", -1.1, 1)])
    ax.text(335, s4.p * 1.1, "冷凝：放热", color=RED, fontsize=11.5, ha="center", va="bottom")
    ax.text(328, s1.p * 0.9, "蒸发：吸热制冷", color=BLUE, fontsize=11.5, ha="center", va="top")
    ax.text(s4.h + 7, 0.56, "节流：焓不变", fontsize=11.5, ha="left", va="center")
    ax.text(438, 0.56, "压缩：耗功", fontsize=11.5, ha="left", va="center")
    ax.text(182, 1.5, "过冷液", color=MUTED, fontsize=12, ha="center")
    ax.text(365, 2.1, "气液混合区", color=MUTED, fontsize=12, ha="center")
    ax.text(465, 1.5, "过热蒸气", color=MUTED, fontsize=12, ha="center")
    ax.set_xlim(150, 500)
    ax.set_ylim(0.1, 5.2)
    save(fig, out("00-ph.svg"))


def fig_ts():
    fig, axes = plt.subplots(1, 2, figsize=(W, 3.7), sharey=True, gridspec_kw=dict(wspace=0.1))
    s1, s2 = 1.0, 3.0
    for ax, k, ti in zip(axes, (0.0, 0.5), ("逆卡诺：热源恒温", "洛伦茨：热源变温")):
        q = lambda T0, s: T0 + k * (s - s1) / (s2 - s1)   # 换热线
        xs = np.array([s1, s2])
        ax.fill_between(xs, -0.62, q(0, xs), color=BLUE_FILL, lw=0)
        ax.fill_between(xs, q(0, xs), q(1, xs), color=ORANGE_FILL, lw=0)
        ex = np.array([s1 - 0.3, s2 + 0.3])
        ax.plot(ex, q(1.14, ex), color=RED, lw=1.4, ls="--")
        ax.plot(ex, q(-0.14, ex), color=BLUE, lw=1.4, ls="--")
        path(ax, xs, q(0, xs), color=BLUE)
        path(ax, [s2, s2], [q(0, s2), q(1, s2)], color=INK)
        path(ax, xs[::-1], q(1, xs[::-1]), color=RED)
        path(ax, [s1, s1], [1, 0], color=INK)
        for x, y, t, dx, dy in ((s2, q(0, s2), "1", 0.17, 0.09), (s2, q(1, s2), "2", 0.17, -0.09),
                                (s1, 1, "3", -0.17, -0.09), (s1, 0, "4", -0.17, 0.09)):
            dot(ax, x, y)
            lbl(ax, x, y, t, dx, dy)
        ax.text(2.0, 0.5 + k / 2, "净输入功 $w$", ha="center", va="center", fontsize=11.5)
        ax.text(2.0, -0.42 + k * 0.1, "吸热 $q_L$", ha="center", va="center", color=BLUE, fontsize=11.5)
        ax.text(1.95, 1.3 + k / 2 + 0.16 * (k > 0), "高温热源 $T_H$" if k == 0 else "被加热的流体", color=RED, ha="center", fontsize=11.5)
        ax.text(3.35, -0.2 if k == 0 else 0.3, "$T_L$" if k == 0 else "被冷却\n的流体", color=BLUE, ha="left", va="center", fontsize=11.5)
        ax.set_title(ti, fontsize=12)
        ax.set(xticks=[], yticks=[], xlabel="比熵 $s$", xlim=(0.45, 4.15), ylim=(-0.62, 2.0))
    axes[0].set_ylabel("温度 $T$")
    save(fig, out("01-ts.svg"))


def fig_phase():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(W, 3.9), gridspec_kw=dict(wspace=0.3))
    pA, pB = 300.0, 100.0
    x = np.linspace(0, 1, 200)
    pb = x * pA + (1 - x) * pB
    yv = x * pA / pb
    a1.fill_between(x, pb, 340, color=BLUE_FILL, lw=0)
    a1.fill_between(yv, pb, 70, color=RED_FILL, lw=0)
    a1.plot(x, pb, color=BLUE)
    a1.plot(yv, pb, color=ORANGE)
    a1.plot([0.4, 2 / 3], [180, 180], color=INK, lw=1.3, ls="--")
    for xx in (0.4, 2 / 3):
        a1.plot([xx, xx], [70, 180], color=MUTED, lw=0.9, ls=":", zorder=1)
        dot(a1, xx, 180)
    a1.set(xlim=(0, 1), ylim=(70, 330), xlabel="组分 A 的摩尔分数")
    a1.set_xticks([0, 0.4, 2 / 3, 1], labels=["0", "$x$=0.40", "$y$=0.67", "1"])
    a1.set_yticks([100, 180, 300], labels=["$p_B^*$=100", "180", "$p_A^*$=300"])
    a1.set_title("定温：压力 / kPa", fontsize=12)
    a1.text(0.12, 270, "液相", fontsize=12)
    a1.text(0.76, 90, "气相", fontsize=12)
    a1.text(0.3, 215, "泡点线", color=BLUE, fontsize=11.5, ha="center")
    a1.text(0.72, 152, "露点线", color=ORANGE, fontsize=11.5, ha="left")
    # 定压：用克劳修斯-克拉珀龙给两种组分的蒸气压
    TbA, TbB, dh = 300.0, 340.0, 30e3
    T = np.linspace(TbA, TbB, 300)
    psA, psB = (np.exp(-dh / 8.314 * (1 / T - 1 / t)) for t in (TbA, TbB))
    xb = (1 - psB) / (psA - psB)
    yd = xb * psA
    a2.fill_between(yd, T - K0, 75, color=RED_FILL, lw=0)
    a2.fill_between(xb, T - K0, 20, color=BLUE_FILL, lw=0)
    a2.plot(xb, T - K0, color=BLUE)
    a2.plot(yd, T - K0, color=ORANGE)
    i = np.argmin(abs(T - 318.0))
    a2.plot([xb[i], yd[i]], [T[i] - K0] * 2, color=INK, lw=1.3, ls="--")
    for v in (xb[i], yd[i]):
        a2.plot([v, v], [22, T[i] - K0], color=MUTED, lw=0.9, ls=":", zorder=1)
        dot(a2, v, T[i] - K0)
    a2.set(xlim=(0, 1), ylim=(22, 72), xlabel="组分 A 的摩尔分数", yticks=[])
    a2.set_xticks([0, xb[i], yd[i], 1], labels=["0", "$x$", "$y$", "1"])
    a2.set_title("定压：温度", fontsize=12)
    a2.text(0.1, 29, "液相", fontsize=12)
    a2.text(0.76, 64, "气相", fontsize=12)
    a2.text(0.45, 62.5, "露点线", color=ORANGE, fontsize=11.5, ha="left")
    a2.text(0.06, 40, "泡点线", color=BLUE, fontsize=11.5, ha="left")
    save(fig, out("02-phase.svg"))


def fig_deviation():
    fig, axes = plt.subplots(1, 2, figsize=(W, 3.6), sharey=True, gridspec_kw=dict(wspace=0.1))
    p1, p2 = 150.0, 100.0
    x = np.linspace(0, 1, 400)
    for ax, A, title in zip(axes, (1.3, -1.3), ("强正偏差：压力有最高点", "强负偏差：压力有最低点")):
        g1, g2 = np.exp(A * (1 - x) ** 2), np.exp(A * x ** 2)
        pb = x * g1 * p1 + (1 - x) * g2 * p2
        y = x * g1 * p1 / pb
        ax.plot(x, x * p1 + (1 - x) * p2, color=MUTED, lw=1.2, ls="--")
        ax.plot(x, pb, color=BLUE)
        ax.plot(y, pb, color=ORANGE)
        k = np.argmax(pb) if A > 0 else np.argmin(pb)
        ax.plot([x[k]] * 2, [35, pb[k]], color=MUTED, lw=0.9, ls=":")
        ax.plot(x[k], pb[k], "o", color=RED, ms=7, zorder=6)
        up = A > 0
        ax.text(x[k], pb[k] + (12 if up else -11), "共沸点 $x=y$", fontsize=11.5, color=RED, ha="center", va="bottom" if up else "top",
                bbox=dict(fc="white", ec="none", pad=1))
        ax.text(0.19 if up else 0.73, 176 if up else 86, "泡点线", color=BLUE, fontsize=11.5, ha="center", va="center") if up else \
            ax.text(0.52, 107, "泡点线", color=BLUE, fontsize=11.5, ha="center", va="center")
        ax.text(0.53 if up else 0.87, 141 if up else 76, "露点线", color=ORANGE, fontsize=11.5, ha="center", va="center")
        ax.text(0.8 if up else 0.42, 122 if up else 137, "理想溶液", color=MUTED, fontsize=11.5, ha="center", va="center")
        ax.set_title(title, fontsize=12)
        ax.set(xlabel="组分 1 的摩尔分数", xlim=(0, 1), yticks=[], ylim=(35, 230))
        ax.set_xticks([0, 0.5, 1], labels=["0", "0.5", "1"])
    axes[0].set_ylabel("压力 $p$（定温）")
    save(fig, out("02-deviation.svg"))


FL = "R134a"


def fig_four():
    fig, axes = plt.subplots(2, 2, figsize=(W, 5.9), sharex=True, sharey=True, gridspec_kw=dict(wspace=0.08, hspace=0.2))
    p0, pk = State(FL, T=-10, Q=1).p, State(FL, T=40, Q=0).p
    s0, s3 = State(FL, P=p0, Q=1), State(FL, P=pk, Q=0)
    sh, sc = State(FL, P=p0, T=10), State(FL, P=pk, T=28)
    s4r = State(FL, P=pk, H=s3.h - (sh.h - s0.h))
    for k, (ax, ti, a, b) in enumerate(zip(axes.flat, ("饱和循环", "吸气过热", "液体过冷", "回热：过热 = 过冷"),
                                           (s0, sh, s0, sh), (s3, s3, sc, s4r))):
        draw_dome_ph(ax, FL, -40)
        ph_axes(ax, ti, xlabel=k > 1)
        if k % 2:
            ax.set_ylabel("")
        s2 = State(FL, P=pk, S=a.s)
        cycle_ph(ax, FL, a, s2, b, p0, pk, lw=1.9)
        pts = [(a.h, p0, "1", 1.2, 1), (s2.h, pk, "2", 1.2, 1), (b.h, pk, "4", -1.2, 1), (b.h, p0, "5", -1.2, 1)]
        if a is sh:
            ax.plot([s0.h, sh.h], [p0, p0], color=ORANGE, lw=5, solid_capstyle="butt", zorder=4)
            ax.text(s0.h + 3, p0 * 0.66, "过热", color=ORANGE, ha="left", va="top", fontsize=11)
            pts.append((s0.h, p0, "0", -1.15, 0.76))
        if b is not s3:
            ax.plot([b.h, s3.h], [pk, pk], color=ORANGE, lw=5, solid_capstyle="butt", zorder=4)
            ax.text(b.h - 4, pk * 1.65, "过冷", color=ORANGE, ha="center", va="bottom", fontsize=11)
            pts.append((s3.h, pk, "3", 0.95, 0.78))
        points(ax, pts, d=11)
        ax.title.set_fontsize(12)
        ax.set_xlim(155, 480)
        ax.set_ylim(0.085, 5.2)
    save(fig, out("03-four.svg"))


def fig_shift():
    fig, axes = plt.subplots(1, 2, figsize=(W, 4.0), sharey=True, gridspec_kw=dict(wspace=0.08))
    for ax, old, new, ti in zip(axes, ((-10, 35), (-5, 40)), ((-10, 50), (-25, 40)), ("冷凝温度升高", "蒸发温度降低")):
        draw_dome_ph(ax, FL, -45)
        ph_axes(ax, ti)
        ax.title.set_fontsize(12)
        for (t0, tk), g, y in ((old, True, 0.062), (new, False, 0.044)):
            s1, s4 = State(FL, T=t0, Q=1), State(FL, T=tk, Q=0)
            s2 = State(FL, P=s4.p, S=s1.s)
            cycle_ph(ax, FL, s1, s2, s4, s1.p, s4.p, ghost=g)
            c = "#A9AEB3" if g else BLUE
            span(ax, s4.h, s1.h, y, c, lw=6)
            span(ax, s1.h, s2.h, y, "#5E6367" if g else RED, lw=6)
        ax.text(438, 0.062, "原循环", fontsize=11, va="center", ha="left", color=MUTED)
        ax.text(438, 0.044, "改变后", fontsize=11, va="center", ha="left")
        ax.text(320, 0.0375, "冷量 $q_0$", fontsize=11, va="top", ha="center", color=BLUE)
        ax.text(395, 0.0375, "功 $w_0$", fontsize=11, va="top", ha="left", color=RED)
        ax.set_xlim(145, 520)
        ax.set_ylim(0.026, 5.2)
    axes[1].set_ylabel("")
    save(fig, out("03-shift.svg"))


def fig_r134a():
    """3.4 节三组 R134a 工况，同一刻度；底部标尺的长度就是 q0 和 w0。"""
    fl = "R134a"

    def states(t0, tk):
        s1, s4 = State(fl, T=t0, Q=1), State(fl, T=tk, Q=0)
        return s1, State(fl, P=s4.p, S=s1.s), s4
    base = states(0, 40)
    for name, t0, tk, title in (("base", 0, 40, "基准：0 ℃ 蒸发，40 ℃ 冷凝"), ("hot", 0, 50, "冷凝升到 50 ℃，蒸发仍 0 ℃"),
                                ("cold", -10, 40, "蒸发降到 −10 ℃，冷凝仍 40 ℃")):
        fig, ax = plt.subplots(figsize=(W, 4.4))
        draw_dome_ph(ax, fl, -40)
        s1, s2, s4 = states(t0, tk)
        if name != "base":
            cycle_ph(ax, fl, *base, base[0].p, base[2].p, ghost=True)
        cycle_ph(ax, fl, s1, s2, s4, s1.p, s4.p)
        points(ax, [(s1.h, s1.p, "1", 1, 0.95), (s2.h, s4.p, "2", 1, 1), (s4.h, s4.p, "4", -1, 1.06), (s4.h, s1.p, "5", -1, 0.9)], d=7)
        q0, w0 = s1.h - s4.h, s2.h - s1.h
        for x in (s4.h, s1.h, s2.h):
            ax.plot([x, x], [0.118, s1.p if x != s2.h else s4.p], color=MUTED, lw=0.8, ls=":", zorder=1)
        span(ax, s4.h, s1.h, 0.118, BLUE, f"$q_0$ = {q0:.1f} kJ/kg", dy=0.9, lw=7)
        span(ax, s1.h, s2.h, 0.118, RED, f"$w_0$ = {w0:.1f} kJ/kg", dy=0.9, lw=7, ha="left", tx=s1.h - 4)
        ax.text(s4.h + 12, s4.p * 1.06, f"{s4.p:.3f} MPa（{tk} ℃）", color=RED, fontsize=11, va="bottom",
                bbox=dict(fc="none", ec="none"))
        ax.text(s4.h + 12, s1.p * 1.06, f"{s1.p:.3f} MPa（{t0} ℃）".replace("-", "−"), color=BLUE, fontsize=11, va="bottom",
                bbox=dict(fc=GRAY_FILL, ec="none", pad=1))
        if name != "base":
            ax.text(195, 2.05, "虚线：基准循环", color=MUTED, fontsize=11, va="center")
        ax.set_title(title, fontsize=12)
        log_p(ax, [0.2, 0.3, 0.5, 1, 2])
        ax.set(xlim=(190, 470), ylim=(0.085, 2.6), xlabel="比焓 $h$ / (kJ/kg)", ylabel="压力 $p$ / MPa")
        save(fig, out(f"03-r134a-{name}.svg"))


def r22_cycle(ax, t0, tk, t1, t4, h2, ylim, bars=True):
    fl = "R22"
    p0, pk = State(fl, T=t0, Q=1).p, State(fl, T=tk, Q=0).p
    st = {"0": State(fl, P=p0, Q=1), "1": State(fl, P=p0, T=t1), "3": State(fl, P=pk, Q=0), "4": State(fl, P=pk, T=t4)}
    st["2s"] = State(fl, P=pk, S=st["1"].s)
    st["2"] = State(fl, P=pk, H=h2)
    sv = State(fl, P=pk, Q=1)
    h = {k: v.h for k, v in st.items()}
    draw_dome_ph(ax, fl, -40)
    hh, pp = isentrope_ph(fl, st["1"].s, p0, pk)
    ax.plot(hh, pp, color=MUTED, lw=1.4, ls="--")
    path(ax, [h["1"], h["2"]], [p0, pk], color=INK, arrow_at=0.6)
    path(ax, [h["2"], h["4"]], [pk, pk], color=RED)
    path(ax, [h["4"], h["4"]], [pk, p0], color=INK)
    path(ax, [h["4"], h["1"]], [p0, p0], color=BLUE)
    points(ax, [(h["0"], p0, "0", -0.8, 0.92), (h["1"], p0, "1", 1, 0.93), (h["2s"], pk, "2s", -0.9, 1.075), (h["2"], pk, "2", 0.9, 1.06),
                (h["3"], pk, "3", 0.8, 0.93), (h["4"], pk, "4", -0.8, 1.06), (h["4"], p0, "5", -0.9, 0.96)], d=8)
    if bars:   # 上：冷凝器里的三段；下：蒸发与吸气过热
        yt, yb = pk * 1.42, p0 * 0.76
        for a, b, c, t in ((h["2"], sv.h, ORANGE, "降温"), (sv.h, h["3"], RED, "凝结"), (h["3"], h["4"], BLUE, "过冷")):
            ax.plot([a - 0.8, b + 0.8], [yt, yt], color=c, lw=7, solid_capstyle="butt")
            ax.text((a + b) / 2, yt * 1.06, t, ha="center", va="bottom", color=c, fontsize=11)
        for a, b, c, t in ((h["4"], h["0"], BLUE, "蒸发"), (h["0"], h["1"], ORANGE, "过热")):
            ax.plot([a + 0.8, b - 0.8], [yb, yb], color=c, lw=7, solid_capstyle="butt")
            ax.text((a + b) / 2, yb * 0.94, t, ha="center", va="top", color=c, fontsize=11)
    ax.text(318, p0 * 1.04, f"{p0:.3f} MPa，{t0} ℃", color=BLUE, fontsize=11, va="bottom", ha="center")
    ax.text(334, pk * 0.955, f"{pk:.3f} MPa，{tk} ℃", color=RED, fontsize=11, va="top", ha="center")
    ax.set(xlim=(190, 485), ylim=ylim, xlabel="比焓 $h$ / (kJ/kg)", ylabel="压力 $p$ / MPa")


def fig_r22():
    """25–26 第 9 题 15 K 工况、10-22 课堂 20 K 工况，以及练习底图；三张同一刻度。"""
    for name, a in (("03-real", (12, 50, 27, 45, 452.527)), ("03-r22-15", (12, 50, 27, 45, 452.527)), ("03-r22-20", (7, 55, 27, 50, 464.141))):
        fig, ax = plt.subplots(figsize=(W, 4.7))
        r22_cycle(ax, *a, ylim=(0.385, 3.75))
        log_p(ax, [0.5, 0.7, 1, 1.5, 2, 3])
        if name == "03-real":
            ax.text(463, 1.02, "虚线：等熵\n实线：实际", fontsize=11, ha="center", va="center", linespacing=1.3)
        save(fig, out(name + ".svg"))
    fig, ax = plt.subplots(figsize=(W, 4.7))
    h, p, _, _ = dome("R22", -40)
    ax.plot(h, p, color=INK, lw=1.4)
    log_p(ax, [0.5, 0.6, 0.7, 0.8, 1, 1.5, 2, 2.5, 3, 4, 5])
    for v in np.r_[np.arange(0.45, 1.0, 0.05), np.arange(1.0, 3.0, 0.1), np.arange(3.0, 5.5, 0.5)]:
        ax.axhline(v, color=GRID, lw=0.5, zorder=0)
    for v in range(190, 481, 10):
        ax.axvline(v, color=GRID if v % 50 else "#C3C9CD", lw=0.5 if v % 50 else 0.9, zorder=0)
    ax.set(xlim=(190, 480), ylim=(0.44, 5.6), xlabel="比焓 $h$ / (kJ/kg)", ylabel="压力 $p$ / MPa")
    save(fig, out("03-r22-grid.svg"))


def fig_twoph():
    """复叠：R744 低温级与 R134a 高温级画在同一条温度轴上。"""
    fig, axes = plt.subplots(1, 2, figsize=(W, 4.3), sharey=True, gridspec_kw=dict(wspace=0.08))
    for ax, fl, t0, tk, title, tmin in ((axes[0], "CO2", -50, -10, "低温级 R744", -55), (axes[1], "R134a", -15, 40, "高温级 R134a", -58)):
        _, _, s, T = dome(fl, tmin)
        ax.fill(s, T, color=GRAY_FILL, lw=0, zorder=0)
        ax.plot(s, T, color=MUTED, lw=1.2)
        ax.axhspan(-15, -10, color=GREEN, alpha=0.22, lw=0, zorder=0.5)
        p0, pk = State(fl, T=t0, Q=1).p, State(fl, T=tk, Q=0).p
        s1, s4 = State(fl, P=p0, Q=1), State(fl, P=pk, Q=0)
        s2, s5 = State(fl, P=pk, S=s1.s), State(fl, P=p0, H=s4.h)
        path(ax, [s1.s, s1.s], [s1.T, s2.T], color=INK)
        path(ax, *isobar_Ts(fl, pk, s2.h, s4.h), color=RED, arrow_at=0.45)
        ax.plot([s4.s, s5.s], [s4.T, s5.T], color=INK, lw=1.7, ls="--")
        path(ax, [s5.s, s1.s], [s5.T, s1.T], color=BLUE)
        w = np.ptp(ax.get_xlim())
        for st, t, dx, dy in ((s1, "1", 0.045, 0), (s2, "2", 0.045, 2), (s4, "4", -0.02, 5), (s5, "5", -0.045, -1)):
            dot(ax, st.s, st.T)
            ax.text(st.s + dx * w, st.T + dy, t, ha="center", va="center", fontsize=12)
        ax.set_title(title, fontsize=12)
        ax.set_xlabel("比熵 $s$ / (kJ/(kg·K))")
    axes[0].text(1.42, -44, "蒸发 −50 ℃", color=BLUE, ha="center", va="center", fontsize=11)
    axes[0].text(1.42, -4, "冷凝 −10 ℃", color=RED, ha="center", va="center", fontsize=11)
    axes[1].text(1.45, -21, "蒸发 −15 ℃", color=BLUE, ha="center", va="center", fontsize=11)
    axes[1].text(1.45, 46, "冷凝 40 ℃", color=RED, ha="center", va="center", fontsize=11)
    axes[1].text(1.47, 12, "绿带：5 ℃\n传热温差", color=GREEN, ha="center", va="center", fontsize=11)
    axes[0].set_ylabel("温度 $t$ / ℃")
    axes[0].set_ylim(-60, 70)
    save(fig, out("03-twots.svg"))


def fig_co2():
    fl = "CO2"
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(W, 4.0), gridspec_kw=dict(wspace=0.34))
    h, p, s, T = dome(fl, -40)
    for ax, x, y in ((a1, h, p), (a2, s, T)):
        ax.fill(x, y, color=GRAY_FILL, lw=0, zorder=0)
        ax.plot(x, y, color=MUTED, lw=1.2)
    p0, ph = State(fl, T=0, Q=1).p, 10.0
    s1 = State(fl, P=p0, T=5)
    s2, s3 = State(fl, P=ph, S=s1.s), State(fl, P=ph, T=35)
    s4 = State(fl, P=p0, H=s3.h)
    cycle_ph(a1, fl, s1, s2, s3, p0, ph)
    pc, tc = CP.PropsSI("Pcrit", fl) / 1e6, CP.PropsSI("Tcrit", fl) - K0
    a1.axhline(pc, color=MUTED, lw=0.9, ls=":", zorder=1)
    a2.axhline(tc, color=MUTED, lw=0.9, ls=":", zorder=1)
    points(a1, [(s1.h, p0, "1", 1, 1), (s2.h, ph, "2", 1, 1), (s3.h, ph, "3", -1, 1), (s4.h, p0, "4", -1, 1)], d=21)
    a1.text((s2.h + s3.h) / 2, ph * 1.08, "放热：不凝结", color=RED, ha="center", va="bottom", fontsize=11)
    a1.text((s1.h + s4.h) / 2, p0 * 0.93, "蒸发吸热", color=BLUE, ha="center", va="top", fontsize=11)
    a1.text(500, pc * 0.95, "临界\n压力", color=MUTED, ha="center", va="top", fontsize=11)
    log_p(a1, [2, 3, 5, 7.4, 10])
    a1.set(xlim=(150, 535), ylim=(1.6, 13.5), xlabel="比焓 $h$ / (kJ/kg)", ylabel="压力 $p$ / MPa")
    a1.set_title("压焓图", fontsize=12)
    path(a2, [s1.s, s2.s], [s1.T, s2.T], color=INK)
    path(a2, *isobar_Ts(fl, ph, s2.h, s3.h), color=RED, arrow_at=0.4)
    a2.plot([s3.s, s4.s], [s3.T, s4.T], color=INK, lw=1.7, ls="--")
    path(a2, *isobar_Ts(fl, p0, s4.h, s1.h), color=BLUE)
    a2.plot([s3.s, s2.s], [s3.T - 15, s2.T - 18], color=GREEN, lw=1.7, ls="-.", zorder=3)
    for st, t, dx, dy in ((s1, "1", 0.07, 0), (s2, "2", 0.07, 0), (s3, "3", -0.05, 5), (s4, "4", -0.07, 0)):
        dot(a2, st.s, st.T)
        a2.text(st.s + dx, st.T + dy, t, ha="center", va="center", fontsize=12)
    a2.text(1.5, 72, "CO$_2$ 降温", color=RED, ha="center", va="center", fontsize=11)
    a2.text(1.7, 37.5, "水升温", color=GREEN, ha="center", va="center", fontsize=11)
    a2.text(2.12, tc - 2, "临界\n温度", color=MUTED, ha="center", va="top", fontsize=11)
    a2.set(xlim=(0.9, 2.25), ylim=(-15, 105), xlabel="比熵 $s$ / (kJ/(kg·K))", ylabel="温度 $t$ / ℃")
    a2.set_title("温熵图", fontsize=12)
    save(fig, out("05-co2.svg"))


def psat_w(t):
    """水的饱和蒸气压，kPa（马格努斯式，0–50 ℃ 足够准）。"""
    return 0.61094 * np.exp(17.625 * t / (t + 243.04))


def fig_air():
    pa = 101.325
    sat = lambda t: 622 * psat_w(t) / (pa - psat_w(t))
    h_of = lambda t, d: 1.006 * t + d / 1000 * (2501 + 1.86 * t)
    d_of = lambda hv, t: (hv - 1.006 * t) / (2501 + 1.86 * t) * 1000
    t = np.linspace(5, 45, 400)
    fig, ax = plt.subplots(figsize=(W, 4.8))
    ax.fill_between(t, sat(t), 30, where=sat(t) < 30, color=GRAY_FILL, lw=0, zorder=0)
    ax.plot(t, sat(t), color=INK, lw=2)
    for phi in (0.2, 0.4, 0.6):
        d = 622 * phi * psat_w(t) / (pa - phi * psat_w(t))
        ax.plot(t, d, color="#D3D7DA", lw=1, gid="bg", zorder=1)
        j = np.argmin(abs(d - 24)) if d[-1] > 24 else -1
        ax.text(t[j] + (0.3 if j == -1 else 0.0), d[j], f"{phi:.0%}", fontsize=10.5, color=MUTED, va="center", ha="left" if j == -1 else "center",
                bbox=dict(fc="white", ec="none", pad=0.8))
    for hv in (40, 50, 60, 70, 80, 90):
        d = d_of(hv, t)
        m = (d > 0) & (d <= sat(t))
        ax.plot(t[m], d[m], color="#B9BFC4", lw=0.8, ls="--", gid="bg", zorder=1)
    tA, dA = 38.0, 10.0

    def cool(t0, d0):
        hv = h_of(t0, d0)
        tt = np.linspace(t0, 5, 4000)
        i = np.argmax(d_of(hv, tt) >= sat(tt))
        t1 = t0 - 0.85 * (t0 - tt[i])
        return tt[i], d_of(hv, tt[i]), t1, d_of(hv, t1)
    twb, dwb, tB, dB = cool(tA, dA)
    tC, dC = tA, 5.0
    twd, dwd, tD, dD = cool(tC, dC)
    for a, b, c in ((tB, twb, BLUE), (tD, twd, GREEN)):
        d0, d1 = (dB, dwb) if c == BLUE else (dD, dwd)
        ax.plot([a, b], [d0, d1], color=c, lw=1.4, ls=":")
        ax.plot(b, d1, "o", ms=5, color=c, zorder=6)
    path(ax, [tA, tB], [dA, dB], color=BLUE, lw=2.5)
    path(ax, [tA, tC], [dA, dC], color=ORANGE, lw=2.5)
    path(ax, [tC, tD], [dC, dD], color=GREEN, lw=2.5)
    for x, y, l, dx, dy in ((tA, dA, "A", 0.9, 0.9), (tB, dB, "B", 0.5, 1.3), (tC, dC, "C", 0.9, -0.8), (tD, dD, "D", -0.2, -1.4)):
        dot(ax, x, y)
        ax.text(x + dx, y + dy, l, fontsize=12.5, ha="center", va="center")
    halo = dict(fc="white", ec="none", pad=1.2)
    ax.text(36.2, 15.8, f"直接蒸发：最低到湿球 {twb:.0f} ℃", color=BLUE, fontsize=11.5, ha="center", bbox=halo)
    ax.text(38.8, 7.3, "先除湿", color=ORANGE, fontsize=11.5, ha="left", va="center", bbox=halo)
    ax.text(23.5, 3.6, f"再蒸发：最低到 {twd:.0f} ℃", color=GREEN, fontsize=11.5, ha="center", bbox=halo)
    ax.text(13.4, 21, "饱和线（相对湿度 100%）", fontsize=11.5, ha="center", bbox=dict(fc=GRAY_FILL, ec="none", pad=1))
    ax.annotate("", (24.6, sat(24.6)), (20.6, 21.3), arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.9))
    ax.set(xlim=(5, 46), ylim=(0, 28), xlabel="干球温度 $t$ / ℃", ylabel="含湿量 $d$ / (g/kg 干空气)")
    save(fig, out("05-air.svg"))


if __name__ == "__main__":
    for f in (fig_heating, fig_ph_guide, fig_ts, fig_vortex, fig_phase, fig_deviation, fig_loop, fig_regenerator,
              fig_interstage, fig_cascade, fig_four, fig_shift, fig_r134a, fig_r22, fig_twoph, fig_absorb, fig_effect,
              fig_heatpump, fig_co2, fig_air, fig_cdu):
        f()
