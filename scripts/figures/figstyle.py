"""讲义插图的统一样式。

各份讲义的绘图脚本都 import 这个模块，保证字体、线宽、配色一致。
版式按期刊插图的习惯：Arial + 黑体、色盲安全色板、细线、无装饰、分图号 (a)(b)。
save() 会检查文字有没有压到别的文字或线条，有就打印 COLLISION；
特意让线从底下穿过的背景元素设 gid="bg" 跳过检查。
在 macOS 上运行（需要 Arial 和 Hiragino Sans GB 字体）：

    python3 scripts/figures/automatic_control.py
    python3 scripts/figures/refrigeration.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import _mathtext, font_manager
from matplotlib.lines import Line2D
from matplotlib.path import Path
from matplotlib.text import Text
from matplotlib.transforms import Bbox
from matplotlib.colors import LinearSegmentedColormap, to_rgba
from matplotlib.patches import FancyArrowPatch

# 色盲安全色板（sci-skills 的 colourblind-safe）。颜色固定含义：
# 蓝 = 冷 / 主曲线，朱红 = 热 / 不稳定，绿、橙只给第三、四个量用。
INK = "#1a1a1a"      # 主线条、文字
GRID = "#e3e6e8"     # 网格、辅助线
MUTED = "#6b7177"    # 次要文字、参考线
BLUE = "#0072B2"
RED = "#D55E00"
GREEN = "#00805E"
ORANGE = "#C28500"
PURPLE = "#9B5B86"
BLUE_FILL = "#DCEBF5"
RED_FILL = "#FBE6DA"
ORANGE_FILL = "#FBEBC8"
GREEN_FILL = "#DCEFE8"
GRAY_FILL = "#F0F0F0"
W = 6.5              # 统一画布宽度（英寸），手机上缩到 360 px 时 11 号字仍有约 8.5 px

HEAT = LinearSegmentedColormap.from_list("heat", ["#0072B2", "#8FC1DE", "#F6F1EC", "#F0A878", "#D55E00"])

plt.rcParams.update({
    # 西文、数字用 Arial，汉字逐字回退到黑体
    "font.family": ["Arial", "Hiragino Sans GB", "Heiti SC", "Arial Unicode MS"],
    "mathtext.fontset": "custom",
    "mathtext.rm": "Arial",
    "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold",
    "mathtext.fallback": "stixsans",
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.titlelocation": "left",
    "axes.labelsize": 11.5,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "axes.linewidth": 1.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.unicode_minus": True,
    "text.color": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "xtick.labelsize": 10.5,
    "ytick.labelsize": 10.5,
    "xtick.major.width": 1.0,
    "ytick.major.width": 1.0,
    "xtick.minor.width": 0.7,
    "ytick.minor.width": 0.7,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "lines.linewidth": 1.7,
    "legend.frameon": False,
    "legend.fontsize": 10.5,
    "svg.fonttype": "path",
    "svg.hashsalt": "walkindadhh-notes",  # 固定 SVG 内部 id，重跑不产生无意义的 diff
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})


def _install_cjk_math():
    """公式和汉字写在同一个字符串里时，mathtext 只认公式字体；让汉字改用黑体。"""
    path = font_manager.findfont("Hiragino Sans GB")
    original = _mathtext.UnicodeFonts._get_glyph

    def _get_glyph(self, fontname, font_class, sym):
        if len(sym) == 1 and (ord(sym) >= 0x2E80 or sym in "℃①②③④⑤⑥"):
            return font_manager.get_font(path), ord(sym), False
        return original(self, fontname, font_class, sym)

    _mathtext.UnicodeFonts._get_glyph = _get_glyph


_install_cjk_math()


def _panel_letters(fig):
    """多个带标题的子图自动加粗体 (a)(b)(c)，并统一靠左。"""
    axes = [a for a in fig.axes if any(a.get_title(l) for l in ("left", "center", "right"))]
    if len(axes) < 2:
        return
    for k, a in enumerate(axes):
        t = next(a.get_title(l) for l in ("left", "center", "right") if a.get_title(l))
        size = a.title.get_fontsize()
        for l in ("center", "right"):
            a.set_title("", loc=l)
        a.set_title(rf"$\mathbf{{({chr(97 + k)})}}$ " + t, loc="left", fontsize=size)


def _collisions(fig):
    """硬性检查：文字压文字、线条或边框穿过文字。返回说明列表。"""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    texts, bad = [], []
    for ax in fig.axes:
        if not ax.get_visible():
            continue
        ticks = []
        if ax.axison:
            for axis in (ax.xaxis, ax.yaxis):
                lo, hi = sorted(axis.get_view_interval())
                for t in axis.get_major_ticks():
                    if lo <= t.get_loc() <= hi:
                        ticks += [t.label1] if t.label1.get_visible() else []
                ticks.append(axis.label)
        for t in list(ax.texts) + [ax.title, ax._left_title, ax._right_title] + ticks:
            if t.get_visible() and t.get_text().strip():
                bb = Text.get_window_extent(t, r)
                m = 0.12 * bb.height if "\n" not in t.get_text() else 3
                texts.append((ax, t, Bbox.from_extents(bb.x0 + 1, bb.y0 + m, bb.x1 - 1, bb.y1 - m)))
    for i, (_, t, b) in enumerate(texts):
        for _, u, c in texts[i + 1:]:
            if b.overlaps(c):
                bad.append(f"text/text  {t.get_text()!r} × {u.get_text()!r}")
    for ax in fig.axes:
        if not ax.get_visible():
            continue
        for art in list(ax.lines) + list(ax.patches):
            if art.get_gid() == "bg" or not art.get_visible() or art.get_linewidth() == 0:
                continue
            if hasattr(art, "get_edgecolor") and to_rgba(art.get_edgecolor())[3] == 0 \
                    and not isinstance(art, FancyArrowPatch):
                continue
            if isinstance(art, Line2D) and art.get_linestyle() in ("None", "", " "):
                continue
            path = art.get_transform().transform_path(art.get_path())
            polys = [Path(q) for q in path.to_polygons(closed_only=False) if len(q) > 1]
            for tax, t, b in texts:
                if t.get_bbox_patch() is not None:
                    continue
                if art.get_clip_on() and not isinstance(art, FancyArrowPatch):
                    b = Bbox.intersection(b, ax.bbox)
                    if b is None or b.width <= 0 or b.height <= 0:
                        continue
                if any(q.intersects_bbox(b, filled=False) for q in polys):
                    bad.append(f"line/text  {t.get_text()!r} × {type(art).__name__}")
    return bad


def save(fig, path):
    _panel_letters(fig)
    for c in _collisions(fig):
        print("  COLLISION", os.path.basename(path), c)
    fig.savefig(path, format="svg", metadata={"Date": None})
    review = os.environ.get("REVIEW_DIR")
    if review:  # 预览用 PNG，不进仓库
        os.makedirs(review, exist_ok=True)
        fig.savefig(os.path.join(review, os.path.basename(path)[:-4] + ".png"), dpi=150)
    plt.close(fig)
    print("wrote", path)


def arrow(ax, p0, p1, color=INK, lw=1.6, ms=12, style="-|>", **kw):
    """画一根带箭头的线段（数据坐标）。"""
    kw.setdefault("shrinkA", 0)
    kw.setdefault("shrinkB", 0)
    a = FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms,
                        color=color, lw=lw, **kw)
    ax.add_patch(a)
    return a


def mid_arrow(ax, x, y, i, color=INK, ms=13, lw=0):
    """在折线/曲线 (x, y) 的第 i 个点处画一个指向前进方向的箭头头部。"""
    a = FancyArrowPatch((x[i - 1], y[i - 1]), (x[i + 1], y[i + 1]),
                        arrowstyle="-|>", mutation_scale=ms, color=color,
                        lw=lw, shrinkA=0, shrinkB=0)
    ax.add_patch(a)
    return a


def clean_axes(ax):
    """去掉坐标轴（用于原理图）。"""
    ax.set_axis_off()
    ax.set_aspect("equal")
