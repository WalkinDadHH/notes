# 传热学（甲）

!!! note "课程信息"
    - **使用教材**：《传热学（第 6 版）》陶文铨主编（第四版杨世铭、陶文铨编著）
    - **考核方式**：期末，题型约 12 道填空（24 分）+ 8 道简答（40 分）+ 3 道计算（36 分）
    - **任课教师 / 学分**：待补

传热学讲热量是怎么从高温处传到低温处的：导热、对流、辐射三种基本方式，以及它们合在一起时的传热过程和换热器计算。

这份讲义是自用的期末复习稿，按往年真题和作业的考法来整理，每章尽量带上作业题、真题和必要的推导。

---

## 考纲说明

!!! info "哪些不考"
    - **老师明确说不考**：3.4、6.3、6.5、6.6、第 11 章、第 12 章。
    - **前人整理的“大概不考”**：一大批小节，各章开头会写明。这是个人判断，不是官方说法，只作取舍参考。
    - **带括号的例外**：比如 2.4.2 只考等截面直肋的效率和肋面总效率、10.4.3.3 只考 NTU 定义，这些括号里的内容仍要掌握。

!!! tip "往年题的规律"
    - **计算题**每年三类：集总参数法或非稳态导热、逆流换热器求面积或管长、辐射网络。
    - **简答题**偏概念和生活现象：保温与肋片、热电偶、冷热感、起雾、保暖内衣、强化或削弱传热。

---

## 章节概览

| 章节 | 标题 | 状态 |
|------|------|------|
| 第一章 | 热量传递的基本方式及传热过程 | 🚧 作业已转录 |
| 第二章 | 导热的理论基础及稳态导热计算 | 🚧 笔记和作业已转录 |
| 第三章 | 非稳态导热的计算 | 🚧 笔记和作业已转录 |
| 第四章 | 导热问题的数值解法 | 🚧 笔记和作业已转录 |
| 第五章 | 对流传热的理论基础 | 🚧 笔记和作业已整理 |
| 第六章 | 单相对流传热的实验关联式 | 🚧 笔记和作业已整理 |
| 第七章 | 相变对流传热的计算 | 🚧 笔记和作业已整理 |
| 第八章 | 热辐射基本定律和物体的辐射特性 | 🚧 |
| 第九章 | 辐射传热的计算 | 🚧 |
| 第十章 | 传热过程分析与换热器的热计算 | 🚧 |
| 第十一章 | 传质学简介 | 🚧 |
| 第十二章 | 传热学专题及近期进展 | 🚧 |

!!! warning "施工中"
    全部章节正在整理中，先转录作业和真题，再补推导和讲解。

---

## 第一章 · 热量传递的基本方式及传热过程

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span></div>

!!! info "章节概览"
    导热、对流、辐射三种基本方式，传热过程与总传热系数。1.4–1.7 前人整理为不考。

!!! warning "施工中"
    正文讲解还没写，目前先转录了作业和考研真题，来源是笔记扫描件，原样转录，括号里的“批注”是原笔记的红笔标注。

### 作业与真题

!!! note "【1-3】（东南大学 2002 年考研试题）名词解释：对流传热"
    工程上，把流体流过一个物体表面时流体与物体表面间的热量传递过程称为对流传热。

    批注：对流传热是流体与固体表面之间的传热；热对流是流体与流体之间、因宏观运动产生的热量传递。

!!! note "【1-4】（东南大学 2002 年考研试题）名词解释：传热系数"
    传热系数在数值上等于冷、热流体间温差 $\Delta t=1\,^\circ\mathrm{C}$、传热面积 $A=1\,\mathrm{m^2}$ 时热流量的值。它表征传热过程强烈程度。

!!! note "【1-5】（东南大学 2000 年考研试题）解释以下现象：某办公室由中央空调系统维持室内恒温，人们注意到尽管冬夏两季室内都是 20℃，但感觉却不同。"
    这是因为冬夏两季室外温度不同，在对流传热的作用下，导致冬夏两季墙壁的温度是不同的。考虑辐射传热，人体与墙壁之间进行辐射传热。由于冬天的壁温较低，所以冬天人体与墙壁之间的辐射传热量更大。所以尽管冬夏两季室内都是 20℃，但人的感觉是不一样的。

    批注：同温不同感 → 墙壁辐射传热。

!!! note "例 1-2  冬天，在相同的室外温度条件下，为什么有风比无风时感到更冷些？"
    假定人体表面温度相同时，人体的散热在有风时相当于强制对流换热，而在无风时属自然对流换热（不考虑热辐射或假定辐射换热量相同时）。而空气的强制对流换热强度要比自然对流强烈。因而在有风时从人体带走的热量更多，所以感到更冷一些。

    **讨论**：读者应注意的是，人对冷暖感觉的衡量指标是散热量的大小而不是温度的高低，即当人体散热量低时感到热，散热量高时感到冷。经验告诉我们，当人的皮肤散热热流为 $58\ \mathrm{W/m^2}$ 时感到热，为 $232\ \mathrm{W/m^2}$ 时感到舒服，为 $696\ \mathrm{W/m^2}$ 时感到凉快，而大于 $928\ \mathrm{W/m^2}$ 时感到冷。

!!! note "例 1-4  利用同一冰箱储存相同的物质时，试问结霜的冰箱耗电量大还是未结霜的冰箱耗电量大？"
    当其他条件相同时，冰箱的结霜相当于在冰箱蒸发器和冰箱冷冻室（或冷藏室）之间增加了一个附加热阻，因此，要达到相同的制冷室温度，必然要求蒸发器处于更低的温度。所以，结霜的冰箱耗电量更大。

!!! note "例 1-5  有人将一碗热稀饭置于一盆凉水中进行冷却。为使稀饭凉得更快一些，你认为他应该搅拌碗中的稀饭还是盆中的凉水？为什么？"
    从稀饭到凉水是一个传热过程。显然，稀饭和水的换热在不搅动时属自然对流。而稀饭的换热比水要差。因此，要强化传热增加散热量，应该用搅拌的方式强化稀饭侧的传热。

    批注：搅动稀饭 → 强制对流。

!!! note "例 1-7  冬季晴朗的夜晚，测得室外空气温度 $T_a$ 高于 0℃，有人却发现地面上结有一层薄冰，试解释原因（若不考虑水表面的蒸发）。"
    如图 1-3 所示。假定地面温度为 $T_e$，太空温度为 $T_{\mathrm{sky}}$，设过程已达稳态，空气与地面的表面传热系数为 $h$，地球表面近似看成温度为 $T_e$ 的黑体，太空可看成温度为 $T_{\mathrm{sky}}$ 的黑体，则由热平衡：

    $$
    h\,(T_a-T_e)=\sigma\,(T_e^4-T_{\mathrm{sky}}^4)
    $$

    由于 $T_a>0\,^\circ\mathrm{C}$，而 $T_{\mathrm{sky}}<0\,^\circ\mathrm{C}$，因此，地球表面温度 $T_e$ 有可能低于 0℃，即有可能结冰。

    批注：热量路径是 空气（气温）→ 地表 → 太空；没零下但结霜。

!!! note "【1-9】（浙江大学 2006 年考研试题）已知一个换热过程的温压为 100℃，热流量为 10 kW，则其热阻为＿＿。"
    **答案**：$0.01\ \mathrm{K/W}$

    **解析**：设热阻为 $R$，则根据传热方程式可知

    $$
    \Phi=\frac{\Delta t}{R}
    $$

    把 $\Delta t=100\,^\circ\mathrm{C}$、$\Phi=10\ \mathrm{kW}$ 代入上式，可得热阻为 $R=0.01\ \mathrm{K/W}$。

!!! note "【1-10】（浙江大学 2006 年考研试题）在一维稳态传热过程中，每一个换热环节的热阻分别为 0.01 K/W、5 K/W、100 K/W，则热阻为＿＿的换热环节上采取强化传热措施效果最好。"
    **答案**：$100\ \mathrm{K/W}$

    **解析**：热阻为 $100\ \mathrm{K/W}$ 的换热环节在总热阻中占主导地位，它具有改变总热阻的最大潜力。因此在热阻为 $100\ \mathrm{K/W}$ 的换热环节上采取强化传热措施效果最好。

!!! note "【1-13】（重庆大学 2005 年考研试题）“对流传热”是否是基本的传热方式，它与“热对流”有何本质上的区别？解释这两种现象并作比较。"
    对流传热不是基本的传热方式。它是流体与相互接触的固体表面之间的热能传递现象，是导热和热对流这两种基本传热方式共同作用的结果；而热对流是由于流体的宏观运动使不同温度的流体相对位移而产生的热能传递现象，热对流只发生在流体之中，并伴随有微观粒子热运动而产生的导热。

    批注：对流传热：流 ↔ 固；热对流：流 ↔ 流。

!!! note "【1-20】（国防科技大学 2004 年考研试题）无限大平壁的壁厚 $\delta$ 及两侧表面的温度 $t_1$、$t_2$ 均已知，材料的导热系数对温度的依变关系为 $k=k_0(1+\beta t^2)$，式中 $k_0$ 和 $\beta$ 均为常数值。请导出平壁导热热流密度的计算式。"
    根据傅里叶定律，热流密度的表达式为：

    $$
    q=-k\frac{\mathrm{d}t}{\mathrm{d}x}
    $$

    等式两边同乘 $\mathrm{d}x$，并且积分可得：

    $$
    \int_0^{\delta}q\,\mathrm{d}x=\int_{t_1}^{t_2}-k\,\mathrm{d}t
    $$

    把 $k=k_0(1+\beta t^2)$ 代入上式，可得：

    $$
    \int_0^{\delta}q\,\mathrm{d}x=\int_{t_1}^{t_2}-k_0(1+\beta t^2)\,\mathrm{d}t
    $$

    计算整理可得平壁导热热流密度的计算式为：

    $$
    q=-\frac{k_0}{\delta}\left[(t_2-t_1)+\frac{1}{3}\beta\,(t_2^3-t_1^3)\right]
    $$

---

## 第二章 · 导热的理论基础及稳态导热计算

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span></div>

!!! info "章节概览"
    傅里叶定律、导热微分方程、一维稳态导热、肋片。2.2.5、2.4.3、2.6 等前人整理为不考。

!!! warning "施工中"
    正文讲解还没写，目前先转录了笔记扫描件里的理论要点、推导、作业和考研真题，原样转录，题号和出处沿用笔记；标“补算”“核对”的是转录时补充的内容。

### 傅里叶定律与导热微分方程

!!! definition "傅里叶定律"

    $$
    \boldsymbol{q}=\frac{\Phi}{A}=-\lambda\,\mathrm{grad}\,t=-\lambda\frac{\partial t}{\partial n}\boldsymbol{n}\ \ (\mathrm{W/m^2}),\qquad
    \Phi=-\lambda A\,\mathrm{grad}\,t=-\lambda A\frac{\partial t}{\partial n}\boldsymbol{n}\ \ (\mathrm{W})
    $$

    - 负号表示热量传递指向温度降低的方向；$\boldsymbol{n}$ 是通过该点的等温线上法向单位矢量，指向温度升高的方向。
    - 热流方向总是与等温线（面）垂直。
    - 导热系数 $\lambda=\dfrac{|\boldsymbol{q}|}{\left|\dfrac{\partial t}{\partial n}\boldsymbol{n}\right|}$，单位 $\mathrm{W/(m\cdot K)}$。
    - 热流密度矢量 $\boldsymbol{q}=q_x\boldsymbol{i}+q_y\boldsymbol{j}+q_z\boldsymbol{k}=-\lambda\nabla t=-\lambda\left(\dfrac{\partial t}{\partial x}\boldsymbol{i}+\dfrac{\partial t}{\partial y}\boldsymbol{j}+\dfrac{\partial t}{\partial z}\boldsymbol{k}\right)$，$\nabla t$ 即空间温度梯度。

!!! key-point "导热微分方程（直角坐标，常考推导）"
    利用能量守恒定律并借助傅里叶定律，对各向同性的导热物体：

    $$
    \rho c\frac{\partial t}{\partial\tau}=\frac{\partial}{\partial x}\left(\lambda\frac{\partial t}{\partial x}\right)+\frac{\partial}{\partial y}\left(\lambda\frac{\partial t}{\partial y}\right)+\frac{\partial}{\partial z}\left(\lambda\frac{\partial t}{\partial z}\right)+\dot{\Phi}
    $$

    ① 微元体热力学能的增量；② 导入微元体的净热流量（“导进”与“导出”之差）；③ 内热源的生成热（$\dot\Phi$ 单位 $\mathrm{W/m^3}$，产热为正，消耗为负）。

    - $\lambda=\text{const}$：$\rho c\dfrac{\partial t}{\partial\tau}=\lambda\left(\dfrac{\partial^2 t}{\partial x^2}+\dfrac{\partial^2 t}{\partial y^2}+\dfrac{\partial^2 t}{\partial z^2}\right)+\dot\Phi$，即 $\dfrac{\partial t}{\partial\tau}=a\nabla^2 t+\dfrac{\dot\Phi}{\rho c}$。
    - 常物性、稳态（$\partial t/\partial\tau=0$）、无内热源，得拉普拉斯方程：$\dfrac{\partial^2 t}{\partial x^2}+\dfrac{\partial^2 t}{\partial y^2}+\dfrac{\partial^2 t}{\partial z^2}=0$。

!!! note "推导：直角坐标下的微元体能量守恒"
    取微元体 $\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$，x 方向导入、导出的热流量：

    $$
    \Phi_x=-\lambda\frac{\partial t}{\partial x}\mathrm{d}y\,\mathrm{d}z,\qquad
    \Phi_{x+\mathrm{d}x}=\Phi_x+\frac{\partial\Phi_x}{\partial x}\mathrm{d}x=\Phi_x+\frac{\partial}{\partial x}\left[-\lambda\frac{\partial t}{\partial x}\mathrm{d}y\,\mathrm{d}z\right]\mathrm{d}x
    $$

    所以

    $$
    \Phi_x-\Phi_{x+\mathrm{d}x}=\frac{\partial}{\partial x}\left(\lambda\frac{\partial t}{\partial x}\right)\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z
    $$

    对 $y$、$z$ 方向同理。能量守恒（热力学能增量 = 内热源产热 + 各方向净导入热量）：

    $$
    \rho c\frac{\partial t}{\partial\tau}\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\dot\Phi\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\sum_{x,y,z}\left(\Phi_i-\Phi_{i+\mathrm{d}i}\right)
    $$

    两边除以微元体积即得导热微分方程。

!!! definition "热扩散率"

    $$
    a=\frac{\lambda}{\rho c}\quad(\text{热扩散率，也叫导温系数})
    $$

    - $\lambda$ 越大，在相同温度梯度下可以传导更多的热量。
    - $\rho c$ 是单位体积的物体温度升高 1℃ 所需的热量。$\rho c$ 越小，温度升高 1℃ 所吸收的热量越少，剩下更多的热量继续向物体内部传递，使物体内各点的温度更快随界面温度的升高而升高。
    - 所以 $a$ 越大，表示内部各点温度趋于一致的能力越大；$a$ 越大，表示物体中温度变化传播得越迅速。**$a$ 是材料传播温度变化能力大小的指标。**

!!! note "圆柱坐标与球坐标的导热微分方程（推导思路同上）"
    圆柱坐标 $(r,\varphi,z)$：

    $$
    \rho c\frac{\partial t}{\partial\tau}=\frac{1}{r}\frac{\partial}{\partial r}\left(\lambda r\frac{\partial t}{\partial r}\right)+\frac{1}{r^2}\frac{\partial}{\partial\varphi}\left(\lambda\frac{\partial t}{\partial\varphi}\right)+\frac{\partial}{\partial z}\left(\lambda\frac{\partial t}{\partial z}\right)+\dot\Phi
    $$

    推导中三个方向的热流量为：$\Phi_r=-\lambda\dfrac{\partial t}{\partial r}\,r\,\mathrm{d}\varphi\,\mathrm{d}z$，$\Phi_\varphi=-\lambda\dfrac{1}{r}\dfrac{\partial t}{\partial\varphi}\mathrm{d}r\,\mathrm{d}z$，$\Phi_z=-\lambda\dfrac{\partial t}{\partial z}\,r\,\mathrm{d}r\,\mathrm{d}\varphi$，微元体积 $r\,\mathrm{d}r\,\mathrm{d}\varphi\,\mathrm{d}z$。

    球坐标 $(r,\theta,\varphi)$：

    $$
    \rho c\frac{\partial t}{\partial\tau}=\frac{1}{r^2}\frac{\partial}{\partial r}\left(\lambda r^2\frac{\partial t}{\partial r}\right)+\frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\lambda\sin\theta\frac{\partial t}{\partial\theta}\right)+\frac{1}{r^2\sin^2\theta}\frac{\partial}{\partial\varphi}\left(\lambda\frac{\partial t}{\partial\varphi}\right)+\dot\Phi
    $$

!!! tip "四类边界条件"
    - Ⅰ 类：边界温度 $t_w=\text{const}$
    - Ⅱ 类：边界热流密度 $q_w=\text{const}$
    - Ⅲ 类：给定与周围流体的 $h$、$t_f$：$h(t_w-t_f)=-\lambda\left(\dfrac{\partial t}{\partial n}\right)_w$
    - Ⅳ 类（界面连续条件）：$t_1=t_2$，$\lambda_1\dfrac{\partial t_1}{\partial n}=\lambda_2\dfrac{\partial t_2}{\partial n}$

### 一维稳态导热

!!! key-point "单层平壁（无内热源、常物性）"
    $\dfrac{\mathrm{d}^2 t}{\mathrm{d}x^2}=0\Rightarrow t=c_1x+c_2$。边界 $x=0,\ t=t_1$；$x=\delta,\ t=t_2$，得

    $$
    t=\frac{t_2-t_1}{\delta}x+t_1,\qquad q=-\lambda\frac{\mathrm{d}t}{\mathrm{d}x}=\frac{\lambda(t_1-t_2)}{\delta},\qquad \Phi=\frac{\Delta t}{R}
    $$

    导热热阻 $R=\dfrac{\delta}{A\lambda}$，单位面积热阻 $r=\dfrac{\delta}{\lambda}$。

!!! key-point "多层平壁（层间接触良好，忽略接触热阻）"

    $$
    \Phi=\frac{t_1-t_{n+1}}{\sum_{i=1}^{n}\dfrac{\delta_i}{\lambda_iA}}\ \ (\text{总热阻，K/W}),\qquad
    q=\frac{t_1-t_{n+1}}{\sum_{i=1}^{n}\dfrac{\delta_i}{\lambda_i}}\ \ (\text{单位面积热阻})
    $$

!!! key-point "圆筒壁（无内热源、常物性、一维）"
    微分方程 $\dfrac{\mathrm{d}}{\mathrm{d}r}\left(r\dfrac{\mathrm{d}t}{\mathrm{d}r}\right)=0$，得 $\dfrac{\mathrm{d}t}{\mathrm{d}r}=\dfrac{c}{r}$，$t=c\ln r+k$。边界 $r=r_1,\ t=t_1$；$r=r_2,\ t=t_2$，解出 $c=\dfrac{t_2-t_1}{\ln(r_2/r_1)}$，

    $$
    q=-\lambda\frac{\mathrm{d}t}{\mathrm{d}r}=\frac{\lambda(t_1-t_2)}{r\ln(r_2/r_1)},\qquad
    \Phi=qA=q\cdot2\pi rl=\frac{2\pi\lambda l(t_1-t_2)}{\ln(r_2/r_1)}
    $$

    导热热阻 $R=\dfrac{\ln(d_2/d_1)}{2\pi\lambda l}=\dfrac{\ln(r_2/r_1)}{2\pi\lambda l}$。

    - 圆柱半径 $r$ 增大，$q$ 越来越小；但面积增大，总热流量 $\Phi=qA$ 不变。
    - 因为 $\Phi=-\lambda A\dfrac{\mathrm{d}t}{\mathrm{d}r}=\text{const}$，半径越大、面积越大，则 $\left|\dfrac{\mathrm{d}t}{\mathrm{d}r}\right|$ 越小，即曲线的斜率在半径越大的地方越小。**这种分析曲线凹向的方法后面还会出现，要掌握。**
    - 多层圆筒壁：$\Phi=\dfrac{2\pi l(t_1-t_4)}{\dfrac{\ln(r_2/r_1)}{\lambda_1}+\dfrac{\ln(r_3/r_2)}{\lambda_2}+\dfrac{\ln(r_4/r_3)}{\lambda_3}}$

!!! key-point "球壳"
    $\Phi=-\lambda A\dfrac{\mathrm{d}t}{\mathrm{d}r}=-\lambda\cdot4\pi r^2\dfrac{\mathrm{d}t}{\mathrm{d}r}=\text{const}$，分离变量积分：$\Phi\displaystyle\int_{r_1}^{r_2}\frac{\mathrm{d}r}{4\pi r^2}=-\lambda\int_{t_1}^{t_2}\mathrm{d}t$，

    $$
    \Phi=\frac{4\pi\lambda(t_1-t_2)}{\dfrac{1}{r_1}-\dfrac{1}{r_2}},\qquad R=\frac{\dfrac{1}{r_1}-\dfrac{1}{r_2}}{4\pi\lambda}
    $$

!!! key-point "变截面或变导热系数的一维问题"
    直接对傅里叶定律积分：$\Phi=-A\lambda(t)\dfrac{\mathrm{d}t}{\mathrm{d}x}$，分离变量 $\Phi\displaystyle\int_{x_1}^{x_2}\frac{\mathrm{d}x}{A}=-\int_{t_1}^{t_2}\lambda(t)\,\mathrm{d}t$。两边乘以 $(t_2-t_1)/(t_2-t_1)$，把 $\lambda(t)$ 的积分平均值记为 $\bar\lambda$：

    $$
    \Phi=\frac{\bar\lambda\,(t_1-t_2)}{\displaystyle\int_{x_1}^{x_2}\frac{\mathrm{d}x}{A}}
    $$

    - 对球：$\Phi=\dfrac{\bar\lambda(t_1-t_2)}{\int_{r_1}^{r_2}\frac{\mathrm{d}r}{4\pi r^2}}=\dfrac{4\pi\bar\lambda(t_1-t_2)}{\frac{1}{r_1}-\frac{1}{r_2}}$；对柱：$\Phi=\dfrac{\bar\lambda(t_1-t_2)}{\int_{r_1}^{r_2}\frac{\mathrm{d}r}{2\pi rl}}=\dfrac{2\pi l\bar\lambda(t_1-t_2)}{\ln\frac{r_2}{r_1}}$。
    - 对 $\lambda=\lambda_0(1+bt)$：$\bar\lambda=\lambda\left(\dfrac{t_1+t_2}{2}\right)=\lambda_0\left(1+b\dfrac{t_1+t_2}{2}\right)$，即取算术平均温度下的值。
    - $\lambda=\lambda_0(1+bt)$ 时，平壁内温度分布的凹向：$\Phi=\text{const}=-A\lambda(t)\dfrac{\mathrm{d}t}{\mathrm{d}x}$。$b>0$ 时，$x\uparrow$、$t\downarrow$、$\lambda\downarrow$，所以 $\left|\dfrac{\mathrm{d}t}{\mathrm{d}x}\right|\uparrow$（越往后越陡）；$b<0$ 时，$x\uparrow$、$t\downarrow$、$\lambda\uparrow$，所以 $\left|\dfrac{\mathrm{d}t}{\mathrm{d}x}\right|\downarrow$。（原书图中 $b>0,=0,<0$ 分别对应曲线 ③、②、①。）

!!! key-point "有内热源的一维导热"
    **平壁**（对称面 $x=0$ 绝热，$x=\delta$ 处对流）：$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$，边界 $x=0,\ \dfrac{\mathrm{d}t}{\mathrm{d}x}=0$；$x=\delta,\ -\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}=h(t-t_f)$（即 $\dot\Phi\delta=h(t_w-t_f)$）。

    $$
    t=\frac{\dot\Phi}{2\lambda}(\delta^2-x^2)+\frac{\dot\Phi\delta}{h}+t_f,\qquad q=-\lambda\frac{\mathrm{d}t}{\mathrm{d}x}=\dot\Phi x
    $$

    壁温 $t_w=t_f+\dfrac{\dot\Phi\delta}{h}$。与无内热源比较：① 无内热源的平壁温度成线性分布，有内热源的成抛物线分布；② 无内热源时通过任意断面的热流密度相等，有内热源时热流密度不等，$q=\dot\Phi x$ 不是常数。

    **圆柱 + 内热源**：$\dfrac{1}{r}\dfrac{\mathrm{d}}{\mathrm{d}r}\left(r\dfrac{\mathrm{d}t}{\mathrm{d}r}\right)+\dfrac{\dot\Phi}{\lambda}=0$，边界 $r=0,\ \dfrac{\mathrm{d}t}{\mathrm{d}r}=0$；$r=r_1,\ t=t_1$，

    $$
    t=\frac{\dot\Phi}{4\lambda}(r_1^2-r^2)+t_1,\qquad t_{\max}=t_1+\frac{\dot\Phi r_1^2}{4\lambda}\ \ (\text{圆心})
    $$

### 肋片导热

!!! note "等截面直肋的推导"
    肋根温度 $t_0$，周围流体温度 $t_\infty$（$t_0>t_\infty$），肋片与环境的复合表面传热系数为 $h$，肋高 $H$，参与换热的截面周长为 $P$，截面积 $A_c$，肋端绝热。

    **肋片方程**：$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$。把表面散热视为负内热源：

    $$
    \Phi_s=P\,\mathrm{d}x\,h\,(t-t_\infty),\qquad \dot\Phi=\frac{-\Phi_s}{A_c\,\mathrm{d}x}=-\frac{hP(t-t_\infty)}{A_c}
    \ \Rightarrow\ \frac{\mathrm{d}^2t}{\mathrm{d}x^2}=\frac{hP(t-t_\infty)}{\lambda A_c}
    $$

    令过余温度 $\theta=t-t_\infty$，$m=\sqrt{\dfrac{hP}{\lambda A_c}}$：$\dfrac{\mathrm{d}^2\theta}{\mathrm{d}x^2}=m^2\theta$，边界 $x=0,\ \theta=\theta_0=t_0-t_\infty$；$x=H,\ \dfrac{\mathrm{d}\theta}{\mathrm{d}x}=0$，

    $$
    \theta=c_1e^{mx}+c_2e^{-mx}\ \Rightarrow\ \theta=\theta_0\frac{\mathrm{ch}\left[m(x-H)\right]}{\mathrm{ch}(mH)},\qquad \theta_H=\frac{\theta_0}{\mathrm{ch}(mH)}\ \ (\text{肋端})
    $$

    肋端散入外界的全部热流量（$x=0$ 处）：

    $$
    \Phi_{x=0}=-\lambda A_c\left(\frac{\mathrm{d}\theta}{\mathrm{d}x}\right)_{x=0}=\frac{hP}{m}\theta_0\,\mathrm{th}(mH)=\sqrt{hP\lambda A_c}\,\theta_0\,\mathrm{th}(mH)
    $$

    若肋端面散热，则用假想高度 $H'=H+\dfrac{\delta}{2}$（一般 $H'=H+\dfrac{A_c}{P}$）代替 $H$。

!!! key-point "肋效率"
    定义：$\eta_f=\dfrac{\text{肋表面的实际散热量}}{\text{假设整个肋表面处于肋基温度时的散热量}}$。对等截面直肋：

    $$
    \eta_f=\frac{\dfrac{hP}{m}\theta_0\,\mathrm{th}(mH)}{hPH\theta_0}=\frac{\mathrm{th}(mH)}{mH}
    $$

    对直肋，$l\gg\delta$，取单位长度研究，$P=2$（单位长度周界），于是 $mH=\sqrt{\dfrac{hP}{\lambda A_c}}H=\sqrt{\dfrac{2h}{\lambda\delta}}H$。

    $\mathrm{th}(mH)$ 在 0~1 之间变化，因而当 $mH$ 越大，肋效率 $\eta_f$ 下降。
    
    ① 肋高 $H\uparrow$ ⇒ $mH\uparrow$ ⇒ $\eta_f\downarrow$，肋高并不是越高越好。
    ② 导热系数 $\lambda\uparrow$ ⇒ $mH\downarrow$ ⇒ $\eta_f\uparrow$（相当于增加图中阴影部分的面积）。
    ③ 肋厚 $\delta\uparrow$ 与增大 $\lambda$ 的效果一样，使 $\eta_f\uparrow$。
    增加 $\lambda$ 和 $\delta$ 使肋表面沿肋高方向的温度更接近肋根温度，肋高方向的导热热阻减小，温度降低减小，所以肋效率增加。如何合理选择肋片的高度、厚度、间距和材料，应从总散热效果来评定。

!!! key-point "肋面总效率与肋片换热量的计算"
    肋壁总面积 $A_0=A_f+A_r$（$A_f$ 为肋片表面积，$A_r$ 为肋间根部面积）：

    $$
    \Phi=A_rh(t_0-t_f)+\eta_fA_fh(t_0-t_f)=h(t_0-t_f)(A_r+\eta_fA_f)=A_0h(t_0-t_f)\eta_0,\qquad
    \eta_0=\frac{A_r+\eta_fA_f}{A_r+A_f}>\eta_f
    $$

    **肋片换热量的计算三步**：① 根据已知参数计算肋效率 $\eta_f$；② 假定肋表面温度与肋基温度相等，计算理想换热量 $\Phi_{\text{理}}$；③ 由定义 $\Phi=\eta_f\Phi_{\text{理}}$ 计算实际换热量。

### 作业与真题

!!! note "【2-1】（华中科技大学 2006 年考研试题）写出肋效率 $\eta_f$ 的定义。对于等截面直肋，肋效率受哪些因素影响？"
    肋效率 $\eta_f$ 的定义：肋表面的实际散热量与假设整个肋表面处于肋基温度时的散热量的比值。对于等截面直肋，$\eta_f=\dfrac{\mathrm{th}(mH)}{mH}$，其中 $m=\sqrt{\dfrac{hP}{\lambda A_c}}$，影响因素：材料的导热系数 $\lambda$；肋表面的换热系数 $h$；肋片高度等尺寸因素。

!!! note "【2-2】（华中科技大学 2005 年考研试题）试说明推导导热微分方程所依据的基本定律。"
    能量守恒定律和傅里叶定律。

!!! note "【2-3】（华中科技大学 2005 年考研试题）导热系数和热扩散系数各自从什么公式产生？它们各反映了物质的什么特性？并指出它们的差异。"
    导热系数是从傅里叶定律定义出来的一个物性量，它反映了物质的导热性能；热扩散系数是从导热微分方程式定义出来的一个物性量，它反映了物质的热量扩散性能，也就是热流在物体内的渗透的快慢程度。两者的差异在于前者是导热过程的静态特性量，而后者则是导热过程的动态特性量，因而扩散系数反映的是非稳态导热过程的特征。

!!! note "【2-4】（华中科技大学 2004 年考研试题）在圆管外表加装肋片，就一定能够增强传热吗？为什么？"
    不一定。因为加装肋片会增大流动阻力，对于不同流体，其综合影响不一定增强传热。

!!! note "【2-5】（华中科技大学 2004 年考研试题）一厚度为 10 mm、导热系数为 50 W/(m·K) 的不锈钢板，两端维持固定温度 50℃，已知钢板两端之间的距离为 20 cm，在垂直纸面方向很长。钢板上表面绝热，下表面有 20℃ 的空气缓慢流动，对流表面传热系数为 32 W/(m²·K)。试写出此钢板的导热微分方程，求解所导出的方程得出温度分布，并求出钢板中心的温度值。双曲函数的相关数值如教材表 2-1 所示。"
    由于对称性，此问题等效为原厚度两倍、长度一半的肋片问题。取肋高 $H=0.1\ \mathrm{m}$，$\delta=0.01\ \mathrm{m}$，$t_f=20\,^\circ\mathrm{C}$，$t_w=50\,^\circ\mathrm{C}$，$\lambda=50\ \mathrm{W/(m\cdot K)}$，$h=32\ \mathrm{W/(m^2\cdot K)}$。

    $\dfrac{P}{A_c}=\dfrac{2L+4\delta}{2L\delta}\ (L\to\infty)=\dfrac{1}{\delta}$。导热微分方程

    $$
    \frac{\mathrm{d}^2t}{\mathrm{d}x^2}+\frac{\dot\Phi}{\lambda}=0,\qquad \dot\Phi=\frac{-\Phi_s}{A_c\,\mathrm{d}x},\ \Phi_s=P\,\mathrm{d}x\,h(t-t_f)
    \ \Rightarrow\ \frac{\mathrm{d}^2\theta}{\mathrm{d}x^2}=\frac{h}{\lambda\delta}\theta=m^2\theta
    $$

    $m=\sqrt{\dfrac{h}{\lambda\delta}}$，$\theta_0=t_w-t_f=30\,^\circ\mathrm{C}$，$mH=0.1\times\sqrt{\dfrac{32}{50\times0.01}}=0.8$。温度分布 $\theta=\theta_0\dfrac{\mathrm{ch}[m(x-H)]}{\mathrm{ch}(mH)}$。板中心即肋端：

    $$
    \theta_H=\frac{\theta_0}{\mathrm{ch}(mH)}=\frac{30\,^\circ\mathrm{C}}{\mathrm{ch}(0.8)}=22.39\,^\circ\mathrm{C}
    $$

    （原笔记结果为 22.39℃；用 $\mathrm{ch}(0.8)\approx1.3374$ 重算约为 22.4℃，板中心温度 $t=t_f+\theta_H\approx42.4\,^\circ\mathrm{C}$。）

!!! note "【2-6】（西安交通大学 2005 年考研试题）常物性、无内热源的稳态导热方程 $\nabla^2t=0$ 中不包含任何物性量，这是否说明导热物体中的温度分布与导热物体的物性无关，为什么？"
    常物性、无内热源的导热微分方程公式是导热微分方程的一般形式的简化结果，公式中只有在物体的导热率为常数时，才能简化为 $\nabla^2t=0$。若导热系数不为常数，则上式便不成立。故上式不能说明物体中的温度分布与物性无关。

    批注：可能 $\lambda=\lambda(t)$，此时方程是 $\dfrac{\mathrm{d}}{\mathrm{d}x}\left(\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}\right)$ 的形式。

!!! note "【2-7】（西安交通大学 2004 年考研试题）定性绘出稳态导热条件下所示物体内的温度分布并说明理由。设物体导热系数 $\lambda$ 为常数。（图：截面积沿 $x$ 增大的绝热侧面物体，左端 $T_1$、右端 $T_2$，$T_1>T_2$。）"
    $\Phi=-\lambda A(x)\dfrac{\mathrm{d}t}{\mathrm{d}x}=\text{const}$，$A(x)\uparrow$，所以 $\left|\dfrac{\mathrm{d}t}{\mathrm{d}x}\right|\downarrow$：温度曲线从左到右越来越平缓。

!!! note "【2-8】（西安交通大学 2003 年考研试题）用套管式温度计测量管道中流体的温度，为减小测温误差。(1) 若有铜和不锈钢两种材料，用哪一种做套管好？为什么？(2) 将套管温度计安装在图中 ①、②、③ 哪个位置较好？为什么？"
    温度计套管产生误差的主要原因是由于沿着高（即套管长度方向）有热量导出和套管表面与流体之间存在换热热阻。因而要减小温度计套管的测温误差，可以选择导热系数小的材料，增加导热热阻，故选不锈钢。

    套管温度计安装在 ② 处比较好，因为流体在流过 ② 处时，由于离心力的作用，在横截面上产生了二次环流，增加了扰动，从而强化了换热，对应的 $h$ 增加，从而使测温误差减小。

!!! note "【2-11】（北京科技大学 2007 年考研试题）半径为 $r_s$ 的圆球，其热导率（导热系数）为 $\lambda$，单位体积热量为 $\dot\Phi$，浸在温度为 $t_f$ 的流体中，流体与球表面间的对流传热系数为 $h$。求稳态时圆球内的温度分布，并计算当 $r_s=0.1\ \mathrm{m}$，$\lambda=4.5\ \mathrm{W/(m\cdot K)}$，$\dot\Phi=5000\ \mathrm{W/m^3}$，$h=15\ \mathrm{W/(m^2\cdot K)}$，$t_f=20\,^\circ\mathrm{C}$ 时，球内的最高温度。"
    导热微分方程（球坐标，一维稳态）：

    $$
    \frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\left(\lambda r^2\frac{\mathrm{d}t}{\mathrm{d}r}\right)+\dot\Phi=0\ \Rightarrow\ \frac{\mathrm{d}}{\mathrm{d}r}\left(\lambda r^2\frac{\mathrm{d}t}{\mathrm{d}r}\right)=-\dot\Phi r^2
    $$

    边界：$r=r_s$ 时 $-\lambda\dfrac{\mathrm{d}t}{\mathrm{d}r}=h(t-t_f)$；$r=0$ 时 $\dfrac{\mathrm{d}t}{\mathrm{d}r}=0$。积分一次得 $\lambda r^2\dfrac{\mathrm{d}t}{\mathrm{d}r}=-\dfrac13\dot\Phi r^3+C_0$，$C_0=0$，故 $\dfrac{\mathrm{d}t}{\mathrm{d}r}=-\dfrac{\dot\Phi}{3\lambda}r$，再积分 $t=-\dfrac{\dot\Phi}{6\lambda}r^2+C_1$。代入 $r=r_s$ 的边界条件：

    $$
    \dot\Phi\frac{r_s}{3}=h\left(-\frac{\dot\Phi}{6\lambda}r_s^2+C_1-t_f\right)\ \Rightarrow\ C_1=\frac{\dot\Phi r_s}{3h}+\frac{\dot\Phi r_s^2}{6\lambda}+t_f
    $$

    $$
    t=\frac{\dot\Phi}{6\lambda}(r_s^2-r^2)+\frac{\dot\Phi r_s}{3h}+t_f
    $$

    最高温度在 $r=0$ 处。（也可由热平衡：$\dfrac43\pi r^3\dot\Phi=-\lambda\cdot4\pi r^2\dfrac{\mathrm{d}t}{\mathrm{d}r}$，体积法。）

    原笔记没有写出数值，补算：$t_{\max}=\dfrac{5000\times0.1^2}{6\times4.5}+\dfrac{5000\times0.1}{3\times15}+20\approx1.85+11.11+20\approx33.0\,^\circ\mathrm{C}$。

!!! note "【2-13】（上海交通大学 2002 年考研试题）厚 $\delta=10\ \mathrm{cm}$、内热源 $\dot\Phi=3\times10^4\ \mathrm{W/m^3}$ 的大平壁的一个表面 $x=0$ 为绝热面，另一个表面 $x=\delta$ 暴露于 $t_\infty=25\,^\circ\mathrm{C}$ 的空气之中。已知空气与壁面之间的对流传热系数 $h=50\ \mathrm{W/m^2}$，壁的导热系数 $\lambda=3\ \mathrm{W/(m\cdot K)}$。(1) 写出平壁的稳态导热微分方程及边界条件。(2) 计算最高壁温 $t_{\max}$。"
    (1) $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$，边界：$x=0,\ \dfrac{\mathrm{d}t}{\mathrm{d}x}=0$；$x=\delta,\ \dot\Phi\delta=h(t-t_\infty)$（含源的边界）。

    (2) $t=-\dfrac{\dot\Phi}{2\lambda}x^2+c_1x+c_2$，$c_1=0$；$-\dfrac{\dot\Phi}{2\lambda}\delta^2+c_2=t_\infty+\dfrac{\dot\Phi\delta}{h}$，所以

    $$
    t=\frac{\dot\Phi}{2\lambda}(\delta^2-x^2)+t_\infty+\frac{\dot\Phi\delta}{h}
    $$

    最高温度在 $x=0$：$t_{\max}=t_{x=0}=\dfrac{\dot\Phi\delta^2}{2\lambda}+t_\infty+\dfrac{\dot\Phi\delta}{h}=\dfrac{3\times10^4\times0.1^2}{2\times3}+25+\dfrac{3\times10^4\times0.1}{50}=50+25+60=135\,^\circ\mathrm{C}$（补算）。

!!! note "【2-14】（上海交通大学 2002 年考研试题）试导出具有内热源 $\dot\Phi$、变截面 $A(x)$、变导热系数 $\lambda(t)$、截面周长为 $P$ 的细杆状扩展体一维稳态导热问题的温度场微分方程式（不需展开和化简）。"
    取微元段 $\mathrm{d}x$。导入热 $\Phi_x=-\lambda(t)A(x)\dfrac{\mathrm{d}t}{\mathrm{d}x}$，导出热

    $$
    \Phi_{x+\mathrm{d}x}=-\left[\lambda(t)+\frac{\partial\lambda}{\partial t}\mathrm{d}t\right]\left[A(x)+\frac{\partial A}{\partial x}\mathrm{d}x\right]\frac{\mathrm{d}}{\mathrm{d}x}\left(t+\frac{\partial t}{\partial x}\mathrm{d}x\right)
    $$

    内热源生成热 $\Phi_r=\dot\Phi A(x)\,\mathrm{d}x$，表面换热量 $\Phi_s=P\,\mathrm{d}x\,h(t-t_\infty)$。由能量守恒，热平衡方程为

    $$
    \Phi_x-\Phi_{x+\mathrm{d}x}+\Phi_r-\Phi_s=0
    $$

!!! note "【2-15】（上海交通大学 2001 年考研试题）一长为 $L$ 的薄板，两端分别接于温度为 $T_1$ 与 $T_2$ 的墙壁上，板以对流方式将热量传给温度为 $T_\infty$ 的周围流体，假定 $T_1>T_2>T_\infty$，板与周围流体间的对流传热系数为 $h$，板的导热系数为 $\lambda$，板的横截面面积为 $A$，横截面的周长为 $P$，试推导出：① 板的温度分布；② 板的散热量。"
    把表面散热视为负内热源：$\Phi_s=P\,\mathrm{d}x\,h(t-t_\infty)$，$\dot\Phi=-\dfrac{\Phi_s}{A\,\mathrm{d}x}$，于是 $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}=\dfrac{hP}{\lambda A}(t-t_\infty)$。令 $\theta=t-t_\infty$，$m=\sqrt{\dfrac{hP}{\lambda A}}$：$\dfrac{\mathrm{d}^2\theta}{\mathrm{d}x^2}=m^2\theta$，边界 $x=0,\ \theta=\theta_1=T_1-T_\infty$；$x=L,\ \theta=\theta_2=T_2-T_\infty$。通解 $\theta=c_1e^{mx}+c_2e^{-mx}$，由边界条件

    $$
    c_1=\frac{\theta_2-\theta_1e^{-mL}}{e^{mL}-e^{-mL}},\qquad c_2=\frac{\theta_1e^{mL}-\theta_2}{e^{mL}-e^{-mL}}
    $$

    温度分布为

    $$
    \theta=\theta_2\frac{\mathrm{sh}(mx)}{\mathrm{sh}(mL)}+\theta_1\frac{\mathrm{sh}[m(L-x)]}{\mathrm{sh}(mL)}
    $$

    对上式求导：$\dfrac{\mathrm{d}\theta}{\mathrm{d}x}=m\theta_2\dfrac{\mathrm{ch}(mx)}{\mathrm{sh}(mL)}-m\theta_1\dfrac{\mathrm{ch}[m(L-x)]}{\mathrm{sh}(mL)}$。根据导热基本定律以及能量守恒可知，板的散热量为（从 $x=0$ 处进入、$x=L$ 处导出，两者之差即散到流体的热量）：

    $$
    \Phi=\lambda A\left(\frac{\mathrm{d}\theta}{\mathrm{d}x}\bigg|_{x=L}-\frac{\mathrm{d}\theta}{\mathrm{d}x}\bigg|_{x=0}\right)=\lambda Am(\theta_1+\theta_2)\frac{\mathrm{ch}(mL)-1}{\mathrm{sh}(mL)}
    $$

!!! note "【2-17】（上海交通大学 2000 年考研试题）有均匀内热源的无限大平板稳态导热的边界条件及温度分布如图 2-15 所示。(1) 画出 $q_1$ 及 $q_2$ 的方向。(2) 比较 $q_1$ 及 $q_2$ 的大小。(3) 比较 $h_1$ 及 $h_2$ 的大小（“比较”值 <、= 或 >）。"
    （图：抛物线形温度分布，最高点偏向左侧，左面 $h_1$、$t_{f1}$，右面 $h_2$、$t_{f2}=t_{f1}$。）

    (1) 热流由最高温度处向两侧流出：$q_1$ 向左，$q_2$ 向右。
    (2) $|q|=\lambda\left|\dfrac{\mathrm{d}t}{\mathrm{d}x}\right|$，看斜率：右侧更陡，所以 $q_2>q_1$。
    (3) 边界 $-\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}\Big|_w=h(t_w-t_f)$，两侧流体温度相同，$q_2>q_1$ 而壁温差也更大的一侧需比较，原笔记结论：$h_2>h_1$。

!!! note "【2-19】（东南大学 2002 年考研试题）名词解释：接触热阻"
    如图所示，两个名义上互相接触的固体表面，实际上接触仅发生在一些离散的面积元上，在未接触的界面之间的间隙中充满空气，热量将以导热的方式穿过这种气隙层。这种情况下与两固体表面真正完全接触相比，增加了附加的传热阻力，称为接触热阻。

    批注：接触面实际上在界面之间存在间隙，其中充满空气，在传热过程中作为附加热阻，增加传热阻力。

!!! note "【2-21】（东南大学 2002 年考研试题）一个厚度 7 cm 的平壁，一侧绝热，另一侧暴露于温度为 30℃ 的流体中，内热源 $\dot\Phi=0.3\times10^6\ \mathrm{W/m^3}$。对流换热表面的传热系数为 $450\ \mathrm{W/(m^2\cdot K)}$，平壁的导热系数为 $18\ \mathrm{W/(m\cdot K)}$。试确定平壁中的最高温度及其位置。"
    $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0\Rightarrow t=-\dfrac{\dot\Phi}{2\lambda}x^2+c_1x+c_2$。边界：$x=0,\ \dfrac{\mathrm{d}t}{\mathrm{d}x}=0$（绝热面）；$x=\delta,\ \dot\Phi\delta=h(t-t_f)$。得 $c_1=0$，$c_2=\dfrac{\dot\Phi\delta^2}{2\lambda}+\dfrac{\dot\Phi\delta}{h}+t_f$，

    $$
    t=\frac{\dot\Phi}{2\lambda}(\delta^2-x^2)+t_f+\frac{\dot\Phi\delta}{h}
    $$

    最高温度在绝热面 $x=0$ 处（补算）：$t_{\max}=\dfrac{0.3\times10^6\times0.07^2}{2\times18}+30+\dfrac{0.3\times10^6\times0.07}{450}\approx40.8+30+46.7\approx117.5\,^\circ\mathrm{C}$。

!!! note "【2-23】（东南大学 2000 年考研试题）半径为 $r_s$ 的圆球，其热导率为 $\lambda$，单位体积发热量为 $\dot\Phi$，浸在温度为 $t_f$ 的流体中，流体与球表面间的对流换热系数为 $h$。求稳态时：(1) 圆球内的温度分布；(2) 当 $r_s=0.1\ \mathrm{m}$，$\lambda=4.5\ \mathrm{W/(m\cdot K)}$，$\dot\Phi=5000\ \mathrm{W/m^3}$，$h=15\ \mathrm{W/(m^2\cdot K)}$，$t_f=20\,^\circ\mathrm{C}$ 时，球内的最高温度。"
    与【2-11】同一题。用体积法（热平衡）：半径 $r$ 内的发热量等于通过该球面的导热量，$\dfrac43\pi r^3\dot\Phi=-\lambda\cdot4\pi r^2\dfrac{\mathrm{d}t}{\mathrm{d}r}\Rightarrow-\dfrac13\dfrac{\dot\Phi}{\lambda}r=\dfrac{\mathrm{d}t}{\mathrm{d}r}\Rightarrow t=-\dfrac{\dot\Phi}{6\lambda}r^2+C$。边界 $r=r_s$：$\dot\Phi\cdot\dfrac43\pi r_s^3=h\cdot4\pi r_s^2(t_s-t_f)$，得 $t_s=\dfrac{\dot\Phi r_s}{3h}+t_f$，$C=\dfrac{\dot\Phi}{6\lambda}r_s^2+\dfrac{\dot\Phi r_s}{3h}+t_f$，

    $$
    t=\frac{\dot\Phi}{6\lambda}(r_s^2-r^2)+\frac{\dot\Phi r_s}{3h}+t_f
    $$

    数值结果见【2-11】，$t_{\max}\approx33.0\,^\circ\mathrm{C}$。

!!! note "【2-24】（东南大学 2000 年考研试题）一长为 $H$，宽为 $b$，厚度为 $\delta$ 的铝板水平放置（$b\gg\delta$），长度方向两端温度均为 $t_0$，底面绝热，周围空气的温度为 $t_f$，与铝板的对流换热系数为 $h$。设铝板的热导率为 $\lambda$，求铝板的温度分布。"
    模型：板中点两侧对称，等价于长 $H/2$、一端 $t_0$、另一端绝热的肋片。$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$，$\Phi_s=P\,\mathrm{d}x\,h(t-t_f)$，$\dot\Phi=\dfrac{-\Phi_s}{A\,\mathrm{d}x}$，$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}=\dfrac{hP}{\lambda A}(t-t_f)=\dfrac{h}{\lambda\delta}(t-t_f)$。令 $\theta=t-t_f$，$m=\sqrt{\dfrac{h}{\lambda\delta}}$，$\theta=c_1e^{mx}+c_2e^{-mx}$，边界 $x=0,\ \dfrac{\mathrm{d}\theta}{\mathrm{d}x}=0$（板中点）；$x=H/2,\ \theta=t_0-t_f$。得 $c_1=c_2=\dfrac{\theta_0}{e^{mH/2}+e^{-mH/2}}$，

    $$
    \theta=\theta_0\frac{\mathrm{ch}(mx)}{\mathrm{ch}(mH/2)},\qquad \theta_0=t_0-t_f
    $$

    （$x$ 从板中点量起。）

!!! note "【2-25】（浙江大学 2006 年考研试题）肋面总效率的数学表达式为＿＿。"
    $\eta_0=\dfrac{A_r+\eta_fA_f}{A_r+A_f}$，其中，$A_r$ 为两个肋片之间的根部表面积，$A_f$ 为肋片的表面积，$\eta_f$ 为肋效率。（$\eta_0>\eta_f$）

!!! note "【2-26】（浙江大学 2005 年考研试题）肋效率的定义是＿＿，当肋片高度为＿＿时肋效率 $\eta_f$ 达到 100%。"
    $\eta_f=\dfrac{\text{实际散热量}}{\text{假设整个肋表面处于肋基温度下的散热量}}$；肋高为零（$mH\to0$，$\dfrac{\mathrm{th}(mH)}{mH}\to1$）时。

!!! note "【2-27】（浙江大学 2005 年考研试题）如图 2-23 所示的双层平壁中的稳态温度分布判断两种材料的导热系数相对大小为＿＿。"
    $\lambda_A<\lambda_B$（$q=-\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}$ 相同，A 层温度曲线斜率更大，故 $\lambda_A$ 更小）。

!!! note "【2-28】（浙江大学 2004 年考研试题）导热微分方程的推导依据是＿＿和＿＿。直角坐标下＿＿维、非稳态、无内热源问题的导热微分方程可以表示成＿＿。"
    傅里叶定律和能量守恒定律；一维：$\rho c_p\dfrac{\partial t}{\partial\tau}=\dfrac{\partial}{\partial x}\left(\lambda\dfrac{\partial t}{\partial x}\right)$。

!!! note "【2-29】（浙江大学 2004 年考研试题）如果测得通过一块厚 50 mm 的大木板的热流密度为 $40\ \mathrm{W/m^2}$，木板两侧的表面温度分别为 40℃ 和 20℃，则该木板的导热系数为＿＿。若将加热热流密度提高到 $80\ \mathrm{W/m^2}$，该木板的一侧表面温度为 25℃，则另外一侧的表面温度应为＿＿。"
    $q=\lambda\dfrac{\Delta t}{\delta}$：$40=\lambda\dfrac{20}{0.05}\Rightarrow\lambda=0.1\ \mathrm{W/(m\cdot K)}$；$80=0.1\times\dfrac{\Delta t}{0.05}\Rightarrow\Delta t=40\,^\circ\mathrm{C}$，另一侧 $65\,^\circ\mathrm{C}$。

!!! note "【2-30】（浙江大学 2001 年考研试题）描述导热物体内部温度扯平能力的物性量叫＿＿，它由＿＿物性量决定，其定义式为＿＿。"
    热扩散率（导温系数）；物体的导热系数 $\lambda$、密度 $\rho$、比热容 $c$；$a=\dfrac{\lambda}{\rho c}$。

!!! note "【2-31】（浙江大学 2001 年考研试题）确定导热方程的定解条件中有边界条件，常用的有三种："
    第一类：规定了边界上的温度值，$t_w=\text{const}$；第二类：规定了边界上的热流密度值，$q_w=\text{const}$；第三类：规定了边界上物体与周围流体间的表面传热系数 $h$ 以及周围流体的温度 $t_f$，$-\lambda\dfrac{\partial t}{\partial n}=h(t_w-t_f)$。

!!! note "【2-32】（浙江大学 2001 年考研试题）在求解热阻时，常碰到变导热系数的情况。当材料的导热系数为温度的线性函数，常取＿＿温度下的导热系数作为平均值。"
    算术平均温度（即 $t=\dfrac{t_1+t_2}{2}$ 下的导热系数）。

!!! note "【2-33】（浙江大学 2000 年考研试题）肋片效率 $\eta_f$ 是＿＿。　【2-34】导热系数 $a$ 描述了物体＿＿的能力。"
    2-33：实际散热量与假设整个肋表面处于肋基温度下的散热量的比值，$\dfrac{\mathrm{th}(mH)}{mH}$。2-34：传播温度变化（这里的 $a$ 指热扩散率）。

!!! note "【2-35】（浙江大学 2005 年考研试题）有个复合炉墙由三层材料组成，其中 A、C 两种材料的导热系数和厚度已知，分别为：$k_A=20\ \mathrm{W/(m\cdot K)}$，$k_C=50\ \mathrm{W/(m\cdot K)}$，$L_A=0.30\ \mathrm{m}$，$L_C=0.15\ \mathrm{m}$；处于中间层的材料 B 的厚度为 $0.15\ \mathrm{m}$。稳态条件下炉墙两侧裸露表面的温度已知，分别为 $T_{s,o}=20\,^\circ\mathrm{C}$，$T_{s,i}=600\,^\circ\mathrm{C}$，炉内烟气的复合传热系数为 $25\ \mathrm{W/(m^2\cdot K)}$，烟气温度 $T_\infty=800\,^\circ\mathrm{C}$，试问：(1) 材料 B 的导热系数是多少？(2) 画出该复合炉墙的热阻图，并在图上标出各个节点的温度、热流量和热阻的大小。"
    (1) 热流密度由烟气侧对流给出：$q=h(T_\infty-T_{s,i})=25\times200=5000\ \mathrm{W/m^2}$。又

    $$
    q=\frac{T_{s,i}-T_{s,o}}{R}=\frac{580\ \mathrm{K}}{L_A/k_A+L_C/k_C+L_B/\lambda_B}\ \Rightarrow\ \lambda_B=1.53\ \mathrm{W/(m\cdot K)}
    $$

    (2) 热阻网络（单位面积）：烟气 $T_\infty=800$℃ —（$1/h=0.04\ \mathrm{(m^2\cdot K)/W}$）— $T_{s,i}=600$℃ —（$L_A/k_A=0.015$）— $T_{B,A}=525$℃ —（$L_B/\lambda_B=0.098$）— $T_{C,B}=35$℃ —（$L_C/k_C=0.003$）— $T_{s,o}=20$℃；$q=5000\ \mathrm{W/m^2}$。

!!! note "【2-37】（上海九校联考 2002 年考研试题）一块大平板，厚度 $\delta=5\ \mathrm{cm}$，有内热源 $\dot\Phi$，平板中的一维稳态温度分布为 $t=b+cx^2$，式中 $b=200\,^\circ\mathrm{C}$，$c=-200\ \mathrm{K/m^2}$。假定平板的导热系数 $\lambda=50\ \mathrm{W/(m\cdot K)}$，试确定：(1) 平板中内热源 $\dot\Phi$ 之值。(2) $x=0$ 和 $x=\delta$ 边界处的热流密度。"
    (1) $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$，$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}=2c$，所以 $\dot\Phi=-2c\lambda=20000\ \mathrm{W/m^3}$。

    (2) $\dfrac{\mathrm{d}t}{\mathrm{d}x}=2cx$：$q_{x=0}=-\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}\Big|_{x=0}=0$；$q_{x=\delta}=-\lambda\cdot2c\delta=1000\ \mathrm{W/m^2}$。

!!! note "【2-41】（湖南大学 2006 年考研试题）试将圆筒壁的热阻与同材料、同厚度的平壁的热阻进行比较，如果温度条件相同，而平面的面积等于圆筒的内表面，则（　）是正确的。A. 平壁的热阻较小　B. 平壁的热阻较大　C. 二者的热阻相等　D. 缺少条件，不好比较"
    **答案：A**。设圆筒内壁的直径为 $d_1$，圆筒和平壁的厚度为 $\delta$，则圆筒外壁的直径为 $d_2=2\delta+d_1$，该材料的导热系数为 $\lambda$，圆筒和平壁的长度为 $l$。平壁热阻 $R_1=\dfrac{\delta}{\pi d_1\lambda l}$，圆筒壁热阻

    $$
    R_2=\frac{\ln(d_2/d_1)}{2\pi\lambda l}=\frac{\ln\left(1+\frac{2\delta}{d_1}\right)}{2\pi\lambda l}>R_1
    $$

    以上是原书答案，写的是 $R_2>R_1$，选 A。

    **核对（补充，与原书不一致）**：因为 $\ln(1+x)<x$，所以 $R_2=\dfrac{\ln\left(1+\frac{2\delta}{d_1}\right)}{2\pi\lambda l}<\dfrac{2\delta/d_1}{2\pi\lambda l}=\dfrac{\delta}{\pi d_1\lambda l}=R_1$，即圆筒壁热阻反而更小（外侧面积更大），应选 B。原笔记在旁边写了“半径越大换热面积越大”和“半径越大、面积越大”的批注，似乎也在质疑这个答案。**考试时请以你自己的推导为准。**

!!! note "【2-43】（湖南大学 2006 年考研试题）什么是肋片效率 $\eta_f$？它与肋面总效率 $\eta_0$ 有何不同？"
    肋片效率 $\eta_f$ 的物理意义：$\eta_f=\dfrac{\text{实际散热量}}{\text{假设整个肋表面处于肋基温度下的散热量}}$。肋面总效率 $\eta_0$ 定义式为 $\eta_0=\dfrac{A_r+\eta_fA_f}{A_r+A_f}$，其中 $A_r$ 为两个肋片之间的根部表面积，$A_f$ 为肋片的表面积。显然肋面总效率 $\eta_0$ 高于肋片效率 $\eta_f$。

!!! note "【2-44】（湖南大学 2006 年考研试题）简述导热系数 $\lambda$ 的物理意义，并说明温度升高时纯金属的导热系数的大小变化趋势如何？为什么？"
    导热系数的定义式由傅里叶定律的数学表达式给出：$\lambda=\dfrac{|\boldsymbol q|}{\left|\frac{\partial t}{\partial n}\boldsymbol n\right|}$。在数值上，它等于在单位温度梯度作用下的物体内热流密度矢量的模。导热系数的值取决于物质的种类和温度等因素。

    纯金属的导热系数随着温度升高反而降低。这是因为金属的导热依赖于自由电子的定向移动，而温度升高加剧了电子的无规则运动，这不利于导热。

    批注：金属 $T\uparrow\ \lambda\downarrow$；合金 → 晶格振动为主，$T\uparrow\ \lambda\uparrow$。

!!! note "【2-45】（南京航空航天大学 2000 年考研试题）对于一等截面直肋，设肋根温度为 $T_0$，周围介质温度为 $T_f$，且 $T_0>T_f$。试定性画出肋高方向的温度分布，并概要分析在设置肋片时，肋片高度是否越高越好。"
    沿肋高方向的温度分布：随肋片高度成指数形式下降，趋近 $T_f$。根据肋片散热量的分析解 $\Phi=\dfrac{hP}{m}\theta_0\,\mathrm{th}(mH)$，肋片散热量与 $mH$ 的双曲正切成正比，考虑到 $\mathrm{th}(mH)<1$，并且当 $mH=1.5$ 时 $\mathrm{th}(mH)>0.9$。由此可见，如果进一步增加肋高，对增加散热量的贡献不大。此外，肋片的散热效率随着肋片高度增加反而降低。考虑到增加肋片高度还会增加换热器体积、重量、成本，在设置肋片时，并非肋片高度越长越好。

!!! note "【2-46】（南京航空航天大学 2000 年考研试题）已知平壁两侧温度分别为 $T_1$ 和 $T_2$，壁厚为 $\delta$，材料的导热系数与温度的关系为 $\lambda=\lambda_0(1+bT)$，$\lambda_0$ 和 $b$ 为常数，无内热源。试通过平壁的热流密度表达式。"
    根据傅里叶定律 $q=-\lambda\dfrac{\mathrm{d}T}{\mathrm{d}x}=-\lambda_0(1+bT)\dfrac{\mathrm{d}T}{\mathrm{d}x}$，分离变量，两边积分：$q\displaystyle\int_0^\delta\mathrm{d}x=\int_{T_1}^{T_2}-\lambda_0(1+bT)\,\mathrm{d}T$，

    $$
    q=\frac{\lambda_0}{\delta}\left(T+\frac{b}{2}T^2\right)\bigg|_{T_2}^{T_1}=\frac{\lambda_0}{\delta}(T_1-T_2)\left\{1+\frac{b}{2}(T_1+T_2)\right\}
    $$

!!! note "【2-47】（南京航空航天大学 2000 年考研试题）计算圆管壁的传热热流。已知管内流体温度为 90℃，$h_1=10^4\ \mathrm{W/(m^2\cdot K)}$，直径 $d_1=50\ \mathrm{mm}$；管外流体温度为 20℃，$h_2=100\ \mathrm{W/(m^2\cdot K)}$，直径 $d_2=58\ \mathrm{mm}$；导热系数 $\lambda=50\ \mathrm{W/(m\cdot K)}$，管长为 1 m。"
    本问题可以通过热阻分析法求解，$\Phi=\dfrac{\Delta t}{R_{h_1}+R_\lambda+R_{h_2}}$。

    - 圆管内侧换热热阻：$R_{h_1}=\dfrac{1}{\pi d_1h_1l}=\dfrac{1}{\pi\times0.05\times10^4}=6.37\times10^{-4}\ \mathrm{K/W}$
    - 圆管管壁导热热阻：$R_\lambda=\dfrac{\ln(d_2/d_1)}{2\pi\lambda l}=\dfrac{\ln(58/50)}{2\pi\times50\times1}=4.72\times10^{-4}\ \mathrm{K/W}$
    - 圆管外侧换热热阻：$R_{h_2}=\dfrac{1}{\pi d_2h_2l}=\dfrac{1}{\pi\times0.058\times100}=5.49\times10^{-2}\ \mathrm{K/W}$

    $$
    \Phi=\frac{t_1-t_2}{R_\Sigma}=\frac{90-20}{6.37\times10^{-4}+4.72\times10^{-4}+5.49\times10^{-2}}=1250\ \mathrm{W}
    $$

!!! note "【2-49】（重庆大学 2005 年考研试题）名词解释：肋片效率 $\eta_f$ 和肋面总效率 $\eta_0$。"
    肋片效率表征单个肋片散热的有效程度，它的物理意义是实际散热量与假设整个肋片表面处于肋基温度下的散热量之比。肋面总效率表征整个肋壁散热的有效程度，它的物理意义是整个肋壁的实际散热量与假设整个肋壁均处于肋基温度下的散热量之比。

!!! note "【2-50】（重庆大学 2008 年考研试题）能量微分方程 $\dfrac{\mathrm{d}t}{\mathrm{d}\tau}=a\left(\dfrac{\partial^2t}{\partial x^2}+\dfrac{\partial^2t}{\partial y^2}\right)$ 与固体导热微分方程 $\dfrac{\partial t}{\partial\tau}=a\left(\dfrac{\partial^2t}{\partial x^2}+\dfrac{\partial^2t}{\partial y^2}\right)$ 物理意义上有何区别？什么情况下能量微分方程可以转化为固体导热微分方程？"
    固体导热微分方程是在固体中取微元体，按照能量守恒定律，在任一时间间隔内有以下热平衡关系：导入微元体的总热量 + 微元体内热源的生成热 = 导出微元体的总热量 + 微元体热力学能的增加。对于导热系数为常数、无内热源的二维问题，可以得到固体导热微分方程。由此可知，固体导热问题研究的对象是固体或静止流体。

    能量微分方程是在固体导热微分方程的基础上，考虑宏观流动造成的影响，通过集中参数法分析，可得到如下能量微分方程：

    $$
    \frac{\mathrm{d}t}{\mathrm{d}\tau}=\frac{\partial t}{\partial\tau}+u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}=a\left(\frac{\partial^2t}{\partial x^2}+\frac{\partial^2t}{\partial y^2}\right)
    $$

    对比上面两条方程可知，当 $u=0$、$v=0$ 时，即对于静止流体问题，两条方程可以相互转化。

!!! note "【2-51】（重庆大学 2007 年考研试题）如图 2-29 所示，通过圆筒壁的一维稳态导热，设壁的导热系数为常数，壁温 $t_{w1}<t_{w2}$，圆筒壁内半径之比 $r_1/r_2=0.9$。试求：(1) 绘出壁内的温度分布曲线。(2) 内外壁表面温度梯度的比值。"
    $\Phi=-\lambda A\dfrac{\mathrm{d}t}{\mathrm{d}r}=-\lambda\cdot2\pi rl\dfrac{\mathrm{d}t}{\mathrm{d}r}=\text{const}$，$A\downarrow$ 则 $\left|\dfrac{\mathrm{d}t}{\mathrm{d}r}\right|\uparrow$（越靠内侧越陡）。

    $$
    \left|\frac{(\mathrm{d}t/\mathrm{d}r)_{r=r_2}}{(\mathrm{d}t/\mathrm{d}r)_{r=r_1}}\right|=\frac{r_1}{r_2}=0.9
    $$

!!! note "【2-53】（重庆大学 2006 年考研试题）如图 2-31 所示坐标，一厚度为 $\delta$、导热系数 $\lambda$ 为常数的大平壁，壁内具有均匀内热源 $\dot\Phi$，壁两侧分别维持恒定温度 $t_{w1}$ 和 $t_{w2}$。试求：(1) 建立一导热问题完整的数学描写（即写出微分方程式和求解所需定解条件）。(2) 推导出温度分布表达式。(3) 若 $\delta=0.48\ \mathrm{m}$，$\lambda=0.96\ \mathrm{W/(m\cdot ^\circ C)}$，$\dot\Phi=200\ \mathrm{W/m^3}$，$t_{w1}=36\,^\circ\mathrm{C}$，$t_{w2}=24\,^\circ\mathrm{C}$，求壁内最高温度点位置及最高温度，并在图上绘出温度分布线。"
    (1)(2) $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$，边界 $x=0,\ t=t_{w1}$；$x=\delta,\ t=t_{w2}$。通解 $t=-\dfrac{\dot\Phi}{2\lambda}x^2+c_1x+c_2$，可得 $c_2=t_{w1}$，$c_1=\dfrac{t_{w2}-t_{w1}+\frac{\dot\Phi}{2\lambda}\delta^2}{\delta}$，所以

    $$
    t=-\frac{\dot\Phi}{2\lambda}x^2+\left[\frac{t_{w2}-t_{w1}+\frac{\dot\Phi}{2\lambda}\delta^2}{\delta}\right]x+t_{w1}
    $$

    (3) 令 $\dfrac{\mathrm{d}t}{\mathrm{d}x}=0$ 得最高温度点位置：

    $$
    x_{\max}=\frac{\lambda}{\dot\Phi}\cdot\frac{t_{w2}-t_{w1}+\frac{\dot\Phi}{2\lambda}\delta^2}{\delta}=\frac{0.96}{200}\times\frac{24-36+\frac{200}{2\times0.96}\times0.48^2}{0.48}=0.12\ \mathrm{m}
    $$

    $$
    t_{\max}=-\frac{200}{2\times0.96}\times0.12^2+\frac{24-36+\frac{200}{2\times0.96}\times0.48^2}{0.48}\times0.12+36=37.5\,^\circ\mathrm{C}
    $$

    所以壁内最高温度点位置为 $x=0.12\ \mathrm{m}$，最高温度为 $t_{\max}=37.5\,^\circ\mathrm{C}$。

!!! note "【2-54】（重庆大学 2005 年考研试题）空间直角坐标系中的导热微分方程 $\rho c\dfrac{\partial t}{\partial\tau}=\dfrac{\partial}{\partial x}\left(\lambda\dfrac{\partial t}{\partial x}\right)+\dfrac{\partial}{\partial y}\left(\lambda\dfrac{\partial t}{\partial y}\right)+\dfrac{\partial}{\partial z}\left(\lambda\dfrac{\partial t}{\partial z}\right)+\dot\Phi$，根据下列各条件分别简化该方程式。(1) 导热体内物性参数为常数，无内热源。(2) 二维稳态温度场，无内热源。(3) 导热体内物性参数为常数，一维稳态温度场。"
    (1) $\dfrac{\partial t}{\partial\tau}=a\left(\dfrac{\partial^2t}{\partial x^2}+\dfrac{\partial^2t}{\partial y^2}+\dfrac{\partial^2t}{\partial z^2}\right)$

    (2) $\dfrac{\partial}{\partial x}\left(\lambda\dfrac{\partial t}{\partial x}\right)+\dfrac{\partial}{\partial y}\left(\lambda\dfrac{\partial t}{\partial y}\right)=0$

    (3) $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$

!!! note "【2-56】（西北工业大学 2001 年考研试题）在稳态、常物性、无内热源的导热中，物体内部某一点的温度是否会低于其表面上任意一点的温度？为什么？"
    不可能。假设物体内部某一点的温度低于其表面上任意一点的温度，那么分析该点的传热过程，只存在从外界吸热，这显然不满足能量守恒定律。所以，在稳态、常物性、无内热源的导热中，物体内部某一点的温度不可能低于其表面上任意一点的温度。

!!! note "【2-57】（西北工业大学 2001 年考研试题）设计肋片时，是否肋片越长越好？"
    不是。因为设计的肋片越长固然通过增加表面积来强化传热，但是同时增加了固体导热热阻，降低了肋效率（$\eta_f\downarrow$）。所以，设计肋片并不是肋片越长越好。

!!! note "【2-58】（中国科学院 2009 年考研试题）写出热导率和热扩散系数的定义式，并给出两者的物理意义和单位。"
    导热系数的定义式由傅里叶定律的数学表达式给出：$\lambda=\dfrac{|\boldsymbol q|}{\left|\frac{\partial t}{\partial n}\boldsymbol n\right|}$。它等于在单位温度梯度作用下物体内热流密度矢量的模，单位为 $\mathrm{W/(m\cdot K)}$。

    热扩散率的定义式为 $a=\lambda/(\rho c)$。它的物理意义是材料传播温度变化能力大小的指标，单位为 $\mathrm{m^2/s}$。

!!! note "【2-59】（中国科学院 2009 年考研试题；编号被批注遮住，按顺序推定）何为肋片有效度？热水流过一根管子将热能传至流过管子外表面的空气，为增强换热，应将肋片装在管子的内表面还是外表面？请给出理由。"
    肋片有效度是指肋片散热量与没有肋片时肋基处的散热量之比，其表达式为 $\varepsilon_f=\dfrac{q}{hA\theta}$。由于管外侧的对流传热系数较小（空气侧 $h\downarrow$），由上式可知，从强化传热角度考虑，应在管外侧表面上添加肋片。

    批注：加肋片的地方应是 $h$ 小的地方。

!!! note "【2-60】（中国科学院 2008 年考研试题）给出一维传热中常见的三种边界条件，并画出边界处温度分布的示意图。"
    (1) 规定了边界上的温度值，如图 2-33 所示，规定边界温度保持常数，即 $t_w=\text{常量}$。

    (2) 规定了边界上的热流密度值，如图 2-34 所示，规定边界上的热流密度保持定值，即 $q_w=-\lambda\dfrac{\partial t}{\partial x}\Big|_{x=0}=\text{常数}$。

    (3) 规定了边界上物体与周围流体间的表面传热系数 $h$ 及周围流体的温度 $t_f$。如图 2-35 所示，第三类边界条件可表示为 $-\lambda\dfrac{\partial t}{\partial n}\Big|_{x=0}=h(t_w-t_f)$。

!!! note "【2-61】（中国科学技术大学 2000 年考研试题；编号推定）已知一根一维均质棒，在稳态、无内热源条件下，实验发现 $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}<0$，试判断棒材的导热系数 $\lambda(t)$ 随 $t$ 增大呢，还是减小？"
    根据傅里叶定律 $q=-\lambda(t)\dfrac{\mathrm{d}t}{\mathrm{d}x}$，稳态下 $q$ 为常数，两边对 $x$ 求导：

    $$
    0=\frac{\mathrm{d}\lambda}{\mathrm{d}t}\left(\frac{\mathrm{d}t}{\mathrm{d}x}\right)^2+\lambda\frac{\mathrm{d}^2t}{\mathrm{d}x^2}
    $$

    因为 $\lambda>0$、$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}<0$，所以 $\dfrac{\mathrm{d}\lambda}{\mathrm{d}t}>0$。由此可以判断，棒材的导热系数 $\lambda(t)$ 随 $t$ 增大。

!!! note "【2-64】（清华大学 2006—2007 学年第 1 学期期末考试试题）在同样的加热或冷却条件下，（　）。A. 物体内部各处温度差别愈小，则其导温系数 $a$ 值愈大　B. 物体内部各处温度差别愈大，则其导温系数 $a$ 值愈大　C. 热系数 $\lambda$ 值及热容量 $\rho c$ 愈大，则 $a$ 愈大。"
    **答案：A**。

!!! note "【2-66】（清华大学 2006—2007 学年第 1 学期期末考试试题）何谓肋片效率？采用加装肋片来强化传热，对肋片的选材、肋片的形状和肋片效率有何要求？"
    肋片效率为肋片的实际散热量与假设整个肋片温度都与肋根温度相同时的理想散热量之比。肋片效率的主要影响因素有：

    1. 肋片材料的热导率：热导率愈大，肋片效率愈高。
    2. 肋片高度：肋片愈高，肋片效率愈低。
    3. 肋片厚度：肋片愈厚，肋片效率愈高。
    4. 表面传热系数：表面传热系数愈大，肋片效率愈低。

    批注：$mH=\sqrt{\dfrac{hP}{\lambda A_c}}H=\sqrt{\dfrac{2h}{\lambda\delta}}H$，$\eta_f=\dfrac{\mathrm{th}(mH)}{mH}$。

!!! note "【2-80】（中国石油大学〈华东〉2005—2006 学年第 2 学期期末考试试题）两块厚度相同的无限大平壁，分别由金属铜和木头制成。若保持其两侧表面温度对应相等，那么，在常物性、稳态导热的情况下两平壁内的温度分布是否相同？为什么？"
    相同。因为对于常物性、无内热源的无限大平壁的稳态导热，第一类边界条件下其温度分布仅取决于边界温度，而与材料的导热系数无关。

### 教材例题与肋片的选用

!!! note "例题 2-7  温度计套管测温误差的分析（教材 2.4.3，页边批注：这是肋片模型）"
    压气机设备的储气筒里的空气温度用一支插入装油的铁套管中的玻璃水银温度计来测量。已知温度计的读数为 100℃，储气筒与温度计套管连接处的温度 $t_0=50\,^\circ\mathrm{C}$，套管高 $H=140\ \mathrm{mm}$、壁厚 $\delta=1\ \mathrm{mm}$、管材导热系数 $\lambda=58.2\ \mathrm{W/(m\cdot K)}$，套管外表面的表面传热系数 $h=29.1\ \mathrm{W/(m^2\cdot K)}$。试分析：(1) 温度计的读数能否准确地代表被测地点处的空气温度；(2) 如果不能，分析其误差有多大。

    **分析**：由于温度计的感温泡与套管顶部直接接触，可以认为温度计的读数就是套管顶端的壁面温度 $t_H$。温度计套管与其四周环境之间发生着三种方式的热量传递，即 ① 从套管顶端向根部的导热，② 从压缩空气向套管外表面的对流传热，③ 从套管外表面向储气筒筒身的辐射传热。稳态时，套管从压缩空气获得的热流量正好等于套筒向筒身的导热及辐射传热之和（$\Phi_{\text{对流}}=\Phi_{\text{导热}}+\Phi_{\text{辐射}}$）。因而，套管的壁面温度必然低于压缩空气的温度，即存在着测温误差。

    套管中每一截面上的温度可认为是相等的，因而温度计套管可以看成截面积为 $\pi d\delta$ 的一等截面直肋（$d$ 为套管直径）。所谓测温误差，就是套管顶端的过余温度 $\theta_H=t_H-t_f$，此处 $t_f$ 是筒内空气的温度。

    **假设**：通过上述分析，可以将所研究的问题看成一维稳态等截面直肋的导热问题，采用肋片分析中的各项假定。

    **计算**：据式（2-50）有

    $$
    t_H-t_f=\frac{t_0-t_f}{\mathrm{ch}(mH)},\qquad m=\sqrt{\frac{hP}{\lambda A_c}}=\sqrt{\frac{h}{\lambda\delta}}\quad(P=\pi d,\ A_c=\pi d\delta)
    $$

    $mH=\sqrt{\dfrac{h}{\lambda\delta}}H=3.13$，解得 $t_f=104.7\,^\circ\mathrm{C}$，误差 $t_f-t_H=4.7\,^\circ\mathrm{C}$。

    批注：减小 $t_H-t_f$ 要 $\mathrm{ch}(mH)\uparrow$，即 $mH\uparrow$：$\lambda\downarrow$（导热系数小）、$H\uparrow$（管高增大）、$\delta\downarrow$（壁厚减小）、$h\uparrow$（对流换热增强）。**套管温度计与增加肋片是相反过程，要减少热量损失。**

!!! key-point "肋片的选用：加肋片一定有利吗？（教材 2.4.4）"
    为了增加传热量，可以采用增加传热面积的方法。增加肋片是在一定的材料消耗下极大限度地增加传热面积的有效方法。另外，采用肋片后增加了通过固体的导热热阻，此时总传热系数可能会受到影响。所以是否采用在基础表面上增加肋片取决于加肋片后总的传热阻力是增加还是减小。增加肋片加大了对流传热面积，有利于减小总面积热阻，但是肋片增加了固体导热阻力。因此，增加肋片是否有利取决于肋片的导热阻力（用 $\dfrac{\delta}{\lambda}$ 表示）与表面对流传热阻力（用 $\dfrac{1}{h}$ 表示）之比。

    这一比值 $\dfrac{h\delta}{\lambda}$ 构成一个量纲为一的数，称为毕渥数，记为 $Bi$。**对等截面的直肋，当 $Bi\le0.25$ 时（$\delta$ 为肋片的半厚），加肋总是有利的。** 一般工程应用中，肋片总是用导热系数高的金属做成，当换热介质为空气时，采用肋片对强化传热总是有效的，例如空调器的蒸发器、冷凝器中的整体式翅片，航空发动机叶片尾部的针肋——短的圆柱形或方形的直肋。

    批注：增加/减小传热阻力；$\delta/\lambda$ 与 $1/h$ 比较，即 $Bi=\dfrac{h\delta}{\lambda}$；$Bi\le$ 某值加肋有利。

!!! note "例题 2-9  平板式太阳能集热器的平板温度场分析"
    平板式太阳能集热器的一种简单的吸热板结构：吸热板面向太阳的一面涂有一层对太阳辐射吸收比很高的材料，吸热板的背面设置了一组平行的管子，其内通冷却水以吸收太阳辐射，管子之间则充满绝热材料。吸热板的正面在接受太阳辐射的同时受到环境的冷却，设净吸收的太阳辐射为 $q_r$，表面传热系数为 $h$，空气温度为 $t_\infty$，管子与吸热板结合处的温度为 $t_0$，试写出确定吸热板中温度分布的数学描写并求解之。

    **假设**：(1) 在垂直于纸面方向管板的长度远大于其厚度，因而可以取一个截面来研究；(2) 任意两根相邻冷却水管间的温度分布可以认为是一样的；(3) 吸热板背面绝热良好，因而背面相当于对称面；(4) 相邻两冷却水管间吸热板的温度分布关于中间截面对称，因而中间截面也是一个绝热面；(5) $\delta/\lambda\ll1/h$，因而任一 $x$ 截面处沿厚度方向的温度变化可以不计。

    **分析**：经过上述假设，问题就成为等截面直肋（管间距 $s$，对称面绝热，故取 $s/2$ 为肋高）中的导热问题，采用分析肋片导热时的前三个假设。

    **推导**：把表面散热与吸收的太阳辐射合并成源项（能量平衡：$(\Phi_x-\Phi_{x+\mathrm{d}x})+\Phi_{\text{sun}}=\Phi_{\text{对流}}$）：

    $$
    \Phi_s=hP\,\mathrm{d}x\,(t-t_\infty)-q_rP\,\mathrm{d}x,\qquad
    \dot\Phi=\frac{-\Phi_s}{A_c\,\mathrm{d}x}=\frac{-hP(t-t_\infty)+q_rP}{A_c}=-\frac{hP}{A_c}\left(t-t_\infty-\frac{q_r}{h}\right)
    $$

    肋片的导热微分方程与边界条件为 $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$；$x=0,\ t=t_0$；$x=\dfrac{s}{2},\ \dfrac{\mathrm{d}t}{\mathrm{d}x}=0$。代入得

    $$
    \frac{\mathrm{d}^2t}{\mathrm{d}x^2}=\frac{hP}{\lambda A_c}\left(t-t_\infty-\frac{q_r}{h}\right)
    $$

    为使该式成为齐次方程，定义 $\theta=t-t_\infty-\dfrac{q_r}{h}$，$m^2=\dfrac{hP}{\lambda A_c}$，于是 $\dfrac{\mathrm{d}^2\theta}{\mathrm{d}x^2}=m^2\theta$；边界 $x=0,\ \theta=\theta_0=t_0-t_\infty-\dfrac{q_r}{h}$；$x=\dfrac{s}{2},\ \dfrac{\mathrm{d}\theta}{\mathrm{d}x}=0$。通解 $\theta=c_1e^{mx}+c_2e^{-mx}$，解出

    $$
    \theta=\theta_0\frac{\mathrm{ch}[m(x-H)]}{\mathrm{ch}(mH)}\ \Big|_{H=s/2}=\theta_0\frac{\mathrm{ch}\left[m\left(x-\frac{s}{2}\right)\right]}{\mathrm{ch}\left(m\frac{s}{2}\right)}
    $$

    **讨论**：与前面分析的等截面直肋的不同在于增加了表面的辐射吸热量，但引入过余温度使方程齐次化后，得到完全相同的数学描写，可见过余温度概念的重要性。另外，由于对称性，本例中肋片顶端绝热是严格的条件，而不是近似的假设。

---

## 第三章 · 非稳态导热的计算

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span></div>

!!! info "章节概览"
    集总参数法、一维非稳态分析解、正规状况。3.4 老师明确不考，3.5 前人整理为不考，3.3 要求很低。

!!! warning "施工中"
    正文讲解还没写，目前先转录了笔记扫描件里的理论要点、推导、作业和考研真题，原样转录，题号和出处沿用笔记；标“补算”“核对”的是转录时补充的内容。

### 非稳态导热的特点与类型

!!! definition "非稳态导热"
    物体的温度随时间而变化的导热过程称非稳态导热。

    **特点**：非稳态导热过程中，在与热流量方向相垂直的不同截面上热流量不相等，这是非稳态导热区别于稳态导热的一个特点。由于在热量传递的路径上，物体各处温度的变化要积聚或消耗能量，所以在热流量传递的方向上热流量 $\Phi$ 不恒定。（在热量传递方向上，不同位置的导热量不同。）

    **热扩散率** $a=\dfrac{\lambda}{\rho c}$，单位 $\mathrm{m^2/s}$，是物性参数，表征物体传递温度变化的能力，亦称导温系数。热扩散率取决于 $\lambda$ 和 $\rho c$ 的综合影响，所以尽管在 20℃ 时，水的导热系数约为空气的 23 倍，但 $(\rho c)_{\text{空气}}=1211\ \mathrm{J/(m^3\cdot K)}$，远小于水的 $(\rho c)$（约为 $4.2\times10^6\ \mathrm{J/(m^3\cdot K)}$）。因此，在不考虑对流时，在非稳态导热状态下，同样厚度的水层和空气层要达到相同的温度场，空气层要比水层约快 160 倍。一般情况下，稳态导热的温度分布取决于物体的导热系数 $\lambda$，但**非稳态导热的温度分布则不仅取决于导热系数 $\lambda$，还取决于热扩散率 $a$。**

!!! note "平壁突然加热的温度场变化过程（教材图 3-1）"
    设一平壁，初值温度 $t_0$，令其左侧的表面温度突然升高到 $t_1$ 并保持不变，而右侧仍与温度为 $t_0$ 的空气接触。物体与高温表面靠近部分的温度很快上升，而其余部分仍保持原来的 $t_0$；随着时间的推移，温度变化的波及范围扩大，到某一时间后，右侧表面温度也逐渐升高；最后温度分布保持恒定（若 $\lambda$ 等于常数，则为直线）。

    由此可见，非稳态导热过程中存在着右侧面参与换热与不参与换热的两个不同阶段，即**非正规状况阶段**和**正规状况阶段**：

    1. **非正规状况阶段**：温度分布显现出部分为非稳态导热规律控制区和部分为初始温度区的混合分布，即在此阶段物体温度分布受初始温度分布的影响较大。
    2. **正规状况阶段**：当右侧面参与换热以后，物体中的温度分布不受初始温度影响，主要取决于边界条件。此时，非稳态导热过程进入到正规状况阶段。正规状况阶段的温度变化规律是本章讨论的重点。

!!! key-point "毕渥数与三种情形（第三类边界条件下的平板，厚 $2\delta$）"
    第三类边界条件：$h(t_w-t_f)=-\lambda\left(\dfrac{\partial t}{\partial x}\right)_w$（右壁）。

    $$
    Bi=\frac{\delta/\lambda}{1/h}=\frac{h\delta}{\lambda}
    $$

    毕渥数属特征数（准则数），出现在特征数定义式中的几何长度称为特征长度，一般用符号 $l$ 表示，此处以平板的半厚作为特征长度，即取 $l=\delta$。物理意义：**$Bi$ 的大小反映了物体在非稳态条件下内部温度场的分布规律**；即固体内部单位面积导热热阻与换热热阻之比。

    | 情形 | 条件 | 特点 |
    |------|------|------|
    | (a) | $\dfrac{\delta}{\lambda}\ll\dfrac1h$（$Bi\to0$） | 导热热阻小，固体内部各点均匀，任一时刻温度分布均匀，温度只是时间的函数 $t=f(\tau)$，这就是**集总参数法** |
    | (b) | $\dfrac{\delta}{\lambda}\gg\dfrac1h$（$Bi\to\infty$） | 换热热阻小，相当于第一类边界条件，表面温度 $t_w=t_\infty$ |
    | (c) | $\dfrac{\delta}{\lambda}\sim\dfrac1h$（$Bi\sim O(1)$） | 介于两者之间，是本章第 3.3 节介绍的内容 |

### 集总参数法（零维问题）

!!! key-point "集总参数法：公式推导"
    当固体内的 $\delta/\lambda\ll1/h$ 时，固体内的温度趋于一致，此时可认为整个固体在同一瞬间均处于同一温度下，这时需求解的温度仅是时间的一元函数，而与坐标无关。这种忽略物体内部导热热阻的简化分析方法称为集中参数法。如果物体的导热系数相当大，或者几何尺寸相当小，或者表面传热系数极低，则其非稳态导热都可能属于这一类型的问题。

    导热微分方程 $\dfrac{\partial t}{\partial\tau}=a\nabla^2t+\dfrac{\dot\Phi}{\rho c}$ 忽略坐标项，$\dfrac{\mathrm{d}t}{\mathrm{d}\tau}=\dfrac{\dot\Phi}{\rho c}$，这里 $\dot\Phi$ 是广义热源：$\dot\Phi V=Ah(t_\infty-t)$（放热为负，即散热源）。于是

    $$
    \rho cV\frac{\mathrm{d}t}{\mathrm{d}\tau}=hA(t_\infty-t)\ \xrightarrow{\ \theta=t-t_\infty\ }\ \rho cV\frac{\mathrm{d}\theta}{\mathrm{d}\tau}=-hA\theta,\qquad\theta(0)=t_0-t_\infty=\theta_0
    $$

    分离变量积分：$\displaystyle\int_{\theta_0}^{\theta}\frac{\mathrm{d}\theta}{\theta}=-\int_0^\tau\frac{hA}{\rho cV}\mathrm{d}\tau$，得 $\ln\dfrac{\theta}{\theta_0}=-\dfrac{hA}{\rho cV}\tau$，

    $$
    \frac{\theta}{\theta_0}=\frac{t-t_\infty}{t_0-t_\infty}=\exp\left(-\frac{hA}{\rho cV}\tau\right)
    $$

    特征长度 $l_c=V/A$。指数部分可化为傅里叶数与毕渥数的乘积：

    $$
    \frac{hA}{\rho cV}\tau=\frac{hl_c}{\lambda}\cdot\frac{\lambda}{\rho c}\cdot\frac{\tau}{l_c^2}=Bi\cdot\frac{a\tau}{l_c^2}=Bi\cdot Fo\quad\Rightarrow\quad\frac{\theta}{\theta_0}=\exp(-Bi\cdot Fo)
    $$

    - **时间常数** $\tau_c=\dfrac{\rho cV}{hA}$，当 $\tau=\tau_c$ 时 $\dfrac{\theta}{\theta_0}=e^{-1}=36.8\%$。（$Bi\cdot Fo=1$ 对应此点。）
    - **瞬时热流量**：$\Phi=-\rho cV\dfrac{\mathrm{d}t}{\mathrm{d}\tau}=hA(t-t_\infty)=\theta_0hA\exp(-Bi\cdot Fo)$，也就是 $(t_0-t_\infty)hA\exp(-Bi\cdot Fo)$。
    - **$0\sim\tau$ 传递的总热量**：

    $$
    Q_\tau=\int_0^\tau\Phi\,\mathrm{d}\tau=(t_0-t_\infty)\rho cV\left[1-\exp(-Bi\cdot Fo)\right]=\rho cV(t_0-t)=\theta_0\rho cV\left(1-\frac{\theta}{\theta_0}\right)
    $$

    此式既适用于物体被加热的情形，又适用于物体被冷却的情形。物体内的温度分布确实只与时间 $\tau$ 有关，而与空间坐标无关，并且温度分布既与导热系数 $\lambda$ 有关，又与热扩散率 $a$ 有关。

!!! tip "毕渥数与傅里叶数的物理意义；集总参数法的适用范围"
    - **毕渥数 $Bi$**：表征固体内部单位导热面积上的导热热阻与单位面积上的换热热阻（即外部热阻）之比，$Bi=\dfrac{l/\lambda}{1/h}$。$Bi$ 小，表示内部热阻小、外部热阻越大，此时采用集总参数法求解为合适。物理意义：$Bi$ 的大小反映了物体在非稳态条件下，物体内温度场的分布规律。
    - **傅里叶数 $Fo$**：表征非稳态过程进行深度的无量纲时间，$Fo=\dfrac{\tau}{l^2/a}=\dfrac{a\tau}{l^2}$。分子 $\tau$ 是从边界上开始发生热扰动的时刻起到所计算时刻为止的时间间隔，分母可视为边界上发生的热扰动穿过一定厚度的固体层扩散到 $l^2$ 的面积上所需的时间。物理意义：表示非稳态热过程进行的程度，$Fo$ 越大，热扰动就越深入地传播到物体内部，因而物体内各点的温度越接近周围介质的温度。
    - **适用范围**：对于平板、圆柱和球的一维第三类边界条件下的导热问题，当特征长度 $l=\delta$（厚度为 $2\delta$ 的平板）、$l=R$（圆柱）、$l=R$（球）时，$Bi=\dfrac{hl}{\lambda}\le0.1$，适用集中参数法。若特征长度 $l$ 按 $V/A$ 计算，则对于平板、圆柱与球分别是半径的 1/2 和 1/3，适用范围也可放宽至 $Bi_V=\dfrac{h(V/A)}{\lambda}\le0.1$。（笔记批注：$Bi_V\le0.1\ /\ 0.05\ /\ 0.033$，分别对应平板 / 圆柱 / 球。）

### 一维非稳态导热分析解

!!! note "无限大平板（厚 $2\delta$，两侧对流）的数学描写"
    初始时刻温度为 $t_0$，环境温度 $t_\infty$，表面传热系数 $h$：

    $$
    \begin{cases}
    \dfrac{\partial t}{\partial\tau}=a\dfrac{\partial^2t}{\partial x^2} & (0<x<\delta,\ \tau>0)\\[2mm]
    t|_{\tau=0}=t_0 & (0\le x\le\delta)\\[1mm]
    \dfrac{\partial t}{\partial x}\Big|_{x=0}=0\\[1mm]
    h(t-t_\infty)|_{x=\delta}=-\lambda\dfrac{\partial t}{\partial x}\Big|_{x=\delta}
    \end{cases}
    $$

    可以看出，$t=f(a,\tau,\lambda,\delta,h,x)$。引入无量纲温度 $\Theta=\dfrac{\theta}{\theta_0}=\dfrac{t-t_\infty}{t_0-t_\infty}$、无量纲坐标 $X=\dfrac{x}{\delta}$、无量纲时间 $Fo=\dfrac{a\tau}{\delta^2}$，方程化为

    $$
    \frac{\partial\Theta}{\partial Fo}=\frac{\partial^2\Theta}{\partial X^2},\quad\Theta|_{Fo=0}=1,\quad\frac{\partial\Theta}{\partial X}\Big|_{X=0}=0,\quad-Bi\,\Theta|_{X=1}=\frac{\partial\Theta}{\partial X}\Big|_{X=1}
    $$

    于是 $\Theta=f(Bi,Fo,X)$：变量个数大大减少。

!!! tip "非稳态导热正规状况阶段的工程计算方法"
    当 $Fo>0.2$ 时，可采用上述分析公式求得非稳态物体的温度场及交换的热量，也可采用拟合公式法和图线法求得。

    1. **诺模图**：工程技术中，为便于计算，采用按分析解的级数第一项绘制的一些图线，叫诺模图。
    2. **海斯勒图**：诺模图中用以确定 $\theta/\theta_0$ 随 $Fo$ 及 $Bi$ 变化的曲线。首先给出 $\theta_m/\theta_0$ 随 $Fo$ 及 $Bi$ 变化的曲线（此时 $x/\delta=0$），然后确定 $\theta/\theta_m$ 的值，于是平板中任意一点的 $\theta/\theta_0$ 值便为 $\dfrac{\theta}{\theta_0}=\dfrac{\theta_m}{\theta_0}\cdot\dfrac{\theta}{\theta_m}$（$\theta_m$：平板中心的过余温度）。同样，从初始时刻到时刻 $\tau$ 物体与环境间所交换的热量，可作出 $\dfrac{Q}{Q_0}=f(Fo,Bi)$ 的曲线。图线法计算非稳态导热正规状况的优点是简洁方便，缺点是准确度有限，误差较大。

!!! tip "$Bi$ 与 $Fo$ 对温度场的影响"
    - **傅里叶数 $Fo$**：物体中各点的过余温度随时间 $\tau$ 的增加而减小，而 $Fo$ 与 $\tau$ 成正比，所以物体中各点过余温度亦随 $Fo$ 的增大而减小。（$\tau\uparrow\to Fo\uparrow\to\dfrac{\theta}{\theta_0}=\exp(-Bi\cdot Fo)\downarrow$，热扰动深入。）
    - **毕渥数 $Bi$**：$Fo$ 相同时，$Bi$ 越大，$\dfrac{\theta_m}{\theta_0}$ 越小。因为 $Bi$ 越大，意味着固体表面的换热条件越强，导致物体的中心温度越迅速地接近周围介质的温度。在极限情况下，$Bi\to\infty$ 时，意味着在过程开始瞬间物体表面温度就达到介质温度，物体中心温度变化也最迅速，所以在诺模图中 $1/Bi=0$ 时的线就是壁面温度保持恒定的第一类边界条件的解。
    - 当 $\dfrac1{Bi}>10$（即 $Bi<0.1$）时，截面上的过余温度差小于 5%；当 $Bi$ 下限一直推到 0.01 时，其分析解与集中参数法的解相差极微。
    - 由此可见：介质温度恒定的第三类边界条件下的分析解，当 $Bi\to\infty$ 时，转化为第一类边界条件下的解，$Bi\to0$ 时，则与集中参数法的解相同。

### 半无限大物体的非稳态导热

!!! definition "半无限大物体"
    几何上是指从 $x=0$ 的界面开始可以向正的 $x$ 方向及向上、向下两个方向无限延伸的物体。实际中不存在该物体，但研究物体中非稳态导热的初始阶段，可把实物看作半无限大物体处理。如：有限厚度的平板，起初有均匀温度，后其侧表面突然受到热扰动（壁温突然升高到一定值并保持不变；壁面突然受到恒定的热流量密度加热；壁面受到温度恒定的流体的加热或冷却）。当扰动的影响只局限在表面附近，而尚未进入平板内部时，就可视该平板为“半无限大”物体。

    三种边界条件：第一类 $t(0,\tau)=t_w$（温度恒定）；第二类 $q_0=-\lambda\dfrac{\partial t}{\partial x}$（恒定热流 $q_w$）；第三类 $h[t_\infty-t(0,\tau)]=-\lambda\dfrac{\partial t}{\partial x}$（与 $t_\infty$ 流体加热）。

!!! key-point "第一类边界条件下的分析解"
    初始温度均匀为 $t_0$，当 $\tau=0$ 时 $x=0$ 侧表面温度突然升高到 $t_w$ 并保持不变。数学描写：$\dfrac{\partial t}{\partial\tau}=a\dfrac{\partial^2t}{\partial x^2}\ (0<x<\infty)$；$\tau=0,\ t(x,\tau)=t_0$；$x\to\infty,\ t\to t_0$；$x=0,\ t=t_w$（边界条件）。解为

    $$
    \frac{\theta}{\theta_0}=\frac{t-t_w}{t_0-t_w}=\frac{2}{\sqrt\pi}\int_0^{\eta}e^{-\eta^2}\mathrm{d}\eta=\mathrm{erf}\left(\frac{x}{2\sqrt{a\tau}}\right)=\mathrm{erf}\,\eta,\qquad\eta=\frac{x}{2\sqrt{a\tau}}
    $$

    $\mathrm{erf}\,\eta$ 称为误差函数，它随 $\eta$ 的变化而变化，当 $\eta=2$ 时，$\theta/\theta_0=0.9953$，就是说当 $\eta\ge2$，即 $\dfrac{x}{2\sqrt{a\tau}}\ge2$ 时，该处 $x$ 的温度仍认为等于 $t_0$。由此得到两个重要参数：

    1. **从几何位置上说**，若 $x\ge4\sqrt{a\tau}$，则 $\tau$ 时 $x$ 处的温度可认为未发生变化。所以，对初始温度均匀且厚为 $2\delta$ 的平板，当其一侧温度突然变化到另一恒定温度时，若 $\delta\ge4\sqrt{a\tau}$，则在 $\tau$ 时刻之前该平板中瞬时温度场的计算可采用半无限大物体模型处理。
    2. **从时间上看**，如果 $\tau\le\dfrac{x^2}{16a}$，则此时 $x$ 处的温度可认为完全不变，所以把 $\dfrac{x^2}{16a}$ 视为**惰性时间**，即当 $\tau<\dfrac{x^2}{16a}$ 时 $x$ 处的温度可认为仍等于 $t_0$，物体中的非稳态导热可以作为半无限大物体来处理。

!!! key-point "半无限大物体的导热量（第一类边界条件）"
    物体中任意一点的热流密度：

    $$
    q_x=-\lambda\frac{\partial t}{\partial x}=-\lambda(t_0-t_w)\frac{\partial}{\partial x}(\mathrm{erf}\,\eta)=\lambda\frac{t_w-t_0}{\sqrt{\pi a\tau}}e^{-x^2/(4a\tau)}
    $$

    则表面上的热流密度为 $q_w=\lambda\dfrac{t_w-t_0}{\sqrt{\pi a\tau}}$。在时间 $[0,\tau]$ 内，半无限大物体表面与外界的换热量：

    $$
    Q=A\int_0^\tau q_w\,\mathrm{d}\tau=A\int_0^\tau\frac{\lambda(t_w-t_0)}{\sqrt{\pi a\tau}}\mathrm{d}\tau=2A\sqrt{\frac{\tau}{\pi}}\sqrt{\rho c\lambda}\,(t_w-t_0)
    $$

    由此可见，半无限大物体在第一类边界条件影响下被加热或冷却时，界面上的瞬时热流密度与时间的平方根成反比，而总的导热量与时间的平方根成正比。在时间 $[0,\tau]$ 内交换的总热量则正比于 $\sqrt{\rho c\lambda}$，**$\sqrt{\rho c\lambda}$ 称为吸热系数**，表示物体向其接触的高温物体吸热的能力。（批注：导温 $a=\dfrac{\lambda}{\rho c}$，吸热系数 $\sqrt{\rho c\lambda}$ 向高温吸热。）

!!! tip "非稳态导热问题求解思路"
    1. 解一维非稳态导热问题的基本思路：(1) 首先，用毕渥数 $Bi$ 检验是否满足集中参数法的条件，若性质所属于 $h$ 或 $\delta$ 未知，可先按集中参数法求解，然后校核是否满足集中参数法的条件。(2) 若不能用集总参数法，可采用分析解法（诺模图法或近似公式法）。(3) 若前两种方法均不能求解，则采用数值解法。
    2. 多维非稳态导热问题的求解：二维或三维非稳态导热问题的求解在一定条件下可以转化为几个一维问题解析解的乘积。方法如下：(1) 先判断是否满足乘积解法的条件。(2) 合理将一个多维问题分解成几个一维问题，用乘积解法求解。

### 作业与真题

!!! note "【3-1】（华中科技大学 2006 年考研试题）什么是时间常数？试说明时间常数对动态温度测量精确度的影响。"
    时间常数 $\tau_c=\dfrac{\rho cV}{hA}$，表示物体反映外界温度变化快慢的能力。时间常数越小，动态温度测量越精确。（$\tau_c\downarrow$ 则响应更灵敏；$\dfrac{\theta}{\theta_0}=e^{-\frac{hA}{\rho cV}\tau}$。）

!!! note "【3-2】（华中科技大学 2006 年考研试题）将一初始温度为 $T_0$ 的固体，突然置于壁面和空气温度均为 $T_\infty$ 的大房间里，空气和固体间的对流表面传热系数为 $h$，固体体积为 $V$，表面积为 $A$，密度为 $\rho$，比热容为 $c$，可认为是黑体，若假设固体内部温度分布均匀（集总参数），考虑辐射、对流和非稳态导热，写出固体温度 $T$ 随时间 $\tau$ 变化的微分方程。"
    $\dfrac{\mathrm{d}T}{\mathrm{d}\tau}=\dfrac{\dot\Phi}{\rho c}$，$\Phi_s=\sigma A\left(T^4-T_\infty^4\right)+hA(T-T_\infty)$，$\dot\Phi=\dfrac{-\Phi_s}{V}$，所以

    $$
    \frac{\mathrm{d}T}{\mathrm{d}\tau}=-\frac{\sigma A\left(T^4-T_\infty^4\right)+hA(T-T_\infty)}{\rho cV},\qquad\tau=0,\ T=T_0;\ \tau\to\infty,\ T\to T_\infty
    $$

!!! note "【3-3】（华中科技大学 2005 年考研试题）非周期性的加热或冷却过程可以分为哪两个阶段，它们各自有什么特征？"
    非周期性的加热或冷却过程可以分为非正规状况阶段和正规状况阶段。前者的温度分布依然受初始温度分布的影响，也就是说热扰动还没有扩散到整个系统，系统中仍然存在着初始状态，此时的温度场必须用无穷级数加以描述；而后者却是热扰动已经扩散到了整个系统中，系统中各个地方的温度随时间变化，此时温度分布可以用初等函数加以描述（实际是无穷级数的第一项）。（批注：边界条件决定正规状况。）

!!! note "【3-4】（华中科技大学 2005 年考研试题）写出 $Bi$ 数的定义式并解释其意义。在 $Bi\to0$ 的情况，一初始温度为 $t_0$ 的平面突然置于温度为 $t_\infty$ 的流体中冷却，如图 3-4 所示。粗略画出 $\tau=\tau_1>0$ 和 $\tau=\infty$ 时平板附近的流体和平板的温度分布。"
    $Bi=\dfrac{hl}{\lambda}$，是物体单位面积导热热阻与换热热阻之比，体现物体在非稳态下的温度分布。$Bi\to0$（工程上 $Bi<0.1$）：集总参数法，板内温度均匀，随时间整体下降，最终趋于 $t_\infty$。

!!! note "【3-5】（华中科技大学 2005 年考研试题）有一直径为 3 mm 的钢球，其密度为 $7701\ \mathrm{kg/m^3}$，比热容 $460\ \mathrm{J/(kg\cdot ^\circ C)}$，导热系数 $23\ \mathrm{W/(m\cdot K)}$。今钢球在炉内加热至 $t_1=500\,^\circ\mathrm{C}$ 后，突然放置在 $t_\infty=20\,^\circ\mathrm{C}$ 的环境中冷却，测得钢球与环境间的换热系数为 $78\ \mathrm{W/(m^2\cdot ^\circ C)}$，试计算钢球冷却到 100℃ 所需要的时间。"
    球：$\dfrac{V}{A}=\dfrac{\frac43\pi R^3}{4\pi R^2}=\dfrac13R$，$R=1.5\times10^{-3}\ \mathrm{m}$。先验证集总参数条件：

    $$
    Bi=\frac{hR}{\lambda}=\frac{78\times1.5\times10^{-3}}{23}<0.1\ \Rightarrow\ \text{可用集总参数法}
    $$

    $$
    \frac{\theta}{\theta_0}=e^{-\frac{hA}{\rho cV}\tau}\ \Rightarrow\ \frac{100-20}{500-20}=\exp\left(-\frac{78}{7701\times460}\cdot\frac{3}{1.5\times10^{-3}}\tau\right)
    $$

    $$
    \tau=\ln\frac{480}{80}\times\frac{1.5\times10^{-3}}{3}\times\frac{7701\times460}{78}=40.7\ \mathrm{s}
    $$

!!! note "【3-6】（华中科技大学 2004 年考研试题）一金属圆柱体直径 $d=100\ \mathrm{mm}$，长度为 $l=50\ \mathrm{mm}$，密度为 $7800\ \mathrm{kg/m^3}$，比热为 $460\ \mathrm{J/(kg\cdot K)}$。柱体初始温度为 700℃。若 $\tau\ge0\ \mathrm s$ 时其下底面与温度为 100℃ 的油一直保持接触，对流表面传热系数为 $h_1=200\ \mathrm{W/(m^2\cdot K)}$，其余表面绝热；$\tau\ge120\ \mathrm s$ 时，上表面再同时与温度为 20℃ 的空气保持接触，对流表面传热系数为 $h_2=40\ \mathrm{W/(m^2\cdot K)}$，而侧面仍维持绝热。假定圆柱体的导热热阻很小，同一瞬间圆柱体温度均一致，求：(1) $\tau=120\ \mathrm s$ 时圆柱体的温度。(2) $\tau=600\ \mathrm s$ 时圆柱体的温度。(3) 热平衡时圆柱体的温度。"
    (1) 直接能量守恒：$\rho cV\dfrac{\mathrm{d}t}{\mathrm{d}\tau}=h_1A(t_0-t)$（这里 $t_0=100$℃ 是油温）。令 $\theta=t-t_0$，$\dfrac{\theta}{\theta_0}=\exp\left(-\dfrac{h_1A}{\rho cV}\tau\right)$；$V=\dfrac{\pi d^2}{4}l$，$A=\dfrac{\pi d^2}{4}$，$\dfrac{A}{V}=\dfrac1l=20\ \mathrm{m^{-1}}$。$\tau=120\ \mathrm s$ 时 $\dfrac{\theta}{\theta_0}=\exp\left(-\dfrac{200\times20\times120}{7800\times460}\right)=0.875$，$\theta_0=600\,^\circ\mathrm{C}$，所以 $t=100+0.875\times600\approx625\,^\circ\mathrm{C}$。

    (2) $\tau\ge120\ \mathrm s$ 后上下两面同时换热，$\Phi_s=h_1A(t_0-t)+h_2A(t_1-t)$（$t_0=100$℃ 油温，$t_1=20$℃ 空气温度）：

    $$
    \frac{\mathrm{d}t}{\mathrm{d}\tau}=-\frac{h_1+h_2}{\rho cl}\left[t-\frac{h_1t_0+h_2t_1}{h_1+h_2}\right]
    $$

    令 $\phi=t-\dfrac{h_1t_0+h_2t_1}{h_1+h_2}$，则 $\dfrac{\phi}{\phi_0}=\exp\left(-\dfrac{h_1+h_2}{\rho cl}\tau'\right)$，$\tau'=600-120=480\ \mathrm s$（过程时间）。$\phi_0=625-86.7=538$，$\phi=0.526\phi_0\approx284$，所以 $t=\phi+\dfrac{h_1t_0+h_2t_1}{h_1+h_2}\approx369\,^\circ\mathrm{C}$（原笔记结果；用 86.7 重算约 370℃）。

    (3) 热平衡时 $\tau'\to\infty$，$\phi=0$（或 $\Phi_s=0$：$h_1(t_0-t)+h_2(t_1-t)=0$），

    $$
    t=\frac{h_1t_0+h_2t_1}{h_1+h_2}=\frac{200\times100+40\times20}{240}\approx86.7\,^\circ\mathrm{C}
    $$

    （原笔记写作 85℃，是取整，精确值约 86.7℃。）

!!! note "【3-7】（北京科技大学 2008 年考研试题）有一体积为 $V$、表面积为 $A_s$ 的物体。假设物体内部导热热阻很小，可以忽略，则物体在同一时刻各点的温度相同。物体与温度为 $t_f$ 的环境发生对流换热，换热系数为 $\alpha$。若物体热导率 $\lambda$、密度 $\rho$ 和比热 $c$ 均为已知常数，且物体初始温度为 $t_0$。请推导物体温度随时间的变化函数 $t=f(\tau)$。"
    集总参数法：$\dfrac{\theta}{\theta_0}=\exp\left(-\dfrac{\alpha A_s}{\rho cV}\tau\right)=\dfrac{t-t_f}{t_0-t_f}$，所以

    $$
    t=t_f+(t_0-t_f)\exp\left(-\frac{\alpha A_s}{\rho cV}\tau\right)=f(\tau)
    $$

!!! note "【3-8】（北京科技大学 2007 年考研试题）在用裸露热电偶测定气流的非稳定温度场时，怎样可以改善热电偶的温度响应特性？"
    在用裸露热电偶测定气流温度的场合，热电偶的时间常数是说明热电偶对流体温度变化响应快慢的指标。时间常数 $\tau_c=\dfrac{\rho cV}{hA}$，时间常数越小，热电偶越能迅速反映出流体温度的变化。$\tau_c$ 不仅取决于热电偶的几何参数 $V/A$，物性条件 $\rho c$，还与换热条件 $h$ 有关。从物理意义上说，热电偶对流体温度变化反应的快慢取决于自身的热容量 $\rho cV$ 及表面换热条件 $hA$。热容量越大，温度变化得越慢；表面换热条件越好，单位时间内传递的热量越多，则热电偶的温度越迅速接近被测流体的温度。

    批注：热容量 $\rho cV$（$\sqrt{\rho c\lambda}$ 吸热系数）；换热条件 $hA$（$\downarrow$ 则反应变差）。

!!! note "【3-9】（北京科技大学 2007 年考研试题）采用集中参数法求解物体非稳态导热时，需满足什么条件？说明为什么要满足此条件。"
    采用集中参数法求解物体非稳态导热时需满足 $Bi=\dfrac{hl}{\lambda}\le0.1$，因为只有当固体内部的导热热阻远小于表面对流换热热阻即毕渥数 $Bi$ 很小时，任何时刻固体内部的温度趋于一致，才能用集中参数法。

!!! note "【3-10】（上海交通大学 2000 年考研试题）判别能否用集中参数法求解非稳态导热问题的准则数是：① $Bi$、② $Fo$、③ $BiFo$。"
    判别能否用集中参数法求解非稳态导热问题的准则数是毕渥数 $Bi$（$Bi\le0.1$）。

!!! note "【3-11】（上海交通大学 2002 年考研试题）写出 $Bi$ 和 $Fo$ 的组成式，简述其物理意义。"
    $Bi=\dfrac{\delta h}{\lambda}$，物理意义表示固体内部单位导热面积上的导热热阻与单位表面积上的换热热阻之比，反映物体在非稳态下的温度分布。

    $Fo=\dfrac{a\tau}{l_c^2}$，物理意义表示非稳态过程进行深度的无量纲时间。

!!! note "【3-12】（上海交通大学 2002 年考研试题；编号被遮，按顺序推定）用集中参数法计算下落铝滴的初始冷却速率 $\mathrm{d}T/\mathrm{d}\tau$。若球状铝滴的直径 $d=0.5\ \mathrm{mm}$，初始温度 $T_1=1700\ \mathrm K$，下落速度 $u=1\ \mathrm{m/s}$，铝滴可看成灰体，其表面辐射率（黑度）$\varepsilon=0.2$，密度 $\rho=2100\ \mathrm{kg/m^3}$，比热 $c_p=1100\ \mathrm{J/(kg\cdot K)}$，铝滴所处的环境及空气温度 $T_\infty=300\ \mathrm K$，空气导热系数 $\lambda=0.067\ \mathrm{W/(m\cdot K)}$，运动粘度 $\nu=117.3\times10^{-6}\ \mathrm{m^2/s}$，$Pr=0.70$，空气外掠球体的对流换热规律为 $Nu=2+\left(0.4Re^{0.5}+0.06Re^{0.667}\right)Pr^{0.4}$。"
    对于可以忽略内阻、温度与空间坐标无关的物体，利用集中参数法可得导热微分方程式 $\dfrac{\mathrm{d}T}{\mathrm{d}\tau}=\dfrac{\dot\Phi}{\rho c}$，其中 $\dot\Phi$ 为广义内热源。考虑铝滴表面换热与表面辐射换热，可得下热平衡方程式：

    $$
    -\dot\Phi V=Ah(T_1-T_\infty)+A\varepsilon\sigma\left(T_1^4-T_\infty^4\right)
    $$

    由此可得下落铝滴的冷却速率为：

    $$
    \frac{\mathrm{d}T}{\mathrm{d}\tau}\bigg|_{\tau=0}=-\frac{A}{V}\cdot\frac{1}{\rho c_p}\left[h(T_1-T_\infty)+\varepsilon\sigma\left(T_1^4-T_\infty^4\right)\right]=-\frac{6}{d\rho c_p}\left[h(T_1-T_\infty)+\varepsilon\sigma\left(T_1^4-T_\infty^4\right)\right]
    $$

    根据已知条件可知空气外掠球体的雷诺数为 $Re=\dfrac{ud}{\nu}=\dfrac{1\times0.5\times10^{-3}}{117.3\times10^{-6}}=4.2626$，由对流换热规律

    $$
    Nu=2+\left(0.4\times4.2626^{0.5}+0.06\times4.2626^{0.667}\right)\times0.7^{0.4}=2.8529
    $$

    （原书解答到此截断。补算：$h=Nu\dfrac{\lambda}{d}=2.8529\times\dfrac{0.067}{0.5\times10^{-3}}\approx382\ \mathrm{W/(m^2\cdot K)}$，$\dfrac{\mathrm{d}T}{\mathrm{d}\tau}\Big|_{\tau=0}\approx-\dfrac{6}{0.5\times10^{-3}\times2100\times1100}\left[382\times1400+0.2\times5.67\times10^{-8}\times(1700^4-300^4)\right]\approx-3.3\times10^3\ \mathrm{K/s}$。）

!!! note "【3-14】（上海交通大学 2001 年考研试题）一直径 10 cm，初温 100℃ 的铜球放入 20℃ 的水中自然冷却，铜的密度为 $8000\ \mathrm{kg/m^3}$，比热为 $380\ \mathrm{J/(kg\cdot K)}$，导热系数为 $400\ \mathrm{W/(m\cdot K)}$，水与铜球的自然换热系数为 $240\ \mathrm{W/(m^2\cdot K)}$，试计算：(1) 时间常数。(2) 球的温度降到 30℃ 所需要的时间。(3) 此时所释放的总热量。"
    $V=\dfrac43\pi r^3$，$A=4\pi r^2$，$l_c=\dfrac VA=\dfrac13r=\dfrac d6$。先验 $Bi=\dfrac{h\,(d/6)}{\lambda}=\dfrac{240\times0.1/6}{400}=0.01<0.1$，可用集总参数法。

    (1) $\tau_c=\dfrac{\rho cV}{hA}=\dfrac{\rho cd}{6h}=\dfrac{8000\times380\times0.1}{6\times240}\approx211\ \mathrm s$（补算）。

    (2) $\dfrac{\theta}{\theta_0}=\exp\left(-\dfrac{hA}{\rho cV}\tau\right)=\exp\left(-\dfrac{6h}{\rho cd}\tau\right)$，$\dfrac{30-20}{100-20}=0.125$，$\tau=\tau_c\ln8\approx439\ \mathrm s$（补算）。

    (3) $Q=c\rho V(t_0-t)=c\rho\dfrac43\pi r^3(t_0-t)=380\times8000\times5.24\times10^{-4}\times70\approx1.11\times10^5\ \mathrm J$（补算）。

    瞬时热流量：$\Phi=hA(t-t_\infty)=\dfrac{t-t_\infty}{t_0-t_\infty}hA(t_0-t_\infty)=\theta_0hA\exp(-Bi\cdot Fo)$。

!!! note "【3-17】（浙江大学 2004 年考研试题）某一直径为 0.1 m、初始温度为 300 K 的轴，其密度为 $7832\ \mathrm{kg/m^3}$，导热系数为 $51.2\ \mathrm{W/(m\cdot K)}$，比热为 $541\ \mathrm{J/(kg\cdot K)}$。将该轴置于温度为 1200 K 的加热炉中，其表面对流换热系数为 $100\ \mathrm{W/(m^2\cdot K)}$，则其时间常数为＿＿；要使其中心温度达到 800 K，则放入加热炉内约需要加热＿＿分钟（用集中参数法）。"
    **答案**：$1059.3\ \mathrm s$；$14.3\ \mathrm{min}$。

    先检验是否可用集中参数法：

    $$
    Bi=\frac{hR}{\lambda}=\frac{100\times0.1/2}{51.2}=0.098<0.1
    $$

    可以采用集中参数法。时间常数（长圆柱，$V/A$：$2\pi d^2\ll\pi dl$ 忽略端面）：

    $$
    \tau_c=\frac{\rho cV}{hA}=\frac{\rho c}{h}\cdot\frac{\frac\pi4d^2l}{2\pi d^2+\pi dl}\approx\frac{\rho c}{h}\cdot\frac d4=1059.3\ \mathrm s
    $$

    由集中参数法温度场的分析解 $\dfrac{t-t_\infty}{t_0-t_\infty}=\exp\left(-\dfrac{\tau}{\tau_c}\right)$，代入 $t_0=300\ \mathrm K$、$t=800\ \mathrm K$、$t_\infty=1200\ \mathrm K$：$\dfrac{800-1200}{300-1200}=\exp\left(-\dfrac{\tau}{\tau_c}\right)$，得 $\tau=859.02\ \mathrm s=14.3\ \mathrm{min}$。

!!! note "【3-18】（浙江大学 2005 年考研试题）请解释非稳态导热分析中的集中参数法，其适用条件是什么？为何可以在这种条件下使用？"
    当固体内部的导热热阻远小于其表面的换热热阻时（$Bi\to0$），任何时刻固体内部的温度都趋于一致，以致可以认为整个固体在同一瞬间均处于同一温度下，这时所要求解的温度仅是时间 $\tau$ 的一元函数而与空间坐标无关（$t=f(\tau)$）。这种忽略物体内部导热热阻的简化分析方法称为集中参数法。

    其适用条件：$Bi=\dfrac{hl}{\lambda}\le0.1$。在这种条件下，物体中最大与最小的过余温度之差小于 5%，对于一般工程计算，此时已经足够精确地可以认为整个物体温度均匀。

!!! note "【3-19】（浙江大学 2000 年考研试题）导热集中参数系统的热惯性可由时间常数 $\tau_c$ 来描述，其影响因素为＿＿。"
    $\tau_c=\dfrac{\rho cV}{hA}$：取决于物体自身的热容量 $\rho cV$ 以及表面换热条件 $hA$。

!!! note "【3-20】（浙江大学 2006 年考研试题）为什么玻璃体温计测体温必须在测温点放置一定的时间？如果你来设计体温计，有哪些方法可以缩短测温的放置时间？"
    对于玻璃体温计的分析可以简化为分析玻璃体中水银的非稳态导热问题。由于玻璃体中水银较少，所以可以用集中参数法。根据集中参数法的分析解可知，时间参数为 $\tau=\rho cV/(hA)$。

    由此可知，玻璃体中的物质热容量 $\rho cV$ 越小、玻璃体的表面换热条件越好，那么温度变化越快。由于水银的热容量比较大，那么在表面换热条件一定的条件下，温度变化较慢，时间常数较大。所以，玻璃体温计测体温必须在测温点放置一定的时间。根据时间参数的定义式可知，要缩短测温的放置时间必须从减小物质的热容量 $\rho cV$、增大表面换热条件 $hA$，以缩短测温的放置时间。

!!! note "【3-21】（上海九校联考 2002 年考研试题）一块厚度为 $2\delta$（$-\delta\le x\le\delta$）的大平板，与温度为 $t_f$ 的流体处于热平衡。当时间 $\tau>0$ 时，左侧流体温度升高并保持为恒定温度 $2t_f$。假定平板两侧表面传热系数相同，当 $Bi=\dfrac{h\delta}{\lambda}\to0$ 时，试确定达到新的稳态时平板中心及两侧表面的温度，画出相应的板内及流体侧温度分布的示意性曲线，并做简要说明。"
    本问题的传热过程包括以下三个环节：高温流体与平板之间的对流传热；板内热传导；平板与低温流体之间的对流传热。当 $Bi\to0$ 时，平板内部的导热热阻几乎可以忽略，此时可以认为任意时刻平板中各点温度接近均匀，因而可以认为左右两侧壁温均为 $t_w=t_c$。

    高温流体与平板之间对流传热热流量：$\Phi=hA(2t_f-t_w)$ ②；平板与低温流体之间对流传热热流量：$\Phi=hA(t_w-t_f)$ ③。由 ②、③ 式可知：

    $$
    t_w=t_c=1.5\,t_f
    $$

    所以达到新的热稳态时，平板中心与两侧表面温度为 $1.5t_f$。

!!! note "【3-40】（北京航空航天大学 2005—2006 学年第 2 学期期末考试试题）什么是时间常数？用热电偶测量温度变化着的气流温度时如何提高测量精度？"
    时间常数 $\tau_c=\dfrac{\rho cV}{hA}$。用热电偶测量温度变化着的气流温度时应尽可能减小时间常数。在热电偶材料一定时，增大对流传热系数，减小体积，增大面积，或减小体积面积比。

!!! note "【3-41】（华中科技大学 2003—2004 学年第 2 学期期末考试试题）非周期性的加热或冷却过程可以分为哪两个阶段，它们各自有什么特征？"
    非周期性的加热或冷却过程可以分为初始状况阶段（即非正规状况阶段）和正规状况阶段。前者的温度分布依然受初始温度分布的影响，也就是说热扰动还没有扩散到整个系统，系统中仍然存在着初始状态，此时的温度场必须用无穷级数加以描述；而后者却是热扰动已经扩散到了整个系统，系统中各个地方的温度都随时间变化，此时温度分布可以用初等函数加以描述。

!!! note "【3-42】（华中科技大学 2003—2004 学年第 2 学期期末考试试题）时间常数是从什么导热问题中定义出来的？它与哪些因素有关？同一种物体导热过程中的时间常数是不是不变的？"
    时间常数是从导热问题的集中参数系统分析中定义出来的，为 $\tau_c=\dfrac{\rho cV}{hA}$，从中不难看出，它与系统（物体）的物性、形状大小相关，且与环境状况（换热状况）紧密相联。因此，**同一物体处于不同环境其时间常数是不一样的。**

!!! note "【3-43】（西安交大、浙大、上海交大等九校 2002 年期末联考试题）一块厚度为 $2\delta$（$-\delta\le x\le\delta$）的大平板，与温度为 $t_f$ 的流体处于热平衡。当时间 $\tau>0$ 时，左侧流体温度升高并保持为恒定温度 $2t_f$。假定平板两侧表面传热系数相同，当 $Bi=\dfrac{h\delta}{\lambda}\to0$ 时，试确定达到新的稳态时平板中心及两侧表面的温度，画出相应的板内及流体侧温度分布的示意性曲线，并做简要说明。"
    $Bi\to0$ 时，内热阻 $\to0$，$t_{w1}=t_{w2}=t_c=\dfrac12(2t_f+t_f)=1.5t_f$。（与【3-21】同一题。）

!!! note "【3-44】（中国石油大学〈华东〉2005—2006 学年第 2 学期期末考试试题）非稳态导热物体可以用集中参数法分析的条件是什么？"
    导热物体内部导热热阻忽略不计，即任一时刻物体内温度相同。实用判别条件为：$Bi<0.1$ 或 $Bi_v<0.1M$（$M$ 是与物体几何形状有关的无量纲数）。

---

## 第四章 · 导热问题的数值解法

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span></div>

!!! info "章节概览"
    内点和边界点离散方程的建立。4.2.1、4.3.2、4.3.3、4.5.2、4.5.3、4.6 前人整理为不考。

!!! warning "施工中"
    正文讲解还没写，目前先转录了笔记扫描件里的理论要点、推导、作业和考研真题，原样转录，题号和出处沿用笔记；标“补算”“核对”的是转录时补充的内容。

### 数值解法的基本步骤

!!! tip "区域离散与迭代求解（教材 4.1–4.3）"
    - **区域离散化**：用一系列与坐标轴平行的网格线把求解区域划分成许多子区域，用网格线的交点作为需要确定温度值的空间位置，称为**节点（结点）**。节点的位置用该节点在两个方向上的标号 $m,n$ 表示。相邻两节点间的距离称**步长**，记为 $\Delta x,\Delta y$。每个节点都可以看成是以它为中心的一个小区域的代表，把节点代表的小区域称为**元体**（又叫控制容积）。
    - **设立迭代初场**：代数方程组的求解方法有直接解法与迭代解法，传热问题的有限差分法中主要采用迭代法。采用迭代法求解时，需对被求的温度场预先设定一个解，这个解称为初场，并在求解过程中不断改进。
    - **求解代数方程组**：除已知温度的边界节点外，其余 $(M-1)\times N$ 个节点均需建立离散方程，共有 $(M-1)\times N$ 个方程，构成一个封闭的代数方程组。
      1. 线性代数方程组：代数方程一经建立，其中各项系数在整个求解过程中不再变化。
      2. 非线性代数方程组：代数方程一经建立，其中各项系数在整个求解过程中不断更新。
    - **收敛判断**：指迭代法求解代数方程是否收敛，即本次迭代计算所得之解与上一次迭代计算所得之解的偏差是否小于允许值。
    - 关于变物性（物性为温度的函数）导热问题，建立的离散方程，四个邻点温度的系数不是常数，而是温度的函数，在迭代计算时这些系数应不断更新，这是非线性问题。

### 内部节点离散方程的建立

!!! key-point "泰勒展开（中心差分）"
    在数值计算时，用三个相邻节点上的值近似表示二阶导数的表达式即可，则相应的略去 $O(\Delta x^2)$：

    $$
    \frac{\partial^2t}{\partial x^2}\bigg|_{m,n}=\frac{t_{m+1,n}-2t_{m,n}+t_{m-1,n}}{\Delta x^2},\qquad
    \frac{\partial^2t}{\partial y^2}\bigg|_{m,n}=\frac{t_{m,n+1}-2t_{m,n}+t_{m,n-1}}{\Delta y^2}
    $$

    这是二阶导数的差分表达式，称为中心差分。代入导热问题的控制方程 $\dfrac{\partial^2t}{\partial x^2}+\dfrac{\partial^2t}{\partial y^2}=0$，得：

    $$
    \frac{t_{m+1,n}-2t_{m,n}+t_{m-1,n}}{\Delta x^2}+\frac{t_{m,n+1}-2t_{m,n}+t_{m,n-1}}{\Delta y^2}=0
    $$

    批注：一阶导数的三种差分——向前差分 $\dfrac{t_{k+1}-t_k}{\Delta x}$，向后差分 $\dfrac{t_k-t_{k-1}}{\Delta x}$，中心差分 $\dfrac{t_{k+1}-t_{k-1}}{2\Delta x}$；二阶导数 $\left(\dfrac{\partial^2t}{\partial x^2}\right)_k\to\dfrac{t_{k+1}-2t_k+t_{k-1}}{\Delta x^2}$（中心差分）。

!!! key-point "热平衡法（能量平衡法）"
    能量平衡法的本质是导热傅里叶定律及能量守恒定律的具体体现。**取导入为正**，得到 = 失去（导入元体的热量 + 内热源 = 导出元体的热量）。

    对内部节点：

    $$
    (-\lambda\Delta y)\frac{t_{m,n}-t_{m-1,n}}{\Delta x}+(-\lambda\Delta x)\frac{t_{m,n}-t_{m,n-1}}{\Delta y}=(-\lambda\Delta y)\frac{t_{m+1,n}-t_{m,n}}{\Delta x}+(-\lambda\Delta x)\frac{t_{m,n+1}-t_{m,n}}{\Delta y}
    $$

    即得到与泰勒级数展开法相同的结论。

!!! key-point "用热平衡法导出典型边界点上的离散方程"
    假设物体具有内热源 $\dot\Phi$（不必均匀分布），而且边界上有向该元体传递的热流密度 $q_w$。

    **平直边界节点**（半个元体）：

    $$
    \lambda\Delta y\frac{t_{m-1,n}-t_{m,n}}{\Delta x}+\lambda\frac{\Delta x}{2}\frac{t_{m,n+1}-t_{m,n}}{\Delta y}+\lambda\frac{\Delta x}{2}\frac{t_{m,n-1}-t_{m,n}}{\Delta y}+q_w\Delta y+\dot\Phi\frac{\Delta x\Delta y}{2}=0
    $$

    （笔记里按“导入 = 导出”写成，左端为从左、下导入，加上 $q_w\Delta y$ 与内热源 $\dot\Phi\frac{\Delta x\Delta y}{2}$，右端为向上导出。）

    **外部角点**（只代表 $1/4$ 个以 $\Delta x,\Delta y$ 为边长的元体）：假设边界上有向该元体传递的热流密度为 $q_w$，由能量守恒定律得其热平衡式

    $$
    \lambda\frac{\Delta y}{2}\frac{t_{m-1,n}-t_{m,n}}{\Delta x}+\lambda\frac{\Delta x}{2}\frac{t_{m,n-1}-t_{m,n}}{\Delta y}+q_w\frac{\Delta x+\Delta y}{2}+\dot\Phi\frac{\Delta x\Delta y}{4}=0
    $$

    **内角顶**（教材图 4-4，节点代表 $3/4$ 个元体）：以含有内热源及第三类边界条件（$h_1,t_{f1}$）的内角顶为例，教材式 (4-3)：

    $$
    \lambda\Delta y\frac{t_{m-1,n}-t_{m,n}}{\Delta x}+\lambda\Delta x\frac{t_{m,n+1}-t_{m,n}}{\Delta y}+\lambda\frac{\Delta y}{2}\frac{t_{m+1,n}-t_{m,n}}{\Delta x}+\lambda\frac{\Delta x}{2}\frac{t_{m,n-1}-t_{m,n}}{\Delta y}+\frac34\Delta x\Delta y\dot\Phi_{m,n}+\left(\frac{\Delta x}{2}+\frac{\Delta y}{2}\right)h_1\left(t_{f1}-t_{m,n}\right)=0
    $$

    同理可以导出其他几种类型边界节点的离散方程。

!!! tip "讨论有关 $q_w$ 的三种情况"
    1. 若是绝热边界，令上式 $q_w=0$ 即可。
    2. 若 $q_w\ne0$ 时，流入元体，$q_w$ 取正；流出元体，$q_w$ 取负，使用上述公式。
    3. 若属对流边界，则 $q_w=h(t_f-t_{m,n})$，将 $q_w$ 代入上式即可。$\Delta x=\Delta y$ 时，对于平直边界：出现的无量纲数 $\dfrac{h\Delta x}{\lambda}$ 是以网格步长 $\Delta x$ 为特征长度的毕渥数，即为 $Bi_\Delta$，称为**网格毕渥数**。

!!! note "例：稳态、无内热源、常物性的圆截面直肋，求 $m$、$M$ 节点方程（$A_c=\pi d^2/4$，$P=\pi d$）"
    $m$ 点（内部节点）：

    $$
    \left(-\lambda A_c\frac{t_m-t_{m-1}}{\Delta x}\right)+hP\Delta x\,(t_\infty-t_m)=\left(-\lambda A_c\frac{t_{m+1}-t_m}{\Delta x}\right)
    $$

    $M$ 点（肋端节点，半个元体加端面）：

    $$
    \left(-\lambda A_c\frac{t_M-t_{M-1}}{\Delta x}\right)+h\left(P\frac{\Delta x}{2}+A_c\right)(t_\infty-t_M)=0
    $$

### 代数方程的求解方法

!!! key-point "迭代法与收敛判据"
    导热问题的所有离散方程组成一个封闭的代数方程组后，求解代数方程组就可以得到各个节点的温度值，也就求解出了温度场。线性代数方程组的求解方法有消元法、矩阵求逆法、迭代法等，导热数值计算中常用两种迭代法。

    **1. 简单迭代法**：设 $n$ 个节点的温度满足 $n$ 元方程组 $a_{i1}t_1+a_{i2}t_2+\cdots+a_{in}t_n=b_i$（$a_{ij}$、$b_i$ 为常数，且 $a_{ii}\ne0$）。改写为显函数形式 $t_i=\dfrac{1}{a_{ii}}\left(b_i-\sum_{j\ne i}a_{ij}t_j\right)$。先假设 $t_1^0,t_2^0,\dots,t_n^0$ 为方程组的解，代入各式求出另一组温度值 $t_1^1,\dots,t_n^1$，依次迭代，直到满足 $\max|t_i^k-t_i^{k-1}|\le\varepsilon$，认为 $t_1^k,\dots,t_n^k$ 就是方程的解。

    **2. 高斯–塞德尔迭代法**：在简单迭代法的基础上加以改进，主要区别是在迭代运算过程中总使用最新算出的数据。例如第一次迭代时 $t_1^1=\dfrac{1}{a_{11}}\left(b_1-a_{12}t_2^0-\cdots\right)$，$t_2^1=\dfrac{1}{a_{22}}\left(b_2-a_{21}t_1^1-a_{23}t_3^0-\cdots\right)$，……。高斯–塞德尔迭代法比简单迭代法收敛速度更快。

    当节点数很多时，用迭代法显然是一种有效的方法，即根据离散方程组不断采用节点温度之最新值代替假定值，直到收敛。一般采用下式判断迭代是否收敛：

    $$
    \max\left|\frac{t_i^{(k)}-t_i^{(k+1)}}{t_{\max}^{(k)}}\right|<\varepsilon
    $$

    其中上标 $(k)$ 及 $(k+1)$ 表示迭代次数，$t_{\max}^{(k)}$ 表示第 $k$ 次迭代计算的最大值，$\varepsilon$ 为事先给定的允许偏差，一般在 $10^{-3}\sim10^{-6}$ 之间。

    **收敛判据（对角占优）**：每个迭代变量的系数（中心节点）大于等于其他之和，即 $\dfrac{|a_{i1}|+\cdots}{|a_{ii}|}\le1$（不含 $a_{ii}$ 的各系数绝对值之和不超过 $|a_{ii}|$）——一定收敛。

### 非稳态导热问题的数值解法

!!! tip "非稳态与稳态数值解的区别"
    非稳态导热与稳态导热二者微分方程的区别在于控制方程中多了一个非稳态项 $\dfrac{\partial t}{\partial\tau}$，其中扩散项的离散方法与稳态导热一样。非稳态导热数值解法有如下特点：

    1. 非稳态导热微分方程多了非稳态项，因此单值性条件中增加了初始条件。
    2. 除了对空间域进行离散外，还需要对时间域离散。
    3. 利用热平衡法导出节点温度方程时需要考虑控制容积的热力学能随时间的变化。
    4. 由于时间和空间同时离散，在有些情况下空间步长和时间步长不能任意选择，否则会带来节点温度方程求解的稳定性问题。

!!! key-point "一维非稳态导热：显式差分格式与稳定性条件"
    以第三类边界条件下常物性、无内热源大平板的一维非稳态导热问题为例，其导热微分方程为 $\dfrac{\partial t}{\partial\tau}=a\dfrac{\partial^2t}{\partial x^2}$。时间导数的三种差分：

    $$
    \frac{\partial t}{\partial\tau}\bigg|_{n,i}=\frac{t_n^{(i+1)}-t_n^{(i)}}{\Delta\tau}\ (\text{向前差分})=\frac{t_n^{(i)}-t_n^{(i-1)}}{\Delta\tau}\ (\text{向后差分})=\frac{t_n^{(i+1)}-t_n^{(i-1)}}{2\Delta\tau}\ (\text{中心差分})
    $$

    **显式差分格式**（时间向前差分，空间中心差分）：

    $$
    \frac{t_n^{(i+1)}-t_n^{(i)}}{\Delta\tau}=a\frac{t_{n+1}^{(i)}-2t_n^{(i)}+t_{n-1}^{(i)}}{\Delta x^2}
    \ \Rightarrow\
    t_n^{(i+1)}=Fo_\Delta\left(t_{n+1}^{(i)}+t_{n-1}^{(i)}\right)+(1-2Fo_\Delta)\,t_n^{(i)},\qquad Fo_\Delta=\frac{a\Delta\tau}{\Delta x^2}
    $$

    此式为内部节点温度方程的显式差分格式。根据上式可以得到两点结论：

    1. 任意一个内部节点 $n$ 在 $(i+1)$ 时的温度都可以由该节点及其相邻节点在 $i$ 时刻的温度由上式直接求出，不必联立求解方程组，这是显式差分格式的优点。这样就可以从初始温度出发依次求出各时刻的节点温度。**计算工作量小，对步长有限制，出现不合理振荡解。**
    2. 必须满足显式差分格式的**稳定性条件**，即 $1-2Fo_\Delta\ge0$，得到

    $$
    Fo_\Delta=\frac{a\Delta\tau}{\Delta x^2}\le\frac12
    $$

    稳定性条件说明，一旦空间步长 $\Delta x$ 或时间步长 $\Delta\tau$ 的数值确定之后，另一个步长的数值就不能任意选择，必须满足稳定性条件。

!!! note "隐式差分格式与边界节点的离散方程"
    **隐式差分**：$\dfrac{t_n^{(i+1)}-t_n^{(i)}}{\Delta\tau}=a\dfrac{t_{n+1}^{(i+1)}-2t_n^{(i+1)}+t_{n-1}^{(i+1)}}{\Delta x^2}$，有 3 个未知数，计算量大，步长无限制，没有解振荡。

    **边界节点**（节点 $N$ 为对流边界，节点 1 为绝热的对称面）：对 $n=1,2,\dots,N-1$ 有 $t_n^{(i+1)}=Fo_\Delta\left(t_{n+1}^{(i)}+t_{n-1}^{(i)}\right)+(1-2Fo_\Delta)t_n^{(i)}$（内部：$Fo_\Delta=\dfrac{a\Delta\tau}{\Delta x^2}\le\dfrac12$）。

    对 $n=N$（边界节点），根据热平衡：$\rho c\dfrac{\Delta x}{2}\dfrac{t_N^{(i+1)}-t_N^{(i)}}{\Delta\tau}=h(t_f-t_N^{(i)})+(-\lambda)\dfrac{t_N^{(i)}-t_{N-1}^{(i)}}{\Delta x}$，得

    $$
    t_N^{(i+1)}=t_N^{(i)}\left(1-2Fo_\Delta Bi_\Delta-2Fo_\Delta\right)+2Fo_\Delta t_{N-1}^{(i)}+2Fo_\Delta Bi_\Delta t_f,\qquad Bi_\Delta=\frac{h\Delta x}{\lambda}
    $$

    对流边界的稳定性条件：$1-2Fo_\Delta Bi_\Delta-2Fo_\Delta\ge0$，即

    $$
    Fo_\Delta\le\frac{1}{2(1+Bi_\Delta)}\quad\text{（在第三类边界条件（对流）下更苛刻）}
    $$

### 作业与真题

!!! note "【4-1】（西安交通大学 2005 年考研试题）如图 4-9 所示出了常物性、有均匀内热源 $\dot\Phi$ 的二维稳态导热问题局部边界区域的网格配置，试用热平衡法建立节点 0 的离散方程（有限差分方程，$\Delta x\ne\Delta y$）。"
    节点 0 位于内角顶（代表 $3/4$ 个元体，下侧、右侧外边界为对流 $h,t_\infty$）。取导入为正，各邻点导入的热量、对流换热量与内热源之和为零：

    $$
    \lambda\Delta y\frac{t_1-t_0}{\Delta x}+\lambda\frac{\Delta x}{2}\frac{t_4-t_0}{\Delta y}+\lambda\frac{\Delta y}{2}\frac{t_2-t_0}{\Delta x}+\lambda\Delta x\frac{t_3-t_0}{\Delta y}+h\frac{\Delta x+\Delta y}{2}(t_\infty-t_0)+\frac34\dot\Phi\Delta x\Delta y=0
    $$

!!! note "【4-2】（上海交通大学 2001 年考研试题）二维无内热源稳态导热问题，网格划分如图所示，试导出图 4-10 中节点 2 的节点方程。已知顶部环境温度为 $t_f$，对流换热系数 $h$，材料 $A$ 的导热系数为 $\lambda_A$，材料 $B$ 的导热系数为 $\lambda_B$。"
    节点 2 在顶部边界上，左半元体为材料 $A$，右半元体为材料 $B$：

    $$
    \lambda_A\frac{\Delta y}{2}\frac{t_1-t_2}{\Delta x}+(\lambda_A+\lambda_B)\frac{\Delta x}{2}\frac{t_5-t_2}{\Delta y}+\lambda_B\frac{\Delta y}{2}\frac{t_3-t_2}{\Delta x}+h\Delta x\,(t_f-t_2)=0
    $$

!!! note "【4-3】（上海交通大学 2000 年考研试题）试导出二维稳态导热问题时左上拐角节点 $(i,j)$ 的能量守恒表达式，即有限差分方程式（不需要展开、化简）。已知右侧壁绝热；顶端处于温度为 $t_f$、换热系数为 $h$ 的冷流体环境，同时受外界辐射 $q_r\ (\mathrm{W/m^2})$ 照射；有内热源 $\dot\Phi\ (\mathrm{W/m^3})$；网络 $\Delta x=\Delta y$；材料导热系数为 $\lambda$。"
    取图 4-12 的灰色单元，有热传导、对流换热和热辐射，并且考虑内热源，得到的热平衡方程式：$\Phi_{\text{内}}+\Phi_{\text{热传导}}+\Phi_{\text{对流}}+\Phi_{\text{辐射}}=0$，即

    $$
    h\frac{\Delta x}{2}(t_f-t_{i,j})+q_r\frac{\Delta x}{2}+\left(-\lambda\frac{\Delta y}{2}\frac{t_{i,j}-t_{i-1,j}}{\Delta x}\right)+\left(-\lambda\frac{\Delta x}{2}\frac{t_{i,j}-t_{i,j-1}}{\Delta y}\right)+\dot\Phi\frac{\Delta x\Delta y}{4}=0
    $$

!!! note "【4-4】（上海九校联考 2002 年考研试题）图 4-13 给出了常物性、有均匀内热源 $\dot\Phi$、二维稳态导热问题局部边界区域的网格配置，试用热平衡法建立节点 0 的有限差分方程式（设 $\Delta x=\Delta y$）。"
    如图 4-14 所示，0 单元为内部角点，代表 $3/4$ 个元体：

    $$
    \left(-\lambda\Delta y\frac{t_0-t_1}{\Delta x}\right)+\left(-\lambda\frac{\Delta x}{2}\frac{t_0-t_4}{\Delta y}\right)+\dot\Phi\cdot\frac34\Delta x\Delta y+h(t_\infty-t_0)\frac{\Delta x+\Delta y}{2}
    =\left(-\lambda\Delta x\frac{t_3-t_0}{\Delta y}\right)+\left(-\lambda\frac{\Delta y}{2}\frac{t_2-t_0}{\Delta x}\right)
    $$

!!! note "【4-5】（重庆大学 2008 年考研试题；编号被遮，按顺序推定）如图 4-16 所示，一维平壁的非稳态导热，已知边界面周围流体温度 $t_f$ 和边界面与流体之间的表面传热系数 $h$，取步长为 $\Delta x$。针对边界节点 1，应用热平衡法推导出数值求解的显式差分格式，并给出数值求解的稳定性条件。"
    $Fo=\dfrac{a\Delta\tau}{\Delta x^2}=\dfrac{\lambda\Delta\tau}{\rho c\Delta x^2}$，$Bi=\dfrac{h\Delta x}{\lambda}$。节点 1 代表半个元体，热力学能增量 $\mathrm{d}U=\Phi_\lambda+\Phi_h$：

    $$
    \rho c\frac{\Delta x}{2}\frac{t_1^{k+1}-t_1^k}{\Delta\tau}=h\left(t_f-t_1^k\right)+\lambda\frac{t_2^k-t_1^k}{\Delta x}
    $$

    $$
    t_1^{k+1}=t_1^k+\frac{2h\Delta\tau}{\rho c\Delta x}\left(t_f-t_1^k\right)+\frac{2\lambda\Delta\tau}{\rho c\Delta x^2}\left(t_2^k-t_1^k\right)
    =\left(1-2Bi\,Fo-2Fo\right)t_1^k+2Fo\,t_2^k+2Bi\,Fo\,t_f
    $$

    稳定性条件：$t_1^k$ 前的系数不能为负，$1-2Bi\,Fo-2Fo\ge0$，即

    $$
    Fo\le\frac{1}{2(Bi+1)}
    $$

---

## 第五章 · 对流传热的理论基础

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：概念要讲得出，平板层流会算</span></div>

!!! info "章节概览"
    对流换热微分方程组、边界层、外掠平板分析解、相似原理。5.1.2、5.4.4、5.4.5、5.5.3、5.6 前人整理为不考。

    本章几乎是“概念题”的富矿：往年简答里的“暖气片放哪、冬天有风更冷、冷油器强化哪一侧、Pr 数的意义”都从这里来。计算则集中在 **外掠平板层流**（$Nu_x=0.332Re_x^{1/2}Pr^{1/3}$），公式记牢、会判层流和定性温度就够。

!!! note "整理说明"
    本章依据对流笔记（教材第 5 章配套的批注笔记，第 2–7 页）整理成讲义：按知识点重排，题目放在对应知识点下面。题号和出处沿用笔记；标“补充”“补算”的是整理时我加的解释或计算，不是笔记原文；题号被批注遮住、按顺序推定的会注明。

### 对流传热的基本问题

!!! definition "对流传热与对流传热系数 $h$"
    流体流过固体表面时，流体与壁面之间的热量交换称为对流传热。工程上用牛顿冷却公式描述：

    $$
    q=h\,(t_w-t_f),\qquad \Phi=hA\,\Delta t
    $$

    $h$ 不是物性，而是 **过程量**：它由流场、物性、几何、有无相变共同决定，研究对流传热的全部目的就是求 $h$。

**影响 $h$ 的因素**（笔记第 2 页）：

- 流动起因：强制对流的 $h$ 一般大于自然对流；
- 有无相变：有相变（沸腾、凝结）的 $h$ 远大于无相变；
- 流态：湍流 $h$ 大于层流；
- 几何：管内、外掠、管束、竖壁、横管……各有各的关联式；
- 物性：$\lambda$、$\rho c_p$、粘度 $\eta$ 等，一般用“定性温度”来取。

!!! key-point "壁面处的热量传递是导热，但 $h$ 取决于流场"
    壁面上流体速度为零（无滑移），所以紧贴壁面的那层流体里热量只能靠导热传递：

    $$
    q=-\lambda\left.\frac{\partial t}{\partial y}\right|_{y=0}=h\,\Delta t
    \quad\Longrightarrow\quad
    h=-\frac{\lambda}{\Delta t}\left.\frac{\partial t}{\partial y}\right|_{w}
    $$

    $\Delta t$、$\lambda$ 一定时，**壁面处温度梯度越大，$h$ 越大**。流场通过影响温度场来影响 $h$——这正是后面所有“强化传热就是把边界层变薄”说法的出发点。

!!! warning "易错：谁决定对流传热强度"
    - 题 5-11（西安交大 2003）：“对流传热强度只取决于壁面处流体的温度梯度，所以流体速度梯度不影响换热”——**错**。$h=-\frac{\lambda}{\Delta t}\frac{\partial t}{\partial y}\big|_w$ 里的温度场既随时间变，也随空间变，而速度场通过 $u,v$ 进入能量方程，会改变温度场，进而改变 $h$。
    - 题 5-36（北航 2006–2007）：“对流传热系数只与流体掠过固体壁面的速度有关”——**错**（还与物性、几何、流态等有关）。
    - 题 5-37、5-38（北航）：“流体温度高于壁面温度时，流体总是被冷却”——答案都是 **错**（笔记只给了结论，没给理由）。

### 对流换热微分方程组

!!! definition "二维、常物性、不可压缩牛顿流体、无内热源、忽略粘性耗散"
    **连续性方程**（质量守恒）：

    $$
    \frac{\partial u}{\partial x}+\frac{\partial v}{\partial y}=0
    $$

    **动量方程**（纳维–斯托克斯方程，$x$ 方向；$y$ 方向同理）：

    $$
    \rho\left(\frac{\partial u}{\partial\tau}+u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}\right)=F_x-\frac{\partial p}{\partial x}+\mu\left(\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}\right)
    $$

    **能量方程**（热力学第一定律用于控制容积）：

    $$
    \frac{\partial t}{\partial\tau}+u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}=a\left(\frac{\partial^2t}{\partial x^2}+\frac{\partial^2t}{\partial y^2}\right),\qquad a=\frac{\lambda}{\rho c_p}
    $$

    有内热源时右边再加 $\dot\Phi/(\rho c_p)$。

能量方程的物理意义：左边是温度随时间的变化加 **对流项**（流体带着热量走），右边是 **扩散项**（导热）。没有流动（$u=v=0$）时，它就退化为第二章的导热微分方程——这是理解它最快的办法。

**边界条件**：对流换热问题一般只给第一类（壁温）或第二类（热流）边界条件，**不给第三类**，因为对流换热的目的就是要求出 $h$，第三类里 $h$ 是未知量。

!!! note "题 5-17（浙大 2004）三维非稳态能量方程"
    完整形式（我把笔记里 $\mu\frac{\partial t}{\partial x}$ 的印刷错误改回了 $u\frac{\partial t}{\partial x}$）：

    $$
    \frac{\partial t}{\partial\tau}+u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}+w\frac{\partial t}{\partial z}=\frac{\lambda}{\rho c_p}\left(\frac{\partial^2t}{\partial x^2}+\frac{\partial^2t}{\partial y^2}+\frac{\partial^2t}{\partial z^2}\right)+\Phi
    $$

    题 5-16（浙大 2005）问 $u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}=a\frac{\partial^2t}{\partial y^2}$ 是什么方程、$a$ 是什么：二维、稳态、无内热源、不可压缩、常物性的对流传热能量守恒（边界层能量）方程，$a$ 为热扩散率。

!!! tip "题 5-5（华中科大 2004）稳态强制对流边界层能量方程及各项含义"
    $$
    u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}=a\frac{\partial^2t}{\partial y^2}
    $$

    等号左边是 **对流项**，右边是 **扩散项**（只剩 $y$ 方向）。

### 边界层理论

!!! definition "速度边界层与热边界层"
    - **速度（流动）边界层**：固体表面附近流体速度发生剧烈变化的薄层。厚度 $\delta$ 通常取 $u/u_\infty=0.99$ 处。边界层外速度梯度几乎为零，可当作理想流体。
    - **热（温度）边界层**：固体表面附近流体温度发生剧烈变化的薄层。厚度 $\delta_t$ 取 $\dfrac{t_w-t}{t_w-t_\infty}=0.99$ 处（即温度达到来流温度 99% 的位置）。

**平板边界层的发展**：层流 → 过渡 → 湍流；以 $Re_x=\dfrac{u_\infty x}{\nu}$ 判别，临界 $Re_c$ 在 $2\times10^5\sim3\times10^6$ 之间，**平板通常取 $5\times10^5$**。湍流边界层贴壁处仍有一层极薄的层流底层。

!!! key-point "边界层概念的意义（题 5-22 华北电力 2005）"
    把流场分成 **主流区**（理想流体、可用无粘性方程）和 **边界层区**（要考虑粘性）。边界层很薄，$\delta\ll l$，所以边界层内沿主流方向的二阶导数项 $\partial^2/\partial x^2$ 可以忽略，方程组大大简化，从而使对流换热微分方程组能求解。边界层的概念可推广到对流换热问题中。

边界层方程（二阶偏微分，抛物型）：

$$
u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}=-\frac{1}{\rho}\frac{\mathrm dp}{\mathrm dx}+\nu\frac{\partial^2u}{\partial y^2},\qquad
u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}=a\frac{\partial^2t}{\partial y^2}
$$

!!! tip "边界层动量方程各项的物理意义，方程类型（题 5-1 华中科大 2006）"
    $\rho\left(u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}\right)$：流体运动产生的 **惯性力**；$-\frac{\mathrm dp}{\mathrm dx}$：**静压力**（压力梯度）；$\mu\frac{\partial^2u}{\partial y^2}$：**粘性力**。

    类型：**抛物线型非线性偏微分方程**，物理特征是 **上游影响下游，而下游不影响上游**。

!!! tip "题 5-2（华中科大 2005）边界层能量方程与完整能量方程相比最重要的特点"
    主流方向的扩散项（$\partial^2t/\partial x^2$）被略去，方程变成抛物型，上游影响下游而下游不影响上游。

### 外掠平板层流的分析解

平板层流边界层的相似解（定性温度 $t_m=\dfrac{t_w+t_\infty}{2}$，特征长度 $x$ 或 $L$，特征速度 $u_\infty$）：

$$
\frac{\delta}{x}=\frac{5.0}{\sqrt{Re_x}},\qquad
Nu_x=0.332\,Re_x^{1/2}Pr^{1/3},\qquad
\frac{\delta}{\delta_t}\approx Pr^{1/3}
$$

平均值（长度 $L$ 上积分，得到局部值的 2 倍）：

$$
Nu_L=0.664\,Re_L^{1/2}Pr^{1/3}=2\,Nu_x\big|_{x=L},\qquad \bar h=2h_x\big|_{x=L}
$$

!!! warning "易错：局部与平均"
    - $Nu_x=0.332\cdots$ 算的是 **局部** $h_x$，$h_x\propto x^{-1/2}$，前缘处最大、向后下降；$Nu_L=0.664\cdots$ 算的是整个板长上的 **平均** $\bar h$，数值上恰好是 $x=L$ 处局部值的两倍。
    - 必须先检验 $Re<5\times10^5$（层流）才能用这两个公式。
    - 求总热量时用平均值：$\Phi=\bar hA(t_w-t_\infty)$；若题目只给局部公式，就沿 $x$ 积分（见例 5-23）。

!!! note "题 5-18（浙大 2000）紊流自然对流 $h$ 与竖壁高度的关系"
    答案：**零次方**（$h$ 与高度无关）。补充：紊流自然对流 $Nu\propto(GrPr)^{1/3}$，而 $Gr\propto H^3$，所以 $h=Nu\lambda/H\propto H^{3\cdot\frac13-1}=H^0$。（笔记里的解释套用了强制对流平板公式，不太对口，这里用自然对流关联式说明。）

!!! tip "题 5-19（西交 2005）为什么使层流边界层变薄可以强化传热"
    由 $h\Delta t=-\lambda\frac{\partial t}{\partial y}\big|_{y=0}$：边界层变薄，$\Delta t$、$\lambda$ 不变，而壁面处温度梯度 $\frac{\partial t}{\partial y}\big|_{y=0}$ 变大，所以 $h$ 变大。**这条是第六章“强化单相对流传热”的理论根据。**

### 普朗特数与两个边界层的关系

!!! definition "普朗特数"
    $$
    Pr=\frac{\nu}{a}=\frac{c_p\eta}{\lambda}
    $$

    是 **动量扩散能力与热扩散能力之比**，纯物性量。它决定两个边界层的相对厚度：

    $$
    \frac{\delta}{\delta_t}\approx Pr^{1/3}
    $$

    - $Pr>1$（油，高粘度流体，$Pr\gg1$）：$\delta>\delta_t$，速度边界层比热边界层厚；
    - $Pr=1$：$\delta=\delta_t$；
    - $Pr<1$（空气 $Pr\approx0.7$ 略小于 1，液态金属 $Pr\ll1$）：$\delta<\delta_t$，热边界层更厚。

    （补充：常见量级——空气 0.7 左右，水常温约 5–7，油类 $10^2\sim10^4$，液态金属 $10^{-2}$ 量级。）

物理上的理解：$\nu$ 大说明粘性的影响传得远，速度边界层厚；$a$ 大说明热量扩散得远，热边界层厚。两者相比，就是两个边界层的厚度之比。

!!! tip "题 5-21（浙大 2001）三类流体外掠等温板的速度/温度分布"
    - $Pr\gg1$（油）：$\delta>\delta_t$，速度分布线比温度分布线“胖”；
    - $Pr\approx1$（空气）：$\delta\approx\delta_t$，两条曲线几乎重合；
    - $Pr\ll1$（液态金属）：$\delta<\delta_t$，温度边界层远厚于速度边界层。

    画图时要标出 $\delta$ 和 $\delta_t$ 的相对大小。

!!! tip "题 5-14、5-15（浙大 2006）填空"
    - $Pr$ 准则反映 **流体中动量扩散能力与热扩散能力** 的准则，它表征了 **流动边界层与热边界层** 的相对大小；
    - $Nu=\dfrac{hl}{\lambda}$ 中，$\lambda$ 表示 **流体导热系数**，$l$ 表示 **特征长度**。

!!! note "题 5-39（北航 2006–2007）为什么可用 $Pr$ 判断两层边界层的相对厚度"
    $Pr=\nu/a$：分子 $\nu$ 表征流体由于分子运动而扩散动量的能力，这个能力越大，粘性的影响传递得越远，速度边界层越厚；分母 $a$ 表征热扩散。两者相比，基本上可以反映边界层的相对厚度。

### 相似原理与特征数

**相似现象**：同类物理现象，在相应的时空点上，同名物理量成比例。相似的现象有同名特征数相等。

**相似三定理（要点）**：

1. 相似的现象，同名特征数相等；
2. 描述现象的物理量之间的关系可以写成特征数方程（$\pi$ 定理）：$Nu=f(Re,Pr)$ 等；
3. 现象相似的充要条件：同名的已定准则数相等，且单值性条件相似。

!!! key-point "四个特征数的物理意义"
    | 特征数 | 定义 | 物理意义 |
    |--------|------|----------|
    | $Re$ | $\dfrac{ul}{\nu}$ | 惯性力与粘性力之比，判别流态 |
    | $Pr$ | $\dfrac{\nu}{a}$ | 动量扩散能力与热扩散能力之比（物性量） |
    | $Nu$ | $\dfrac{hl}{\lambda}$ | 壁面处无量纲温度梯度，表征对流传热强弱；$\lambda$ 是 **流体** 的导热系数 |
    | $Gr$ | $\dfrac{g\alpha_v\Delta t\,l^3}{\nu^2}$ | 浮升力与粘性力之比，自然对流中的特征数 |

!!! warning "易错：$Nu$ 与 $Bi$ 形式一样，意义不同"
    $$
    Bi=\frac{hl}{\lambda_s},\qquad Nu=\frac{hl}{\lambda_f}
    $$

    - $Bi$（题 5-6）：固体内部导热热阻与边界处对流传热热阻之比，$\lambda_s$ 是 **固体** 的导热系数，$l$ 是固体的特征长度，用于非稳态导热；$Bi$ 是 **已知条件**（$h$ 已知）。
    - $Nu$：表征对流传热强弱的无量纲量，$\lambda_f$ 是 **流体** 的导热系数，$l$ 是流体侧特征长度；$Nu$ 是 **待求量**（要由它求 $h$）。
    - 题 5-35（国防科大 2004）要求同时写出两者的表达式和物理含义：$Bi$——固体内部单位导热面积上的导热热阻与单位面积上的换热热阻之比；$Nu$——壁面温度梯度与平均温度梯度的比值，反映对流传热的强弱。

!!! tip "应用关联式时的注意事项（笔记第 4 页）"
    1. **特征长度**：管内流动取管内径；外掠取外径；非圆截面取当量直径；
    2. **特征速度**：外掠平板取 $u_\infty$；管内取截面平均流速；
    3. **定性温度**：管内取进出口平均温度；外部流动取 $(t_w+t_\infty)/2$；
    4. **适用范围**：$Re$、$Pr$ 范围和其他附加条件（如 $l/d$）必须满足。

### 概念辨析与生活现象（高频简答）

这一类题往年最爱出，答题模板是：**先判断主要热阻在哪一侧或哪种机理，再说明改变什么来加强/削弱传热**。

!!! example "题 5-7（西交 2005）暖气片为什么一般放在窗户下面"
    - 提高换热效率：靠近窗户处空气温度较低，暖气片放在窗下时，暖气片与周围空气的温差 $\Delta t$ 最大，换热量增加；
    - 使室内温度分布均匀：窗边冷空气被先加热，受热后上升形成自然对流，整个房间都被加热。
    - 题 5-54（哈工大 2003–2004）补充：散热器应放在 **相对较低** 的位置（热空气上浮），并尽量靠近外墙、外窗，使室外冷空气进入后立刻被加热，不至于有吹冷风的感觉。

!!! example "题 5-8（西交 2005，题号推定）测量管道内流体温度的套管误差"
    （1）误差来源：沿套管高度方向（肋的方向）有热量导出，**套管表面与流体之间存在传热热阻**，所以温度计示值偏离真实流体温度。

    （2）减小误差：一方面选导热系数小的材料做套管、增加套管壁热阻、减小沿肋高方向导热；另一方面加强套管与流体之间的对流换热，增大 $h$（如套管外加肋片增大面积）。

!!! example "题 5-49（石油大学华东 2005–2006）测高温空气温度时示值与 $t_w$、$t_f$ 的关系"
    温度计示值 $t_g$ 由套管与气流的对流换热和与管壁的辐射换热平衡决定：

    - 若 $t_w>t_f$，则 $t_w>t_g>t_f$，测得温度偏高；
    - 若 $t_w<t_f$，则 $t_w<t_g<t_f$，测得温度偏低。

!!! example "题 5-9、5-10（西交 2004，题号推定）用空气冷却高温设备的内通道壁；冷油器与暖风机加螺旋金属丝"
    - **在通道中加沿轴向的金属平板**：能强化冷却。相当于增加了肋片、强化了散热；增强了辐射散热；增加了流体的扰动、破坏了边界层；减小了对流传热热阻。所以设备内通道壁的冷却加强，壁温下降。
    - **管内加螺旋金属丝**：对冷油器，油粘度大，油侧表面传热系数小，是整个传热过程热阻的主要部分，加螺旋丝破坏边界层、减小油侧热阻，**效果明显**；对暖风机，空气侧 $h$ 比水侧小很多，空气侧才是主要热阻，在管内（热水侧）加螺旋丝只能强化热水侧换热，对总热阻减小很少，**效果不明显**。
    - 规律：**强化传热要强化热阻最大的那一侧**（题 5-57 同理，冷油器提高冷却水流速效果不明显，因为主要热阻在油侧）。

!!! example "题 5-55、5-56（哈工大 2003–2004）稀饭与对流传热强弱"
    - 5-55：碗放在水盆中冷却，搅动稀饭比搅动水冷却得快。稀饭与水间的传热过程中，**稀饭侧热阻为主要热阻**，要强化换热应先从稀饭侧入手；搅动稀饭形成强制对流，稀饭内温度基本一致，加大了与外界的传热温差。
    - 5-56：对流传热的“强弱”指 $h$ 的大小；传热量还与面积、温差有关。**传热量大，对流传热过程不一定强。**

!!! example "题 5-40、5-48（冷热感觉）"
    - 5-40（北航 2005–2006）：同温度的水和空气，手放进水里感觉更冷。水的密度约为空气的 1000 倍，而运动粘度相差不多，故同样速度下水中的 $Re$ 远大于空气中，$Nu$ 大；水的导热系数也比空气大得多，所以水中 $h$ 远大于空气中，感觉不一样。
    - 5-48（石油大学华东 2005–2006）：骑摩托比步行更冷，因为强制对流强度与流体壁面的相对速度有关，速度越大 $h$ 越大，散失的热量越多；戴皮手套、护膝则是透气性差、导热系数小，增加了传热热阻。
    - 往年卷的“冬天有风更冷”“火烤胸前暖、风吹背后寒”都属于这一类：**有风 → 强制对流 → $h$ 增大 → 散热增加**。

### 例题与考研题

!!! example "例 5-23（华北电力 2005）平板层流换热量"
    宽 20 mm、长 200 mm 的平板，壁温 40℃，20℃ 空气以 10 m/s 沿长度方向流过，求对流换热量。局部关联式 $Nu_x=0.332Re_x^{1/2}Pr^{1/3}$。物性（$t_m=30$℃）：$\lambda=2.67\times10^{-2}$ W/(m·℃)，$\nu=16\times10^{-6}$ m²/s，$Pr=0.701$。

    **解法一（用平均关联式）**：

    $$
    Re_L=\frac{u_\infty L}{\nu}=\frac{10\times0.2}{16\times10^{-6}}=1.25\times10^5<5\times10^5\ (\text{层流})
    $$

    $\bar h=2h_x\big|_{x=L}$（即 $Nu_L=0.664Re_L^{1/2}Pr^{1/3}$）$\approx27.84$ W/(m²·℃)，

    $$
    \Phi=\bar h\,(0.02\times0.2)\times(40-20)\approx2.23\ \text{W}
    $$

    **解法二（对局部公式沿 $x$ 积分）**：

    $$
    h_x=\frac{\lambda}{x}\times0.332\left(\frac{10x}{16\times10^{-6}}\right)^{1/2}\times0.701^{1/3}=6.22\,x^{-1/2}
    $$

    $$
    \Phi=\int_0^{0.2}0.02\times h_x\times20\,\mathrm dx=2.49\int_0^{0.2}x^{-1/2}\,\mathrm dx=2.23\ \text{W}
    $$

    两种方法结果一致，这也验证了 $\bar h=2h_x|_{x=L}$。

!!! example "例 5-25（华北电力 2004）水平壁上流过的水，求中部局部和平均 $h$ 及热流密度"
    水从恒温大平壁面上流过，求流体流到平壁中部（$x=0.5$ m）的局部表面传热系数、平均表面传热系数和热流密度。已知 $u_\infty=1.0$ m/s，水温 35℃，$\lambda=0.63$ W/(m·℃)，运动粘度 $\nu=0.732\times10^{-6}$ m²/s（原题印为 kg/(m²·s)，量纲应为 m²/s），$Pr=4.87$，壁温 95℃，壁长 1000 mm，适用关联式 $Nu_x=0.332Re_x^{1/2}Pr^{1/3}$。

    笔记里只写了思路：$Re_x=\dfrac{u_\infty x}{\nu}$，由 $Nu_x$ 得 $h_x$，$\bar h=2h_x$（$x=L$），$q=h(t_w-t_f)$。**补算**：

    - 中部：$Re_x=\dfrac{1.0\times0.5}{0.732\times10^{-6}}\approx6.83\times10^5$，$Nu_x\approx274\times1.695\approx465$，$h_x=\dfrac{465\times0.63}{0.5}\approx586$ W/(m²·℃)，局部热流密度 $q_x=h_x\Delta t\approx586\times60\approx3.5\times10^4$ W/m²；
    - 全板平均：$Re_L\approx1.37\times10^6$，$Nu_L=0.664Re_L^{1/2}Pr^{1/3}\approx1316$，$\bar h\approx829$ W/(m²·℃)，平均热流密度 $\bar q\approx5.0\times10^4$ W/m²。

    注意：此时 $Re$ 已超过平板临界值 $5\times10^5$，严格说层流公式已不适用，这里按题目指定公式计算；做题时要留意。笔记里提醒的 $t_m=\dfrac{t_f+t_w}{2}=65$℃ 与题目直接给的物性温度（35℃）不一致，按题给物性算。

!!! example "例 5-31（国防科大 2005）空气纵掠平板：边界层厚度表与换热量"
    1 个大气压、25℃ 的空气，以 15 m/s 纵向流过一块长 400 mm、宽 1200 mm、温度 35℃ 的平板。分别求离平板前缘 50、150、250、350、400 mm 处流动边界层和热边界层厚度，并求平板与空气的换热量（按层流处理）。空气 $\nu=16\times10^{-6}$ m²/s，$\lambda=2.67\times10^{-2}$ W/(m·K)，$Pr=0.701$。

    **判流态**：$x=0.4$ m 处

    $$
    Re=\frac{ul}{\nu}=3.75\times10^5<5\times10^5\ (\text{层流})
    $$

    **厚度**：$\delta=5.0\sqrt{\dfrac{\nu x}{u}}=5.16\times10^{-3}\sqrt{x}$，$\delta_t\approx\dfrac{\delta}{Pr^{1/3}}=5.81\times10^{-3}\sqrt{x}$（单位 m）。

    | $x$（mm） | 50 | 150 | 250 | 350 | 400 |
    |-----------|----|-----|-----|-----|-----|
    | $\delta$（mm） | 1.15 | 2.00 | 2.58 | 3.05 | 3.26 |
    | $\delta_t$（mm） | 1.30 | 2.25 | 2.91 | 3.44 | 3.67 |

    **换热**：$Nu=0.664Re^{1/2}Pr^{1/3}=361.2$，

    $$
    h=\frac{\lambda}{l}Nu=\frac{2.67\times10^{-2}}{0.4}\times361.2=24.1\ \text{W/(m}^2\cdot\text{K)},\qquad
    \Phi=hA\Delta t=24.1\times0.4\times1.2\times(35-25)=115.7\ \text{W}
    $$

    （笔记把 $\delta_t$ 比 $\delta$ 略厚归因于 $Pr<1$，与上面 $\delta/\delta_t=Pr^{1/3}$ 相符。）

!!! note "题 5-26（南航 2000）空气外掠平板强迫对流与竖壁自然对流的边界层速度分布"
    - **外掠平板**：壁面处速度为零，速度随离开壁面距离急剧增加，经边界层后增长到接近主流速度，**单调增大**；
    - **竖壁自然对流**：速度分布有 **两头小、中间大** 的特点：贴壁处由于粘性作用速度为零，在薄层外缘温度不均匀作用消失，速度也为零，在接近热壁的中间处速度有一个峰值。

!!! note "题 5-27（重庆大学 2005）名词解释"
    流动边界层：固体表面附近流体速度发生剧烈变化的薄层；热边界层：固体表面附近流体温度发生剧烈变化的薄层。

!!! note "题 5-4（华中科大 2004）什么是热边界层、速度边界层，Pr 反映两者怎样的关系"
    边界层厚度 $\delta$ 通常规定达到主流速度 99% 处；热边界层以温度达到来流温度 99% 的位置定义。$Pr>1$ 时 $\delta>\delta_t$，$Pr=1$ 时 $\delta=\delta_t$，$Pr<1$ 时 $\delta<\delta_t$。

---

## 第六章 · 单相对流传热的实验关联式

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：管内湍流会算，强化传热要能答</span></div>

!!! info "章节概览"
    管内强制对流、外部强制对流、自然对流。6.3、6.5、6.6 老师明确不考，但回忆卷出过“强化单相对流传热的原理与技术”的简答（考生说“第一次考到星号章节”），建议掌握原理，见本章最后一节。

    计算以 **管内湍流 Dittus–Boelter 公式 + 热平衡求管长**为主，每年的“逆流换热器求管长/面积”大题里，管内侧 $h$ 就是用本章公式算的。

!!! note "整理说明"
    依据对流笔记第 8–12 页（含手写要点、教材图、作业题）整理。管内、横掠、自然对流三块各自成节；题目放在对应知识点下面。笔记没有讲到的内容（Gnielinski 公式、过渡区与粗糙管、液态金属、各类管束的系数表等）前人整理为不考，这里不展开。标“补充”“补算”“推定”的是整理时加的，不是笔记原文。

### 管内强制对流传热

#### 两种流态与入口段

!!! definition "管内流态"
    以管道内径 $d$ 为特征尺度的 $Re$ 判别：$Re_c=2300$ 以下为层流；$Re>10^4$ 为旺盛湍流；$2300\le Re\le10^4$ 为过渡区。（平板外掠的临界值是 $5\times10^5$，不要混。）

**入口段与充分发展段**：流体进入管内，边界层厚度逐步增厚，当边界层在管子中心线汇合时，流动（或换热）称为 **充分发展**，此后换热强度保持不变；管子进口到充分发展之间的区域称为 **入口段**。

!!! key-point "入口段的传热特点"
    - 入口段边界层较薄，壁面处温度梯度 $\partial t/\partial y\big|_{y=0}$ 较大，所以 **局部表面传热系数 $h_x$ 比充分发展段高**，且沿流动方向逐渐降低，趋于定值；
    - 若边界层中出现湍流，湍流的扰动与混合作用会使 $h_x$ 有所回升，再逐渐趋于定值（层流转湍流处有“回升”）；
    - 层流热入口段长度 $\dfrac{l}{d}\approx0.05\,Re\,Pr$；
    - 湍流时，只要 $l/d>60$，平均表面传热系数不受入口段影响（笔记手写批注改为 10，教材与本章例 6-12 都按 60 判断；$l/d$ 较小时要乘入口效应修正系数 $c_l$）；
    - 工程上常利用入口段换热好的特点来强化设备的换热（例如把换热管做短）。

#### 两种热边界条件与平均温差

!!! definition "均匀热流与均匀壁温"
    - **均匀热流**（$q_w=$ 常数）：轴向与周向热流密度均匀，如电热丝均匀缠绕加热；
    - **均匀壁温**（$t_w=$ 常数）：轴向与周向壁温均匀，如蒸汽凝结加热、液体沸腾冷却。

两种条件下管内流体温度沿程的变化不同：

- 均匀热流：入口段 $h$ 大，所以 $\Delta t=t_w-t_f$ 小；充分发展后 $h$ 不变，$q_w=h\Delta t$ 为常数，所以 $t_w-t_f=$ 常数——**壁温、流体温度都沿管长线性上升**；
- 均匀壁温：流体温度沿管长以指数形式趋近壁温，局部温差不断减小。

!!! key-point "平均温差的取法与热平衡式"
    恒热流：可取 $\Delta t_m=t_w-t_f$（充分发展段）。

    恒壁温：截面上局部温差沿程变化，应用热平衡式 $hA\Delta t_m=q_mc_p(t_f''-t_f')$，$\Delta t_m$ 取 **对数平均温差**：

    $$
    \Delta t_m=\frac{t_f''-t_f'}{\ln\dfrac{t_w-t_f'}{t_w-t_f''}}
    $$

    （分子 = 出口减进口；分母对数里 = 壁温减进口 比 壁温减出口。）$q_m$ 为质量流量，$t_f'$、$t_f''$ 为进口、出口截面平均温度。

!!! warning "易错：先算管内 $h$，再用热平衡求 $A$ 或 $l$"
    常见顺序：（1）$Re=\dfrac{ud}{\nu}$，判流态；（2）$Nu=0.023Re^{0.8}Pr^{n}$；（3）$h=Nu\dfrac{\lambda}{d}$；（4）总热量 $\Phi=q_mc_p(t_f''-t_f')$；（5）$\Phi=h\pi dl\,\Delta t_m$ 求 $l$；（6）检验 $l/d$ 是否大于 60。

    若有 **多根并联管**，质量流量要按每根管的流量算，最后的管长要 **除以管数**（回忆卷计算 2 的提醒）。

#### 湍流强制对流关联式

!!! key-point "迪图斯–贝尔特公式（Dittus–Boelter）"
    对常规流体（$Pr>0.6$），流体与壁温相差不大时（气体 $\Delta t<50$℃，水 $\Delta t<30$℃，油 $\Delta t<10$℃）：

    $$
    Nu_f=0.023\,Re_f^{0.8}Pr_f^{\,n}
    $$

    - **加热流体**（$t_w>t_f$）：$n=0.4$；**冷却流体**（$t_w<t_f$）：$n=0.3$；
    - **定性温度** $t_f=\dfrac{t_f'+t_f''}{2}$（进出口截面平均温度的算术平均）；**特征长度** 管内径 $d$；
    - 适用条件：$10^4\le Re_f\le1.2\times10^5$，$l/d\ge60$，$0.7\le Pr_f\le120$。

    对照记忆：平板层流 $0.332Re_x^{1/2}Pr^{1/3}$（局部）、$0.664Re_L^{1/2}Pr^{1/3}$（平均）；管内湍流 $0.023Re^{0.8}Pr^{n}$。

!!! tip "变物性修正（温差较大时）"
    换热时管截面温度不均匀，温度影响粘度，速度分布与等温流动不同（速度分布畸变）。对温差大于上述范围的情况，在公式后乘修正因子 $c_t$（此时 $n$ 恒取 0.4）：

    $$
    Nu_f=0.023Re_f^{0.8}Pr_f^{0.4}\,c_t
    $$

    | 流体 | 被加热 | 被冷却 |
    |------|--------|--------|
    | 气体 | $c_t=\left(\dfrac{T_f}{T_w}\right)^{0.5}$ | $c_t=1$ |
    | 液体 | $c_t=\left(\dfrac{\eta_f}{\eta_w}\right)^{0.11}$ | $c_t=\left(\dfrac{\eta_f}{\eta_w}\right)^{0.25}$ |

    笔记批注：液体粘度随温度升高而降低，加热时近壁处粘度小、流速增加，强化传热；气体粘度随温度升高而增大，情况相反（气体用温度比 $T_f/T_w$，液体用粘度比，$\eta$ 是动力粘度）。

    另外还有入口段修正系数 $c_l$ 与弯管修正系数 $c_R$：弯曲管道里流体不断改变方向，在横截面上引起 **二次环流**（垂直于主流方向的流动）而强化传热，气体 $c_R=1+1.77\dfrac{d}{R}$，液体 $c_R=1+10.3\left(\dfrac{d}{R}\right)^3$，都大于 1（$R$ 为弯曲半径）。

!!! definition "非圆形截面槽道：当量直径"
    对非圆形截面，用 **当量直径** 作特征尺度，圆管湍流公式近似可用：

    $$
    d_e=\frac{4A_c}{P}
    $$

    $A_c$ 为流通截面积，$P$ 为湿周。**同心套管环形通道**：$A_c=\dfrac{\pi}{4}(d_2^2-d_1^2)$，$P=\pi(d_1+d_2)$，所以

    $$
    d_e=\frac{4A_c}{P}=d_2-d_1
    $$

!!! example "例 6-1（西交 2005，题号推定）空气在管内被加热，出口温度；流速加倍后出口温度升高还是降低"
    内径 $d=20$ mm、长 $L=2$ m 的簿壁紫铜管，壁温 50℃，管内有流速 10 m/s 的空气流过，入口空气温度 20℃，忽略管外蒸汽凝结换热热阻和管壁导热热阻，求出口处空气温度。已知：$\rho=1.12$ kg/m³，$\lambda=0.027$ W/(m·℃)，$c_p=1000$ J/(kg·℃)，$\nu=1.7\times10^{-5}$ m²/s；$Nu=0.023Re^{0.8}Pr^{0.4}$（湍流）。

    **解**：

    $$
    Re=\frac{ud}{\nu}=\frac{10\times0.02}{1.7\times10^{-5}}=11765>2300\ (\text{湍流}),\qquad Pr=\frac{\rho c_p\nu}{\lambda}=0.705
    $$

    $$
    Nu=0.023Re^{0.8}Pr^{0.4}=36.1,\qquad h=\frac{Nu\,\lambda}{d}=48.7\ \text{W/(m}^2\cdot\text{℃)}
    $$

    热平衡（笔记取进出口算术平均温度作为流体平均温度）：

    $$
    hA\left[t_w-\frac{t_{in}+t_{out}}{2}\right]=c_p\,(t_{out}-t_{in})\,q_m,\qquad A=\pi dL
    $$

    其中 $q_m=\rho\dfrac{\pi d^2}{4}u=3.52\times10^{-3}$ kg/s，解得 $t_{out}\approx47.9$℃。

    **流速增加一倍**：$Nu\propto Re^{0.8}\propto u^{0.8}$，所以 $h'\propto 2^{0.8}h<2h$，而质量流量 $q_m$ 加了一倍。热平衡的两边，$hA$ 增加不到一倍，$q_mc_p$ 增加一倍，空气带走热量的能力增加得更多，**出口温度降低**。（补充：从换热单元数看，$\dfrac{hA}{q_mc_p}\propto u^{-0.2}$ 减小，出口温度 $t_{out}=t_w-(t_w-t_{in})e^{-hA/q_mc_p}$ 随之下降。）

!!! example "例 6-12（哈工大 2003–2004，题号推定）冷凝器铜管内的冷却水，求管长"
    流量 0.2 kg/s 的冷却水，在内径 12 mm 的铜管冷凝器内流过，进口 27℃，出口 33℃，管壁温度维持 50℃，求管长。30℃ 水的物性：$\rho=995.6$ kg/m³，$\lambda=0.618$ W/(m·K)，$c_p=4.174$ kJ/(kg·K)，$\nu=0.805\times10^{-6}$ m²/s，$Pr=5.42$。

    **解**：定性温度 $t_f=\dfrac{27+33}{2}=30$℃；

    $$
    u=\frac{q_m}{\rho\frac{\pi}{4}d^2}=\frac{0.2}{995.6\times\frac{\pi}{4}\times0.012^2}=1.78\ \text{m/s},\qquad
    Re_f=\frac{ud}{\nu}=26534>10^4
    $$

    被加热，$n=0.4$：

    $$
    Nu=0.023Re^{0.8}Pr^{0.4}=156.4,\qquad h=Nu\frac{\lambda}{d}=8054.6\ \text{W/(m}^2\cdot\text{K)}
    $$

    热平衡 $q_mc_p(t_{f2}-t_{f1})=h\pi d\,l\,(t_w-t_f)$（壁温恒定，笔记这里按局部温差 $t_w-t_f$ 取平均，没用对数平均）：

    $$
    l=\frac{q_mc_p(t_{f2}-t_{f1})}{h\pi d\,(t_w-t_f)}=\frac{0.2\times4.174\times10^3\times(33-27)}{8054.6\times\pi\times0.012\times(50-30)}=0.825\ \text{m}
    $$

    检验：$l/d=68.75>60$，不必修正入口效应。（笔记原式分子印成了 $33-217$，应为 $33-27$；用对数平均温差会略有差别，考试时壁温恒定的题要用对数平均。）

!!! example "例 6-6（华中科大 2004，题号推定）环形夹层中水被加热：套管长度与出口热流密度"
    初温 30℃ 的水，以 0.857 kg/s 的流量流经套管式换热器的环形空间。水蒸气在圆管内凝结，使内管外壁温度维持在 100℃。环形夹层内管外径 40 mm，外管内径 60 mm。求把水加热到 50℃ 所需的套管长度及管子出口截面处的局部热流密度。

    水物性：$\lambda_f=0.635$ W/(m·℃)，$\rho_f=992.2$ kg/m³，$c_p=4174$ J/(kg·℃)，$\eta_f=653.3\times10^{-6}$ kg/(m·s)，$\nu_f=0.659\times10^{-6}$ m²/s，$Pr_f=4.31$，壁温下 $\eta_w=282.5\times10^{-6}$ kg/(m·s)。管内层流 $Nu=1.86(RePr\,d/l)^{1/3}(\eta_f/\eta_w)^{0.14}$；管内湍流 $Nu=0.027Re^{0.8}Pr^{1/3}(\eta_f/\eta_w)^{0.14}$。

    **解**（笔记手写解答）：当量直径 $d_e=D-d=0.02$ m；$Re=\dfrac{u\,d_e}{\nu}=16702$（湍流，$u=\dfrac{q_m}{\rho\frac{\pi}{4}(D^2-d^2)}$）；

    $$
    Nu=0.027Re^{0.8}Pr^{1/3}\left(\frac{\eta_f}{\eta_w}\right)^{0.14}=118,\qquad h=\frac{Nu\,\lambda_f}{d_e}=3747\ \text{W/(m}^2\cdot\text{K)}
    $$

    $$
    \Phi=q_mc_p(t''-t')=0.857\times4174\times(50-30)=71542\ \text{W}
    $$

    壁温恒定，用对数平均温差：

    $$
    \Delta t_m=\frac{t''-t'}{\ln\dfrac{t_w-t'}{t_w-t''}}=\frac{50-30}{\ln\dfrac{100-30}{100-50}}=59.4\ ℃
    $$

    由 $\Phi=h\pi d\,L\,\Delta t_m$（传热面是内管外表面，$d=0.04$ m）得 $L\approx2.5$ m（笔记写 2.532 m，我按上面数字算得 2.556 m，差别来自取整）。出口截面局部热流密度 $q=h(t_w-t'')=3747\times(100-50)\approx1.87\times10^5$ W/m²。

    要点：环形通道的 **特征长度用当量直径 $d_e=D-d$**，**加热面面积用内管外表面**，两个不要混；$\eta_f/\eta_w$ 是变物性修正。

#### 管内强制对流的强化：螺旋管

流体在弯曲管道（螺旋管）里向前运动时连续改变方向，在横截面上引起 **二次环流**，从而强化传热（见上面 $c_R$）。

### 外部强制对流传热

“外部流动”指换热壁面上的流动边界层与热边界层 **能自由发展**，不会受到邻近壁面存在的限制；在边界层之外的区域，速度梯度、温度梯度都可忽略。

#### 流体横掠单管

!!! definition "边界层分离与绕流脱体"
    流体沿垂直于管轴的方向流过圆柱：前半部流速逐步增大、压力逐步减小；后半部流速逐步减小、压力逐步增大（**存在逆压梯度**）。在压强增大的区域内，流体靠本身的动能来克服压强增长才能向前流动，而靠近壁面的流体因粘滞力的影响速度较低、动能小，结果是从壁面的某一位置开始速度梯度达到 0，壁面流体停止向前流动并随即向相反方向流动，以致发生 **绕流脱体**（边界层分离），分离点之后是尾迹区（回流区）。

    脱体起点：$Re<10$ 时不发生分离；$10\le Re\le10^5$ 时分离点在 $80^\circ\le\varphi\le85^\circ$ 之间（层流边界层）；$Re>10^5$ 时分离点在 $\varphi=140^\circ$（边界层已转为湍流）。$Re=\dfrac{u_\infty d}{\nu}$，$d$ 为圆柱外径。

!!! key-point "沿圆管表面局部 $Nu_\varphi$ 的变化规律（图 6-6）"
    边界层的成长和脱体决定了外掠圆管传热的特征：

    - $\varphi$ 从 $0$ 开始，层流边界层不断增厚，$Nu_\varphi$ **第一次下降**；
    - **低 $Re$**：曲线的回升点反映了边界层脱体的起点（$\varphi\approx80^\circ$），脱体后尾迹区扰动使 $Nu$ 回升；
    - **高 $Re$**：曲线第一次回升是由于边界层 **转变成湍流**，第二次回升是由于 **脱体**（$\varphi\approx140^\circ$）；两个极小点：转湍流前、脱体前。

**平均表面传热系数**：

$$
Nu=C\,Re^{n}Pr^{1/3}
$$

定性温度 $(t_w+t_\infty)/2$；**特征长度管外径 $d$**；$Re$ 的特征速度为 **来流速度 $u_\infty$**；$C$、$n$ 在不同 $Re$ 范围取不同数值（查表）。

!!! example "例 6-7（北京科技大 2008）热线法测空气来流速度"
    采用测定铂丝电阻的方法间接测出 **横掠** 铂丝的空气速度。铂丝直径 0.1 mm、长 10 mm，电阻 0.2 Ω，通过电流 1.2 A，表面温度 200℃，空气温度 20℃，已知 $Nu=0.911Re^{0.385}Pr^{1/3}$，辐射热损失可忽略，求空气来流速度。

    **解**（笔记手写解答）：定性温度 $t_m=\dfrac{200+20}{2}=110$℃（物性查教材表 6-3，笔记里没有这张表，数字沿用手写稿）。电热功率全部由对流散走：

    $$
    h\,\pi dL\,(t_w-t_f)=I^2R\ \Longrightarrow\ h\approx510\ \text{W/(m}^2\cdot\text{℃)}
    $$

    再由 $Nu=\dfrac{hd}{\lambda}=0.911Re^{0.385}Pr^{1/3}$ 反解 $Re$，$u=\dfrac{Re\,\nu}{d}\approx1.4$ m/s。思路是：**功率 → $h$ → $Nu$ → $Re$ → $u$**，特征长度是铂丝直径、速度是来流速度。（题号 6-7 为推定。）

#### 流体横掠管束

管束在换热器里最常见，有 **叉排** 和 **顺排** 两种排列。

!!! key-point "管束传热的要点"
    1. 顺排易形成管后的滞止区，表面传热系数较小，但易于清洗；**叉排** 使流体在管间扰动大大加剧，换热增强，但阻力损失也大大增加。叉排传热强、阻力大，顺排弱、阻力小。
    2. 后排管易受前排管尾流的影响，因而 **排数越多，扰动加剧，换热增强**，因此要引入管排修正系数 $\varepsilon_n$（总排数超过 10 或 16 时修正消失，笔记批注）。

### 自然对流传热

#### 定义与速度、温度分布

!!! definition "自然对流"
    不依靠泵或风机等外力推动，由流体自身温度场的不均匀（温度差 → 密度差，在重力场里产生浮升力）所引起的流动称为自然对流。自然对流传热是流体与固体壁面之间因温度不同引起的自然对流时的热量交换过程。一般地，不均匀温度场仅发生在 **靠近换热壁面的薄层之内**。

自然对流边界层中，温度从壁温 $t_w$ 向外单调降到 $t_\infty$；速度从壁面零开始增大，达到峰值后又降到零，呈 **“两头小、中间大”**（题 5-26 竖壁自然对流）。

**层流与湍流**：层流时，换热热阻完全取决于薄层的厚度；旺盛湍流时，局部表面传热系数几乎是常量。若壁面足够高，则上部流动转变为湍流。

!!! key-point "竖壁局部 $h_x$ 沿高度的变化：先减小，后增大，最后不变"
    从传热下壁开始，高度增加，层流薄层厚度增加，因此局部表面传热系数 $h_x$ 先减小；而后转变为湍流，$h_x$ 提高，到旺盛湍流后不变。不同流动状态对传热有决定性作用。

#### 控制方程与格拉晓夫数

!!! definition "推导 $Gr$（笔记推导，需要会）"
    自然对流边界层动量方程多一个体积力项：

    $$
    u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}=-g-\frac{1}{\rho}\frac{\mathrm dp}{\mathrm dx}+\nu\frac{\partial^2u}{\partial y^2}
    $$

    在薄层以外，$u=v=0$，得 $\dfrac{\mathrm dp}{\mathrm dx}=-\rho_\infty g$，代入：

    $$
    u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}=\frac{(\rho_\infty-\rho)}{\rho}\,g+\nu\frac{\partial^2u}{\partial y^2}
    $$

    体胀系数 $\alpha_v=-\dfrac{1}{\rho}\left(\dfrac{\partial\rho}{\partial T}\right)_p\approx-\dfrac{1}{\rho}\dfrac{\rho_\infty-\rho}{T_\infty-T}$，故 $\rho_\infty-\rho=\rho\,\alpha_v(T-T_\infty)$。设 $\theta=T-T_\infty$：

    $$
    u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}=g\alpha_v\theta+\nu\frac{\partial^2u}{\partial y^2}
    $$

    把 $\theta$ 用 $\Delta t=t_w-t_\infty$ 无量纲化（$\Theta=\theta/\Delta t$）、坐标和速度也无量纲化后，得到系数组合：

    $$
    Gr=\frac{g\alpha_v\Delta t\,l^3}{\nu^2}
    $$

    于是 **自然对流传热的准则方程式 $Nu=f(Gr,Pr)$**。

!!! key-point "格拉晓夫数的意义（题 6-5 华中科大 2004）"
    $Gr=\dfrac{g\alpha_v\Delta t\,l^3}{\nu^2}$：**浮升力与粘性力之比**的度量，$Gr$ 增大，浮升力相对增大。一般用于计算 **自然对流传热**。

#### 大空间与有限空间自然对流

大空间自然对流指流体的冷却和加热过程互不影响，边界层不受干扰（边界层的发展不受到限制）。

!!! key-point "大空间自然对流关联式（均匀壁温）"
    $$
    Nu_m=C\,(Gr\,Pr)_m^{\,n}
    $$

    - 下标 $m$：**定性温度** 取边界层的算术平均温度 $t_m=\dfrac{t_w+t_\infty}{2}$；
    - $Gr$ 中 $\Delta t=t_w-t_\infty$；对理想气体，**体胀系数 $\alpha_v=\dfrac{1}{T}$**（$T$ 为定性温度的热力学温度 K，不可压缩流体 $\alpha_v$ 要查表）；
    - 特征长度：竖壁、竖圆管取 **高度 $H$**，横圆柱取 **外径 $D$**；
    - 液体需加入修正因子 $\left(\dfrac{Pr_f}{Pr_w}\right)^{0.25}$（笔记批注）。

!!! key-point "有限空间（夹层）自然对流"
    由于壁面限制，流体加热与冷却在腔内同时进行，壁面有高、低温两部分 $t_h$、$t_c$。以夹层厚度 $\delta$ 为特征长度：

    $$
    Gr_\delta=\frac{g\alpha_v\Delta t\,\delta^3}{\nu^2},\qquad \Delta t=t_h-t_c,\qquad t_m=\frac{t_h+t_c}{2}
    $$

    - 竖直夹层：$Gr_\delta\le2860$ 时，夹层热量传递靠 **导热**（有限空间难以展开对流）；
    - 水平夹层：$Gr_\delta\le2430$ 时靠导热（笔记数值；不同教材略有差异，以教材为准）；
    - $Gr_\delta$ 更大时，产生自然对流。

!!! example "例 6-2（华中科大 2006）人体简化为竖直圆柱的自然对流散热量"
    把人体简化为直径 275 mm、高 1.75 m 的等温竖直圆柱，表面温度比体内正常温度低 2℃，求该模型位于静止空气中时的自然对流散热量，并与人体每天平均摄入热量（5440 kJ）相比较。两端面散热不计，人体正常温度按 37℃ 计算，环境温度 25℃。准则式 $Nu=0.0292(Gr\cdot Pr)^{0.39}$。空气物性：20℃：$\lambda=0.0259$，$\nu=15.06\times10^{-6}$，$Pr=0.703$；40℃：$\lambda=0.0276$，$\nu=16.96\times10^{-6}$，$Pr=0.699$。

    **解**：表面温度 $t_w=37-2=35$℃，$t_\infty=25$℃，$\Delta t=10$℃；$t_m=\dfrac{35+25}{2}=30$℃；$\alpha_v=\dfrac{1}{273+30}=\dfrac{1}{303}$；特征长度取竖圆柱高度 $l=1.75$ m；物性在 20、40℃ 之间插值，$\nu\approx16.0\times10^{-6}$ m²/s，$\lambda\approx0.0268$ W/(m·℃)，$Pr\approx0.70$。

    $$
    Gr=\frac{g\alpha_v\Delta t\,l^3}{\nu^2}=6.76\times10^9,\qquad Nu=0.0292(Gr\,Pr)^{0.39}\approx173
    $$

    $$
    h=\frac{Nu\,\lambda}{l}\approx2.65\ \text{W/(m}^2\cdot\text{℃)},\qquad
    \Phi=hA\Delta t=h\,(\pi\times0.275\times1.75)\times10\approx40\ \text{W}
    $$

    **补算**（笔记没算到“与每天摄入热量比较”这一步）：$40\ \text{W}\times86400\ \text{s}\approx3.5\times10^3$ kJ，约占每天摄入热量 5440 kJ 的 64%；其余部分通过辐射、蒸发等途径散失。

### 强化单相对流传热（原理与技术）

!!! key-point "强化的原理：提高 $h$（或增大面积、温差），抓住热阻最大的一侧"
    1. **理论根据**：$h=-\dfrac{\lambda}{\Delta t}\dfrac{\partial t}{\partial y}\Big|_w$，**使边界层变薄、破坏边界层、增强流体扰动**，壁面处温度梯度变大，$h$ 增大（题 5-19）。
    2. **抓主要热阻**：多热阻串联时，应先强化 **热阻最大的那一侧**（即 $h$ 小的一侧）——冷油器强化油侧、暖风机强化空气侧，强化水侧效果不明显（题 5-9、5-10、5-57）。
    3. **别忘了面积和温差**：传热量 $\Phi=hA\Delta t$，增大 $A$（加肋片）或 $\Delta t$ 也能增加传热量；但“传热量大”不等于“对流传热强”（题 5-56）。

!!! tip "常见技术（可答三条）"
    以下由笔记各处内容整理，**教材 6.6 节的完整分类笔记里没有**，考前建议再对一下教材：

    - **提高流速**：$h\propto u^{0.8}$（管内湍流），但阻力增加更快、且对主要热阻在另一侧时效果有限；
    - **管内加螺旋金属丝、内插物或扰流元件**：破坏边界层、增加扰动（题 5-9、5-10）；
    - **弯管、螺旋管**：二次环流强化传热，$c_R>1$；
    - **管束叉排**：扰动加剧，换热增强，但阻力大；
    - **利用入口段**：入口段边界层薄、$h$ 高，把管做短、多段；
    - **加肋片（翅片管）**：增大换热面积，同时扰动增加，常加在 $h$ 小的一侧；
    - （补充，常识）粗糙表面、射流冲击、脉动流、添加物等。

!!! warning "提醒：这类题要答成“原理 + 三条技术 + 代价”"
    例如：“强化原则是减薄/破坏边界层、增加扰动、增大换热面积，并优先强化热阻大的一侧。技术：①管内插螺旋丝；②使用螺旋管/波纹管；③管外加肋片。代价是流动阻力增加。”

---

## 第七章 · 相变对流传热的计算

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：定性分析，不考公式计算</span></div>

!!! info "章节概览"
    凝结与沸腾的模式、大容器沸腾曲线、影响因素、热管。7.2、7.3.2、7.4.3.3、7.4.4、7.5–7.8 前人整理为不考，但热管分段和沸腾曲线在往年填空里出现过（2024–2025 卷：大容器沸腾过程、不凝性气体对沸腾/凝结的影响；回忆卷：热管三段）。

    这一章 **基本不算数，全是定性分析**：膜状 vs 珠状凝结、不凝性气体、沸腾曲线四个区、$q_{max}$ 的意义，答题时要把“热阻/驱动力/气泡”说清楚。

!!! note "整理说明"
    依据对流笔记第 13–18 页整理（凝结传热一节来自教材，沸腾传热一节是笔记补充的另一份资料）。笔记没有讲热管，我按回忆卷里的考点补了一小段，标“补充”；其余沿用笔记。

### 凝结传热

!!! definition "凝结传热"
    蒸汽与低于饱和温度的壁面接触时，将汽化潜热释放给固体壁面，并在壁面上形成凝结液的过程。按凝结液附着壁面的形式，分为 **膜状凝结** 和 **珠状凝结**。

#### 两种凝结模式

| | 膜状凝结 | 珠状凝结 |
|---|----------|----------|
| 壁面 | 亲水表面，凝结液能很好地湿润壁面，润湿角 $\theta\le90^\circ$ | 疏水表面，凝结液不能很好地湿润壁面，$\theta>90^\circ$ |
| 形态 | 在壁面上均匀铺展成 **液膜** | 形成一个个 **小液珠**，长大后滚落 |
| 热阻 | 凝结放出的潜热须穿过液膜才能传到壁面，**液膜成为主要换热热阻** | 潜热不须穿过液膜即可传到壁面，**没有附加液膜热阻** |
| 传热系数 | 较小 | **比膜状高 5–10 倍以上** |
| 工程 | 常用工程材料的洁净表面得到膜状凝结，是工程设计的依据 | 难以长期稳定，工程上不作为设计依据 |

!!! key-point "液膜的变化与强化凝结的基本途径"
    - 水平壁：液膜厚度随凝结进行逐步增厚，热阻越来越大；
    - 竖壁：液膜在重力下向下流动，沿途不断增厚，类似于边界层，**竖壁上部换热好于下部**；
    - 强化膜状凝结的主要途径：**尽量减薄液膜厚度**，并 **及时排走凝结液**。

!!! tip "题 7-8（上海交大 2001）珠状凝结为什么传热系数比膜状高"
    对于珠状凝结，蒸汽与壁面直接接触；对于膜状凝结，蒸汽需要经过液膜与壁面换热，液膜热阻使膜状凝结的 $h$ 小。

!!! tip "题 7-17、7-19（上海九校联考 2002；湖南大学 2006）出现哪种凝结形式取决于什么"
    蒸汽与低于饱和温度的壁面接触时有两种凝结形式：膜状凝结与珠状凝结。**主要取决于凝结液能否很好地润湿壁面（接触壁面表面的润湿能力）**：能润湿就铺展成膜，不能就成小液珠。（7-19 是判断题，答案“对”。）

#### 膜状凝结的影响因素

!!! key-point "不凝性气体（高频）"
    蒸汽中含有不凝性气体，即使含量极微，也会使凝结传热显著削弱，原因：

    1. 在靠近液膜表面的蒸汽侧，随着蒸汽凝结，**蒸汽分压力下降而不凝性气体分压力上升**，蒸汽在抵达液膜表面进行凝结前，必须以扩散方式穿过聚集在界面附近的 **不凝性气体层**，因此增加了传递过程（凝结）的阻力；
    2. 蒸汽分压力的下降，使相应的 **饱和温度下降**，减小了凝结的驱动力（有效温差 $t_s-t_w$ 减小），也使凝结过程削弱。

    工程对策：**抽真空**（抽走不凝性气体）。题 7-23（重庆大学 2006）：不凝性气体使凝结的 $h$ 显著降低。

    对照：不凝性气体对 **沸腾** 反而在某种程度上使传热 **强化**（见下）。

**其他因素**（笔记第 14 页）：

- **管子排数**：前面的横管凝结公式只适用于单根横管；上排凝结液落在下排管子上，会产生飞溅及对液膜的冲击扰动，影响取决于管束的几何位置与流体物性；
- **管内凝结**：蒸汽在压差作用下流经管内，凝结换热与蒸汽流速有关。以水平管为例，蒸汽流速低时，凝结液积聚在管子下部，蒸汽位于上部，$h$ 较大；流速增大时，凝结液分布于管子周围形成环状流动，中心是蒸汽核，随流动进行液膜不断增厚，以致凝结完时占据整个截面，$h$ 急剧下降；
- **蒸汽流速**：努塞尔理论忽略了流速，只适用于流速较低的场合。蒸汽流速高时（水蒸气 $>10$ m/s），蒸汽流对液膜表面会产生明显的粘滞应力：若流动方向与液膜重力场一致，使液膜 **拉薄**，$h$ 增加；若相反，则阻滞液膜流动、使其 **增厚**，$h$ 下降；
- **过热蒸汽**：前面公式针对饱和蒸汽，对过热蒸汽，只须用过热蒸汽与饱和液的 **焓差** 代替式中的潜热即可。

!!! example "题 7-14（浙大 2006，题号被批注遮挡，按顺序推定）电厂凝汽器与锅炉炉膛：什么时候要考虑辐射"
    - **凝汽器**：水蒸气与管壁之间的换热可以不考虑辐射。因为水蒸气与管壁之间的对流换热是伴随有相变的凝结换热，凝结传热表面传热系数比较大，而水蒸气与管壁间的温差较小，两者之间的辐射传热量较少。
    - **炉膛**：烟气与水冷壁之间的换热必须考虑辐射。因为火焰温度高达 1000℃ 以上，辐射换热量很大，而炉膛烟气流速很小，对流换热量相对较小。

!!! example "题 7-16（浙大 2000）游泳者刚上岸为什么觉得冷，太阳出来后怎样"
    游泳者出水后，皮肤上发生的传热过程包括：皮肤与水膜之间伴随有相变的对流换热，水膜内部的导热，水膜外表面与空气之间的对流换热，以及皮肤与环境的辐射传热。

    伴随有相变（蒸发）的对流传热表面传热系数的数量级为 $10^4$，而皮肤与空气的对流换热系数数量级为 $10^2$，所以皮肤上有水膜时比皮肤完全干时对流换热强得多，**所以觉得冷**。

    太阳出来时，除了上述对流换热外，皮肤与太阳存在辐射换热，由于太阳温度很高，辐射吸收的热量能抵消相变换热放出的热量，所以感觉温暖。

### 沸腾传热

!!! definition "沸腾"
    液体吸热后在其内部产生汽泡的汽化过程。特点：汽化吸收大量潜热；汽泡形成和脱离时带走热量，使加热表面不断受到冷流体的冲刷和强烈扰动，所以 **沸腾传热强度远大于无相变的换热**。

分类：大容器沸腾（池内沸腾）、强制对流沸腾（管内沸腾），每种又分过冷沸腾和饱和沸腾。产生沸腾的条件：**液体必须过热，并要有汽化核心**。

!!! key-point "沸腾换热的几个特点"
    - 同凝结一样，沸腾属有相变的对流换热，牛顿冷却公式仍适用：$q=h\,(t_w-t_s)$；
    - 沸腾换热的 **推动力是壁面过热度 $\Delta t=t_w-t_s$**，壁面过热是产生沸腾换热的先决条件；
    - 汽泡只在加热面个别地方产生，长到一定尺寸才离开，周围液体补充后重新形成汽泡，周而复始，对加热面附近流体产生剧烈扰动，因此 $h$ 很大；
    - 引起沸腾的加热方式有两种：**控制壁温**（改变 $\Delta t$）与 **控制热流**（改变 $q$）。

#### 大容器饱和沸腾曲线

!!! definition "沸腾曲线"
    大容器饱和沸腾曲线是壁面热流密度 $q$ 与壁面过热度 $\Delta t=t_w-t_s$ 的关系曲线，共包括 4 个换热规律不同的阶段：**自然对流、核态沸腾、过渡沸腾、稳定膜态沸腾**。（图中 DNB 为 $q_{max}$ 点——“偏离核态沸腾”，D 点为 $q_{min}$ 最小热流密度点，即莱顿弗罗斯特点。）

| 区域 | 壁面过热度（水，笔记图示） | 特点 |
|------|----------------------------|------|
| ① 自然对流区 | $\Delta t$ 小于约 4℃ | 沸腾尚未开始，壁面上没有气泡产生，换热服从单相自然对流规律 |
| ② 核态沸腾区 | 约 4℃ 至 25℃（不同教材略有出入） | 起始沸腾点开始，壁面上特定点（汽化核心）产生汽泡：先是互不干扰的孤立汽泡区，再是汽泡相互影响、合并成汽块的区域。汽泡扰动剧烈，$h$ 和 $q$ 都急剧增大，**温差小、换热强**，终点是热流密度达最大值 $q_{max}$。**工业设计中应用该区段** |
| ③ 过渡沸腾区 | 约 25℃ 至 100–200℃ | 汽泡生长速度大于脱离速度，汽泡聚集覆盖在加热面上形成一层 **不稳定汽膜**，汽膜热阻使 $q$ 随 $\Delta t$ 增大而 **下降**，到 $q_{min}$ 为止；属于不稳定过程 |
| ④ 稳定膜态沸腾区 | 约 100–200℃ 以上 | 加热面上形成 **稳定的蒸汽膜层**，相变不是发生在壁面上，而是在汽液界面上；蒸汽导热系数远小于液体，$h$ 大大降低；但壁温远高于饱和温度，须考虑 **辐射换热**，所以 $q$ 随 $\Delta t$ 又有所提高 |

!!! warning "提醒：区间分界各教材数值不同"
    笔记里两份资料的区间分界数字略有出入（过渡区上界有的写 100℃，有的写 200℃，膜态起点同理），考试一般只要求说出四个区的名称和特征，不要死记数字，以教材图 7-1 为准。

!!! example "笔记手写例子：水珠在 120℃ 与 300℃ 铁板上谁先蒸干"
    水珠在 120℃ 铁板上（过热度 $\Delta t=20$℃，处于 **核态沸腾**，换热强）先蒸干；在 300℃ 铁板上（$\Delta t=200$℃，进入 **膜态沸腾**，汽膜热阻大）蒸发反而慢。这是莱顿弗罗斯特现象的直观例子。

!!! key-point "临界热流密度 $q_{max}$ 的意义（题 7-1、7-6）"
    大容器饱和沸腾中，核态沸腾和过渡沸腾之间热流密度的 **峰值** 称为临界热流密度（也叫沸腾危机、烧毁点，题 7-13）。

    - **控制热流**的加热方式（如电加热）：当热流密度超过 $q_{max}$，工况将跳到稳定膜态沸腾线，$h$ 大大降低，壁温飞升（$\Delta t$ 升到上千度），导致设备 **烧毁**；
    - **控制壁温**的加热方式：超过 $q_{max}$ 后，尽管 $\Delta t$ 增加，但由于 $h$ 大大减小，反而使 $q$ 下降，**并不会烧毁**，只是传热效率下降。

    物理意义：工业应用中采用控制加热热流密度（或壁温）使其 **不致烧毁**，并保证传热效率不会下降；核态沸腾是热力设备运行的最佳区域（题 7-21：温差小、传热强）。

!!! tip "题 7-21（重庆大学 2008）随 $\Delta t$ 增大出现哪 3 种沸腾，哪种是最佳区"
    依次出现 **自然对流沸腾、核态沸腾（泡状沸腾）、膜态沸腾** 3 种；**核态沸腾** 是最佳运行区：自然对流沸腾 $\Delta t$ 小、汽泡少，换热弱；膜态沸腾汽膜覆盖了加热面，换热大为减弱，$\Delta t$ 过大极易烧毁；核态沸腾介于两者之间，汽泡扰动剧烈，$h$ 和 $q$ 都急剧增大，具有温差小、传热强的特点。

#### 汽化核心与沸腾传热的影响因素

!!! key-point "汽化核心（“过热条件”）"
    1. 汽泡得以存在和长大，汽泡外的 **液体必须过热**；
    2. 贴壁处液体具有最大的过热度，汽泡首先在加热表面个别地点产生，**凹缝最易形成汽泡**；壁面上的汽化核心数随壁面过热度增加而增加；
    3. 当 **浮升力超过壁面附着力** 时，汽泡脱离加热表面向上浮升，继续长大，最后冲破液面与气相汇合。

**影响因素（大容器沸腾）**：

1. **不凝性气体**：与膜状凝结不同，液体中的不凝性气体会使沸腾传热得到某种程度的 **强化**；
2. **过冷度**：只影响过冷沸腾，不影响饱和沸腾。核态沸腾起始段自然对流机理占相当比例，$h\sim(t_w-t_f)^{1/4}$，因此过冷使该区域传热加强；
3. **液位高度**：液位足够高时 $h$ 与液位高度无关；液位降低到某一值（临界液位）以下，$h$ 随液位降低而升高；
4. **重力加速度**：在 $0.1\sim100\times9.8$ m/s² 范围内，$g$ 对核态沸腾的换热规律没有影响，但对自然对流传热有影响：$Gr$ 随 $g$ 增大，$Nu$ 增大，换热加强；
5. **沸腾表面的结构**：表面上的微小凹坑最容易产生汽化核心，凹坑多则汽化核心多，换热得到强化。近几十年来强化沸腾传热的研究主要是增加表面凹坑。

!!! warning "易错：不凝性气体对凝结与沸腾的作用相反"
    对 **凝结**：使 $h$ 显著 **降低**（气体层增阻 + 饱和温度下降）。对 **沸腾**：某种程度上 **强化**。2024–2025 卷填空就考了这一对比。

### 综合比较与判断

!!! tip "题 7-7（上海交大 2001）自然对流、强制对流、沸腾传热系数大小"
    $h_{自}<h_{强}<h_{沸}$。（沸腾、凝结属相变换热，$h$ 通常比同条件的单相对流大一到几个数量级。）

!!! tip "题 7-11、7-12、7-13（浙大）填空"
    - 凝结传热的两种形式：**珠状凝结、膜状凝结**；
    - 大容器核态沸腾的主要换热特点：**温差小、传热强**；
    - 沸腾危机是 **核态沸腾区中热流密度的峰值点**（即 $q_{max}$，俄文献常称沸腾危机）。

!!! tip "题 7-15（浙大 2001）竖壁自然对流与膜状凝结的异同"
    | | 相同点 | 不同点 |
    |---|--------|--------|
    | 自然对流 | 都是竖直表面与流体间换热；都存在层流与湍流两种流态 | 主要作用力为 **浮升力与粘滞力**，常用格拉晓夫数 $Gr$ 作为相似准则数；自然对流是气体的流动状态 |
    | 膜状凝结 | | 主要作用力为 **重力与粘滞力**，常用伽利略数 $Ga$ 作为相似准则数；膜状对流是凝结液体的流动状态 |

!!! tip "题 7-18（华北电力 2005）画大容器沸腾 $q$–$\Delta t$ 曲线并说明各部分换热机理"
    曲线按顺序分四段：自然对流（$\Delta t$ 较小时，换热服从单相自然对流规律）→ 起始沸腾点 → 核态沸腾（孤立汽泡区、汽泡合并；汽泡扰动剧烈，温压小、换热强）→ 过渡沸腾（汽泡汇聚覆盖在加热面上，热流密度下降，传热恶化）→ 膜态沸腾（稳定蒸汽膜层，壁面辐射增强，随 $\Delta t$ 增加 $q$ 增大）。曲线要画出 $q_{max}$（峰）、$q_{min}$（谷）。

!!! tip "题 7-20（湖南大学 2006）判断：饱和沸腾时液体主体温度高于大容器壁面温度"
    **错**。发生饱和沸腾时存在壁面过热度，即壁面温度 $t_w$ 高于液体饱和温度 $t_s$，也就高于主体温度。

!!! tip "题 7-24（西北工业大学 2001，题号推定）烧开水某阶段，锅底汽泡上升中逐渐消失"
    汽泡上升过程中，水温低于饱和温度（过冷），汽泡逐渐降温、冷却、热胀冷缩，且汽泡携带的水蒸气在低于沸点的水中重新冷凝成水，汽泡就会越来越小、逐渐消失。

### 热管

!!! note "补充：热管（笔记没讲，按回忆卷考点补充）"
    热管是利用工质在封闭管内的 **沸腾（蒸发）和凝结** 来传热的高效传热元件，分为三段：

    - **蒸发段**：工质吸热蒸发，汽化潜热被带走；
    - **绝热段**：蒸汽在压差下流向另一端，几乎无热量损失；
    - **冷凝段**：蒸汽遇冷凝结放出潜热，凝结液沿吸液芯（或靠重力）回流到蒸发段。

    因为两端都是相变换热，且蒸汽流动阻力很小，热管的等效导热能力可以比同尺寸的实心铜棒高几个数量级。往年填空考过“热管三段名称”；其工作原理的细节（吸液芯、工质选择）教材 7.7 节不要求。

---

## 第八章 · 热辐射基本定律和物体的辐射特性

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span></div>

!!! info "章节概览"
    黑体辐射定律、维恩位移定律、兰贝特定律、基尔霍夫定律、发射率。8.4.2–8.4.4、8.6 前人整理为不考。

!!! warning "施工中"
    本章笔记正在整理中，敬请期待。

---

## 第九章 · 辐射传热的计算

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span></div>

!!! info "章节概览"
    角系数、两表面封闭系统、多表面系统（辐射网络）、遮热板。计算题每年都有。9.1.3.1、9.2.4、9.4、9.5.2.2、9.5.3、9.6.1 前人整理为不考。

!!! warning "施工中"
    本章笔记正在整理中，敬请期待。

---

## 第十章 · 传热过程分析与换热器的热计算

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span></div>

!!! info "章节概览"
    总传热系数、对数平均温差、效能–NTU 法。计算题每年都有。10.2.2 只看垂直折流板的管壳式和套管式，10.3.2 只要知道修正系数。

!!! warning "施工中"
    本章笔记正在整理中，敬请期待。

---

## 第十一章 · 传质学简介 { .exam-skip }

<div class="exam-tags"><span class="exam-tag exam-tag--none">考试可能性：不考</span></div>

!!! info "章节概览"
    老师明确不考。

!!! warning "施工中"
    本章笔记正在整理中，敬请期待。

---

## 第十二章 · 传热学专题及近期进展 { .exam-skip }

<div class="exam-tags"><span class="exam-tag exam-tag--none">考试可能性：不考</span></div>

!!! info "章节概览"
    老师明确不考。

!!! warning "施工中"
    本章笔记正在整理中，敬请期待。
