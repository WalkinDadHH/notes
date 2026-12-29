---
comments: true
---

# 工程流体力学（甲）Ⅱ

!!! note "课程信息"
    - **主讲教师**：俞自涛、范利武
    - **先修**：[工程流体力学（甲）Ⅰ](../fluid-mechanics/index.md)，提纲的章号接着甲Ⅰ往下排，从第七章开始
    - **期末考试**：**闭卷**，时间以教务通知为准
    - **题型**：提纲写的是填空、判断、证明、问答、简算、综合；12 月 29 日复习课又提到四选一的选择题

这是一份**面向期末的复习讲义**，按老师 12 月 20 日发的《期末复习提纲》编排，讲法和符号跟课堂手写讲义走，重点来自 11 月 10 日到 12 月 29 日的 8 次课堂字幕，最后一次是[复习课](#review-1229)。老师随后发的《提纲 2》也收进来了，见[提纲 2 的例题](#outline2)。没听过课的从[第零章](#ch0)开始看，考前复习可以直接跳到[老师划的重点](#review-class)、[往年回忆卷](#past-exams)和[证明题清单](#proof-list)。

---

## 这门课到底要学什么 { #big-picture }

一句话：**甲Ⅰ讲的是“不可压、沿一条线”的流动，甲Ⅱ把那几个简化一个一个拿掉。**

| 章 | 拿掉了什么简化 | 这一章只回答一个问题 | 学完手里多了什么 |
|---|---|---|---|
| [第七章](#ch7) | 密度不再是常数 | 气体跑得很快时，速度、压强、温度怎么一起变？ | 会算喷管 |
| [第八章](#ch8) | 不再只看一条线，要看整个平面（仍然没有黏性） | 流体绕过一个圆柱，每一点的速度和压强是多少？ | 会叠加流场，会算升力 |
| [第九章](#ch9) | 把黏性加回来 | 为什么第八章算出的阻力是零，真实阻力从哪来？ | 会算平板摩擦阻力 |
| [第十章](#ch10) | 流动可以突然跳变 | 超声速气流撞上高背压会怎样？ | 会算正激波前后参数 |

公式看着多，底层只有五条规则：质量守恒、牛顿第二定律、能量守恒、热力学第二定律，再加流体自己的性质。每个公式都是**从其中几条出发，加上几个简化假设**推出来的，清单在[0.8](#first-principles)。第一次学，建议一直带着这个问题往下看：这一步用的是哪条规则，又假设了什么？

### 四章是怎么连起来的

四章其实是**两条线**：

- **气体线：第七章 → 第十章。** 第七章假设气流变化平缓、没有损失（等熵）。背压不合适时，喷管里会冒出一道激波，等熵不成立，就需要第十章。最后两章合在一起，才能把[拉瓦尔喷管的变工况](#nozzle-off)讲完整。
- **绕流线：第八章 → 第九章。** 第八章不要黏性，漂亮地算出了圆柱绕流，升力也对，可**阻力等于零**，和事实不符。第九章说明问题出在贴着壁面的一层薄薄的流体，这就是**边界层**。第八章的结果没有作废，它成了边界层外面的流动。

时间只够看一条线时，先看绕流线。它内容多，老师说第九章“最重要、最难”。

### 每章的主干，用大白话说

**第七章**　气体的 $u,\ p,\ \rho,\ T$ 四个量一起变，所以要四个方程：连续、动量、能量、状态。全章的计算都是同一招：先找一个好算的参考状态（速度为零的**滞止状态**，或速度等于声速的**临界状态**），再用马赫数从参考状态换算到你要的截面。

**第八章**　直接解流场很难，于是绕个弯。流动如果**无旋**，速度就能写成一个函数 $\varphi$ 的梯度，方程变成线性的拉普拉斯方程。线性就能**叠加**：均匀流 + 偶极流 = 绕圆柱；再加一个点涡 = 有升力的绕圆柱。前半章讲“什么叫无旋、什么时候能保持无旋”，后半章讲“怎么叠加”。

**第九章**　加上黏性，得到 N-S 方程。它一般解不出来，于是两条路：形状特别简单的，直接积分（两块平板、斜面液膜）；雷诺数很大的，只在边界层里保留黏性，方程就简单多了。平板边界层又有两种解法：**布拉修斯**精确解，和更粗更通用的**动量积分方程**。

**第十章**　把激波当成一个没有厚度的面，前后各写一遍连续、动量、能量，两边一联立就能从波前算到波后。

## 怎么用这份讲义 { #how-to }

=== "第一次学（没听过课）"

    按顺序走，每一步做到“做到什么程度”那一栏再往下。

    | 步骤 | 读什么 | 做到什么程度 |
    |---|---|---|
    | 1 | [这门课到底要学什么](#big-picture)、[第零章](#ch0) | [0.8](#first-principles) 的五条规则能用自己的话说出来，自测全对 |
    | 2 | 第八章 [8.1](#motion)、[8.2](#rotational)、[8.6](#phi-psi) | 给一个速度场，能判断有没有 $\varphi$ 和 $\psi$，并求出来 |
    | 3 | [8.7](#basic-flows)、[8.8](#cylinder)、[8.9](#cylinder-gamma) | 白纸推出偶极流和绕圆柱 |
    | 4 | [8.3](#circulation)、[8.4](#vortex-tube)、[8.5](#kelvin) | 会算环量，默写两个定理的条件 |
    | 5 | 第九章 [9.1](#stress) 到 [9.4](#exact) | 独立解出两平板和斜面液膜 |
    | 6 | [9.5](#bl) 到 [9.8](#karman)，布拉修斯的推导可先跳过 | 换一个速度分布，也能用动量积分算到底 |
    | 7 | [9.9](#turbulent-bl)、[9.10](#mixed-bl) | 算出混合边界层的阻力 |
    | 8 | 第七章 [7.1](#basic-eq) 到 [7.6](#nozzle) | 给背压，先判断是否壅塞再计算 |
    | 9 | [第十章](#ch10)，再回来看 [7.7](#nozzle-off) | 画出变工况的压强分布图，算完带激波的喷管 |
    | 10 | [判断填空专练](#drill)、[往年回忆卷](#past-exams) | 限时做，判断题写理由 |

    先学第八章再学第七章，是因为第九章紧接着第八章，而第七章和第十章本来就是一套。带“推导”字样的折叠块，第一遍看不懂可以先放着。

=== "考前复习（学过了）"

    1. 看[复习课说了什么](#review-1229)和[老师划的重点](#review-class)，知道什么必考、什么不考。
    2. 翻[公式速查](#formula-quickref)，不认识的点进对应小节。
    3. 默写[证明题清单](#proof-list)的第一组。
    4. 做[提纲 2 的七道例题](#outline2)，再限时做[往年回忆卷](#past-exams)和[判断填空专练](#drill)。
    5. 最后一晚看各章“速记”和[最容易混淆的几组关系](#confusions)。

遇到不认识的词，查[名词小词典](#glossary)。

## 章节概览

| 章节 | 标题 | 一句话 | 考试可能性 | 重要程度 | 状态 |
|------|------|--------|------|------|------|
| [第零章](#ch0) | 零基础预备 | 数学工具、五条底层规则、控制体、热力学量 | 基础 | ★★☆ | ✅ |
| [第七章](#ch7) | 可压缩流体一维定常流动 | 声速、等熵关系、喷管计算 | 高 | ★★★ | ✅ |
| [第八章](#ch8) | 理想不可压缩流体势流和旋涡运动 | 有旋无旋、流函数、绕圆柱 | 必考 | ★★★ | ✅ |
| [第九章](#ch9) | 黏性不可压缩流体的运动 | N-S 方程、边界层、平板阻力 | 必考 | ★★★ | ✅ |
| [第十章](#ch10) | 激波与膨胀波 | 正激波前后参数 | 高 | ★★☆ | ✅ |

## 考前怎么用这一页 { #exam-guide }

正文标题下的标签和甲Ⅰ一样：“必考”只用在老师**课上说过必考或一定会考**的地方，“考试重点”也是老师的原话，其余是我根据提纲、手写稿和字幕做的判断，不是老师公布的范围。

### 12 月 29 日复习课说了什么 { #review-1229 }

最后一次课，俞老师把四章过了一遍。和考试直接有关的话整理在这里。

**题型和难度**

- 有填空、**四选一的选择题**、**辨析题**、问答题、计算题。证明题这次没单独提，但提纲里有，照常准备。
- 辨析题会给一句**似是而非**的话，要先判断对不对，再说明**对在哪里、错在哪里**。照着练：[辨析 8 道](#drill-1229)。
- 纯背诵的题最少。计算题不会超过作业的难度，第七章把提纲 2 的两道例题做会就差不多了。
- “没讲过的，我不会去考。”
- 复习“不是光复习这四章”。甲Ⅰ的[欧拉方程、雷诺数](#ch0-recall)和[圆管层流](#pipe-flow)也会用到。

**这次点名的内容**

| 内容 | 老师的说法 |
|---|---|
| [喷管](#nozzle)的两类计算：给流速流量求尺寸（设计），给尺寸求流速流量（校核） | “必考” |
| [怎样判断无旋](#rotational)，[开尔文定理](#kelvin)的三个条件和三个推论 | “我一定会考的”，考一道辨析题 |
| [无旋判据](#rotational) | “一定要背下来” |
| [绕圆柱流动](#cylinder)，有环量、无环量两幅图 | “一定要去推导一遍”，图要会画 |
| [库塔-茹科夫斯基定理](#cylinder-gamma) | “一定要掌握” |
| [边界层分离的原因](#separation) | “一定要掌握” |
| [广义牛顿内摩擦定律](#constitutive)的 6 个式子 | “一定要背下来” |
| [N-S 方程](#ns)每一项叫什么 | 至少要认识，知道哪项是惯性、压强、黏性 |
| [平板动量积分方程](#karman) | “一定要会”，考法是给出 $u/U$ 往下算 |
| [能量方程](#basic-eq) $h+u^2/2=C$ | “需要大家推导一遍，这是必须的” |
| [正激波](#shock-calc)前后参数 | 会算作业那种题就够 |

**这次说不考的**

- 张量的写法；斜激波。
- 布拉修斯解的推导、量级分析的过程。但**结论要记**：层流 $\delta\propto x^{1/2}$，湍流 $\delta\propto x^{4/5}$。
- 扰动传播和马赫锥的图不用画，但要看得懂。

!!! note "关于那份“AI 押题”"
    课上老师念到一份 AI 押的 7 道证明题和问答题，说“都是我想出的”，不会因为押中就不出，不过形式会变，比如证明题改成选择题。录屏没拍到这 7 道题，发下来的提纲 2 里也没有，所以这里没法列出来。

### 老师划的重点 { #review-class }

| 优先级 | 内容 | 老师的说法 | 日期 |
|---|---|---|---|
| **必考** | [偶极流](#doublet) | “这个每次考都会错的，这个是一定考的”，不会它就不会做绕圆柱 | 12-01 |
| **必考** | [流函数的负号](#psi) | $v=-\partial\psi/\partial x$ 的负号“一定要考的，知道为什么要负号” | 11-24 |
| **必考** | [有旋无旋的判断](#rotational) | “必考”，$\partial v/\partial x=\partial u/\partial y$ “一定要记下来” | 11-17 |
| **必考** | [涡管强度守恒](#vortex-tube) | “这是必考”，用高斯定理证明 | 11-17 |
| **必考** | [等熵关系](#isentropic) $p/\rho^\gamma=C$ | “这个东西当然必考的” | 11-10 |
| **必考** | [临界压比 0.528](#nozzle) | “这个题肯定要考”，先比背压和临界压强 | 11-17 |
| **必考** | [喷管的设计与校核](#nozzle) | “必考” | 12-29 |
| **必考** | [喷管变工况](#nozzle-off) | “基本上可以认为说一定会考的玩意儿” | 12-22 |
| **考试重点** | [边界层厚度](#bl) | “一定要记住……也是我们这次考试的重点” | 12-08 |
| **考试重点** | [位移厚度、动量损失厚度](#thickness) | “非常关键，这是必须” | 12-08 |
| **最重要** | [动量积分方程](#karman) | “我们这学期最重要的”；平板形式“必须印在脑海里” | 12-15 |
| **背下来** | [平板层流的几个数](#blasius) 5.0、1.721、0.664、0.332 | “这些数都要背下来” | 12-15 |
| **背下来** | [N-S 方程](#ns)每一项的意义 | “印在脑海里” | 12-08 |
| **背下来** | [本构方程](#constitutive) 6 个式子 | “得记住”“一定要背下来” | 12-01、12-29 |
| **必考** | [开尔文定理](#kelvin)三个条件、三个推论 | “我一定会考的”，考辨析题 | 12-29 |
| **背下来** | [截面积与速度](#area) $\mathrm dA/A=(\mathrm{Ma}^2-1)\,\mathrm du/u$ | “今天最需要记住就是这个” | 11-10 |
| **要会推** | $T_0/T=1+\frac{\gamma-1}{2}\mathrm{Ma}^2$ | “一定要顺手就能推出来”；12-29 又说“这公式必须记”，两样都做到 | 12-22、12-29 |

俞老师还提过，上学期的卷子在**基础概念**上丢分很多，所以填空、判断、问答别轻视。

**老师说不考或不用背的：**

- 最大速度状态的计算
- $A/A_*$ 与马赫数的关系式，课上说“不用背，不会考”。但提纲 2 又把它列进了必背公式，**稳妥起见要会用**，见[提纲 2](#outline2)
- 密度、压强、温度随 $\mathrm dA$ 变化的式子，不用背
- 柱坐标 N-S 方程（“放心，不会考的”）。提纲里写了柱坐标，知道有这个形式就行
- 用 $\mathrm{Ma}<0.3$ 划分可压与不可压，“不会去考你”
- 斜激波、等截面摩擦管流、等截面换热管流

### 题型与准备方法

前两年俞老师班的卷子结构一样，[回忆卷逐题解答](#past-exams)放在正文后面。判断题要写理由，每题 6 分，共 30 分，是最该提前练的部分。

| 题型 | 最可能出自 | 怎么准备 |
|---|---|---|
| 填空 | 定义、条件、数字 | 背每章末尾的「速记」 |
| 选择 | 定义、条件、谁和谁有关 | 做[四选一 8 道](#drill-1229) |
| 判断、辨析 | 容易说反的结论 | 做[判断题专练](#drill)和[辨析 8 道](#drill-1229)，再看[最容易混淆的几组关系](#confusions) |
| 证明 | 下面的清单 | 自己默写一遍，写清假设 |
| 问答 | 达朗贝尔佯谬、边界层分离、激波怎么形成、喷管变工况 | 用正文里的「问答写法」，按因果写 |
| 简算 | 环量、流函数、收缩喷管、正激波、平板层流 | 每类亲手算一道 |
| 综合 | 动量积分求边界层、混合边界层、拉瓦尔喷管加激波、有环量绕圆柱 | 把例题的步骤走顺 |

### 证明题清单 { #proof-list }

**往年考过的，最先练**

- [给速度场，证明满足连续方程且有势](#past-proofs)，两年都考
- [求圆周上的速度环量](#past-proofs)，两年都考
- [动量积分方程求边界层](#past-calc)，两年都以计算题出现

**第一组，先默写熟**

1. [声速公式](#sound) $c=\sqrt{\gamma RT}$
2. [截面积与速度的关系](#area)
3. [涡管强度守恒](#vortex-tube)
4. [流函数的存在与流量意义](#psi)、[等势线与流线正交](#cr)
5. [源汇叠加得到偶极流](#doublet)
6. [绕圆柱的速度、压强分布和升力](#cylinder)
7. [两平板间、斜面液膜的速度分布](#exact)
8. [动量积分方程](#karman)和[三次多项式例题](#cubic)

**第二组，时间够再看**

9. [滞止参数、临界参数关系](#isentropic)
10. [开尔文定理](#kelvin)
11. [本构方程](#constitutive)与 [N-S 方程](#ns)
12. [边界层方程的量级分析](#bl-eq)
13. [布拉修斯方程](#blasius)
14. [普朗特方程](#shock-relations) $\lambda_1\lambda_2=1$ 和激波前后参数比

### 提纲对照表 { #outline-map }

| 提纲条目 | 本页位置 |
|---|---|
| 七：运动微分方程、能量方程、等熵关系式 | [7.1](#basic-eq)、[7.2](#isentropic-law) |
| 七：声速与马赫数及推导 | [7.3](#sound) |
| 七：一维等熵流动基本关系式 | [7.4](#isentropic)、[7.5](#area) |
| 七：喷管流动计算和分析 | [7.6](#nozzle)、[7.7](#nozzle-off) |
| 八 1–5：有势流动、微团运动、变形率、旋转角速度 | [8.1](#motion) |
| 八 6：有旋无旋判断 | [8.2](#rotational) |
| 八 7–8：环量、旋涡强度、斯托克斯定理 | [8.3](#circulation) |
| 八 9–10：开尔文定理、正压性流体 | [8.5](#kelvin) |
| 八 11：势函数与流函数、柯西-黎曼条件 | [8.6](#phi-psi) |
| 八 12：基本平面势流 | [8.7](#basic-flows) |
| 八 13–14：绕圆柱、马格努斯、库塔-茹科夫斯基 | [8.8](#cylinder)、[8.9](#cylinder-gamma) |
| 九 1–2：应力分析、广义牛顿内摩擦定律 | [9.1](#stress)、[9.2](#constitutive) |
| 九 3：N-S 方程及定解条件 | [9.3](#ns) |
| 九 4：典型案例 | [9.4](#exact) |
| 九 5：边界层与三种厚度 | [9.5](#bl) |
| 九 6：平板层流边界层方程 | [9.6](#bl-eq) |
| 九 7：布拉修斯相似解 | [9.7](#blasius) |
| 九 8：冯·卡门动量积分方程 | [9.8](#karman) |
| 九 9–10：湍流、混合边界层 | [9.9](#turbulent-bl)、[9.10](#mixed-bl) |
| 十 1：激波主要特征 | [10.1](#shock-form) |
| 十 2–3：正激波前后参数 | [10.2](#shock-relations)、[10.3](#shock-calc) |

提纲第九章第 4 条写了库埃特流动、两固定平板泊肃叶流动，后面是一个逗号，像是漏了一项。课上仔细讲的例题是**斜面液膜**，很可能就是它，一起准备。

---

## 公式速查 { #formula-quickref }

=== "第七章"

    | 公式 | 条件 / 说明 | 详见 |
    |---|---|---|
    | $p=\rho RT$，$c_p-c_v=R$，$c_p=\dfrac{\gamma R}{\gamma-1}$ | 理想气体；空气 $\gamma=1.4$，$R=287\ \mathrm{J/(kg\cdot K)}$ | [7.1](#basic-eq) |
    | $\dfrac{p}{\rho^\gamma}=C$ | 等熵 | [7.2](#isentropic-law) |
    | $c=\sqrt{\gamma RT}$，$\mathrm{Ma}=\dfrac uc$ | $T$ 用开尔文；空气 $c\approx20.05\sqrt T$ | [7.3](#sound) |
    | $\dfrac{T_0}{T}=1+\dfrac{\gamma-1}{2}\mathrm{Ma}^2$ | 绝热即可 | [7.4](#isentropic) |
    | $\dfrac{p_0}{p}=\left(\dfrac{T_0}{T}\right)^{\gamma/(\gamma-1)}$，$\dfrac{\rho_0}{\rho}=\left(\dfrac{T_0}{T}\right)^{1/(\gamma-1)}$ | 等熵 | [7.4](#isentropic) |
    | $\dfrac{T_*}{T_0}=0.833$，$\dfrac{p_*}{p_0}=0.528$，$\dfrac{\rho_*}{\rho_0}=0.634$ | $\gamma=1.4$ | [7.4](#isentropic) |
    | $\dfrac{\mathrm dA}{A}=(\mathrm{Ma}^2-1)\dfrac{\mathrm du}{u}$ | 等熵变截面 | [7.5](#area) |
    | $Q_{m}=0.0404\,\dfrac{p_0A_*}{\sqrt{T_0}}$ | 空气，喉部已达声速，SI 单位 | [7.6](#nozzle) |

=== "第八章"

    | 公式 | 条件 / 说明 | 详见 |
    |---|---|---|
    | $\omega_z=\dfrac12\left(\dfrac{\partial v}{\partial x}-\dfrac{\partial u}{\partial y}\right)$ | 为零即平面无旋 | [8.1](#motion) |
    | $\Gamma=\oint\boldsymbol V\cdot\mathrm d\boldsymbol s=\iint\boldsymbol\Omega\cdot\boldsymbol n\,\mathrm dA$，$\boldsymbol\Omega=2\boldsymbol\omega$ | 斯托克斯定理，逆时针为正 | [8.3](#circulation) |
    | $u=\dfrac{\partial\varphi}{\partial x}=\dfrac{\partial\psi}{\partial y}$，$v=\dfrac{\partial\varphi}{\partial y}=-\dfrac{\partial\psi}{\partial x}$ | 柯西-黎曼条件 | [8.6](#cr) |
    | 点源 $\varphi=\dfrac{Q}{2\pi}\ln r$，$\psi=\dfrac{Q}{2\pi}\theta$ | 点汇取负号 | [8.7](#basic-flows) |
    | 点涡 $\varphi=\dfrac{\Gamma}{2\pi}\theta$，$\psi=-\dfrac{\Gamma}{2\pi}\ln r$ | 逆时针为正 | [8.7](#basic-flows) |
    | 偶极流 $\varphi=\dfrac{M}{2\pi}\dfrac{x}{r^2}$，$\psi=-\dfrac{M}{2\pi}\dfrac{y}{r^2}$ | $M=2aQ$，左源右汇 | [8.7](#doublet) |
    | $R=\sqrt{\dfrac{M}{2\pi V_\infty}}$，表面 $v_\theta=-2V_\infty\sin\theta$ | 无环量绕圆柱 | [8.8](#cylinder) |
    | $\bar p=1-4\sin^2\theta$ | 圆柱表面压强系数 | [8.8](#cylinder) |
    | $\sin\theta_s=-\dfrac{\Gamma}{4\pi RV_\infty}$，$F_y=\rho V_\infty\Gamma$ | $\Gamma$ 顺时针为正，单位长度 | [8.9](#cylinder-gamma) |

=== "第九章"

    | 公式 | 条件 / 说明 | 详见 |
    |---|---|---|
    | $\sigma_{xx}=-p+2\mu\dfrac{\partial u}{\partial x}$，$\tau_{xy}=\mu\left(\dfrac{\partial v}{\partial x}+\dfrac{\partial u}{\partial y}\right)$ | 不可压牛顿流体 | [9.2](#constitutive) |
    | $\dfrac{\partial\boldsymbol V}{\partial t}+(\boldsymbol V\cdot\nabla)\boldsymbol V=\boldsymbol f-\dfrac1\rho\nabla p+\nu\nabla^2\boldsymbol V$ | 不可压 N-S 方程 | [9.3](#ns) |
    | $\delta^*=\displaystyle\int_0^\delta\left(1-\frac uU\right)\mathrm dy$ | 位移厚度 | [9.5](#thickness) |
    | $\delta^{**}=\displaystyle\int_0^\delta\frac uU\left(1-\frac uU\right)\mathrm dy$ | 动量损失厚度，也写作 $\theta$ | [9.5](#thickness) |
    | $\dfrac{\mathrm d\delta^{**}}{\mathrm dx}=\dfrac{\tau_w}{\rho U^2}$ | 平板，层流湍流都能用 | [9.8](#karman) |

    | 平板 | 层流（布拉修斯） | 湍流（1/7 次方律） |
    |---|---|---|
    | $\delta/x$ | $5.0\,\mathrm{Re}_x^{-1/2}$ | $0.37\,\mathrm{Re}_x^{-1/5}$ |
    | $\tau_w/\rho U^2$ | $0.332\,\mathrm{Re}_x^{-1/2}$ | $0.0288\,\mathrm{Re}_x^{-1/5}$ |
    | 总阻力系数 $C_D$ | $1.328\,\mathrm{Re}_L^{-1/2}$ | $0.072\,\mathrm{Re}_L^{-1/5}$ |
    | $\delta$ 随 $x$ | $x^{1/2}$ | $x^{4/5}$ |

=== "第十章"

    | 公式 | 说明 |
    |---|---|
    | $V_1V_2=c_*^2$，$\lambda_1\lambda_2=1$ | 普朗特方程 |
    | $\mathrm{Ma}_2^2=\dfrac{2+(\gamma-1)\mathrm{Ma}_1^2}{2\gamma\mathrm{Ma}_1^2-(\gamma-1)}$ | 波后马赫数 |
    | $\dfrac{\rho_2}{\rho_1}=\dfrac{V_1}{V_2}=\dfrac{(\gamma+1)\mathrm{Ma}_1^2}{2+(\gamma-1)\mathrm{Ma}_1^2}$ | 极限 $\dfrac{\gamma+1}{\gamma-1}=6$ |
    | $\dfrac{p_2}{p_1}=\dfrac{2\gamma}{\gamma+1}\mathrm{Ma}_1^2-\dfrac{\gamma-1}{\gamma+1}$ | 激波强度 |
    | $T_{01}=T_{02}$，$\Delta s=R\ln\dfrac{p_{01}}{p_{02}}>0$ | 绝热、不可逆 |

    推导都在 [10.2](#shock-relations)。

=== "符号"

    | 符号 | 含义 | 注意 |
    |---|---|---|
    | $c$ | 当地声速 | 甲Ⅰ附录写作 $a$ |
    | $\gamma$ | 比热比（第七、十章）；$\gamma_x,\gamma_y,\gamma_z$ 是角变形率（第八、九章） | 甲Ⅰ里 $\gamma=\rho g$ |
    | 下标 $0$、$*$ | 滞止、临界 | $\delta^*$ 的星号是位移厚度，和临界无关 |
    | $\lambda=u/c_*$ | 速度系数 | 甲Ⅰ里 $\lambda$ 是沿程阻力系数 |
    | $p_b$、$p_e$ | 背压、出口压强 | 两者不一定相等 |
    | $\boldsymbol\omega$、$\boldsymbol\Omega$ | 旋转角速度、涡量 | $\boldsymbol\Omega=2\boldsymbol\omega$ |
    | $\Gamma$、$I$ | 速度环量、旋涡强度 | 由斯托克斯定理相等 |
    | $Q$ | 平面流动的单位厚度体积流量 | $\mathrm{m^2/s}$ |
    | $V_\infty$、$U$ | 绕圆柱来流速度、边界层外缘速度 | |

---

## 第零章 · 零基础预备 { #ch0 }

!!! info "章节概览"
    后面四章反复用到的数学和物理，这里各用一个小例子讲清楚。学过甲Ⅰ和微积分的同学，直接做[本章自测](#ch0-test)，会做就跳过。

### 0.1 流场：每个点上都有一个速度 { #ch0-field }

研究流体不跟着某一滴水跑，而是**盯住空间里的每个点**，记下流到这里的流体有多快。平面流动里，点 $(x,y)$ 的速度有两个分量：$u$ 沿 $x$ 方向，$v$ 沿 $y$ 方向。

例如 $u=2x,\ v=-2y$：在点 $(1,1)$，速度是 $(2,-2)$，向右下方流；在原点，速度是零，这样的点叫**滞止点**。

- **定常**：每个点的速度不随时间变。注意流体质点仍然可以加速，比如水流进细管会变快。
- **流线**：处处和速度相切的线。把速度的箭头首尾连起来就是流线。

### 0.2 偏导数：只让一个量变 { #ch0-partial }

$\dfrac{\partial u}{\partial y}$ 的意思是：$x$ 不动，$y$ 增加一点点，$u$ 变多少。求的时候把别的字母都当常数。

例如 $u=3x^2y$：$\dfrac{\partial u}{\partial x}=6xy$，$\dfrac{\partial u}{\partial y}=3x^2$。

这门课里四个一阶偏导数各有画面，记住就不会乱：

| 偏导数 | 画面 |
|---|---|
| $\dfrac{\partial u}{\partial x}$ | 往右走，向右的速度变快：流体被**拉长** |
| $\dfrac{\partial v}{\partial y}$ | 往上走，向上的速度变快：同样是拉长 |
| $\dfrac{\partial u}{\partial y}$ | 上层比下层跑得快：流体被**搓动** |
| $\dfrac{\partial v}{\partial x}$ | 右边比左边升得快：同样是搓动 |

前两个管“体积变不变”，后两个管“转不转”。第八章几乎全部建立在这句话上。

**隔一小步的值**。知道了变化率，就能算出旁边一点的值：

$$
u(x+\mathrm dx)=u(x)+\frac{\partial u}{\partial x}\,\mathrm dx
$$

就是“原来的值 + 变化率 × 走了多远”。好比车速每秒增加 2 m/s，现在 10 m/s，0.1 秒后就是 $10+2\times0.1=10.2$ m/s。后面几乎所有推导的第一步，都是用它写出小方块**对面那一侧**的速度、压强或应力。

### 0.3 散度、旋度、梯度 { #ch0-nabla }

$\nabla$ 只是一个记号，三种用法对应三件事：

| 记号 | 平面流动里等于 | 回答什么问题 |
|---|---|---|
| 散度 $\nabla\cdot\boldsymbol V$ | $\dfrac{\partial u}{\partial x}+\dfrac{\partial v}{\partial y}$ | 流体在这一点是净流出还是净流入？不可压时等于零 |
| 旋度 $\nabla\times\boldsymbol V$（只有 $z$ 分量） | $\dfrac{\partial v}{\partial x}-\dfrac{\partial u}{\partial y}$ | 放一个小叶轮在这一点，会不会转？ |
| 梯度 $\nabla\varphi$ | $\left(\dfrac{\partial\varphi}{\partial x},\dfrac{\partial\varphi}{\partial y}\right)$ | $\varphi$ 往哪个方向涨得最快？ |

例如 $u=2x,\ v=-2y$：散度 $2-2=0$，旋度 $0-0=0$，既不可压又无旋。

??? note "散度为什么是“净流出”：数一个小方格"
    取宽 $\mathrm dx$、高 $\mathrm dy$ 的小方格（垂直纸面厚度取 1），数每秒进出的体积。

    - 左边流进 $u\,\mathrm dy$，右边流出 $\left(u+\dfrac{\partial u}{\partial x}\mathrm dx\right)\mathrm dy$，左右合计净流出 $\dfrac{\partial u}{\partial x}\mathrm dx\,\mathrm dy$。
    - 上下同理，净流出 $\dfrac{\partial v}{\partial y}\mathrm dx\,\mathrm dy$。

    相加再除以面积 $\mathrm dx\,\mathrm dy$，就是散度。密度不变时，方格里装不下更多流体，净流出只能是零：

    $$
    \frac{\partial u}{\partial x}+\frac{\partial v}{\partial y}=0
    $$

    所以这个式子就是**质量守恒**，只是写在了一个点上。旋度也能用小方格数出来，见[斯托克斯定理](#circulation)。

### 0.4 全微分：由两个偏导数找回原函数 { #ch0-total }

如果 $\varphi$ 的两个偏导数是 $u$ 和 $v$，那么

$$
\mathrm d\varphi=u\,\mathrm dx+v\,\mathrm dy
$$

反过来，随便给两个函数 $u,v$，不一定找得到这样的 $\varphi$。能找到的条件是**交叉求导相等**：$\dfrac{\partial u}{\partial y}=\dfrac{\partial v}{\partial x}$，因为它们都等于 $\dfrac{\partial^2\varphi}{\partial x\partial y}$。

**怎么找**，三步，以 $u=2x+y,\ v=x$ 为例：

1. 检查：$\dfrac{\partial u}{\partial y}=1$，$\dfrac{\partial v}{\partial x}=1$，相等，存在。
2. 对 $x$ 积分 $u$：$\varphi=x^2+xy+g(y)$。这里的“常数”可以含 $y$，因为对 $x$ 求偏导时它会消失。
3. 对 $y$ 求导，和 $v$ 比：$x+g'(y)=x$，所以 $g$ 是常数，$\varphi=x^2+xy$。

第八章求势函数和流函数，用的就是这三步。

### 0.5 极坐标：绕圈的流动用它最省事 { #ch0-polar }

点的位置用到原点的距离 $r$ 和角度 $\theta$ 表示，$x=r\cos\theta$，$y=r\sin\theta$。速度也换两个方向来分：

- $v_r$：**径向**，背离原点为正。
- $v_\theta$：**周向**，逆时针为正。

比如水平来流 $V_\infty$，在角度 $\theta$ 处分解：$v_r=V_\infty\cos\theta$，$v_\theta=-V_\infty\sin\theta$。取 $\theta=90^\circ$（正上方）检查：$v_r=0$，$v_\theta=-V_\infty$，水平向右在正上方正是顺时针方向，负号对了。

极坐标里，周向走一小步的长度是 $r\,\mathrm d\theta$，不是 $\mathrm d\theta$。所以梯度的两个分量是 $\dfrac{\partial\varphi}{\partial r}$ 和 $\dfrac1r\dfrac{\partial\varphi}{\partial\theta}$，那个 $\dfrac1r$ 就是这样来的。

### 0.6 小量和量级：什么可以扔掉 { #ch0-small }

- **二阶小量**：$\mathrm d\rho$ 和 $\mathrm du$ 都很小，它们的乘积 $\mathrm d\rho\,\mathrm du$ 小得多，可以扔掉。好比 1% 的 1% 只有万分之一。
- **微分两边取对数**：$\rho uA=C$ 取对数再微分，立刻得到 $\dfrac{\mathrm d\rho}\rho+\dfrac{\mathrm du}u+\dfrac{\mathrm dA}A=0$。意思是三个量的**百分比变化加起来为零**。
- **量级**：只估大概多大，写作 $\sim$。$u$ 在厚度 $\delta$ 内从 0 变到 $U$，就说 $\dfrac{\partial u}{\partial y}\sim\dfrac U\delta$，再求一次导 $\dfrac{\partial^2u}{\partial y^2}\sim\dfrac U{\delta^2}$。边界层方程就是这样估出来的。

### 0.7 跟着一小团流体走：加速度怎么写 { #ch0-material }

牛顿第二定律管的是**一团确定的流体**，可我们记录的是**空间每个点**的速度。要用 $F=ma$，先得从速度场算出流体团的加速度。

一团流体在 $\mathrm dt$ 时间里，自己向右挪了 $u\,\mathrm dt$，向上挪了 $v\,\mathrm dt$。它的速度变了，原因有两个：这个地方的速度本来就在随时间变；它**搬到了速度不同的新地方**。加起来除以 $\mathrm dt$：

$$
a_x=\frac{\mathrm du}{\mathrm dt}=\underbrace{\frac{\partial u}{\partial t}}_{\text{当地加速度}}+\underbrace{u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}}_{\text{搬家带来的加速度}}
$$

后一部分常简写成 $(\boldsymbol V\cdot\nabla)u$，叫**对流加速度**。

例如 $u=2x,\ v=-2y$，不随时间变，是定常流动。可是 $a_x=u\cdot2+v\cdot0=4x$，在 $(1,1)$ 点流体正以 4 的加速度向右加速。**定常不等于没有加速度**，水流进细管会变快就是这样。

### 0.8 全课的五条底层规则 { #first-principles }

这门课没有别的秘密。下面五条是出发点，其余公式都能从它们推回来。

| 底层规则 | 大白话 | 在流体里写成什么 |
|---|---|---|
| ① 质量守恒 | 流进多少，就流出多少或存下多少 | 连续性方程 |
| ② 牛顿第二定律 | 受了力，动量才会变 | 欧拉方程、N-S 方程、动量方程；沿流线积分是伯努利方程 |
| ③ 能量守恒 | 能量只会换个样子 | $h+\dfrac{u^2}{2}=$ 常数（绝热、无轴功） |
| ④ 热力学第二定律 | 有损失的过程回不去 | 绝热过程熵不减，有摩擦或激波时熵增加 |
| ⑤ 流体自己的性质 | 不是推出来的，是实验量出来的 | $p=\rho RT$；$\tau=\mu\,\dfrac{\mathrm du}{\mathrm dy}$ |

还有一类是**纯数学**，和流体受什么力无关：散度、旋度、斯托克斯定理、涡管强度守恒。所以它们对有黏性的流体也成立。

**考场上忘了公式，从哪里推回来**

| 要的公式 | 用哪几条 | 加了什么假设 |
|---|---|---|
| [等熵关系](#isentropic-law) $p/\rho^\gamma=C$ | ③⑤ | 绝热、无摩擦 |
| [声速](#sound) $c=\sqrt{\gamma RT}$ | ①②⑤ | 扰动微弱、等熵 |
| [总温](#isentropic) $T_0/T$ | ③⑤ | 绝热 |
| [截面积与速度](#area) | ①② | 等熵 |
| [拉普拉斯方程](#phi-psi) $\nabla^2\varphi=0$ | ① | 不可压、无旋 |
| [圆柱表面压强和升力](#cylinder-gamma) | ①② | 无黏、不可压、无旋 |
| [N-S 方程](#ns) | ①②⑤ | 不可压、牛顿流体 |
| [动量积分方程](#karman) | ①② | 边界层很薄 |
| [正激波关系](#shock-relations) | ①②③⑤，④定方向 | 绝热、激波极薄 |

**假设就是公式的使用范围。** 判断题最爱把假设悄悄换掉，比如把“绝热”换成“等熵”。背公式时连同最后一列一起背。

### 0.9 画一个框来算账：控制体 { #ch0-cv }

用上面几条规则，最省事的办法是在流场里画一个**固定的框**，只管进出，不管框里的细节。这个框叫**控制体**。下面只看定常流动，框里的东西不随时间变。

**① 质量账**　速度 $u$ 的流体，1 秒钟走 $u$ 米，穿过面积 $A$ 的那一段体积是 $uA$，质量是

$$
Q_m=\rho uA
$$

进出相等：$\rho_1u_1A_1=\rho_2u_2A_2$。例如水以 2 m/s 流过 $0.01\ \mathrm{m^2}$ 的管子，每秒通过 $1000\times2\times0.01=20\ \mathrm{kg}$。

**② 动量账**　每秒有 $Q_m$ 千克流体带着速度 $u_1$ 进来，又带着速度 $u_2$ 离开，每秒动量的变化就是 $Q_m(u_2-u_1)$。牛顿第二定律说，这必须由外力提供：

$$
\boxed{\sum F=Q_m(u_2-u_1)}
$$

即**合外力 = 每秒流出的动量 − 每秒流入的动量**。外力里别漏了压强：四周的流体总是**往框里推**，左端面推力向右，是 $+p_1A_1$；右端面推力向左，是 $-p_2A_2$。

例如上面那股水（20 kg/s，2 m/s）垂直冲到墙上，向四周摊开，$x$ 方向的速度从 2 变成 0。水受的力是 $20\times(0-2)=-40\ \mathrm N$，负号表示向左；反过来墙受到 40 N 向右的力。

声速、动量积分方程、激波，用的都是这一条。

**③ 能量账**　1 千克流体进来，带着内能 $e_1$ 和动能 $\dfrac{u_1^2}{2}$。另外，后面的流体要把它**推进**框里，推力 $p_1A_1$ 每秒走 $u_1$，每秒做功 $p_1A_1u_1$，摊到每千克是 $\dfrac{p_1}{\rho_1}$。出口同理。不加热、不装叶轮时，进出相等：

$$
e_1+\frac{p_1}{\rho_1}+\frac{u_1^2}{2}=e_2+\frac{p_2}{\rho_2}+\frac{u_2^2}{2}
$$

$e+p/\rho$ 总是一起出现，于是给它起个名字叫**焓** $h$，式子就成了 $h+\dfrac{u^2}{2}=$ 常数。

### 0.10 甲Ⅰ里要带过来的三样东西 { #ch0-recall }

**① 连续性方程**　就是上一节的质量账，$\rho uA=$ 常数。不可压时 $uA=$ 常数，管子越细流得越快。

**② 伯努利方程**　理想、不可压、定常，沿流线（忽略高度变化）

$$
p+\frac12\rho V^2=\text{常数}
$$

它就是 $F=ma$。沿流线取一小段流体，长 $\mathrm ds$，截面积 $\mathrm dA$：

- 后面推它的力 $p\,\mathrm dA$，前面顶它的力 $(p+\mathrm dp)\,\mathrm dA$，合力是 $-\mathrm dp\,\mathrm dA$。
- 质量 $\rho\,\mathrm ds\,\mathrm dA$，加速度按 [0.7](#ch0-material) 是 $V\dfrac{\mathrm dV}{\mathrm ds}$。

令两边相等，约去 $\mathrm dA$：

$$
-\mathrm dp=\rho V\,\mathrm dV
$$

$\rho$ 是常数时，积分就得到伯努利方程。所以**速度大的地方压强小**，因果是这样的：流体要加速，后面的压强必须比前面大；它跑到前面时速度变大了，那里的压强自然低。

第八章的压强全靠它算。例如水以 2 m/s 流动，加速到 4 m/s，压强降低 $\frac12\times1000\times(16-4)=6000\ \mathrm{Pa}$。流动**处处无旋**时，这个常数在整个流场都一样，不只限于同一条流线。

**③ 黏性和雷诺数**　相邻两层流体速度不同，就互相拖拽，单位面积的拖力 $\tau=\mu\dfrac{\mathrm du}{\mathrm dy}$。快的一层被拖慢，慢的一层被带快。$\mu$ 是动力黏度，$\nu=\mu/\rho$ 是运动黏度。雷诺数

$$
\mathrm{Re}=\frac{UL}{\nu}\sim\frac{\text{惯性力}}{\text{黏性力}}
$$

很大时黏性力看起来可以忽略。第九章讲为什么在壁面附近不能忽略。

??? note "雷诺数为什么是这个样子"
    比较 1 千克流体的两种量，只看数量级。速度变化约 $U$，发生在距离 $L$ 上：

    - 惯性（加速度）$u\dfrac{\partial u}{\partial x}\sim\dfrac{U^2}{L}$
    - 黏性力 $\nu\dfrac{\partial^2u}{\partial y^2}\sim\dfrac{\nu U}{L^2}$

    相除得 $\dfrac{UL}{\nu}$。它没有单位，因为是两个同类的量在比。

忘了的话回看甲Ⅰ的[连续性方程](../fluid-mechanics/index.md#proof-continuity)、[伯努利方程](../fluid-mechanics/index.md#bernoulli)和[雷诺数](../fluid-mechanics/index.md#reynolds-number)。

### 0.11 沿一条线、一个面累加 { #ch0-integral }

积分号上带个圈，看着吓人，意思只是“切成小段，算完加起来”。

**沿线累加** $\displaystyle\int\boldsymbol V\cdot\mathrm d\boldsymbol s$：每走一小步，取速度**顺着脚步方向的分量**，乘以步长，再相加。风速处处是 3 m/s，顺风走 2 m 得 6，逆风走 2 m 得 $-6$，横着走得 0。圈 $\oint$ 表示最后回到起点。

**沿面累加** $\displaystyle\iint\boldsymbol V\cdot\boldsymbol n\,\mathrm dA$：每一小块面积，取速度**垂直穿过它的分量**，乘以面积，再相加，得到每秒穿过的流量。$\boldsymbol n$ 是这块面的法线方向，和面相切的速度不算数。

**一个马上会用到的例子**：流体像光盘一样整体旋转，角速度 $\omega$，半径 $r$ 处速度 $\omega r$，处处顺着圆周。沿圆周走一圈，累加得

$$
2\pi r\cdot\omega r=2\omega\cdot\pi r^2
$$

正好是**两倍角速度乘以圆的面积**。第八章的环量、涡量和斯托克斯定理，说的就是这件事。

**高斯定理**：把一块体积切成许多小方块，每块都数一数净流出多少（散度）。相邻两块的公共面，从这块流出就是流进那块，全部抵消，只剩最外层表面。所以

$$
\iiint_\tau\nabla\cdot\boldsymbol V\,\mathrm d\tau=\oint_A\boldsymbol V\cdot\boldsymbol n\,\mathrm dA
$$

即**里面净流出的总和 = 穿出外表面的总量**。它对任何矢量都成立，[涡管强度守恒](#vortex-tube)就是把速度换成了涡量。

### 0.12 气体的几个热力学量 { #ch0-thermo }

第七、十章要用，每个量一句话：

| 量 | 是什么 | 理想气体的算法 |
|---|---|---|
| 绝对温度 $T$ | 从绝对零度量起，单位 K | 摄氏度加 273 |
| 绝对压强 $p$ | 从真空量起 | 表压加大气压 |
| 状态方程 | 三个量知道两个就能求第三个 | $p=\rho RT$，空气 $R=287$ |
| 内能 $e$ | 分子热运动的能量 | $c_vT$ |
| 焓 $h$ | 流动的气体带着的能量，内能再加上推动它流动的那份 $p/\rho$，来历见 [0.9](#ch0-cv) | $c_pT$，空气 $c_p=1004.5$ |
| 熵 $s$ | 衡量过程有没有损失。绝热过程中，无损失则不变，有损失则增大 | 见 [7.2](#isentropic-law) |

$R,c_p,c_v$ 的单位都是 $\mathrm{J/(kg\cdot K)}$。

算一个：空气 27 ℃、100 kPa，$T=300\ \mathrm K$，$\rho=\dfrac{100\,000}{287\times300}=1.16\ \mathrm{kg/m^3}$。**压强要换成 Pa，温度要换成 K**，这两步错了，后面全错。

### 0.13 换个坐标系看流动 { #ch0-frame }

无风时开车，车外的空气是静止的；坐在车里伸出手，却感到风迎面吹来。两种看法都对，只差一个车速。

流体力学里专挑**看起来定常**的那个坐标系。声波、激波、飞机、香蕉球都在动，跟着它们一起走，就变成“东西不动，流体以同样的速度迎面流来”。换坐标系时，**速度要加减，压强、密度、温度不变**。

### 0.14 本章自测 { #ch0-test }

1. $u=x^2y$，求 $\dfrac{\partial u}{\partial x}$ 和 $\dfrac{\partial u}{\partial y}$。
2. $u=3x,\ v=-3y$，散度和旋度各是多少？
3. $u=y,\ v=x$，求 $\varphi$ 使 $\dfrac{\partial\varphi}{\partial x}=u,\ \dfrac{\partial\varphi}{\partial y}=v$。
4. 空气 $p=200\ \mathrm{kPa}$，$t=47\,^\circ\mathrm C$，密度是多少？
5. 气体密度增加 2%，管道截面不变，流速怎么变？
6. 飞机以 200 m/s 在静止空气中飞行，站在飞机上看，机翼上方某处气流速度是 250 m/s。地面上的人看，这处空气的速度是多少？
7. $u=3x,\ v=-3y$，定常。$(2,1)$ 点流体的加速度 $a_x$ 是多少？
8. 水平管里水的流量是 $10\ \mathrm{kg/s}$，进口速度 5 m/s，出口速度 8 m/s，方向不变。水受到的水平合力是多少？

??? question "答案"
    1. $2xy$；$x^2$。
    2. 散度 $3-3=0$；旋度 $0-0=0$。
    3. 交叉求导都是 1，存在。$\varphi=xy$。
    4. $T=320\ \mathrm K$，$\rho=\dfrac{200\,000}{287\times320}=2.18\ \mathrm{kg/m^3}$。
    5. 三个百分比之和为零，流速减小约 2%。
    6. $250-200=50\ \mathrm{m/s}$，方向和飞机飞行方向相反。
    7. $a_x=u\dfrac{\partial u}{\partial x}+v\dfrac{\partial u}{\partial y}$，代入得 $3x\cdot3+0=9x=18$。
    8. $10\times(8-5)=30\ \mathrm N$，顺着流动方向。

### 0.15 名词小词典 { #glossary }

| 词 | 一句话解释 | 详见 |
|---|---|---|
| 控制体 | 在流场里画的一个固定的框，只算进出的账 | [0.9](#ch0-cv) |
| 对流加速度 | 流体搬到速度不同的地方而产生的加速度 | [0.7](#ch0-material) |
| 理想流体 | 没有黏性的流体，和“理想气体”是两回事 | [第八章](#ch8) |
| 理想气体 | 满足 $p=\rho RT$ 的气体，可以有黏性 | [7.1](#basic-eq) |
| 滞止 | 流体减速到停住 | [7.4](#isentropic) |
| 临界 | 流速恰好等于当地声速 | [7.4](#isentropic) |
| 背压 | 喷管出口外面环境的压强 | [7.6](#nozzle) |
| 壅塞 | 喉部到了声速，流量封顶 | [7.6](#nozzle) |
| 变工况 | 喷管形状不变，背压偏离设计值 | [7.7](#nozzle-off) |
| 环量 | 沿封闭曲线走一圈，速度的切向分量累加起来 | [8.3](#circulation) |
| 涡量 | 旋转角速度的两倍 | [8.3](#circulation) |
| 有势 | 速度能写成某个函数的梯度，等价于无旋 | [8.6](#phi-psi) |
| 奇点 | 速度变成无穷大的点，如点源、点涡的中心 | [8.7](#basic-flows) |
| 本构方程 | 应力和变形率之间的关系，由材料性质决定 | [9.2](#constitutive) |
| 牛顿流体 | 应力与变形率成正比的流体，如水、空气、油 | [9.2](#constitutive) |
| 外缘 | 边界层的外边界，那里速度已经接近外流 | [9.5](#bl) |
| 顺压、逆压 | 沿流动方向压强降低、压强升高 | [9.5](#separation) |
| 转捩 | 层流变成湍流 | [9.9](#turbulent-bl) |
| 压缩波、膨胀波 | 经过后压强升高的波、压强降低的波 | [10.1](#shock-form) |

---

## 第七章 · 可压缩流体一维定常流动 { #ch7 }

!!! info "章节概览"
    气体高速流动时密度会明显变化。本章只看最简单的情形：**一维、定常、绝热、无摩擦**。先把声速算出来，再用马赫数把所有参数串起来，最后算喷管。

    **从哪出发**：质量守恒、牛顿第二定律、能量守恒，加上 $p=\rho RT$，四条正好解四个未知量。

    **学完要会**：推声速公式；从能量方程推出 $T_0/T$；说清为什么超声速加速反而要扩张；给定背压，判断喷管工况并算出流量。

### 7.1 四个未知量，四个方程 { #basic-eq }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会推导</span></div>

不可压流动只要求 $u$ 和 $p$。气体的密度会变，密度又和温度有关，所以未知量是 $u,p,\rho,T$ 四个，要四个方程才能封闭：

| 方程 | 积分形式 | 微分形式 |
|---|---|---|
| 连续 | $\rho uA=C$ | $\dfrac{\mathrm d\rho}{\rho}+\dfrac{\mathrm du}{u}+\dfrac{\mathrm dA}{A}=0$ |
| 运动（无黏，不计重力） | $\displaystyle\int\frac{\mathrm dp}{\rho}+\frac{u^2}{2}=C$ | $u\,\mathrm du+\dfrac{\mathrm dp}{\rho}=0$ |
| 能量（绝热，无轴功） | $h+\dfrac{u^2}{2}=C$ | $\mathrm dh+u\,\mathrm du=0$ |
| 状态 | $p=\rho RT$ | $\dfrac{\mathrm dp}{p}=\dfrac{\mathrm d\rho}{\rho}+\dfrac{\mathrm dT}{T}$ |

??? note "这四个方程从哪来"
    - **连续**：[质量账](#ch0-cv)，$\rho uA=C$。两边取对数再微分，就是右边那一列。
    - **运动**：取管中一小段流体，和推[伯努利方程](#ch0-recall)时一样，压差推着它加速，得 $-\mathrm dp=\rho u\,\mathrm du$。区别只在下一步：现在 $\rho$ 会变，不能提到积分号外面，所以积分写成 $\displaystyle\int\frac{\mathrm dp}{\rho}$。
    - **能量**：[能量账](#ch0-cv)，不加热、不做轴功，$h+\dfrac{u^2}{2}$ 进出相等。
    - **状态**：实验总结出来的气体性质，不是推出来的。

**比热关系**（迈耶公式，老师要求一定记下来）：

$$
c_p-c_v=R,\qquad \gamma=\frac{c_p}{c_v}\quad\Rightarrow\quad c_v=\frac{R}{\gamma-1},\quad c_p=\frac{\gamma R}{\gamma-1}
$$

$c_p$ 为什么比 $c_v$ 大：把 1 kg 气体加热 1 K，体积锁死时，热量全部变成内能，要 $c_v$；压强不变时，气体会膨胀，还得额外出力推开外界，这份功是 $p\,\Delta(1/\rho)=R\,\Delta T=R$。所以多花的正好是 $R$。

能量方程用不同的量写出来，是同一件事：

$$
c_pT+\frac{u^2}{2}=\frac{\gamma}{\gamma-1}\frac p\rho+\frac{u^2}{2}=\frac{c^2}{\gamma-1}+\frac{u^2}{2}=C
$$

!!! key-point "能量方程的物理意义"
    把 $h$ 拆开，$h=e+p/\rho$。所以它说的是：绝热流动中，单位质量气体的**内能、压强势能、动能之和不变**。

    它**有没有黏性都成立**。壁面上流体速度为零，摩擦力不对外做功，只是把机械能转成了内能，总和不变。能量方程要的条件是绝热，不是等熵。

### 7.2 等熵关系 { #isentropic-law }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟</span></div>

**等熵 = 绝热 + 可逆（无摩擦、无激波）**。可逆的意思是没有损失：把气体压紧再放开，能原样弹回去。

**从能量守恒直接推**。1 kg 气体不和外界换热，又没有摩擦，它的内能只有一个来源：外界压缩它做的功。体积是 $1/\rho$，所以

$$
c_v\,\mathrm dT=-p\,\mathrm d\!\left(\frac1\rho\right)=\frac{p}{\rho^2}\,\mathrm d\rho=RT\,\frac{\mathrm d\rho}{\rho}
$$

两边除以 $c_vT$，用 $R/c_v=\gamma-1$：

$$
\frac{\mathrm dT}{T}=(\gamma-1)\frac{\mathrm d\rho}{\rho}\quad\Rightarrow\quad \frac{T}{\rho^{\gamma-1}}=C
$$

再由 $T=\dfrac{p}{\rho R}$ 换掉 $T$，就得到 **$p/\rho^\gamma=C$**。

用熵来说是同一件事。热力学第一、第二定律给出

$$
s=c_v\ln\frac{p}{\rho^\gamma}+C
$$

熵不变，$p/\rho^\gamma$ 就不变。再配合 $p=\rho RT$，三个量两两之间的关系是

$$
\frac{p_2}{p_1}=\left(\frac{\rho_2}{\rho_1}\right)^{\gamma}=\left(\frac{T_2}{T_1}\right)^{\gamma/(\gamma-1)}
$$

!!! note "为什么是 γ 次方：和等温比一比"
    等温压缩时 $p/\rho$ 不变，密度变成 2 倍，压强也是 2 倍。等熵压缩时热量散不出去，气体边压边热，压强涨得更多：空气是 $2^{1.4}=2.64$ 倍，温度升到 $2^{0.4}=1.32$ 倍。$\gamma$ 次方多出来的那部分，就是升温带来的。

??? note "推导：熵的表达式"
    $T\,\mathrm ds=\mathrm de+p\,\mathrm d(1/\rho)$，其中 $\mathrm de=c_v\,\mathrm dT$。两边除以 $T$，用 $p/T=\rho R$：

    $$
    \mathrm ds=c_v\frac{\mathrm dT}{T}-R\frac{\mathrm d\rho}{\rho}
    $$

    把 $\dfrac{\mathrm dT}{T}=\dfrac{\mathrm dp}{p}-\dfrac{\mathrm d\rho}{\rho}$ 和 $R=c_v(\gamma-1)$ 代入：

    $$
    \mathrm ds=c_v\left(\frac{\mathrm dp}{p}-\gamma\frac{\mathrm d\rho}{\rho}\right)
    $$

    积分即得。

### 7.3 声速与马赫数 { #sound }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

!!! definition "声速"
    **微弱扰动**在流体中传播的速度。流体越难压缩，声速越大；完全不可压时，声速是无穷大。

**推导**（证明题写法）。直管里充满静止气体，活塞轻轻一推，产生一道以速度 $c$ 向右传播的微弱压缩波。波过之后，气体有了微小速度 $\mathrm du$，压强、密度变成 $p+\mathrm dp$、$\rho+\mathrm d\rho$。

1. **换坐标系。** 站在波面上看，流动是定常的：气体以 $c$ 流进来，以 $c-\mathrm du$ 流出去。
2. **连续方程**：$\rho cA=(\rho+\mathrm d\rho)(c-\mathrm du)A$，略去二阶小量得

    $$
    \mathrm du=\frac{c}{\rho}\,\mathrm d\rho
    $$

3. **动量方程**：$pA-(p+\mathrm dp)A=\rho cA\,[(c-\mathrm du)-c]$，得

    $$
    \mathrm dp=\rho c\,\mathrm du
    $$

4. 两式消去 $\mathrm du$：

    $$
    c=\sqrt{\frac{\mathrm dp}{\mathrm d\rho}}
    $$

5. **过程是等熵的。** 扰动微弱，可看作可逆；波过得极快，来不及换热，可看作绝热。由 $p=C\rho^\gamma$ 得 $\dfrac{\mathrm dp}{\mathrm d\rho}=\gamma\dfrac p\rho$，于是

    $$
    \boxed{c=\sqrt{\gamma\frac p\rho}=\sqrt{\gamma RT}}
    $$

!!! note "牛顿错在哪"
    牛顿当年按**等温**过程算，得到 $c=\sqrt{RT}$，比实测小，差了 $\sqrt{1.4}\approx1.2$ 倍。空气导热差，声波又过得快，热量来不及散，应该按绝热算。

算数时 $T$ 必须用**开尔文**。空气 $c\approx20.05\sqrt T$，比如 $T=283\ \mathrm K$ 时 $c=337\ \mathrm{m/s}$。声速只由当地温度决定，所以叫“当地声速”。

**马赫数** $\mathrm{Ma}=u/c$，气流速度和当地声速之比。$\mathrm{Ma}<1$ 亚声速，$\mathrm{Ma}>1$ 超声速。

**扰动怎么传播**，决定了亚声速和超声速的根本区别：

- **亚声速**：声波跑得比气流快，扰动能逆流传到上游。前面的气流“提前知道”后面有东西。
- **超声速**：扰动传不到上游，只能留在一个锥形区域里，叫**马赫锥**。锥外是**寂静区**，听不到声音。半顶角叫马赫角：

$$
\sin\theta=\frac{1}{\mathrm{Ma}}
$$

**为什么是 $\sin\theta=1/\mathrm{Ma}$**：飞机在 $t$ 秒前发出的声音，已经扩成半径 $ct$ 的球；飞机自己往前飞了 $ut$，跑到了球外面。从飞机向这个球作切线，切线就是马赫锥的边。直角三角形的斜边是 $ut$，对边是 $ct$，所以 $\sin\theta=\dfrac{ct}{ut}=\dfrac{1}{\mathrm{Ma}}$。

??? question "小例子：头顶飞过的超声速飞机"
    飞机在 3000 m 高空以 $\mathrm{Ma}=2$ 水平飞行。它飞过头顶后，再飞多远地面才听到声音？（声速按常数算）

    马赫角 $\sin\theta=\dfrac12$，$\theta=30^\circ$。马赫锥的边扫到地面时才听得到，此时

    $$
    L=\frac{H}{\tan\theta}=\frac{3000}{\tan30^\circ}=5196\ \mathrm m
    $$

    所以先看见飞机过去，过一会儿才听到声音。

### 7.4 三个参考状态 { #isentropic }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

直接比较两个截面很麻烦，不如都和同一个“标准状态”比。

**① 滞止状态**（下标 0）：想象气流等熵地减速到 $u=0$。从大容器里流出的气体，容器内的参数就是滞止参数。

**推导**：由能量方程 $c_pT+\dfrac{u^2}{2}=c_pT_0$，两边除以 $c_pT$：

$$
\frac{T_0}{T}=1+\frac{u^2}{2c_pT}
$$

代入 $c_p=\dfrac{\gamma R}{\gamma-1}$ 和 $c^2=\gamma RT$，得

$$
\boxed{\frac{T_0}{T}=1+\frac{\gamma-1}{2}\mathrm{Ma}^2}
$$

再用等熵关系换成压强和密度：

$$
\frac{p_0}{p}=\left(1+\frac{\gamma-1}{2}\mathrm{Ma}^2\right)^{\frac{\gamma}{\gamma-1}},\qquad
\frac{\rho_0}{\rho}=\left(1+\frac{\gamma-1}{2}\mathrm{Ma}^2\right)^{\frac{1}{\gamma-1}}
$$

??? note "实际做题常常反着用：由压强比求马赫数"
    把压强公式倒过来：

    $$
    \mathrm{Ma}=\sqrt{\frac{2}{\gamma-1}\left[\left(\frac{p_0}{p}\right)^{\frac{\gamma-1}{\gamma}}-1\right]}
    $$

    空气的指数 $\dfrac{\gamma}{\gamma-1}=3.5$，倒数是 $0.2857$。例如 $p_0/p=1.5$，$1.5^{0.2857}=1.1228$，$\mathrm{Ma}=\sqrt{5\times0.1228}=0.784$。计算器先按 $1.5$，再按 $x^y$，再按 $0.2857$。

**② 临界状态**（下标 $*$）：气流速度恰好等于当地声速。令 $\mathrm{Ma}=1$ 代入上面三式：

$$
\begin{gathered}
\frac{T_*}{T_0}=\frac{2}{\gamma+1}, \\[8pt]
\frac{p_*}{p_0}=\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma}{\gamma-1}}, \\[8pt]
\frac{\rho_*}{\rho_0}=\left(\frac{2}{\gamma+1}\right)^{\frac{1}{\gamma-1}}
\end{gathered}
$$

空气（$\gamma=1.4$）依次是 **0.833、0.528、0.634**。

**③ 最大速度状态**：温度降到绝对零度、热能全部变成动能。实际达不到，老师说不考。

??? note "速度系数 λ：第十章要用"
    马赫数的分母（当地声速）自己也在变。改用临界声速 $c_*$ 做分母，它在绝热流动里是常数，这就是**速度系数** $\lambda=u/c_*$：

    $$
    \lambda^2=\frac{(\gamma+1)\mathrm{Ma}^2}{2+(\gamma-1)\mathrm{Ma}^2}
    $$

    **推导**：能量方程在当地截面和临界截面各写一次，

    $$
    \frac{c^2}{\gamma-1}+\frac{u^2}{2}=\frac{c_*^2}{\gamma-1}+\frac{c_*^2}{2}=\frac{\gamma+1}{2(\gamma-1)}c_*^2
    $$

    两边除以 $u^2$，左边只剩 $\mathrm{Ma}$，右边只剩 $\lambda$，整理即得。

    $\mathrm{Ma}<1,=1,>1$ 时，$\lambda$ 也分别 $<1,=1,>1$。但 $\mathrm{Ma}\to\infty$ 时 $\lambda$ 有上限 $\sqrt{(\gamma+1)/(\gamma-1)}$，空气约 2.45。

??? note "空气等熵流动小表（核对计算用）"
    | $\mathrm{Ma}$ | $T/T_0$ | $p/p_0$ | $\rho/\rho_0$ | $A/A_*$ |
    |---|---|---|---|---|
    | 0.2 | 0.992 | 0.973 | 0.980 | 2.964 |
    | 0.4 | 0.969 | 0.896 | 0.924 | 1.590 |
    | 0.6 | 0.933 | 0.784 | 0.840 | 1.188 |
    | 0.8 | 0.887 | 0.656 | 0.740 | 1.038 |
    | **1.0** | **0.833** | **0.528** | **0.634** | **1.000** |
    | 1.5 | 0.690 | 0.272 | 0.395 | 1.176 |
    | 2.0 | 0.556 | 0.128 | 0.230 | 1.688 |
    | 2.5 | 0.444 | 0.0585 | 0.132 | 2.637 |
    | 3.0 | 0.357 | 0.0272 | 0.0762 | 4.235 |

    看最后一列：同一个 $A/A_*$，在 $\mathrm{Ma}<1$ 和 $\mathrm{Ma}>1$ 各出现一次。[拉瓦尔喷管](#nozzle-off)有两个等熵解，原因就在这里。

??? question "例题 7-1　飞机表面的滞止温度"
    飞机在 $T=223\ \mathrm K$ 的高空以 $\mathrm{Ma}=0.8$ 飞行。求飞行速度、机头滞止点的温度，以及滞止压强与环境压强之比。

    **思路**：站在飞机上看，空气以 $\mathrm{Ma}=0.8$ 迎面流来，在机头停住，正是滞止状态。

    $$
    \begin{gathered}
    c=\sqrt{1.4\times287\times223}=299.3\ \mathrm{m/s}, \\[8pt]
    u=0.8c=239.5\ \mathrm{m/s}
    \end{gathered}
    $$

    $$
    \begin{gathered}
    T_0=223\,(1+0.2\times0.8^2)=251.5\ \mathrm K, \\[8pt]
    \frac{p_0}{p}=1.128^{3.5}=1.524
    \end{gathered}
    $$

### 7.5 截面积怎么影响速度 { #area }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

**推导**：

1. 运动方程 $u\,\mathrm du=-\dfrac{\mathrm dp}{\rho}$。等熵时 $\mathrm dp=c^2\mathrm d\rho$（就是[声速](#sound)推导里的 $c^2=\mathrm dp/\mathrm d\rho$），代入得 $\dfrac{\mathrm d\rho}{\rho}=-\mathrm{Ma}^2\dfrac{\mathrm du}{u}$。
2. 代入连续方程 $\dfrac{\mathrm d\rho}{\rho}+\dfrac{\mathrm du}{u}+\dfrac{\mathrm dA}{A}=0$：

$$
\boxed{\frac{\mathrm dA}{A}=(\mathrm{Ma}^2-1)\frac{\mathrm du}{u}}
$$

| | 要加速（$\mathrm du>0$，$p$ 降） | 要减速（$\mathrm du<0$，$p$ 升） |
|---|---|---|
| 亚声速 $\mathrm{Ma}<1$ | 截面**收缩** | 截面扩张 |
| 超声速 $\mathrm{Ma}>1$ | 截面**扩张** | 截面收缩 |

!!! key-point "为什么超声速加速反而要变粗"
    看第 1 步的式子。速度增加 1%，密度就下降 $\mathrm{Ma}^2\%$。亚声速时密度降得比速度升得慢，单位面积能通过的流量变大，管子要变细。超声速时**密度降得更快**，单位面积能通过的流量反而变小，只能把管子变粗，才能让同样的质量流过去。

由此得到两个结论：

- $\mathrm{Ma}=1$ 处必有 $\mathrm dA=0$，**声速只能出现在最小截面（喉部）**。反过来不一定，喉部不一定达到声速。
- 只收缩的管子，出口最多到声速。要得到超声速，必须**先收缩后扩张**，这就是**拉瓦尔喷管**。

### 7.6 收缩喷管 { #nozzle }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

**背压 $p_b$** 是喷管外面环境的压强，**出口压强 $p_e$** 是气流在出口截面上的压强。两个量不一定相等，题目就考这一点。

把背压从 $p_0$ 慢慢降下来：

- $p_b>p_*=0.528p_0$：出口亚声速，气流能感受到外面的压强，$p_e=p_b$。背压越低，流量越大。
- $p_b=p_*$：出口刚好声速，流量达到最大。
- $p_b<p_*$：出口仍是声速，$p_e=p_*$ **不再下降**，流量也**不再增加**，这叫**壅塞**。气流出了喷管才继续膨胀到 $p_b$。

!!! key-point "为什么会壅塞"
    背压降低这个“消息”以声速往上游传。出口已经是声速，消息逆流传不进去，喷管里面不知道外面又降了压，所以流量不变。

**解题三步**

1. 算 $p_b/p_0$，和 **0.528** 比。
2. 大于 0.528：令 $p_e=p_b$，由 $p_0/p_e$ 求 $\mathrm{Ma}_e$。小于等于 0.528：令 $\mathrm{Ma}_e=1$，$p_e=0.528p_0$。
3. 依次求 $T_e\to c_e\to u_e\to\rho_e$，流量 $Q_m=\rho_eu_eA_e$。

判断时用压强而不用温度，是因为压强好测。

也可以直接写出流量公式：

$$
Q_m=\rho_0A_e\left(\frac{p_e}{p_0}\right)^{1/\gamma}\sqrt{2c_pT_0\left[1-\left(\frac{p_e}{p_0}\right)^{\frac{\gamma-1}{\gamma}}\right]}
$$

令 $\mathrm dQ_m/\mathrm dp_e=0$，得到流量最大时恰好 $p_e=p_*$。

??? note "推导：流量公式、最大流量和 0.0404 的来历"
    **① 出口速度**：能量方程 $c_pT_e+\dfrac{u_e^2}{2}=c_pT_0$，得 $u_e=\sqrt{2c_pT_0(1-T_e/T_0)}$。

    **② 换成压强**：等熵关系 $\dfrac{T_e}{T_0}=\left(\dfrac{p_e}{p_0}\right)^{\frac{\gamma-1}{\gamma}}$，$\rho_e=\rho_0\left(\dfrac{p_e}{p_0}\right)^{1/\gamma}$。代入 $Q_m=\rho_eu_eA_e$ 就是上式。

    **③ 求最大值**：记 $x=p_e/p_0$，$Q_m^2$ 正比于 $x^{2/\gamma}-x^{(\gamma+1)/\gamma}$。求导令其为零：

    $$
    \frac2\gamma x^{\frac2\gamma-1}=\frac{\gamma+1}{\gamma}x^{\frac1\gamma}\ \Rightarrow\ x^{\frac{\gamma-1}{\gamma}}=\frac{2}{\gamma+1}
    $$

    这正是临界压比 $p_*/p_0$。

    **④ 0.0404**：喉部声速时 $Q_m=\rho_*c_*A_*$，代入临界参数：

    $$
    Q_m=\sqrt{\frac{\gamma}{R}}\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma+1}{2(\gamma-1)}}\frac{p_0A_*}{\sqrt{T_0}}
    $$

    空气代入 $\gamma=1.4,\ R=287$，系数是 $0.0698\times0.5787=0.0404$。它有单位，只能配 SI 单位用。

**两类题**（12 月 29 日说必考）：

| 类型 | 已知 | 求 | 顺序 |
|---|---|---|---|
| 设计 | $p_0,\ T_0$，要求的 $Q_m$ 和 $p_e$（或 $\mathrm{Ma}_e$） | 用哪种喷管，喉部和出口面积 | 比较 $p_b/p_0$ 与 0.528 → 定喷管 → 求各截面 $T,\ \rho,\ u$ → $A=\dfrac{Q_m}{\rho u}$ |
| 校核 | 喷管尺寸，$p_0,\ T_0,\ p_b$ | 流速、流量 | 比较 $p_b/p_0$ 与 0.528 → 定出口压强 → 求 $T,\ \rho,\ u$ → $Q_m=\rho uA$ |

选喷管只看压比：$p_b/p_0\ge0.528$ 用收缩喷管；小于 0.528 又想充分膨胀到背压，就要用拉瓦尔喷管。例题：[设计](#o2-72)、[校核](#o2-71)。

??? question "例题 7-2　收缩喷管，两种背压"
    空气由大容器经收缩喷管流出，$p_0=300\ \mathrm{kPa}$，$T_0=320\ \mathrm K$，出口面积 $A_e=10\ \mathrm{cm^2}$。求背压为 (1) $200\ \mathrm{kPa}$；(2) $100\ \mathrm{kPa}$ 时的出口速度和质量流量。

    先算临界压强：$p_*=0.528\times300=158.5\ \mathrm{kPa}$。

    **(1)** $200>158.5$，出口亚声速，$p_e=200\ \mathrm{kPa}$。

    $$
    1+0.2\mathrm{Ma}_e^2=\left(\frac{300}{200}\right)^{1/3.5}=1.1228\ \Rightarrow\ \mathrm{Ma}_e=0.784
    $$

    $$
    \begin{gathered}
    T_e=\frac{320}{1.1228}=285.0\ \mathrm K, \\[8pt]
    u_e=0.784\sqrt{1.4\times287\times285.0}=265.2\ \mathrm{m/s}
    \end{gathered}
    $$

    $$
    \begin{gathered}
    \rho_e=\frac{200\times10^3}{287\times285.0}=2.445\ \mathrm{kg/m^3}, \\[8pt]
    Q_m=2.445\times265.2\times10^{-3}=0.648\ \mathrm{kg/s}
    \end{gathered}
    $$

    **(2)** $100<158.5$，壅塞，$\mathrm{Ma}_e=1$，$p_e=158.5\ \mathrm{kPa}$（不是 100）。

    $$
    \begin{gathered}
    T_e=0.8333\times320=266.7\ \mathrm K, \\[8pt]
    u_e=c_e=327.3\ \mathrm{m/s}, \\[8pt]
    \rho_e=2.071\ \mathrm{kg/m^3}
    \end{gathered}
    $$

    $$
    Q_m=2.071\times327.3\times10^{-3}=0.678\ \mathrm{kg/s}
    $$

    背压再往下降，流量都是 0.678 kg/s。

### 7.7 拉瓦尔喷管与变工况 { #nozzle-off }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：理解概念、会计算</span></div>

动画只拧一个旋钮：把背压从 700 kPa 一路降下去，看**壅塞、管内正激波、激波到出口、斜激波、设计工况、膨胀波**依次出现。数值和后面的例题一致。英文配音，配中英字幕，约 3 分 30 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/laval-video-poster.jpg?v=20261224a" style="width:100%;border-radius:8px">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/laval-4k.mp4?v=20261224a" type="video/mp4; codecs=av01.0.13M.10">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/laval-1080.mp4?v=20261224a" type="video/mp4">
  <source src="videos/laval.mp4?v=20261224a" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/laval.mp4">下载后观看</a>。
</video>

喷管形状固定，$p_0,T_0$ 不变，只把背压一点点往下降。下图是压强沿喷管的变化，建议自己能画出来。

<figure markdown="span">
![拉瓦尔喷管变工况](imgs/07-laval.svg){ width="90%" }
<figcaption>背压逐渐降低时，压强沿拉瓦尔喷管的分布</figcaption>
</figure>

| 工况（背压由高到低） | 喷管里发生了什么 | 出口 | 流量 |
|---|---|---|---|
| ① 背压只比 $p_0$ 低一点 | 先加速后减速，全程亚声速，和文丘里管一样 | 亚声速，$p_e=p_b$ | 随背压降低而增大 |
| ② 背压降到第一个临界值 | 喉部刚到声速，扩张段又减速回亚声速 | 亚声速，$p_e=p_b$ | **达到最大，此后不变** |
| ③ 背压再降 | 喉部后先超声速，然后撞上一道**正激波**，突变为亚声速。背压越低，激波越靠近出口 | 亚声速，$p_e=p_b$ | 最大 |
| 激波移到出口截面 | 扩张段全是超声速，激波正好贴在出口 | 波前超声速 | 最大 |
| 背压介于上一行与设计值之间 | 喷管内不变，出口外产生斜激波（过膨胀） | 超声速，$p_e<p_b$ | 最大 |
| ④ 设计工况 | 全程等熵，出口压强正好等于背压 | 超声速，$p_e=p_b$ | 最大 |
| 背压低于设计值 | 喷管内不变，出口外继续膨胀，产生膨胀波（欠膨胀） | 超声速，$p_e>p_b$ | 最大 |

**激波为什么会自己找位置**：激波后面是亚声速，出口压强必须等于背压。激波越靠下游，波前马赫数越大，激波越强，总压损失越多，出口压强就越低。所以每一个背压，都恰好对应一个激波位置；背压降低，激波就往出口移。

!!! tip "问答写法：背压逐渐降低时，拉瓦尔喷管的流动怎么变化"
    按四句话写：① 起初全程亚声速，流量随背压降低而增大；② 喉部达到声速后流量最大，发生壅塞；③ 背压继续降低，扩张段先超声速，随后出现正激波，激波随背压降低向出口移动；④ 激波移出出口后，喷管内全程等熵超声速，背压只影响出口外的波系。再配一张压强分布图。

**算题时先分清一件事**：给定 $A_e/A_t$，喉部为声速时，等熵解有**两个**，一个亚声速（工况②），一个超声速（工况④）。背压在两者之间，就不存在全程等熵的解，必然有激波。

??? question "例题 7-3　拉瓦尔喷管的几个分界背压"
    空气 $p_0=700\ \mathrm{kPa}$，$T_0=300\ \mathrm K$，喉部面积 $A_t=5\ \mathrm{cm^2}$，$A_e/A_t=2$。求最大流量，以及全程等熵时出口的两个解。（查等熵表：$A/A_*=2$ 对应 $\mathrm{Ma}=0.306$ 和 $2.197$。）

    **最大流量**（喉部声速）：

    $$
    \begin{aligned}
    Q_m&=0.0404\,\frac{p_0A_*}{\sqrt{T_0}} \\[8pt]
    &=0.0404\times\frac{700\times10^3\times5\times10^{-4}}{\sqrt{300}} \\[8pt]
    &=0.817\ \mathrm{kg/s}
    \end{aligned}
    $$

    **两个等熵解**：

    | | $\mathrm{Ma}_e$ | $p_e$ | $T_e$ | $u_e$ |
    |---|---|---|---|---|
    | 亚声速解（工况②） | 0.306 | 656.0 kPa | 294.5 K | 105.2 m/s |
    | 超声速解（工况④，设计） | 2.197 | 65.8 kPa | 152.6 K | 544.1 m/s |

    **激波贴在出口时的背压**：波前 $\mathrm{Ma}_1=2.197$，$p_1=65.8\ \mathrm{kPa}$，用[正激波公式](#shock-relations)

    $$
    \frac{p_2}{p_1}=\frac{2.8\times2.197^2-0.4}{2.4}=5.465\ \Rightarrow\ p_2=359\ \mathrm{kPa}
    $$

    **结论**：$p_b>656$ 全程亚声速；$359<p_b<656$ 扩张段内有正激波；$65.8<p_b<359$ 出口外有斜激波；$p_b=65.8$ 设计工况；更低则出口外膨胀。背压只要不高于 656 kPa，流量都是 0.817 kg/s。

??? question "例题 7-4　扩张段内有正激波（综合题）"
    接例题 7-3 的喷管：$p_0=700\ \mathrm{kPa}$，$T_0=300\ \mathrm K$，$A_t=5\ \mathrm{cm^2}$，$A_e=10\ \mathrm{cm^2}$。正激波停在扩张段中面积为 $7.5\ \mathrm{cm^2}$ 的截面。求激波前后参数、出口压强和流量。（查等熵表：$A/A_*=1.5$ 的超声速解 $\mathrm{Ma}=1.854$。）

    这题要用[第十章](#shock-relations)的公式，第一次学可以学完再回来做。

    **思路：分三段。** 喉部到波前等熵；穿过激波用激波公式；波后到出口再等熵，但滞止压强换成新的 $p_{02}$。

    **① 波前**：喉部声速，$A_*=A_t=5$，$A/A_*=1.5$，$\mathrm{Ma}_1=1.854$。

    $$
    \begin{gathered}
    1+0.2\,\mathrm{Ma}_1^2=1.6875, \\[8pt]
    p_1=\frac{700}{1.6875^{3.5}}=112.1\ \mathrm{kPa}, \\[8pt]
    T_1=\frac{300}{1.6875}=177.8\ \mathrm K
    \end{gathered}
    $$

    **② 过激波**：

    $$
    \mathrm{Ma}_2=\sqrt{\frac{2+0.4\times1.854^2}{2.8\times1.854^2-0.4}}=0.605
    $$

    $$
    \frac{p_2}{p_1}=\frac{2.8\times1.854^2-0.4}{2.4}=3.844,\qquad p_2=431.0\ \mathrm{kPa}
    $$

    新的滞止压强，在波后这一侧用等熵关系：

    $$
    p_{02}=431.0\,(1+0.2\times0.605^2)^{3.5}=551.9\ \mathrm{kPa}
    $$

    总压损失 21%，$T_0$ 仍是 300 K。

    **③ 波后到出口**：流量不变、$T_0$ 不变，由 $Q_m=0.0404\,p_0A_*/\sqrt{T_0}$ 知 $p_0A_*$ 不变，所以临界面积变大：

    $$
    A_{*2}=5\times\frac{700}{551.9}=6.34\ \mathrm{cm^2},\qquad \frac{A_e}{A_{*2}}=\frac{10}{6.34}=1.577
    $$

    查亚声速解 $\mathrm{Ma}_e=0.404$，

    $$
    p_e=\frac{551.9}{(1+0.2\times0.404^2)^{3.5}}=493.1\ \mathrm{kPa}
    $$

    出口亚声速，所以背压就是 493 kPa，落在例题 7-3 算出的 359–656 kPa 之间，合理。

    **④ 流量**：喉部仍是声速，$Q_m=0.817\ \mathrm{kg/s}$，和没有激波时一样。用出口核对：$T_e=290.5\ \mathrm K$，$u_e=138.1\ \mathrm{m/s}$，$\rho_e=5.914\ \mathrm{kg/m^3}$，$\rho_eu_eA_e=0.817$，吻合。

### 第七章速记与检验 { #ch7-check }

- 声速是**微弱扰动**的传播速度，$c=\sqrt{\gamma RT}$，过程按**等熵**处理；牛顿错在按**等温**处理。
- 临界参数比（空气）：温度 0.833，压强 0.528，密度 0.634。
- 绝热流动 $T_0$ 不变，不要求可逆；**等熵**流动 $p_0$ 才不变。
- 亚声速加速要收缩，超声速加速要扩张；声速只能出现在**最小截面**。
- 收缩喷管出口最大马赫数是 **1**；$p_b<p_*$ 时出口压强等于 **$p_*$**，流量不再增加。

??? question "学完检验（先自己做，再展开答案）"
    1. 判断：有摩擦的绝热管流，总温会下降。
    2. 判断：拉瓦尔喷管的喉部一定是声速。
    3. 收缩喷管 $p_0=500\ \mathrm{kPa}$，背压 $300\ \mathrm{kPa}$，出口压强是多少？
    4. 用一句话解释：为什么背压低于临界压强后流量不再增加？

    **答案**：1. 错，绝热则总温不变，下降的是总压。2. 错，背压较高时全程亚声速。3. 临界压强 $0.528\times500=264\ \mathrm{kPa}<300$，出口亚声速，$p_e=300\ \mathrm{kPa}$。4. 出口已是声速，下游的压强变化逆流传不上去。

---

## 第八章 · 理想不可压缩流体势流和旋涡运动 { #ch8 }

!!! info "章节概览"
    本章没有黏性、密度不变，目标是**算出整个平面上每一点的速度和压强**。前半章（8.1–8.5）讲“旋”：什么叫有旋、怎么度量、什么时候不会产生。后半章（8.6–8.9）讲“势”：无旋流动能用一个函数表示，简单流动可以叠加出绕圆柱。

    **从哪出发**：质量守恒给出 $\nabla\cdot\boldsymbol V=0$，无旋给出势函数，两条就能把速度全部定下来；压强最后用伯努利方程（牛顿第二定律）补算。

    **学完要会**：由速度场判断有旋无旋；算环量；由 $\varphi$ 求 $\psi$；从源和汇推出偶极流；推出绕圆柱的速度、压强和升力。

### 8.1 流体微团的四种运动 { #motion }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：背熟、会用公式</span></div>

刚体只会平动和转动，流体微团还会变形。一小块流体的运动可以拆成**四种**：

| 运动 | 描述它的量 | 公式 | 形象理解 |
|---|---|---|---|
| 平动 | 速度 | $u,v,w$ | 整块搬走 |
| 线变形 | 线变形率 | $\varepsilon_x=\dfrac{\partial u}{\partial x}$，$\varepsilon_y=\dfrac{\partial v}{\partial y}$，$\varepsilon_z=\dfrac{\partial w}{\partial z}$ | 正方形拉成长方形 |
| 角变形（剪切） | 角变形率 | $\gamma_z=\dfrac12\left(\dfrac{\partial v}{\partial x}+\dfrac{\partial u}{\partial y}\right)$ | 正方形压成菱形 |
| 旋转 | 旋转角速度 | $\omega_z=\dfrac12\left(\dfrac{\partial v}{\partial x}-\dfrac{\partial u}{\partial y}\right)$ | 对角线转动 |

另外两个方向按 $x\to y\to z\to x$ 轮换：

$$
\begin{gathered}
\omega_x=\frac12\left(\frac{\partial w}{\partial y}-\frac{\partial v}{\partial z}\right), \\[8pt]
\omega_y=\frac12\left(\frac{\partial u}{\partial z}-\frac{\partial w}{\partial x}\right), \\[8pt]
\boldsymbol\omega=\frac12\nabla\times\boldsymbol V
\end{gathered}
$$

$\gamma_x,\gamma_y$ 只要把中间的减号换成加号。

??? note "这两个式子怎么来的：一个加，一个减"
    取微团上互相垂直的两条边 $AB$（沿 $x$）和 $AD$（沿 $y$）。经过 $\Delta t$：

    - $B$ 点比 $A$ 点多出的竖直速度是 $\dfrac{\partial v}{\partial x}\Delta x$，所以 $AB$ **逆时针**转过 $\Delta\beta=\dfrac{\partial v}{\partial x}\Delta t$。
    - $D$ 点比 $A$ 点多出的水平速度是 $\dfrac{\partial u}{\partial y}\Delta y$，所以 $AD$ **顺时针**转过 $\Delta\alpha=\dfrac{\partial u}{\partial y}\Delta t$。

    两条边互相靠拢的平均角度 $\dfrac{\Delta\alpha+\Delta\beta}{2}$ 就是角变形；朝同一方向（逆时针）转的平均角度 $\dfrac{\Delta\beta-\Delta\alpha}{2}$ 就是旋转。除以 $\Delta t$ 即得。

**速度分解公式**：微团上 $A$ 点附近的 $G$ 点，速度是四部分之和

$$
u_G=\underbrace{u}_{\text{平动}}+\underbrace{\varepsilon_x\Delta x}_{\text{线变形}}+\underbrace{(\gamma_y\Delta z+\gamma_z\Delta y)}_{\text{角变形}}+\underbrace{(\omega_y\Delta z-\omega_z\Delta y)}_{\text{旋转}}
$$

$$
v_G=v+\varepsilon_y\Delta y+(\gamma_z\Delta x+\gamma_x\Delta z)+(\omega_z\Delta x-\omega_x\Delta z)
$$

$$
w_G=w+\varepsilon_z\Delta z+(\gamma_x\Delta y+\gamma_y\Delta x)+(\omega_x\Delta y-\omega_y\Delta x)
$$

分解有两个用处：把流动分成**有旋**和**无旋**；把**变形率**和黏性应力联系起来（第九章要用）。

!!! key-point "体积变形率与不可压缩"
    单位时间内微团体积的相对变化率是

    $$
    \varepsilon=\varepsilon_x+\varepsilon_y+\varepsilon_z=\nabla\cdot\boldsymbol V
    $$

    因为经过 $\Delta t$，三条边分别变成原来的 $1+\varepsilon_x\Delta t$、$1+\varepsilon_y\Delta t$、$1+\varepsilon_z\Delta t$ 倍，乘起来扔掉[二阶小量](#ch0-small)，体积变成 $1+(\varepsilon_x+\varepsilon_y+\varepsilon_z)\Delta t$ 倍。

    不可压缩流体的体积不会变，**要满足质量守恒，任意微团的体积变形率必须为零**，即 $\nabla\cdot\boldsymbol V=0$。注意单个方向的 $\varepsilon_x$ 可以不为零，一边拉长，另一边就缩短。

### 8.2 有旋还是无旋 { #rotational }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

动画把一个小十字放进流动里，看它**自己转不转**。绕圈的流动可以无旋，走直线的流动可以有旋；再用环量和斯托克斯定理解释自由涡为什么只有中心一点有旋。英文配音，配中英字幕，约 3 分钟。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/rotation-video-poster.jpg?v=20261224a" style="width:100%;border-radius:8px">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/rotation-4k.mp4?v=20261224a" type="video/mp4; codecs=av01.0.13M.10">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/rotation-1080.mp4?v=20261224a" type="video/mp4">
  <source src="videos/rotation.mp4?v=20261224a" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/rotation.mp4">下载后观看</a>。
</video>

!!! definition "判据"
    流场中处处 $\boldsymbol\omega=0$，叫**无旋流动**，也叫有势流动；否则叫**有旋流动**。平面流动只要看

    $$
    \boxed{\frac{\partial v}{\partial x}=\frac{\partial u}{\partial y}\ \Longleftrightarrow\ \text{无旋}}
    $$

    用极坐标给出速度时：

    $$
    \omega_z=\frac12\left(\frac{\partial v_\theta}{\partial r}+\frac{v_\theta}{r}-\frac1r\frac{\partial v_r}{\partial\theta}\right)
    $$

!!! warning "看微团自己转不转，不看轨迹弯不弯"
    坐摩天轮，座舱沿圆周走，可人始终头朝上，座舱自己没有转。流体也一样：**走圆周可以无旋，走直线可以有旋。** 下面两道是课上的例题。

??? question "例题 8-1　走直线，却有旋"
    $u=ky$，$v=0$（比如两平板间的剪切流动）。

    $$
    \omega_z=\frac12\left(\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y}\right)=-\frac k2\ne0
    $$

    **有旋**，$k>0$ 时微团顺时针转。轨迹是直线，但上层比下层快，微团被搓得转起来。

??? question "例题 8-2　走圆周，却无旋"
    $u=-\dfrac{y}{x^2+y^2}$，$v=\dfrac{x}{x^2+y^2}$。

    $$
    \frac{\partial v}{\partial x}=\frac{y^2-x^2}{(x^2+y^2)^2},\qquad \frac{\partial u}{\partial y}=\frac{y^2-x^2}{(x^2+y^2)^2}
    $$

    两者相等，除原点外处处**无旋**。换成极坐标是 $v_r=0$，$v_\theta=1/r$，正是[点涡](#basic-flows)。

### 8.3 速度环量、旋涡强度、斯托克斯定理 { #circulation }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

沿一圈累加、沿一个面累加是什么意思，忘了先看 [0.11](#ch0-integral)。

$\boldsymbol\omega$ 是一个点上的性质。要说清**一片区域**转得多厉害，有两种办法：绕着边界走一圈，或者把里面加起来。

- **速度环量**（走一圈）：$\Gamma=\displaystyle\oint_L\boldsymbol V\cdot\mathrm d\boldsymbol s$，展开是 $\displaystyle\oint_L u\,\mathrm dx+v\,\mathrm dy+w\,\mathrm dz$。规定**逆时针为正**，即前进时区域总在左手边。
- **涡量** $\boldsymbol\Omega=\nabla\times\boldsymbol V=2\boldsymbol\omega$；**旋涡强度**（加起来）：$I=\displaystyle\iint_A\boldsymbol\Omega\cdot\boldsymbol n\,\mathrm dA$，也叫涡通量。

!!! key-point "斯托克斯定理"
    沿封闭曲线的速度环量，等于穿过它所围面积的旋涡强度：

    $$
    \Gamma=\oint_L\boldsymbol V\cdot\mathrm d\boldsymbol s=\iint_A(\nabla\times\boldsymbol V)\cdot\boldsymbol n\,\mathrm dA=I
    $$

    有什么用：面积分和线积分可以互换，哪个好算算哪个；速度比涡量好测，测一圈速度就知道里面的涡有多强；无旋区域内任意封闭曲线的环量为零。前提是区域内速度连续，**含有奇点（比如点涡中心）时不能直接用**。

??? question "例题 8-3　求环量"
    $u=-6y$，$v=8x$，求绕圆周 $x^2+y^2=1$ 的环量。

    **用斯托克斯定理**：涡量 $\Omega_z=\dfrac{\partial v}{\partial x}-\dfrac{\partial u}{\partial y}=8+6=14$，是常数，所以

    $$
    \Gamma=14\times\pi\times1^2=14\pi
    $$

    **直接积分验证**：$x=\cos\theta$，$y=\sin\theta$，

    $$
    \Gamma=\int_0^{2\pi}(6\sin^2\theta+8\cos^2\theta)\,\mathrm d\theta=6\pi+8\pi=14\pi
    $$

??? question "例题 8-4　龙卷风模型"
    龙卷风的核心像刚体一样转，角速度 $\omega=2.5\ \mathrm{rad/s}$，核外是无旋流动，最大风速 $50\ \mathrm{m/s}$。求核心半径、旋涡强度和速度分布。

    **思路**：核内 $v_\theta=\omega r$，越往外越快；核外越往外越慢。所以最大风速在核心边缘。

    $$
    R=\frac{v_{\max}}{\omega}=\frac{50}{2.5}=20\ \mathrm m
    $$

    旋涡强度等于沿核心边缘的环量：

    $$
    I=\Gamma=2\pi Rv_{\max}=2\pi\times20\times50=2000\pi\ \mathrm{m^2/s}
    $$

    核外任意圆周包住的涡都一样多，$2\pi rv_\theta=2000\pi$，所以

    $$
    v_\theta=\begin{cases}2.5\,r, & r<20\ \mathrm m\ \text{（有旋）}\\[2pt] 1000/r, & r\ge20\ \mathrm m\ \text{（无旋）}\end{cases}
    $$

??? note "斯托克斯定理为什么成立：小方格相加"
    取边长 $\mathrm dx,\mathrm dy$ 的小方格，逆时针走一圈：

    - 下边向右走，贡献 $u\,\mathrm dx$；上边向左走，贡献 $-\left(u+\dfrac{\partial u}{\partial y}\mathrm dy\right)\mathrm dx$。
    - 右边向上走，贡献 $\left(v+\dfrac{\partial v}{\partial x}\mathrm dx\right)\mathrm dy$；左边向下走，贡献 $-v\,\mathrm dy$。

    加起来正好是

    $$
    \mathrm d\Gamma=\left(\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y}\right)\mathrm dx\,\mathrm dy
    $$

    再把一大片区域切成许多小方格。相邻两格的公共边走了两遍、方向相反，全部抵消，只剩最外圈。所以外圈的环量等于里面涡量之和。

??? note "极坐标的涡量公式：换成扇形小格再数一遍"
    取 $r$ 到 $r+\mathrm dr$、$\theta$ 到 $\theta+\mathrm d\theta$ 的扇形小格，逆时针走一圈。

    - 外弧和内弧的长度不一样，分别是 $(r+\mathrm dr)\,\mathrm d\theta$ 和 $r\,\mathrm d\theta$，两段合计 $\dfrac{\partial(rv_\theta)}{\partial r}\,\mathrm dr\,\mathrm d\theta$。
    - 两条径向边合计 $-\dfrac{\partial v_r}{\partial\theta}\,\mathrm dr\,\mathrm d\theta$。

    除以面积 $r\,\mathrm dr\,\mathrm d\theta$：

    $$
    \Omega_z=\frac1r\frac{\partial(rv_\theta)}{\partial r}-\frac1r\frac{\partial v_r}{\partial\theta}
    $$

    把第一项展开，再除以 2，就是[判据](#rotational)里的 $\omega_z$。点涡 $rv_\theta$ 是常数，第一项为零，所以无旋。

### 8.4 涡线、涡管与涡管强度守恒 { #vortex-tube }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

这一套概念和流线、流管一一对应，把速度换成涡量即可。

- **涡线**：线上每点的切线方向都和该点的 $\boldsymbol\omega$ 一致。方程是

$$
\frac{\mathrm dx}{\omega_x}=\frac{\mathrm dy}{\omega_y}=\frac{\mathrm dz}{\omega_z}
$$

- **涡管**：过一条封闭曲线的所有涡线围成的管子。

!!! key-point "涡管强度守恒定理（亥姆霍兹）"
    同一时刻，同一涡管任意截面上的旋涡强度都相等。

**证明**：

1. 在涡管上任取两个截面 $A_1,A_2$，和它们之间的侧壁 $A_0$ 围成封闭体积 $\tau$。
2. 涡量是速度的旋度，旋度的散度恒为零：$\nabla\cdot(\nabla\times\boldsymbol V)=0$。展开后每个混合偏导数都出现两次，一正一负，比如 $\dfrac{\partial^2w}{\partial x\partial y}$ 和 $-\dfrac{\partial^2w}{\partial y\partial x}$，全部消掉。
3. 由[高斯定理](#ch0-integral)，对封闭面（$\boldsymbol n$ 取外法线）

    $$
    \oint_{A}\boldsymbol\Omega\cdot\boldsymbol n\,\mathrm dA=\iiint_\tau\nabla\cdot\boldsymbol\Omega\,\mathrm d\tau=0
    $$

4. 侧壁由涡线组成，涡量与壁面相切，$\boldsymbol\Omega\cdot\boldsymbol n_0=0$，侧壁积分为零。
5. 只剩两个端面。把 $A_1$ 的法线改成与 $A_2$ 同向，差一个负号，于是

    $$
    \iint_{A_1}\boldsymbol\Omega\cdot\boldsymbol n\,\mathrm dA=\iint_{A_2}\boldsymbol\Omega\cdot\boldsymbol n\,\mathrm dA\qquad\blacksquare
    $$

**推论**：截面越小，角速度越大。截面不可能缩到零，否则角速度无穷大，所以涡管**不能在流体内部开始或终止**，只能首尾相接成环，或者伸到边界上。烟圈是环，龙卷风一头接地，都是这个道理。

### 8.5 开尔文定理：旋涡能不能凭空产生 { #kelvin }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟条件和推论</span></div>

!!! definition "正压性流体"
    密度**只是压强的函数**，$\rho=\rho(p)$。例如不可压流体 $\rho=C$，等熵气体 $p/\rho^\gamma=C$。大气和海水不是，它们的密度还和温度、湿度、盐分有关。

    正压流体可以定义压力函数 $P_F=\displaystyle\int\frac{\mathrm dp}{\rho}$，不可压时 $P_F=\dfrac p\rho$，等熵时 $P_F=\dfrac{\gamma}{\gamma-1}\dfrac p\rho$。

!!! key-point "开尔文定理（汤姆孙定理）"
    **① 理想流体（无黏）② 正压 ③ 质量力有势**，则沿任意由**固定流体质点**组成的封闭曲线，速度环量不随时间变化：

    $$
    \frac{\mathrm d\Gamma}{\mathrm dt}=0
    $$

**先想通为什么**：要让一小团流体转起来，得有**力矩**。

- 没有黏性，周围流体只能垂直地压它，没有切向的力去搓它。
- 密度只随压强变，压强的合力就正好通过这团流体的重心，推得动它，扭不动它。冷热不均时重心偏了，压强就能把它扭转，季风就是这样来的。
- 重力这类有势的力同样作用在重心上，也没有力矩。

三条路都堵死，本来不转的就一直不转，本来在转的也停不下来。

??? note "证明"
    曲线随流体质点一起动，求导时速度和线元都在变：

    $$
    \frac{\mathrm d\Gamma}{\mathrm dt}=\oint\frac{\mathrm d\boldsymbol V}{\mathrm dt}\cdot\mathrm d\boldsymbol s+\oint\boldsymbol V\cdot\mathrm d\boldsymbol V
    $$

    第二项的来历：线元两端的流体速度差是 $\mathrm d\boldsymbol V$，线元就以这个速度伸长、转向。而 $\boldsymbol V\cdot\mathrm d\boldsymbol V=\mathrm d(V^2/2)$，绕一圈积分为零。第一项代入欧拉方程 $\dfrac{\mathrm d\boldsymbol V}{\mathrm dt}=\boldsymbol f-\dfrac1\rho\nabla p$（用了条件①）。质量力有势，$\boldsymbol f=-\nabla\pi$，重力场中 $\pi=gz$（条件③）；正压，$\dfrac1\rho\nabla p=\nabla P_F$（条件②）。所以

    $$
    \frac{\mathrm d\Gamma}{\mathrm dt}=-\oint\mathrm d(\pi+P_F)=0
    $$

    单值函数绕一圈回到原处，变化为零。

**三个推论**：

1. 由固定流体质点组成的封闭曲线，所围面积上的旋涡强度不随时间变化。
2. 某一时刻无旋，则此前此后都无旋；有旋则一直有旋。
3. 某一时刻无旋，则任意截面上的旋涡强度始终为零。

所以均匀来流（无旋）绕过物体，只要不计黏性就一直无旋，**后半章的势流理论才有了依据**。

反过来，**旋涡产生的原因**就是破坏那三个条件：

| 破坏的条件 | 例子 |
|---|---|
| 有黏性 | 边界层、物体后面的尾涡 |
| 非正压 | 冷热不均引起的季风、信风；盐度不同引起的海流 |
| 质量力无势 | 地球自转的科里奥利力，影响气旋 |

??? question "辨析：环量既然守恒，静止的机翼起动后怎么会有环量？"
    定理没有错，错在忽略了两点。

    - 机翼表面有黏性，起动时后缘的边界层脱落，卷成一个旋涡留在后面，叫**起动涡**。这一步破坏了“无黏”的条件。
    - 取一条很大的封闭曲线，把机翼和起动涡都包进去，曲线经过的地方黏性可以忽略，总环量仍然是零。所以起动涡带走 $-\Gamma$，机翼就留下 $+\Gamma$，两者大小相等、方向相反。

### 8.6 速度势函数与流函数 { #phi-psi }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导、会计算</span></div>

动画讲两个函数各自凭什么存在：$\varphi$ 靠**无旋**，$\psi$ 靠**不可压、二维**；再看流网为什么处处垂直，最后走一遍已知 $u,v$ 求 $\psi$ 的考题。英文配音，配中英字幕，约 2 分 50 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/potential-video-poster.jpg?v=20261224a" style="width:100%;border-radius:8px">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/potential-4k.mp4?v=20261224a" type="video/mp4; codecs=av01.0.13M.10">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/potential-1080.mp4?v=20261224a" type="video/mp4">
  <source src="videos/potential.mp4?v=20261224a" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/potential.mp4">下载后观看</a>。
</video>

求流场要解 $u,v$ 两个函数。能不能只解一个？有两种办法，靠的是两个不同的条件。

#### 势函数 φ：靠“无旋”

无旋时 $\dfrac{\partial v}{\partial x}=\dfrac{\partial u}{\partial y}$，这正是 $u\,\mathrm dx+v\,\mathrm dy$ 为某个函数全微分的充要条件。这个函数就是速度势：

$$
u=\frac{\partial\varphi}{\partial x},\quad v=\frac{\partial\varphi}{\partial y},\quad w=\frac{\partial\varphi}{\partial z},\qquad \boldsymbol V=\nabla\varphi
$$

- **有势 ⟺ 无旋**，不管可压不可压、定常非定常。
- $\varphi$ 沿任意方向的导数，等于速度在该方向的分量。
- 不可压时代入 $\nabla\cdot\boldsymbol V=0$，得**拉普拉斯方程** $\nabla^2\varphi=0$。它是**线性**的，所以解可以相加。
- **速度能叠加，压强不能叠加。** 压强里有 $V^2$，$(a+b)^2\ne a^2+b^2$。所以做题顺序固定：先把 $\varphi$ 或 $\psi$ 加起来，求出总速度，最后才用伯努利方程算压强。
- 极坐标：$v_r=\dfrac{\partial\varphi}{\partial r}$，$v_\theta=\dfrac1r\dfrac{\partial\varphi}{\partial\theta}$。

#### 流函数 ψ：靠“不可压” { #psi }

平面不可压流动 $\dfrac{\partial u}{\partial x}+\dfrac{\partial v}{\partial y}=0$，写成 $\dfrac{\partial u}{\partial x}=\dfrac{\partial(-v)}{\partial y}$，这是 $-v\,\mathrm dx+u\,\mathrm dy$ 为全微分的充要条件。于是有

$$
\boxed{u=\frac{\partial\psi}{\partial y},\qquad v=-\frac{\partial\psi}{\partial x}}
$$

极坐标：$v_r=\dfrac1r\dfrac{\partial\psi}{\partial\theta}$，$v_\theta=-\dfrac{\partial\psi}{\partial r}$。

!!! key-point "为什么 v 前面有负号（老师说一定要考）"
    两个角度都写上：

    **① 数学上，为了自动满足连续方程。** 代进去 $\dfrac{\partial u}{\partial x}+\dfrac{\partial v}{\partial y}=\dfrac{\partial^2\psi}{\partial x\partial y}-\dfrac{\partial^2\psi}{\partial y\partial x}=0$。两项必须一正一负才能消掉。

    **② 物理上，来自流量正方向的规定。** $\psi$ 的差等于通过两点连线的流量，规定沿 $A\to P$ 前进时，**从左手边流向右手边为正**。

    - 往上走（$\mathrm dy>0$），左手边是 $-x$ 一侧。$u>0$ 的流体从左往右穿过，流量为正：$\mathrm d\psi=u\,\mathrm dy$。
    - 往右走（$\mathrm dx>0$），左手边是上方。$v>0$ 的流体从下往上，是从**右手边到左手边**，流量为负：$\mathrm d\psi=-v\,\mathrm dx$。

    合起来 $\mathrm d\psi=u\,\mathrm dy-v\,\mathrm dx$，负号就在这里。

**流函数的性质**

- $\psi=C$ 的线就是**流线**。令 $\mathrm d\psi=0$ 得 $u\,\mathrm dy=v\,\mathrm dx$，正是流线方程。
- 两条流线的 $\psi$ 之差，等于其间通过的单位厚度流量，$Q=\psi_2-\psi_1$，与两点间连线的形状无关。
- 流线越密的地方速度越大，$V=\partial\psi/\partial n$。
- 只要平面、不可压，$\psi$ 就存在，**有旋、有黏性也行**。三元流动一般没有流函数。
- 流动同时无旋时，$\nabla^2\psi=0$。

#### 柯西-黎曼条件与流网 { #cr }

$\varphi$ 和 $\psi$ 描述同一个流场，把速度写两遍就得到

$$
\frac{\partial\varphi}{\partial x}=\frac{\partial\psi}{\partial y},\qquad \frac{\partial\varphi}{\partial y}=-\frac{\partial\psi}{\partial x}
$$

已知一个，就能求出另一个。

**证明等势线与流线正交**：等势线上 $\mathrm d\varphi=u\,\mathrm dx+v\,\mathrm dy=0$，斜率 $k_\varphi=-\dfrac uv$；流线上 $\mathrm d\psi=-v\,\mathrm dx+u\,\mathrm dy=0$，斜率 $k_\psi=\dfrac vu$。所以

$$
k_\varphi k_\psi=-1\qquad\blacksquare
$$

两族线织成的网叫**流网**。滞止点处速度为零，斜率不确定，不适用。

| | 势函数 $\varphi$ | 流函数 $\psi$ |
|---|---|---|
| 存在条件 | 无旋 | 不可压（平面流动） |
| 三元流动 | 可以有 | 一般没有 |
| 等值线 | 等势线 | 流线 |
| 差值的意义 | 沿曲线的速度线积分 | 流量 |
| 满足拉普拉斯方程的前提 | 还要不可压 | 还要无旋 |

??? question "例题 8-5　由速度场求 φ 和 ψ"
    平面流动 $u=2x$，$v=-2y$。判断能否有 $\psi$ 和 $\varphi$，并求出来。

    **① 先验证存在**：$\dfrac{\partial u}{\partial x}+\dfrac{\partial v}{\partial y}=2-2=0$，不可压，$\psi$ 存在；$\dfrac{\partial v}{\partial x}=\dfrac{\partial u}{\partial y}=0$，无旋，$\varphi$ 存在。

    **② 求 $\psi$**：由 $\dfrac{\partial\psi}{\partial y}=u=2x$，积分得 $\psi=2xy+f(x)$。再由 $v=-\dfrac{\partial\psi}{\partial x}=-2y-f'(x)=-2y$，得 $f'(x)=0$。所以 $\psi=2xy$（常数取零）。

    **③ 求 $\varphi$**：$\dfrac{\partial\varphi}{\partial x}=2x$，得 $\varphi=x^2+g(y)$；$\dfrac{\partial\varphi}{\partial y}=g'(y)=-2y$，得 $\varphi=x^2-y^2$。

    流线 $xy=C$ 是双曲线，描述的是流体冲向壁面后向两侧分开。**验证存在性这一步要写，有步骤分。**

??? question "例题 8-6　由流函数求速度、流量和势函数"
    $\psi=x^2-y^2$（单位 $\mathrm{m^2/s}$）。求 $(1,1)$ 点的速度、通过 $(1,0)$ 与 $(2,1)$ 两点连线的流量，并求 $\varphi$。

    **速度**：$u=\dfrac{\partial\psi}{\partial y}=-2y$，$v=-\dfrac{\partial\psi}{\partial x}=-2x$。$(1,1)$ 点 $u=v=-2$，$V=2\sqrt2=2.83\ \mathrm{m/s}$，指向左下方。

    **流量**：$\psi(2,1)-\psi(1,0)=3-1=2\ \mathrm{m^2/s}$。为正，说明沿 $(1,0)\to(2,1)$ 前进时，流体从左手边流向右手边。

    **势函数**：先查无旋，$\dfrac{\partial v}{\partial x}=-2=\dfrac{\partial u}{\partial y}$，存在。由 $\dfrac{\partial\varphi}{\partial x}=-2y$ 得 $\varphi=-2xy+g(y)$，再由 $\dfrac{\partial\varphi}{\partial y}=-2x+g'(y)=-2x$ 得 $\varphi=-2xy$。

### 8.7 基本平面势流 { #basic-flows }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

这几个是积木，后面的流动都由它们拼成。

| 流动 | 速度 | $\varphi$ | $\psi$ |
|---|---|---|---|
| 均匀直线流（$u=a,\ v=b$） | 处处相同 | $ax+by$ | $-bx+ay$ |
| 点源（强度 $Q$） | $v_r=\dfrac{Q}{2\pi r}$，$v_\theta=0$ | $\dfrac{Q}{2\pi}\ln r$ | $\dfrac{Q}{2\pi}\theta$ |
| 点汇 | $v_r=-\dfrac{Q}{2\pi r}$ | $-\dfrac{Q}{2\pi}\ln r$ | $-\dfrac{Q}{2\pi}\theta$ |
| 点涡（逆时针 $\Gamma>0$） | $v_\theta=\dfrac{\Gamma}{2\pi r}$，$v_r=0$ | $\dfrac{\Gamma}{2\pi}\theta$ | $-\dfrac{\Gamma}{2\pi}\ln r$ |
| 偶极流（强度 $M$，左源右汇） | $V=\dfrac{M}{2\pi r^2}$ | $\dfrac{M}{2\pi}\dfrac{x}{x^2+y^2}$ | $-\dfrac{M}{2\pi}\dfrac{y}{x^2+y^2}$ |

<figure markdown="span">
![基本平面势流的流线与等势线](imgs/08-basic-flows.svg){ width="95%" }
<figcaption>基本平面势流：蓝实线是流线，灰虚线是等势线</figcaption>
</figure>

**不用死背，都能现推**：点源从中心向外流，通过任意圆周的流量都是 $Q$，所以 $2\pi rv_r=Q$；点涡绕任意圆周的环量都是 $\Gamma$，所以 $2\pi rv_\theta=\Gamma$。有了速度，积分就得到 $\varphi$ 和 $\psi$。

??? note "推导：点源和点涡的 φ、ψ"
    **点源**：$v_r=\dfrac{Q}{2\pi r}$，$v_\theta=0$。

    - $\dfrac{\partial\varphi}{\partial r}=v_r$，对 $r$ 积分得 $\varphi=\dfrac{Q}{2\pi}\ln r$。
    - $\dfrac1r\dfrac{\partial\psi}{\partial\theta}=v_r$，得 $\dfrac{\partial\psi}{\partial\theta}=\dfrac{Q}{2\pi}$，$\psi=\dfrac{Q}{2\pi}\theta$。

    **点涡**：$v_\theta=\dfrac{\Gamma}{2\pi r}$，$v_r=0$。

    - $\dfrac1r\dfrac{\partial\varphi}{\partial\theta}=v_\theta$，得 $\varphi=\dfrac{\Gamma}{2\pi}\theta$。
    - $-\dfrac{\partial\psi}{\partial r}=v_\theta$，得 $\psi=-\dfrac{\Gamma}{2\pi}\ln r$，负号来自流函数的定义。

点源和点涡刚好对调：源的流线是射线、等势线是圆；涡的流线是圆、等势线是射线。

**压强**由伯努利方程求，点涡的压强是

$$
p=p_\infty-\frac{\rho\Gamma^2}{8\pi^2r^2}
$$

越靠近中心压强越低，这就是龙卷风能把东西吸起来的原因。$r\to0$ 时速度无穷大，中心是**奇点**，实际流体有黏性，中心是一个有旋的涡核。

#### 偶极流：源和汇无限靠近 { #doublet }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

动画从一脚香蕉球讲起：源和汇怎样靠拢成**偶极流**，偶极流加均匀流为什么正好是**绕圆柱**，再加一个环量，升力 $\rho V_\infty\Gamma$ 就出来了。后面的绕圆柱、有环量绕流两节也用得上。英文配音，配中英字幕，约 5 分 50 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/doublet-video-poster.jpg?v=20261224a" style="width:100%;border-radius:8px">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/doublet-4k.mp4?v=20261224a" type="video/mp4; codecs=av01.0.13M.10">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/doublet-1080.mp4?v=20261224a" type="video/mp4">
  <source src="videos/doublet.mp4?v=20261224a" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/doublet.mp4">下载后观看</a>。
</video>

**问题**：强度相等的一个源和一个汇，靠到一起会不会正好抵消、什么都不剩？如果强度不变，确实抵消。但如果**一边靠近、一边增大强度**，就会留下一种新的流动。

**推导**：

1. 点源放在 $(-a,0)$，点汇放在 $(a,0)$，强度都是 $Q$。叠加后

    $$
    \begin{gathered}
    \psi=\frac{Q}{2\pi}(\theta_1-\theta_2), \\[8pt]
    \tan\theta_1=\frac{y}{x+a}, \\[8pt]
    \tan\theta_2=\frac{y}{x-a}
    \end{gathered}
    $$

2. 用正切差角公式：

    $$
    \tan(\theta_1-\theta_2)=\frac{\dfrac{y}{x+a}-\dfrac{y}{x-a}}{1+\dfrac{y^2}{x^2-a^2}}=\frac{-2ay}{x^2+y^2-a^2}
    $$

3. $a$ 很小时角度也很小，$\tan$ 约等于角度本身：

    $$
    \psi\approx-\frac{Q}{2\pi}\frac{2ay}{x^2+y^2-a^2}
    $$

4. 令 $a\to0$，$Q\to\infty$，**保持 $M=2aQ$ 为常数**：

    $$
    \begin{gathered}
    \boxed{\psi=-\frac{M}{2\pi}\frac{y}{x^2+y^2}=-\frac{M}{2\pi}\frac{\sin\theta}{r}}, \\[8pt]
    \boxed{\varphi=\frac{M}{2\pi}\frac{x}{x^2+y^2}=\frac{M}{2\pi}\frac{\cos\theta}{r}}
    \end{gathered}
    $$

??? note "φ 是怎么来的"
    源到点 $P$ 的距离是 $r_1$，汇到 $P$ 的距离是 $r_2$，叠加后

    $$
    \begin{gathered}
    \varphi=\frac{Q}{2\pi}(\ln r_1-\ln r_2)=\frac{Q}{4\pi}\ln\frac{r_1^2}{r_2^2}, \\[8pt]
    r_1^2=(x+a)^2+y^2, \\[8pt]
    r_2^2=(x-a)^2+y^2
    \end{gathered}
    $$

    $a$ 很小时，$r_1^2\approx r^2+2ax$，$r_2^2\approx r^2-2ax$。再用 $\ln(1+\epsilon)\approx\epsilon$：

    $$
    \ln\frac{r_1^2}{r_2^2}\approx\frac{2ax}{r^2}-\left(-\frac{2ax}{r^2}\right)=\frac{4ax}{r^2}
    $$

    代回去，$\varphi=\dfrac{Q}{4\pi}\cdot\dfrac{4ax}{r^2}=\dfrac{2aQ}{2\pi}\dfrac{x}{r^2}=\dfrac{M}{2\pi}\dfrac{x}{r^2}$。

**图形**：令 $\psi=C$，整理成 $x^2+\left(y+\dfrac{M}{4\pi C}\right)^2=\left(\dfrac{M}{4\pi C}\right)^2$。流线是圆心在 $y$ 轴上、都和 $x$ 轴相切于原点的圆。等势线是圆心在 $x$ 轴上、都和 $y$ 轴相切的圆。

**速度**：

$$
v_r=-\frac{M\cos\theta}{2\pi r^2},\qquad v_\theta=-\frac{M\sin\theta}{2\pi r^2},\qquad V=\frac{M}{2\pi r^2}
$$

衰减得比源和涡都快（$1/r^2$ 对 $1/r$）。

!!! warning "偶极流最容易错的三处"
    1. **方向**：偶极轴的正向是**由汇指向源**。左源右汇时，它指向 $-x$。
    2. **正负号**：左源右汇时，$\varphi$ 为正、$\psi$ 为负。源汇换位置，两个都变号。题目没画图时，先自己写明源在哪边。
    3. **极限条件**：必须写出“$a\to0$、$Q\to\infty$、$2aQ=M$ 保持有限”，只写 $a\to0$ 会得到零。

### 8.8 均匀流绕圆柱：无环量 { #cylinder }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

**思路**：在均匀来流里放一个偶极流，来流被中间冒出来的流体顶开，流线绕着走。其中一条流线恰好是圆，理想流体不能穿过流线，把这个圆换成固体圆柱，外面的流动不变。

**① 叠加**（来流沿 $+x$，左源右汇）：

$$
\varphi=V_\infty r\cos\theta+\frac{M}{2\pi}\frac{\cos\theta}{r},\qquad
\psi=V_\infty r\sin\theta-\frac{M}{2\pi}\frac{\sin\theta}{r}
$$

**② 找零流线**：$\psi=\left(V_\infty r-\dfrac{M}{2\pi r}\right)\sin\theta=0$，得到 $x$ 轴和一个圆，圆的半径

$$
R=\sqrt{\frac{M}{2\pi V_\infty}}
$$

把 $M=2\pi V_\infty R^2$ 代回去：

$$
\varphi=V_\infty\left(r+\frac{R^2}{r}\right)\cos\theta,\qquad
\psi=V_\infty\left(r-\frac{R^2}{r}\right)\sin\theta
$$

**③ 速度**：

$$
v_r=V_\infty\left(1-\frac{R^2}{r^2}\right)\cos\theta,\qquad
v_\theta=-V_\infty\left(1+\frac{R^2}{r^2}\right)\sin\theta
$$

圆柱表面 $r=R$ 上，$v_r=0$（不穿透，对了），

$$
v_\theta=-2V_\infty\sin\theta
$$

- $\theta=\pi$ 和 $\theta=0$：速度为零，是前后**滞止点**。
- $\theta=\pm\pi/2$：速度最大，等于 **$2V_\infty$，和圆柱大小无关**。

**④ 压强**：由伯努利方程 $p+\dfrac12\rho v_\theta^2=p_\infty+\dfrac12\rho V_\infty^2$，定义压强系数

$$
\bar p=\frac{p-p_\infty}{\frac12\rho V_\infty^2}=1-4\sin^2\theta
$$

滞止点 $\bar p=1$，上下两侧 $\bar p=-3$，$\theta=30^\circ$ 处 $\bar p=0$。

**⑤ 合力**：压强上下对称，所以升力为零；**前后也对称，所以阻力也为零**。

??? question "例题 8-7　圆柱表面的速度和压强"
    空气 $\rho=1.2\ \mathrm{kg/m^3}$ 以 $20\ \mathrm{m/s}$ 绕过圆柱，无环量。求表面几个位置的速度和压差 $p-p_\infty$。

    动压 $\frac12\rho V_\infty^2=240\ \mathrm{Pa}$，速度大小 $2V_\infty|\sin\theta|$，压差 $240(1-4\sin^2\theta)$。

    | 位置 $\theta$ | 速度 | $\bar p$ | $p-p_\infty$ |
    |---|---|---|---|
    | 180°（迎风点） | 0 | 1 | 240 Pa |
    | 150° | 20 m/s | 0 | 0 |
    | 120° | 34.6 m/s | −2 | −480 Pa |
    | 90°（顶点） | 40 m/s | −3 | −720 Pa |

    $\theta$ 从下游方向量起，迎风点是 180°。从 90° 往 0° 走，数值按同样的顺序倒回来，这就是前后对称。

!!! tip "问答写法：达朗贝尔佯谬"
    理想流体均匀绕流圆柱时，表面压强前后对称，合力为零，圆柱不受阻力。这和实际不符，称为达朗贝尔佯谬。原因是**忽略了黏性**。实际流体有黏性：① 壁面有切应力，产生摩擦阻力；② 圆柱后半部逆压，边界层会分离，形成低压尾流区，前后压强不再对称，产生压差阻力。

### 8.9 有环量绕圆柱、马格努斯效应 { #cylinder-gamma }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

再叠加一个**顺时针**的点涡。点涡的流线是同心圆，叠上去之后圆柱表面仍是流线。顺时针涡的强度按 $-\Gamma$ 代入，下面的 $\Gamma$ 都是正数：

$$
\begin{gathered}
\varphi=V_\infty\left(r+\frac{R^2}{r}\right)\cos\theta-\frac{\Gamma}{2\pi}\theta, \\[8pt]
\psi=V_\infty\left(r-\frac{R^2}{r}\right)\sin\theta+\frac{\Gamma}{2\pi}\ln r
\end{gathered}
$$

表面速度

$$
v_\theta=-2V_\infty\sin\theta-\frac{\Gamma}{2\pi R}
$$

**滞止点**：令 $v_\theta=0$，

$$
\sin\theta_s=-\frac{\Gamma}{4\pi RV_\infty}
$$

| 环量 | 滞止点 |
|---|---|
| $\Gamma=0$ | 前后两个，$\theta=0,\pi$ |
| $\Gamma<4\pi RV_\infty$ | 两个，对称地移到圆柱下半部 |
| $\Gamma=4\pi RV_\infty$ | 合成一个，在最低点 |
| $\Gamma>4\pi RV_\infty$ | 离开圆柱，在正下方的流体中 |

<figure markdown="span">
![有环量绕圆柱的四种情形](imgs/08-cylinder.svg){ width="85%" }
<figcaption>环量逐渐增大时，流线与滞止点的变化</figcaption>
</figure>

第四种情形，滞止点到圆心的距离为

$$
r_s=\frac{\Gamma}{4\pi V_\infty}+\frac12\sqrt{\left(\frac{\Gamma}{2\pi V_\infty}\right)^2-4R^2}
$$

??? note "推导：离开圆柱的滞止点"
    滞止点在圆柱正下方，$\theta=-90^\circ$，$\sin\theta=-1$，径向速度自动为零。令周向速度为零：

    $$
    V_\infty\left(1+\frac{R^2}{r^2}\right)-\frac{\Gamma}{2\pi r}=0\quad\Rightarrow\quad r^2-\frac{\Gamma}{2\pi V_\infty}r+R^2=0
    $$

    两个根的乘积是 $R^2$，一个在圆柱里面，一个在外面，取大的那个。

**升力推导**（单位长度圆柱）：

1. 由伯努利方程，表面压强

    $$
    p=p_\infty+\frac12\rho V_\infty^2-\frac12\rho\left(2V_\infty\sin\theta+\frac{\Gamma}{2\pi R}\right)^2
    $$

2. 压强垂直**压向**壁面，在 $\theta$ 处指向圆心，向上的分量是 $-p\sin\theta$。每一小段弧长 $R\,\mathrm d\theta$，绕一圈加起来：

    $$
    F_y=-\int_0^{2\pi}p\sin\theta\,R\,\mathrm d\theta
    $$

3. 把平方展开。常数项乘 $\sin\theta$ 积分为零，$\sin^3\theta$ 积分也为零，只剩交叉项：

    $$
    \begin{aligned}
    F_y&=\int_0^{2\pi}\frac12\rho\cdot\frac{2V_\infty\Gamma\sin\theta}{\pi R}\sin\theta\,R\,\mathrm d\theta \\[8pt]
    &=\frac{\rho V_\infty\Gamma}{\pi}\int_0^{2\pi}\sin^2\theta\,\mathrm d\theta
    \end{aligned}
    $$

4. 积分等于 $\pi$，得

    $$
    \boxed{F_y=\rho V_\infty\Gamma}
    $$

同理 $F_x=-\displaystyle\int_0^{2\pi}p\cos\theta\,R\,\mathrm d\theta=0$，仍然没有阻力。

!!! key-point "库塔-茹科夫斯基定理"
    理想不可压流体绕任意截面形状的柱体，单位长度的升力都是 $\rho V_\infty\Gamma$，**只看环量，不看形状**。

    **方向**：把来流速度方向**逆着环流方向转 90°**。来流向右、环流顺时针，就逆时针转 90°，升力向上。

**马格努斯效应**：旋转的圆柱或球在来流中受到侧向力。原因是一侧的旋转方向与来流一致，速度大、压强小；另一侧相反，速度小、压强大。香蕉球、乒乓球的弧圈球都是这个原理。往年简答题考过两次，完整写法见[香蕉球](#banana)。

!!! note "升力的交叉项从哪来"
    设 $a=2V_\infty\sin\theta$，$b=\dfrac{\Gamma}{2\pi R}$，$(a+b)^2=a^2+2ab+b^2$。$a^2$ 只有均匀绕流，上下对称；$b^2$ 只有旋转，四周一样；**只有 $2ab$ 上下不同**。所以升力必须同时有来流和环量，少一个都是零，结果也恰好是两者的乘积 $\rho V_\infty\Gamma$。

??? question "例题 8-8　旋转圆柱的升力"
    半径 $R=0.5\ \mathrm m$ 的长圆柱以 $120\ \mathrm{r/min}$ 顺时针旋转，空气来流 $V_\infty=10\ \mathrm{m/s}$，$\rho=1.2\ \mathrm{kg/m^3}$。设环量由表面转速决定，求单位长度升力和滞止点位置。

    $$
    \begin{gathered}
    \omega=\frac{2\pi\times120}{60}=12.57\ \mathrm{rad/s}, \\[8pt]
    \Gamma=2\pi R\cdot\omega R=19.74\ \mathrm{m^2/s}
    \end{gathered}
    $$

    $$
    F_y=1.2\times10\times19.74=236.9\ \mathrm{N/m}
    $$

    $$
    \begin{gathered}
    \sin\theta_s=-\frac{19.74}{4\pi\times0.5\times10}=-0.314 \\[8pt]
    \Rightarrow\ \theta_s=-18.3^\circ\ \text{和}\ 198.3^\circ
    \end{gathered}
    $$

    两个滞止点都在水平线以下 18.3°。这是理想值，实际流体有黏性和分离，升力会小一些。

### 第八章速记与检验 { #ch8-check }

- 微团运动 = 平动 + 线变形 + 角变形 + 旋转。
- 不可压 ⟺ 体积变形率为零；无旋 ⟺ 有势函数；平面不可压 ⟹ 有流函数。
- 斯托克斯：环量 = 旋涡强度；涡量 = **2** 倍角速度。
- 开尔文三条件：**理想、正压、质量力有势**。
- 偶极流 $M=2aQ$，轴向由**汇指向源**。
- 绕圆柱：最大速度 $2V_\infty$，最小压强系数 $-3$；升力 $\rho V_\infty\Gamma$，阻力为零。

??? question "学完检验（先自己做，再展开答案）"
    1. 判断：流体质点做圆周运动，一定是有旋流动。
    2. 判断：有黏性的平面不可压流动没有流函数。
    3. $\varphi=x^2-y^2+x$，求 $(1,1)$ 点的速度大小。
    4. $\psi=3x^2y-y^3$，流动是否无旋？
    5. 源在右、汇在左，偶极流的 $\varphi$ 是什么？和 $+x$ 方向的均匀流叠加，能得到绕圆柱吗？

    **答案**：1. 错，点涡就无旋。2. 错，$\psi$ 只要求平面不可压。3. $u=2x+1=3$，$v=-2y=-2$，$V=\sqrt{13}\approx3.61$。4. $\nabla^2\psi=6y-6y=0$，无旋。5. $\varphi=-\dfrac{M}{2\pi}\dfrac{x}{r^2}$；不能，要绕圆柱，源必须在迎流的一侧。

---

## 第九章 · 黏性不可压缩流体的运动 { #ch9 }

!!! info "章节概览"
    第八章算出的阻力是零，这一章把黏性加回来找原因。先写出含黏性的运动方程（N-S 方程），解几个最简单的例子；然后讲**边界层**：雷诺数很大时，黏性只在壁面附近薄薄一层里重要，方程因此大为简化，平板阻力就能算了。

    **从哪出发**：还是牛顿第二定律，只是力里多了一项黏性力，它的大小由 $\tau=\mu\,\mathrm du/\mathrm dy$ 这条实验规律决定。

    **学完要会**：说清 N-S 方程每一项；解两平板和斜面液膜；写出三种厚度的定义；用动量积分方程算平板边界层；算混合边界层的阻力。

    老师说这一章“最重要、最难”。

### 9.1 黏性流体中的应力 { #stress }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：理解概念</span></div>

理想流体的表面力只有压强，永远垂直于作用面，大小和方向无关。黏性流体多了**切应力**，合应力不再垂直于作用面，光说“某点的应力”不够，还要说**哪个面上的**。

过一点取三个互相垂直的面，每个面上的应力有 3 个分量，共 **9 个**：

$$
\boldsymbol P=\begin{bmatrix}\sigma_{xx}&\tau_{xy}&\tau_{xz}\\ \tau_{yx}&\sigma_{yy}&\tau_{yz}\\ \tau_{zx}&\tau_{zy}&\sigma_{zz}\end{bmatrix}
$$

- **第一个下标**是作用面的外法线方向，**第二个下标**是力的方向。
- 正应力以沿外法线向外（拉）为正，所以静止流体 $\sigma_{xx}=-p$。
- **切应力互等**：$\tau_{xy}=\tau_{yx}$，$\tau_{yz}=\tau_{zy}$，$\tau_{zx}=\tau_{xz}$。张量对称，**独立的只有 6 个**。

??? note "切应力为什么一定成对相等"
    取边长为 $a$ 的小方块。右、左两面上的 $\tau_{xy}$ 把它往逆时针扭，力矩是 $\tau_{xy}a^2\cdot a$；上、下两面上的 $\tau_{yx}$ 往顺时针扭，力矩是 $\tau_{yx}a^2\cdot a$。净力矩 $(\tau_{xy}-\tau_{yx})a^3$。

    而小方块的转动惯量正比于 $a^5$（质量 $\rho a^3$ 乘以尺寸 $a^2$）。两者若不相等，角加速度就正比于 $1/a^2$，方块越小转得越疯，趋于无穷大。这不可能，所以必须相等。

### 9.2 广义牛顿内摩擦定律 { #constitutive }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟、会推导</span></div>

甲Ⅰ学的 $\tau=\mu\,\mathrm du/\mathrm dy$ 只适用于平行直线流动。斯托克斯在 1845 年把它推广到任意流动，用了三个假设。

!!! key-point "斯托克斯的三个条件"
    1. **应力与变形率成线性关系**（正比）。
    2. **流体各向同性**，应力与变形率的关系和坐标方向无关。
    3. **流体静止时**，变形率为零，正应力等于静压强（$-p$）。

**推导**：

1. 由条件①②，设 $\sigma_{xx}=a\varepsilon_x+b$（$y,z$ 同理）。各向同性，换个方向看比例系数不能变，所以切应力用同一个 $a$：$\tau_{xy}=a\gamma_z=\dfrac a2\left(\dfrac{\partial v}{\partial x}+\dfrac{\partial u}{\partial y}\right)$。
2. 在平行直线流动中 $\partial v/\partial x=0$，应当退回 $\tau_{xy}=\mu\,\partial u/\partial y$，比较得 $a=2\mu$。
3. 三个正应力相加：$\sigma_{xx}+\sigma_{yy}+\sigma_{zz}=2\mu\,\nabla\cdot\boldsymbol V+3b$。规定三个正应力的平均值等于 $-p$，得

    $$
    b=-p-\frac23\mu\,\nabla\cdot\boldsymbol V
    $$

4. 代回去，得到**本构方程**：

$$
\begin{gathered}
\sigma_{xx}=-p+2\mu\frac{\partial u}{\partial x}-\frac23\mu\,\nabla\cdot\boldsymbol V, \\[8pt]
\tau_{xy}=\tau_{yx}=\mu\left(\frac{\partial v}{\partial x}+\frac{\partial u}{\partial y}\right)
\end{gathered}
$$

其余分量轮换下标。**不可压时 $\nabla\cdot\boldsymbol V=0$，简化成**

$$
\boxed{\sigma_{xx}=-p+2\mu\frac{\partial u}{\partial x},\quad \sigma_{yy}=-p+2\mu\frac{\partial v}{\partial y},\quad \sigma_{zz}=-p+2\mu\frac{\partial w}{\partial z}}
$$

满足这个关系的叫牛顿流体。对比记忆：**流体**的应力正比于**变形率**，**固体**的应力正比于**应变**（胡克定律）。

### 9.3 N-S 方程与定解条件 { #ns }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟每一项</span></div>

这一个不为考试，是想**谢谢写出这行方程的人**：从欧拉、纳维、圣维南、斯托克斯，讲到勒雷和拉德任斯卡娅，再到 2026 年 OpenAI 公布的解。最后一部分的进展截至 2026 年 12 月，还在核验中。英文配音，配中英字幕，约 6 分 10 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/navier-stokes-video-poster.jpg?v=20261224a" style="width:100%;border-radius:8px">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/navier-stokes-4k.mp4?v=20261224a" type="video/mp4; codecs=av01.0.13M.10">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/navier-stokes-1080.mp4?v=20261224a" type="video/mp4">
  <source src="videos/navier-stokes.mp4?v=20261224a" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/navier-stokes.mp4">下载后观看</a>。
</video>

$$
\boxed{\underbrace{\frac{\partial\boldsymbol V}{\partial t}}_{\text{当地惯性力}}+\underbrace{(\boldsymbol V\cdot\nabla)\boldsymbol V}_{\text{对流惯性力}}=\underbrace{\boldsymbol f}_{\text{质量力}}-\underbrace{\frac1\rho\nabla p}_{\text{压强梯度力}}+\underbrace{\nu\nabla^2\boldsymbol V}_{\text{黏性力}}}
$$

各项都是**单位质量流体**受的力。$x$ 方向展开：

$$
\begin{aligned}
&\frac{\partial u}{\partial t}+u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}+w\frac{\partial u}{\partial z}  \\[8pt]
&\quad =f_x-\frac1\rho\frac{\partial p}{\partial x}+\nu\left(\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}+\frac{\partial^2u}{\partial z^2}\right)
\end{aligned}
$$

$y,z$ 方向把 $u$ 换成 $v,w$，$x$ 换成 $y,z$。去掉黏性项就是欧拉方程。

它就是**牛顿第二定律** $ma=F$ 写在流体上。适用条件：**不可压、牛顿流体、$\mu$ 为常数**。

??? note "推导：从微元六面体到 N-S 方程"
    1. 取边长 $\Delta x,\Delta y,\Delta z$ 的微元，中心点应力为 $\sigma_{xx}$ 等，各面的应力用泰勒展开写成“中心值 ± 梯度 × 半边长”。
    2. $x$ 方向的表面力：左右两面是正应力，上下、前后四个面是切应力。中心值全部抵消，合力为

        $$
        \left(\frac{\partial\sigma_{xx}}{\partial x}+\frac{\partial\tau_{yx}}{\partial y}+\frac{\partial\tau_{zx}}{\partial z}\right)\Delta x\Delta y\Delta z
        $$

    3. 牛顿第二定律，除以质量 $\rho\Delta x\Delta y\Delta z$：

        $$
        \frac{\mathrm du}{\mathrm dt}=f_x+\frac1\rho\left(\frac{\partial\sigma_{xx}}{\partial x}+\frac{\partial\tau_{yx}}{\partial y}+\frac{\partial\tau_{zx}}{\partial z}\right)
        $$

        到这一步对任何流体都成立，但应力是未知量，方程不封闭。

    4. 代入不可压本构方程，整理：

        $$
        \frac{\mathrm du}{\mathrm dt}=f_x-\frac1\rho\frac{\partial p}{\partial x}+\nu\nabla^2u+\nu\frac{\partial}{\partial x}\left(\nabla\cdot\boldsymbol V\right)
        $$

        最后一项因不可压等于零，即得。

!!! key-point "黏性项为什么是二阶导数"
    切出厚 $\mathrm dy$ 的一薄层流体。上面更快的一层拖着它向前，拖力 $\tau(y+\mathrm dy)$；下面更慢的一层拽住它，拖力 $\tau(y)$。真正推动它的是**两者之差**：

    $$
    \tau(y+\mathrm dy)-\tau(y)=\frac{\mathrm d\tau}{\mathrm dy}\,\mathrm dy=\mu\frac{\mathrm d^2u}{\mathrm dy^2}\,\mathrm dy
    $$

    所以黏性力看的不是速度分布陡不陡，而是**弯不弯**。速度沿 $y$ 直线变化时，每层都在受切应力，但上下拖力相等，合力为零。某处比上下邻居的平均值慢，就被拉快；比平均值快，就被拖慢。**黏性的作用是把速度差抹平。**

左边的 $u\dfrac{\partial u}{\partial x}+v\dfrac{\partial u}{\partial y}+w\dfrac{\partial u}{\partial z}$ 就是[流体搬家带来的加速度](#ch0-material)。

**封不封闭**：未知量 $u,v,w,p$ 共 4 个，N-S 方程 3 个加连续性方程 1 个，正好封闭。**难解在哪**：对流项 $(\boldsymbol V\cdot\nabla)\boldsymbol V$ 是**非线性**的。

**定解条件**

| 条件 | 内容 |
|---|---|
| 固体壁面 | **无穿透**：法向速度等于壁面速度；**无滑移**：切向速度等于壁面速度。理想流体只要求无穿透 |
| 无穷远处 | 等于已知的来流参数 |
| 两种流体的交界面 | 两侧速度相等、应力相等。液体与空气交界时，可取切应力为零、压强等于大气压 |
| 初始条件 | 非定常流动还要给出某一时刻的流场 |

柱坐标形式老师说不考。知道思路一样，只是多出 $v_\theta^2/r$（离心力）和 $v_rv_\theta/r$ 这类项即可。

### 9.4 能直接解出来的几种流动 { #exact }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

流动只沿一个方向时，非线性项自动消失，N-S 方程变成常微分方程，积分两次就行。**四种情形，一套步骤**：

1. 建坐标，写假设：定常 $\partial/\partial t=0$，单向 $v=w=0$，二维 $\partial/\partial z=0$。
2. 连续性方程给出 $\partial u/\partial x=0$，所以 $u$ 只是 $y$ 的函数，对流项全为零。
3. N-S 方程逐项划掉，剩下二阶常微分方程。
4. 积分两次，用两个边界条件定常数。
5. 按题目要求算流量、平均速度、壁面切应力。

#### 两平板间的流动（库埃特与泊肃叶）

两块水平平板相距 $h$，下板固定，上板以 $U$ 运动，沿 $x$ 有压强梯度。化简后

$$
\mu\frac{\mathrm d^2u}{\mathrm dy^2}=\frac{\mathrm dp}{\mathrm dx}
$$

右边只和 $x$ 有关，左边只和 $y$ 有关，所以 $\mathrm dp/\mathrm dx$ 是常数。积分两次，代入 $y=0,u=0$ 和 $y=h,u=U$：

$$
\boxed{u=\frac{U}{h}y-\frac{1}{2\mu}\frac{\mathrm dp}{\mathrm dx}\,y(h-y)}
$$

| 情形 | 条件 | 速度分布 | 单位宽度流量 |
|---|---|---|---|
| 纯剪切（简单库埃特） | $\mathrm dp/\mathrm dx=0$ | $u=\dfrac{U}{h}y$，直线 | $\dfrac{Uh}{2}$ |
| 平板泊肃叶 | $U=0$ | $u=-\dfrac{1}{2\mu}\dfrac{\mathrm dp}{\mathrm dx}y(h-y)$，抛物线 | $-\dfrac{h^3}{12\mu}\dfrac{\mathrm dp}{\mathrm dx}$ |
| 一般库埃特 | 都有 | 上面两个相加 | 上面两个相加 |

??? note "推导：两次积分一步步写"
    记 $G=\dfrac{\mathrm dp}{\mathrm dx}$，是常数。

    $$
    \frac{\mathrm du}{\mathrm dy}=\frac{G}{\mu}y+C_1,\qquad u=\frac{G}{2\mu}y^2+C_1y+C_2
    $$

    - $y=0,\ u=0$：$C_2=0$。
    - $y=h,\ u=U$：$U=\dfrac{G}{2\mu}h^2+C_1h$，所以 $C_1=\dfrac Uh-\dfrac{G}{2\mu}h$。

    代回去就是上面的式子。流量是 $\displaystyle\int_0^hu\,\mathrm dy=\frac{Uh}{2}-\frac{h^3}{12\mu}G$。

??? note "忘了 N-S 方程也能推：直接给一薄层流体列受力"
    取厚 $\mathrm dy$、长 $\mathrm dx$ 的一薄层。流动不加速，合力为零：

    - 压强：左边推 $p\,\mathrm dy$，右边顶 $(p+\mathrm dp)\,\mathrm dy$，合力 $-\mathrm dp\,\mathrm dy$。
    - 切应力：上面拖 $(\tau+\mathrm d\tau)\,\mathrm dx$，下面拽 $\tau\,\mathrm dx$，合力 $\mathrm d\tau\,\mathrm dx$。

    相加为零，得 $\dfrac{\mathrm d\tau}{\mathrm dy}=\dfrac{\mathrm dp}{\mathrm dx}$，再代入 $\tau=\mu\dfrac{\mathrm du}{\mathrm dy}$，就是上面那个方程。

泊肃叶流动的最大速度在中线，$u_{\max}=-\dfrac{h^2}{8\mu}\dfrac{\mathrm dp}{\mathrm dx}$，**平均速度是最大速度的 2/3**（圆管是 1/2，别混）。流动沿压强降低的方向，$\mathrm dp/\mathrm dx<0$，所以前面有负号，结果是正的。

<figure markdown="span">
![两平板间流动的速度分布](imgs/09-plates.svg){ width="90%" }
<figcaption>左：不同压强梯度下的库埃特流动，P = h²/(2μU)·(−dp/dx)；右：平板泊肃叶流动</figcaption>
</figure>

左图中 $P>0$ 是顺压，速度被推得更饱满；$P<-1$ 时逆压太强，下板附近出现**倒流**。这和后面的[边界层分离](#separation)是同一个道理。

??? question "例题 9-1　两固定平板间的油"
    两平行平板间距 $h=2\ \mathrm{mm}$，油 $\mu=0.1\ \mathrm{Pa\cdot s}$，沿流动方向每米压强下降 3000 Pa。求最大速度、单位宽度流量和壁面切应力。

    $\mathrm dp/\mathrm dx$ 为 $-3000\ \mathrm{Pa/m}$。

    $$
    u_{\max}=\frac{h^2}{8\mu}\times3000=\frac{(0.002)^2\times3000}{0.8}=0.015\ \mathrm{m/s}
    $$

    $$
    \begin{gathered}
    Q=\frac{h^3}{12\mu}\times3000=2\times10^{-5}\ \mathrm{m^2/s}, \\[8pt]
    \text{平均速度}=\frac Qh=0.01\ \mathrm{m/s}=\frac23u_{\max}
    \end{gathered}
    $$

    壁面切应力 $\tau_w=\dfrac h2\times3000=3\ \mathrm{Pa}$。用受力核对：每米长流体，压差推力 $3000h=6\ \mathrm N$，两块板各拖 3 N，平衡。

#### 对照：圆管层流 { #pipe-flow }

甲Ⅰ第六章的结果，提纲 2 又列了一遍。方法和两平板完全一样，只是换成圆柱形的一段流体列受力。半径 $R$，记 $G=-\mathrm dp/\mathrm dx$：

$$
u=\frac{G}{4\mu}(R^2-r^2),\qquad Q=\frac{\pi R^4}{8\mu}G
$$

| | 两固定平板（间距 $h$） | 圆管（半径 $R$） |
|---|---|---|
| 平均速度 / 最大速度 | $2/3$ | $1/2$ |
| 壁面切应力 | $Gh/2$ | $GR/2$ |
| 流量与尺寸 | $\propto h^3$（单位宽度） | $\propto R^4$ |

圆管层流的沿程阻力系数 $\lambda=64/\mathrm{Re}$，压降与速度的**一次方**成正比；湍流时是 **1.75 到 2 次方**。所以算阻力之前，总要先用雷诺数判断是层流还是湍流。

#### 斜面上的液膜（课上重点例题）

厚度为 $h$ 的液膜在重力作用下沿倾角 $\theta$ 的斜面定常流下，液面与空气接触，忽略空气摩擦。求速度和压强分布。

取 $x$ 沿斜面向下，$y$ 垂直斜面向上，则 $f_x=g\sin\theta$，$f_y=-g\cos\theta$。液面处处是大气压，所以 $\partial p/\partial x=0$。N-S 方程化简为

$$
0=g\sin\theta+\nu\frac{\mathrm d^2u}{\mathrm dy^2},\qquad 0=-g\cos\theta-\frac1\rho\frac{\partial p}{\partial y}
$$

**边界条件**：$y=0$，$u=0$（无滑移）；$y=h$，$\mu\dfrac{\mathrm du}{\mathrm dy}=0$（自由液面无切应力），$p=p_a$。

**速度**：积分两次，$\dfrac{\mathrm du}{\mathrm dy}=-\dfrac{g\sin\theta}{\nu}y+C_1$。由液面条件 $C_1=\dfrac{gh\sin\theta}{\nu}$，由壁面条件 $C_2=0$，

$$
\boxed{u=\frac{g\sin\theta}{2\nu}\left(2hy-y^2\right)}
$$

最大速度在液面，$u_{\max}=\dfrac{gh^2\sin\theta}{2\nu}$；单位宽度流量 $Q=\displaystyle\int_0^hu\,\mathrm dy=\dfrac{gh^3\sin\theta}{3\nu}$。

**压强**：$p=p_a+\rho g(h-y)\cos\theta$，沿 $y$ 方向和静止液体一样分布。

??? note "用受力平衡再推一遍，正好核对"
    看高度 $y$ 以上的那层液体，厚 $h-y$。它不加速，所以沿斜面向下的重力分量，全靠下面的切应力托住（液面上没有切应力）。单位面积上

    $$
    \mu\frac{\mathrm du}{\mathrm dy}=\rho g(h-y)\sin\theta
    $$

    从 $y=0,\ u=0$ 积分一次，$u=\dfrac{g\sin\theta}{\nu}\left(hy-\dfrac{y^2}{2}\right)$，和上面一样。越靠近壁面，托住的液体越多，切应力越大，壁面处是 $\rho gh\sin\theta$。

??? question "课上留的思考题：液面换成一块平板"
    **上面盖一块以 $U$ 沿 $x$ 运动的平板**（两板都倾斜，沿 $x$ 无压强梯度）。方程不变，只换边界条件：$y=h$，$u=U$。

    $$
    \frac{\mathrm d^2u}{\mathrm dy^2}=-\frac{g\sin\theta}{\nu}\ \Rightarrow\ u=\frac Uhy+\frac{g\sin\theta}{2\nu}\,y(h-y)
    $$

    就是一般库埃特流动，把 $-\dfrac{\mathrm dp}{\mathrm dx}$ 换成 $\rho g\sin\theta$。两板都不动时令 $U=0$。

    体会一下：**方程一样，区别全在边界条件**。自由液面给的是切应力为零，平板给的是速度。

### 9.5 边界层、三种厚度与分离 { #bl }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：考试重点</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟、会计算</span></div>

**为什么需要边界层**。水和空气黏度很小，雷诺数很大，黏性力好像可以忽略，但一忽略阻力就成了零。1904 年普朗特指出：不管黏度多小，壁面上流体速度必须是零。从零升到来流速度，发生在紧贴壁面的薄层里，速度梯度 $\partial u/\partial y$ 极大，所以 $\tau=\mu\,\partial u/\partial y$ 不小。于是把流场**分成两块**：

- **边界层内**：黏性力与惯性力同量级，要用黏性方程。
- **边界层外**：黏性可忽略，流动无旋，用第八章的势流理论。

!!! definition "边界层厚度 δ"
    从壁面到速度等于外流速度 **99%** 处的距离，$u|_{y=\delta}=0.99U$。

**它为什么会越来越厚**：壁面让贴着它的流体停住，黏性再把“慢”一层层往外传。黏性传播的距离按时间的平方根增长，经过时间 $t$ 大约传出 $\sqrt{\nu t}$。流体从前缘走到 $x$ 处，用时 $t\approx x/U$，所以

$$
\delta\sim\sqrt{\nu t}\sim\sqrt{\frac{\nu x}{U}}
$$

往下游走得越久，传得越远，边界层越厚；来流越快，还没来得及传就被带走了，边界层越薄。空气以 10 m/s 流过，在 0.6 m 处 $\sqrt{\nu x/U}\approx0.95\ \mathrm{mm}$，准确值是它的 5 倍，约 4.7 mm，仍然很薄。

- $\delta$ 从平板前缘的零开始，沿流动方向增厚：**层流 $\delta\propto x^{1/2}$，湍流 $\delta\propto x^{4/5}$**，湍流长得快。
- 边界层很薄，$\delta\ll x$。
- 边界层的外边界是人为定的，**不是流线**，有流体不断穿过它进入边界层。

#### 位移厚度与动量损失厚度 { #thickness }

动画把三种厚度画成看得见的面积：$\delta$ 是人为划的边，$\delta^*$ 数**少掉的流量**，$\delta^{**}$ 数**少掉的动量**。再用一个控制体推出动量积分方程，并完整算一遍二次速度分布。英文配音，配中英字幕，约 4 分 30 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/thickness-video-poster.jpg?v=20261224a" style="width:100%;border-radius:8px">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/thickness-4k.mp4?v=20261224a" type="video/mp4; codecs=av01.0.13M.10">
  <source src="https://pub-f1a4dac8e53046978700056c724cb8b7.r2.dev/fluid-mechanics-2/thickness-1080.mp4?v=20261224a" type="video/mp4">
  <source src="videos/thickness.mp4?v=20261224a" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/thickness.mp4">下载后观看</a>。
</video>

99% 是人为规定的，很难量准，于是用两个有明确物理意义的积分量代替。

!!! key-point "位移厚度 δ*：流量少了多少"
    没有黏性时，$\delta$ 厚度内的流量是 $U\delta$，实际只有 $\int_0^\delta u\,\mathrm dy$。把少掉的流量折合成一层速度为 $U$ 的流体，它的厚度就是 $\delta^*$：

    $$
    U\delta^*=\int_0^\delta(U-u)\,\mathrm dy\quad\Rightarrow\quad \boxed{\delta^*=\int_0^\delta\left(1-\frac uU\right)\mathrm dy}
    $$

    **形象理解**：外面的流线被往外推了 $\delta^*$，好像平板变厚了这么多。

!!! key-point "动量损失厚度 δ**：动量少了多少"
    边界层里实际流过的质量是 $\int_0^\delta\rho u\,\mathrm dy$。这些质量本该以 $U$ 运动，实际速度是 $u$。把损失的动量折合成一层速度为 $U$ 的流体：

    $$
    \begin{gathered}
    \rho U^2\delta^{**}=\int_0^\delta\rho u(U-u)\,\mathrm dy \\[8pt]
    \Rightarrow\quad \boxed{\delta^{**}=\int_0^\delta\frac uU\left(1-\frac uU\right)\mathrm dy}
    \end{gathered}
    $$

    **形象理解**：动量丢了，是因为壁面摩擦在拖它，所以 $\delta^{**}$ 直接和阻力挂钩。很多书把它写成 $\theta$。

$y>\delta$ 时被积函数几乎为零，积分上限写成 $\infty$ 也行。大小顺序恒为

$$
\delta>\delta^*>\delta^{**}
$$

??? question "例题 9-2　1/7 次方速度分布的两种厚度"
    已知 $\dfrac uU=\left(\dfrac y\delta\right)^{1/7}$，求 $\delta^*$ 和 $\delta^{**}$。

    令 $\eta=y/\delta$，$\mathrm dy=\delta\,\mathrm d\eta$：

    $$
    \delta^*=\delta\int_0^1\left(1-\eta^{1/7}\right)\mathrm d\eta=\delta\left(1-\frac78\right)=\frac{\delta}{8}
    $$

    $$
    \delta^{**}=\delta\int_0^1\left(\eta^{1/7}-\eta^{2/7}\right)\mathrm d\eta=\delta\left(\frac78-\frac79\right)=\frac{7}{72}\delta
    $$

    这两个结果后面算湍流边界层直接用。

#### 边界层分离与物体阻力 { #separation }

以圆柱为例。从前滞止点 $A$ 到最高点 $M$，外流加速、压强下降，是**顺压区**（$\mathrm dp/\mathrm dx<0$），流体被压差推着走。过了 $M$ 点，外流减速、压强升高，是**逆压区**（$\mathrm dp/\mathrm dx>0$）。

边界层里的流体被黏性消耗了动能，进入逆压区后，靠近壁面的流体先走不动，停下来，再被压强推着倒流，把后面来的流体顶离壁面，这就是**分离**。

!!! tip "问答写法：边界层为什么会分离"
    分离是**逆压梯度和黏性共同作用**的结果，缺一不可。黏性使壁面附近流体的动能不断损耗；逆压梯度使它进一步减速，直到壁面处 $\left.\dfrac{\partial u}{\partial y}\right|_{y=0}=0$，这一点叫**分离点**，其后出现倒流，主流脱离壁面，形成低压尾流区。只有黏性没有逆压（平板）不分离；只有逆压没有黏性（理想流体）也不分离。

| 阻力 | 来源 | 平板（顺着流动放） | 圆柱、球等钝体 |
|---|---|---|---|
| 摩擦阻力 | 壁面切应力 | 全部 | 有，但占比小 |
| 压差阻力 | 分离后前后压强不对称 | 没有 | 主要，可大两个数量级 |

两种阻力归根到底都来自黏性。

??? note "圆柱绕流随雷诺数的变化"
    | $\mathrm{Re}=V_\infty D/\nu$ | 现象 |
    |---|---|
    | $\le1$ | 不形成边界层，上下游流线基本对称 |
    | 约 4–40 | 边界层分离，圆柱后有一对附着的旋涡 |
    | 约 40–300 | 旋涡两侧交替、周期性脱落，形成**卡门涡街** |
    | 再增大 | 涡列失去规律，尾流变成湍流 |

### 9.6 平板层流边界层方程 { #bl-eq }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会写方程和边界条件</span></div>

思路是**量级分析**：估一估 N-S 方程每一项多大，把小的扔掉。

**已知尺度**：$x\sim L$，$y\sim\delta$，$u\sim U$，且 $\delta\ll L$。

1. **$v$ 有多大**：由连续性方程 $\dfrac UL\sim\dfrac v\delta$，得 $v\sim\dfrac{U\delta}{L}\ll U$。
2. **黏性项**：$\dfrac{\partial^2u}{\partial x^2}\sim\dfrac{U}{L^2}$，远小于 $\dfrac{\partial^2u}{\partial y^2}\sim\dfrac{U}{\delta^2}$，前者略去。
3. **边界层内黏性力与惯性力同量级**：$\dfrac{U^2}{L}\sim\nu\dfrac{U}{\delta^2}$，得到最重要的估计

    $$
    \begin{gathered}
    \boxed{\frac{\delta}{L}\sim\frac{1}{\sqrt{\mathrm{Re}_L}}} \\[8pt]
    \text{对任意 }x\text{ 处：}\quad\frac\delta x\sim\sqrt{\frac{\nu}{Ux}}=\frac{1}{\sqrt{\mathrm{Re}_x}}
    \end{gathered}
    $$

    老师要求这个“必须背下来”。$\mathrm{Re}_x=Ux/\nu$ 叫**局部雷诺数**。

4. **$y$ 方向的方程**里，惯性项 $u\dfrac{\partial v}{\partial x}\sim\dfrac{U^2\delta}{L^2}$，黏性项同样大。穿过整个厚度，压强最多变化 $\rho U^2\left(\dfrac\delta L\right)^2$，$\delta/L=0.01$ 时只有 $\rho U^2$ 的万分之一，可以当作 $\dfrac{\partial p}{\partial y}=0$：**压强沿边界层厚度不变**，壁面压强等于外缘的压强，可以用势流算。
5. 外缘用伯努利方程 $p+\dfrac12\rho U^2=C$，得 $-\dfrac1\rho\dfrac{\mathrm dp}{\mathrm dx}=U\dfrac{\mathrm dU}{\mathrm dx}$。

最后得到**普朗特边界层方程**：

$$
\boxed{\begin{aligned}
&\frac{\partial u}{\partial x}+\frac{\partial v}{\partial y}=0\\
&u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}=U\frac{\mathrm dU}{\mathrm dx}+\nu\frac{\partial^2u}{\partial y^2}
\end{aligned}}
$$

**边界条件**：$y=0$ 时 $u=v=0$；$y\to\infty$（或 $y=\delta$）时 $u=U(x)$。平板外流 $U$ 是常数，$\mathrm dU/\mathrm dx=0$。

### 9.7 布拉修斯相似解 { #blasius }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟结果、看懂推导</span></div>

**什么叫相似**：平板上不同 $x$ 处的速度剖面，只是在 $y$ 方向拉伸的程度不同。把 $y$ 除以当地的边界层厚度，所有剖面就**重合成一条曲线**。两个自变量 $x,y$ 合并成一个 $\eta$，偏微分方程就变成了常微分方程。

因为 $\delta\sim\sqrt{\nu x/U}$，取相似变量

$$
\eta=y\sqrt{\frac{U}{2\nu x}},\qquad \psi=\sqrt{2U\nu x}\,f(\eta),\qquad \frac uU=f'(\eta)
$$

代入边界层方程，得**布拉修斯方程**：

$$
\boxed{f'''+ff''=0},\qquad f(0)=0,\quad f'(0)=0,\quad f'(\infty)=1
$$

三个边界条件依次对应壁面 $v=0$、壁面 $u=0$、外缘 $u=U$。它没有初等函数解，用数值方法求。

??? note "推导过程"
    由 $\psi=\sqrt{2U\nu x}f(\eta)$，注意 $\dfrac{\partial\eta}{\partial y}=\sqrt{\dfrac{U}{2\nu x}}$，$\dfrac{\partial\eta}{\partial x}=-\dfrac{\eta}{2x}$：

    $$
    u=\frac{\partial\psi}{\partial y}=Uf',\qquad v=-\frac{\partial\psi}{\partial x}=\sqrt{\frac{\nu U}{2x}}\,(\eta f'-f)
    $$

    $$
    \begin{gathered}
    \frac{\partial u}{\partial x}=-\frac{U\eta}{2x}f'', \\[8pt]
    \frac{\partial u}{\partial y}=U\sqrt{\frac{U}{2\nu x}}f'', \\[8pt]
    \frac{\partial^2u}{\partial y^2}=\frac{U^2}{2\nu x}f'''
    \end{gathered}
    $$

    代入 $u\dfrac{\partial u}{\partial x}+v\dfrac{\partial u}{\partial y}=\nu\dfrac{\partial^2u}{\partial y^2}$：

    $$
    -\frac{U^2}{2x}\eta f'f''+\frac{U^2}{2x}(\eta f'-f)f''=\frac{U^2}{2x}f'''
    $$

    含 $\eta f'f''$ 的两项抵消，得 $f'''+ff''=0$。

!!! warning "根号里的 2"
    推导方程时取 $\eta=y\sqrt{U/(2\nu x)}$，方程最整齐。手写讲义后面查表、写结果时用的是**不带 2** 的 $\eta=y\sqrt{U/(\nu x)}$，此时 $u=0.99U$ 对应 $\eta\approx5.0$，方程要写成 $2f'''+ff''=0$。两种写法物理结果相同，但**同一道题里只能用一种**。

**必须背下来的结果**（$\mathrm{Re}_x=Ux/\nu$，$\mathrm{Re}_L=UL/\nu$）：

$$
\delta=\frac{5.0\,x}{\sqrt{\mathrm{Re}_x}},\qquad \delta^*=\frac{1.721\,x}{\sqrt{\mathrm{Re}_x}},\qquad \delta^{**}=\frac{0.664\,x}{\sqrt{\mathrm{Re}_x}}
$$

$$
\tau_w=0.332\frac{\rho U^2}{\sqrt{\mathrm{Re}_x}},\qquad C_f=\frac{\tau_w}{\frac12\rho U^2}=\frac{0.664}{\sqrt{\mathrm{Re}_x}}
$$

$$
F_D=\int_0^L\tau_w\,\mathrm dx=0.664\frac{\rho U^2L}{\sqrt{\mathrm{Re}_L}},\qquad C_D=\frac{F_D}{\frac12\rho U^2L}=\frac{1.328}{\sqrt{\mathrm{Re}_L}}
$$

!!! tip "只记 0.332 就能推出后面几个"
    $C_f$ 的定义要除以 $\frac12$，$0.332\div\frac12=0.664$。整板平均是末端的 2 倍（因为 $\tau_w\propto x^{-1/2}$），得 1.328。又因 $\delta^{**}=F_D/(\rho U^2)$，它的系数也是 0.664。

    **比例关系常出选择题**：$\delta\propto x^{1/2}$，$\tau_w\propto x^{-1/2}$（前缘最大），$F_D\propto U^{3/2}$，$F_D\propto L^{1/2}$。

$C_f$ 是**某一点**的，$C_D$ 是**整块板**的，别用混。$F_D$ 是单位宽度、**单面**的阻力，两面都有流体时乘 2。

??? question "例题 9-3　平板层流边界层"
    空气 $\rho=1.2\ \mathrm{kg/m^3}$，$\nu=1.5\times10^{-5}\ \mathrm{m^2/s}$，以 $U=10\ \mathrm{m/s}$ 流过长 0.6 m、宽 1 m 的平板。求末端的三种厚度、壁面切应力和单面阻力。

    **先判断流态**：$\mathrm{Re}_L=\dfrac{10\times0.6}{1.5\times10^{-5}}=4\times10^5<5\times10^5$，全板层流。$\sqrt{\mathrm{Re}_L}=632.5$。

    $$
    \begin{gathered}
    \delta=\frac{5.0\times0.6}{632.5}=4.74\ \mathrm{mm}, \\[8pt]
    \delta^*=1.63\ \mathrm{mm}, \\[8pt]
    \delta^{**}=0.63\ \mathrm{mm}
    \end{gathered}
    $$

    $$
    \tau_w=0.332\times\frac{1.2\times100}{632.5}=0.063\ \mathrm{Pa}
    $$

    $$
    \begin{gathered}
    C_D=\frac{1.328}{632.5}=0.0021, \\[8pt]
    F_D=0.0021\times\frac12\times1.2\times100\times0.6\times1=0.0756\ \mathrm N
    \end{gathered}
    $$

### 9.8 冯·卡门动量积分方程 { #karman }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：考试重点</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导、会计算</span></div>

布拉修斯解要求**每一点**都满足方程，只能解最简单的平板层流。冯·卡门换了个思路：不管每一点，只要求**整个厚度上总的动量守恒**。先**猜**一个像样的速度分布，代进去就能求出 $\delta$。猜得不太准，结果也差不了多少。

$$
\boxed{\frac{\mathrm d\delta^{**}}{\mathrm dx}+(2+H)\frac{\delta^{**}}{U}\frac{\mathrm dU}{\mathrm dx}=\frac{\tau_w}{\rho U^2}},\qquad H=\frac{\delta^*}{\delta^{**}}
$$

**平板** $\mathrm dU/\mathrm dx=0$，简化成

$$
\boxed{\frac{\mathrm d\delta^{**}}{\mathrm dx}=\frac{\tau_w}{\rho U^2}}
$$

**物理意义**：边界层里动量损失的增加，全部来自壁面摩擦。**层流和湍流都适用**，因为推导时没有规定速度分布。

??? note "推导：从边界层方程到动量积分方程"
    1. 连续性方程乘以 $U$，注意 $U$ 只是 $x$ 的函数：

        $$
        \frac{\partial(uU)}{\partial x}+\frac{\partial(vU)}{\partial y}=u\frac{\mathrm dU}{\mathrm dx}
        $$

    2. 连续性方程乘以 $u$，加到动量方程上：

        $$
        \frac{\partial(u^2)}{\partial x}+\frac{\partial(uv)}{\partial y}=U\frac{\mathrm dU}{\mathrm dx}+\nu\frac{\partial^2u}{\partial y^2}
        $$

    3. 第一式减第二式：

        $$
        \begin{aligned}
        &\frac{\partial}{\partial x}[u(U-u)]+\frac{\partial}{\partial y}[v(U-u)] \\[8pt]
        &\quad +(U-u)\frac{\mathrm dU}{\mathrm dx}=-\nu\frac{\partial^2u}{\partial y^2}
        \end{aligned}
        $$

    4. 对 $y$ 从 $0$ 到 $\delta$ 积分。$y=0$ 处 $v=0$，$y=\delta$ 处 $u=U$，第二项为零；外缘 $\partial u/\partial y=0$，右边只剩 $\nu\left.\dfrac{\partial u}{\partial y}\right|_0=\dfrac{\tau_w}{\rho}$；第一项要把对 $x$ 的导数提到积分号外。上限 $\delta$ 也随 $x$ 变，本来会多出一项“上限处的函数值 $\times\ \mathrm d\delta/\mathrm dx$”（莱布尼茨法则），但上限处 $u=U$，$u(U-u)=0$，这一项没有了：

        $$
        \begin{aligned}
        &\frac{\mathrm d}{\mathrm dx}\int_0^\delta u(U-u)\,\mathrm dy \\[8pt]
        &\quad +\frac{\mathrm dU}{\mathrm dx}\int_0^\delta(U-u)\,\mathrm dy=\frac{\tau_w}{\rho}
        \end{aligned}
        $$

    5. 两个积分正好是 $U^2\delta^{**}$ 和 $U\delta^*$：

        $$
        \frac{\mathrm d}{\mathrm dx}(U^2\delta^{**})+U\delta^*\frac{\mathrm dU}{\mathrm dx}=\frac{\tau_w}{\rho}
        $$

    6. 展开第一项，除以 $U^2$，即得。

!!! note "不看推导，也能自己想出平板公式"
    圈住平板上 $0$ 到 $x$ 这一段边界层。外面压强处处相同，流体受到的水平外力只有壁面摩擦 $F_D=\displaystyle\int_0^x\tau_w\,\mathrm dx$。流体流到 $x$ 处总共丢了多少动量？按定义是 $\rho U^2\delta^{**}$。力等于动量的损失：

    $$
    \int_0^x\tau_w\,\mathrm dx=\rho U^2\delta^{**}(x)
    $$

    两边对 $x$ 求导，就是 $\dfrac{\mathrm d\delta^{**}}{\mathrm dx}=\dfrac{\tau_w}{\rho U^2}$。

**用动量积分方程解题的固定四步**

1. 设速度分布，用边界条件定系数。
2. 由定义积分，把 $\delta^{**}$ 写成 $\delta$ 的倍数。
3. 层流由 $\tau_w=\mu\left.\dfrac{\partial u}{\partial y}\right|_{y=0}$ 求切应力（湍流用经验公式）。
4. 代入 $\dfrac{\mathrm d\delta^{**}}{\mathrm dx}=\dfrac{\tau_w}{\rho U^2}$，由 $x=0,\ \delta=0$ 积分出 $\delta(x)$，再回代求 $\tau_w,F_D,C_D$。

#### 例题：三次多项式速度分布 { #cubic }

设平板层流边界层内 $\dfrac uU=a\left(\dfrac y\delta\right)^3+b\left(\dfrac y\delta\right)^2+c\,\dfrac y\delta+d$，求 $\delta$、$\tau_w$ 和阻力系数。

**第一步，四个边界条件定四个系数**：

| 条件 | 来源 | 得到 |
|---|---|---|
| $y=0$，$u=0$ | 无滑移 | $d=0$ |
| $y=0$，$\dfrac{\partial^2u}{\partial y^2}=0$ | 壁面处 $u=v=0$，代入边界层方程 | $b=0$ |
| $y=\delta$，$u=U$ | 外缘速度 | $a+b+c=1$ |
| $y=\delta$，$\dfrac{\partial u}{\partial y}=0$ | 外缘切应力为零 | $3a+2b+c=0$ |

解得 $a=-\dfrac12$，$c=\dfrac32$，所以

$$
\frac uU=\frac32\frac y\delta-\frac12\left(\frac y\delta\right)^3
$$

**第二步**，令 $\eta=y/\delta$：

$$
\delta^{**}=\delta\int_0^1\left(\frac32\eta-\frac12\eta^3\right)\left(1-\frac32\eta+\frac12\eta^3\right)\mathrm d\eta=\frac{39}{280}\delta
$$

**第三步**：

$$
\tau_w=\mu\left.\frac{\partial u}{\partial y}\right|_{y=0}=\frac{3\mu U}{2\delta}
$$

**第四步**：

$$
\frac{39}{280}\frac{\mathrm d\delta}{\mathrm dx}=\frac{3\nu}{2U\delta}\ \Rightarrow\ \delta\,\mathrm d\delta=\frac{140}{13}\frac{\nu}{U}\mathrm dx\ \Rightarrow\ \delta^2=\frac{280}{13}\frac{\nu x}{U}
$$

$$
\boxed{\delta=\frac{4.64\,x}{\sqrt{\mathrm{Re}_x}}},\qquad \tau_w=0.323\frac{\rho U^2}{\sqrt{\mathrm{Re}_x}},\qquad C_D=\frac{1.292}{\sqrt{\mathrm{Re}_L}}
$$

和布拉修斯的 5.0、0.332、1.328 比，阻力只差约 3%。考试换成别的速度分布，照这四步做就行（[往年考过二次分布](#past-calc)）：

| 速度分布（$\eta=y/\delta$） | $\delta^{**}/\delta$ | $\delta\sqrt{\mathrm{Re}_x}/x$ | $C_D\sqrt{\mathrm{Re}_L}$ |
|---|---|---|---|
| 二次 $2\eta-\eta^2$ | $2/15$ | 5.48 | 1.46 |
| 三次 $\frac32\eta-\frac12\eta^3$ | $39/280$ | 4.64 | 1.292 |
| 布拉修斯 | — | 5.0 | 1.328 |

### 9.9 平板湍流边界层 { #turbulent-bl }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

沿平板往后，$\mathrm{Re}_x$ 不断增大，超过临界值（通常取 $\mathrm{Re}_{x_c}=5\times10^5$）后，层流失稳变成湍流，这叫**转捩**。湍流边界层紧贴壁面处仍有极薄的一层保持层流，叫**黏性底层**（层流底层）。

湍流边界层里流体上下掺混，速度分布更均匀、更饱满，壁面处梯度更大，所以**湍流的摩擦阻力更大，边界层也长得更快**。

湍流的附加应力没有精确公式，边界层方程不封闭，只能近似。办法是**借用圆管湍流的结果**：把边界层厚度看成管半径，外流速度看成管轴最大速度。

$$
\frac uU=\left(\frac y\delta\right)^{1/7}\quad(\mathrm{Re}_x<10^7),\qquad
\tau_w=0.0225\,\rho U^2\left(\frac{\nu}{U\delta}\right)^{1/4}
$$

!!! warning "湍流的壁面切应力不能用 1/7 次方律求导"
    对 $(y/\delta)^{1/7}$ 在 $y=0$ 求导会得到无穷大，因为它不适用于黏性底层。必须用上面右边那个经验公式。

**推导**：由[例题 9-2](#thickness)，$\delta^{**}=\dfrac{7}{72}\delta$。代入 $\dfrac{\mathrm d\delta^{**}}{\mathrm dx}=\dfrac{\tau_w}{\rho U^2}$：

$$
\frac{7}{72}\frac{\mathrm d\delta}{\mathrm dx}=0.0225\left(\frac{\nu}{U\delta}\right)^{1/4}
$$

分离变量，假设从 $x=0$ 起就是湍流（$\delta=0$），积分：

$$
\frac{7}{90}\delta^{5/4}=0.0225\left(\frac\nu U\right)^{1/4}x
$$

两边同乘 $\dfrac{90}{7}$ 再开 $\dfrac45$ 次方，$\left(\dfrac{90}{7}\times0.0225\right)^{4/5}=0.37$。求出 $\delta$ 后，切应力用 $\tau_w=\rho U^2\dfrac{7}{72}\dfrac{\mathrm d\delta}{\mathrm dx}$ 最快，$\dfrac{7}{72}\times0.37\times\dfrac45=0.0288$；总阻力 $F_D=\rho U^2\delta^{**}(L)$，$\dfrac{7}{72}\times0.37=0.036$。

$$
\begin{gathered}
\boxed{\delta=\frac{0.37\,x}{\mathrm{Re}_x^{1/5}}}, \\[8pt]
\tau_w=0.0288\frac{\rho U^2}{\mathrm{Re}_x^{1/5}}, \\[8pt]
F_D=0.036\frac{\rho U^2L}{\mathrm{Re}_L^{1/5}}, \\[8pt]
C_D=\frac{0.072}{\mathrm{Re}_L^{1/5}}
\end{gathered}
$$

适用范围 $5\times10^5<\mathrm{Re}_L<2.5\times10^7$。课堂讲义推出来的是 0.072，提纲 2 用的是按实验修正的 0.074，相差不到 3%。题目给了公式就用题目的；没给就写明自己用的是哪个，全题保持一致。

<figure markdown="span">
![混合边界层与速度分布对比](imgs/09-boundary-layer.svg){ width="95%" }
<figcaption>左：平板上由层流转捩为湍流；右：层流与湍流的速度分布，湍流更饱满</figcaption>
</figure>

### 9.10 混合边界层的计算 { #mixed-bl }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

平板较长时，前段层流、后段湍流。总阻力分两段算：

$$
F_D=\underbrace{F_{\text{层}}(0\sim x_c)}_{\text{用 }1.328}+\underbrace{F_{\text{湍}}(0\sim L)-F_{\text{湍}}(0\sim x_c)}_{\text{用 }0.072}
$$

湍流公式是按“从前缘起就是湍流”推的，所以湍流段要用全长减去前段。

**步骤**：① 算 $\mathrm{Re}_L$，小于 $5\times10^5$ 就全是层流；② 由 $\mathrm{Re}_{x_c}$ 求 $x_c$；③ 分别算两段，再相加。

**合成一个公式**（提纲 2 的写法）：把上式除以 $\frac12\rho U^2L$，再用 $\dfrac{x_c}{L}=\dfrac{\mathrm{Re}_c}{\mathrm{Re}_L}$，得

$$
\begin{gathered}
C_D=\frac{0.074}{\mathrm{Re}_L^{1/5}}-\frac{A}{\mathrm{Re}_L}, \\[8pt]
A=0.074\,\mathrm{Re}_c^{4/5}-1.328\,\mathrm{Re}_c^{1/2}
\end{gathered}
$$

$\mathrm{Re}_c=5\times10^5$ 时 $A=1742$。如果用 0.072，$A$ 就是 1670，两个数要配套用。

??? question "例题 9-4　平板在石油中滑动（课上例题）"
    薄平板宽 $B=0.6\ \mathrm m$，长 $L=20\ \mathrm m$，在石油中以 $U=10\ \mathrm{m/s}$ 等速滑动。$\mu=0.0128\ \mathrm{Pa\cdot s}$，$\rho=850\ \mathrm{kg/m^3}$，$\mathrm{Re}_{x_c}=5\times10^5$。求层流段长度和平板单面的摩擦阻力。

    $$
    \begin{gathered}
    \mathrm{Re}_L=\frac{850\times10\times20}{0.0128}=1.33\times10^7>5\times10^5, \\[8pt]
    \text{混合边界层}
    \end{gathered}
    $$

    **① 层流段长度**：

    $$
    x_c=\frac{5\times10^5\times0.0128}{850\times10}=0.753\ \mathrm m
    $$

    **② 层流段阻力**：

    $$
    F_1=\frac12\rho U^2Bx_c\frac{1.328}{\sqrt{\mathrm{Re}_{x_c}}}=36\ \mathrm N
    $$

    **③ 湍流段阻力**：

    $$
    F_2=\frac{0.072}{2}\rho U^2B\left(\frac{L}{\mathrm{Re}_L^{1/5}}-\frac{x_c}{\mathrm{Re}_{x_c}^{1/5}}\right)=1281\ \mathrm N
    $$

    **合计** $F_D=36+1281=1317\ \mathrm N$。平板两面都浸在油里时，再乘 2。

??? question "例题 9-5　空气掠过平板，判断该用哪个公式"
    空气 $\rho=1.2\ \mathrm{kg/m^3}$，$\nu=1.5\times10^{-5}\ \mathrm{m^2/s}$，以 $20\ \mathrm{m/s}$ 流过长 1.5 m、宽 1 m 的平板，$\mathrm{Re}_{x_c}=5\times10^5$。求单面摩擦阻力，并和“全层流”“全湍流”比较。

    $$
    \begin{gathered}
    \mathrm{Re}_L=\frac{20\times1.5}{1.5\times10^{-5}}=2\times10^6>5\times10^5, \\[8pt]
    x_c=\frac{5\times10^5\times1.5\times10^{-5}}{20}=0.375\ \mathrm m
    \end{gathered}
    $$

    动压 $\frac12\rho U^2=240\ \mathrm{Pa}$。

    层流段：

    $$
    F_1=\frac{1.328}{\sqrt{5\times10^5}}\times240\times0.375=0.169\ \mathrm N
    $$

    湍流段：

    $$
    \begin{aligned}
    F_2&=0.072\times240\left[\frac{1.5}{(2\times10^6)^{0.2}}-\frac{0.375}{(5\times10^5)^{0.2}}\right] \\[8pt]
    &=0.954\ \mathrm N
    \end{aligned}
    $$

    合计 **1.12 N**。全按层流算只有 0.338 N，全按湍流算是 1.42 N，混合的结果应当在两者之间，可以用来检查。

### 第九章速记与检验 { #ch9-check }

- 应力张量 9 个分量，**6** 个独立；第一下标是**作用面法线**，第二下标是**力的方向**。
- N-S 方程：不可压、牛顿流体；左边惯性力，右边质量力、压强梯度力、黏性力。
- 理想流体壁面只要求**无穿透**；黏性流体还要求**无滑移**。
- 边界层内黏性力与惯性力**同量级**；压强沿厚度**不变**。
- $\delta>\delta^*>\delta^{**}$。平板层流：5.0、1.721、0.664。
- 分离 = 逆压梯度 + 黏性。平板无压强梯度，不分离，只有摩擦阻力。

??? question "学完检验（先自己做，再展开答案）"
    1. 判断：动量积分方程只适用于层流边界层。
    2. 判断：边界层的外边界是一条流线。
    3. 平板层流边界层，来流速度变为原来的 4 倍，同一位置的 $\delta$ 和总阻力 $F_D$ 各变为几倍？（仍为层流）
    4. 设 $u/U=y/\delta$（直线），用动量积分方程求 $\delta$。
    5. 为什么湍流边界层比层流边界层更不容易分离？

    **答案**：1. 错，层流湍流都适用。2. 错，有流体穿过它。3. $\delta\propto U^{-1/2}$，变为 1/2；$F_D\propto U^{3/2}$，变为 8 倍。4. $\delta^{**}=\delta/6$，$\tau_w=\mu U/\delta$，$\dfrac16\dfrac{\mathrm d\delta}{\mathrm dx}=\dfrac{\nu}{U\delta}$，$\delta=\sqrt{12}\,x/\sqrt{\mathrm{Re}_x}$，$\sqrt{12}=3.46$。5. 湍流掺混把外层的动量带到壁面附近，近壁流体动能更大，更能抵抗逆压。

---

## 第十章 · 激波与膨胀波 { #ch10 }

!!! info "章节概览"
    气流参数突然跳变的那个面叫激波。它非常薄，不用管里面，只要在前后两侧写连续、动量、能量三个方程，就能从波前算到波后。考试以**正激波**为主，**斜激波老师说不要求**。

    **从哪出发**：画一个框包住激波，列质量、动量、能量[三本账](#ch0-cv)；能不能发生，由热力学第二定律说了算。

    **学完要会**：讲清激波怎么形成、为什么没有膨胀激波；推出普朗特方程；已知波前算波后全部参数。

    本章速度用 $V$，下标 1 是波前（上游），2 是波后（下游）。

### 10.1 激波的形成与特征 { #shock-form }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：理解概念，会问答</span></div>

**压缩波**使压强升高，**膨胀波**使压强降低。它们的命运完全不同：

- **压缩波会叠加。** 活塞向前连续推，每推一下发出一道微弱压缩波。前一道波过后气体被压缩、温度升高，声速变大，所以**后一道波跑得更快**，追上前一道。许多微弱压缩波叠在一起，就成了一道很强的**激波**。
- **膨胀波会散开。** 膨胀使温度降低、声速变小，后面的波追不上前面的，越拉越开，所以不会形成“膨胀激波”。

!!! note "老师的比喻：隧道堵车"
    前面的车慢下来，后面的车还在快速往前开，越挤越密，最后堵成一道界限分明的车龙。界面两侧，密度突然不同。

后面的波追上激波后，不会超过它。因为激波前方的气体还没有被压缩，声速低，追上来的波只能一起走。

**正激波的主要特征**（填空、判断）：

- 极薄，约几微米，和分子平均自由程同量级，计算时当成没有厚度的间断面。
- 过程**绝热但不可逆**：内部有强烈的摩擦和导热，机械能转成内能，熵增加。
- 相对于激波，**波前必为超声速，波后必为亚声速**。

| 过正激波 | 变化 |
|---|---|
| $p,\ \rho,\ T$ | **升高** |
| $V,\ \mathrm{Ma}$ | **降低** |
| 总温 $T_0$ | **不变**（绝热） |
| 总压 $p_0$ | **降低**（不可逆） |
| 熵 $s$ | **增加** |
| 临界面积 $A_*$ | **增大** |

### 10.2 正激波前后的参数关系 { #shock-relations }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导、会用公式</span></div>

取一个很薄的[控制体](#ch0-cv)包住激波，列三本账。框极薄，两侧截面积相等，管壁的摩擦和散热都来不及起作用，所以力只有两端的压强，能量没有损失到外面：

$$
\begin{gathered}
\rho_1V_1=\rho_2V_2, \\[8pt]
p_2-p_1=\rho_1V_1^2-\rho_2V_2^2, \\[8pt]
c_pT_1+\frac{V_1^2}{2}=c_pT_2+\frac{V_2^2}{2}=c_pT_0
\end{gathered}
$$

!!! warning "激波前后不能用等熵关系"
    $p_2/p_1\ne(\rho_2/\rho_1)^\gamma$。但在激波**同一侧**，静参数和滞止参数之间仍然可以用等熵公式。

**① 速度关系：普朗特方程**

1. 动量方程两边除以 $\rho_1V_1=\rho_2V_2$，再用 $p/\rho=RT$：

    $$
    V_2-V_1=\frac{p_1}{\rho_1V_1}-\frac{p_2}{\rho_2V_2}=\frac{RT_1}{V_1}-\frac{RT_2}{V_2}
    $$

2. 能量方程给出 $T_1=T_0-\dfrac{V_1^2}{2c_p}$，$T_2=T_0-\dfrac{V_2^2}{2c_p}$，代入：

    $$
    V_2-V_1=RT_0\frac{V_2-V_1}{V_1V_2}+\frac{R}{2c_p}(V_2-V_1)
    $$

3. 约去 $V_2-V_1$（不为零，否则没有激波），用 $c_p=\dfrac{\gamma R}{\gamma-1}$ 整理：

    $$
    V_1V_2=\frac{2\gamma}{\gamma+1}RT_0=\gamma RT_*=c_*^2
    $$

$$
\boxed{V_1V_2=c_*^2\quad\Longleftrightarrow\quad\lambda_1\lambda_2=1}
$$

$\lambda_1>1$ 就必有 $\lambda_2<1$：**超声速气流穿过正激波一定变成亚声速**。

**② 马赫数**：把 $\lambda^2=\dfrac{(\gamma+1)\mathrm{Ma}^2}{2+(\gamma-1)\mathrm{Ma}^2}$ 代入 $\lambda_1^2\lambda_2^2=1$，得

$$
(\gamma+1)^2\mathrm{Ma}_1^2\mathrm{Ma}_2^2=\left[2+(\gamma-1)\mathrm{Ma}_1^2\right]\left[2+(\gamma-1)\mathrm{Ma}_2^2\right]
$$

把含 $\mathrm{Ma}_2^2$ 的项移到一边，用 $(\gamma+1)^2-(\gamma-1)^2=4\gamma$，约去 2：

$$
\mathrm{Ma}_2^2=\frac{2+(\gamma-1)\mathrm{Ma}_1^2}{2\gamma\mathrm{Ma}_1^2-(\gamma-1)}
$$

**③ 密度比**：$\dfrac{\rho_2}{\rho_1}=\dfrac{V_1}{V_2}=\dfrac{V_1^2}{c_*^2}=\lambda_1^2$，所以

$$
\frac{\rho_2}{\rho_1}=\frac{(\gamma+1)\mathrm{Ma}_1^2}{2+(\gamma-1)\mathrm{Ma}_1^2}
$$

$\mathrm{Ma}_1\to\infty$ 时趋于 $\dfrac{\gamma+1}{\gamma-1}$，空气是 **6**。

**④ 压强比**：由动量方程 $\dfrac{p_2}{p_1}=1+\dfrac{\rho_1V_1^2}{p_1}\left(1-\dfrac{V_2}{V_1}\right)$，其中 $\dfrac{\rho_1V_1^2}{p_1}=\dfrac{V_1^2}{RT_1}=\dfrac{\gamma V_1^2}{c_1^2}=\gamma\mathrm{Ma}_1^2$，得

$$
\frac{p_2}{p_1}=\frac{2\gamma}{\gamma+1}\mathrm{Ma}_1^2-\frac{\gamma-1}{\gamma+1}
$$

$p_2/p_1$ 叫**激波强度**，没有上限。$\mathrm{Ma}_1=1$ 时等于 1，激波消失，可用来检查公式有没有记错。

**⑤ 朗肯-于戈尼奥关系**（Rankine-Hugoniot）：③④消去 $\mathrm{Ma}_1$，

$$
\frac{\rho_2}{\rho_1}=\frac{(\gamma+1)\dfrac{p_2}{p_1}+(\gamma-1)}{(\gamma+1)+(\gamma-1)\dfrac{p_2}{p_1}}
$$

它也叫激波绝热线。和等熵线比，压强比趋于无穷时，**激波压缩的密度比最多到 6，等熵压缩可以无限大**。

**⑥ 温度比、总压和熵增**：

$$
\frac{T_2}{T_1}=\frac{p_2/p_1}{\rho_2/\rho_1},\qquad
\Delta s=c_v\ln\left[\frac{p_2}{p_1}\left(\frac{\rho_1}{\rho_2}\right)^\gamma\right]=R\ln\frac{p_{01}}{p_{02}}>0
$$

$\mathrm{Ma}_1>1$ 时 $p_{01}>p_{02}$，熵增加。如果反过来假设 $\mathrm{Ma}_1<1$，会算出 $\Delta s<0$，违反热力学第二定律，所以**膨胀激波不存在**，波前也必须超声速。

<figure markdown="span">
![正激波前后参数比](imgs/10-shock.svg){ width="95%" }
<figcaption>正激波前后参数随波前马赫数的变化（γ = 1.4）</figcaption>
</figure>

$\mathrm{Ma}_1$ 接近 1 的**弱激波**，熵增很小，可以近似当成等熵。

| $\mathrm{Ma}_1$ | $\mathrm{Ma}_2$ | $p_2/p_1$ | $\rho_2/\rho_1$ | $T_2/T_1$ | $p_{02}/p_{01}$ |
|---|---|---|---|---|---|
| 1.5 | 0.701 | 2.458 | 1.862 | 1.320 | 0.930 |
| 2.0 | 0.577 | 4.500 | 2.667 | 1.688 | 0.721 |
| 3.0 | 0.475 | 10.33 | 3.857 | 2.679 | 0.328 |

### 10.3 已知波前求波后 { #shock-calc }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

**固定顺序**：$T_1\to c_1\to\mathrm{Ma}_1\to$ 密度比、压强比 $\to$ 温度比 $\to$ 波后各量。最后用 $V_1V_2=c_*^2$ 检查。这类题[往年两次都考了](#past-calc)。

!!! tip "空气专用的好记写法"
    $\gamma=1.4$ 代进去，分子分母同除以 0.4，三个公式变得很短：

    $$
    \begin{gathered}
    \frac{\rho_2}{\rho_1}=\frac{6\,\mathrm{Ma}_1^2}{5+\mathrm{Ma}_1^2}, \\[8pt]
    \frac{p_2}{p_1}=\frac{7\,\mathrm{Ma}_1^2-1}{6}, \\[8pt]
    \mathrm{Ma}_2^2=\frac{5+\mathrm{Ma}_1^2}{7\,\mathrm{Ma}_1^2-1}
    \end{gathered}
    $$

    令 $\mathrm{Ma}_1=1$，三个都等于 1，说明没有记错。

??? question "例题 10-1　正激波前后参数"
    空气正激波，波前 $p_1=50\ \mathrm{kPa}$，$T_1=250\ \mathrm K$，$\mathrm{Ma}_1=2$。求波后参数、总压损失和熵增。

    **波前**：$c_1=\sqrt{1.4\times287\times250}=316.9\ \mathrm{m/s}$，$V_1=633.9\ \mathrm{m/s}$，$\rho_1=\dfrac{50000}{287\times250}=0.697\ \mathrm{kg/m^3}$。

    **三个比值**：

    $$
    \begin{gathered}
    \frac{\rho_2}{\rho_1}=\frac{2.4\times4}{2+0.4\times4}=2.667, \\[8pt]
    \frac{p_2}{p_1}=\frac{2.8\times4-0.4}{2.4}=4.5, \\[8pt]
    \frac{T_2}{T_1}=\frac{4.5}{2.667}=1.6875
    \end{gathered}
    $$

    **波后**：$p_2=225\ \mathrm{kPa}$，$T_2=421.9\ \mathrm K$，$V_2=\dfrac{633.9}{2.667}=237.7\ \mathrm{m/s}$，

    $$
    \mathrm{Ma}_2=\sqrt{\frac{2+0.4\times4}{2.8\times4-0.4}}=0.577
    $$

    **检查**：$V_1V_2=1.507\times10^5$。$T_0=250\times1.8=450\ \mathrm K$，$c_*^2=\dfrac{2\times1.4}{2.4}\times287\times450=1.507\times10^5$，吻合。

    **总压**：$p_{01}=50\times1.8^{3.5}=391.2\ \mathrm{kPa}$；$p_{02}=225\times\left(\dfrac{450}{421.9}\right)^{3.5}=282.0\ \mathrm{kPa}$，损失约 28%。

    **熵增**：$\Delta s=287\ln\dfrac{391.2}{282.0}=93.9\ \mathrm{J/(kg\cdot K)}>0$。

    对比：等熵压缩到同样的 225 kPa，温度只有 $250\times4.5^{0.2857}=384.2\ \mathrm K$，比激波后的 421.9 K 低，多出来的就是机械能损失变成的热。

**和喷管连起来**：拉瓦尔喷管扩张段内有正激波时，分三段算。喉部到波前等熵；过激波用本章公式；波后到出口又是等熵，但总压换成了 $p_{02}$。完整算例见 [7.7 的例题 7-4](#nozzle-off)。

### 第十章速记与检验 { #ch10-check }

- 激波由**微弱压缩波叠加**而成，绝热、不可逆、极薄。
- 过正激波：$T_0$ 不变，$p_0$ 下降，$s$ 增加，超声速变亚声速。
- 普朗特方程 $\lambda_1\lambda_2=1$。空气密度比上限 **6**，压强比无上限。

??? question "学完检验（先自己做，再展开答案）"
    1. 判断：气流穿过正激波，总温和总压都不变。
    2. 判断：$\mathrm{Ma}_1\to\infty$ 时，波后密度趋于无穷大。
    3. 空气 $\lambda_1=1.6$，求 $\lambda_2$ 和密度比。
    4. 为什么不存在膨胀激波？

    **答案**：1. 错，总温不变，总压下降。2. 错，密度比上限为 6。3. $\lambda_2=1/1.6=0.625$，$\rho_2/\rho_1=\lambda_1^2=2.56$。4. 膨胀波使当地声速减小，后波追不上前波，无法叠加；若存在，熵会减小，违反热力学第二定律。

---

## 提纲 2 的例题与补充 { #outline2 }

!!! info "这一节是什么"
    12 月 29 日复习课后，老师发了 41 页的《期末复习提纲 2》，比 12 月 20 日那份细得多，带 7 道例题。知识点本页前面都讲过，这里只收**例题**和**和本页写法不同的地方**。解答用本页的符号重写过，数值全部重算过。

提纲最后叮嘱把例题独立重做一遍，尤其是五类：**喷管、速度场求 $\varphi$ 和 $\psi$、泊肃叶流量、平板混合边界层、$\mathrm{Ma}=2$ 的正激波**。它还给了三句话：

1. 公式都有假设边界，选公式前先判断流动模型。
2. 证明题考的是守恒思想和推导链条，不要只背结论。
3. 计算题用连续性、能量守恒和雷诺数自己检查。

### 和本页写法不同的地方 { #o2-diff }

答题时写清自己用的是哪一种，前后别混。

| 项目 | 提纲 2 | 本页（课堂讲义） | 怎么换 |
|---|---|---|---|
| 动量损失厚度 | $\theta$ | $\delta^{**}$ | 同一个量 |
| 旋涡强度 | $J=\iint\boldsymbol\omega\cdot\boldsymbol n\,\mathrm dA$，$\Gamma=2J$ | $I=\iint\boldsymbol\Omega\cdot\boldsymbol n\,\mathrm dA$，$\Gamma=I$ | $I=2J$。复习课上用的是 $\Gamma=I$ |
| 绕圆柱的 $\Gamma$ | **逆时针**为正，$\sin\theta_s=+\dfrac{\Gamma}{4\pi RV_\infty}$ | **顺时针**为正，$\sin\theta_s=-\dfrac{\Gamma}{4\pi RV_\infty}$ | 见下面的说明 |
| 布拉修斯变量 | $\eta=y\sqrt{\dfrac{U}{\nu x}}$，$f'''+\dfrac12ff''=0$ | $\eta=y\sqrt{\dfrac{U}{2\nu x}}$，$f'''+ff''=0$ | $\delta,\ \tau_w,\ C_D$ 的结果相同 |
| 湍流平板 $C_D$ | $0.074\,\mathrm{Re}_L^{-1/5}$ | $0.072\,\mathrm{Re}_L^{-1/5}$ | 见 [9.9](#turbulent-bl) |
| 最大流量 | $0.6847\,\dfrac{p_0A_*}{\sqrt{RT_0}}$ | $0.0404\,\dfrac{p_0A_*}{\sqrt{T_0}}$ | $0.6847/\sqrt{287}=0.0404$，同一个式子 |

!!! warning "绕圆柱：环量方向决定滞止点和升力的方向"
    来流向右时：

    - **顺时针**环量：上表面加速，升力**向上**，两个滞止点移到**下**半圆。
    - **逆时针**环量：下表面加速，升力**向下**，两个滞止点移到**上**半圆。

    提纲 2 第 18 页的正文写“两个驻点移向圆柱下方”，括号里又写“位于上半圆柱面”。按它规定的逆时针为正，**括号里的说法才对**。记住一条就不会错：滞止点总在环流与来流**相互抵消**的那一侧，升力指向另一侧。

### 面积比与马赫数 { #area-ratio }

给定 $A/A_*$ 求马赫数，或者反过来，用

$$
\frac{A}{A_*}=\frac{1}{\mathrm{Ma}}\left[\frac{2}{\gamma+1}\left(1+\frac{\gamma-1}{2}\mathrm{Ma}^2\right)\right]^{\frac{\gamma+1}{2(\gamma-1)}}
$$

**来历**：两个截面流量相等，$\rho uA=\rho_*c_*A_*$，所以 $\dfrac{A}{A_*}=\dfrac{\rho_*}{\rho}\cdot\dfrac{c_*}{u}$，再把 $\rho$ 和 $u=\mathrm{Ma}\,c$ 用 $\mathrm{Ma}$ 表示。忘了公式，直接算两处的 $\rho u$ 相除，结果一样。

空气的指数正好是 3：$\dfrac{A}{A_*}=\dfrac{1}{\mathrm{Ma}}\left(\dfrac{1+0.2\mathrm{Ma}^2}{1.2}\right)^3$。常用值：$\mathrm{Ma}=0.8$ 时 1.038，$\mathrm{Ma}=2$ 时 1.6875。

同一个 $A/A_*>1$ 对应**两个**马赫数，一个亚声速、一个超声速，要看截面在喉部上游还是下游。

### 七道例题 { #o2-examples }

先遮住答案自己做。

#### 例 7-1　收缩喷管：校核 { #o2-71 }

大储气罐里的空气 $p_0=0.50\ \mathrm{MPa}$，$T_0=400\ \mathrm K$，经收缩喷管流出，出口面积 $50\ \mathrm{cm^2}$，等熵。(1) 出口 $\mathrm{Ma}_e=0.8$，求出口参数、流量、临界参数和临界面积。(2) 背压降到 0.20 MPa，是否壅塞，流量多少？

??? question "解答"
    **(1)** 从滞止参数往出口算。$1+0.2\times0.8^2=1.128$：

    $$
    \begin{gathered}
    T_e=\frac{400}{1.128}=354.6\ \mathrm K,\\[8pt]
    p_e=\frac{500}{1.128^{3.5}}=328.0\ \mathrm{kPa},\\[8pt]
    \rho_e=\frac{p_e}{RT_e}=3.22\ \mathrm{kg/m^3},\\[8pt]
    c_e=\sqrt{\gamma RT_e}=377.5\ \mathrm{m/s},\\[8pt]
    u_e=0.8c_e=302.0\ \mathrm{m/s},\\[8pt]
    Q_m=\rho_eu_eA_e=4.87\ \mathrm{kg/s}
    \end{gathered}
    $$

    临界参数 $T_*=0.8333\times400=333.3\ \mathrm K$，$p_*=0.5283\times500=264.1\ \mathrm{kPa}$。$\mathrm{Ma}=0.8$ 时 $A_e/A_*=1.038$，所以 $A_*=48.2\ \mathrm{cm^2}$。它比出口小，说明管里没有真实的临界截面，这只是一个折算值。

    **(2)** $p_b=200\ \mathrm{kPa}<p_*=264.1\ \mathrm{kPa}$，**壅塞**。出口 $\mathrm{Ma}=1$，$p_e=p_*$，此时出口就是临界截面：

    $$
    Q_{m,\max}=0.6847\times\frac{5\times10^5\times5\times10^{-3}}{\sqrt{287\times400}}=5.05\ \mathrm{kg/s}
    $$

    **易错**：壅塞以后不能再用 $\mathrm{Ma}_e=0.8$ 那组参数算流量。

#### 例 7-2　拉瓦尔喷管：设计 { #o2-72 }

气体按空气计，$p_0=0.80\ \mathrm{MPa}$，$T_0=500\ \mathrm K$，要求流量 $2.0\ \mathrm{kg/s}$，出口 $\mathrm{Ma}_e=2.0$，完全膨胀。求喉部面积、出口面积、出口速度和设计背压。

??? question "解答"
    **喉部**是临界截面：

    $$
    \begin{gathered}
    T_*=416.7\ \mathrm K,\quad p_*=422.6\ \mathrm{kPa},\\[8pt]
    \rho_*=3.53\ \mathrm{kg/m^3},\quad c_*=409.2\ \mathrm{m/s},\\[8pt]
    A_*=\frac{Q_m}{\rho_*c_*}=13.8\ \mathrm{cm^2}
    \end{gathered}
    $$

    **出口**，$1+0.2\times2^2=1.8$：

    $$
    \begin{gathered}
    T_e=277.8\ \mathrm K,\quad p_e=102.2\ \mathrm{kPa},\\[8pt]
    \rho_e=1.28\ \mathrm{kg/m^3},\quad u_e=2c_e=668\ \mathrm{m/s},\\[8pt]
    A_e=\frac{Q_m}{\rho_eu_e}=23.3\ \mathrm{cm^2}
    \end{gathered}
    $$

    **检查**：$A_e/A_*=23.3/13.8=1.69$，和 $\mathrm{Ma}=2$ 的面积比 1.6875 一致。

    完全膨胀时设计背压等于出口压强，约 102 kPa。实际背压明显高于它时，扩张段里可能出现正激波，要分段算，见[例题 7-4](#nozzle-off)。

#### 例 8-1　速度场的综合判断 { #o2-81 }

$u=x^2-y^2,\ v=-2xy$。(1) 是否满足不可压连续性？(2) 是否有旋？(3) 求 $\varphi$ 和 $\psi$，验证柯西-黎曼条件。(4) 求沿 $x^2+y^2=a^2$ 的环量。

??? question "解答"
    **(1)** $\dfrac{\partial u}{\partial x}+\dfrac{\partial v}{\partial y}=2x-2x=0$，满足，$\psi$ 存在。

    **(2)** $\omega_z=\dfrac12\left(\dfrac{\partial v}{\partial x}-\dfrac{\partial u}{\partial y}\right)$，代入得 $\dfrac12(-2y+2y)=0$，无旋，$\varphi$ 存在。

    **(3)** $\dfrac{\partial\varphi}{\partial x}=x^2-y^2$ 对 $x$ 积分，得 $\varphi=\dfrac{x^3}{3}-xy^2+f(y)$。再由 $\dfrac{\partial\varphi}{\partial y}=v$ 得 $f'(y)=0$。

    $\dfrac{\partial\psi}{\partial y}=x^2-y^2$ 对 $y$ 积分，得 $\psi=x^2y-\dfrac{y^3}{3}+g(x)$。再由 $-\dfrac{\partial\psi}{\partial x}=v$ 得 $g'(x)=0$。

    $$
    \varphi=\frac{x^3}{3}-xy^2+C_1,\qquad \psi=x^2y-\frac{y^3}{3}+C_2
    $$

    验证：$\dfrac{\partial\varphi}{\partial x}=\dfrac{\partial\psi}{\partial y}=x^2-y^2$，$\dfrac{\partial\varphi}{\partial y}=-\dfrac{\partial\psi}{\partial x}=-2xy$。

    **(4)** 圆内处处无旋又没有奇点，由斯托克斯定理 $\Gamma=0$。

    **对比**：$u=-y,\ v=x$ 是整体旋转。它不可压，有 $\psi=-\dfrac{x^2+y^2}{2}$；但 $\omega_z=1\ne0$，没有 $\varphi$，环量 $\Gamma=2\omega_z\cdot\pi a^2=2\pi a^2$。**不可压管 $\psi$，无旋管 $\varphi$，两件事互不相干。**

#### 例 8-2　有环量绕圆柱 { #o2-82 }

直径 1.0 m 的圆柱，来流 10 m/s，环量大小 $10\ \mathrm{m^2/s}$。求在水（$1000\ \mathrm{kg/m^3}$）和空气（$1.225\ \mathrm{kg/m^3}$）中单位长度的升力、滞止点位置和临界环量。

??? question "解答"
    $R=0.5\ \mathrm m$。

    **升力** $\rho V_\infty\Gamma$：水中 $1000\times10\times10=100\ \mathrm{kN/m}$；空气中 $1.225\times10\times10=122.5\ \mathrm{N/m}$。两者之比就是密度比 816。

    **滞止点**：

    $$
    |\sin\theta_s|=\frac{\Gamma}{4\pi RV_\infty}=\frac{10}{62.8}=0.159
    $$

    偏离水平线 $9.16^\circ$。环量**顺时针**时在下半圆，$\theta_s=-9.16^\circ$ 和 $189.16^\circ$，升力向上；**逆时针**时在上半圆，$\theta_s=9.16^\circ$ 和 $170.84^\circ$，升力向下。题目没说方向，要自己先规定。

    **临界环量** $4\pi RV_\infty=62.8\ \mathrm{m^2/s}$。现在的环量小于它，所以有两个滞止点，都在圆柱表面。

#### 例 9-1　两固定平板间的润滑油 { #o2-91 }

间距 $h=1.0\ \mathrm{mm}$，$\mu=0.10\ \mathrm{Pa\cdot s}$，$\rho=900\ \mathrm{kg/m^3}$，长 0.20 m 上压降 0.50 MPa。求最大速度、平均速度、单位宽度流量、壁面切应力，并校核流态。

??? question "解答"
    $G=-\dfrac{\mathrm dp}{\mathrm dx}=\dfrac{5\times10^5}{0.20}=2.5\times10^6\ \mathrm{Pa/m}$。

    $$
    \begin{gathered}
    u_{\max}=\frac{Gh^2}{8\mu}=3.125\ \mathrm{m/s},\\[8pt]
    \bar u=\frac23u_{\max}=2.083\ \mathrm{m/s},\\[8pt]
    Q=\bar uh=2.083\times10^{-3}\ \mathrm{m^2/s},\\[8pt]
    \tau_w=\frac{Gh}{2}=1250\ \mathrm{Pa},\\[8pt]
    \mathrm{Re}=\frac{\rho\bar uh}{\mu}=18.75
    \end{gathered}
    $$

    雷诺数很小，层流假设成立。**最后一定要校核这一步**，前面的公式只对层流有效。

    **再问一步**：上板同时以 2 m/s 运动，下壁速度梯度是 $\dfrac Uh+\dfrac{Gh}{2\mu}$，即 $2000+12500=14500\ \mathrm{s^{-1}}>0$，不会倒流。只有逆压梯度足够强，把它变成负数，才会出现回流。

#### 例 9-2、9-3　平板：全层流与混合边界层 { #o2-92 }

空气 $\rho=1.2\ \mathrm{kg/m^3}$，$\nu=1.5\times10^{-5}\ \mathrm{m^2/s}$，以 20 m/s 流过长 1.0 m、宽 0.5 m 的光滑平板。(1) 先按全层流，求末端 $\delta,\ \delta^*,\ \delta^{**}$、壁面切应力和单面阻力，判断假设是否合理。(2) 取 $\mathrm{Re}_c=5\times10^5$，求转捩位置和混合边界层的单面阻力。

??? question "解答"
    **(1)** $\mathrm{Re}_L=\dfrac{20\times1}{1.5\times10^{-5}}=1.33\times10^6$，$\sqrt{\mathrm{Re}_L}=1155$。

    $$
    \begin{gathered}
    \delta=4.33\ \mathrm{mm},\quad \delta^*=1.49\ \mathrm{mm},\quad \delta^{**}=0.575\ \mathrm{mm},\\[8pt]
    \tau_w(L)=0.332\frac{\rho U^2}{\sqrt{\mathrm{Re}_L}}=0.138\ \mathrm{Pa},\\[8pt]
    C_D=\frac{1.328}{1155}=1.15\times10^{-3},\\[8pt]
    F_D=\tfrac12\rho U^2\,bL\,C_D=240\times0.5\times1.15\times10^{-3}=0.138\ \mathrm N
    \end{gathered}
    $$

    $\mathrm{Re}_L>5\times10^5$，后段已经是湍流，全层流**不合理**，结果偏小。

    **(2)** $x_c=\dfrac{5\times10^5\times1.5\times10^{-5}}{20}=0.375\ \mathrm m$。

    $$
    C_D=\frac{0.074}{(1.33\times10^6)^{0.2}}-\frac{1742}{1.33\times10^6}=3.10\times10^{-3}
    $$

    $F_D=240\times0.5\,C_D=0.372\ \mathrm N$。用课堂讲义的 0.072 分段算是 0.364 N，都可以。

    | 假设 | $F_D$ |
    |---|---|
    | 全层流 | 0.138 N，偏低 |
    | 混合 | **0.372 N** |
    | 全湍流 | 0.529 N，偏高 |

!!! warning "提纲 2 第 32 页的一句说明不对"
    它说 $F_D\approx\tau_w(L)\,bL$。实际上 $\tau_w(L)\,bL=0.138\times0.5=0.069\ \mathrm N$，只有阻力的**一半**。平均切应力是末端的 2 倍，这里面积又恰好是 $0.5\ \mathrm{m^2}$，$2\times0.5=1$，所以 0.138 Pa 和 0.138 N 数字碰巧一样。算总阻力要用 $C_D$，或者用 $2\tau_w(L)\,bL$。

#### 例 10-1　Ma = 2 的正激波 { #o2-101 }

空气，波前 $\mathrm{Ma}_1=2.0$，$p_1=0.10\ \mathrm{MPa}$，$T_1=300\ \mathrm K$。求波后参数、总压比和熵增，并用普朗特方程检查。

??? question "解答"
    $$
    \begin{gathered}
    \mathrm{Ma}_2^2=\frac{2+0.4\times4}{2.8\times4-0.4}=\frac13,\quad \mathrm{Ma}_2=0.577,\\[8pt]
    \frac{p_2}{p_1}=\frac{2.8\times4-0.4}{2.4}=4.5,\quad p_2=450\ \mathrm{kPa},\\[8pt]
    \frac{\rho_2}{\rho_1}=\frac{2.4\times4}{2+0.4\times4}=2.667,\\[8pt]
    \frac{T_2}{T_1}=\frac{4.5}{2.667}=1.6875,\quad T_2=506.3\ \mathrm K
    \end{gathered}
    $$

    $\rho_1=1.161$，$\rho_2=3.10\ \mathrm{kg/m^3}$。$c_1=347.2$，$V_1=694.4$，$V_2=V_1/2.667=260.4\ \mathrm{m/s}$。

    **总压比**（总压恢复系数）：波前、波后各自用等熵关系，中间用激波的压强比连起来。

    $$
    \frac{p_{02}}{p_{01}}=\frac{(1+0.2/3)^{3.5}\times4.5}{1.8^{3.5}}=\frac{1.253\times4.5}{7.824}=0.721
    $$

    损失约 28%。熵增 $\Delta s=R\ln\dfrac{p_{01}}{p_{02}}$，代入得 $287\ln\dfrac{1}{0.721}=93.9\ \mathrm{J/(kg\cdot K)}$。

    **检查**：$T_0=300\times1.8=540\ \mathrm K$，$c_*^2=\dfrac{2\gamma RT_0}{\gamma+1}=1.808\times10^5$，$V_1V_2=694.4\times260.4=1.808\times10^5$，相等。

    提纲 2 第 38 页把 $(1+0.2/3)^{3.5}$ 写成 1.111，应为 **1.253**；它最后的 0.721 是对的。

---

## 往年回忆卷与解答 { #past-exams }

!!! info "怎么用这一节"
    来自 CC98 上 2024–2025、2025–2026 两个秋冬学期俞老师班的回忆卷，题目由考过的同学凭记忆写下，有缺漏。**答案是我写的，不是官方答案。**

    两年的结构完全一样，大题只换了数字。先自己做，再展开答案。

| 部分 | 分值 | 2024–2025 | 2025–2026 |
|---|---|---|---|
| 选择 5 道 | 每题 2 分 | 涡线、升力、正压、微弱扰动、斯托克斯假设 | 无旋、柯西-黎曼、位移厚度、非牛顿流体、激波马赫数 |
| 判断并解释 5 道 | 每题 6 分 | 涡管、三种厚度、绕圆柱组成、开尔文条件、层流湍流阻力 | 斯托克斯定理、边界层分离、绕圆柱组成、层流湍流阻力、拉普拉斯方程 |
| 简答 1 道 | 分值未回忆 | 弧圈球 | 香蕉球，加问月球上会不会发生 |
| 证明 2 道 | 分值未回忆 | 连续且有势；环量 $2\pi aR^2$ | 连续且有势；环量 $3\pi aR^2$ |
| 计算 2 道 | 分值未回忆 | 动量积分求边界层；正激波 | 同左，换数字 |

!!! key-point "从回忆卷看出来的"
    1. **判断题占 30 分，而且要写理由。** 只写对错拿不全分，考过的同学也说这是全卷最难的地方。
    2. **两年重复出现的**：绕圆柱由哪几种流动组成、层流与湍流阻力谁大、旋转球、给速度场证明有势、求环量、动量积分、正激波。这几样先练熟。
    3. **今年会有变化。** 提纲列的题型是填空、判断、证明、问答、简算、综合，复习课又提到选择题。[喷管变工况](#nozzle-off)两份回忆卷里都没有，但今年课上说“基本上一定会考”，不能因为往年没考就跳过。

### 选择题

??? question "2024–2025　选择 1–5"
    1. **涡线上各点的切线方向就是（　）的方向。** 涡量（也就是旋转角速度 $\boldsymbol\omega$ 的方向）。见 [8.4](#vortex-tube)。
    2. **绕圆柱有环量流动的升力大小与哪个无关？** 选项里有环量、密度、来流速度，这三个都有关，因为 $F_y=\rho V_\infty\Gamma$。剩下那个选项没人记得。公式里不出现的量，比如圆柱半径，在 $\Gamma$ 给定时就无关。
    3. **正压流体是指（　）。** 密度只是压强的函数，因此压强梯度与密度梯度方向一致，等压面与等密度面重合。见 [8.5](#kelvin)。
    4. **气流微小扰动，忽略黏性，可以看作（　）过程。** 等熵：来不及换热，又没有摩擦。见 [7.3](#sound)。
    5. **哪个不是斯托克斯的三个假设之一？** 不可压缩。三个假设是线性关系、各向同性、静止时正应力等于静压强。见 [9.2](#constitutive)。

??? question "2025–2026　选择 1–5"
    1. **关于无旋运动，正确的是（　）。** $\nabla\times\boldsymbol V=0$。“无旋运动的流体没有运动”是错的。
    2. **不可压缩流体势函数与流函数满足的关系。** 柯西-黎曼条件，见 [8.6](#cr)。
    3. **位移厚度的物理意义。** 对应**质量（流量）**的损失；动量损失厚度才对应动量。见 [9.5](#thickness)。
    4. **不满足广义牛顿内摩擦定律的流体。** 非牛顿流体。
    5. **正激波前后马赫数的关系。** $\mathrm{Ma}_1>1$，$\mathrm{Ma}_2<1$。

### 判断并解释

写法建议：**先写对或错，再写依据的公式或定理，最后把错的地方改正**。

??? question "2024–2025　判断 6–10"
    **6. 涡管强度守恒说明，截面积越小，旋转角速度越小。**　**错。** 同一涡管各截面旋涡强度相等，$2\omega_1A_1=2\omega_2A_2$，截面越小，角速度越**大**。

    **7. 位移厚度比边界层厚度小，比动量损失厚度大。**　**对。** 边界层内 $0<u/U<1$，所以 $\dfrac uU\left(1-\dfrac uU\right)<1-\dfrac uU<1$，积分后 $\delta^{**}<\delta^*<\delta$。例如 1/7 次方分布，$\delta^*=\delta/8$，$\delta^{**}=7\delta/72$。

    **8. 绕圆柱有环量流动，由沿 $x$ 轴正向的均匀流、同方向的偶极流和逆时针的点涡组成。**　**错。** 偶极流的方向应与来流**相反**，沿 $x$ 轴负向（由汇指向源，源在迎流一侧）。同向叠加得不到封闭的圆柱。点涡顺时针时升力向上；逆时针也能构成有环量绕流，只是升力向下。

    **9. 理想流体定常流动是开尔文定理成立的必要条件。**　**错。** 条件是理想流体、正压、质量力有势，**不要求定常**。

    **10. 雷诺数相同、平板相同，湍流和层流哪个摩擦阻力大？**　**湍流大。** 湍流掺混强，速度分布更饱满，壁面速度梯度大，$\tau_w$ 大。公式上层流 $C_D=1.328\,\mathrm{Re}_L^{-1/2}$，湍流 $C_D=0.072\,\mathrm{Re}_L^{-1/5}$，例如 $\mathrm{Re}_L=10^6$ 时分别为 0.0013 和 0.0045。

??? question "2025–2026　判断 6–10"
    **6. 由斯托克斯定理，沿任意封闭曲线的速度环量，等于它所包围的旋涡强度。**　**对。** $\Gamma=\oint\boldsymbol V\cdot\mathrm d\boldsymbol s=\iint(\nabla\times\boldsymbol V)\cdot\boldsymbol n\,\mathrm dA=I$。解释时补上前提：曲线能围成一个面，面上速度连续可微。如果里面有固体或奇点（如点涡中心），要把内边界的环量也算进去。原题措辞记不全，把前提写出来最稳妥。

    **7. 湍流边界层会发生分离，层流边界层不会分离。**　**错。** 只要有逆压梯度和黏性，两种都会分离。而且层流近壁流体动能小，**更容易**分离；湍流掺混把外层动量带到壁面，分离点更靠后。

    **8. 绕圆柱有环量流动，由沿 $x$ 轴正向的均匀流、沿 $x$ 轴负向的偶极流和顺时针的点涡组成。**　**对。** 前两项叠加得到无环量绕圆柱，零流线是圆 $R=\sqrt{M/2\pi V_\infty}$；点涡的流线是同心圆，叠加后圆柱表面仍是流线。

    另一位同学回忆的是“$x$ 轴负向的直线流、正向的偶极流、逆时针点涡”，偶极流仍与来流相反，**也对**。判断关键只看一条：**偶极流与来流是不是反向**。

    **9. 同样雷诺数、同样平板，层流与湍流阻力比较。**　湍流大，理由同上一年第 10 题。

    **10. 不可压缩平面势流，势函数和流函数都满足拉普拉斯方程。**　**对。** 把 $\boldsymbol V=\nabla\varphi$ 代入连续方程 $\nabla\cdot\boldsymbol V=0$，得 $\nabla^2\varphi=0$；把 $u=\dfrac{\partial\psi}{\partial y},\ v=-\dfrac{\partial\psi}{\partial x}$ 代入无旋条件 $\dfrac{\partial v}{\partial x}-\dfrac{\partial u}{\partial y}=0$，得 $\nabla^2\psi=0$。一个靠不可压，一个靠无旋。

### 简答：香蕉球 { #banana }

**题目**：足球运动员踢出的香蕉球。(1) 用流体力学解释这种现象，最好画图；(2) 如果场地在月球，还会发生吗？为什么？

??? question "参考答案"
    **(1)** 这是**马格努斯效应**。

    - 站在球上看，空气以球速迎面流来。球在飞行中**自转**，由于空气有黏性，球带动周围空气一起转，形成环量 $\Gamma$。
    - 一侧的环流与来流**同向**，速度叠加变大；另一侧**反向**，速度变小。
    - 由伯努利方程，速度大的一侧压强小，速度小的一侧压强大，产生指向高速侧的侧向力。
    - 单位长度柱体的升力为 $\rho V_\infty\Gamma$（库塔-茹科夫斯基定理），球的情形定性相同。这个力始终垂直于运动方向，所以轨迹弯曲。

    **画图要点**：画一个圆，左边画来流箭头，圆上画转向；流线在同向一侧画密、标“速度大、压强小”，另一侧画疏、标“速度小、压强大”；力的箭头由疏指向密。

    **(2)** **不会。** 月球表面几乎没有大气，$\rho\approx0$，没有空气绕流，也就没有环量和压差，$\rho V_\infty\Gamma\approx0$。球即使自转，也只受月球引力，走抛物线，不会侧向拐弯。

### 证明题 { #past-proofs }

??? question "12. 给出平面速度场，证明满足连续性方程、流动有势"
    回忆卷没有记下具体表达式，方法是固定的，拿 $u=x^2-y^2+x$，$v=-(2xy+y)$ 演示。

    **① 连续性方程**：

    $$
    \frac{\partial u}{\partial x}+\frac{\partial v}{\partial y}=(2x+1)+(-2x-1)=0
    $$

    满足不可压缩连续性方程。

    **② 有势**：

    $$
    \omega_z=\frac12\left(\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y}\right)=\frac12\left[-2y-(-2y)\right]=0
    $$

    无旋，所以有势。

    **③ 如果还要求 $\varphi$**：由 $\dfrac{\partial\varphi}{\partial x}=u$ 积分得 $\varphi=\dfrac{x^3}{3}-xy^2+\dfrac{x^2}{2}+g(y)$。再由 $\dfrac{\partial\varphi}{\partial y}=-2xy+g'(y)=-2xy-y$，得 $g=-\dfrac{y^2}{2}$。所以

    $$
    \varphi=\frac{x^3}{3}-xy^2+\frac{x^2-y^2}{2}
    $$

??? question "13. 证明 xOy 平面上半径为 R 的圆周，速度环量是 3πaR²"
    2025–2026 的速度场为

    $$
    \boldsymbol V=-2ay\,\boldsymbol i+ax\,\boldsymbol j+\sqrt{b-2a(x^2+y^2)}\,\boldsymbol k
    $$

    **思路**：第三项看着吓人，其实用不上。圆周在 $xOy$ 平面内，$\mathrm dz=0$，$z$ 方向的速度对环量没有贡献。

    **方法一，直接积分**：$x=R\cos\theta$，$y=R\sin\theta$，$\mathrm dx=-R\sin\theta\,\mathrm d\theta$，$\mathrm dy=R\cos\theta\,\mathrm d\theta$：

    $$
    \begin{aligned}
    \Gamma&=\oint u\,\mathrm dx+v\,\mathrm dy \\[8pt]
    &=\int_0^{2\pi}\left(2aR^2\sin^2\theta+aR^2\cos^2\theta\right)\mathrm d\theta \\[8pt]
    &=2\pi aR^2+\pi aR^2=3\pi aR^2
    \end{aligned}
    $$

    **方法二，斯托克斯定理**：圆面的法线是 $\boldsymbol k$，只需要涡量的 $z$ 分量

    $$
    \begin{gathered}
    \Omega_z=\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y}=a-(-2a)=3a, \\[8pt]
    \Gamma=3a\cdot\pi R^2=3\pi aR^2\qquad\blacksquare
    \end{gathered}
    $$

    **2024–2025 的版本**答案是 $2\pi aR^2$，对应 $u=-ay$，$v=ax$，涡量 $\Omega_z=2a$，做法一样。

### 计算题 { #past-calc }

??? question "14. 动量积分方程求平板层流边界层（2024–2025，教材习题 8-13）"
    设 $\dfrac uU=2\dfrac y\delta-\left(\dfrac y\delta\right)^2$，求 (1) 边界层厚度；(2) 壁面切应力；(3) 摩擦阻力系数。

    令 $\eta=y/\delta$。

    **① 动量损失厚度**：

    $$
    \begin{aligned}
    \delta^{**}&=\delta\int_0^1(2\eta-\eta^2)(1-2\eta+\eta^2)\,\mathrm d\eta \\[8pt]
    &=\delta\int_0^1(2\eta-5\eta^2+4\eta^3-\eta^4)\,\mathrm d\eta \\[8pt]
    &=\frac{2}{15}\delta
    \end{aligned}
    $$

    **② 用 $\delta$ 表示的壁面切应力**：

    $$
    \tau_w=\mu\left.\frac{\partial u}{\partial y}\right|_{y=0}=\frac{2\mu U}{\delta}
    $$

    **③ 代入平板动量积分方程** $\dfrac{\mathrm d\delta^{**}}{\mathrm dx}=\dfrac{\tau_w}{\rho U^2}$：

    $$
    \frac{2}{15}\frac{\mathrm d\delta}{\mathrm dx}=\frac{2\nu}{U\delta}\ \Rightarrow\ \delta\,\mathrm d\delta=\frac{15\nu}{U}\mathrm dx
    $$

    由 $x=0,\ \delta=0$ 积分得 $\delta^2=30\,\nu x/U$，

    $$
    \boxed{\delta=\sqrt{30}\sqrt{\frac{\nu x}{U}}=\frac{5.48\,x}{\sqrt{\mathrm{Re}_x}}}
    $$

    **④ 回代求切应力**：

    $$
    \boxed{\tau_w=\frac{2\mu U}{\delta}=0.365\frac{\rho U^2}{\sqrt{\mathrm{Re}_x}}}
    $$

    **⑤ 阻力系数**：

    $$
    \begin{gathered}
    F_D=\int_0^L\tau_w\,\mathrm dx=0.730\frac{\rho U^2L}{\sqrt{\mathrm{Re}_L}}, \\[8pt]
    \boxed{C_D=\frac{F_D}{\frac12\rho U^2L}=\frac{1.46}{\sqrt{\mathrm{Re}_L}}}
    \end{gathered}
    $$

    如果问的是局部系数，$C_f=\dfrac{\tau_w}{\frac12\rho U^2}=\dfrac{0.730}{\sqrt{\mathrm{Re}_x}}$。两个都写上最保险。

    **2025–2026** 换了一个速度分布，回忆不完整，有同学记作 $3(y/\delta)-2(y/\delta)^{\cdots}$。题目还给了一个形式复杂的方程，和动量积分方程等价：

    $$
    \tau_w=\rho\frac{\mathrm d}{\mathrm dx}\int_0^\delta u(U-u)\,\mathrm dy
    $$

    看到它不用慌，右边的积分就是 $U^2\delta^{**}$，照上面五步做。

!!! tip "自己检查这类题的万能公式"
    先算出两个数：$\delta^{**}=\alpha\,\delta$，$\tau_w=\beta\,\dfrac{\mu U}{\delta}$。那么一定有

    $$
    \begin{gathered}
    \delta=\sqrt{\frac{2\beta}{\alpha}}\,\frac{x}{\sqrt{\mathrm{Re}_x}}, \\[8pt]
    \tau_w=\sqrt{\frac{\alpha\beta}{2}}\,\frac{\rho U^2}{\sqrt{\mathrm{Re}_x}}, \\[8pt]
    C_D=\frac{2\sqrt{2\alpha\beta}}{\sqrt{\mathrm{Re}_L}}
    \end{gathered}
    $$

    | 速度分布 | $\alpha$ | $\beta$ | $\delta$ 系数 | $\tau_w$ 系数 | $C_D$ 系数 |
    |---|---|---|---|---|---|
    | $\eta$ | $1/6$ | 1 | 3.46 | 0.289 | 1.155 |
    | $2\eta-\eta^2$ | $2/15$ | 2 | 5.48 | 0.365 | 1.461 |
    | $\frac32\eta-\frac12\eta^3$ | $39/280$ | $3/2$ | 4.64 | 0.323 | 1.293 |
    | $\sin\frac{\pi\eta}{2}$ | $\frac{4-\pi}{2\pi}$ | $\pi/2$ | 4.80 | 0.328 | 1.310 |

    考试要写过程，这个只用来核对结果。$C_D$ 系数算出来应该在 1.2 到 1.5 之间，差太多就是算错了。

??? question "15. 正激波（2025–2026，已知马赫数）"
    波前 $\mathrm{Ma}_1=2.5$，$T_1=300\ \mathrm K$（另一位同学记得还给了 $p_1=100\ \mathrm{kPa}$），$\gamma=1.4$，$R=287\ \mathrm{J/(kg\cdot K)}$。求 (1) 压强比；(2) 波后温度；(3) 波后马赫数。

    $$
    \frac{p_2}{p_1}=\frac{2\times1.4\times2.5^2-0.4}{2.4}=7.125
    $$

    $$
    \begin{gathered}
    \frac{\rho_2}{\rho_1}=\frac{2.4\times2.5^2}{2+0.4\times2.5^2}=3.333, \\[8pt]
    T_2=300\times\frac{7.125}{3.333}=641\ \mathrm K
    \end{gathered}
    $$

    $$
    \mathrm{Ma}_2=\sqrt{\frac{2+0.4\times2.5^2}{2.8\times2.5^2-0.4}}=0.513
    $$

    三问都用不到 $p_1$；若问波后压强，$p_2=712.5\ \mathrm{kPa}$。

??? question "15. 正激波（2024–2025，激波在静止空气中传播）"
    激波以 $500\ \mathrm{m/s}$ 在静止空气中传播，空气 $t=25\,^\circ\mathrm C$，$p=1.01\times10^5\ \mathrm{Pa}$。求激波后的速度、温度和马赫数。

    **关键一步：换坐标系。** 激波公式只对**静止的激波**成立。站在激波上看，前方静止的空气以 $V_1=500\ \mathrm{m/s}$ 迎面流来。

    **波前**：$T_1=298\ \mathrm K$，$c_1=\sqrt{1.4\times287\times298}=346.0\ \mathrm{m/s}$，$\mathrm{Ma}_1=\dfrac{500}{346.0}=1.445$。

    **比值**：

    $$
    \begin{gathered}
    \frac{\rho_2}{\rho_1}=\frac{2.4\times1.445^2}{2+0.4\times1.445^2}=1.767, \\[8pt]
    \frac{p_2}{p_1}=\frac{2.8\times1.445^2-0.4}{2.4}=2.269, \\[8pt]
    \frac{T_2}{T_1}=\frac{2.269}{1.767}=1.284
    \end{gathered}
    $$

    **波后**：$T_2=298\times1.284=382.6\ \mathrm K$，$c_2=392.1\ \mathrm{m/s}$。

    | | 相对激波 | 相对地面 |
    |---|---|---|
    | 速度 | $V_2=500/1.767=282.9\ \mathrm{m/s}$ | $500-282.9=217.1\ \mathrm{m/s}$，与激波同向 |
    | 马赫数 | $\mathrm{Ma}_2=0.722$ | $217.1/392.1=0.554$ |

    **温度与坐标系无关，速度和马赫数有关。** 题目说“静止空气中”，问的速度多半是相对地面的 217.1 m/s。答题时写明是相对谁的速度，两个都给出来最稳。回忆的题面不完整，如果原题是气流以 500 m/s 穿过静止激波，就取左边一列。

---

## 判断题与填空题专练 { #drill }

往年判断题占 30 分，要写理由。下面的题是我照[两年的考法](#past-exams)配的，往年原题不重复收。先遮住答案，**自己把理由写成两句话**，再对照。

!!! tip "判断题的理由怎么写"
    三步：① 写“对”或“错”；② 写出依据的公式、定理或条件；③ 如果错，指出错在哪个词，并改成正确的说法。

    例：“超声速气流要减速，截面应当扩张。” **错。** 由 $\dfrac{\mathrm dA}{A}=(\mathrm{Ma}^2-1)\dfrac{\mathrm du}{u}$，$\mathrm{Ma}>1$ 且 $\mathrm du<0$ 时 $\mathrm dA<0$，应当**收缩**。

??? question "第七、十章　判断 10 道"
    1. 声速是流体的固有常数，同一种气体处处相同。
    2. 喷管的喉部一定是声速，声速一定出现在喉部。
    3. 背压越低，收缩喷管的流量越大。
    4. 收缩喷管出口压强总等于背压。
    5. 有摩擦的绝热流动中，滞止温度不变。
    6. 拉瓦尔喷管出现正激波后，流量会减小。
    7. 正激波前后可以用 $p/\rho^\gamma=C$ 联系。
    8. 气流穿过正激波，马赫数从大于 1 变为小于 1，静温也降低。
    9. 波前马赫数越大，波后马赫数也越大。
    10. 膨胀波也能叠加成激波。

    **答案**

    1. **错。** $c=\sqrt{\gamma RT}$ 随当地温度变，流场各点温度不同，声速就不同。
    2. **错。** 前半句错：背压较高时全程亚声速。后半句对等熵变截面流动成立，$\mathrm{Ma}=1$ 时必有 $\mathrm dA=0$。
    3. **错。** 只在 $p_b>p_*$ 时成立；$p_b\le p_*$ 后壅塞，流量不变。
    4. **错。** $p_b<p_*$ 时出口压强停在 $p_*$，高于背压。
    5. **对。** 能量方程 $c_pT+u^2/2=c_pT_0$ 只要求绝热。摩擦使 $p_0$ 下降，$T_0$ 不变。
    6. **错。** 激波在喉部下游，喉部仍是声速，流量由 $p_0,T_0,A_t$ 决定，保持最大值不变。
    7. **错。** 激波不可逆，熵增加，$p/\rho^\gamma$ 变大。
    8. **错。** 马赫数的说法对，但静温**升高**，动能转成了内能。
    9. **错。** $\lambda_2=1/\lambda_1$，波前越快，波后马赫数越**小**，下限约 0.378。
    10. **错。** 膨胀使声速减小，后波追不上前波；而且膨胀激波会使熵减小，违反热力学第二定律。

??? question "第八章　判断 12 道"
    1. 流线是直线的流动一定无旋。
    2. 不可压流动中，线变形率 $\varepsilon_x$ 处处为零。
    3. 有势流动一定是不可压流动。
    4. 黏性流体的平面不可压流动没有流函数。
    5. 一条封闭曲线上环量为零，曲线内一定处处无旋。
    6. 涡管可以在流体内部终止。
    7. 涡管强度守恒只对理想流体成立。
    8. 正压流体就是密度为常数的流体。
    9. 两条流线靠得越近，速度越大。
    10. 均匀流绕圆柱，圆柱越大，表面最大速度越大。
    11. 有环量绕圆柱时，前后压强仍然对称，所以没有阻力。
    12. 环量足够大时，圆柱表面没有滞止点。

    **答案**

    1. **错。** $u=ky,\ v=0$ 流线是直线，$\omega_z=-k/2\ne0$。
    2. **错。** 为零的是三个方向之和 $\nabla\cdot\boldsymbol V$，单个方向可以不为零。
    3. **错。** 有势只要求无旋，可压缩流动也可以有势。加上不可压，$\varphi$ 才满足拉普拉斯方程。
    4. **错。** 流函数来自连续性方程，只要求平面不可压，与黏性无关。
    5. **错。** 环量为零只说明涡量的面积分为零，正负涡可以相互抵消。反过来，区域内处处无旋且无奇点，环量一定为零。
    6. **错。** 涡管强度守恒，截面缩到零时角速度无穷大，不可能。涡管只能成环或伸到边界。
    7. **错。** 证明只用到 $\nabla\cdot(\nabla\times\boldsymbol V)=0$，是数学恒等式，有没有黏性都成立。
    8. **错。** 正压是 $\rho=\rho(p)$，不可压只是特例，等熵气体也是正压的。
    9. **对。** 两流线间流量 $\Delta\psi$ 不变，$V=\partial\psi/\partial n$，间距越小速度越大。前提是平面不可压、相邻流线的 $\Delta\psi$ 相同。
    10. **错。** 最大速度为 $2V_\infty$，与半径无关。
    11. **对。** 叠加点涡后，$v_\theta$ 只含 $\sin\theta$，关于 $y$ 轴前后对称，$F_x=0$。上下不再对称，所以有升力。
    12. **对。** $\Gamma>4\pi RV_\infty$ 时 $|\sin\theta_s|>1$ 无解，滞止点离开圆柱，进入流体中。

??? question "第九章　判断 12 道"
    1. 黏性流体的应力有 9 个分量，全部独立。
    2. $\tau_{xy}$ 表示作用面法线沿 $y$、方向沿 $x$ 的切应力。
    3. N-S 方程对非牛顿流体也适用。
    4. 理想流体在固壁上也满足无滑移条件。
    5. 两固定平板间的层流，平均速度是最大速度的一半。
    6. 边界层外边界上速度等于来流速度，所以它是一条流线。
    7. 边界层内沿厚度方向压强变化很大。
    8. 平板边界层越往下游，壁面切应力越大。
    9. 雷诺数越大，平板边界层越厚。
    10. 顺流放置的平板不会发生边界层分离。
    11. 减小钝体阻力，关键是减小摩擦阻力。
    12. 湍流边界层的壁面切应力可以由 1/7 次方律求导得到。

    **答案**

    1. **错。** 切应力互等，独立的只有 6 个。
    2. **错。** 第一个下标是作用面法线，第二个是力的方向，应为法线沿 $x$、方向沿 $y$。数值上因互等而相同。
    3. **错。** 推导时用了牛顿流体的本构方程。以应力表示的运动方程才对任何流体成立。
    4. **错。** 理想流体只满足无穿透，可以沿壁面滑动。
    5. **错。** 是 $2/3$；$1/2$ 是圆管。
    6. **错。** 外缘速度是 $0.99U$，而且有流体不断穿过外缘进入边界层，不是流线。
    7. **错。** $\partial p/\partial y=0$，压强沿厚度不变，等于外缘压强。
    8. **错。** 层流 $\tau_w\propto x^{-1/2}$，边界层变厚，壁面速度梯度变小，切应力减小。（转捩处会突然增大。）
    9. **错。** 同一位置 $\delta=5.0x/\sqrt{\mathrm{Re}_x}$，来流越快、$\mathrm{Re}_x$ 越大，边界层越**薄**。但沿平板往下游，$x$ 增大，$\delta\propto\sqrt x$ 变厚。两种说法别混。
    10. **对。** 分离要逆压梯度和黏性同时存在，平板外流 $\mathrm dp/\mathrm dx=0$。
    11. **错。** 钝体以压差阻力为主，关键是推迟分离、缩小尾流，做成流线型。
    12. **错。** 该式在 $y=0$ 处导数无穷大，不适用于黏性底层，要用经验公式 $\tau_w=0.0225\rho U^2(\nu/U\delta)^{1/4}$。

??? question "填空 10 题"
    1. 声波传播过程可看作＿＿过程；牛顿按＿＿过程计算，结果偏＿＿。
    2. 空气的临界压比 $p_*/p_0=$＿＿，临界温比＿＿。
    3. 气流等熵加速，$\mathrm{Ma}<1$ 时截面应＿＿，$\mathrm{Ma}>1$ 时截面应＿＿。
    4. 流体微团的运动可分解为平动、＿＿、＿＿和旋转。
    5. 开尔文定理的条件：＿＿、＿＿、＿＿。
    6. 偶极流是等强度的源和汇在 $a\to0$、＿＿、保持＿＿为常数时的极限。
    7. 无环量绕圆柱，表面最大速度＿＿，最小压强系数＿＿。
    8. 不可压牛顿流体 $\sigma_{xx}=$＿＿。
    9. 平板层流边界层厚度与 $x$ 的＿＿次方成正比，湍流与 $x$ 的＿＿次方成正比。
    10. 正激波前后总温＿＿，总压＿＿。

    **答案**：1. 等熵；等温；小。2. 0.528；0.833。3. 收缩；扩张。4. 线变形；角变形。5. 理想流体；正压；质量力有势。6. $Q\to\infty$；$M=2aQ$。7. $2V_\infty$；$-3$。8. $-p+2\mu\,\partial u/\partial x$。9. $1/2$；$4/5$。10. 不变；降低。

### 复习课后新增：辨析与四选一 { #drill-1229 }

12 月 29 日老师说辨析题会给“似是而非”的话，要说清对在哪、错在哪。下面这些是我照这个意思配的，不是老师的题。

??? question "辨析 8 道（多数是对一半、错一半）"
    1. 绝热流动就是等熵流动，所以总温、总压都不变。
    2. 理想的正压流体，流动一定无旋。
    3. 流体有黏性，所以边界层会分离。
    4. 拉瓦尔喷管喉部达到声速后，继续降低背压，流量不变，出口参数也不变。
    5. 来流向右绕过圆柱，叠加逆时针环量，升力大小为 $\rho V_\infty\Gamma$，方向向上。
    6. 牛顿内摩擦定律 $\tau=\mu\,\mathrm du/\mathrm dy$ 适用于一切牛顿流体的流动。
    7. 圆管流动的沿程损失，层流时与速度一次方成正比，湍流时与速度平方成正比。
    8. 理想流体绕圆柱阻力为零，说明势流理论没有用。

    **答案**

    1. **总温不变对，其余错。** 等熵 = 绝热 + 可逆。有摩擦或激波时绝热但不等熵，总温不变，总压下降。
    2. **错，少了两条。** 还要质量力有势，并且某一时刻本来就无旋。满足开尔文定理的三个条件，只能保证无旋的**保持**无旋；本来有旋的会一直有旋。
    3. **只说对一半。** 黏性是必要条件，还要有逆压梯度。平板外流有黏性，但 $\mathrm dp/\mathrm dx=0$，不分离。
    4. **流量不变对，出口参数不变错。** 背压从刚壅塞往下降时，激波在扩张段里移动，出口的压强、速度都在变；激波移出管口以后，管内参数才不再变化。
    5. **大小对，方向错。** 逆时针环量使下表面加速、压强降低，升力向**下**。
    6. **错。** 它只适用于平行直线的层流。一般流动要用广义牛顿内摩擦定律 $\tau_{xy}=\mu\left(\dfrac{\partial v}{\partial x}+\dfrac{\partial u}{\partial y}\right)$；湍流还要加上脉动引起的附加应力。
    7. **层流对，湍流不全对。** 湍流是 1.75 到 2 次方，只有到了粗糙区（阻力平方区）才是平方。
    8. **前半句对，结论错。** 零阻力是忽略黏性造成的，但势流能算对升力，也能给出边界层外缘的速度和压强，第九章就要用它。

??? question "四选一 8 道"
    1. 按等温过程推导空气中的声速，结果（　）。A 偏大　B 偏小　C 正确　D 与温度无关
    2. 流函数存在的条件是（　）。A 无旋　B 无黏　C 平面不可压　D 定常
    3. 偶极流的方向规定为（　）。A 由源指向汇　B 由汇指向源　C 与来流相同　D 任意
    4. 空气经收缩喷管流出，$p_b/p_0=0.3$，出口马赫数（　）。A 小于 1　B 等于 1　C 大于 1　D 无法确定
    5. 气流穿过正激波，保持不变的是（　）。A 总压　B 熵　C 总温　D 马赫数
    6. 平板层流边界层，来流速度变为 4 倍，摩擦阻力变为（　）。A 2 倍　B 4 倍　C 8 倍　D 16 倍
    7. 开尔文定理**不要求**（　）。A 无黏　B 正压　C 质量力有势　D 定常
    8. N-S 方程中 $(\boldsymbol V\cdot\nabla)\boldsymbol V$ 是（　）。A 当地加速度　B 对流加速度　C 压强梯度力　D 黏性力

    **答案**

    1. **B**，少了 $\sqrt\gamma$，偏小约 15%。
    2. **C**。
    3. **B**。绕圆柱时它与来流反向。
    4. **B**，$0.3<0.528$，壅塞；收缩喷管出口最多到声速。
    5. **C**。
    6. **C**，$F_D\propto U^{3/2}$，$4^{1.5}=8$。
    7. **D**。
    8. **B**。

---

## 最容易混淆的几组关系 { #confusions }

- **绝热与等熵**：绝热只保证 $T_0$ 不变；等熵还要可逆，$p_0$ 才不变。激波绝热但不等熵。
- **背压与出口压强**：亚声速出口两者相等；壅塞或超声速出口可以不等。
- **有旋与圆周运动**：看微团自转，不看轨迹。剪切直线流有旋，点涡无旋。
- **$\varphi$ 与 $\psi$ 的存在条件**：$\varphi$ 要无旋，$\psi$ 要平面不可压。
- **涡管强度守恒与开尔文定理**：前者是**同一时刻、不同截面**，纯数学结论，有黏性也成立；后者是**同一条流体线、不同时刻**，要三个条件。
- **涡量与角速度**：$\boldsymbol\Omega=2\boldsymbol\omega$。
- **偶极轴方向与来流方向**：绕圆柱时两者相反。
- **$\Gamma$ 的正负**：定义环量时逆时针为正；绕圆柱升力公式里顺时针取正；提纲 2 一律逆时针为正。答题时先写明约定。
- **势流绕圆柱的零阻力与平板的零压差阻力**：前者是没有黏性，后者是没有压强梯度，不分离。
- **平均速度与最大速度之比**：平板泊肃叶 $2/3$，圆管层流 $1/2$。
- **层流与湍流边界层**：$\delta\propto x^{1/2}$ 与 $x^{4/5}$；系数带 $\mathrm{Re}^{-1/2}$ 与 $\mathrm{Re}^{-1/5}$。
- **临界雷诺数**：圆管 2300（以直径计），平板 $5\times10^5$（以离前缘距离计）。

## 资料说明

- 章节按老师 2026 年 12 月 20 日发的复习提纲编排，12 月 29 日的提纲 2 收在[单独一节](#outline2)。手写讲义的章号和提纲不同（势流写作第七章，黏性流体写作第八章，激波写作第九章），对照时注意。
- 推导和符号以课堂手写讲义为准；“课上例题”以外的计算题是我自己配的，数值用 Python 核算过。
- 老师原话来自课堂录音转的字幕，个别字可能有出入，表里标了日期，可以回去核对。
- 往年题来自 CC98 的同学回忆，题面有缺漏，答案是我写的。
- 发现错误欢迎在评论区告诉我。
