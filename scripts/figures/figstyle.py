"""讲义插图的统一样式。

自控、制冷两份讲义的绘图脚本都 import 这个模块，保证字体、线宽、配色一致。
在 macOS 上运行（需要 Hiragino Sans GB 和 STIX 字体）：

    python3 scripts/figures/automatic_control.py
    python3 scripts/figures/refrigeration.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

INK = "#1f2328"      # 主线条、文字
GRID = "#d0d7de"     # 网格、辅助线
MUTED = "#6e7781"    # 次要文字、参考线
BLUE = "#0969da"     # 主曲线 / 冷侧
RED = "#cf222e"      # 强调 / 热侧
GREEN = "#1a7f37"    # 第三种
ORANGE = "#bc4c00"
PURPLE = "#8250df"
BLUE_FILL = "#ddf4ff"
RED_FILL = "#ffebe9"
GRAY_FILL = "#f6f8fa"

plt.rcParams.update({
    "font.family": ["Hiragino Sans GB", "Heiti SC", "Arial Unicode MS"],
    "mathtext.fontset": "stix",
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "axes.edgecolor": INK,
    "axes.labelcolor": INK,
    "axes.linewidth": 0.9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.unicode_minus": False,
    "xtick.color": INK,
    "ytick.color": INK,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "lines.linewidth": 1.8,
    "legend.frameon": False,
    "legend.fontsize": 10,
    "svg.fonttype": "path",
    "svg.hashsalt": "walkindadhh-notes",  # 固定 SVG 内部 id，重跑不产生无意义的 diff
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.12,
})


def save(fig, path):
    fig.savefig(path, format="svg", metadata={"Date": None})
    review = os.environ.get("REVIEW_DIR")
    if review:  # 预览用 PNG，不进仓库
        os.makedirs(review, exist_ok=True)
        fig.savefig(os.path.join(review, os.path.basename(path)[:-4] + ".png"), dpi=110)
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
