"""传热学讲义配套动画（Manim Community 0.22）。

渲染示例：
    manim -r 1920,1080 --fps 30 ht_videos.py BiNumber
场景：BiNumber, CriticalInsulation, Prandtl, Kirchhoff, FinSide, CounterFlow
"""
from manim import *
import numpy as np
from scipy.optimize import brentq

FONT = "Noto Sans CJK SC"
config.background_color = "#15171c"

HOT = "#FF7A59"
COLD = "#5DC8F5"
GOLD = "#F5C451"
MINT = "#7BD389"
SOFT = "#B8BEC8"
DIM = "#5B606B"


def cn(s, size=30, color=WHITE, weight=NORMAL):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight)


def tex(s, size=40, color=WHITE):
    return MathTex(s, font_size=size, color=color)


def row(*parts, size=28, color=WHITE, buff=0.12):
    """中文与公式混排：以 $ 开头的片段按公式排。"""
    ms = []
    for p in parts:
        if p.startswith("$"):
            ms.append(tex(p.strip("$"), size * 1.3, color))
        else:
            ms.append(cn(p, size, color))
    return VGroup(*ms).arrange(RIGHT, buff=buff)


def zigzag(p0, p1, n=6, amp=0.16, color=WHITE):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0
    L = np.linalg.norm(d)
    u = d / L
    v = np.array([-u[1], u[0], 0])
    lead = 0.15 * L
    pts = [p0, p0 + u * lead]
    seg = (L - 2 * lead) / (2 * n)
    for k in range(2 * n):
        pts.append(p0 + u * (lead + seg * (k + 0.5)) + v * amp * (1 if k % 2 == 0 else -1))
    pts += [p1 - u * lead, p1]
    m = VMobject(color=color, stroke_width=4)
    m.set_points_as_corners(pts)
    return m


class HTScene(Scene):
    def setup(self):
        self.cap = None
        self.wm = cn("传热学讲义 · WalkinDadHH", 18, DIM).to_corner(UR, buff=0.25)
        self.add(self.wm)

    def say(self, s, wait=None):
        new = cn(s, 28, SOFT)
        if new.width > 13:
            new.scale_to_fit_width(13)
        new.to_edge(DOWN, buff=0.35)
        anims = [FadeIn(new, shift=0.15 * UP)]
        if self.cap is not None:
            anims.append(FadeOut(self.cap, shift=0.15 * UP))
        self.play(*anims, run_time=0.5)
        self.cap = new
        self.wait(wait if wait is not None else max(1.8, len(s) / 6.5))

    def uncap(self):
        if self.cap is not None:
            self.play(FadeOut(self.cap), run_time=0.3)
            self.cap = None

    def clear_all(self, run_time=0.8):
        ms = [m for m in self.mobjects if m is not self.wm]
        if ms:
            self.play(*[FadeOut(m) for m in ms], run_time=run_time)
        for m in ms:
            m.clear_updaters()
            self.remove(m)
        self.cap = None

    def opening(self, title, sub, tag):
        tg = cn(tag, 24, GOLD)
        t = cn(title, 52, weight=BOLD)
        s = cn(sub, 30, SOFT)
        g = VGroup(tg, t, s).arrange(DOWN, buff=0.4)
        self.play(FadeIn(tg, shift=0.2 * DOWN), Write(t), run_time=1.6)
        self.play(FadeIn(s, shift=0.2 * UP))
        self.wait(2.2)
        self.play(FadeOut(g))

    def heading(self, s):
        h = cn(s, 30, GOLD).to_corner(UL, buff=0.45)
        self.play(FadeIn(h, shift=0.2 * RIGHT), run_time=0.6)
        return h

    def summary(self, lines):
        self.clear_all()
        head = cn("一页总结", 40, GOLD, BOLD)
        items = VGroup(*[cn("•  " + l, 28) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        if items.width > 12.5:
            items.scale_to_fit_width(12.5)
        g = VGroup(head, items).arrange(DOWN, buff=0.7)
        self.play(Write(head), run_time=0.8)
        for it in items:
            self.play(FadeIn(it, shift=0.2 * RIGHT), run_time=0.6)
            self.wait(max(1.2, len(it.text) / 9))
        self.wait(3)
        self.play(FadeOut(g))


# ---------------------------------------------------------------- ① 毕渥数
def bi_roots(Bi, n=60):
    f = lambda m: m * np.tan(m) - Bi
    return np.array([brentq(f, k * np.pi + 1e-9, k * np.pi + np.pi / 2 - 1e-9) for k in range(n)])


class BiNumber(HTScene):
    def construct(self):
        self.opening("毕渥数 Bi 与集总参数法",
                     "同样是冷却一块平板，为什么有时内部温度均匀，有时不均匀？",
                     "传热学 · 第三章 非稳态导热")

        # --- 1. 串联热阻
        h = self.heading("① 热量要串联经过两个热阻")
        xs = [-4.6, 0.0, 4.6]
        y0 = 1.9
        dots = VGroup(*[Dot([x, y0, 0], radius=0.09) for x in xs])
        z1 = zigzag([xs[0], y0, 0], [xs[1], y0, 0], color=HOT)
        z2 = zigzag([xs[1], y0, 0], [xs[2], y0, 0], color=COLD)
        nlab = VGroup(tex("t_c", 38), tex("t_w", 38), tex(r"t_\infty", 38))
        for lab, x in zip(nlab, xs):
            lab.move_to([x, y0 + 0.55, 0])
        nname = VGroup(cn("板中心", 22, SOFT), cn("板表面", 22, SOFT), cn("流体", 22, SOFT))
        for lab, x in zip(nname, xs):
            lab.move_to([x, y0 - 0.5, 0])
        r1 = VGroup(tex(r"\dfrac{\delta}{\lambda}", 36, HOT), cn("内部导热热阻", 22, HOT)).arrange(DOWN, buff=0.12)
        r1.move_to([(xs[0] + xs[1]) / 2, y0 - 0.85, 0])
        r2 = VGroup(tex(r"\dfrac{1}{h}", 36, COLD), cn("表面对流热阻", 22, COLD)).arrange(DOWN, buff=0.12)
        r2.move_to([(xs[1] + xs[2]) / 2, y0 - 0.85, 0])
        self.play(LaggedStart(Create(z1), Create(z2), FadeIn(dots), lag_ratio=0.3), run_time=1.5)
        self.play(FadeIn(nlab), FadeIn(nname))
        self.play(FadeIn(r1, shift=UP * 0.2), FadeIn(r2, shift=UP * 0.2))
        self.say("从平板中心到冷流体，热量先在板内导热，再从表面对流散走")

        bi = tex(r"Bi=\frac{\delta/\lambda}{1/h}=\frac{h\delta}{\lambda}", 46, GOLD).move_to([0, -0.15, 0])
        self.play(Write(bi))
        self.say("毕渥数就是这两个热阻之比：内部热阻 ÷ 外部热阻")
        self.play(bi.animate.scale(0.75).to_edge(LEFT, buff=0.6).shift(DOWN * 0.3))

        # 温度台阶
        lb = ValueTracker(0.0)
        yT, yB = -0.45, -2.6

        def yw():
            B = 10 ** lb.get_value()
            return yT - (yT - yB) * B / (1 + B)

        ladder = always_redraw(lambda: VMobject(stroke_width=5, color=WHITE).set_points_as_corners(
            [[xs[0], yT, 0], [xs[1], yw(), 0], [xs[2], yB, 0]]))
        ldots = always_redraw(lambda: VGroup(
            Dot([xs[0], yT, 0], color=HOT), Dot([xs[1], yw(), 0], color=GOLD), Dot([xs[2], yB, 0], color=COLD)))
        b1 = always_redraw(lambda: Line([5.6, yT, 0], [5.6, yw(), 0], color=HOT, stroke_width=10))
        b2 = always_redraw(lambda: Line([5.6, yw(), 0], [5.6, yB, 0], color=COLD, stroke_width=10))
        l1 = cn("内部温差", 20, HOT)
        l2 = cn("外部温差", 20, COLD)
        l1.add_updater(lambda m: m.next_to(b1, RIGHT, buff=0.12))
        l2.add_updater(lambda m: m.next_to(b2, RIGHT, buff=0.12))
        num = DecimalNumber(1.0, num_decimal_places=2, font_size=40, color=GOLD)
        num.add_updater(lambda m: m.set_value(10 ** lb.get_value()))
        readout = VGroup(tex("Bi=", 40, GOLD), num).arrange(RIGHT, buff=0.1).next_to(bi, DOWN, buff=0.45)
        num.add_updater(lambda m: m.next_to(readout[0], RIGHT, buff=0.1))
        self.play(Create(ladder), FadeIn(ldots), FadeIn(b1), FadeIn(b2), FadeIn(l1), FadeIn(l2), FadeIn(readout))
        self.say("串联电路里电压按电阻分配；这里温差按热阻分配")
        self.play(lb.animate.set_value(np.log10(0.05)), run_time=3)
        self.say("Bi 很小：温差几乎全落在表面外，板内几乎没有温差")
        self.play(lb.animate.set_value(np.log10(20)), run_time=3.5)
        self.say("Bi 很大：温差几乎全落在板内，表面温度几乎等于流体温度")
        self.play(lb.animate.set_value(0), run_time=1.5)
        self.clear_all()

        # --- 2. 真实的温度场
        h = self.heading("② 解出来看看：三块平板同时放进冷流体")
        s = ValueTracker(0.0)
        cases = [(0.05, "Bi=0.05"), (1.0, "Bi=1"), (20.0, "Bi=20")]
        panels = VGroup()
        boxes = []
        for i, (B, lab) in enumerate(cases):
            mu = bi_roots(B)
            C = 4 * np.sin(mu) / (2 * mu + np.sin(2 * mu))
            Fe = np.log(C[0] / 0.08) / mu[0] ** 2
            ax = Axes(x_range=[-1.6, 1.6, 1], y_range=[0, 1.15, 0.5], x_length=3.9, y_length=2.8,
                      tips=False, axis_config=dict(color=GREY_C, stroke_width=2, include_ticks=False))
            ax.y_axis.set_opacity(0)
            ax.move_to([(i - 1) * 4.55, 0.35, 0])
            slab = Rectangle(width=ax.c2p(1, 0)[0] - ax.c2p(-1, 0)[0], height=ax.c2p(0, 1.15)[1] - ax.c2p(0, 0)[1],
                             fill_color=GREY_D, fill_opacity=0.35, stroke_width=0)
            slab.move_to(ax.c2p(0, 0.575))
            fl = VGroup(DashedLine(ax.c2p(-1.6, 0), ax.c2p(-1, 0), color=COLD, stroke_width=5),
                        DashedLine(ax.c2p(1, 0), ax.c2p(1.6, 0), color=COLD, stroke_width=5))

            def theta(x, mu=mu, C=C, Fe=Fe):
                Fo = max(s.get_value() * Fe, 2e-3)
                return float(np.sum(C * np.exp(-mu ** 2 * Fo) * np.cos(mu * x)))

            curve = always_redraw(lambda ax=ax, th=theta: ax.plot(th, x_range=[-1, 1, 0.02], color=HOT, stroke_width=5))
            gaps = always_redraw(lambda ax=ax, th=theta: VGroup(
                Line(ax.c2p(1, th(1)), ax.c2p(1, 0), color=GOLD, stroke_width=4),
                Line(ax.c2p(-1, th(-1)), ax.c2p(-1, 0), color=GOLD, stroke_width=4)))
            title = tex(lab, 38, GOLD).next_to(ax, UP, buff=0.25)
            plate = cn("平板", 20, SOFT).move_to(ax.c2p(0, 0) + DOWN * 0.3)
            fluid = cn("流体", 20, COLD).move_to(ax.c2p(1.3, 0) + DOWN * 0.3)
            p = VGroup(slab, ax, fl, title, plate, fluid)
            panels.add(p)
            self.add(p)
            self.play(FadeIn(p), run_time=0.4)
            self.add(curve, gaps)
            boxes.append(p)
        ylab = tex(r"\theta/\theta_0", 30, SOFT).next_to(panels[0], LEFT, buff=0.1).shift(UP * 0.3)
        self.play(FadeIn(ylab))
        self.say("红线是板内过余温度分布，黄线是表面与流体之间的温差")
        self.say("三块板冷却快慢不同，下面各按自己的时间尺度播放", 2.2)
        self.uncap()
        self.play(s.animate.set_value(1), run_time=9, rate_func=linear)
        self.wait(0.5)
        r0 = SurroundingRectangle(panels[0], color=GOLD, buff=0.15)
        self.play(Create(r0))
        self.say("Bi=0.05：板内温度始终近乎一条水平线，只随时间整体下降")
        r2 = SurroundingRectangle(panels[2], color=GOLD, buff=0.15)
        self.play(ReplacementTransform(r0, r2))
        self.say("Bi=20：表面一开始就贴近流体温度，相当于第一类边界条件")
        self.play(FadeOut(r2))
        self.play(s.animate.set_value(0), run_time=1.5)
        self.play(s.animate.set_value(0.35), run_time=2.5, rate_func=linear)
        self.say("中间的 Bi=1：板内有温差，表面和流体之间也有温差")
        self.clear_all()

        # --- 3. 集总参数法
        h = self.heading("③ Bi 很小时：整块物体当成一个“点”")
        e1 = MathTex(r"-\rho c V\,\frac{\mathrm{d}t}{\mathrm{d}\tau}", "=", r"hA\,(t-t_\infty)", font_size=44)
        e1.move_to([-3.3, 1.6, 0])
        bl = Brace(e1[0], DOWN, color=HOT)
        br = Brace(e1[2], DOWN, color=COLD)
        tl = cn("热力学能的减少", 22, HOT).next_to(bl, DOWN, buff=0.1)
        tr = cn("表面对流散热", 22, COLD).next_to(br, DOWN, buff=0.1)
        self.play(Write(e1))
        self.play(GrowFromCenter(bl), GrowFromCenter(br), FadeIn(tl), FadeIn(tr))
        self.say("物体温度处处相同，只需对整个物体写一次能量守恒")
        e2 = tex(r"\frac{\theta}{\theta_0}=\exp\!\left(-\frac{\tau}{\tau_c}\right)", 48, GOLD).move_to([-3.3, -0.5, 0])
        e3 = tex(r"\tau_c=\frac{\rho c V}{hA}", 40).next_to(e2, DOWN, buff=0.35)
        self.play(Write(e2), FadeIn(e3, shift=UP * 0.2))
        ax = Axes(x_range=[0, 4.2, 1], y_range=[0, 1.1, 0.5], x_length=5.2, y_length=3.6, tips=False,
                  axis_config=dict(color=GREY_C, include_ticks=False)).move_to([3.3, 0.35, 0])
        xl = tex(r"\tau/\tau_c", 30, SOFT).next_to(ax.x_axis, DOWN, buff=0.15).shift(RIGHT * 2)
        yl = tex(r"\theta/\theta_0", 30, SOFT).next_to(ax.y_axis, LEFT, buff=0.1).shift(UP * 1.3)
        cur = ax.plot(lambda x: np.exp(-x), x_range=[0, 4.2], color=HOT, stroke_width=5)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.play(Create(cur), run_time=2)
        pt = ax.c2p(1, np.exp(-1))
        mk = VGroup(DashedLine(ax.c2p(1, 0), pt, color=GOLD), DashedLine(ax.c2p(0, np.exp(-1)), pt, color=GOLD),
                    Dot(pt, color=GOLD))
        ml = cn("36.8%", 24, GOLD).next_to(pt, UR, buff=0.1)
        one = tex("1", 28, GOLD).next_to(ax.c2p(1, 0), DOWN, buff=0.12)
        self.play(Create(mk), FadeIn(ml), FadeIn(one))
        self.say("时间常数 τc：过了 τc，过余温度降到初值的 36.8%；τc 越小，热电偶响应越快")
        crit = VGroup(tex(r"Bi_V=\frac{h\,(V/A)}{\lambda}\le 0.1M", 42, MINT),
                      cn("平板 M=1，圆柱 M=1/2，球 M=1/3", 22, SOFT)).arrange(DOWN, buff=0.2)
        crit.move_to([-3.3, -2.35, 0])
        self.play(FadeOut(e3), FadeIn(crit, shift=UP * 0.2))
        self.say("能不能这样算，先校核 Bi_V ≤ 0.1M —— 计算题第一步", 3)

        self.summary([
            "Bi = 内部导热热阻 ÷ 表面对流热阻 = hδ/λ（λ 是固体的）",
            "温差按热阻分配：Bi→0 板内均匀；Bi→∞ 表面温度≈流体温度",
            "Bi_V ≤ 0.1M 时用集总参数法：θ/θ0 = exp(−τ/τc)",
            "τc = ρcV/(hA)：τc 越小，物体（热电偶）跟得越快",
        ])


# ---------------------------------------------------------------- ② 临界热绝缘直径
class CriticalInsulation(HTScene):
    def construct(self):
        self.opening("临界热绝缘直径",
                     "保温层包得越厚，散热就一定越少吗？",
                     "传热学 · 第十章 传热过程")

        h = self.heading("① 包保温层，两个热阻一增一减")
        d = ValueTracker(0.3)   # 以 d_cr 为单位
        do = ValueTracker(0.3)
        center = np.array([-4.3, 0.2, 0])
        SC = 0.55

        pipe = always_redraw(lambda: Circle(radius=SC * do.get_value() / 1, color=GREY_B, fill_color=GREY_B,
                                            fill_opacity=1, stroke_width=1).move_to(center))
        ins = always_redraw(lambda: Annulus(inner_radius=SC * do.get_value(), outer_radius=max(SC * d.get_value(), SC * do.get_value() + 1e-3),
                                            fill_color="#C9A46A", fill_opacity=0.55, stroke_width=0).move_to(center))
        rim = always_redraw(lambda: Circle(radius=SC * d.get_value(), color=COLD, stroke_width=3).move_to(center))

        def arrows():
            r = SC * d.get_value()
            g = VGroup()
            for k in range(8):
                a = k * TAU / 8 + 0.2
                u = np.array([np.cos(a), np.sin(a), 0])
                g.add(Arrow(center + u * (r + 0.05), center + u * (r + 0.6), buff=0, color=HOT, stroke_width=4,
                            max_tip_length_to_length_ratio=0.35))
            return g
        arr = always_redraw(arrows)
        self.play(FadeIn(pipe), FadeIn(ins), FadeIn(rim), FadeIn(arr))
        f1 = VGroup(row("保温层导热热阻", "$R_{\\lambda}=\\dfrac{1}{2\\pi\\lambda}\\ln\\dfrac{d}{d_o}$", size=26, color=HOT),
                    cn("d 增大 → 路径变长 → 增大", 22, HOT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        f2 = VGroup(row("外表面对流热阻", "$R_{h}=\\dfrac{1}{h\\pi d}$", size=26, color=COLD),
                    cn("d 增大 → 外表面积变大 → 减小", 22, COLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        fs = VGroup(f1, f2).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to([2.6, 0.4, 0])
        self.play(FadeIn(f1, shift=LEFT * 0.2))
        self.play(FadeIn(f2, shift=LEFT * 0.2))
        self.play(d.animate.set_value(2.4), run_time=3)
        self.say("保温层变厚：导热热阻在涨，但外表面积也在涨，对流热阻在降")
        self.play(FadeOut(fs))

        # 曲线
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 4.2, 1], x_length=6.2, y_length=4.4, tips=False,
                  axis_config=dict(color=GREY_C, include_ticks=False)).move_to([2.6, 0.25, 0])
        xl = tex(r"d", 34, SOFT).next_to(ax.x_axis.get_end(), DOWN, buff=0.15)
        yl = tex(r"2\pi\lambda R", 30, SOFT).next_to(ax.y_axis.get_end(), LEFT, buff=0.12)
        cr_tick = VGroup(DashedLine(ax.c2p(1, 0), ax.c2p(1, 4.1), color=DIM), tex("d_{cr}", 30, GOLD).next_to(ax.c2p(1, 0), DOWN, buff=0.12))

        Rl = lambda x: np.log(x / do.get_value())
        Rh = lambda x: 1 / x
        c1 = always_redraw(lambda: ax.plot(Rl, x_range=[do.get_value(), 4, 0.01], color=HOT, stroke_width=3))
        c2 = always_redraw(lambda: ax.plot(Rh, x_range=[max(do.get_value(), 0.25), 4, 0.01], color=COLD, stroke_width=3))
        c3 = always_redraw(lambda: ax.plot(lambda x: Rl(x) + Rh(x), x_range=[max(do.get_value(), 0.25), 4, 0.01], color=GOLD, stroke_width=6))
        dot = always_redraw(lambda: Dot(ax.c2p(d.get_value(), Rl(d.get_value()) + Rh(d.get_value())), color=WHITE, radius=0.09))
        leg = VGroup(row("$R_\\lambda$", "导热", size=22, color=HOT), row("$R_h$", "对流", size=22, color=COLD),
                     row("$R$", "总热阻", size=22, color=GOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        leg.next_to(ax.c2p(4, 4.2), DL, buff=0.1)
        self.play(d.animate.set_value(0.3), run_time=1)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        self.play(Create(c1), Create(c2), FadeIn(leg))
        self.play(Create(c3))
        self.add(dot)
        self.say("把两项加起来（这里横轴以临界直径为单位）")
        self.play(d.animate.set_value(3.6), run_time=5, rate_func=linear)
        self.play(FadeIn(cr_tick))
        self.say("总热阻先减后增：最低点处总热阻最小，散热量反而最大")
        self.clear_all()

        # 推导
        h = self.heading("② 求极值")
        e1 = tex(r"R_l(d)=\cdots+\frac{1}{2\pi\lambda}\ln\frac{d}{d_o}+\frac{1}{h\pi d}", 44).shift(UP * 1.5)
        e2 = tex(r"\frac{\mathrm dR_l}{\mathrm dd}=\frac{1}{2\pi\lambda d}-\frac{1}{h\pi d^2}=0", 44).next_to(e1, DOWN, buff=0.5)
        e3 = tex(r"d_{cr}=\frac{2\lambda}{h}", 60, GOLD).next_to(e2, DOWN, buff=0.6)
        box = SurroundingRectangle(e3, color=GOLD, buff=0.2)
        self.play(Write(e1))
        self.say("管内对流、管壁导热两项与 d 无关，只留下保温层这两项")
        self.play(Write(e2))
        self.play(Write(e3), Create(box))
        self.say("二阶导数大于零，这是极小值：d = d_cr 时总热阻最小")
        ex = row("例：", "$\\lambda=0.04$", "W/(m·K)，", "$h=10$", "W/(m²·K)", "  ⟹  ", "$d_{cr}=8$", "mm", size=26, color=SOFT)
        ex.next_to(box, DOWN, buff=0.6)
        self.play(FadeIn(ex))
        self.say("常见保温材料的临界直径只有几毫米", 2)
        self.clear_all()

        # 两种情形
        h = self.heading("③ 关键：管子本身的外径 d_o 落在哪一边")
        do.set_value(0.3)
        d.set_value(0.3)
        ax2 = Axes(x_range=[0, 4, 1], y_range=[0, 4.2, 1], x_length=7.5, y_length=4.4, tips=False,
                   axis_config=dict(color=GREY_C, include_ticks=False)).move_to([0.3, 0.1, 0])
        crt = VGroup(DashedLine(ax2.c2p(1, 0), ax2.c2p(1, 4.1), color=DIM), tex("d_{cr}", 30, GOLD).next_to(ax2.c2p(1, 0), DOWN, buff=0.12))
        tot = always_redraw(lambda: ax2.plot(lambda x: np.log(x / do.get_value()) + 1 / x,
                                             x_range=[do.get_value(), 4, 0.01], color=GOLD, stroke_width=6))
        start = always_redraw(lambda: VGroup(Dot(ax2.c2p(do.get_value(), 1 / do.get_value()), color=WHITE, radius=0.1),
                                             tex("d_o", 30).next_to(ax2.c2p(do.get_value(), 1 / do.get_value()), UR, buff=0.08)))
        yl2 = tex(r"R", 32, SOFT).next_to(ax2.y_axis.get_end(), LEFT, buff=0.12)
        xl2 = tex(r"d", 34, SOFT).next_to(ax2.x_axis.get_end(), DOWN, buff=0.15)
        self.play(Create(ax2), FadeIn(crt), FadeIn(xl2), FadeIn(yl2))
        self.play(Create(tot), FadeIn(start))
        tag1 = cn("d_o < d_cr：细导线", 28, MINT).move_to([3.6, 2.6, 0])
        self.play(FadeIn(tag1))
        self.say("细电线 d_o < d_cr：一开始包，总热阻在下降，散热反而增加")
        self.say("所以电线包绝缘层既绝缘又帮助散热；包到超过 d_cr 后才开始保温")
        self.play(FadeOut(tag1))
        self.play(do.animate.set_value(1.6), run_time=3)
        tag2 = cn("d_o > d_cr：蒸汽管、热水管", 28, MINT).move_to([3.6, 2.6, 0])
        self.play(FadeIn(tag2))
        self.say("工程管道 d_o 远大于几毫米：起点已经在最低点右边，一包就保温")
        self.summary([
            "加保温层：导热热阻 ↑，外表面对流热阻 ↓，总热阻先减后增",
            "临界热绝缘直径 d_cr = 2λ/h，此时总热阻最小、散热最大",
            "d_o < d_cr（细电线）：包一层反而强化散热",
            "d_o ≥ d_cr（一般管道）：一包就减少散热，起保温作用",
        ])


# ---------------------------------------------------------------- ③ 普朗特数
class Prandtl(HTScene):
    def construct(self):
        self.opening("普朗特数 Pr 与两个边界层",
                     "速度边界层和温度边界层，谁更厚？",
                     "传热学 · 第五章 对流传热")

        h = self.heading("① 两种“扩散”比快慢")
        d1 = VGroup(row("$\\nu$", "运动粘度 = 动量扩散率", size=28, color=COLD),
                    cn("壁面让流体“慢下来”的影响，向外传得多远", 24, SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        d2 = VGroup(row("$a$", "热扩散率", size=28, color=HOT),
                    cn("壁面让流体“热起来”的影响，向外传得多远", 24, SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        dd = VGroup(d1, d2).arrange(DOWN, aligned_edge=LEFT, buff=0.55).shift(UP * 0.9)
        pr = tex(r"Pr=\frac{\nu}{a}=\frac{c_p\eta}{\lambda}", 54, GOLD).next_to(dd, DOWN, buff=0.7)
        self.play(FadeIn(d1, shift=RIGHT * 0.2))
        self.play(FadeIn(d2, shift=RIGHT * 0.2))
        self.play(Write(pr))
        self.say("Pr 是纯物性量：谁扩散得远，谁的边界层就厚")
        self.clear_all()

        h = self.heading("② 外掠平板：拖动 Pr 看两层边界层")
        lp = ValueTracker(0.0)
        Pr = lambda: 10 ** lp.get_value()
        X0, X1, Y0 = -6.3, 2.4, -2.1
        c = 0.72 / np.sqrt(X1 - X0)
        dv = lambda x: c * np.sqrt(max(x - X0, 0))
        dt = lambda x: dv(x) * Pr() ** (-1 / 3)
        plate = Rectangle(width=X1 - X0, height=0.14, fill_color=GREY_B, fill_opacity=1, stroke_width=0)
        plate.move_to([(X0 + X1) / 2, Y0 - 0.07, 0])
        tw = cn("等温壁面 t_w", 20, SOFT).next_to(plate, DOWN, buff=0.1)
        flow = VGroup(*[Arrow([X0 - 0.9, Y0 + 0.35 + 0.6 * k, 0], [X0 - 0.1, Y0 + 0.35 + 0.6 * k, 0], buff=0,
                              color=GREY_B, stroke_width=3) for k in range(6)])
        uinf = row("$u_\\infty,\\ t_\\infty$", size=22, color=SOFT).next_to(flow, UP, buff=0.1)
        vb = always_redraw(lambda: ParametricFunction(lambda x: np.array([x, Y0 + dv(x), 0]), t_range=[X0, X1, 0.02],
                                                      color=COLD, stroke_width=5))
        tb = always_redraw(lambda: DashedVMobject(ParametricFunction(lambda x: np.array([x, Y0 + dt(x), 0]),
                                                                     t_range=[X0, X1, 0.02], color=HOT, stroke_width=5), num_dashes=60))
        self.play(FadeIn(plate), FadeIn(tw), FadeIn(flow), FadeIn(uinf))
        self.play(Create(vb), Create(tb))

        # 截面剖面
        XS = 0.6
        st = DashedLine([XS, Y0, 0], [XS, Y0 + 3.6, 0], color=DIM)
        pax = Axes(x_range=[0, 1.1, 1], y_range=[0, 3.6, 1], x_length=2.4, y_length=3.6, tips=False,
                   axis_config=dict(color=GREY_C, include_ticks=False))
        pax.move_to([X1 + 2.0, Y0 + 1.8, 0])
        prof = lambda y, dlt: 1.0 if y >= dlt else 1.5 * (y / dlt) - 0.5 * (y / dlt) ** 3
        pu = always_redraw(lambda: ParametricFunction(lambda y: pax.c2p(prof(y, dv(XS)), y), t_range=[0, 3.6, 0.01],
                                                      color=COLD, stroke_width=5))
        pt = always_redraw(lambda: ParametricFunction(lambda y: pax.c2p(prof(y, dt(XS)), y), t_range=[0, 3.6, 0.01],
                                                      color=HOT, stroke_width=5))
        pl = VGroup(row("$u/u_\\infty$", size=20, color=COLD),
                    row("$\\dfrac{t-t_w}{t_\\infty-t_w}$", size=20, color=HOT)).arrange(DOWN, buff=0.15)
        pl.next_to(pax, UP, buff=0.12)
        self.play(Create(st), Create(pax), FadeIn(pl))
        self.play(Create(pu), Create(pt))
        lg = VGroup(row("实线：速度边界层", "$\\delta$", size=22, color=COLD),
                    row("虚线：温度边界层", "$\\delta_t$", size=22, color=HOT)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        lg.move_to([-3.6, 2.4, 0])
        num = DecimalNumber(1, num_decimal_places=2, font_size=44, color=GOLD)
        prl = VGroup(tex("Pr=", 44, GOLD), num).arrange(RIGHT, buff=0.1).move_to([-3.6, 1.45, 0])
        num.add_updater(lambda m: m.set_value(Pr()).next_to(prl[0], RIGHT, buff=0.1))
        names = [("液态金属", -1.2), ("空气", 0.0), ("水", 0.85), ("油", 1.7)]
        nm = VGroup(*[cn(n, 30, WHITE) for n, _ in names])
        for m in nm:
            m.next_to(prl, RIGHT, buff=0.5)

        def nm_upd(g):
            v = lp.get_value()
            k = int(np.argmin([abs(v - c) for _, c in names]))
            for i, m in enumerate(g):
                m.set_opacity(1 if i == k else 0)
        nm.add_updater(nm_upd)
        self.play(FadeIn(lg), FadeIn(prl), FadeIn(nm))
        self.say("Pr = 1：两种扩散一样快，两层边界层重合")
        self.play(lp.animate.set_value(np.log10(6)), run_time=2.5)
        self.say("水 Pr≈6：热扩散慢，温度边界层变薄")
        self.play(lp.animate.set_value(2.5), run_time=2.5)
        self.say("油 Pr ≫ 1：粘性的影响传得远，δ > δt，温度边界层很薄")
        self.play(lp.animate.set_value(-2), run_time=4)
        self.say("液态金属 Pr ≪ 1：导热极好，热的影响传得远，δt ≫ δ")
        self.play(lp.animate.set_value(np.log10(0.7)), run_time=2.5)
        self.say("空气 Pr≈0.7：略小于 1，两层几乎一样厚，δt 稍厚一点")
        rel = tex(r"\frac{\delta}{\delta_t}\approx Pr^{1/3}", 48, GOLD).move_to([-3.6, 0.3, 0])
        note = cn("（层流外掠平板，Pr ≥ 0.6）", 20, SOFT).next_to(rel, DOWN, buff=0.15)
        self.play(Write(rel), FadeIn(note))
        self.say("定量关系：厚度之比是 Pr 的三分之一次方", 2.5)
        self.summary([
            "Pr = ν/a：动量扩散能力 ÷ 热扩散能力，纯物性量",
            "Pr > 1（油、水）：δ > δt，速度边界层更厚",
            "Pr = 1：δ = δt；空气 Pr≈0.7，两者接近",
            "Pr ≪ 1（液态金属）：δt ≫ δ",
            "层流外掠平板：δ/δt ≈ Pr^(1/3)；画图时标清 δ 与 δt",
        ])


# ---------------------------------------------------------------- ④ 基尔霍夫定律
def planck(lam_um, T):
    x = 14388.0 / (lam_um * T)
    return 1.0 / (lam_um ** 5 * np.expm1(np.minimum(x, 700)))


class Kirchhoff(HTScene):
    def construct(self):
        self.opening("基尔霍夫定律 α = ε",
                     "为什么善于发射的物体，也一定善于吸收？",
                     "传热学 · 第八章 热辐射基本定律")

        h = self.heading("① 思想实验：黑体与实际物体对放")
        p1 = Rectangle(width=0.5, height=4.4, fill_color="#0b0b0b", fill_opacity=1, stroke_color=GREY_B).move_to([-4.2, 0.2, 0])
        p2 = Rectangle(width=0.5, height=4.4, fill_color=GREY_D, fill_opacity=1, stroke_color=GREY_B).move_to([4.2, 0.2, 0])
        l1 = VGroup(cn("黑体 1", 26), tex(r"T,\ \alpha_b=\varepsilon_b=1", 30, SOFT)).arrange(DOWN, buff=0.1).next_to(p1, LEFT, buff=0.2)
        l2 = VGroup(cn("实际物体 2", 26), tex(r"T,\ \varepsilon,\ \alpha", 30, SOFT)).arrange(DOWN, buff=0.1).next_to(p2, RIGHT, buff=0.2)
        l1.shift(LEFT * 0.0)
        self.play(FadeIn(p1), FadeIn(p2), FadeIn(l1), FadeIn(l2))
        self.say("两块无限大平行平板，温度都是 T，外侧绝热")
        a1 = Arrow([-3.9, 1.6, 0], [3.9, 1.6, 0], buff=0, color=GOLD, stroke_width=6)
        t1 = tex(r"E_b", 38, GOLD).next_to(a1, UP, buff=0.1)
        self.play(GrowArrow(a1), FadeIn(t1))
        self.say("黑体 1 发出 E_b，全部投射到物体 2 上")
        a2 = Arrow([3.9, 1.0, 0], [-3.9, 1.0, 0], buff=0, color=SOFT, stroke_width=4)
        t2 = tex(r"(1-\alpha)E_b", 34, SOFT).next_to(a2, DOWN, buff=0.08)
        ab = VGroup(*[Dot([4.2 + 0.12 * k - 0.12, 1.6 - 0.15 * k, 0], color=HOT, radius=0.06) for k in range(3)])
        t3 = tex(r"\alpha E_b", 34, HOT).move_to([5.5, 2.6, 0])
        t3a = cn("被吸收", 22, HOT).next_to(t3, DOWN, buff=0.05)
        self.play(GrowArrow(a2), FadeIn(t2), FadeIn(ab), FadeIn(t3), FadeIn(t3a))
        self.say("其中 αE_b 被吸收，(1−α)E_b 反射回去，又被黑体全部吸收")
        a3 = Arrow([3.9, -0.6, 0], [-3.9, -0.6, 0], buff=0, color=COLD, stroke_width=6)
        t4 = tex(r"E", 38, COLD).next_to(a3, UP, buff=0.1)
        self.play(GrowArrow(a3), FadeIn(t4))
        self.say("物体 2 自己还要发射 E")
        bal = tex(r"q_2=E-\alpha E_b", 48).move_to([0, -1.9, 0])
        self.play(Write(bal))
        self.say("物体 2 的净辐射散热：发出去的 E，减去吸收进来的 αE_b")
        self.clear_all()

        h = self.heading("② 同温 ⟹ 热平衡 ⟹ 净换热为零")
        s1 = tex(r"T_1=T_2\ \Longrightarrow\ q_2=E-\alpha E_b=0", 46).shift(UP * 1.7)
        s2 = tex(r"\frac{E}{\alpha}=E_b", 52).next_to(s1, DOWN, buff=0.6)
        s3 = tex(r"\alpha=\frac{E}{E_b}=\varepsilon", 60, GOLD).next_to(s2, DOWN, buff=0.6)
        bx = SurroundingRectangle(s3, color=GOLD, buff=0.2)
        self.play(Write(s1))
        self.say("两板同温，按热力学第二定律不可能有净热流")
        self.play(Write(s2))
        self.say("任何物体的辐射力与吸收比之比，都等于同温黑体的辐射力")
        self.play(Write(s3), Create(bx))
        self.say("而 E/E_b 正是发射率的定义：于是 α = ε")
        c1 = cn("同温下 E 大 ⟺ α 大：善于发射的物体善于吸收", 26, MINT)
        c2 = cn("α ≤ 1 ⟹ E ≤ E_b：同温下黑体的辐射力最大", 26, MINT)
        cc = VGroup(c1, c2).arrange(DOWN, buff=0.3).next_to(bx, DOWN, buff=0.55)
        self.play(FadeIn(c1, shift=UP * 0.2))
        self.play(FadeIn(c2, shift=UP * 0.2))
        self.wait(2.5)
        self.clear_all()

        # 条件：选择性表面
        h = self.heading("③ 注意前提：投入辐射来自“同温黑体”")
        ax = Axes(x_range=[-1, 2, 1], y_range=[0, 1.1, 0.5], x_length=8.6, y_length=4.0, tips=False,
                  axis_config=dict(color=GREY_C, include_ticks=False)).move_to([-1.3, 0.1, 0])
        xt = VGroup(*[tex(s, 26, SOFT).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v, s in
                      [(-1, "0.1"), (0, "1"), (1, "10"), (2, r"100\ \mu\mathrm{m}")]])
        lam = lambda u: 10 ** u
        grid = np.linspace(-1, 2, 1500)

        def nplanck(T):
            v = planck(lam(grid), T)
            return v.max()
        S1, S2 = nplanck(5800), nplanck(350)
        sun = ax.plot(lambda u: planck(lam(u), 5800) / S1, x_range=[-1, 2, 0.005], color=GOLD, stroke_width=3)
        sun.set_fill(GOLD, opacity=0.15)
        room = ax.plot(lambda u: planck(lam(u), 350) / S2, x_range=[-1, 2, 0.005], color=COLD, stroke_width=3)
        sl = cn("太阳光谱（5800 K）", 22, GOLD).next_to(ax.c2p(-0.3, 1.0), UP, buff=0.05)
        rl = cn("自身温度 350 K", 22, COLD).next_to(ax.c2p(1.0, 1.0), UP, buff=0.05)
        k = ValueTracker(1.0)   # 1 = 选择性表面，0 = 灰体

        def eps(u):
            sel = 0.1 + 0.85 / (1 + np.exp((u - np.log10(2.5)) * 12))
            return k.get_value() * sel + (1 - k.get_value()) * 0.6
        ec = always_redraw(lambda: ax.plot(eps, x_range=[-1, 2, 0.005], color=HOT, stroke_width=6))
        el = row("$\\varepsilon(\\lambda)=\\alpha(\\lambda)$", size=22, color=HOT).move_to([3.9, 2.5, 0])

        def wavg(T, S):
            u = grid
            w = planck(lam(u), T) * lam(u)
            e = eps(u)
            return float(np.sum(e * w) / np.sum(w))
        na = DecimalNumber(0, num_decimal_places=2, font_size=36, color=GOLD)
        ne = DecimalNumber(0, num_decimal_places=2, font_size=36, color=COLD)
        ra = VGroup(row("对太阳光", "$\\alpha_s=$", size=24, color=GOLD), na).arrange(RIGHT, buff=0.1)
        re = VGroup(row("自身发射", "$\\varepsilon=$", size=24, color=COLD), ne).arrange(RIGHT, buff=0.1)
        rr = VGroup(ra, re).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([4.6, 0.6, 0])
        na.add_updater(lambda m: m.set_value(wavg(5800, S1)))
        ne.add_updater(lambda m: m.set_value(wavg(350, S2)))
        self.play(Create(ax), FadeIn(xt))
        self.play(Create(sun), FadeIn(sl), Create(room), FadeIn(rl))
        self.say("光谱层次上 ε(λ) = α(λ) 总成立；全波段的 α、ε 是以不同光谱为权重的平均")
        self.play(Create(ec), FadeIn(el))
        self.play(FadeIn(rr))
        self.say("太阳能集热器的选择性涂层：短波 ε(λ) 高、长波低")
        self.say("吸收太阳光 α≈0.9，自身发射 ε≈0.1 —— 这里 α ≠ ε！")
        self.play(k.animate.set_value(0), run_time=3)
        self.say("若 ε(λ) 与波长无关（灰体），怎么加权平均都一样：α = ε 无条件成立")
        self.summary([
            "推导：与同温黑体对放，热平衡 q=0 ⟹ E/α = E_b ⟹ α = ε",
            "善于发射者善于吸收；同温下黑体辐射力最大",
            "光谱、定向：ε(λ,θ) = α(λ,θ) 无条件成立",
            "全波段 α = ε：需与黑体辐射热平衡，或者是漫灰表面",
            "选择性表面（集热器涂层）α_太阳 ≫ ε_自身，不能直接用 α = ε",
        ])


# ---------------------------------------------------------------- ⑤ 肋片加在哪一侧
class FinSide(HTScene):
    def construct(self):
        self.opening("肋片该加在哪一侧？",
                     "管内走热水、管外走空气，肋片装在里面还是外面？",
                     "传热学 · 第二章 肋片 / 第十章 传热过程")

        h = self.heading("① 一面壁，三段串联热阻")
        wall = Rectangle(width=0.4, height=3.2, fill_color=GREY_B, fill_opacity=1, stroke_width=0).move_to([0, 1.0, 0])
        hw = Rectangle(width=4.5, height=3.2, fill_color=HOT, fill_opacity=0.18, stroke_width=0).next_to(wall, LEFT, buff=0)
        air = Rectangle(width=4.5, height=3.2, fill_color=COLD, fill_opacity=0.12, stroke_width=0).next_to(wall, RIGHT, buff=0)
        hl = VGroup(cn("热水", 28, HOT), row("$h_i\\approx 5000$", size=22, color=HOT)).arrange(DOWN, buff=0.1).move_to(hw)
        al = VGroup(cn("空气", 28, COLD), row("$h_o\\approx 50$", size=22, color=COLD)).arrange(DOWN, buff=0.1).move_to(air)
        un = cn("单位：W/(m²·K)", 18, SOFT).next_to(air, DOWN, buff=0.1).align_to(air, RIGHT)
        self.play(FadeIn(hw), FadeIn(air), FadeIn(wall), FadeIn(hl), FadeIn(al), FadeIn(un))
        self.say("液体对流换热强，气体对流换热弱，两侧 h 能差上百倍")

        # 热阻条
        X0, SCL, Y = -6.0, 11.0 / 0.0205, -1.55
        Ri, Rw, Ro = ValueTracker(0.0002), ValueTracker(0.00002), ValueTracker(0.02)

        def bars():
            g = VGroup()
            x = X0
            for v, col in [(Ri.get_value(), HOT), (Rw.get_value(), GREY_B), (Ro.get_value(), COLD)]:
                w = max(v * SCL, 0.02)
                g.add(Rectangle(width=w, height=0.5, fill_color=col, fill_opacity=0.9, stroke_width=0).move_to([x + w / 2, Y, 0]))
                x += w
            return g
        bar = always_redraw(bars)
        bl = VGroup(row("$\\frac{1}{h_i}=0.0002$", size=20, color=HOT), row("$\\frac{\\delta}{\\lambda}\\approx0.00002$", size=20, color=GREY_B),
                    row("$\\frac{1}{h_o}=0.02$", size=20, color=COLD)).arrange(RIGHT, buff=0.7).move_to([0, Y - 0.75, 0])
        bt = cn("总热阻（每 m²，m²·K/W）", 22, SOFT).next_to([X0, Y + 0.3, 0], UP, buff=0.05, aligned_edge=LEFT)
        self.play(FadeIn(bar), FadeIn(bl), FadeIn(bt))
        self.say("画成长度正比于热阻的条：空气侧的对流热阻几乎占了全部")
        self.say("串联热阻里，最大的那一个就是瓶颈")
        self.clear_all()

        h = self.heading("② 两种方案比一比")
        self.say("假设加肋后，该侧的有效换热面积变成原来的 3 倍")
        Ri.set_value(0.0002)
        Ro.set_value(0.02)
        tot0 = 0.0002 + 0.00002 + 0.02
        Y = 0.9
        bar = always_redraw(bars)
        lab = cn("加肋前", 24, SOFT).next_to([X0, Y + 0.3, 0], UP, buff=0.05, aligned_edge=LEFT)
        ref = Rectangle(width=tot0 * SCL, height=0.5, stroke_color=GREY_B, stroke_width=2).move_to([X0 + tot0 * SCL / 2, Y, 0])
        self.play(FadeIn(bar), FadeIn(lab), Create(ref))

        def ratio():
            return tot0 / (Ri.get_value() + Rw.get_value() + Ro.get_value())
        rn = DecimalNumber(1, num_decimal_places=2, font_size=48, color=GOLD)
        rl = VGroup(tex(r"\Phi\times", 48, GOLD), rn).arrange(RIGHT, buff=0.1).move_to([3.5, -0.6, 0])
        rn.add_updater(lambda m: m.set_value(ratio()).next_to(rl[0], RIGHT, buff=0.1))
        self.play(FadeIn(rl))
        optA = cn("方案 A：肋加在管内热水侧", 28, HOT).move_to([-2.8, -0.6, 0])
        self.play(FadeIn(optA))
        self.play(Ri.animate.set_value(0.0002 / 3), run_time=2.5)
        self.say("内侧热阻本来就小，再减也只多换 0.7%：白费材料")
        optB = cn("方案 B：肋加在管外空气侧", 28, COLD).move_to([-2.8, -0.6, 0])
        self.play(Ri.animate.set_value(0.0002), FadeOut(optA), FadeIn(optB), run_time=1)
        self.play(Ro.animate.set_value(0.02 / 3), run_time=2.5)
        self.say("外侧是瓶颈：同样加肋，传热量直接接近 3 倍")
        self.clear_all()

        h = self.heading("③ 第二个理由：肋片自身的导热热阻")
        e = tex(r"Bi=\frac{h\delta}{\lambda}=\frac{\delta/\lambda}{1/h}", 50, GOLD).shift(UP * 1.4)
        t = VGroup(cn("肋片本身也有导热热阻 δ/λ，热量要沿肋“爬”出去", 26),
                   cn("h 小的一侧：1/h 大 → Bi 小 → 肋片温度均匀、肋效率高", 26, MINT),
                   cn("h 大的一侧：肋片还没“热透”就被冷却，肋效率低，可能得不偿失", 26, HOT)).arrange(DOWN, buff=0.35)
        t.next_to(e, DOWN, buff=0.6)
        self.play(Write(e))
        for m in t:
            self.play(FadeIn(m, shift=UP * 0.2))
            self.wait(1.8)
        self.say("两个理由指向同一个结论：肋片加在 h 小的一侧", 2.5)
        self.summary([
            "传热过程是串联热阻，总热阻由最大的一项主导",
            "肋片应加在 h 小（热阻大）的一侧：管内热水、管外空气 → 加在管外",
            "h 小的一侧 Bi = hδ/λ 也小，肋效率高",
            "肋片用导热系数大的金属、做薄；肋不是越长越好（肋效率下降）",
        ])


# ---------------------------------------------------------------- ⑥ 顺流与逆流
def exchanger(th_in, tc_in, Ch, Cc, kL, counter):
    Cmin, Cmax = min(Ch, Cc), max(Ch, Cc)
    Cr = Cmin / Cmax
    N = kL / Cmin
    if counter:
        eps = N / (1 + N) if abs(Cr - 1) < 1e-9 else (1 - np.exp(-N * (1 - Cr))) / (1 - Cr * np.exp(-N * (1 - Cr)))
    else:
        eps = (1 - np.exp(-N * (1 + Cr))) / (1 + Cr)
    Q = eps * Cmin * (th_in - tc_in)
    th_out, tc_out = th_in - Q / Ch, tc_in + Q / Cc
    mu = (1 / Ch - 1 / Cc) if counter else (1 / Ch + 1 / Cc)
    dt0 = th_in - (tc_out if counter else tc_in)

    def th(A):
        if abs(mu) < 1e-12:
            return th_in - dt0 * kL * A / Ch
        return th_in - dt0 / (Ch * mu) * (1 - np.exp(-mu * kL * A))

    def tc(A):
        return th(A) - dt0 * np.exp(-mu * kL * A)
    return th, tc, Q, th_out, tc_out


class CounterFlow(HTScene):
    def construct(self):
        self.opening("顺流与逆流",
                     "同样的面积、同样的进口温度，为什么逆流换得更多？",
                     "传热学 · 第十章 换热器")

        h = self.heading("① 同一台换热器，两种接法")
        TH, TC, CH, CC, KL = 100, 20, 1.0, 1.25, 2.0
        cfg = [(False, "顺流", -3.55), (True, "逆流", 3.55)]
        res = {}
        for counter, name, cx in cfg:
            th, tc, Q, tho, tco = exchanger(TH, TC, CH, CC, KL, counter)
            res[counter] = (th, tc, Q, tho, tco)
            ax = Axes(x_range=[0, 1, 1], y_range=[0, 110, 50], x_length=5.6, y_length=3.7, tips=False,
                      axis_config=dict(color=GREY_C, include_ticks=False)).move_to([cx, -0.15, 0])
            ttl = cn(name, 32, WHITE, BOLD).next_to(ax, UP, buff=0.95)
            # 流向示意
            ya = ax.get_top()[1] + 0.55
            ha = Arrow([cx - 2.4, ya + 0.17, 0], [cx + 2.4, ya + 0.17, 0], buff=0, color=HOT, stroke_width=5)
            ca = Arrow(*(([cx + 2.4, ya - 0.17, 0], [cx - 2.4, ya - 0.17, 0]) if counter else
                         ([cx - 2.4, ya - 0.17, 0], [cx + 2.4, ya - 0.17, 0])), buff=0, color=COLD, stroke_width=5)
            xl = tex("A", 30, SOFT).next_to(ax.x_axis.get_end(), DOWN, buff=0.12)
            yl = tex("t", 30, SOFT).next_to(ax.y_axis.get_end(), LEFT, buff=0.12)
            self.play(FadeIn(ttl), GrowArrow(ha), GrowArrow(ca), Create(ax), FadeIn(xl), FadeIn(yl), run_time=1.2)
            hcur = ax.plot(th, x_range=[0, 1, 0.01], color=HOT, stroke_width=5)
            ccur = ax.plot(tc, x_range=[0, 1, 0.01], color=COLD, stroke_width=5)
            if counter:
                ccur.reverse_points()
            self.play(Create(hcur), Create(ccur), run_time=2.5)
            labs = VGroup(
                tex(f"{TH:.0f}", 24, HOT).next_to(ax.c2p(0, th(0)), LEFT, buff=0.1),
                tex(f"{tho:.1f}", 24, HOT).next_to(ax.c2p(1, th(1)), RIGHT, buff=0.1),
                tex(f"{tc(0):.1f}", 24, COLD).next_to(ax.c2p(0, tc(0)), LEFT, buff=0.1),
                tex(f"{tc(1):.1f}", 24, COLD).next_to(ax.c2p(1, tc(1)), RIGHT, buff=0.1),
            )
            dts = VGroup(*[DashedLine(ax.c2p(a, tc(a)), ax.c2p(a, th(a)), color=GREY_B, stroke_width=2)
                           for a in np.linspace(0, 1, 9)])
            self.play(FadeIn(labs), Create(dts))
            dtm = Q / KL
            res[counter] += (ax, dtm, labs)
        self.say("两侧条件完全相同：热流体 100 ℃ 进、冷流体 20 ℃ 进，面积相同")
        self.say("顺流：入口温差很大、出口温差很小，两条线越靠越近")
        self.say("逆流：温差沿程比较均匀（灰色竖线就是各处的温差 Δt）")
        lt = cn("逆流的冷流体出口 65.5 ℃ 高于热流体出口 43.1 ℃！", 26, GOLD).move_to([0, -2.6, 0])
        ax_c, lab_c = res[True][5], res[True][7]
        self.play(Indicate(lab_c[2], color=GOLD), Indicate(lab_c[1], color=GOLD), FadeIn(lt))
        self.say("顺流做不到：顺流冷流体出口一定低于热流体出口")
        self.play(FadeOut(lt))
        m1 = row("$\\Delta t_m=$", f"{res[False][6]:.1f}", " ℃", size=26, color=MINT).next_to(res[False][5], DOWN, buff=0.45)
        m2 = row("$\\Delta t_m=$", f"{res[True][6]:.1f}", " ℃", size=26, color=MINT).next_to(res[True][5], DOWN, buff=0.45)
        self.play(FadeIn(m1), FadeIn(m2))
        self.say("平均温差：逆流 28.4 ℃ > 顺流 21.6 ℃，同样面积，逆流多换约 32%")
        self.clear_all()

        h = self.heading("② 平均温差用对数平均")
        f = tex(r"\Delta t_m=\frac{\Delta t'-\Delta t''}{\ln\dfrac{\Delta t'}{\Delta t''}}", 60, GOLD).shift(UP * 1.2)
        f2 = tex(r"\Phi=kA\,\Delta t_m", 48).next_to(f, DOWN, buff=0.5)
        n1 = row("顺流：", "$\\dfrac{80-2.2}{\\ln(80/2.2)}=21.6$", size=26, color=SOFT)
        n2 = row("逆流：", "$\\dfrac{34.5-23.1}{\\ln(34.5/23.1)}=28.4$", size=26, color=SOFT)
        nn = VGroup(n1, n2).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(f2, DOWN, buff=0.5)
        self.play(Write(f))
        self.play(FadeIn(f2))
        self.say("温差沿面积按指数变化，所以平均温差要用对数平均")
        self.play(FadeIn(n1), FadeIn(n2))
        self.say("Δt′、Δt″ 取换热器两端的温差，顺流、逆流通用", 2.5)
        self.clear_all()

        h = self.heading("③ 逆流温度曲线往哪边弯？看热容量 C = q_m c")
        cases = [(1.0, 1.6, "C_h<C_c"), (1.3, 1.3, "C_h=C_c"), (1.6, 1.0, "C_h>C_c")]
        g = VGroup()
        for i, (ch, cc, lab) in enumerate(cases):
            th, tc, *_ = exchanger(100, 20, ch, cc, 1.6, True)
            ax = Axes(x_range=[0, 1, 1], y_range=[0, 110, 50], x_length=3.7, y_length=3.0, tips=False,
                      axis_config=dict(color=GREY_C, include_ticks=False)).move_to([(i - 1) * 4.5, 0.0, 0])
            cur = VGroup(ax.plot(th, x_range=[0, 1, 0.01], color=HOT, stroke_width=5),
                         ax.plot(tc, x_range=[0, 1, 0.01], color=COLD, stroke_width=5))
            t = tex(lab, 34, GOLD).next_to(ax, UP, buff=0.3)
            g.add(VGroup(ax, cur, t))
        for p in g:
            self.play(Create(p[0]), FadeIn(p[2]), run_time=0.6)
            self.play(Create(p[1]), run_time=1.2)
        self.say("热容量小的流体温度变化大，曲线更陡；两者相等时是两条平行直线")
        self.say("所以“逆流曲线一定下凹”是错的 —— 2024–2025 卷简答题", 2.5)
        self.summary([
            "进出口温度相同时，逆流平均温差大，同面积换热量大",
            "逆流冷流体出口可以高于热流体出口，顺流不行",
            "逆流缺点：热流体进口与冷流体出口同端，该端壁温最高",
            "Δt_m 用对数平均；一侧相变时顺流、逆流没有区别",
            "逆流曲线弯向取决于 C_h 与 C_c 谁大，C 相等时为平行直线",
        ])
