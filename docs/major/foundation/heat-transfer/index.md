---
comments: true
---

# 传热学（甲）

!!! note "课程信息"
    - **教材**：陶文铨主编《传热学（第 6 版）》
    - **期末考试**：闭卷。题型 12 道填空（24 空，每空 1 分）+ 8 道简答（每题 5 分，共 40 分）+ 3 道计算（共 36 分）
    - **任课教师 / 学分**：孙志坚/张良 3.5学分

传热学研究热量怎样从高温处传到低温处。方式只有三种：导热、对流、辐射。前九章分别讲这三种，第十章把它们串成传热过程，用来算换热器。

这份讲义按往年真题和作业的考法整理。每节先写清楚考什么，再写公式和推导，最后是例题。作业和考研题默认折叠。

---

## 历年真题 { #past-exams }

三份期末卷和一份练习卷，用 LaTeX 排成 PDF，可以打印出来限时做。每份最后一页是复习指引，点题号旁的链接跳回本页对应的小节。

| 试卷 | 来源 | 完整程度 | 下载 |
|------|------|----------|------|
| 2023—2024 学年秋冬学期 | cc98 回忆帖（loyu_Nemo）及楼下补充（固态胶、碧蓝天空、Showmonkey） | 填空只有考点；简答 8 题（第 4 题为楼下补充）；计算 3 题，无数值 | [PDF](exams/ht-exam-2023-2024.pdf) |
| 2024—2025 学年秋冬学期 | 学长整理的电子版，与 cc98 回忆帖（笃，lx 补充）对照 | 完整：填空 12、简答 8、计算 3 | [PDF](exams/ht-exam-2024-2025.pdf) |
| 2025—2026 学年秋冬学期 | cc98 回忆帖（勾心豆角、狂答cs）合并 | 填空回忆出 10 题；计算题只有题型，没有具体数值 | [PDF](exams/ht-exam-2025-2026.pdf) |
| 《传热学练习》（年份不详） | 试卷扫描件 | 完整：填空 11、简答 7、计算 3，题型与期末相同，可当模拟卷 | [PDF](exams/ht-exam-practice.pdf) |

[下载四份合订本](exams/ht-exams-all.pdf){ .md-button .md-button--primary }

!!! tip "怎么用这几份卷子"
    - 先做卷子，再对着卷末的复习指引回看讲义。
    - 计算题基本是三类：集总参数法或平壁导热、换热器、辐射网络。2023–2024 卷第二题考的是窗玻璃，没考换热器。
    - 2023–2024 卷考了[雷诺比拟](#reynolds-analogy)，遮热板翻面、污垢热阻两道简答也补在了对应小节。
    - 回忆卷作者的 cc98 ID 写在每份 PDF 的抬头。题目是回忆的，和原卷可能有出入，拿不准的地方在题下注了。
    - LaTeX 源文件在 [`exams/src/`](https://github.com/WalkinDadHH/notes/tree/main/docs/major/foundation/heat-transfer/exams/src)。

## 章节概览

| 章节 | 标题 | 一句话 | 考试可能性 | 重要程度 | 状态 |
|------|------|--------|------|------|------|
| [第一章](#ch1) | 热量传递的基本方式及传热过程 | 三种方式各一个公式，热阻把它们串起来 | 高 | ★★★ | ✅ |
| [第二章](#ch2) | 导热的理论基础及稳态导热计算 | 傅里叶定律、导热微分方程、平壁圆筒壁、肋片 | 高 | ★★★ | ✅ |
| [第三章](#ch3) | 非稳态导热的计算 | 温度随时间变，重点是集总参数法 | 必考 | ★★★ | ✅ |
| [第四章](#ch4) | 导热问题的数值解法 | 用热平衡法写节点方程 | 中 | ★★☆ | ✅ |
| [第五章](#ch5) | 对流传热的理论基础 | 边界层、特征数、对流的概念题 | 高 | ★★★ | ✅ |
| [第六章](#ch6) | 单相对流传热的实验关联式 | 管内、外掠、自然对流怎么算 $h$ | 高 | ★★★ | ✅ |
| [第七章](#ch7) | 相变对流传热的计算 | 凝结、沸腾、热管，以概念为主 | 中 | ★★☆ | ✅ |
| [第八章](#ch8) | 热辐射基本定律和物体的辐射特性 | 黑体定律、发射率、基尔霍夫定律 | 高 | ★★★ | ✅ |
| [第九章](#ch9) | 辐射传热的计算 | 角系数和辐射网络，必有一道大题 | 必考 | ★★★ | ✅ |
| [第十章](#ch10) | 传热过程分析与换热器的热计算 | 传热系数、对数平均温差，必有一道大题 | 必考 | ★★★ | ✅ |
| [第十一章](#ch11) | 传质学简介 | 老师明确不考 | 不考 | ★☆☆ | — |
| [第十二章](#ch12) | 传热学专题及近期进展 | 老师明确不考 | 不考 | ★☆☆ | — |

## 考前怎么用这一页 { #exam-guide }

### 正文标签怎么看 { #exam-tags-guide }

正文每节标题下有三个标签。

| 标签 | 取值 | 含义 |
|---|---|---|
| 考试可能性 | 必考 | 往年每份卷子都有 |
|  | 高 | 往年真题或考生回忆里出现过 |
|  | 中 | 考研题常见，期末可能以填空、简答出现 |
|  | 低 | 前人整理为“要求很低”，看懂就行 |
|  | 不考 | 老师明确不考，或前人整理为不考 |
| 重要程度 | ★★★ / ★★☆ / ★☆☆ | 对做题和理解后面内容的帮助 |
| 掌握程度 | 会推导、会计算、会用公式、背熟、会分析、理解概念、看懂、了解 | 复习到这个程度就够了 |

“必考”和“不考”有依据，其余是按往年卷子、考生回忆、前人整理的范围和这学期的课堂录音估的。

### 考纲取舍 { #exam-scope }

**老师明确不考**：3.4 半无限大物体的非稳态导热；6.3 射流冲击传热；6.5 微尺度通道内的流动与传热及纳米流体传热；6.6 强化单相对流传热的技术、机理及性能评价；第 11 章 传质学简介；第 12 章 传热学专题及近期进展。

**前人整理的“大概不考”**（非官方，各章开头也有）。正文里讲到这些内容的地方已经标灰（灰色标题、灰色段落，提示框标题后注“不考”）；其中往年真题考过的（如雷诺比拟、热管、肋片效能）照常显示，不标灰。节号和标题按陶文铨《传热学》第 6 版，括号里是这一节里**仍然要看**的部分：

- **第 1 章**：1.4 传热问题的三种类型、1.5 传热学的研究方法、1.6 解题流程、1.7 有效数字及标准和规范。也就是 1.3 传热过程和总传热系数之后的部分都不用看。
- **第 2 章**：
    - 2.2.3 导热系数中 p34–36 的部分（工程材料导热系数的分类、复合材料的等效导热系数）；
    - 2.2.5 非傅里叶导热；
    - 2.4.2 肋效率与肋面总效率中“其他形状肋片的效率”（表 2-2 和效率曲线）。等截面直肋的效率、肋面总效率要会；
    - 2.4.3 肋效能与肋面总效能；
    - 2.6 多维稳态导热的求解。
- **第 3 章**：3.3 典型一维物体非稳态导热的分析解（要求很低，看懂 $Bi$、$Fo$ 的影响即可）；3.5 简单几何形状物体多维非稳态导热的分析解。
- **第 4 章**：4.2.1 泰勒级数展开法（会热平衡法就够）；4.3.2 处理不规则区域的阶梯形逼近法；4.3.3 求解代数方程的迭代法；4.5.2 求解过程的收敛性；4.5.3 数值解的精度；4.6 传热计算软件及数字孪生技术介绍。
- **第 5 章**：5.1.2 对流传热现象的分类；5.4.4 类比法的基本思想；5.4.5 类比法的应用；5.5.3 导出相似特征数的两种方法；5.6 相似原理的应用（只看 p195 开头 7 行：实验数据要整理成 $Nu=f(Re,Pr)$ 这类特征数关系）。
- **第 6 章**：
    - 6.1.2 管槽内湍流强制对流传热关联式中的 Gnielinski 公式、过渡区与粗糙管、液态金属（Dittus–Boelter 公式要会）；
    - 6.1.3 管槽内层流强制对流传热关联式；
    - 6.2.1 流体横掠单管中的丘吉尔–伯恩斯坦公式，以及第 4 部分“气体横掠非圆形截面柱体”；
    - 6.2.3 横掠光管管束中的第 2 部分“影响管束平均传热性能的因素”；
    - 6.2.4 流体横掠肋片管束的实验结果；
    - 6.2.5 球形颗粒堆积结构中的对流传热关联式；
    - 6.4.3 大空间自然对流中的球体公式，以及“均匀热流边界条件”的公式（最后一段文字要看）；
    - 6.4.4 有限空间自然对流（公式不用，文字看看）；
    - 6.4.5 混合对流简介。
- **第 7 章**：7.2 膜状凝结分析解及计算关联式；7.3.2 管内强制对流冷凝传热简介；7.4.3 汽泡动力学简介中的第 3 部分“加热表面上要产生汽泡，液体必须过热”；7.4.4 微液层；7.5 大容器沸腾传热的实验关联式；7.6.1 影响大容器沸腾传热的因素；7.6.2 管内强制对流沸腾及降膜蒸发；7.7 热管简介；7.8 固液相变传热简介。
- **第 8 章**：8.4.2 光谱辐射能在气层中的定向传递；8.4.3 平均射线程长的计算；8.4.4 水蒸气、二氧化碳发射率和吸收比的计算；8.6 太阳与环境辐射（只看文字）。
- **第 9 章**：9.1.3 角系数的计算方法中的“直接积分法”；9.2.4 采用低辐射镀膜玻璃双层窗的辐射传热分析；9.4 有气体参与的辐射传热的计算（只看 p386 开头的文字）；9.5.2 遮热板的原理及其应用中的“遮热板的应用”；9.5.3 辐射制冷；9.6.1 测定炉膛辐射热流密度简易方法的原理分析。
- **第 10 章**：
    - 10.2.2 间壁式换热器的主要形式（只看套管式、管壳式中的垂直折流板换热器，以及平面板式换热器最后几句）；
    - 10.3.2 其他复杂布置时平均温差的计算（知道有修正系数 $\psi$ 即可）；
    - 10.4.3 效能-传热单元数法中的第 2–4 部分：顺流和逆流的效能计算、效能公式与图线、ε-NTU 计算步骤（只要知道 NTU 的定义）；
    - 10.5 换热器的选型；
    - 10.6.2 强化对流传热技术的分类；10.6.3 隔热保温技术；10.6.4 热阻分离法。

2026 年 1 月的考生回忆说第一次考到了星号节（[强化单相对流传热](#enhance-single-phase)），这学期老师又说星号节一般不出题。星号节不用推导，结论要知道。

### 题型与复习策略 { #exam-strategy }

| 题型 | 分值 | 怎么准备 |
|------|------|----------|
| 填空 | 12 题，24 空，每空 1 分 | 背定义、单位和几个关键结论：热流密度、热阻、三类边界条件、$Gr$ 与 $Pr$ 的意义、维恩位移定律、表面热阻为零的两种表面、热管三段、沸腾曲线、顺流与逆流 |
| 简答 | 8 题 × 5 分 | 一半是概念（傅里叶定律的负号、导热微分方程、热扩散率、时间常数），一半是生活现象。答题按“现象 → 哪种传热方式 → 热阻或公式 → 结论”四步写 |
| 计算 | 3 题共 36 分 | 每年固定三类：① 平壁导热或集总参数法；② 逆流换热器求面积或管长；③ 辐射网络（大厂房或遮热板），**三表面封闭系统是每年的压轴题**。下面的计算题清单逐个练一遍 |

### 老师课上划的重点 { #teacher-hints }

按 9 月 14 日到 12 月 7 日的课堂录音整理。12 月 7 日讲完第九章，第十章还没讲。

**压轴题是三表面辐射网络，每年都有，15–20 分。** 四个面以上的不考。写法见[网络法](#radiation-network)。

另外几条：

- 考得最多的方法是**热阻网络法**。
- 计算题**按步骤给分**，公式、网络图、中间量都要写。
- 打星号、课上没讲的节一般不出题。

**考试不给，要背**：圆筒壁热阻 $\dfrac{\ln(d_2/d_1)}{2\pi\lambda l}$，$Bi$、$Fo$ 的式子和意义，时间常数 $\tau_c=\dfrac{\rho cV}{hA}$，$\delta/\delta_t\approx Pr^{1/3}$，$\sigma=5.67\times10^{-8}\ \mathrm{W/(m^2\cdot K^4)}$。

**考试会给**：对流关联式，非稳态导热的拟合式或线算图，黑体辐射函数表（附在卷后）。

| 章 | 重点 | 位置 |
|---|---|---|
| 一 | **传热学的定义**，填空常考 | [三种方式](#heat-modes) |
| 二 | **临界热绝缘直径**，上一届期末考过；**肋效率**的定义 | [临界直径](#critical-insulation)、[肋片](#fins) |
| 三 | **时间常数不是常数**，随 $h$ 变；作业和考试写明用的是查图还是拟合式 | [时间常数](#time-constant) |
| 五 | 题目会同时给固体和流体的 $\lambda$，**$Nu$ 用流体的**；物性附表提前练熟 | [普朗特数](#prandtl) |
| 六 | 说了层流也要**先算 $Re$**；加热 $n=0.4$、冷却 $n=0.3$；弯管二次环流；计算题多 | [管内对流](#internal-flow) |
| 七 | **临界热流与烧毁、不凝性气体、珠状凝结、热管**，常考，不难 | [凝结](#condensation)、[沸腾](#boiling)、[热管](#heat-pipe) |
| 八 | **不考大计算**；**光谱选择性简答每年一到两道**；只给 $\alpha$ 或 $\varepsilon$ 时按灰体取相等 | [生活现象](#radiation-life)、[基尔霍夫定律](#kirchhoff) |
| 九 | **三表面网络**；**重辐射面**；大空间当黑体；遮热板一块减半、两块剩 1/3；一律按漫灰表面算 | [网络法](#radiation-network)、[遮热板](#radiation-shield) |

### 计算题清单 { #calc-list }

**第一类：导热（6–12 分）**

1. [多层平壁的导热量与热阻](#steady-1d)：回忆卷第 1 题就是三层平壁
2. [集总参数法求时间或反求 $h$](#lumped)：2024–2025 卷紫铜棒、另一份卷子的芯片都是这一类

**第二类：换热器（12–14 分）**

3. [管内对流求 $h_i$](#internal-flow) → [传热系数 $k$](#ht-overall) → [对数平均温差](#lmtd) → 面积或管长，完整写法见[换热器计算题](#exchanger-problems)

**第三类：辐射（12–16 分）**

4. [两块平板置于大厂房（重辐射面或大空间）](#radiation-examples)
5. [遮热板，或由遮热板温度反求发射率](#radiation-shield)
6. [三表面封闭系统](#radiation-network)：**每年的压轴题**，角系数有时直接给，有时要先自己算

!!! tip "计算题的写法"
    1. **先写已知和所求**，单位统一成 SI，温度进辐射公式前换成 K。
    2. **写清假设**：稳态、一维、常物性、忽略接触热阻、表面为漫灰表面等。假设本身就是得分点。
    3. **先列公式，再代数**。集总参数法要先校核 $Bi_V\le0.1$；管内对流要先算 $Re$ 判断流态；辐射题先画热阻网络。
    4. **中间结果保留三位有效数字**，最后框出答案并写单位。
    5. 换热器题最后记得**除以管数**，辐射题最后检查能量守恒（各表面净辐射之和为零）。

### 简答高频清单 { #short-answer-list }

按往年出现的频率排，点链接看答法。

| 问题 | 位置 |
|------|------|
| 傅里叶定律中负号的含义 | [傅里叶定律](#fourier-law) |
| 一维导热微分方程；热扩散率的物理意义 | [导热微分方程](#conduction-equation) |
| 冬天有风比无风更冷；冬天窗玻璃哪一面起雾 | [第一章生活现象](#ch1-life) |
| “冰冻三尺，非一日之寒” | [非稳态导热的特点](#transient-basics) |
| 时间常数的含义；怎样提高热电偶的测温精度 | [时间常数](#time-constant) |
| 等截面直肋的效率与肋高、肋厚的关系 | [肋片导热](#fins) |
| 圆管加保温层、加肋片的异同；临界热绝缘直径 | [临界热绝缘直径](#critical-insulation) |
| 微分方程推导与热平衡法节点方程的区别 | [节点离散方程](#node-equations) |
| 空气、水、液态金属的 $Pr$ 与两种边界层 | [普朗特数](#prandtl) |
| 强化单相对流传热的原理和三种技术 | [强化单相对流传热](#enhance-single-phase) |
| 暖气片加大热水流速能否明显增强散热 | [传热过程与传热系数](#ht-overall) |
| 光谱发射率随波长增大时，总发射率随温度怎么变 | [实际物体的辐射特性](#real-emission) |
| 保暖内衣的“远红外升温”；微波炉是不是红外加热 | [辐射的生活现象](#radiation-life) |
| 黑体的特性与人工黑体模型 | [物体表面对电磁波的作用](#absorptivity) |
| 保温杯为什么保温 | [遮热板](#radiation-shield) |
| 逆流换热器的温度曲线是否一定下凹；顺流与逆流的特点 | [顺流与逆流的比较](#parallel-vs-counter) |
| 雷诺比拟 $C_f/2=St$ 的使用条件 | [雷诺比拟](#reynolds-analogy) |
| 遮热板平移、翻面对隔热效果的影响 | [遮热板](#radiation-shield) |
| 温室效应；晴朗夜晚保温管上表面比环境还冷 | [辐射的生活现象](#radiation-life) |
| 空气–水换热器结垢，污垢热阻影响哪侧大 | [传热过程与传热系数](#ht-overall) |

---

## 公式速查 { #formula-quickref }

考前过公式用，忘了推导就点链接回正文。


=== "导热"

    | 内容 | 公式 | 适用条件 | 位置 |
    |---|---|---|---|
    | 傅里叶定律 | $q=-\lambda\dfrac{\partial t}{\partial n}$ | 各向同性材料 | [链接](#fourier-law) |
    | 导热微分方程 | $\dfrac{\partial t}{\partial\tau}=a\nabla^2t+\dfrac{\dot\Phi}{\rho c}$ | 常物性 | [链接](#conduction-equation) |
    | 热扩散率 | $a=\dfrac{\lambda}{\rho c}$ | — | [链接](#conduction-equation) |
    | 平壁热阻 | $R=\dfrac{\delta}{\lambda A}$ | 一维稳态、无内热源 | [链接](#steady-1d) |
    | 圆筒壁热阻 | $R=\dfrac{\ln(d_2/d_1)}{2\pi\lambda l}$ | 同上 | [链接](#steady-1d) |
    | 球壳热阻 | $R=\dfrac{1/r_1-1/r_2}{4\pi\lambda}$ | 同上 | [链接](#steady-1d) |
    | 对流热阻 | $R=\dfrac{1}{hA}$ | — | [链接](#ch1-thermal-resistance) |
    | 肋片参数 | $m=\sqrt{\dfrac{hP}{\lambda A_c}}$ | 等截面直肋 | [链接](#fins) |
    | 肋端温度 | $\theta_H=\dfrac{\theta_0}{\mathrm{ch}(mH)}$ | 肋端绝热 | [链接](#fins) |
    | 肋效率 | $\eta_f=\dfrac{\mathrm{th}(mH)}{mH}$ | 等截面直肋、肋端绝热 | [链接](#fins) |
    | 肋面总效率 | $\eta_0=\dfrac{A_r+\eta_fA_f}{A_r+A_f}$ | — | [链接](#fins) |

=== "非稳态与数值"

    | 内容 | 公式 | 适用条件 | 位置 |
    |---|---|---|---|
    | 毕渥数 | $Bi=\dfrac{hl}{\lambda}$ | 内部导热热阻 / 外部对流热阻 | [链接](#bi-fo) |
    | 傅里叶数 | $Fo=\dfrac{a\tau}{l^2}$ | 无量纲时间 | [链接](#bi-fo) |
    | 集总参数法 | $\dfrac{\theta}{\theta_0}=\exp\left(-\dfrac{hA}{\rho cV}\tau\right)$ | $Bi_V=\dfrac{h(V/A)}{\lambda}\le0.1$ | [链接](#lumped) |
    | 时间常数 | $\tau_c=\dfrac{\rho cV}{hA}$ | 同上 | [链接](#time-constant) |
    | 累计换热量 | $Q=\rho cV\theta_0\left(1-\dfrac{\theta}{\theta_0}\right)$ | 同上 | [链接](#lumped) |
    | 显式格式稳定性（内点） | $Fo_\Delta\le\dfrac12$ | 一维 | [链接](#explicit-stability) |
    | 显式格式稳定性（对流边界） | $Fo_\Delta\le\dfrac{1}{2(1+Bi_\Delta)}$ | 一维 | [链接](#explicit-stability) |

=== "对流"

    | 内容 | 公式 | 适用条件 | 位置 |
    |---|---|---|---|
    | 牛顿冷却公式 | $q=h(t_w-t_f)$ | — | [链接](#convection-basics) |
    | 努塞尔数 | $Nu=\dfrac{hl}{\lambda_f}$ | $\lambda$ 取流体的 | [链接](#similarity) |
    | 普朗特数 | $Pr=\dfrac{\nu}{a}$ | 动量扩散 / 热扩散 | [链接](#prandtl) |
    | 格拉晓夫数 | $Gr=\dfrac{g\alpha_V\Delta t\,l^3}{\nu^2}$ | 浮升力 / 黏性力 | [链接](#natural-convection) |
    | 管内湍流 | $Nu_f=0.023Re_f^{0.8}Pr_f^n$ | 加热 $n=0.4$，冷却 $n=0.3$ | [链接](#internal-flow) |
    | 管内层流 | $Nu=3.66$（等壁温）、$4.36$（等热流） | 充分发展 | [链接](#internal-flow) |
    | 平板层流平均 | $Nu=0.664Re^{1/2}Pr^{1/3}$ | $Re<5\times10^5$ | [链接](#flat-plate-laminar) |

=== "辐射"

    | 内容 | 公式 | 适用条件 | 位置 |
    |---|---|---|---|
    | 斯忒藩–玻尔兹曼定律 | $E_b=\sigma T^4$ | $\sigma=5.67\times10^{-8}\ \mathrm{W/(m^2\cdot K^4)}$ | [链接](#blackbody-laws) |
    | 维恩位移定律 | $\lambda_mT=2.9\times10^{-3}\ \mathrm{m\cdot K}$ | 黑体 | [链接](#blackbody-laws) |
    | 基尔霍夫定律 | $\varepsilon=\alpha$ | 漫灰表面，或与黑体平衡 | [链接](#kirchhoff) |
    | 角系数相对性 | $A_1X_{1,2}=A_2X_{2,1}$ | — | [链接](#view-factor) |
    | 表面热阻 | $\dfrac{1-\varepsilon}{\varepsilon A}$ | 漫灰表面 | [链接](#two-surface) |
    | 空间热阻 | $\dfrac{1}{A_1X_{1,2}}$ | — | [链接](#two-surface) |
    | 两表面封闭腔 | $\Phi_{1,2}=\dfrac{E_{b1}-E_{b2}}{\frac{1-\varepsilon_1}{\varepsilon_1A_1}+\frac{1}{A_1X_{1,2}}+\frac{1-\varepsilon_2}{\varepsilon_2A_2}}$ | 漫灰、等温 | [链接](#two-surface) |

=== "换热器"

    | 内容 | 公式 | 适用条件 | 位置 |
    |---|---|---|---|
    | 平壁传热系数 | $\dfrac1k=\dfrac1{h_1}+\dfrac{\delta}{\lambda}+\dfrac1{h_2}$ | 忽略污垢 | [链接](#ht-overall) |
    | 临界热绝缘直径 | $d_{cr}=\dfrac{2\lambda_{ins}}{h_o}$ | 圆管外包保温层 | [链接](#critical-insulation) |
    | 对数平均温差 | $\Delta t_m=\dfrac{\Delta t_{\max}-\Delta t_{\min}}{\ln(\Delta t_{\max}/\Delta t_{\min})}$ | 顺流、逆流 | [链接](#lmtd) |
    | 传热方程 | $\Phi=kA\Delta t_m$ | — | [链接](#lmtd) |
    | 效能 | $\varepsilon=\dfrac{\Phi}{\Phi_{\max}}=\dfrac{\Phi}{(q_mc)_{\min}(t_1'-t_2')}$ | — | [链接](#effectiveness-ntu) |
    | 传热单元数 | $NTU=\dfrac{kA}{(q_mc)_{\min}}$ | — | [链接](#effectiveness-ntu) |

---

## 第一章 · 热量传递的基本方式及传热过程 { #ch1 }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟三个公式</span></div>

!!! info "章节概览"
    热量传递只有**导热、热对流、热辐射**三种基本方式，各有一个最简单的计算公式。三者串起来是**传热过程**，用**热阻**分析。

    考试上，填空常考传热学的定义、热流密度的含义和单位、热阻的单位；简答常考生活现象（有风更冷、窗玻璃起雾、冬夏同温不同感）。前人整理的不考范围：1.4 传热问题的三种类型、1.5 传热学的研究方法、1.6 解题流程、1.7 有效数字及标准和规范，也就是 1.3 节之后的部分。

### 三种基本传热方式 { #heat-modes }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟</span></div>

**传热学**研究的是**由温差引起的热量传递规律**。只要有温差，就一定有热量传递；方式只有三种。（填空常考）

!!! definition "导热（热传导）"
    物体各部分之间不发生相对位移时，依靠分子、原子、自由电子等微观粒子的热运动传递热量。固体、液体、气体中都可以发生，但**纯导热只能在密实固体中单独存在**，流体中总伴随着宏观运动。

    一维平壁的**傅里叶定律**：

    $$
    \Phi=-\lambda A\frac{\mathrm{d}t}{\mathrm{d}x}\ \ (\mathrm W),\qquad q=\frac{\Phi}{A}=-\lambda\frac{\mathrm{d}t}{\mathrm{d}x}\ \ (\mathrm{W/m^2})
    $$

    - **热流量** $\Phi$：单位时间通过某一面积的热量，单位 W。
    - **热流密度** $q$：单位时间通过单位面积的热量，单位 $\mathrm{W/m^2}$。
    - **导热系数** $\lambda$：单位 $\mathrm{W/(m\cdot K)}$，是物性量。一般金属 > 非金属固体 > 液体 > 气体。

!!! definition "热对流与对流传热"
    **热对流**：流体中温度不同的各部分发生宏观相对运动，冷热流体相互掺混而传递热量。它只发生在流体里，而且必然伴随导热。

    **对流传热**：流体流过固体表面时，流体与表面之间的热量传递。它是热对流和导热共同作用的结果，**不是一种基本传热方式**。按成因分为强制对流和自然对流，按有无相变分为单相对流和沸腾、凝结。计算用**牛顿冷却公式**：

    $$
    \Phi=hA\,(t_w-t_f),\qquad q=h\,(t_w-t_f)
    $$

    **表面传热系数** $h$ 的单位是 $\mathrm{W/(m^2\cdot K)}$。它**不是物性量**，取决于流速、流体物性、表面形状和尺寸等一切影响流动的因素。数量级要有印象：空气自然对流 1–10，空气强制对流 20–100，水强制对流 $10^2$–$10^4$，水沸腾和蒸汽凝结 $10^3$–$10^5$。

!!! definition "热辐射"
    物体因自身温度而向外发射电磁波的现象。它有三个其他方式没有的特点：

    1. **不需要介质**，在真空中传得最好；
    2. **伴随能量形式的转换**：热能 → 辐射能 → 热能；
    3. **只要温度高于 0 K 就会发射**，所以辐射传热总是双向的，净热量从高温传向低温。

    黑体的辐射力由**斯忒藩–玻尔兹曼定律**给出；实际物体乘上发射率 $\varepsilon$（$0<\varepsilon<1$）。一个表面积为 $A_1$ 的物体被很大的空腔包住时，两者间的辐射换热：

    $$
    E_b=\sigma T^4,\qquad \Phi=\varepsilon_1A_1\sigma\left(T_1^4-T_2^4\right),\qquad \sigma=5.67\times10^{-8}\ \mathrm{W/(m^2\cdot K^4)}
    $$

    温度一定要用**热力学温度 K**。

??? example "题 1-3｜名词解释：对流传热（东南 2002 考研）"
    **题目**：名词解释：对流传热

    工程上，把流体流过一个物体表面时流体与物体表面间的热量传递过程称为对流传热。

    *笔记批注*：对流传热是流体与固体表面之间的传热；热对流是流体与流体之间、因宏观运动产生的热量传递。

??? example "题 1-13｜对流传热与热对流的区别（重大 2005 考研）"
    **题目**：“对流传热”是否是基本的传热方式，它与“热对流”有何本质上的区别？解释这两种现象并作比较。

    对流传热不是基本的传热方式。它是流体与相互接触的固体表面之间的热能传递现象，是导热和热对流这两种基本传热方式共同作用的结果；而热对流是由于流体的宏观运动使不同温度的流体相对位移而产生的热能传递现象，热对流只发生在流体之中，并伴随有微观粒子热运动而产生的导热。

    *笔记批注*：对流传热：流 ↔ 固；热对流：流 ↔ 流。

??? example "题 1-20｜导热系数随温度二次变化的平壁热流密度（国防科大 2004 考研）"
    **题目**：无限大平壁的壁厚 $\delta$ 及两侧表面的温度 $t_1$、$t_2$ 均已知，材料的导热系数对温度的依变关系为 $k=k_0(1+\beta t^2)$，式中 $k_0$ 和 $\beta$ 均为常数值。请导出平壁导热热流密度的计算式。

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

### 传热过程与热阻 { #ch1-thermal-resistance }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

**传热过程**指热量从壁面一侧的流体穿过固体壁传到另一侧流体的过程。以平壁为例，它是三段串联：热流体 → 壁面（对流），壁内（导热），壁面 → 冷流体（对流）。稳态时三段的热流量相等。

!!! key-point "热阻：把传热写成“欧姆定律”"
    任何一段传热都可以写成“温差 / 热阻”：

    $$
    \Phi=\frac{\Delta t}{R}
    $$

    | 环节 | 热阻 $R$（K/W） | 单位面积热阻 $r$（$\mathrm{m^2\cdot K/W}$） |
    |---|---|---|
    | 平壁导热 | $\dfrac{\delta}{\lambda A}$ | $\dfrac{\delta}{\lambda}$ |
    | 对流传热 | $\dfrac{1}{hA}$ | $\dfrac1h$ |

    串联热阻相加，于是平壁两侧流体之间：

    $$
    \Phi=\frac{t_{f1}-t_{f2}}{\dfrac{1}{h_1A}+\dfrac{\delta}{\lambda A}+\dfrac{1}{h_2A}}=kA\,(t_{f1}-t_{f2}),\qquad \frac1k=\frac{1}{h_1}+\frac{\delta}{\lambda}+\frac{1}{h_2}
    $$

    **传热系数** $k$ 的单位是 $\mathrm{W/(m^2\cdot K)}$，数值上等于冷热流体温差 1 K、面积 1 $\mathrm{m^2}$ 时的热流量，表示整个传热过程的强弱。

!!! tip "热阻分析的两个用法"
    - **找主要矛盾**：串联热阻中最大的那一项决定总热阻。要强化传热，先减小最大的热阻；要削弱传热（保温），就增大某一项热阻。
    - **判断壁温**：每段的温降正比于它的热阻，热阻大的环节温降大。所以壁面温度总是接近**热阻较小一侧**的流体温度。

??? example "题 1-4｜名词解释：传热系数（东南 2002 考研）"
    **题目**：名词解释：传热系数

    传热系数在数值上等于冷、热流体间温差 $\Delta t=1\,^\circ\mathrm{C}$、传热面积 $A=1\,\mathrm{m^2}$ 时热流量的值。它表征传热过程强烈程度。

??? example "题 1-9｜由温差和热流量求热阻（浙大 2006 考研，填空）"
    **题目**：已知一个换热过程的温压为 100℃，热流量为 10 kW，则其热阻为＿＿。

    **答案**：$0.01\ \mathrm{K/W}$

    **解析**：设热阻为 $R$，则根据传热方程式可知

    $$
    \Phi=\frac{\Delta t}{R}
    $$

    把 $\Delta t=100\,^\circ\mathrm{C}$、$\Phi=10\ \mathrm{kW}$ 代入上式，可得热阻为 $R=0.01\ \mathrm{K/W}$。

??? example "题 1-10｜串联热阻中强化哪一环最有效（浙大 2006 考研，填空）"
    **题目**：在一维稳态传热过程中，每一个换热环节的热阻分别为 0.01 K/W、5 K/W、100 K/W，则热阻为＿＿的换热环节上采取强化传热措施效果最好。

    **答案**：$100\ \mathrm{K/W}$

    **解析**：热阻为 $100\ \mathrm{K/W}$ 的换热环节在总热阻中占主导地位，它具有改变总热阻的最大潜力。因此在热阻为 $100\ \mathrm{K/W}$ 的换热环节上采取强化传热措施效果最好。

??? example "例 1-4｜结霜的冰箱为什么更费电"
    **题目**：利用同一冰箱储存相同的物质时，试问结霜的冰箱耗电量大还是未结霜的冰箱耗电量大？

    当其他条件相同时，冰箱的结霜相当于在冰箱蒸发器和冰箱冷冻室（或冷藏室）之间增加了一个附加热阻，因此，要达到相同的制冷室温度，必然要求蒸发器处于更低的温度。所以，结霜的冰箱耗电量更大。

### 生活现象题 { #ch1-life }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会分析</span></div>

简答题很爱问生活里的传热现象。答题按四步写：**现象 → 涉及哪几种传热方式 → 用热阻或公式说明哪一项变了 → 结论**。记住一个出发点：**人感到冷暖，取决于身体散热量的多少，而不是空气温度本身。**

!!! example "冬天的窗玻璃，哪一面会起雾（2024–2025 期末）"
    **内表面**。冬天室外冷、室内暖，玻璃的温度介于两者之间。室内空气含水蒸气较多，碰到温度低于其露点的玻璃内表面，水蒸气就凝结成小水珠，这就是“雾”。外表面接触的是冷而干的室外空气，一般不会起雾。

    夏天开着空调的车里情况相反：车内冷而干，车外热而湿，雾结在玻璃**外表面**。

??? example "例 1-2｜冬天有风比无风更冷"
    **题目**：冬天，在相同的室外温度条件下，为什么有风比无风时感到更冷些？

    假定人体表面温度相同时，人体的散热在有风时相当于强制对流换热，而在无风时属自然对流换热（不考虑热辐射或假定辐射换热量相同时）。而空气的强制对流换热强度要比自然对流强烈。因而在有风时从人体带走的热量更多，所以感到更冷一些。

    **讨论**：读者应注意的是，人对冷暖感觉的衡量指标是散热量的大小而不是温度的高低，即当人体散热量低时感到热，散热量高时感到冷。经验告诉我们，当人的皮肤散热热流为 $58\ \mathrm{W/m^2}$ 时感到热，为 $232\ \mathrm{W/m^2}$ 时感到舒服，为 $696\ \mathrm{W/m^2}$ 时感到凉快，而大于 $928\ \mathrm{W/m^2}$ 时感到冷。

??? example "题 1-5｜冬夏室温都是 20℃，感觉为什么不同（东南 2000 考研）"
    **题目**：解释以下现象：某办公室由中央空调系统维持室内恒温，人们注意到尽管冬夏两季室内都是 20℃，但感觉却不同。

    这是因为冬夏两季室外温度不同，在对流传热的作用下，导致冬夏两季墙壁的温度是不同的。考虑辐射传热，人体与墙壁之间进行辐射传热。由于冬天的壁温较低，所以冬天人体与墙壁之间的辐射传热量更大。所以尽管冬夏两季室内都是 20℃，但人的感觉是不一样的。

    *笔记批注*：同温不同感 → 墙壁辐射传热。

??? example "例 1-5｜该搅稀饭还是搅凉水"
    **题目**：有人将一碗热稀饭置于一盆凉水中进行冷却。为使稀饭凉得更快一些，你认为他应该搅拌碗中的稀饭还是盆中的凉水？为什么？

    从稀饭到凉水是一个传热过程。显然，稀饭和水的换热在不搅动时属自然对流。而稀饭的换热比水要差。因此，要强化传热增加散热量，应该用搅拌的方式强化稀饭侧的传热。

    *笔记批注*：搅动稀饭 → 强制对流。

??? example "例 1-7｜气温高于 0℃，地面却结了冰"
    **题目**：冬季晴朗的夜晚，测得室外空气温度 $T_a$ 高于 0℃，有人却发现地面上结有一层薄冰，试解释原因（若不考虑水表面的蒸发）。

    如图 1-3 所示。假定地面温度为 $T_e$，太空温度为 $T_{\mathrm{sky}}$，设过程已达稳态，空气与地面的表面传热系数为 $h$，地球表面近似看成温度为 $T_e$ 的黑体，太空可看成温度为 $T_{\mathrm{sky}}$ 的黑体，则由热平衡：

    $$
    h\,(T_a-T_e)=\sigma\,(T_e^4-T_{\mathrm{sky}}^4)
    $$

    由于 $T_a>0\,^\circ\mathrm{C}$，而 $T_{\mathrm{sky}}<0\,^\circ\mathrm{C}$，因此，地球表面温度 $T_e$ 有可能低于 0℃，即有可能结冰。

    *笔记批注*：热量路径是 空气（气温）→ 地表 → 太空；没零下但结霜。

---

## 第二章 · 导热的理论基础及稳态导热计算 { #ch2 }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导、会计算</span></div>

!!! info "章节概览"
    由**傅里叶定律**和**能量守恒**推出导热微分方程，加上**边界条件**，解平壁、圆筒壁、球壳的温度分布和热阻。最后讲**肋片**。

    考试上，简答考傅里叶定律的负号、导热微分方程和热扩散率的物理意义、加肋片能否强化传热；填空考三类边界条件、肋效率与肋高肋厚的关系；计算考多层平壁的导热量。前人整理的不考范围：2.2.3 导热系数中 p34–36 的工程材料分类和复合材料等效导热系数；2.2.5 非傅里叶导热；2.4.2 中其他形状肋片的效率（等截面直肋的效率和肋面总效率要会）；2.4.3 肋效能与肋面总效能；2.6 多维稳态导热的求解。

### 傅里叶定律与导热系数 { #fourier-law }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟</span></div>

某一时刻物体内各点温度的总体叫**温度场**，不随时间变的是**稳态温度场**。温度相同的点连成**等温面**；沿等温面法向的温度变化率叫**温度梯度** $\mathrm{grad}\,t=\dfrac{\partial t}{\partial n}\boldsymbol n$，方向指向温度升高的方向。

!!! definition "傅里叶定律"
    在导热现象中，单位时间内通过给定截面的热量，正比于垂直于该截面方向上的温度变化率和截面面积，方向与温度升高的方向相反：

    $$
    \boldsymbol q=-\lambda\,\mathrm{grad}\,t=-\lambda\frac{\partial t}{\partial n}\boldsymbol n,\qquad
    \boldsymbol q=-\lambda\left(\frac{\partial t}{\partial x}\boldsymbol i+\frac{\partial t}{\partial y}\boldsymbol j+\frac{\partial t}{\partial z}\boldsymbol k\right)
    $$

    - **负号的含义**（简答原题）：温度梯度指向温度升高的方向，而热量总是从高温传向低温，两者方向相反，所以加负号。负号保证 $q$ 为正时热量顺着温度降低的方向流动，体现了热力学第二定律。
    - 热流方向总是垂直于等温面。
    - 傅里叶定律只适用于**各向同性**材料；各向异性材料（木材、石墨、复合材料）各方向的 $\lambda$ 不同。

!!! definition "导热系数 $\lambda$"
    由傅里叶定律定义：$\lambda=\dfrac{|\boldsymbol q|}{|\mathrm{grad}\,t|}$，单位 $\mathrm{W/(m\cdot K)}$。物理意义：**单位温度梯度下的热流密度**，表示物质导热能力的大小。

    - 量级：纯金属最大（铜约 400），合金次之，非金属固体、液体、气体依次减小（空气约 0.026）。
    - 随温度变化：**纯金属的 $\lambda$ 一般随温度升高而减小**（晶格振动加剧，阻碍自由电子运动）；气体随温度升高而增大；大多数液体（水除外）随温度升高而减小。
    - **保温材料**：国家标准规定平均温度不高于 350℃ 时 $\lambda$ 不大于 $0.12\ \mathrm{W/(m\cdot K)}$ 的材料。它们大多是多孔材料，孔隙中的空气导热系数很小；受潮后孔隙里换成了水，$\lambda$ 会明显增大，所以保温材料要防潮。

??? example "题 2-44｜导热系数的物理意义；纯金属的导热系数随温度怎么变（湖大 2006 考研）"
    **题目**：简述导热系数 $\lambda$ 的物理意义，并说明温度升高时纯金属的导热系数的大小变化趋势如何？为什么？

    导热系数的定义式由傅里叶定律的数学表达式给出：$\lambda=\dfrac{|\boldsymbol q|}{\left|\frac{\partial t}{\partial n}\boldsymbol n\right|}$。在数值上，它等于在单位温度梯度作用下的物体内热流密度矢量的模。导热系数的值取决于物质的种类和温度等因素。

    纯金属的导热系数随着温度升高反而降低。这是因为金属的导热依赖于自由电子的定向移动，而温度升高加剧了电子的无规则运动，这不利于导热。

    *笔记批注*：金属 $T\uparrow\ \lambda\downarrow$；合金 → 晶格振动为主，$T\uparrow\ \lambda\uparrow$。

### 导热微分方程与热扩散率 { #conduction-equation }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

动画从一个微元小方块的热量收支讲起，推出导热微分方程，重点看**每一项的含义**和**热扩散率 a 为什么决定谁先热透**，最后走一遍泊松方程和拉普拉斯方程。英文配音，配中英字幕，约 3 分 40 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/conduction-equation-video-poster.jpg?v=20261209d" style="width:100%;border-radius:8px">
  <source src="videos/conduction-equation.mp4?v=20261209d" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/conduction-equation.mp4">下载后观看</a>。
</video>

傅里叶定律加上能量守恒，得到导热微分方程。往年简答考过“写出常物性、无内热源的一维导热微分方程，并说明热扩散率的物理意义”。

!!! key-point "导热微分方程（直角坐标）"

    $$
    \underbrace{\rho c\frac{\partial t}{\partial\tau}}_{\text{①}}=\underbrace{\frac{\partial}{\partial x}\left(\lambda\frac{\partial t}{\partial x}\right)+\frac{\partial}{\partial y}\left(\lambda\frac{\partial t}{\partial y}\right)+\frac{\partial}{\partial z}\left(\lambda\frac{\partial t}{\partial z}\right)}_{\text{②}}+\underbrace{\dot\Phi}_{\text{③}}
    $$

    ① 单位时间微元体热力学能的增量；② 单位时间净导入微元体的热量；③ 单位时间内热源的发热量（$\dot\Phi$ 单位 $\mathrm{W/m^3}$，放热为正）。

    逐步简化：

    - **常物性**：$\dfrac{\partial t}{\partial\tau}=a\nabla^2t+\dfrac{\dot\Phi}{\rho c}$
    - **常物性、无内热源**：$\dfrac{\partial t}{\partial\tau}=a\nabla^2t$，一维时为 $\dfrac{\partial t}{\partial\tau}=a\dfrac{\partial^2t}{\partial x^2}$
    - **常物性、稳态、无内热源**：$\nabla^2t=0$（拉普拉斯方程）

!!! note "推导：直角坐标下的微元体能量守恒"
    取微元体 $\mathrm dx\,\mathrm dy\,\mathrm dz$。由傅里叶定律，$x$ 方向导入、导出的热流量为

    $$
    \Phi_x=-\lambda\frac{\partial t}{\partial x}\mathrm dy\,\mathrm dz,\qquad
    \Phi_{x+\mathrm dx}=\Phi_x+\frac{\partial\Phi_x}{\partial x}\mathrm dx
    $$

    所以 $x$ 方向净导入

    $$
    \Phi_x-\Phi_{x+\mathrm dx}=\frac{\partial}{\partial x}\left(\lambda\frac{\partial t}{\partial x}\right)\mathrm dx\,\mathrm dy\,\mathrm dz
    $$

    $y$、$z$ 方向同理。对微元体写能量守恒：**热力学能增量 = 净导入热量 + 内热源发热量**，

    $$
    \rho c\frac{\partial t}{\partial\tau}\mathrm dx\,\mathrm dy\,\mathrm dz=\sum_{x,y,z}\left(\Phi_i-\Phi_{i+\mathrm di}\right)+\dot\Phi\,\mathrm dx\,\mathrm dy\,\mathrm dz
    $$

    两边除以 $\mathrm dx\,\mathrm dy\,\mathrm dz$ 即得导热微分方程。推导依据只有两条：**能量守恒定律和傅里叶定律**（填空原题）。

!!! definition "热扩散率 $a$（导温系数）"

    $$
    a=\frac{\lambda}{\rho c}\quad(\mathrm{m^2/s})
    $$

    分子 $\lambda$ 是导热能力，分母 $\rho c$ 是单位体积升温 1 K 所需的热量。$a$ 越大，热量传进来以后“用来升温自己”的越少、“继续往里传”的越多，物体内部各点温度**趋于一致的速度越快**。$a$ 表示**物体传播温度变化的能力**，只在非稳态导热中起作用。

    $\lambda$ 管“能传多少热”，$a$ 管“温度变化传得多快”。20℃ 时水的 $\lambda$ 约是空气的 23 倍，但空气的 $\rho c$ 小得多，空气的 $a$ 反而约是水的 150 倍。

??? note "圆柱坐标与球坐标的导热微分方程"
    推导思路相同，只是微元体换成 $r\,\mathrm dr\,\mathrm d\varphi\,\mathrm dz$ 或 $r^2\sin\theta\,\mathrm dr\,\mathrm d\theta\,\mathrm d\varphi$。

    圆柱坐标 $(r,\varphi,z)$：

    $$
    \rho c\frac{\partial t}{\partial\tau}=\frac{1}{r}\frac{\partial}{\partial r}\left(\lambda r\frac{\partial t}{\partial r}\right)+\frac{1}{r^2}\frac{\partial}{\partial\varphi}\left(\lambda\frac{\partial t}{\partial\varphi}\right)+\frac{\partial}{\partial z}\left(\lambda\frac{\partial t}{\partial z}\right)+\dot\Phi
    $$

    球坐标 $(r,\theta,\varphi)$：

    $$
    \rho c\frac{\partial t}{\partial\tau}=\frac{1}{r^2}\frac{\partial}{\partial r}\left(\lambda r^2\frac{\partial t}{\partial r}\right)+\frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\lambda\sin\theta\frac{\partial t}{\partial\theta}\right)+\frac{1}{r^2\sin^2\theta}\frac{\partial}{\partial\varphi}\left(\lambda\frac{\partial t}{\partial\varphi}\right)+\dot\Phi
    $$

??? example "题 2-2｜推导导热微分方程依据的基本定律（华中科大 2005 考研）"
    **题目**：试说明推导导热微分方程所依据的基本定律。

    能量守恒定律和傅里叶定律。

??? example "题 2-28｜导热微分方程的依据（浙大 2004 考研，填空）"
    **题目**：导热微分方程的推导依据是＿＿和＿＿。直角坐标下＿＿维、非稳态、无内热源问题的导热微分方程可以表示成＿＿。

    傅里叶定律和能量守恒定律；一维：$\rho c_p\dfrac{\partial t}{\partial\tau}=\dfrac{\partial}{\partial x}\left(\lambda\dfrac{\partial t}{\partial x}\right)$。

??? example "题 2-3｜导热系数与热扩散率的来源、意义和区别（华中科大 2005 考研）"
    **题目**：导热系数和热扩散系数各自从什么公式产生？它们各反映了物质的什么特性？并指出它们的差异。

    导热系数是从傅里叶定律定义出来的一个物性量，它反映了物质的导热性能；热扩散系数是从导热微分方程式定义出来的一个物性量，它反映了物质的热量扩散性能，也就是热流在物体内的渗透的快慢程度。两者的差异在于前者是导热过程的静态特性量，而后者则是导热过程的动态特性量，因而扩散系数反映的是非稳态导热过程的特征。

??? example "题 2-58｜热导率与热扩散系数的定义式、意义和单位（中科院 2009 考研）"
    **题目**：写出热导率和热扩散系数的定义式，并给出两者的物理意义和单位。

    导热系数的定义式由傅里叶定律的数学表达式给出：$\lambda=\dfrac{|\boldsymbol q|}{\left|\frac{\partial t}{\partial n}\boldsymbol n\right|}$。它等于在单位温度梯度作用下物体内热流密度矢量的模，单位为 $\mathrm{W/(m\cdot K)}$。

    热扩散率的定义式为 $a=\lambda/(\rho c)$。它的物理意义是材料传播温度变化能力大小的指标，单位为 $\mathrm{m^2/s}$。

??? example "题 2-30｜描述温度“扯平”能力的物性量（浙大 2001 考研，填空）"
    **题目**：描述导热物体内部温度扯平能力的物性量叫＿＿，它由＿＿物性量决定，其定义式为＿＿。

    热扩散率（导温系数）；物体的导热系数 $\lambda$、密度 $\rho$、比热容 $c$；$a=\dfrac{\lambda}{\rho c}$。

??? example "题 2-64｜热扩散率与物体内部温差（清华 2006–2007 期末，选择）"
    **题目**：在同样的加热或冷却条件下，（　）。A. 物体内部各处温度差别愈小，则其导温系数 $a$ 值愈大　B. 物体内部各处温度差别愈大，则其导温系数 $a$ 值愈大　C. 热系数 $\lambda$ 值及热容量 $\rho c$ 愈大，则 $a$ 愈大。

    **答案：A**。

??? example "题 2-54｜导热微分方程各项的物理意义（重大 2005 考研）"
    **题目**：空间直角坐标系中的导热微分方程 $\rho c\dfrac{\partial t}{\partial\tau}=\dfrac{\partial}{\partial x}\left(\lambda\dfrac{\partial t}{\partial x}\right)+\dfrac{\partial}{\partial y}\left(\lambda\dfrac{\partial t}{\partial y}\right)+\dfrac{\partial}{\partial z}\left(\lambda\dfrac{\partial t}{\partial z}\right)+\dot\Phi$，根据下列各条件分别简化该方程式。(1) 导热体内物性参数为常数，无内热源。(2) 二维稳态温度场，无内热源。(3) 导热体内物性参数为常数，一维稳态温度场。

    (1) $\dfrac{\partial t}{\partial\tau}=a\left(\dfrac{\partial^2t}{\partial x^2}+\dfrac{\partial^2t}{\partial y^2}+\dfrac{\partial^2t}{\partial z^2}\right)$

    (2) $\dfrac{\partial}{\partial x}\left(\lambda\dfrac{\partial t}{\partial x}\right)+\dfrac{\partial}{\partial y}\left(\lambda\dfrac{\partial t}{\partial y}\right)=0$

    (3) $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$

??? example "题 2-50｜能量方程与固体导热微分方程的区别（重大 2008 考研）"
    **题目**：能量微分方程 $\dfrac{\mathrm{d}t}{\mathrm{d}\tau}=a\left(\dfrac{\partial^2t}{\partial x^2}+\dfrac{\partial^2t}{\partial y^2}\right)$ 与固体导热微分方程 $\dfrac{\partial t}{\partial\tau}=a\left(\dfrac{\partial^2t}{\partial x^2}+\dfrac{\partial^2t}{\partial y^2}\right)$ 物理意义上有何区别？什么情况下能量微分方程可以转化为固体导热微分方程？

    固体导热微分方程是在固体中取微元体，按照能量守恒定律，在任一时间间隔内有以下热平衡关系：导入微元体的总热量 + 微元体内热源的生成热 = 导出微元体的总热量 + 微元体热力学能的增加。对于导热系数为常数、无内热源的二维问题，可以得到固体导热微分方程。由此可知，固体导热问题研究的对象是固体或静止流体。

    能量微分方程是在固体导热微分方程的基础上，考虑宏观流动造成的影响，通过集中参数法分析，可得到如下能量微分方程：

    $$
    \frac{\mathrm{d}t}{\mathrm{d}\tau}=\frac{\partial t}{\partial\tau}+u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}=a\left(\frac{\partial^2t}{\partial x^2}+\frac{\partial^2t}{\partial y^2}\right)
    $$

    对比上面两条方程可知，当 $u=0$、$v=0$ 时，即对于静止流体问题，两条方程可以相互转化。

??? example "题 2-6｜方程中不含物性，温度分布就与物性无关吗（西交 2005 考研）"
    **题目**：常物性、无内热源的稳态导热方程 $\nabla^2t=0$ 中不包含任何物性量，这是否说明导热物体中的温度分布与导热物体的物性无关，为什么？

    常物性、无内热源的导热微分方程公式是导热微分方程的一般形式的简化结果，公式中只有在物体的导热率为常数时，才能简化为 $\nabla^2t=0$。若导热系数不为常数，则上式便不成立。故上式不能说明物体中的温度分布与物性无关。

    *笔记批注*：可能 $\lambda=\lambda(t)$，此时方程是 $\dfrac{\mathrm{d}}{\mathrm{d}x}\left(\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}\right)$ 的形式。

??? example "题 2-56｜稳态导热时内部温度能否低于表面最低温度（西工大 2001 考研）"
    **题目**：在稳态、常物性、无内热源的导热中，物体内部某一点的温度是否会低于其表面上任意一点的温度？为什么？

    不可能。假设物体内部某一点的温度低于其表面上任意一点的温度，那么分析该点的传热过程，只存在从外界吸热，这显然不满足能量守恒定律。所以，在稳态、常物性、无内热源的导热中，物体内部某一点的温度不可能低于其表面上任意一点的温度。

### 定解条件 { #boundary-conditions }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：背熟</span></div>

解具体问题还要给**定解条件**：非稳态问题要有**初始条件**（$\tau=0$ 时的温度分布），所有问题都要有**边界条件**。

!!! key-point "三类边界条件"
    | 类别 | 给定什么 | 数学表达 | 边界处温度曲线的特征 |
    |---|---|---|---|
    | 第一类 | 边界温度 | $t_w=f(\tau)$，常见 $t_w=$ 常数 | 端点固定 |
    | 第二类 | 边界热流密度 | $-\lambda\left(\dfrac{\partial t}{\partial n}\right)_w=q_w$ | 端点斜率固定；**绝热**时 $q_w=0$，曲线在边界处水平 |
    | 第三类 | 周围流体的 $h$ 和 $t_f$ | $-\lambda\left(\dfrac{\partial t}{\partial n}\right)_w=h\,(t_w-t_f)$ | 边界处切线的延长线通过流体外侧的一个定点 $(\lambda/h,\ t_f)$ |

    第三类边界条件的两个极限：$h\to\infty$ 时 $t_w\to t_f$，变成第一类；$h\to0$ 时变成绝热。两种材料紧密接触的界面上，还有温度和热流密度都连续的**界面连续条件**。

??? example "题 2-31｜三类边界条件（浙大 2001 考研，填空）"
    **题目**：确定导热方程的定解条件中有边界条件，常用的有三种：

    第一类：规定了边界上的温度值，$t_w=\text{const}$；第二类：规定了边界上的热流密度值，$q_w=\text{const}$；第三类：规定了边界上物体与周围流体间的表面传热系数 $h$ 以及周围流体的温度 $t_f$，$-\lambda\dfrac{\partial t}{\partial n}=h(t_w-t_f)$。

??? example "题 2-60｜三类边界条件及边界处的温度示意图（中科院 2008 考研）"
    **题目**：给出一维传热中常见的三种边界条件，并画出边界处温度分布的示意图。

    (1) 规定了边界上的温度值，如图 2-33 所示，规定边界温度保持常数，即 $t_w=\text{常量}$。

    (2) 规定了边界上的热流密度值，如图 2-34 所示，规定边界上的热流密度保持定值，即 $q_w=-\lambda\dfrac{\partial t}{\partial x}\Big|_{x=0}=\text{常数}$。

    (3) 规定了边界上物体与周围流体间的表面传热系数 $h$ 及周围流体的温度 $t_f$。如图 2-35 所示，第三类边界条件可表示为 $-\lambda\dfrac{\partial t}{\partial n}\Big|_{x=0}=h(t_w-t_f)$。

### 通过平壁、圆筒壁、球壳的导热 { #steady-1d }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

动画回答一个问题：圆管壁厚正中间的温度是不是内外壁的平均值？重点看**热流密度随半径变小**，所以温度分布从直线变成**对数曲线**。英文配音，配中英字幕，约 2 分 30 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/cylinder-wall-video-poster.jpg?v=20261210c" style="width:100%;border-radius:8px">
  <source src="videos/cylinder-wall.mp4?v=20261210c" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/cylinder-wall.mp4">下载后观看</a>。
</video>

回忆卷计算第 1 题考过三层平壁求导热量。三种几何都假定**稳态、常物性、无内热源、一维**。

!!! key-point "单层与多层平壁"
    $\dfrac{\mathrm d^2t}{\mathrm dx^2}=0$，边界 $x=0$ 处 $t=t_1$、$x=\delta$ 处 $t=t_2$，温度呈**直线**分布：

    $$
    t=t_1-\frac{t_1-t_2}{\delta}x,\qquad q=\frac{\lambda(t_1-t_2)}{\delta},\qquad R=\frac{\delta}{\lambda A}
    $$

    $n$ 层平壁（层间接触良好）热阻串联：

    $$
    q=\frac{t_1-t_{n+1}}{\displaystyle\sum_{i=1}^{n}\frac{\delta_i}{\lambda_i}}
    $$

    求出 $q$ 后，任意一层界面温度可由 $t_{i+1}=t_i-q\dfrac{\delta_i}{\lambda_i}$ 逐层推出。**同一个 $q$ 下，导热系数小的那层温度降得多、温度线更陡**。看温度曲线判断各层 $\lambda$ 大小，用的就是这条。

!!! key-point "单层与多层圆筒壁"
    $\dfrac{1}{r}\dfrac{\mathrm d}{\mathrm dr}\left(r\dfrac{\mathrm dt}{\mathrm dr}\right)=0$，解得 $t=c_1\ln r+c_2$，温度呈**对数曲线**分布：

    $$
    \Phi=\frac{2\pi\lambda l\,(t_1-t_2)}{\ln(r_2/r_1)},\qquad R=\frac{\ln(d_2/d_1)}{2\pi\lambda l}
    $$

    多层圆筒壁：$\Phi=\dfrac{2\pi l\,(t_1-t_{n+1})}{\sum\limits_{i=1}^{n}\dfrac{1}{\lambda_i}\ln\dfrac{d_{i+1}}{d_i}}$。

    **考试不给这个公式。**

    **分析曲线凹向的方法**：稳态时 $\Phi=-\lambda\cdot2\pi rl\dfrac{\mathrm dt}{\mathrm dr}$ 处处相等。半径越大面积越大，$\left|\dfrac{\mathrm dt}{\mathrm dr}\right|$ 就越小，所以温度曲线在内侧陡、外侧缓。注意圆筒壁的 $q$ 随 $r$ 变化，**只有 $\Phi$ 是常数**。

!!! key-point "球壳"
    $\Phi=-\lambda\cdot4\pi r^2\dfrac{\mathrm dt}{\mathrm dr}=$ 常数，分离变量积分：

    $$
    \Phi=\frac{4\pi\lambda\,(t_1-t_2)}{\dfrac{1}{r_1}-\dfrac{1}{r_2}},\qquad R=\frac{1}{4\pi\lambda}\left(\frac1{r_1}-\frac1{r_2}\right)
    $$

!!! definition "接触热阻"
    两个固体表面接触时，实际只在一些凸点上真正接触，其余是充满空气的缝隙。热量穿过界面时多出来的阻力叫**接触热阻**，表现为界面两侧有一个温度突降。增大压紧力、降低表面粗糙度、在界面涂导热硅脂或垫软金属箔都能减小它。

!!! warning "易错：圆筒壁和平壁的热阻谁大"
    同材料、同厚度、平壁面积取圆筒**内**表面积时，圆筒壁的热阻**更小**。因为 $\ln(1+x)<x$：

    $$
    R_{\text{筒}}=\frac{\ln\left(1+\frac{2\delta}{d_1}\right)}{2\pi\lambda l}<\frac{2\delta/d_1}{2\pi\lambda l}=\frac{\delta}{\lambda\,\pi d_1l}=R_{\text{平}}
    $$

    圆筒外侧的导热面积比内表面大，热量越走越宽。不少参考书这道选择题的答案给错了，见下面的题 2-41。

??? example "题 2-29｜由热流密度求木板的导热系数（浙大 2004 考研，填空）"
    **题目**：如果测得通过一块厚 50 mm 的大木板的热流密度为 $40\ \mathrm{W/m^2}$，木板两侧的表面温度分别为 40℃ 和 20℃，则该木板的导热系数为＿＿。若将加热热流密度提高到 $80\ \mathrm{W/m^2}$，该木板的一侧表面温度为 25℃，则另外一侧的表面温度应为＿＿。

    $q=\lambda\dfrac{\Delta t}{\delta}$：$40=\lambda\dfrac{20}{0.05}\Rightarrow\lambda=0.1\ \mathrm{W/(m\cdot K)}$；$80=0.1\times\dfrac{\Delta t}{0.05}\Rightarrow\Delta t=40\,^\circ\mathrm{C}$，另一侧 $65\,^\circ\mathrm{C}$。

??? example "题 2-35｜三层复合炉墙求中间层导热系数（浙大 2005 考研）"
    **题目**：有个复合炉墙由三层材料组成，其中 A、C 两种材料的导热系数和厚度已知，分别为：$k_A=20\ \mathrm{W/(m\cdot K)}$，$k_C=50\ \mathrm{W/(m\cdot K)}$，$L_A=0.30\ \mathrm{m}$，$L_C=0.15\ \mathrm{m}$；处于中间层的材料 B 的厚度为 $0.15\ \mathrm{m}$。稳态条件下炉墙两侧裸露表面的温度已知，分别为 $T_{s,o}=20\,^\circ\mathrm{C}$，$T_{s,i}=600\,^\circ\mathrm{C}$，炉内烟气的复合传热系数为 $25\ \mathrm{W/(m^2\cdot K)}$，烟气温度 $T_\infty=800\,^\circ\mathrm{C}$，试问：(1) 材料 B 的导热系数是多少？(2) 画出该复合炉墙的热阻图，并在图上标出各个节点的温度、热流量和热阻的大小。

    (1) 热流密度由烟气侧对流给出：$q=h(T_\infty-T_{s,i})=25\times200=5000\ \mathrm{W/m^2}$。又

    $$
    q=\frac{T_{s,i}-T_{s,o}}{R}=\frac{580\ \mathrm{K}}{L_A/k_A+L_C/k_C+L_B/\lambda_B}\ \Rightarrow\ \lambda_B=1.53\ \mathrm{W/(m\cdot K)}
    $$

    (2) 热阻网络（单位面积）：烟气 $T_\infty=800$℃ —（$1/h=0.04\ \mathrm{(m^2\cdot K)/W}$）— $T_{s,i}=600$℃ —（$L_A/k_A=0.015$）— $T_{B,A}=525$℃ —（$L_B/\lambda_B=0.098$）— $T_{C,B}=35$℃ —（$L_C/k_C=0.003$）— $T_{s,o}=20$℃；$q=5000\ \mathrm{W/m^2}$。

??? example "题 2-27｜由双层平壁的温度线判断导热系数大小（浙大 2005 考研，填空）"
    **题目**：如图 2-23 所示的双层平壁中的稳态温度分布判断两种材料的导热系数相对大小为＿＿。

    $\lambda_A<\lambda_B$（$q=-\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}$ 相同，A 层温度曲线斜率更大，故 $\lambda_A$ 更小）。

??? example "题 2-80｜铜壁与木壁的温度分布是否相同（石大华东 2005–2006 期末）"
    **题目**：两块厚度相同的无限大平壁，分别由金属铜和木头制成。若保持其两侧表面温度对应相等，那么，在常物性、稳态导热的情况下两平壁内的温度分布是否相同？为什么？

    相同。因为对于常物性、无内热源的无限大平壁的稳态导热，第一类边界条件下其温度分布仅取决于边界温度，而与材料的导热系数无关。

??? example "题 2-41｜圆筒壁与平壁的热阻比较（湖大 2006 考研，选择）"
    **题目**：试将圆筒壁的热阻与同材料、同厚度的平壁的热阻进行比较，如果温度条件相同，而平面的面积等于圆筒的内表面，则（　）是正确的。A. 平壁的热阻较小　B. 平壁的热阻较大　C. 二者的热阻相等　D. 缺少条件，不好比较

    **答案：B**（平壁的热阻较大）。

    设圆筒内径 $d_1$、厚度 $\delta$、长度 $l$，外径 $d_2=d_1+2\delta$；平壁面积取圆筒内表面积 $\pi d_1l$：

    $$
    R_{\text{平}}=\frac{\delta}{\lambda\pi d_1l},\qquad
    R_{\text{筒}}=\frac{\ln\left(1+\frac{2\delta}{d_1}\right)}{2\pi\lambda l}<\frac{2\delta/d_1}{2\pi\lambda l}=R_{\text{平}}
    $$

    这里用到了 $\ln(1+x)<x$。圆筒外侧的导热面积比内表面大，所以热阻更小。

    原书答案给的是 A，推导时把不等号方向写反了；原笔记在旁边批注了“半径越大、面积越大”，也是在质疑这个答案。

??? example "题 2-51｜圆筒壁温度曲线的凹向（重大 2007 考研）"
    **题目**：如图 2-29 所示，通过圆筒壁的一维稳态导热，设壁的导热系数为常数，壁温 $t_{w1}<t_{w2}$，圆筒壁内半径之比 $r_1/r_2=0.9$。试求：(1) 绘出壁内的温度分布曲线。(2) 内外壁表面温度梯度的比值。

    $\Phi=-\lambda A\dfrac{\mathrm{d}t}{\mathrm{d}r}=-\lambda\cdot2\pi rl\dfrac{\mathrm{d}t}{\mathrm{d}r}=\text{const}$，$A\downarrow$ 则 $\left|\dfrac{\mathrm{d}t}{\mathrm{d}r}\right|\uparrow$（越靠内侧越陡）。

    $$
    \left|\frac{(\mathrm{d}t/\mathrm{d}r)_{r=r_2}}{(\mathrm{d}t/\mathrm{d}r)_{r=r_1}}\right|=\frac{r_1}{r_2}=0.9
    $$

??? example "题 2-47｜圆管壁的传热热流计算（南航 2000 考研）"
    **题目**：计算圆管壁的传热热流。已知管内流体温度为 90℃，$h_1=10^4\ \mathrm{W/(m^2\cdot K)}$，直径 $d_1=50\ \mathrm{mm}$；管外流体温度为 20℃，$h_2=100\ \mathrm{W/(m^2\cdot K)}$，直径 $d_2=58\ \mathrm{mm}$；导热系数 $\lambda=50\ \mathrm{W/(m\cdot K)}$，管长为 1 m。

    本问题可以通过热阻分析法求解，$\Phi=\dfrac{\Delta t}{R_{h_1}+R_\lambda+R_{h_2}}$。

    - 圆管内侧换热热阻：$R_{h_1}=\dfrac{1}{\pi d_1h_1l}=\dfrac{1}{\pi\times0.05\times10^4}=6.37\times10^{-4}\ \mathrm{K/W}$
    - 圆管管壁导热热阻：$R_\lambda=\dfrac{\ln(d_2/d_1)}{2\pi\lambda l}=\dfrac{\ln(58/50)}{2\pi\times50\times1}=4.72\times10^{-4}\ \mathrm{K/W}$
    - 圆管外侧换热热阻：$R_{h_2}=\dfrac{1}{\pi d_2h_2l}=\dfrac{1}{\pi\times0.058\times100}=5.49\times10^{-2}\ \mathrm{K/W}$

    $$
    \Phi=\frac{t_1-t_2}{R_\Sigma}=\frac{90-20}{6.37\times10^{-4}+4.72\times10^{-4}+5.49\times10^{-2}}=1250\ \mathrm{W}
    $$

??? example "题 2-19｜名词解释：接触热阻（东南 2002 考研）"
    **题目**：名词解释：接触热阻

    如图所示，两个名义上互相接触的固体表面，实际上接触仅发生在一些离散的面积元上，在未接触的界面之间的间隙中充满空气，热量将以导热的方式穿过这种气隙层。这种情况下与两固体表面真正完全接触相比，增加了附加的传热阻力，称为接触热阻。

    *笔记批注*：接触面实际上在界面之间存在间隙，其中充满空气，在传热过程中作为附加热阻，增加传热阻力。

### 变导热系数与变截面 { #variable-lambda }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会判断曲线凹向</span></div>

动画看 λ 随温度变化时，平壁里的温度分布是**向上凸还是向下凹**：哪侧 λ 大，哪侧曲线就平。最后讲怎么用平均温度下的 λ 算热流。英文配音，配中英字幕，约 2 分 30 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/variable-lambda-video-poster.jpg?v=20261210d" style="width:100%;border-radius:8px">
  <source src="videos/variable-lambda.mp4?v=20261210d" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/variable-lambda.mp4">下载后观看</a>。
</video>

截面积或导热系数沿热流方向变化时，不用解微分方程，直接对傅里叶定律分离变量积分：

$$
\Phi\int_{x_1}^{x_2}\frac{\mathrm dx}{A(x)}=-\int_{t_1}^{t_2}\lambda(t)\,\mathrm dt
\quad\Rightarrow\quad
\Phi=\frac{\bar\lambda\,(t_1-t_2)}{\displaystyle\int_{x_1}^{x_2}\frac{\mathrm dx}{A(x)}}
$$

其中 $\bar\lambda$ 是 $\lambda(t)$ 在 $t_1$–$t_2$ 间的积分平均值。代入 $A=2\pi rl$ 或 $A=4\pi r^2$，就回到上一节的圆筒壁、球壳公式。

!!! key-point "线性变导热系数 $\lambda=\lambda_0(1+bt)$"
    - **平均导热系数**正好等于算术平均温度下的值：$\bar\lambda=\lambda_0\left(1+b\dfrac{t_1+t_2}{2}\right)$。所以照常数 $\lambda$ 的公式算，只要把 $\lambda$ 换成 $\bar\lambda$。
    - **温度曲线的凹向**：平壁中 $q=-\lambda(t)\dfrac{\mathrm dt}{\mathrm dx}$ 处处相等，$\lambda$ 大的地方温度梯度小。设 $t_1>t_2$：$b>0$ 时，沿 $x$ 温度降低、$\lambda$ 变小、曲线越来越陡，**向上凸**；$b<0$ 时反过来，**向下凹**；$b=0$ 是直线。
    - 反过来也能用：实验测得 $\dfrac{\mathrm d^2t}{\mathrm dx^2}$ 的正负，就能判断 $\lambda$ 随温度是增大还是减小（题 2-61）。

??? example "题 2-32｜线性变导热系数取什么温度下的值（浙大 2001 考研，填空）"
    **题目**：在求解热阻时，常碰到变导热系数的情况。当材料的导热系数为温度的线性函数，常取＿＿温度下的导热系数作为平均值。

    算术平均温度（即 $t=\dfrac{t_1+t_2}{2}$ 下的导热系数）。

??? example "题 2-46｜导热系数随温度变化的平壁热流（南航 2000 考研）"
    **题目**：已知平壁两侧温度分别为 $T_1$ 和 $T_2$，壁厚为 $\delta$，材料的导热系数与温度的关系为 $\lambda=\lambda_0(1+bT)$，$\lambda_0$ 和 $b$ 为常数，无内热源。试通过平壁的热流密度表达式。

    根据傅里叶定律 $q=-\lambda\dfrac{\mathrm{d}T}{\mathrm{d}x}=-\lambda_0(1+bT)\dfrac{\mathrm{d}T}{\mathrm{d}x}$，分离变量，两边积分：$q\displaystyle\int_0^\delta\mathrm{d}x=\int_{T_1}^{T_2}-\lambda_0(1+bT)\,\mathrm{d}T$，

    $$
    q=\frac{\lambda_0}{\delta}\left(T+\frac{b}{2}T^2\right)\bigg|_{T_2}^{T_1}=\frac{\lambda_0}{\delta}(T_1-T_2)\left\{1+\frac{b}{2}(T_1+T_2)\right\}
    $$

??? example "题 2-61｜由温度曲线的凹凸判断导热系数随温度的变化（中科大 2000 考研，题号推定）"
    **题目**：已知一根一维均质棒，在稳态、无内热源条件下，实验发现 $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}<0$，试判断棒材的导热系数 $\lambda(t)$ 随 $t$ 增大呢，还是减小？

    根据傅里叶定律 $q=-\lambda(t)\dfrac{\mathrm{d}t}{\mathrm{d}x}$，稳态下 $q$ 为常数，两边对 $x$ 求导：

    $$
    0=\frac{\mathrm{d}\lambda}{\mathrm{d}t}\left(\frac{\mathrm{d}t}{\mathrm{d}x}\right)^2+\lambda\frac{\mathrm{d}^2t}{\mathrm{d}x^2}
    $$

    因为 $\lambda>0$、$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}<0$，所以 $\dfrac{\mathrm{d}\lambda}{\mathrm{d}t}>0$。由此可以判断，棒材的导热系数 $\lambda(t)$ 随 $t$ 增大。

??? example "题 2-7｜变截面物体的温度分布定性画法（西交 2004 考研）"
    **题目**：定性绘出稳态导热条件下所示物体内的温度分布并说明理由。设物体导热系数 $\lambda$ 为常数。（图：截面积沿 $x$ 增大的绝热侧面物体，左端 $T_1$、右端 $T_2$，$T_1>T_2$。）

    $\Phi=-\lambda A(x)\dfrac{\mathrm{d}t}{\mathrm{d}x}=\text{const}$，$A(x)\uparrow$，所以 $\left|\dfrac{\mathrm{d}t}{\mathrm{d}x}\right|\downarrow$：温度曲线从左到右越来越平缓。

### 有内热源的一维导热 { #internal-heat-source }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会推导</span></div>

电阻发热、核燃料、化学反应都相当于内热源。有内热源时，热量边走边“加料”，**热流密度不再处处相等**，温度分布从直线变成抛物线。

!!! key-point "平壁：中心对称面绝热、外表面对流"
    取对称面为 $x=0$，平壁半厚 $\delta$：

    $$
    \frac{\mathrm d^2t}{\mathrm dx^2}+\frac{\dot\Phi}{\lambda}=0;\qquad x=0:\ \frac{\mathrm dt}{\mathrm dx}=0;\qquad x=\delta:\ -\lambda\frac{\mathrm dt}{\mathrm dx}=h\,(t-t_f)
    $$

    积分两次并代入边界条件：

    $$
    t=\frac{\dot\Phi}{2\lambda}\left(\delta^2-x^2\right)+\frac{\dot\Phi\delta}{h}+t_f,\qquad q=\dot\Phi x
    $$

    - 壁面温度 $t_w=t_f+\dfrac{\dot\Phi\delta}{h}$，就是“半厚内全部发热量 $\dot\Phi\delta$ 都要靠对流散走”。
    - 最高温度在对称面：$t_{\max}=t_w+\dfrac{\dot\Phi\delta^2}{2\lambda}$。
    - 与无内热源相比：温度由直线变为**抛物线**；$q=\dot\Phi x$ 随位置线性增大，**不是常数**。

!!! key-point "实心圆柱：外表面温度为 $t_w$"

    $$
    \frac{1}{r}\frac{\mathrm d}{\mathrm dr}\left(r\frac{\mathrm dt}{\mathrm dr}\right)+\frac{\dot\Phi}{\lambda}=0
    \ \Rightarrow\
    t=t_w+\frac{\dot\Phi}{4\lambda}\left(r_1^2-r^2\right),\qquad t_{\max}=t_w+\frac{\dot\Phi r_1^2}{4\lambda}
    $$

    对比记忆：平壁是 $\dfrac{\dot\Phi\delta^2}{2\lambda}$，圆柱是 $\dfrac{\dot\Phi r^2}{4\lambda}$，球是 $\dfrac{\dot\Phi r^2}{6\lambda}$。分母的 2、4、6 对应一维、二维、三维散热。

??? example "题 2-21｜一侧绝热、有内热源平壁的最高温度（东南 2002 考研）"
    **题目**：一个厚度 7 cm 的平壁，一侧绝热，另一侧暴露于温度为 30℃ 的流体中，内热源 $\dot\Phi=0.3\times10^6\ \mathrm{W/m^3}$。对流换热表面的传热系数为 $450\ \mathrm{W/(m^2\cdot K)}$，平壁的导热系数为 $18\ \mathrm{W/(m\cdot K)}$。试确定平壁中的最高温度及其位置。

    $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0\Rightarrow t=-\dfrac{\dot\Phi}{2\lambda}x^2+c_1x+c_2$。边界：$x=0,\ \dfrac{\mathrm{d}t}{\mathrm{d}x}=0$（绝热面）；$x=\delta,\ \dot\Phi\delta=h(t-t_f)$。得 $c_1=0$，$c_2=\dfrac{\dot\Phi\delta^2}{2\lambda}+\dfrac{\dot\Phi\delta}{h}+t_f$，

    $$
    t=\frac{\dot\Phi}{2\lambda}(\delta^2-x^2)+t_f+\frac{\dot\Phi\delta}{h}
    $$

    最高温度在绝热面 $x=0$ 处（补算）：$t_{\max}=\dfrac{0.3\times10^6\times0.07^2}{2\times18}+30+\dfrac{0.3\times10^6\times0.07}{450}\approx40.8+30+46.7\approx117.5\,^\circ\mathrm{C}$。

??? example "题 2-13｜有内热源大平壁的温度分布（上交 2002 考研）"
    **题目**：厚 $\delta=10\ \mathrm{cm}$、内热源 $\dot\Phi=3\times10^4\ \mathrm{W/m^3}$ 的大平壁的一个表面 $x=0$ 为绝热面，另一个表面 $x=\delta$ 暴露于 $t_\infty=25\,^\circ\mathrm{C}$ 的空气之中。已知空气与壁面之间的对流传热系数 $h=50\ \mathrm{W/m^2}$，壁的导热系数 $\lambda=3\ \mathrm{W/(m\cdot K)}$。(1) 写出平壁的稳态导热微分方程及边界条件。(2) 计算最高壁温 $t_{\max}$。

    (1) $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$，边界：$x=0,\ \dfrac{\mathrm{d}t}{\mathrm{d}x}=0$；$x=\delta,\ \dot\Phi\delta=h(t-t_\infty)$（含源的边界）。

    (2) $t=-\dfrac{\dot\Phi}{2\lambda}x^2+c_1x+c_2$，$c_1=0$；$-\dfrac{\dot\Phi}{2\lambda}\delta^2+c_2=t_\infty+\dfrac{\dot\Phi\delta}{h}$，所以

    $$
    t=\frac{\dot\Phi}{2\lambda}(\delta^2-x^2)+t_\infty+\frac{\dot\Phi\delta}{h}
    $$

    最高温度在 $x=0$：$t_{\max}=t_{x=0}=\dfrac{\dot\Phi\delta^2}{2\lambda}+t_\infty+\dfrac{\dot\Phi\delta}{h}=\dfrac{3\times10^4\times0.1^2}{2\times3}+25+\dfrac{3\times10^4\times0.1}{50}=50+25+60=135\,^\circ\mathrm{C}$（补算）。

??? example "题 2-53｜两侧定温、有内热源平壁的数学描写与温度分布（重大 2006 考研）"
    **题目**：如图 2-31 所示坐标，一厚度为 $\delta$、导热系数 $\lambda$ 为常数的大平壁，壁内具有均匀内热源 $\dot\Phi$，壁两侧分别维持恒定温度 $t_{w1}$ 和 $t_{w2}$。试求：(1) 建立一导热问题完整的数学描写（即写出微分方程式和求解所需定解条件）。(2) 推导出温度分布表达式。(3) 若 $\delta=0.48\ \mathrm{m}$，$\lambda=0.96\ \mathrm{W/(m\cdot ^\circ C)}$，$\dot\Phi=200\ \mathrm{W/m^3}$，$t_{w1}=36\,^\circ\mathrm{C}$，$t_{w2}=24\,^\circ\mathrm{C}$，求壁内最高温度点位置及最高温度，并在图上绘出温度分布线。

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

??? example "题 2-37｜由温度分布式反求内热源和边界热流（九校联考 2002 考研）"
    **题目**：一块大平板，厚度 $\delta=5\ \mathrm{cm}$，有内热源 $\dot\Phi$，平板中的一维稳态温度分布为 $t=b+cx^2$，式中 $b=200\,^\circ\mathrm{C}$，$c=-200\ \mathrm{K/m^2}$。假定平板的导热系数 $\lambda=50\ \mathrm{W/(m\cdot K)}$，试确定：(1) 平板中内热源 $\dot\Phi$ 之值。(2) $x=0$ 和 $x=\delta$ 边界处的热流密度。

    (1) $\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$，$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}=2c$，所以 $\dot\Phi=-2c\lambda=20000\ \mathrm{W/m^3}$。

    (2) $\dfrac{\mathrm{d}t}{\mathrm{d}x}=2cx$：$q_{x=0}=-\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}\Big|_{x=0}=0$；$q_{x=\delta}=-\lambda\cdot2c\delta=1000\ \mathrm{W/m^2}$。

??? example "题 2-17｜有内热源平板两侧热流与表面传热系数的比较（上交 2000 考研）"
    **题目**：有均匀内热源的无限大平板稳态导热的边界条件及温度分布如图 2-15 所示。(1) 画出 $q_1$ 及 $q_2$ 的方向。(2) 比较 $q_1$ 及 $q_2$ 的大小。(3) 比较 $h_1$ 及 $h_2$ 的大小（“比较”值 <、= 或 >）。

    （图：抛物线形温度分布，最高点偏向左侧，左面 $h_1$、$t_{f1}$，右面 $h_2$、$t_{f2}=t_{f1}$。）

    (1) 热流由最高温度处向两侧流出：$q_1$ 向左，$q_2$ 向右。
    (2) $|q|=\lambda\left|\dfrac{\mathrm{d}t}{\mathrm{d}x}\right|$，看斜率：右侧更陡，所以 $q_2>q_1$。
    (3) 边界 $-\lambda\dfrac{\mathrm{d}t}{\mathrm{d}x}\Big|_w=h(t_w-t_f)$，两侧流体温度相同，$q_2>q_1$ 而壁温差也更大的一侧需比较，原笔记结论：$h_2>h_1$。

??? example "题 2-11｜有内热源圆球的温度分布（北科大 2007 考研）"
    **题目**：半径为 $r_s$ 的圆球，其热导率（导热系数）为 $\lambda$，单位体积热量为 $\dot\Phi$，浸在温度为 $t_f$ 的流体中，流体与球表面间的对流传热系数为 $h$。求稳态时圆球内的温度分布，并计算当 $r_s=0.1\ \mathrm{m}$，$\lambda=4.5\ \mathrm{W/(m\cdot K)}$，$\dot\Phi=5000\ \mathrm{W/m^3}$，$h=15\ \mathrm{W/(m^2\cdot K)}$，$t_f=20\,^\circ\mathrm{C}$ 时，球内的最高温度。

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

??? example "题 2-23｜有内热源圆球浸在流体中的温度分布（东南 2000 考研）"
    **题目**：半径为 $r_s$ 的圆球，其热导率为 $\lambda$，单位体积发热量为 $\dot\Phi$，浸在温度为 $t_f$ 的流体中，流体与球表面间的对流换热系数为 $h$。求稳态时：(1) 圆球内的温度分布；(2) 当 $r_s=0.1\ \mathrm{m}$，$\lambda=4.5\ \mathrm{W/(m\cdot K)}$，$\dot\Phi=5000\ \mathrm{W/m^3}$，$h=15\ \mathrm{W/(m^2\cdot K)}$，$t_f=20\,^\circ\mathrm{C}$ 时，球内的最高温度。

    与【2-11】同一题。用体积法（热平衡）：半径 $r$ 内的发热量等于通过该球面的导热量，$\dfrac43\pi r^3\dot\Phi=-\lambda\cdot4\pi r^2\dfrac{\mathrm{d}t}{\mathrm{d}r}\Rightarrow-\dfrac13\dfrac{\dot\Phi}{\lambda}r=\dfrac{\mathrm{d}t}{\mathrm{d}r}\Rightarrow t=-\dfrac{\dot\Phi}{6\lambda}r^2+C$。边界 $r=r_s$：$\dot\Phi\cdot\dfrac43\pi r_s^3=h\cdot4\pi r_s^2(t_s-t_f)$，得 $t_s=\dfrac{\dot\Phi r_s}{3h}+t_f$，$C=\dfrac{\dot\Phi}{6\lambda}r_s^2+\dfrac{\dot\Phi r_s}{3h}+t_f$，

    $$
    t=\frac{\dot\Phi}{6\lambda}(r_s^2-r^2)+\frac{\dot\Phi r_s}{3h}+t_f
    $$

    数值结果见【2-11】，$t_{\max}\approx33.0\,^\circ\mathrm{C}$。

### 肋片导热 { #fins }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

动画从“把散热片加长一倍，散热量几乎不变”讲起，推出肋片微分方程和端部绝热的解，重点看 **th(mH) 曲线**、**肋效率**，以及**肋片为什么加在 h 小的一侧**。英文配音，配中英字幕，约 5 分 50 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/fins-video-poster.jpg?v=20261209d" style="width:100%;border-radius:8px">
  <source src="videos/fins.mp4?v=20261209d" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/fins.mp4">下载后观看</a>。
</video>

**肋片**是贴在表面上的扩展体（散热片、翅片），用来增大传热面积。热量沿肋高方向导热，同时从侧面以对流散走。肋很薄，截面上温度可看成均匀，所以按“带负内热源的一维导热”处理。

前人整理的范围里，2.4.2 只考**等截面直肋的效率和肋面总效率**。下面的推导要能自己写出来。

!!! note "等截面直肋的推导"
    设肋高 $H$、截面积 $A_c$、截面周长 $P$，肋根温度 $t_0$，流体温度 $t_\infty$，表面传热系数 $h$，**肋端绝热**。

    **① 把侧面散热折算成负内热源。** 长 $\mathrm dx$ 的一段侧面散热 $hP\,\mathrm dx\,(t-t_\infty)$，除以体积 $A_c\,\mathrm dx$：

    $$
    \dot\Phi=-\frac{hP\,(t-t_\infty)}{A_c}
    $$

    **② 代入一维导热方程** $\dfrac{\mathrm d^2t}{\mathrm dx^2}+\dfrac{\dot\Phi}{\lambda}=0$，并令过余温度 $\theta=t-t_\infty$、$m=\sqrt{\dfrac{hP}{\lambda A_c}}$：

    $$
    \frac{\mathrm d^2\theta}{\mathrm dx^2}=m^2\theta;\qquad x=0:\ \theta=\theta_0;\qquad x=H:\ \frac{\mathrm d\theta}{\mathrm dx}=0
    $$

    **③ 解方程。** 通解 $\theta=c_1e^{mx}+c_2e^{-mx}$，代入边界条件：

    $$
    \theta=\theta_0\frac{\mathrm{ch}\left[m(x-H)\right]}{\mathrm{ch}(mH)},\qquad \theta_H=\frac{\theta_0}{\mathrm{ch}(mH)}
    $$

    **④ 散热量。** 稳态时肋片散掉的热量全部从肋根导入：

    $$
    \Phi=-\lambda A_c\left(\frac{\mathrm d\theta}{\mathrm dx}\right)_{x=0}=\sqrt{hP\lambda A_c}\;\theta_0\,\mathrm{th}(mH)
    $$

    肋端也散热时，用**假想肋高** $H'=H+\dfrac{\delta}{2}$（$\delta$ 为肋厚）代替 $H$，仍按肋端绝热计算。

!!! key-point "肋效率"
    **定义**：肋片的实际散热量，与假设整个肋表面都处于肋根温度时的理想散热量之比：

    $$
    \eta_f=\frac{\Phi}{hPH\theta_0}=\frac{\mathrm{th}(mH)}{mH}
    $$

    对薄直肋取单位长度，$P\approx2$、$A_c=\delta$，于是 $mH=\sqrt{\dfrac{2h}{\lambda\delta}}\,H$。$\mathrm{th}(mH)/mH$ 随 $mH$ 增大而减小，所以：

    - **肋高 $H$ 增大** → $mH$ 增大 → $\eta_f$ 下降。肋不是越高越好，太高的部分温度已接近流体温度，几乎不散热。
    - **导热系数 $\lambda$ 增大**或**肋厚 $\delta$ 增大** → $mH$ 减小 → $\eta_f$ 上升。肋内导热热阻变小，沿肋高温降变小，整个肋面更接近肋根温度。
    - **$h$ 增大** → $\eta_f$ 下降。
    - $H\to0$ 时 $\eta_f\to100\%$（填空原题）。

!!! key-point "肋面总效率"
    肋片表面积 $A_f$，肋间裸露的基础面积 $A_r$，总面积 $A_0=A_f+A_r$。肋间基础面处于肋根温度，效率为 1：

    $$
    \Phi=h\theta_0\left(A_r+\eta_fA_f\right)=hA_0\theta_0\,\eta_0,\qquad \eta_0=\frac{A_r+\eta_fA_f}{A_r+A_f}
    $$

    $\eta_0$ 总是大于 $\eta_f$。计算加肋表面的换热量：求 $mH$ 和 $\eta_f$ → 求理想散热量 → 乘效率。

??? example "题 2-1｜肋效率的定义与影响因素（华中科大 2006 考研）"
    **题目**：写出肋效率 $\eta_f$ 的定义。对于等截面直肋，肋效率受哪些因素影响？

    肋效率 $\eta_f$ 的定义：肋表面的实际散热量与假设整个肋表面处于肋基温度时的散热量的比值。对于等截面直肋，$\eta_f=\dfrac{\mathrm{th}(mH)}{mH}$，其中 $m=\sqrt{\dfrac{hP}{\lambda A_c}}$，影响因素：材料的导热系数 $\lambda$；肋表面的换热系数 $h$；肋片高度等尺寸因素。

??? example "题 2-26｜肋效率的定义与达到 100% 的条件（浙大 2005 考研，填空）"
    **题目**：肋效率的定义是＿＿，当肋片高度为＿＿时肋效率 $\eta_f$ 达到 100%。

    $\eta_f=\dfrac{\text{实际散热量}}{\text{假设整个肋表面处于肋基温度下的散热量}}$；肋高为零（$mH\to0$，$\dfrac{\mathrm{th}(mH)}{mH}\to1$）时。

??? example "题 2-33、2-34｜肋片效率与热扩散率（浙大 2000 考研，填空）"
    **题目**：肋片效率 $\eta_f$ 是＿＿。

    **【2-34】**导热系数 $a$ 描述了物体＿＿的能力。

    2-33：实际散热量与假设整个肋表面处于肋基温度下的散热量的比值，$\dfrac{\mathrm{th}(mH)}{mH}$。2-34：传播温度变化（这里的 $a$ 指热扩散率）。

??? example "题 2-25｜肋面总效率的表达式（浙大 2006 考研，填空）"
    **题目**：肋面总效率的数学表达式为＿＿。

    $\eta_0=\dfrac{A_r+\eta_fA_f}{A_r+A_f}$，其中，$A_r$ 为两个肋片之间的根部表面积，$A_f$ 为肋片的表面积，$\eta_f$ 为肋效率。（$\eta_0>\eta_f$）

??? example "题 2-49｜名词解释：肋效率与肋面总效率（重大 2005 考研）"
    **题目**：名词解释：肋片效率 $\eta_f$ 和肋面总效率 $\eta_0$。

    肋片效率表征单个肋片散热的有效程度，它的物理意义是实际散热量与假设整个肋片表面处于肋基温度下的散热量之比。肋面总效率表征整个肋壁散热的有效程度，它的物理意义是整个肋壁的实际散热量与假设整个肋壁均处于肋基温度下的散热量之比。

??? example "题 2-43｜肋效率与肋面总效率有何不同（湖大 2006 考研）"
    **题目**：什么是肋片效率 $\eta_f$？它与肋面总效率 $\eta_0$ 有何不同？

    肋片效率 $\eta_f$ 的物理意义：$\eta_f=\dfrac{\text{实际散热量}}{\text{假设整个肋表面处于肋基温度下的散热量}}$。肋面总效率 $\eta_0$ 定义式为 $\eta_0=\dfrac{A_r+\eta_fA_f}{A_r+A_f}$，其中 $A_r$ 为两个肋片之间的根部表面积，$A_f$ 为肋片的表面积。显然肋面总效率 $\eta_0$ 高于肋片效率 $\eta_f$。

??? example "题 2-45｜等截面直肋温度分布的定性画法（南航 2000 考研）"
    **题目**：对于一等截面直肋，设肋根温度为 $T_0$，周围介质温度为 $T_f$，且 $T_0>T_f$。试定性画出肋高方向的温度分布，并概要分析在设置肋片时，肋片高度是否越高越好。

    沿肋高方向的温度分布：随肋片高度成指数形式下降，趋近 $T_f$。根据肋片散热量的分析解 $\Phi=\dfrac{hP}{m}\theta_0\,\mathrm{th}(mH)$，肋片散热量与 $mH$ 的双曲正切成正比，考虑到 $\mathrm{th}(mH)<1$，并且当 $mH=1.5$ 时 $\mathrm{th}(mH)>0.9$。由此可见，如果进一步增加肋高，对增加散热量的贡献不大。此外，肋片的散热效率随着肋片高度增加反而降低。考虑到增加肋片高度还会增加换热器体积、重量、成本，在设置肋片时，并非肋片高度越长越好。

??? example "题 2-14｜变截面、变导热系数、有内热源细杆的微分方程（上交 2002 考研）"
    **题目**：试导出具有内热源 $\dot\Phi$、变截面 $A(x)$、变导热系数 $\lambda(t)$、截面周长为 $P$ 的细杆状扩展体一维稳态导热问题的温度场微分方程式（不需展开和化简）。

    取微元段 $\mathrm{d}x$。导入热 $\Phi_x=-\lambda(t)A(x)\dfrac{\mathrm{d}t}{\mathrm{d}x}$，导出热

    $$
    \Phi_{x+\mathrm{d}x}=-\left[\lambda(t)+\frac{\partial\lambda}{\partial t}\mathrm{d}t\right]\left[A(x)+\frac{\partial A}{\partial x}\mathrm{d}x\right]\frac{\mathrm{d}}{\mathrm{d}x}\left(t+\frac{\partial t}{\partial x}\mathrm{d}x\right)
    $$

    内热源生成热 $\Phi_r=\dot\Phi A(x)\,\mathrm{d}x$，表面换热量 $\Phi_s=P\,\mathrm{d}x\,h(t-t_\infty)$。由能量守恒，热平衡方程为

    $$
    \Phi_x-\Phi_{x+\mathrm{d}x}+\Phi_r-\Phi_s=0
    $$

??? example "题 2-5｜两端恒温、下表面对流的钢板（肋片模型）（华中科大 2004 考研）"
    **题目**：一厚度为 10 mm、导热系数为 50 W/(m·K) 的不锈钢板，两端维持固定温度 50℃，已知钢板两端之间的距离为 20 cm，在垂直纸面方向很长。钢板上表面绝热，下表面有 20℃ 的空气缓慢流动，对流表面传热系数为 32 W/(m²·K)。试写出此钢板的导热微分方程，求解所导出的方程得出温度分布，并求出钢板中心的温度值。双曲函数的相关数值如教材表 2-1 所示。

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

??? example "题 2-15｜两端接在墙上的薄板（两端定温的肋片）（上交 2001 考研）"
    **题目**：一长为 $L$ 的薄板，两端分别接于温度为 $T_1$ 与 $T_2$ 的墙壁上，板以对流方式将热量传给温度为 $T_\infty$ 的周围流体，假定 $T_1>T_2>T_\infty$，板与周围流体间的对流传热系数为 $h$，板的导热系数为 $\lambda$，板的横截面面积为 $A$，横截面的周长为 $P$，试推导出：① 板的温度分布；② 板的散热量。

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

??? example "题 2-24｜两端定温、水平放置铝板的温度分布（东南 2000 考研）"
    **题目**：一长为 $H$，宽为 $b$，厚度为 $\delta$ 的铝板水平放置（$b\gg\delta$），长度方向两端温度均为 $t_0$，底面绝热，周围空气的温度为 $t_f$，与铝板的对流换热系数为 $h$。设铝板的热导率为 $\lambda$，求铝板的温度分布。

    模型：板中点两侧对称，等价于长 $H/2$、一端 $t_0$、另一端绝热的肋片。$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}+\dfrac{\dot\Phi}{\lambda}=0$，$\Phi_s=P\,\mathrm{d}x\,h(t-t_f)$，$\dot\Phi=\dfrac{-\Phi_s}{A\,\mathrm{d}x}$，$\dfrac{\mathrm{d}^2t}{\mathrm{d}x^2}=\dfrac{hP}{\lambda A}(t-t_f)=\dfrac{h}{\lambda\delta}(t-t_f)$。令 $\theta=t-t_f$，$m=\sqrt{\dfrac{h}{\lambda\delta}}$，$\theta=c_1e^{mx}+c_2e^{-mx}$，边界 $x=0,\ \dfrac{\mathrm{d}\theta}{\mathrm{d}x}=0$（板中点）；$x=H/2,\ \theta=t_0-t_f$。得 $c_1=c_2=\dfrac{\theta_0}{e^{mH/2}+e^{-mH/2}}$，

    $$
    \theta=\theta_0\frac{\mathrm{ch}(mx)}{\mathrm{ch}(mH/2)},\qquad \theta_0=t_0-t_f
    $$

    （$x$ 从板中点量起。）

??? example "教材例 2-9｜平板式太阳能集热器的温度场"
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

### 肋片的选用与套管温度计 { #fin-selection }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会分析</span></div>

加肋增大了对流面积，但也在热流路径上多加了一段导热热阻。**加肋是否有利，看肋的导热热阻 $\delta/\lambda$ 和表面对流热阻 $1/h$ 谁大**，两者之比就是毕渥数 $Bi=\dfrac{h\delta}{\lambda}$。

!!! key-point "加肋的判断"
    - 对等截面直肋（$\delta$ 取半厚），$Bi$ 足够小（教材给 $Bi\le0.25$）时加肋总是有利。
    - **肋应加在 $h$ 小的一侧**。传热过程中热阻最大的一侧才是瓶颈，例如管内走热水、管外走空气时，肋要装在**管外**空气侧。
    - 肋片用导热系数高的金属做，换热介质是气体时效果最明显：空调换热器的翅片、发动机散热片、电子芯片的散热器。
    - 衡量加肋的效果还可用**肋片效能**：有肋时的散热量与同一根部面积不加肋时散热量之比，大于 1 才值得加（一般要求大于 2）。

!!! tip "套管温度计：把肋片“反过来用”"
    用插在套管里的温度计测管道内气流温度时，套管就是一根等截面直肋：气流把热量传给套管，套管又沿管壁导热到温度较低的管道壁上。温度计读到的是套管顶端温度 $t_H$，比气流温度 $t_f$ 低，误差

    $$
    t_f-t_H=\frac{t_f-t_0}{\mathrm{ch}(mH)}
    $$

    要减小误差，就要让 $\mathrm{ch}(mH)$ 大，即 $mH$ 大：**套管做长、壁做薄、用导热系数小的材料（不锈钢而非铜）、增强套管外的对流（提高 $h$）**，同时给管道外壁保温以提高 $t_0$。和设计散热肋片的要求相反。

??? example "题 2-4｜圆管外加肋一定能强化传热吗（华中科大 2004 考研）"
    **题目**：在圆管外表加装肋片，就一定能够增强传热吗？为什么？

    不一定。因为加装肋片会增大流动阻力，对于不同流体，其综合影响不一定增强传热。

??? example "题 2-57｜肋片是否越长越好（西工大 2001 考研）"
    **题目**：设计肋片时，是否肋片越长越好？

    不是。因为设计的肋片越长固然通过增加表面积来强化传热，但是同时增加了固体导热热阻，降低了肋效率（$\eta_f\downarrow$）。所以，设计肋片并不是肋片越长越好。

??? example "题 2-59｜肋片有效度；肋片装在管内还是管外（中科院 2009 考研，题号推定）"
    **题目**：何为肋片有效度？热水流过一根管子将热能传至流过管子外表面的空气，为增强换热，应将肋片装在管子的内表面还是外表面？请给出理由。

    肋片有效度是指肋片散热量与没有肋片时肋基处的散热量之比，其表达式为 $\varepsilon_f=\dfrac{q}{hA\theta}$。由于管外侧的对流传热系数较小（空气侧 $h\downarrow$），由上式可知，从强化传热角度考虑，应在管外侧表面上添加肋片。

    *笔记批注*：加肋片的地方应是 $h$ 小的地方。

??? example "题 2-66｜肋片效率；肋片的选材与形状（清华 2006–2007 期末）"
    **题目**：何谓肋片效率？采用加装肋片来强化传热，对肋片的选材、肋片的形状和肋片效率有何要求？

    肋片效率为肋片的实际散热量与假设整个肋片温度都与肋根温度相同时的理想散热量之比。肋片效率的主要影响因素有：

    1. 肋片材料的热导率：热导率愈大，肋片效率愈高。
    2. 肋片高度：肋片愈高，肋片效率愈低。
    3. 肋片厚度：肋片愈厚，肋片效率愈高。
    4. 表面传热系数：表面传热系数愈大，肋片效率愈低。

    *笔记批注*：$mH=\sqrt{\dfrac{hP}{\lambda A_c}}H=\sqrt{\dfrac{2h}{\lambda\delta}}H$，$\eta_f=\dfrac{\mathrm{th}(mH)}{mH}$。

??? example "题 2-8｜套管温度计怎样减小测温误差（西交 2003 考研）"
    **题目**：用套管式温度计测量管道中流体的温度，为减小测温误差。(1) 若有铜和不锈钢两种材料，用哪一种做套管好？为什么？(2) 将套管温度计安装在图中 ①、②、③ 哪个位置较好？为什么？

    温度计套管产生误差的主要原因是由于沿着高（即套管长度方向）有热量导出和套管表面与流体之间存在换热热阻。因而要减小温度计套管的测温误差，可以选择导热系数小的材料，增加导热热阻，故选不锈钢。

    套管温度计安装在 ② 处比较好，因为流体在流过 ② 处时，由于离心力的作用，在横截面上产生了二次环流，增加了扰动，从而强化了换热，对应的 $h$ 增加，从而使测温误差减小。

??? example "教材例 2-7｜套管温度计的测温误差（肋片模型）"
    压气机设备的储气筒里的空气温度用一支插入装油的铁套管中的玻璃水银温度计来测量。已知温度计的读数为 100℃，储气筒与温度计套管连接处的温度 $t_0=50\,^\circ\mathrm{C}$，套管高 $H=140\ \mathrm{mm}$、壁厚 $\delta=1\ \mathrm{mm}$、管材导热系数 $\lambda=58.2\ \mathrm{W/(m\cdot K)}$，套管外表面的表面传热系数 $h=29.1\ \mathrm{W/(m^2\cdot K)}$。试分析：(1) 温度计的读数能否准确地代表被测地点处的空气温度；(2) 如果不能，分析其误差有多大。

    **分析**：由于温度计的感温泡与套管顶部直接接触，可以认为温度计的读数就是套管顶端的壁面温度 $t_H$。温度计套管与其四周环境之间发生着三种方式的热量传递，即 ① 从套管顶端向根部的导热，② 从压缩空气向套管外表面的对流传热，③ 从套管外表面向储气筒筒身的辐射传热。稳态时，套管从压缩空气获得的热流量正好等于套筒向筒身的导热及辐射传热之和（$\Phi_{\text{对流}}=\Phi_{\text{导热}}+\Phi_{\text{辐射}}$）。因而，套管的壁面温度必然低于压缩空气的温度，即存在着测温误差。

    套管中每一截面上的温度可认为是相等的，因而温度计套管可以看成截面积为 $\pi d\delta$ 的一等截面直肋（$d$ 为套管直径）。所谓测温误差，就是套管顶端的过余温度 $\theta_H=t_H-t_f$，此处 $t_f$ 是筒内空气的温度。

    **假设**：通过上述分析，可以将所研究的问题看成一维稳态等截面直肋的导热问题，采用肋片分析中的各项假定。

    **计算**：据式（2-50）有

    $$
    t_H-t_f=\frac{t_0-t_f}{\mathrm{ch}(mH)},\qquad m=\sqrt{\frac{hP}{\lambda A_c}}=\sqrt{\frac{h}{\lambda\delta}}\quad(P=\pi d,\ A_c=\pi d\delta)
    $$

    $mH=\sqrt{\dfrac{h}{\lambda\delta}}H=3.13$，解得 $t_f=104.7\,^\circ\mathrm{C}$，误差 $t_f-t_H=4.7\,^\circ\mathrm{C}$。

    *笔记批注*：减小 $t_H-t_f$ 要 $\mathrm{ch}(mH)\uparrow$，即 $mH\uparrow$：$\lambda\downarrow$（导热系数小）、$H\uparrow$（管高增大）、$\delta\downarrow$（壁厚减小）、$h\uparrow$（对流换热增强）。**套管温度计与增加肋片是相反过程，要减少热量损失。**

---

## 第三章 · 非稳态导热的计算 { #ch3 }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导、会计算</span></div>

!!! info "章节概览"
    温度随时间变化的导热叫非稳态导热。重点是两个特征数 $Bi$、$Fo$ 和**集总参数法**：物体内部热阻远小于表面对流热阻时，内部温度处处相同，只随时间变化。

    考试上，**每份卷子都有一道集总参数法的计算题**（求冷却时间、反求 $h$，或求稳态温度和到达时间）；简答考时间常数与热电偶、“冰冻三尺非一日之寒”。老师明确不考 3.4 半无限大物体的非稳态导热；前人整理为 3.3 典型一维物体非稳态导热的分析解要求很低，3.5 简单几何形状物体多维非稳态导热的分析解不考。

### 非稳态导热的特点 { #transient-basics }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：理解概念</span></div>

!!! definition "非稳态导热及其两个阶段"
    物体温度随时间变化的导热过程叫**非稳态导热**。按过程特点分为**周期性**（如地表一年四季的温度）和**非周期性**（物体被突然加热或冷却，最终趋于新的平衡）两类。

    以平壁左侧突然升温为例：起初只有靠近左侧的一薄层温度升高，右边大部分仍是初温；之后温度变化逐渐向右传播，右侧面也开始升温；最后达到新的稳态。据此把非周期过程分成两个阶段：

    1. **非正规状况阶段（初始阶段）**：温度变化还没波及整个物体，温度分布受**初始温度分布**影响很大。
    2. **正规状况阶段**：初始分布的影响消失，温度分布主要由**边界条件和物性**决定，各点温度按同一规律变化。

!!! key-point "和稳态导热的两个区别"
    1. **热流方向上各截面的热流量不相等**：沿途各处温度在变，要吸收或放出热量。
    2. **温度场与热扩散率 $a$ 有关**：稳态温度分布只取决于 $\lambda$ 和边界条件，非稳态还取决于 $a=\lambda/(\rho c)$，即温度变化传播得快不快。

!!! example "“冰冻三尺，非一日之寒”的传热学解释（考生回忆简答原题）"
    1. 土壤冻结是**非稳态导热**：冬天地表温度降到 0℃ 以下后，冷量通过导热一层一层往地下传。
    2. 土壤的**热扩散率很小**，温度变化传播得很慢；同时水结冰要放出大量凝固潜热，冻结锋面前进更慢。
    3. 由 $Fo=a\tau/l^2$，要让深度 $l$ 处有明显的温度变化，需要的时间 $\tau\propto l^2/a$，与深度的平方成正比。冻到三尺深，需要长时间持续的低温，不是一天能做到的。

??? example "题 3-3｜非周期加热、冷却的两个阶段（华中科大 2005 考研）"
    **题目**：非周期性的加热或冷却过程可以分为哪两个阶段，它们各自有什么特征？

    非周期性的加热或冷却过程可以分为非正规状况阶段和正规状况阶段。前者的温度分布依然受初始温度分布的影响，也就是说热扰动还没有扩散到整个系统，系统中仍然存在着初始状态，此时的温度场必须用无穷级数加以描述；而后者却是热扰动已经扩散到了整个系统中，系统中各个地方的温度随时间变化，此时温度分布可以用初等函数加以描述（实际是无穷级数的第一项）。（批注：边界条件决定正规状况。）

??? example "题 3-41｜非周期加热、冷却的两个阶段（华中科大 2003–2004 期末）"
    **题目**：非周期性的加热或冷却过程可以分为哪两个阶段，它们各自有什么特征？

    非周期性的加热或冷却过程可以分为初始状况阶段（即非正规状况阶段）和正规状况阶段。前者的温度分布依然受初始温度分布的影响，也就是说热扰动还没有扩散到整个系统，系统中仍然存在着初始状态，此时的温度场必须用无穷级数加以描述；而后者却是热扰动已经扩散到了整个系统，系统中各个地方的温度都随时间变化，此时温度分布可以用初等函数加以描述。

### 毕渥数与傅里叶数 { #bi-fo }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟</span></div>

把一块厚 $2\delta$ 的平板放进温度为 $t_\infty$ 的流体中冷却，影响温度场的因素有 $x,\tau,\delta,\lambda,a,h$ 六个。无量纲化以后，过余温度只取决于三个数：$\dfrac{\theta}{\theta_0}=f\left(Bi,\ Fo,\ \dfrac{x}{\delta}\right)$。

!!! definition "毕渥数 $Bi$"

    $$
    Bi=\frac{hl}{\lambda}=\frac{l/\lambda}{1/h}=\frac{\text{物体内部的导热热阻}}{\text{表面的对流热阻}}
    $$

    $l$ 是特征长度，平板取半厚 $\delta$，圆柱和球取半径 $R$。$Bi$ 决定了物体内部温度分布的样子：

    | 情形 | 含义 | 温度分布 |
    |---|---|---|
    | $Bi\to0$ | 内部热阻可忽略 | 物体内温度处处相同，只随时间变化，可用**集总参数法** |
    | $Bi\to\infty$ | 表面对流热阻可忽略 | 表面温度一开始就等于流体温度，相当于第一类边界条件 |
    | $Bi$ 有限 | 两种热阻相当 | 物体内既有温差、表面与流体之间也有温差 |

!!! definition "傅里叶数 $Fo$"

    $$
    Fo=\frac{a\tau}{l^2}=\frac{\tau}{l^2/a}
    $$

    分母 $l^2/a$ 可以看成边界上的温度扰动扩散到 $l$ 深处所需的时间，所以 $Fo$ 是**无量纲时间**，表示非稳态过程进行的深度。$Fo$ 越大，热扰动越深入，物体各点温度越接近流体温度。$Fo>0.2$ 后过程进入正规状况阶段。

!!! warning "易错：$Bi$ 与第五章的 $Nu$"
    $Bi=\dfrac{hl}{\lambda}$ 和 $Nu=\dfrac{hl}{\lambda}$ 写法一样，但 $Bi$ 中的 $\lambda$ 是**固体**的，$h$ 是已知的边界条件；$Nu$ 中的 $\lambda$ 是**流体**的，$h$ 是待求量。

??? example "题 3-11｜$Bi$ 与 $Fo$ 的组成和物理意义（上交 2002 考研）"
    **题目**：写出 $Bi$ 和 $Fo$ 的组成式，简述其物理意义。

    $Bi=\dfrac{\delta h}{\lambda}$，物理意义表示固体内部单位导热面积上的导热热阻与单位表面积上的换热热阻之比，反映物体在非稳态下的温度分布。

    $Fo=\dfrac{a\tau}{l_c^2}$，物理意义表示非稳态过程进行深度的无量纲时间。

??? example "题 3-4｜$Bi$ 的意义；$Bi\to0$ 时平板的温度分布草图（华中科大 2005 考研）"
    **题目**：写出 $Bi$ 数的定义式并解释其意义。在 $Bi\to0$ 的情况，一初始温度为 $t_0$ 的平面突然置于温度为 $t_\infty$ 的流体中冷却，如图 3-4 所示。粗略画出 $\tau=\tau_1>0$ 和 $\tau=\infty$ 时平板附近的流体和平板的温度分布。

    $Bi=\dfrac{hl}{\lambda}$，是物体单位面积导热热阻与换热热阻之比，体现物体在非稳态下的温度分布。$Bi\to0$（工程上 $Bi<0.1$）：集总参数法，板内温度均匀，随时间整体下降，最终趋于 $t_\infty$。

??? example "题 3-10｜判别能否用集总参数法的准则数（上交 2000 考研，选择）"
    **题目**：判别能否用集中参数法求解非稳态导热问题的准则数是：① $Bi$、② $Fo$、③ $BiFo$。

    判别能否用集中参数法求解非稳态导热问题的准则数是毕渥数 $Bi$（$Bi\le0.1$）。

### 集总参数法 { #lumped }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导、会计算</span></div>

动画从铜球和木块的冷却讲起，重点看**能量平衡怎么变成指数衰减**、**时间常数**和 **Bi<0.1 这条界线**。英文配音，配中英字幕，约 4 分 20 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/lumped-video-poster.jpg?v=20261209e" style="width:100%;border-radius:8px">
  <source src="videos/lumped.mp4?v=20261209e" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/lumped.mp4">下载后观看</a>。
</video>

当 $Bi$ 很小时，物体内部温差远小于表面与流体间的温差，可以把整个物体看成一个温度均匀、只随时间变化的“点”。这种忽略内部导热热阻的方法叫**集总参数法**（也叫集中参数法）。导热系数大、尺寸小、表面传热系数低的物体都可能适用，比如热电偶接点、小金属球、细铜棒。

!!! key-point "集总参数法：推导"
    体积 $V$、表面积 $A$、初温 $t_0$ 的物体突然放进温度为 $t_\infty$ 的流体中。对整个物体写能量守恒：**热力学能的减少 = 表面对流散热**，

    $$
    -\rho cV\frac{\mathrm dt}{\mathrm d\tau}=hA\,(t-t_\infty)
    $$

    令 $\theta=t-t_\infty$，初始条件 $\theta(0)=\theta_0=t_0-t_\infty$，分离变量积分：

    $$
    \int_{\theta_0}^{\theta}\frac{\mathrm d\theta}{\theta}=-\frac{hA}{\rho cV}\int_0^{\tau}\mathrm d\tau
    \quad\Rightarrow\quad
    \frac{\theta}{\theta_0}=\frac{t-t_\infty}{t_0-t_\infty}=\exp\left(-\frac{hA}{\rho cV}\tau\right)
    $$

    取特征长度 $l=V/A$，指数可以拆成两个特征数的乘积：

    $$
    \frac{hA}{\rho cV}\tau=\frac{h\,(V/A)}{\lambda}\cdot\frac{a\tau}{(V/A)^2}=Bi_V\cdot Fo_V
    \quad\Rightarrow\quad
    \frac{\theta}{\theta_0}=\exp\left(-Bi_V\,Fo_V\right)
    $$

    过余温度随时间按**指数规律**衰减，开始降得快，越往后越慢。

!!! key-point "热流量与累计换热量"
    瞬时热流量：$\Phi=hA\theta=hA\theta_0\exp\left(-\dfrac{hA}{\rho cV}\tau\right)$

    从 $0$ 到 $\tau$ 交换的总热量：

    $$
    Q_\tau=\int_0^{\tau}\Phi\,\mathrm d\tau=\rho cV\theta_0\left[1-\exp\left(-\frac{hA}{\rho cV}\tau\right)\right]=\rho cV\,(t_0-t)
    $$

    最后一个等号就是物体热力学能的变化量，加热、冷却都适用。

!!! key-point "适用条件"

    $$
    Bi_V=\frac{h\,(V/A)}{\lambda}\le0.1M
    $$

    $M$ 是形状系数：平板 $M=1$，圆柱 $M=1/2$，球 $M=1/3$。也就是说，按 $V/A$ 算 $Bi_V$ 时，平板、圆柱、球分别要求 $Bi_V\le0.1$、$0.05$、$0.033$；若按半厚或半径算 $Bi$，三者都是 $Bi\le0.1$。满足时，物体内各点过余温度的偏差小于 5%。

    常用的 $V/A$：平板（半厚 $\delta$）为 $\delta$；长圆柱为 $R/2$；球为 $R/3$。

!!! tip "集总参数法计算题的步骤"
    1. 由几何算 $V/A$，再算 $Bi_V$，**先校核能否用集总参数法**。若 $h$ 未知（反求 $h$ 的题），先假设能用，求出 $h$ 后再回头校核。
    2. 算 $\dfrac{hA}{\rho cV}$（或时间常数 $\tau_c$）。
    3. 代入 $\dfrac{\theta}{\theta_0}=\exp\left(-\dfrac{\tau}{\tau_c}\right)$，求温度、时间或 $h$。
    4. 如果还要换热量，用 $Q=\rho cV\,(t_0-t)$。
    5. 有内热源时（如通电的芯片），能量方程多一项：$\rho cV\dfrac{\mathrm dt}{\mathrm d\tau}=\dot\Phi V-hA\,(t-t_\infty)$。稳态温度 $t_s=t_\infty+\dfrac{\dot\Phi V}{hA}$，令 $\theta=t-t_s$ 后又是同样的指数衰减。

??? example "题 3-7｜集总参数物体的温度表达式（北科大 2008 考研）"
    **题目**：有一体积为 $V$、表面积为 $A_s$ 的物体。假设物体内部导热热阻很小，可以忽略，则物体在同一时刻各点的温度相同。物体与温度为 $t_f$ 的环境发生对流换热，换热系数为 $\alpha$。若物体热导率 $\lambda$、密度 $\rho$ 和比热 $c$ 均为已知常数，且物体初始温度为 $t_0$。请推导物体温度随时间的变化函数 $t=f(\tau)$。

    集总参数法：$\dfrac{\theta}{\theta_0}=\exp\left(-\dfrac{\alpha A_s}{\rho cV}\tau\right)=\dfrac{t-t_f}{t_0-t_f}$，所以

    $$
    t=t_f+(t_0-t_f)\exp\left(-\frac{\alpha A_s}{\rho cV}\tau\right)=f(\tau)
    $$

??? example "题 3-9｜集总参数法的适用条件与理由（北科大 2007 考研）"
    **题目**：采用集中参数法求解物体非稳态导热时，需满足什么条件？说明为什么要满足此条件。

    采用集中参数法求解物体非稳态导热时需满足 $Bi=\dfrac{hl}{\lambda}\le0.1$，因为只有当固体内部的导热热阻远小于表面对流换热热阻即毕渥数 $Bi$ 很小时，任何时刻固体内部的温度趋于一致，才能用集中参数法。

??? example "题 3-18｜集总参数法的含义与适用条件（浙大 2005 考研）"
    **题目**：请解释非稳态导热分析中的集中参数法，其适用条件是什么？为何可以在这种条件下使用？

    当固体内部的导热热阻远小于其表面的换热热阻时（$Bi\to0$），任何时刻固体内部的温度都趋于一致，以致可以认为整个固体在同一瞬间均处于同一温度下，这时所要求解的温度仅是时间 $\tau$ 的一元函数而与空间坐标无关（$t=f(\tau)$）。这种忽略物体内部导热热阻的简化分析方法称为集中参数法。

    其适用条件：$Bi=\dfrac{hl}{\lambda}\le0.1$。在这种条件下，物体中最大与最小的过余温度之差小于 5%，对于一般工程计算，此时已经足够精确地可以认为整个物体温度均匀。

??? example "题 3-44｜集总参数法的适用条件（石大华东 2005–2006 期末）"
    **题目**：非稳态导热物体可以用集中参数法分析的条件是什么？

    导热物体内部导热热阻忽略不计，即任一时刻物体内温度相同。实用判别条件为：$Bi<0.1$ 或 $Bi_v<0.1M$（$M$ 是与物体几何形状有关的无量纲数）。

??? example "题 3-5｜小钢球在空气中冷却（华中科大 2005 考研）"
    **题目**：有一直径为 3 mm 的钢球，其密度为 $7701\ \mathrm{kg/m^3}$，比热容 $460\ \mathrm{J/(kg\cdot ^\circ C)}$，导热系数 $23\ \mathrm{W/(m\cdot K)}$。今钢球在炉内加热至 $t_1=500\,^\circ\mathrm{C}$ 后，突然放置在 $t_\infty=20\,^\circ\mathrm{C}$ 的环境中冷却，测得钢球与环境间的换热系数为 $78\ \mathrm{W/(m^2\cdot ^\circ C)}$，试计算钢球冷却到 100℃ 所需要的时间。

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

??? example "题 3-14｜铜球在水中冷却：时间常数与降温时间（上交 2001 考研）"
    **题目**：一直径 10 cm，初温 100℃ 的铜球放入 20℃ 的水中自然冷却，铜的密度为 $8000\ \mathrm{kg/m^3}$，比热为 $380\ \mathrm{J/(kg\cdot K)}$，导热系数为 $400\ \mathrm{W/(m\cdot K)}$，水与铜球的自然换热系数为 $240\ \mathrm{W/(m^2\cdot K)}$，试计算：(1) 时间常数。(2) 球的温度降到 30℃ 所需要的时间。(3) 此时所释放的总热量。

    $V=\dfrac43\pi r^3$，$A=4\pi r^2$，$l_c=\dfrac VA=\dfrac13r=\dfrac d6$。先验 $Bi=\dfrac{h\,(d/6)}{\lambda}=\dfrac{240\times0.1/6}{400}=0.01<0.1$，可用集总参数法。

    (1) $\tau_c=\dfrac{\rho cV}{hA}=\dfrac{\rho cd}{6h}=\dfrac{8000\times380\times0.1}{6\times240}\approx211\ \mathrm s$（补算）。

    (2) $\dfrac{\theta}{\theta_0}=\exp\left(-\dfrac{hA}{\rho cV}\tau\right)=\exp\left(-\dfrac{6h}{\rho cd}\tau\right)$，$\dfrac{30-20}{100-20}=0.125$，$\tau=\tau_c\ln8\approx439\ \mathrm s$（补算）。

    (3) $Q=c\rho V(t_0-t)=c\rho\dfrac43\pi r^3(t_0-t)=380\times8000\times5.24\times10^{-4}\times70\approx1.11\times10^5\ \mathrm J$（补算）。

    瞬时热流量：$\Phi=hA(t-t_\infty)=\dfrac{t-t_\infty}{t_0-t_\infty}hA(t_0-t_\infty)=\theta_0hA\exp(-Bi\cdot Fo)$。

??? example "题 3-17｜加热炉中的轴：时间常数与加热时间（浙大 2004 考研，填空）"
    **题目**：某一直径为 0.1 m、初始温度为 300 K 的轴，其密度为 $7832\ \mathrm{kg/m^3}$，导热系数为 $51.2\ \mathrm{W/(m\cdot K)}$，比热为 $541\ \mathrm{J/(kg\cdot K)}$。将该轴置于温度为 1200 K 的加热炉中，其表面对流换热系数为 $100\ \mathrm{W/(m^2\cdot K)}$，则其时间常数为＿＿；要使其中心温度达到 800 K，则放入加热炉内约需要加热＿＿分钟（用集中参数法）。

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

??? example "题 3-6｜底面接触冷油的金属圆柱冷却（华中科大 2004 考研）"
    **题目**：一金属圆柱体直径 $d=100\ \mathrm{mm}$，长度为 $l=50\ \mathrm{mm}$，密度为 $7800\ \mathrm{kg/m^3}$，比热为 $460\ \mathrm{J/(kg\cdot K)}$。柱体初始温度为 700℃。若 $\tau\ge0\ \mathrm s$ 时其下底面与温度为 100℃ 的油一直保持接触，对流表面传热系数为 $h_1=200\ \mathrm{W/(m^2\cdot K)}$，其余表面绝热；$\tau\ge120\ \mathrm s$ 时，上表面再同时与温度为 20℃ 的空气保持接触，对流表面传热系数为 $h_2=40\ \mathrm{W/(m^2\cdot K)}$，而侧面仍维持绝热。假定圆柱体的导热热阻很小，同一瞬间圆柱体温度均一致，求：(1) $\tau=120\ \mathrm s$ 时圆柱体的温度。(2) $\tau=600\ \mathrm s$ 时圆柱体的温度。(3) 热平衡时圆柱体的温度。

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

??? example "题 3-2｜同时有对流和辐射的集总参数冷却方程（华中科大 2006 考研）"
    **题目**：将一初始温度为 $T_0$ 的固体，突然置于壁面和空气温度均为 $T_\infty$ 的大房间里，空气和固体间的对流表面传热系数为 $h$，固体体积为 $V$，表面积为 $A$，密度为 $\rho$，比热容为 $c$，可认为是黑体，若假设固体内部温度分布均匀（集总参数），考虑辐射、对流和非稳态导热，写出固体温度 $T$ 随时间 $\tau$ 变化的微分方程。

    $\dfrac{\mathrm{d}T}{\mathrm{d}\tau}=\dfrac{\dot\Phi}{\rho c}$，$\Phi_s=\sigma A\left(T^4-T_\infty^4\right)+hA(T-T_\infty)$，$\dot\Phi=\dfrac{-\Phi_s}{V}$，所以

    $$
    \frac{\mathrm{d}T}{\mathrm{d}\tau}=-\frac{\sigma A\left(T^4-T_\infty^4\right)+hA(T-T_\infty)}{\rho cV},\qquad\tau=0,\ T=T_0;\ \tau\to\infty,\ T\to T_\infty
    $$

??? example "题 3-12｜下落铝滴的初始冷却速率（对流加辐射）（上交 2002 考研，题号推定）"
    **题目**：用集中参数法计算下落铝滴的初始冷却速率 $\mathrm{d}T/\mathrm{d}\tau$。若球状铝滴的直径 $d=0.5\ \mathrm{mm}$，初始温度 $T_1=1700\ \mathrm K$，下落速度 $u=1\ \mathrm{m/s}$，铝滴可看成灰体，其表面辐射率（黑度）$\varepsilon=0.2$，密度 $\rho=2100\ \mathrm{kg/m^3}$，比热 $c_p=1100\ \mathrm{J/(kg\cdot K)}$，铝滴所处的环境及空气温度 $T_\infty=300\ \mathrm K$，空气导热系数 $\lambda=0.067\ \mathrm{W/(m\cdot K)}$，运动粘度 $\nu=117.3\times10^{-6}\ \mathrm{m^2/s}$，$Pr=0.70$，空气外掠球体的对流换热规律为 $Nu=2+\left(0.4Re^{0.5}+0.06Re^{0.667}\right)Pr^{0.4}$。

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

??? example "题 3-21｜一侧流体升温、$Bi\to0$ 的平板达到新稳态（九校联考 2002 考研）"
    **题目**：一块厚度为 $2\delta$（$-\delta\le x\le\delta$）的大平板，与温度为 $t_f$ 的流体处于热平衡。当时间 $\tau>0$ 时，左侧流体温度升高并保持为恒定温度 $2t_f$。假定平板两侧表面传热系数相同，当 $Bi=\dfrac{h\delta}{\lambda}\to0$ 时，试确定达到新的稳态时平板中心及两侧表面的温度，画出相应的板内及流体侧温度分布的示意性曲线，并做简要说明。

    本问题的传热过程包括以下三个环节：高温流体与平板之间的对流传热；板内热传导；平板与低温流体之间的对流传热。当 $Bi\to0$ 时，平板内部的导热热阻几乎可以忽略，此时可以认为任意时刻平板中各点温度接近均匀，因而可以认为左右两侧壁温均为 $t_w=t_c$。

    高温流体与平板之间对流传热热流量：$\Phi=hA(2t_f-t_w)$ ②；平板与低温流体之间对流传热热流量：$\Phi=hA(t_w-t_f)$ ③。由 ②、③ 式可知：

    $$
    t_w=t_c=1.5\,t_f
    $$

    所以达到新的热稳态时，平板中心与两侧表面温度为 $1.5t_f$。

??? example "题 3-43｜一侧流体升温、$Bi\to0$ 的平板（九校 2002 期末）"
    **题目**：一块厚度为 $2\delta$（$-\delta\le x\le\delta$）的大平板，与温度为 $t_f$ 的流体处于热平衡。当时间 $\tau>0$ 时，左侧流体温度升高并保持为恒定温度 $2t_f$。假定平板两侧表面传热系数相同，当 $Bi=\dfrac{h\delta}{\lambda}\to0$ 时，试确定达到新的稳态时平板中心及两侧表面的温度，画出相应的板内及流体侧温度分布的示意性曲线，并做简要说明。

    $Bi\to0$ 时，内热阻 $\to0$，$t_{w1}=t_{w2}=t_c=\dfrac12(2t_f+t_f)=1.5t_f$。（与【3-21】同一题。）

### 时间常数与热电偶测温 { #time-constant }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会分析</span></div>

!!! definition "时间常数"

    $$
    \tau_c=\frac{\rho cV}{hA}
    $$

    它来自集总参数法，是物体**热容量** $\rho cV$ 与**对流热阻** $1/(hA)$ 的乘积，单位 s。当 $\tau=\tau_c$ 时，$\theta/\theta_0=e^{-1}=36.8\%$，即物体完成了 63.2% 的温度变化；经过 $4\tau_c$，完成约 98.2%，工程上可认为已达到流体温度。

    $\tau_c$ 越小，物体对流体温度变化的响应越快。它不仅取决于物体自身（$\rho$、$c$、$V/A$），还取决于换热条件 $h$，所以同一支热电偶在不同流体中的时间常数不同。

!!! example "怎样提高热电偶的测温精度（往年简答原题）"
    测量变化的气流温度时，热电偶的读数总是滞后于真实温度，滞后程度由时间常数决定。要让 $\tau_c=\dfrac{\rho cV}{hA}$ 变小：

    1. **减小接点尺寸**（减小 $V/A$），这是最有效的办法，即用更细的偶丝；
    2. 选**密度和比热容小**的材料，减小热容量；
    3. **增大 $h$**：让接点处于流速较大的位置，必要时采用抽气式热电偶。

    测高温气流时还要考虑辐射误差：接点向低温的管壁辐射散热，读数偏低。可在接点外加**遮热罩**，并给管壁保温。

??? example "题 3-1｜时间常数及其对动态测温的影响（华中科大 2006 考研）"
    **题目**：什么是时间常数？试说明时间常数对动态温度测量精确度的影响。

    时间常数 $\tau_c=\dfrac{\rho cV}{hA}$，表示物体反映外界温度变化快慢的能力。时间常数越小，动态温度测量越精确。（$\tau_c\downarrow$ 则响应更灵敏；$\dfrac{\theta}{\theta_0}=e^{-\frac{hA}{\rho cV}\tau}$。）

??? example "题 3-40｜时间常数；热电偶测变化气流温度（北航 2005–2006 期末）"
    **题目**：什么是时间常数？用热电偶测量温度变化着的气流温度时如何提高测量精度？

    时间常数 $\tau_c=\dfrac{\rho cV}{hA}$。用热电偶测量温度变化着的气流温度时应尽可能减小时间常数。在热电偶材料一定时，增大对流传热系数，减小体积，增大面积，或减小体积面积比。

??? example "题 3-42｜时间常数从什么问题定义、与哪些因素有关（华中科大 2003–2004 期末）"
    **题目**：时间常数是从什么导热问题中定义出来的？它与哪些因素有关？同一种物体导热过程中的时间常数是不是不变的？

    时间常数是从导热问题的集中参数系统分析中定义出来的，为 $\tau_c=\dfrac{\rho cV}{hA}$，从中不难看出，它与系统（物体）的物性、形状大小相关，且与环境状况（换热状况）紧密相联。因此，**同一物体处于不同环境其时间常数是不一样的。**

??? example "题 3-19｜时间常数的影响因素（浙大 2000 考研，填空）"
    **题目**：导热集中参数系统的热惯性可由时间常数 $\tau_c$ 来描述，其影响因素为＿＿。

    $\tau_c=\dfrac{\rho cV}{hA}$：取决于物体自身的热容量 $\rho cV$ 以及表面换热条件 $hA$。

??? example "题 3-8｜改善裸露热电偶的响应特性（北科大 2007 考研）"
    **题目**：在用裸露热电偶测定气流的非稳定温度场时，怎样可以改善热电偶的温度响应特性？

    在用裸露热电偶测定气流温度的场合，热电偶的时间常数是说明热电偶对流体温度变化响应快慢的指标。时间常数 $\tau_c=\dfrac{\rho cV}{hA}$，时间常数越小，热电偶越能迅速反映出流体温度的变化。$\tau_c$ 不仅取决于热电偶的几何参数 $V/A$，物性条件 $\rho c$，还与换热条件 $h$ 有关。从物理意义上说，热电偶对流体温度变化反应的快慢取决于自身的热容量 $\rho cV$ 及表面换热条件 $hA$。热容量越大，温度变化得越慢；表面换热条件越好，单位时间内传递的热量越多，则热电偶的温度越迅速接近被测流体的温度。

    *笔记批注*：热容量 $\rho cV$（$\sqrt{\rho c\lambda}$ 吸热系数）；换热条件 $hA$（$\downarrow$ 则反应变差）。

??? example "题 3-20｜玻璃体温计为什么要放一段时间（浙大 2006 考研）"
    **题目**：为什么玻璃体温计测体温必须在测温点放置一定的时间？如果你来设计体温计，有哪些方法可以缩短测温的放置时间？

    对于玻璃体温计的分析可以简化为分析玻璃体中水银的非稳态导热问题。由于玻璃体中水银较少，所以可以用集中参数法。根据集中参数法的分析解可知，时间参数为 $\tau=\rho cV/(hA)$。

    由此可知，玻璃体中的物质热容量 $\rho cV$ 越小、玻璃体的表面换热条件越好，那么温度变化越快。由于水银的热容量比较大，那么在表面换热条件一定的条件下，温度变化较慢，时间常数较大。所以，玻璃体温计测体温必须在测温点放置一定的时间。根据时间参数的定义式可知，要缩短测温的放置时间必须从减小物质的热容量 $\rho cV$、增大表面换热条件 $hA$，以缩短测温的放置时间。

??? example "课堂例｜两支温度计的时间常数"
    **题目**：两支水银温度计，一支标时间常数 5 min，一支标 6 min。5 min 的那支响应一定更快吗？

    **不一定。** $\tau_c=\dfrac{\rho cV}{hA}$ 里的 $h$ 由温度计所处的流体和流速决定，不是温度计本身的性质。标注值只对标定时的条件成立，两支放进不同的流体里，6 min 的那支可能更快。时间常数不是常数。

### 一维非稳态导热的分析解 { #transient-analytical }

<div class="exam-tags"><span class="exam-tag exam-tag--low">考试可能性：低</span><span class="exam-tag">重要程度：★☆☆</span><span class="exam-tag">掌握程度：看懂</span></div>

3.3 节前人整理为“不能说完全不考，但要求很低很低”，只需看懂数学描写和 $Bi$、$Fo$ 对温度场的影响，诺模图不用会查。

!!! note "无限大平板的数学描写与无量纲化"
    厚 $2\delta$ 的平板，初温 $t_0$，突然置于温度 $t_\infty$、表面传热系数 $h$ 的流体中。取中心面为 $x=0$，由对称性只研究一半：

    $$
    \frac{\partial t}{\partial\tau}=a\frac{\partial^2t}{\partial x^2};\qquad \tau=0:\ t=t_0;\qquad x=0:\ \frac{\partial t}{\partial x}=0;\qquad x=\delta:\ -\lambda\frac{\partial t}{\partial x}=h\,(t-t_\infty)
    $$

    令 $\Theta=\dfrac{t-t_\infty}{t_0-t_\infty}$、$X=\dfrac{x}{\delta}$、$Fo=\dfrac{a\tau}{\delta^2}$，方程和边界条件都变成无量纲形式，参数只剩 $Bi$：

    $$
    \frac{\partial\Theta}{\partial Fo}=\frac{\partial^2\Theta}{\partial X^2};\qquad Fo=0:\ \Theta=1;\qquad X=0:\ \frac{\partial\Theta}{\partial X}=0;\qquad X=1:\ \frac{\partial\Theta}{\partial X}=-Bi\,\Theta
    $$

    所以 $\Theta=f(Bi,\ Fo,\ X)$。六个变量减少到三个。

!!! key-point "$Bi$、$Fo$ 对温度场的影响"
    - **$Fo$ 增大**（时间推移）：各点过余温度都减小。$Fo>0.2$ 后进入正规状况阶段，分析解只取级数第一项就足够准确，工程上据此画成诺模图（海斯勒图）。
    - **$Fo$ 相同时 $Bi$ 越大**：表面换热越强，中心温度越快接近流体温度。
    - **两个极限**：$Bi\to\infty$ 时分析解变成第一类边界条件的解；$Bi<0.1$ 时中心与表面的过余温度相差不到 5%，与集总参数法的结果一致。

### 半无限大物体 { #semi-infinite .exam-skip }

<div class="exam-tags"><span class="exam-tag exam-tag--none">考试可能性：不考</span><span class="exam-tag">重要程度：★☆☆</span><span class="exam-tag">掌握程度：了解</span></div>

3.4 节老师明确不考，只留两个结论供理解。

??? note "两个结论：误差函数解与吸热系数"
    **半无限大物体**是从一个表面向内无限延伸的物体。有限厚的物体在加热的初始阶段，温度扰动还没传到另一侧，就可以这样处理。

    表面温度突然升到 $t_w$ 并保持不变时：

    $$
    \frac{t-t_w}{t_0-t_w}=\mathrm{erf}\left(\frac{x}{2\sqrt{a\tau}}\right)
    $$

    - $\dfrac{x}{2\sqrt{a\tau}}\ge2$ 处温度几乎没变。所以扰动的影响深度约为 $4\sqrt{a\tau}$；厚 $\delta$ 的平板在 $\tau\le\dfrac{\delta^2}{16a}$ 之前都可以当作半无限大物体。
    - $0$–$\tau$ 内吸收的总热量 $Q=2A\sqrt{\dfrac{\tau}{\pi}}\sqrt{\rho c\lambda}\,(t_w-t_0)$。$\sqrt{\rho c\lambda}$ 叫**吸热系数**，表示物体从与它接触的高温物体吸热的能力。同温度下摸铁比摸木头觉得凉，就是因为铁的吸热系数大得多。

!!! tip "非稳态导热问题的求解思路"
    1. 先算 $Bi$，能用集总参数法就用。
    2. 不能用时，一维问题查分析解或诺模图（本课程要求很低）。
    3. 再复杂的交给第四章的数值解法。

---

## 第四章 · 导热问题的数值解法 { #ch4 }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会写节点方程</span></div>

!!! info "章节概览"
    形状复杂、物性变化或边界条件复杂的导热问题没有分析解，只能把求解区域切成网格，对每个节点写一个代数方程，联立求解。要会的是**用热平衡法写内部节点和各种边界节点的离散方程**，非稳态问题再加显式格式的稳定性条件。

    考试上，往年简答考过“边界节点的离散方程”和“导热微分方程的推导与热平衡法的区别”。前人整理的不考范围：4.2.1 泰勒级数展开法（会热平衡法就够）、4.3.2 处理不规则区域的阶梯形逼近法、4.3.3 求解代数方程的迭代法、4.5.2 求解过程的收敛性、4.5.3 数值解的精度、4.6 传热计算软件及数字孪生技术介绍。

### 数值解法的基本思路 { #numerical-steps }

<div class="exam-tags"><span class="exam-tag exam-tag--low">考试可能性：低</span><span class="exam-tag">重要程度：★☆☆</span><span class="exam-tag">掌握程度：了解</span></div>

!!! definition "几个术语"
    - **区域离散化**：用平行于坐标轴的网格线把求解区域切成小块。网格线的交点叫**节点**，用标号 $(m,n)$ 表示；相邻节点间距叫**步长** $\Delta x$、$\Delta y$。
    - **元体（控制容积）**：每个节点代表以它为中心的一个小区域。内部节点代表一个完整的 $\Delta x\times\Delta y$ 元体，平直边界上的节点代表半个，外角点代表 1/4 个，内角点代表 3/4 个。
    - 求解流程：建立物理模型和控制方程 → 区域离散 → 建立节点方程 → 设初场迭代求解 → 判断收敛 → 分析结果。

!!! key-point "分析解与数值解的区别（简答原题）"
    - **分析解**从导热微分方程出发，微元体取的是无限小的 $\mathrm dx\,\mathrm dy$，得到的是**连续的、精确的**温度场 $t(x,y,\tau)$。
    - **数值解**用热平衡法对有限大小的元体写能量守恒，得到的是若干**离散节点上的近似温度**，精度取决于网格疏密。网格越密越接近精确解，计算量也越大。
    - 两者的物理依据相同：都是**能量守恒 + 傅里叶定律**。

### 节点离散方程：热平衡法 { #node-equations }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导</span></div>

写节点方程有两种方法。**泰勒展开法**只适合内部节点；**热平衡法**对任何节点都适用，物理意义清楚，考试用它。

!!! note exam-skip "泰勒展开法（内部节点）"
    把 $t_{m+1,n}$、$t_{m-1,n}$ 在 $(m,n)$ 处展开，相加后略去 $O(\Delta x^2)$，得到二阶导数的**中心差分**：

    $$
    \left.\frac{\partial^2t}{\partial x^2}\right|_{m,n}\approx\frac{t_{m+1,n}-2t_{m,n}+t_{m-1,n}}{\Delta x^2}
    $$

    代入 $\dfrac{\partial^2t}{\partial x^2}+\dfrac{\partial^2t}{\partial y^2}=0$。当 $\Delta x=\Delta y$ 时化简为 $t_{m,n}=\dfrac14\left(t_{m+1,n}+t_{m-1,n}+t_{m,n+1}+t_{m,n-1}\right)$：无内热源时，内部节点的温度是四个邻点的平均值。

!!! key-point "热平衡法的写法"
    对节点所代表的元体写能量守恒。**约定所有热量都按“流入元体为正”来写**，稳态时它们的和为零：

    $$
    \sum\Phi_{\text{邻点导入}}+\Phi_{\text{边界传入}}+\dot\Phi V_{\text{元体}}=0
    $$

    每一项的写法：

    - **邻点导入**：$\lambda\times(\text{导热面积})\times\dfrac{t_{\text{邻}}-t_{\text{本}}}{\text{距离}}$。导热面积是元体相应那条边的长度（二维问题取单位厚度）；半个元体的边要乘 $\dfrac12$。
    - **对流边界**：$h\times(\text{边界长度})\times(t_f-t_{\text{本}})$。
    - **给定热流**：$q_w\times(\text{边界长度})$，流入为正；绝热边界这一项为零。
    - **内热源**：$\dot\Phi\times(\text{元体面积})$，面积按完整、1/2、1/4、3/4 元体取。

    这样写不用管热量实际往哪边流，符号不容易错。

!!! key-point "三种典型边界节点"
    以下均为常物性、有内热源 $\dot\Phi$、边界与温度为 $t_f$ 的流体对流（表面传热系数 $h$）的情形。

    **平直边界节点**（半个元体，右侧为对流边界）：

    $$
    \lambda\Delta y\frac{t_{m-1,n}-t_{m,n}}{\Delta x}+\lambda\frac{\Delta x}{2}\frac{t_{m,n+1}-t_{m,n}}{\Delta y}+\lambda\frac{\Delta x}{2}\frac{t_{m,n-1}-t_{m,n}}{\Delta y}+h\Delta y\,(t_f-t_{m,n})+\dot\Phi\frac{\Delta x\Delta y}{2}=0
    $$

    **外角点**（1/4 个元体，两条边都是对流边界）：

    $$
    \lambda\frac{\Delta y}{2}\frac{t_{m-1,n}-t_{m,n}}{\Delta x}+\lambda\frac{\Delta x}{2}\frac{t_{m,n-1}-t_{m,n}}{\Delta y}+h\frac{\Delta x+\Delta y}{2}(t_f-t_{m,n})+\dot\Phi\frac{\Delta x\Delta y}{4}=0
    $$

    **内角点**（3/4 个元体，两条半边是对流边界）：

    $$
    \lambda\Delta y\frac{t_{m-1,n}-t_{m,n}}{\Delta x}+\lambda\Delta x\frac{t_{m,n+1}-t_{m,n}}{\Delta y}+\lambda\frac{\Delta y}{2}\frac{t_{m+1,n}-t_{m,n}}{\Delta x}+\lambda\frac{\Delta x}{2}\frac{t_{m,n-1}-t_{m,n}}{\Delta y}+h\frac{\Delta x+\Delta y}{2}(t_f-t_{m,n})+\frac34\dot\Phi\Delta x\Delta y=0
    $$

    边界是绝热或给定热流时，把对流项换成 $0$ 或 $q_w\times$ 边界长度即可。$\Delta x=\Delta y$ 时对流项会出现 $\dfrac{h\Delta x}{\lambda}$，叫**网格毕渥数** $Bi_\Delta$。

!!! example "一维肋片的节点方程"
    稳态、无内热源、常物性的圆截面直肋，$A_c=\pi d^2/4$，$P=\pi d$，按步长 $\Delta x$ 划分。

    **内部节点 $m$**（侧面对流）：

    $$
    \lambda A_c\frac{t_{m-1}-t_m}{\Delta x}+\lambda A_c\frac{t_{m+1}-t_m}{\Delta x}+hP\Delta x\,(t_\infty-t_m)=0
    $$

    **肋端节点 $M$**（半个元体，侧面和端面都对流）：

    $$
    \lambda A_c\frac{t_{M-1}-t_M}{\Delta x}+h\left(P\frac{\Delta x}{2}+A_c\right)(t_\infty-t_M)=0
    $$

??? example "题 4-1｜有内热源的内角点节点方程（西交 2005 考研）"
    **题目**：如图 4-9 所示出了常物性、有均匀内热源 $\dot\Phi$ 的二维稳态导热问题局部边界区域的网格配置，试用热平衡法建立节点 0 的离散方程（有限差分方程，$\Delta x\ne\Delta y$）。

    节点 0 位于内角顶（代表 $3/4$ 个元体，下侧、右侧外边界为对流 $h,t_\infty$）。取导入为正，各邻点导入的热量、对流换热量与内热源之和为零：

    $$
    \lambda\Delta y\frac{t_1-t_0}{\Delta x}+\lambda\frac{\Delta x}{2}\frac{t_4-t_0}{\Delta y}+\lambda\frac{\Delta y}{2}\frac{t_2-t_0}{\Delta x}+\lambda\Delta x\frac{t_3-t_0}{\Delta y}+h\frac{\Delta x+\Delta y}{2}(t_\infty-t_0)+\frac34\dot\Phi\Delta x\Delta y=0
    $$

??? example "题 4-4｜内角点（3/4 元体）的节点方程（九校联考 2002 考研）"
    **题目**：图 4-13 给出了常物性、有均匀内热源 $\dot\Phi$、二维稳态导热问题局部边界区域的网格配置，试用热平衡法建立节点 0 的有限差分方程式（设 $\Delta x=\Delta y$）。

    如图 4-14 所示，0 单元为内部角点，代表 $3/4$ 个元体：

    $$
    \left(-\lambda\Delta y\frac{t_0-t_1}{\Delta x}\right)+\left(-\lambda\frac{\Delta x}{2}\frac{t_0-t_4}{\Delta y}\right)+\dot\Phi\cdot\frac34\Delta x\Delta y+h(t_\infty-t_0)\frac{\Delta x+\Delta y}{2}
    =\left(-\lambda\Delta x\frac{t_3-t_0}{\Delta y}\right)+\left(-\lambda\frac{\Delta y}{2}\frac{t_2-t_0}{\Delta x}\right)
    $$

??? example "题 4-2｜两种材料交界处的边界节点（上交 2001 考研）"
    **题目**：二维无内热源稳态导热问题，网格划分如图所示，试导出图 4-10 中节点 2 的节点方程。已知顶部环境温度为 $t_f$，对流换热系数 $h$，材料 $A$ 的导热系数为 $\lambda_A$，材料 $B$ 的导热系数为 $\lambda_B$。

    节点 2 在顶部边界上，左半元体为材料 $A$，右半元体为材料 $B$：

    $$
    \lambda_A\frac{\Delta y}{2}\frac{t_1-t_2}{\Delta x}+(\lambda_A+\lambda_B)\frac{\Delta x}{2}\frac{t_5-t_2}{\Delta y}+\lambda_B\frac{\Delta y}{2}\frac{t_3-t_2}{\Delta x}+h\Delta x\,(t_f-t_2)=0
    $$

??? example "题 4-3｜顶面对流加辐射、侧面绝热的角点（上交 2000 考研）"
    **题目**：试导出二维稳态导热问题时左上拐角节点 $(i,j)$ 的能量守恒表达式，即有限差分方程式（不需要展开、化简）。已知右侧壁绝热；顶端处于温度为 $t_f$、换热系数为 $h$ 的冷流体环境，同时受外界辐射 $q_r\ (\mathrm{W/m^2})$ 照射；有内热源 $\dot\Phi\ (\mathrm{W/m^3})$；网络 $\Delta x=\Delta y$；材料导热系数为 $\lambda$。

    取图 4-12 的灰色单元，有热传导、对流换热和热辐射，并且考虑内热源，得到的热平衡方程式：$\Phi_{\text{内}}+\Phi_{\text{热传导}}+\Phi_{\text{对流}}+\Phi_{\text{辐射}}=0$，即

    $$
    h\frac{\Delta x}{2}(t_f-t_{i,j})+q_r\frac{\Delta x}{2}+\left(-\lambda\frac{\Delta y}{2}\frac{t_{i,j}-t_{i-1,j}}{\Delta x}\right)+\left(-\lambda\frac{\Delta x}{2}\frac{t_{i,j}-t_{i,j-1}}{\Delta y}\right)+\dot\Phi\frac{\Delta x\Delta y}{4}=0
    $$

### 代数方程组的迭代解法 { #iteration .exam-skip }

<div class="exam-tags"><span class="exam-tag exam-tag--none">考试可能性：不考</span><span class="exam-tag">重要程度：★☆☆</span><span class="exam-tag">掌握程度：了解</span></div>

所有节点方程联立成一个封闭的线性代数方程组，导热数值计算中一般用迭代法求解。4.3.2 阶梯形逼近法和 4.3.3 迭代法前人整理为不考，这里只留结论。

!!! note "两种迭代法与收敛"
    - **简单迭代法**：把每个方程改写成 $t_i=\dfrac{1}{a_{ii}}\left(b_i-\sum_{j\ne i}a_{ij}t_j\right)$，先假设一组初场代入，算出新的一组，反复进行。
    - **高斯–赛德尔迭代法**：计算时总是用**最新算出的值**，收敛比简单迭代快。
    - **收敛判据**：相邻两次迭代的最大相对偏差小于允许值，$\max\left|\dfrac{t_i^{(k+1)}-t_i^{(k)}}{t_{\max}^{(k)}}\right|<\varepsilon$，$\varepsilon$ 一般取 $10^{-3}$–$10^{-6}$。
    - **保证收敛的条件**：方程组**对角占优**，即每个方程中心节点系数的绝对值不小于其余系数绝对值之和。用热平衡法写出的节点方程天然满足这一条。
    - 物性随温度变化时，方程系数要在迭代中不断更新，属于非线性问题。

### 非稳态导热：显式格式与稳定性 { #explicit-stability }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会推导</span></div>

非稳态问题比稳态多了时间项：除了空间离散，还要把时间切成步长 $\Delta\tau$；初始条件给出第 0 层的温度；热平衡式要加上元体热力学能的变化。

!!! key-point "内部节点的显式格式"
    一维常物性、无内热源，$\dfrac{\partial t}{\partial\tau}=a\dfrac{\partial^2t}{\partial x^2}$。时间项用**向前差分**，空间项用 $i$ 时刻的**中心差分**：

    $$
    \frac{t_n^{(i+1)}-t_n^{(i)}}{\Delta\tau}=a\frac{t_{n+1}^{(i)}-2t_n^{(i)}+t_{n-1}^{(i)}}{\Delta x^2}
    \quad\Rightarrow\quad
    t_n^{(i+1)}=Fo_\Delta\left(t_{n+1}^{(i)}+t_{n-1}^{(i)}\right)+\left(1-2Fo_\Delta\right)t_n^{(i)}
    $$

    其中 $Fo_\Delta=\dfrac{a\Delta\tau}{\Delta x^2}$ 是网格傅里叶数。

    - **优点**：新时刻的温度由上一时刻的值直接算出，不用联立求解，计算量小。
    - **代价**：步长不能随意取。$t_n^{(i)}$ 前的系数不能为负，否则会出现“这一时刻温度越高、下一时刻反而越低”的不合理振荡。由 $1-2Fo_\Delta\ge0$ 得**稳定性条件**：

    $$
    Fo_\Delta=\frac{a\Delta\tau}{\Delta x^2}\le\frac12
    $$

!!! key-point "对流边界节点"
    节点 $N$ 在对流边界上，代表半个元体。热平衡：**元体热力学能增量 = 邻点导入 + 对流传入**，

    $$
    \rho c\frac{\Delta x}{2}\cdot\frac{t_N^{(i+1)}-t_N^{(i)}}{\Delta\tau}=\lambda\frac{t_{N-1}^{(i)}-t_N^{(i)}}{\Delta x}+h\left(t_f-t_N^{(i)}\right)
    $$

    整理得

    $$
    t_N^{(i+1)}=\left(1-2Fo_\Delta Bi_\Delta-2Fo_\Delta\right)t_N^{(i)}+2Fo_\Delta t_{N-1}^{(i)}+2Fo_\Delta Bi_\Delta t_f,\qquad Bi_\Delta=\frac{h\Delta x}{\lambda}
    $$

    稳定性条件 $1-2Fo_\Delta Bi_\Delta-2Fo_\Delta\ge0$，即

    $$
    Fo_\Delta\le\frac{1}{2\left(1+Bi_\Delta\right)}
    $$

    比内部节点**更苛刻**。整个计算要同时满足所有节点的稳定性条件。

!!! note "隐式格式"
    时间项用**向后差分**，空间项用 $i+1$ 时刻的值：$\dfrac{t_n^{(i+1)}-t_n^{(i)}}{\Delta\tau}=a\dfrac{t_{n+1}^{(i+1)}-2t_n^{(i+1)}+t_{n-1}^{(i+1)}}{\Delta x^2}$。每个方程里有三个未知数，必须联立求解，计算量大，但**无条件稳定**，步长可以任取。

??? example "题 4-5｜对流边界节点的显式格式与稳定性条件（重大 2008 考研，题号推定）"
    **题目**：如图 4-16 所示，一维平壁的非稳态导热，已知边界面周围流体温度 $t_f$ 和边界面与流体之间的表面传热系数 $h$，取步长为 $\Delta x$。针对边界节点 1，应用热平衡法推导出数值求解的显式差分格式，并给出数值求解的稳定性条件。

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

## 第五章 · 对流传热的理论基础 { #ch5 }
<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：概念要讲得出，平板层流会算</span></div>

!!! info "章节概览"
    对流换热微分方程组、边界层、外掠平板分析解、相似原理。前人整理为不考：5.1.2 对流传热现象的分类、5.4.4 类比法的基本思想、5.4.5 类比法的应用、5.5.3 导出相似特征数的两种方法、5.6 相似原理的应用（只看 p195 开头 7 行）。

    往年简答的“暖气片放哪、冬天有风更冷、冷油器强化哪一侧、Pr 数的意义”都出自本章。计算集中在 **外掠平板层流**（$Nu_x=0.332Re_x^{1/2}Pr^{1/3}$），要记公式、会判层流、会取定性温度。

??? note "资料来源"
    本章依据对流笔记（教材第 5 章配套的批注笔记，第 2–7 页）整理成讲义：按知识点重排，题目放在对应知识点下面。题号和出处沿用笔记；标“补充”“补算”的不是笔记原文；题号被批注遮住、按顺序推定的会注明。

### 对流传热的基本问题 { #convection-basics }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：理解概念</span></div>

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

    $\Delta t$、$\lambda$ 一定时，**壁面处温度梯度越大，$h$ 越大**。流场通过影响温度场来影响 $h$。“强化传热就是把边界层变薄”就是从这里来的。

!!! warning "易错：谁决定对流传热强度"
    - 题 5-11（西安交大 2003）：“对流传热强度只取决于壁面处流体的温度梯度，所以流体速度梯度不影响换热”——**错**。$h=-\frac{\lambda}{\Delta t}\frac{\partial t}{\partial y}\big|_w$ 里的温度场既随时间变，也随空间变，而速度场通过 $u,v$ 进入能量方程，会改变温度场，进而改变 $h$。
    - 题 5-36（北航 2006–2007）：“对流传热系数只与流体掠过固体壁面的速度有关”——**错**（还与物性、几何、流态等有关）。
    - 题 5-37、5-38（北航）：“流体温度高于壁面温度时，流体总是被冷却”——答案都是 **错**（笔记只给了结论，没给理由）。

### 对流换热微分方程组 { #convection-equations }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：看懂</span></div>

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

能量方程的物理意义：左边是温度随时间的变化加 **对流项**（流体带着热量走），右边是 **扩散项**（导热）。没有流动（$u=v=0$）时，它就退化为第二章的导热微分方程。

**边界条件**：对流换热问题一般只给第一类（壁温）或第二类（热流）边界条件，**不给第三类**，因为对流换热的目的就是要求出 $h$，第三类里 $h$ 是未知量。

!!! note "题 5-17（浙大 2004）三维非稳态能量方程"
    完整形式（笔记里 $\mu\frac{\partial t}{\partial x}$ 是印刷错误，应为 $u\frac{\partial t}{\partial x}$）：

    $$
    \frac{\partial t}{\partial\tau}+u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}+w\frac{\partial t}{\partial z}=\frac{\lambda}{\rho c_p}\left(\frac{\partial^2t}{\partial x^2}+\frac{\partial^2t}{\partial y^2}+\frac{\partial^2t}{\partial z^2}\right)+\Phi
    $$

    题 5-16（浙大 2005）问 $u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}=a\frac{\partial^2t}{\partial y^2}$ 是什么方程、$a$ 是什么：二维、稳态、无内热源、不可压缩、常物性的对流传热能量守恒（边界层能量）方程，$a$ 为热扩散率。

!!! tip "题 5-5（华中科大 2004）稳态强制对流边界层能量方程及各项含义"
    $$
    u\frac{\partial t}{\partial x}+v\frac{\partial t}{\partial y}=a\frac{\partial^2t}{\partial y^2}
    $$

    等号左边是 **对流项**，右边是 **扩散项**（只剩 $y$ 方向）。

### 边界层理论 { #boundary-layer }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：理解概念</span></div>

动画从“热平板为什么前缘冷却最快”讲起，重点看**边界层沿板长变厚**、**h 与 x 的平方根成反比**、**转捩后 h 的跳升**，以及层流平均 h 是末端局部 h 的 2 倍。英文配音，配中英字幕，约 3 分 10 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/boundary-layer-video-poster.jpg?v=20261209e" style="width:100%;border-radius:8px">
  <source src="videos/boundary-layer.mp4?v=20261209e" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/boundary-layer.mp4">下载后观看</a>。
</video>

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

### 外掠平板层流的分析解 { #flat-plate-laminar }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会用公式</span></div>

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
    由 $h\Delta t=-\lambda\frac{\partial t}{\partial y}\big|_{y=0}$：边界层变薄，$\Delta t$、$\lambda$ 不变，而壁面处温度梯度 $\frac{\partial t}{\partial y}\big|_{y=0}$ 变大，所以 $h$ 变大。第六章“强化单相对流传热”的依据就是这条。

### 普朗特数与两个边界层的关系 { #prandtl }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟</span></div>

动画把 Pr 当成滑块来回拖，重点看**速度边界层和温度边界层谁厚**：油、水、空气、液态金属各是什么样。英文配音，配中英字幕，约 2 分 30 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/prandtl-video-poster.jpg?v=20261209e" style="width:100%;border-radius:8px">
  <source src="videos/prandtl.mp4?v=20261209e" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/prandtl.mp4">下载后观看</a>。
</video>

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

$\nu$ 大说明粘性的影响传得远
，速度边界层厚；$a$ 大说明热量扩散得远，热边界层厚。两者相比，就是两个边界层的厚度之比。

**这个关系考试不一定给，要背。** 只适用于层流外掠平板，$Pr\ge0.6$。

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

### 相似原理与特征数 { #similarity }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟</span></div>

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

#### 雷诺比拟 { #reynolds-analogy }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：背熟结论和条件</span></div>

2023–2024 学年的简答题考过这一条：“采用 $C_f/2=St$ 近似时要注意什么”。这部分是教材 5.4.4–5.4.5 的类比法，前人整理为不考，但因为考过，这里不标灰。

!!! key-point "雷诺比拟与契尔顿–柯尔本比拟"
    动量传递和热量传递的机理相同，都是靠分子扩散和湍流脉动。对于外掠平板，当 $Pr=1$ 时，速度分布与无量纲温度分布完全一样，于是由摩擦系数可以直接算出对流传热系数：

    $$
    St=\frac{Nu}{Re\,Pr}=\frac{h}{\rho c_pu_\infty}=\frac{C_f}{2}\qquad(\text{雷诺比拟})
    $$

    $St$ 叫斯坦顿数。$Pr\ne1$ 时用修正形式：

    $$
    St\,Pr^{2/3}=\frac{C_f}{2}\qquad(\text{契尔顿–柯尔本比拟，}0.6<Pr<60)
    $$

    **使用时要注意**（简答答题要点）：

    1. 原始形式只在 $Pr\approx1$ 时成立，气体大致可以，液体必须用 $Pr^{2/3}$ 修正。
    2. $C_f$ 只能是**摩擦阻力**系数。流动分离、绕流钝体时有很大的形状阻力（压差阻力），比拟不成立；所以它适用于平板、管内这类没有分离的流动。
    3. 要求没有压力梯度（或很小）、常物性。

    用途：测出（或查到）摩擦阻力，就能估算对流传热系数，省去传热实验。

### 概念辨析与生活现象（高频简答） { #convection-life }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会分析</span></div>

这一类题往年最爱出，答题模板是：**先判断主要热阻在哪一侧或哪种机理，再说明改变什么来加强/削弱传热**。

??? example "题 5-7｜暖气片为什么一般放在窗户下面（西交 2005）"
    - 提高换热效率：靠近窗户处空气温度较低，暖气片放在窗下时，暖气片与周围空气的温差 $\Delta t$ 最大，换热量增加；
    - 使室内温度分布均匀：窗边冷空气被先加热，受热后上升形成自然对流，整个房间都被加热。
    - 题 5-54（哈工大 2003–2004）补充：散热器应放在 **相对较低** 的位置（热空气上浮），并尽量靠近外墙、外窗，使室外冷空气进入后立刻被加热，不至于有吹冷风的感觉。

??? example "题 5-8｜测量管道内流体温度的套管误差（西交 2005，题号推定）"
    （1）误差来源：沿套管高度方向（肋的方向）有热量导出，**套管表面与流体之间存在传热热阻**，所以温度计示值偏离真实流体温度。

    （2）减小误差：一方面选导热系数小的材料做套管、增加套管壁热阻、减小沿肋高方向导热；另一方面加强套管与流体之间的对流换热，增大 $h$（如套管外加肋片增大面积）。

??? example "题 5-49｜测高温空气温度时示值与 $t_w$、$t_f$ 的关系（石大华东 2005–2006）"
    温度计示值 $t_g$ 由套管与气流的对流换热和与管壁的辐射换热平衡决定：

    - 若 $t_w>t_f$，则 $t_w>t_g>t_f$，测得温度偏高；
    - 若 $t_w<t_f$，则 $t_w<t_g<t_f$，测得温度偏低。

??? example "题 5-9、5-10｜用空气冷却高温设备的内通道壁；冷油器与暖风机加螺旋金属丝（西交 2004，题号推定）"
    - **在通道中加沿轴向的金属平板**：能强化冷却。相当于增加了肋片、强化了散热；增强了辐射散热；增加了流体的扰动、破坏了边界层；减小了对流传热热阻。所以设备内通道壁的冷却加强，壁温下降。
    - **管内加螺旋金属丝**：对冷油器，油粘度大，油侧表面传热系数小，是整个传热过程热阻的主要部分，加螺旋丝破坏边界层、减小油侧热阻，**效果明显**；对暖风机，空气侧 $h$ 比水侧小很多，空气侧才是主要热阻，在管内（热水侧）加螺旋丝只能强化热水侧换热，对总热阻减小很少，**效果不明显**。
    - 规律：**强化传热要强化热阻最大的那一侧**（题 5-57 同理，冷油器提高冷却水流速效果不明显，因为主要热阻在油侧）。

??? example "题 5-55、5-56｜稀饭与对流传热强弱（哈工大 2003–2004）"
    - 5-55：碗放在水盆中冷却，搅动稀饭比搅动水冷却得快。稀饭与水间的传热过程中，**稀饭侧热阻为主要热阻**，要强化换热应先从稀饭侧入手；搅动稀饭形成强制对流，稀饭内温度基本一致，加大了与外界的传热温差。
    - 5-56：对流传热的“强弱”指 $h$ 的大小；传热量还与面积、温差有关。**传热量大，对流传热过程不一定强。**

??? example "题 5-40、5-48（冷热感觉）"
    - 5-40（北航 2005–2006）：同温度的水和空气，手放进水里感觉更冷。水的密度约为空气的 1000 倍，而运动粘度相差不多，故同样速度下水中的 $Re$ 远大于空气中，$Nu$ 大；水的导热系数也比空气大得多，所以水中 $h$ 远大于空气中，感觉不一样。
    - 5-48（石油大学华东 2005–2006）：骑摩托比步行更冷，因为强制对流强度与流体壁面的相对速度有关，速度越大 $h$ 越大，散失的热量越多；戴皮手套、护膝则是透气性差、导热系数小，增加了传热热阻。
    - 往年卷的“冬天有风更冷”“火烤胸前暖、风吹背后寒”都属于这一类：**有风 → 强制对流 → $h$ 增大 → 散热增加**。

### 例题与考研题 { #ch5-problems }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会计算</span></div>

??? example "例 5-23｜平板层流换热量（华北电力 2005）"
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

??? example "例 5-25｜水平壁上流过的水，求中部局部和平均 $h$ 及热流密度（华北电力 2004）"
    水从恒温大平壁面上流过，求流体流到平壁中部（$x=0.5$ m）的局部表面传热系数、平均表面传热系数和热流密度。已知 $u_\infty=1.0$ m/s，水温 35℃，$\lambda=0.63$ W/(m·℃)，运动粘度 $\nu=0.732\times10^{-6}$ m²/s（原题印为 kg/(m²·s)，量纲应为 m²/s），$Pr=4.87$，壁温 95℃，壁长 1000 mm，适用关联式 $Nu_x=0.332Re_x^{1/2}Pr^{1/3}$。

    笔记里只写了思路：$Re_x=\dfrac{u_\infty x}{\nu}$，由 $Nu_x$ 得 $h_x$，$\bar h=2h_x$（$x=L$），$q=h(t_w-t_f)$。**补算**：

    - 中部：$Re_x=\dfrac{1.0\times0.5}{0.732\times10^{-6}}\approx6.83\times10^5$，$Nu_x\approx274\times1.695\approx465$，$h_x=\dfrac{465\times0.63}{0.5}\approx586$ W/(m²·℃)，局部热流密度 $q_x=h_x\Delta t\approx586\times60\approx3.5\times10^4$ W/m²；
    - 全板平均：$Re_L\approx1.37\times10^6$，$Nu_L=0.664Re_L^{1/2}Pr^{1/3}\approx1316$，$\bar h\approx829$ W/(m²·℃)，平均热流密度 $\bar q\approx5.0\times10^4$ W/m²。

    注意：此时 $Re$ 已超过平板临界值 $5\times10^5$，严格说层流公式已不适用，这里按题目指定公式计算；做题时要留意。笔记里提醒的 $t_m=\dfrac{t_f+t_w}{2}=65$℃ 与题目直接给的物性温度（35℃）不一致，按题给物性算。

??? example "例 5-31｜空气纵掠平板：边界层厚度表与换热量（国防科大 2005）"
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

## 第六章 · 单相对流传热的实验关联式 { #ch6 }
<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：管内湍流会算，强化传热要能答</span></div>

!!! info "章节概览"
    管内强制对流、外部强制对流、自然对流。老师明确不考 6.3 射流冲击传热、6.5 微尺度通道与纳米流体、6.6 强化单相对流传热的技术、机理及性能评价；但回忆卷出过“强化单相对流传热的原理与技术”的简答（考生说“第一次考到星号章节”），原理要会，见本章最后一节。前人整理的其他不考内容（Gnielinski 公式、层流关联式、管束和球体的部分公式等）逐节列在[考纲取舍](#exam-scope)里。

    计算以 **管内湍流 Dittus–Boelter 公式 + 热平衡求管长**为主，每年“逆流换热器求管长/面积”大题的管内侧 $h$ 都用本章公式算。

??? note "资料来源"
    依据对流笔记第 8–12 页（含手写要点、教材图、作业题）整理。管内、横掠、自然对流三块各自成节；题目放在对应知识点下面。笔记没有讲到的内容（Gnielinski 公式、过渡区与粗糙管、液态金属、各类管束的系数表等）前人整理为不考，不展开。标“补充”“补算”“推定”的是整理时加的，不是笔记原文。

### 管内强制对流传热 { #internal-flow }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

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

??? example "例 6-1｜空气在管内被加热，出口温度；流速加倍后出口温度升高还是降低（西交 2005，题号推定）"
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

??? example "例 6-12｜冷凝器铜管内的冷却水，求管长（哈工大 2003–2004，题号推定）"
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

??? example "例 6-6｜环形夹层中水被加热：套管长度与出口热流密度（华中科大 2004，题号推定）"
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

    由 $\Phi=h\pi d\,L\,\Delta t_m$（传热面是内管外表面，$d=0.04$ m）得 $L\approx2.5$ m（笔记写 2.532 m，按上面数字算得 2.556 m，差别来自取整）。出口截面局部热流密度 $q=h(t_w-t'')=3747\times(100-50)\approx1.87\times10^5$ W/m²。

    要点：环形通道的 **特征长度用当量直径 $d_e=D-d$**，**加热面面积用内管外表面**，两个不要混；$\eta_f/\eta_w$ 是变物性修正。

#### 管内强制对流的强化：螺旋管

流体在弯曲管道（螺旋管）里向前运动时连续改变方向，在横截面上引起 **二次环流**，从而强化传热（见上面 $c_R$）。

### 外部强制对流传热 { #external-flow }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会用公式</span></div>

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

??? example "例 6-7｜热线法测空气来流速度（北科大 2008）"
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
    2. <span class="exam-skip">后排管易受前排管尾流的影响，因而 **排数越多，扰动加剧，换热增强**，因此要引入管排修正系数 $\varepsilon_n$（总排数超过 10 或 16 时修正消失，笔记批注）。</span>

### 自然对流传热 { #natural-convection }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：理解概念</span></div>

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

??? example "例 6-2｜人体简化为竖直圆柱的自然对流散热量（华中科大 2006）"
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

### 强化单相对流传热（原理与技术） { #enhance-single-phase }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟</span></div>

!!! key-point "强化的原理：提高 $h$（或增大面积、温差），抓住热阻最大的一侧"
    1. **理论根据**：$h=-\dfrac{\lambda}{\Delta t}\dfrac{\partial t}{\partial y}\Big|_w$，**使边界层变薄、破坏边界层、增强流体扰动**，壁面处温度梯度变大，$h$ 增大（题 5-19）。
    2. **抓主要热阻**：多热阻串联时，应先强化 **热阻最大的那一侧**（即 $h$ 小的一侧）——冷油器强化油侧、暖风机强化空气侧，强化水侧效果不明显（题 5-9、5-10、5-57）。
    3. **别忘了面积和温差**：传热量 $\Phi=hA\Delta t$，增大 $A$（加肋片）或 $\Delta t$ 也能增加传热量；但“传热量大”不等于“对流传热强”（题 5-56）。

!!! tip "常见技术（可答三条）"
    以下由笔记各处内容整理，**教材 6.6 节的完整分类笔记里没有**，考前对一下教材：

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

## 第七章 · 相变对流传热的计算 { #ch7 }
<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：定性分析，不考公式计算</span></div>

!!! info "章节概览"
    凝结与沸腾的模式、大容器沸腾曲线、影响因素、热管。前人整理为不考：7.2 膜状凝结分析解及计算关联式、7.3.2 管内强制对流冷凝、7.4.3 中“液体必须过热”一段、7.4.4 微液层、7.5 大容器沸腾的实验关联式、7.6.1 影响大容器沸腾传热的因素、7.6.2 管内强制对流沸腾及降膜蒸发、7.7 热管简介、7.8 固液相变传热简介；但热管分段和沸腾曲线在往年填空里出现过（2024–2025 卷：大容器沸腾过程、不凝性气体对沸腾/凝结的影响；回忆卷：热管三段）。

    **基本不算数，全是定性分析**：膜状与珠状凝结、不凝性气体、沸腾曲线四个区、$q_{max}$ 的意义。答题要说清热阻、驱动力、气泡。

??? note "资料来源"
    依据对流笔记第 13–18 页整理（凝结传热一节来自教材，沸腾传热一节是笔记补充的另一份资料）。笔记没有讲热管，按回忆卷的考点补了一段，标“补充”；其余沿用笔记。

### 凝结传热 { #condensation }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：理解概念</span></div>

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
- <span class="exam-skip">**管内凝结**：蒸汽在压差作用下流经管内，凝结换热与蒸汽流速有关。以水平管为例，蒸汽流速低时，凝结液积聚在管子下部，蒸汽位于上部，$h$ 较大；流速增大时，凝结液分布于管子周围形成环状流动，中心是蒸汽核，随流动进行液膜不断增厚，以致凝结完时占据整个截面，$h$ 急剧下降；</span>
- **蒸汽流速**：努塞尔理论忽略了流速，只适用于流速较低的场合。蒸汽流速高时（水蒸气 $>10$ m/s），蒸汽流对液膜表面会产生明显的粘滞应力：若流动方向与液膜重力场一致，使液膜 **拉薄**，$h$ 增加；若相反，则阻滞液膜流动、使其 **增厚**，$h$ 下降；
- **过热蒸汽**：前面公式针对饱和蒸汽，对过热蒸汽，只须用过热蒸汽与饱和液的 **焓差** 代替式中的潜热即可。

??? example "题 7-14｜电厂凝汽器与锅炉炉膛：什么时候要考虑辐射（浙大 2006，题号推定）"
    - **凝汽器**：水蒸气与管壁之间的换热可以不考虑辐射。因为水蒸气与管壁之间的对流换热是伴随有相变的凝结换热，凝结传热表面传热系数比较大，而水蒸气与管壁间的温差较小，两者之间的辐射传热量较少。
    - **炉膛**：烟气与水冷壁之间的换热必须考虑辐射。因为火焰温度高达 1000℃ 以上，辐射换热量很大，而炉膛烟气流速很小，对流换热量相对较小。

??? example "题 7-16｜游泳者刚上岸为什么觉得冷，太阳出来后怎样（浙大 2000）"
    游泳者出水后，皮肤上发生的传热过程包括：皮肤与水膜之间伴随有相变的对流换热，水膜内部的导热，水膜外表面与空气之间的对流换热，以及皮肤与环境的辐射传热。

    伴随有相变（蒸发）的对流传热表面传热系数的数量级为 $10^4$，而皮肤与空气的对流换热系数数量级为 $10^2$，所以皮肤上有水膜时比皮肤完全干时对流换热强得多，**所以觉得冷**。

    太阳出来时，除了上述对流换热外，皮肤与太阳存在辐射换热，由于太阳温度很高，辐射吸收的热量能抵消相变换热放出的热量，所以感觉温暖。

### 沸腾传热 { #boiling }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：背熟</span></div>

!!! definition "沸腾"
    液体吸热后在其内部产生汽泡的汽化过程。特点：汽化吸收大量潜热；汽泡形成和脱离时带走热量，使加热表面不断受到冷流体的冲刷和强烈扰动，所以 **沸腾传热强度远大于无相变的换热**。

分类：大容器沸腾（池内沸腾）、强制对流沸腾（管内沸腾），每种又分过冷沸腾和饱和沸腾。产生沸腾的条件：**液体必须过热，并要有汽化核心**。

!!! key-point "沸腾换热的几个特点"
    - 同凝结一样，沸腾属有相变的对流换热，牛顿冷却公式仍适用：$q=h\,(t_w-t_s)$；
    - 沸腾换热的 **推动力是壁面过热度 $\Delta t=t_w-t_s$**，壁面过热是产生沸腾换热的先决条件；
    - 汽泡只在加热面个别地方产生，长到一定尺寸才离开，周围液体补充后重新形成汽泡，周而复始，对加热面附近流体产生剧烈扰动，因此 $h$ 很大；
    - 引起沸腾的加热方式有两种：**控制壁温**（改变 $\Delta t$）与 **控制热流**（改变 $q$）。

#### 大容器饱和沸腾曲线

动画沿着沸腾曲线走一遍：自然对流、核态沸腾、临界热流密度、过渡沸腾、膜态沸腾，重点看**控制热流密度时为什么会直接跳到膜态、把管子烧毁**。英文配音，配中英字幕，约 2 分 50 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/boiling-curve-video-poster.jpg?v=20261210a" style="width:100%;border-radius:8px">
  <source src="videos/boiling-curve.mp4?v=20261210a" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/boiling-curve.mp4">下载后观看</a>。
</video>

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

??? example "笔记手写例子：水珠在 120℃ 与 300℃ 铁板上谁先蒸干"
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
2. <span class="exam-skip">**过冷度**：只影响过冷沸腾，不影响饱和沸腾。核态沸腾起始段自然对流机理占相当比例，$h\sim(t_w-t_f)^{1/4}$，因此过冷使该区域传热加强；</span>
3. <span class="exam-skip">**液位高度**：液位足够高时 $h$ 与液位高度无关；液位降低到某一值（临界液位）以下，$h$ 随液位降低而升高；</span>
4. <span class="exam-skip">**重力加速度**：在 $0.1\sim100\times9.8$ m/s² 范围内，$g$ 对核态沸腾的换热规律没有影响，但对自然对流传热有影响：$Gr$ 随 $g$ 增大，$Nu$ 增大，换热加强；</span>
5. **沸腾表面的结构**：表面上的微小凹坑最容易产生汽化核心，凹坑多则汽化核心多，换热得到强化。近几十年来强化沸腾传热的研究主要是增加表面凹坑。

!!! warning "易错：不凝性气体对凝结与沸腾的作用相反"
    对 **凝结**：使 $h$ 显著 **降低**（气体层增阻 + 饱和温度下降）。对 **沸腾**：某种程度上 **强化**。2024–2025 卷填空就考了这一对比。

### 综合比较与判断 { #phase-change-compare }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会分析</span></div>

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

### 热管 { #heat-pipe }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：背熟</span></div>

!!! note "补充：热管（笔记没讲，按回忆卷考点补充）"
    热管是利用工质在封闭管内的 **沸腾（蒸发）和凝结** 来传热的高效传热元件，分为三段：

    - **蒸发段**：工质吸热蒸发，汽化潜热被带走；
    - **绝热段**：蒸汽在压差下流向另一端，几乎无热量损失；
    - **冷凝段**：蒸汽遇冷凝结放出潜热，凝结液沿吸液芯（或靠重力）回流到蒸发段。

    因为两端都是相变换热，且蒸汽流动阻力很小，热管的等效导热能力可以比同尺寸的实心铜棒高几个数量级。往年填空考过“热管三段名称”；其工作原理的细节（吸液芯、工质选择）教材 7.7 节不要求。

---

## 第八章 · 热辐射基本定律和物体的辐射特性 { #ch8 }
<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：定律会用，概念要讲清</span></div>

!!! info "章节概览"
    黑体辐射定律（斯忒藩–玻耳兹曼、普朗克、维恩位移、兰贝特）、实际物体的发射率与吸收比、灰体与漫射体、基尔霍夫定律。前人整理为不考：8.4.2 光谱辐射能在气层中的定向传递、8.4.3 平均射线程长、8.4.4 水蒸气和二氧化碳的发射率与吸收比计算、8.6 太阳与环境辐射（只看文字）。

    往年填空、简答都从这里取材：**维恩位移定律（人体辐射波长）、基尔霍夫定律的几个层次、光谱发射率随波长变化时全波段发射率随温度怎么变、保暖内衣、玻璃温室、结霜**。本章没有大计算，第九章的计算要用这里的概念。

??? note "资料来源"
    依据辐射笔记第 3–12 页整理：按“黑体 → 实际物体 → 灰体、漫射体 → 基尔霍夫”的顺序，题 8-1 至 8-33 放在对应知识点下面。标“补充”“补算”“推定”的是整理时加的；题号被批注遮住的按顺序推定并注明。

### 热辐射的本质与特点 { #radiation-basics }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：背熟</span></div>

!!! definition "热辐射"
    热辐射是物体由于热的原因向外发射电磁波的过程。任何物体的温度只要高于“绝对零度”，便会不停地向外发射电磁波。电磁波都以光速传播：$c=\lambda f$，真空中 $c_0=3\times10^8$ m/s，介质中 $c=c_0/n<c_0$（$n$ 为折射率）。

**波长范围**（笔记两处写法不同，都要认识）：

- 热射线涵盖的波长大约为 $0.1\sim100\ \mu\text{m}$；
- 工业上有实际意义的热辐射区域一般取 $0.8\sim100\ \mu\text{m}$（以红外为主），其中大部分能量位于红外线区段的 $0.76\sim20\ \mu\text{m}$；
- **可见光** $0.38\sim0.76\ \mu\text{m}$，在热辐射能量中的比重不大。

!!! key-point "热辐射和辐射换热的特点"
    1. **无需借助任何介质**，可在真空中进行，在真空中传播效果更佳，能穿过真空区和低温区；
    2. 物体温度高于绝对零度就不停地向外辐射能量，所以物体间的辐射换热实际上是一种 **热动平衡**；
    3. 辐射换热中不仅存在 **能量的转移**，还存在 **能量形式的转换**：发射时热能先转化为辐射能，被吸收时再由辐射能转化为热能（与导热、对流不同）；
    4. 黑体的辐射能力与热力学温度的 **四次方** 成正比，所以辐射换热在 **高温时** 显得更重要；
    5. 物体的发射和吸收特性不仅与温度及表面状况有关，还随波长和方向而异，所以辐射换热远比导热、对流复杂。

!!! warning "易错：辐射换热也不是单向的"
    热辐射“不停地向外发射”，所以两物体之间 **同时在互相辐射**，“辐射换热量”指 **净值**（发射减吸收）。温度相同的物体之间辐射没有停止，只是净换热为零，这叫“热动平衡”。

### 物体表面对电磁波的作用 { #absorptivity }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：背熟</span></div>

!!! definition "吸收比、反射比、透射比"
    外界单位时间内投射到物体表面上的全波长范围内的辐射能称为投入辐射能 $Q$，其中被吸收 $Q_\alpha$、被反射 $Q_\rho$、穿透 $Q_\tau$：$Q_\alpha+Q_\rho+Q_\tau=Q$。

    $$
    \alpha=\frac{Q_\alpha}{Q},\quad\rho=\frac{Q_\rho}{Q},\quad\tau=\frac{Q_\tau}{Q},\qquad \alpha+\rho+\tau=1
    $$

    同理，对波长 $\lambda$ 的辐射有光谱吸收比 $\alpha_\lambda$、光谱反射比 $\rho_\lambda$、光谱透射比 $\tau_\lambda$。

| 物体 | 条件 |
|------|------|
| 大多数固体和液体 | $\tau=0$，$\alpha+\rho=1$（吸收、反射都在 **表面** 进行） |
| 不含颗粒的气体 | $\rho=0$，$\alpha+\tau=1$（辐射、吸收在 **整个容积** 中进行） |
| 黑体 | $\alpha=1$（$\rho=0,\ \tau=0$） |
| 镜体或白体 | $\rho=1$ |
| 透明体 | $\tau=1$ |

!!! definition "黑体与灰体"
    - **黑体**：能吸收投入到其面上的 **所有** 热辐射能的物体，$\alpha=1$，$\rho=0$，$\varepsilon=1$，是科学假想的物体。可以人工制造近似的黑体：**选用吸收比 $\alpha$ 大的材料制成空腔，壁面恒温均匀，并开一个小孔，小孔就具有黑体特性；孔越小，吸收比 $\alpha$ 越高**（往年卷也考过“构造黑体模型”）。
    - **灰体**：光谱辐射特性不随波长而变化的假想物体，即 $\alpha_\lambda,\rho_\lambda,\tau_\lambda$ 等于常数：$\alpha=\alpha_\lambda$，$\rho=\rho_\lambda$，$\tau=\tau_\lambda$。

### 黑体辐射的基本定律 { #blackbody-laws }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

#### 斯忒藩–玻耳兹曼定律（四次方定律）

先定义 **辐射力 $E$**：单位时间、单位面积的辐射表面向 **半球空间所有方向** 所发射的 **全部波长** 的总能量，单位 W/m²。

!!! key-point "斯忒藩–玻耳兹曼定律"
    黑体辐射力与热力学温度四次方成正比：

    $$
    E_b=\sigma T^4=C_0\left(\frac{T}{100}\right)^4
    $$

    $\sigma=5.67\times10^{-8}$ W/(m²·K⁴) 为黑体辐射常数，$C_0=5.67$ W/(m²·K⁴) 为黑体辐射系数。$T$ 必须用 **热力学温度（K）**。**考试经常不给 5.67，要背。**

#### 普朗克定律

!!! definition "光谱辐射力 $E_\lambda$ 与普朗克定律"
    **光谱辐射力**：单位时间内物体单位表面积向半球空间所有方向发射的、在波长 $\lambda$ 附近单位波长的能量，单位 W/(m²·μm)：$E_\lambda=\dfrac{E_{(\lambda\sim\lambda+\mathrm d\lambda)}}{\mathrm d\lambda}$。

    **普朗克定律**给出黑体光谱辐射力与波长、温度的关系：

    $$
    E_{b\lambda}=\frac{c_1\lambda^{-5}}{\mathrm e^{c_2/(\lambda T)}-1}=f(\lambda,T)
    $$

    $c_1=3.742\times10^{-16}$ W·m²，$c_2=1.4388\times10^{-2}$ m·K。辐射力是光谱辐射力对全波长的积分：$E_b=\displaystyle\int_0^\infty E_{b\lambda}\,\mathrm d\lambda$（即光谱辐射力曲线下的面积）。

**曲线的特点**：黑体光谱辐射力随波长 $\lambda$ 增加先增后降，有一个峰值；**温度升高，各波长上的 $E_{b\lambda}$ 都增大，峰值向短波方向移动**（温度变化，分布变化）。

#### 维恩位移定律

!!! key-point "维恩位移定律（高频）"
    对应最大光谱辐射力的波长 $\lambda_m$ 与温度 $T$ 成反比：

    $$
    \lambda_m\,T=2.8976\times10^{-3}\ \text{m·K}\ (\approx2.9\times10^{-3}\ \text{m·K}=2897.6\ \mu\text{m·K})
    $$

    温度越高，最大辐射波长越短（题 8-16、8-20：浙大填空“维恩位移定律”）。

??? example "补充：由人体温度求辐射波长（回忆卷填空）"
    人体 $T\approx310$ K（37℃）：$\lambda_m=\dfrac{2.8976\times10^{-3}}{310}\approx9.3\ \mu\text{m}$，位于红外波段，**属于热辐射范围**（$0.1\sim100\ \mu$m）。太阳表面约 5762 K：$\lambda_m\approx0.5\ \mu$m，在可见光区。

#### 波段辐射的计算（黑体辐射函数）

波长 $0\sim\lambda$ 范围的黑体辐射力占总辐射力的百分数，称 **黑体辐射函数**，是 $\lambda T$ 的函数，可查表：

$$
F_{b(0\text{–}\lambda)}=\frac{E_{b(0\text{–}\lambda)}}{E_b}=\frac{\int_0^\lambda E_{b\lambda}\,\mathrm d\lambda}{\sigma T^4}=f(\lambda T)
$$

$$
E_{b(\lambda_1\text{–}\lambda_2)}=\left[F_{b(0\text{–}\lambda_2)}-F_{b(0\text{–}\lambda_1)}\right]E_b
$$

（后一项 = 后一波长的函数值减前一波长的函数值，再乘 $E_b$。）

#### 兰贝特定律（方向分布）

!!! definition "立体角与辐射强度"
    **立体角** $\Omega=\dfrac{A_c}{r^2}$（半径为 $r$ 的球面上面积 $A_c$ 与球心所对应的空间角度），单位 sr（球面度）；微元立体角 $\mathrm d\Omega=\sin\theta\,\mathrm d\theta\,\mathrm d\varphi$（$\theta$ 纬度角，$\varphi$ 经度角）。

    **定向辐射强度 $I$**（题 8-4、8-32）：单位时间内从单位 **可见面积**（$\mathrm dA\cos\theta$，即在该方向的投影面积）所发出的、包含在单位立体角内的全波长辐射能：

    $$
    I(\theta,\varphi)=\frac{\mathrm d\Phi}{\mathrm dA\,\cos\theta\,\mathrm d\Omega}\qquad[\text{W/(m}^2\cdot\text{sr)}]
    $$

    （题 8-32 中科院 2009 给的是限定波长的光谱形式 $I_\lambda=\dfrac{\mathrm d\Phi}{\mathrm dA\cos\theta\,\mathrm d\Omega\,\mathrm d\lambda}$，不限波长时去掉 $\mathrm d\lambda$。）

!!! key-point "兰贝特定律与辐射力的关系"
    黑体辐射按空间方向的分布：

    $$
    \frac{\mathrm d\Phi(\theta)}{\mathrm dA\,\mathrm d\Omega}=I\cos\theta
    $$

    即 **黑体的定向辐射强度 $I_b$ 与方向无关**（$I_b$ 是常数），而单位 **实体面积** 上各方向的辐射能量按 $\cos\theta$ 分布：**垂直表面方向最大（$I$），平行表面方向为 0**，因为可见面积正比于 $\cos\theta$（题 8-23 浙大）。辐射力与辐射强度的关系：

    $$
    E_b=\pi I_b\quad(\text{对漫射表面 }E=\pi I)
    $$

    题 8-27（南航 2000）：辐射力是单位时间内单位表面积向其上的半球空间所有方向辐射出去的全部波长的辐射能，单位 W/m²，量纲 $[MT^{-3}]$；对于扩散辐射表面 $E=\pi I$，数值上辐射力是辐射强度的 $\pi$ 倍。

### 实际物体的辐射特性 { #real-emission }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会分析</span></div>

!!! definition "发射率（黑度）"
    实际物体的辐射力总小于同温度下黑体的辐射力，二者之比称为 **发射率（黑度）** $\varepsilon$：

    $$
    \varepsilon=\frac{E}{E_b},\qquad E=\varepsilon E_b=\varepsilon\sigma T^4=\varepsilon C_0\left(\frac{T}{100}\right)^4
    $$

    **光谱发射率**：$\varepsilon(\lambda)=\dfrac{E_\lambda}{E_{b\lambda}}$，二者关系 $\varepsilon=\dfrac{\int_0^\infty\varepsilon(\lambda)E_{b\lambda}\,\mathrm d\lambda}{E_b}$。

    发射率是 **物性**：取决于 **物质种类、表面温度和表面状况**，只与发射辐射的物体本身有关，**与外界条件无关**。

!!! tip "灰体的发射率"
    灰体 $\varepsilon(\lambda)=$ 常数，所以 $\varepsilon=\varepsilon(\lambda)$。实际物体的光谱辐射力随波长的变化规律不同于黑体和灰体，**实际物体的光谱发射率是波长的函数**（辐射特性对波长的 **选择性**）。

!!! key-point "漫射体与定向发射率"
    **定向发射率（定向黑度）** $\varepsilon(\theta)=\dfrac{E(\theta)}{E_b(\theta)}=\dfrac{I(\theta)}{I_b}$。黑体的定向发射率恒为 1。定向辐射强度随 $\theta$ 的分布满足兰贝特定律、其定向发射率为小于 1 的 **常数** 的物体称为 **漫射体**；实际物体不是漫发射体，$I(\theta)=\varepsilon(\theta)I_b$ 是 $\theta$ 的函数。对绝大多数工程材料，可近似认为半球总发射率等于法向发射率，$\varepsilon\simeq\varepsilon_n$，可当作漫射体（$\varepsilon(\theta)=$ 常数）。

!!! tip "题 8-18、8-33 漫射灰表面"
    漫射：各朝向辐射同性，满足兰贝特定律；**漫—灰表面**：漫射的灰表面，其光谱吸收比 $\alpha(\lambda)$ 以及定向发射率 $\varepsilon(\theta)$ 都等于常数，即物体在各个方向上的辐射一致，并且光谱吸收比与波长无关。（题 8-2：将实际表面视为漫—灰表面，就把工程复杂的辐射换热转化为简单的问题，可以大量简化工程计算，由此引起的误差在工程允许范围内。）

??? example "气体辐射的特点（简答用，不考细节）"
    - 单原子气体和分子结构对称的双原子气体（空气、$H_2$、$O_2$、$N_2$ 等）**无发射、吸收能力**（相当于透明体，$\tau=1$）；
    - 三原子分子（$CO_2$、$H_2O$）、多原子分子、不对称双原子气体（$CO$）有辐射能力；
    - 气体辐射 **对波长有选择性**；气体的辐射和吸收是 **在整个容积中进行的**（题 9-9、9-16）。

    **贝尔定律**（题 9-20）：$I_{\lambda,s}=I_{\lambda,0}\,\mathrm e^{-k_\lambda s}$，$I_{\lambda,0}$ 为投射到气体界面 $x=0$ 处的光谱辐射强度，$I_{\lambda,s}$ 为通过一段距离 $s$ 后的辐射强度，$k_\lambda$ 为光谱减弱系数。

### 实际物体的吸收比与基尔霍夫定律 { #kirchhoff }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：背熟</span></div>

动画从两块平板的辐射平衡推出 α=ε，重点看**这个结论成立的条件**、几个层次的适用范围，以及**选择性涂层为什么能做到 α≈0.9、ε≈0.1**。英文配音，配中英字幕，约 2 分 40 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/kirchhoff-video-poster.jpg?v=20261210d" style="width:100%;border-radius:8px">
  <source src="videos/kirchhoff.mp4?v=20261210d" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/kirchhoff.mp4">下载后观看</a>。
</video>

!!! key-point "吸收比取决于两方性质"
    实际物体的吸收比 $\alpha$ 不仅取决于物体本身的 **材料种类、温度及表面性质**，还与 **投入辐射的波长分布** 有关，因此和投入辐射的 **发射体温度** 有关：

    $$
    \alpha=\frac{\int_0^\infty\alpha(\lambda,T_1)\,\varepsilon(\lambda,T_2)\,E_{b\lambda}(T_2)\,\mathrm d\lambda}{\int_0^\infty\varepsilon(\lambda,T_2)\,E_{b\lambda}(T_2)\,\mathrm d\lambda}=f(T_1,T_2,\text{表面 1 性质},\text{表面 2 性质})
    $$

    （$T_1$ 为吸收物体温度，$T_2$ 为投入辐射的发射体温度。）这点与发射率 $\varepsilon$ 只取决于自身不同。

**灰体的工程意义**：工业上经常遇到的热辐射温度在 $300\sim2000$ K 之间，绝大部分能量位于波长 $0.76\sim20\ \mu$m 的红外区域，在此范围内将大多数工程材料当作灰体，引起的误差可以忽略（题 8-22：玻璃在可见光区域穿透比较高，而在工业热辐射范围内光谱吸收比基本上与波长无关，所以可按灰体处理）。

!!! definition "基尔霍夫定律"
    当一实际物体与同温度下的黑体处于 **热平衡** 时：

    $$
    \alpha=\frac{E}{E_b}=\varepsilon
    $$

    推导：两块平行板，板 1 为黑体（$\alpha_b=\varepsilon_b=1$），板 2 为实际物体，净换热 $q=E-\alpha E_b$，热平衡（$T_1=T_2$）时 $q=0$，得 $\dfrac{E}{\alpha}=E_b$，即 $\alpha=\dfrac{E}{E_b}=\varepsilon$。

    **文字表述**：① 在热平衡下，任何物体的自身辐射和对来自黑体辐射的吸收比的比值，恒等于同温黑体的辐射力（$E/\alpha=E_b$）；② 与黑体处于辐射热平衡时，任意物体对黑体投入辐射的吸收比等于同温度下该物体的发射率。

两个结论：(1) 同样温度下，**辐射力越大的物体吸收比也越大**，善于发射的物体善于吸收；(2) 因为实际物体的 $\alpha<1$，所以相同温度下所有物体中 **黑体的辐射力最大**。

!!! key-point "基尔霍夫定律的三个层次（表 8-6，高频填空）"
    | 层次 | 表达式 | 成立条件 |
    |------|--------|----------|
    | 光谱、定向 | $\varepsilon(\lambda,\varphi,\theta,T)=\alpha(\lambda,\varphi,\theta,T)$ | **无条件**，光谱、定向发射比与吸收比是物体的固有特性 |
    | 光谱、半球 | $\varepsilon(\lambda,T)=\alpha(\lambda,T)$ | **漫射表面**，其发射比与吸收比与方向无关 |
    | 全波段、半球 | $\varepsilon(T)=\alpha(T)$ | 黑体辐射处于热平衡的任何物体，**或漫、灰表面** |

!!! warning "易错：什么时候才能用 $\varepsilon=\alpha$"
    - **灰体 + 漫射（漫灰表面）** 才能无条件有 $\alpha=\varepsilon$；
    - 一般物体只有在 **与黑体辐射处于热平衡**（投入辐射来自同温黑体）时才有 $\alpha=\varepsilon$；
    - 工程上多数物体当作漫灰表面处理，所以大量题目直接取 $\alpha=\varepsilon$；
    - 题 8-26（湖南大学）：“热辐射基尔霍夫定律只在热平衡条件下才成立”——**对**（指全波段、半球的那个层次）；
    - 题 8-5（华中科大 2005）：按基尔霍夫定律，物体表面的黑度等于其对同温度的黑体辐射的吸收率，条件是发射体为黑体且温度与吸收体相同；灰体是单色吸收率为常数的物体，所以它对来自不同温度的几何物体都有相同的吸收率，**因而无条件具有黑度等于其吸收率**。

!!! tip "补充（推理，回忆卷常考）：光谱发射率随波长变化时，全波段发射率和吸收率随温度怎么变"
    由 $\varepsilon=\dfrac{\int\varepsilon(\lambda)E_{b\lambda}\mathrm d\lambda}{E_b}$ 可见，$\varepsilon$ 是 $\varepsilon(\lambda)$ 以 $E_{b\lambda}$ 为权重的加权平均。温度升高时，$E_{b\lambda}$ 的峰值向 **短波** 移动，权重集中到短波段。

    所以：**若 $\varepsilon(\lambda)$ 随波长增大而增大**（短波小、长波大），温度升高时 $\varepsilon$ **减小**；反之增大。对 **吸收比**：$\alpha$ 取决于 **投入辐射的发射体温度**，同样的道理，若 $\alpha(\lambda)=\varepsilon(\lambda)$ 随 $\lambda$ 增大而增大，投入辐射的温度越高，$\alpha$ 越小。（题 8-1 与 8-25 也是这类思路。）

### 概念题与生活现象 { #radiation-life }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会分析</span></div>

??? example "题 8-1、8-25｜“常温下呈红色的物体，红光的光谱发射率比其他单色光高”对吗（华中科大 2006；上海九校联考 2002）"
    **不对**。常温下物体呈红色，是因为它只 **反射** 了红光，而几乎全部吸收了其他可见光，即红光的吸收比比其他单色光 **低**。由基尔霍夫定律，热平衡时任意物体对黑体投入辐射的吸收比等于同温度下该物体的发射率，所以事实上该物体在常温下红色光的光谱发射率较其他单色光的光谱发射率 **低**。

??? example "题 8-9｜常温下呈绿色的树叶，对绿光的光谱发射率（西交 2004）"
    树叶呈绿色，是因为对绿光反射多，并不是树叶温度而发光，与树叶对绿光的光谱发射率 **无关**（同上，反射多说明吸收小、发射率小）。

??? example "题 8-3、8-6｜钢锭加热时颜色的变化（华中科大 2006；西交 2005）"
    热射线主要由 **可见光和红外线** 组成。金属工件加热时，其热辐射光谱具有选择性，随温度升高，辐射能中重要部分的能量向 **波长较小** 的方向移动（维恩位移），不同温度时选择的辐射光谱不同，所以颜色依次发生 **黑、红、橙、白** 的变化。

!!! tip "光谱选择性简答的写法"
    每年一到两道。只写“有选择性”拿不到几分，要写出三点：

    1. 太阳近似 5800 K 黑体，能量集中在 $0.2\sim2.5\ \mu$m 的短波；室温物体约 300 K，辐射集中在 $10\ \mu$m 附近的长波红外。
    2. 玻璃透过可见光和近红外，几乎不透过长波红外。塑料膜、$\mathrm{CO_2}$ 同理。
    3. 短波进得来，长波出不去，热量留在里面。

    不计反射时 $\tau\approx1-\alpha$。

??? example "题 8-11、8-15、8-24｜选择性吸收（玻璃温室、CO₂、塑料大棚）"
    - **玻璃温室保温**（上海交大 2000）：玻璃对太阳辐射具有强烈的 **选择性**，它对可见光为主的太阳光透射率大，但对室内物体红外范围内的热辐射透射率低，所以产生温室效应。玻璃（对 $<2.5\ \mu$m 的太阳辐射透射比大，对 $>3\ \mu$m 的红外辐射透射比小，笔记写法）。
    - **大气 CO₂ 增加导致地球变暖**（东南大学 2000）：CO₂ 对光波的吸收具有选择性，它对红外波段的辐射有一定的吸收率，这样，以可见光为主的太阳能可到达地球表面，而地球上一般温度下的物体所辐射的红外范围内的热辐射则大量被这些气体吸收，无法散发到宇宙空间，导致地球表面温度逐渐升高。
    - **蔬菜塑料大棚**（浙大 2000）：塑料对太阳辐射具有选择性：大部分太阳辐射能穿透塑料进入棚内被吸热面吸收，而吸热面发出的常温下的长波辐射被塑料阻隔在棚内，产生温室效应。
    - **保暖内衣、“远红外升温”**（回忆卷）也属于这一类：从选择性吸收/反射、减小辐射散热、增加热阻去分析。

??? example "题 8-7、8-21、8-31 结霜（晴天、无云）"
    - **深秋早晨草地结霜**（西交 2005）：草地对地面可近似为绝热，所以草地接受空气对流热量等于它对太空的辐射。晴朗无风的夜晚，草地直接向天空辐射，辐射热量增加，草地温度与空气温度差值增大，结霜。
    - **为什么冬天早晨阴天不易结霜，晴天容易结霜**（浙大 2006）：阴天时，地面发出的热量有一部分会被空中的云层反射回来，一定程度上降低了地面热量的减少，使地面温度不会太低；晴天无云，地面直接向太空辐射，温度可低于 0℃。
    - **题 8-31（重庆大学 2007）**：(1) 有霜的早晨必然是 **晴天**（屋面能与太空辐射换热，而不是被云层挡住）；(2) 室外气温 **不一定** 低于 0℃，因为结霜是屋面与太空之间的辐射传热，辐射靠电磁波，不依赖介质，只要地面温度低于 0℃ 就可能结霜；(3) **结霜屋面的保温效果好**（屋面温度受室内温度的影响小，才容易达到低温形成结霜条件）。

??? example "题 8-8、8-10、8-17、8-19（灰体）"
    - 灰体是指光谱吸收比与波长无关的物体（光谱吸收比为常数）；灰体是对实际物体的吸收比进行抽象简化后的理想模型，只要在所研究的辐射波长范围内 $\alpha(\lambda)$ 为常数即可，不必要求对所有波长严格成立。
    - 引入灰体的意义：灰体无条件满足基尔霍夫定律，即其黑度等于吸收率，可以简化计算；工业上通常遇到的热辐射主要波长区段位于红外线范围，把大多数工程材料当作灰体处理所引起的误差是允许的，给辐射传热的计算带来很大的方便。

??? example "题 8-16、8-18、8-20（浙大填空，笔记原答案）"
    - 维恩位移定律：对应于最大光谱辐射力的波长 $\lambda_m$ 与温度 $T$ 成反比，$\lambda_mT=2.9\times10^{-3}$ m·K；
    - 普朗克定律揭示了 **黑体** 的单色辐射力按 **波长** 变化的分布规律；
    - 黑体的温度越高，其最大辐射波长越短，描述这一性质的物理定律叫 **维恩位移** 定律。

!!! example "微波炉加热是不是红外辐射（2024–2025 期末）"
    **不是。** 微波炉用的电磁波频率约 2.45 GHz，波长约 12 cm，远在热辐射的波长范围（0.1–100 μm）之外。

    微波的加热原理是：食物中的水分子等极性分子在高频交变电场中反复转向、相互摩擦，把电磁能直接变成热能，热量是在食物**内部**整体产生的。红外加热（烤箱、电暖器）则是热辐射被食物**表面**吸收，再靠导热传进内部，所以容易外焦里生。也正因为如此，微波炉里不能放金属容器：金属会反射微波，还可能打火。

---

## 第九章 · 辐射传热的计算 { #ch9 }
<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会画热阻网络、会算</span></div>

!!! info "章节概览"
    角系数的性质与求法，两黑体、两漫灰表面组成的封闭腔，多表面系统的网络法，遮热板，辐射传热的强化与削弱。前人整理为不考：9.1.3 中的直接积分法、9.2.4 低辐射镀膜玻璃双层窗、9.4 有气体参与的辐射传热（只看 p386 开头的文字）、9.5.2 中“遮热板的应用”、9.5.3 辐射制冷、9.6.1 测定炉膛辐射热流密度的简易方法。

    **往年每份卷子都有一道辐射网络大题**：两块平板置于大厂房/绝热房间内求净辐射量（回忆卷 16 分），三块平板插入遮热板反求发射率（2024–2025 卷），温度计/热电偶测温误差也在这里。**会画网络、会写节点方程、认出重辐射面和黑体表面，就拿了大半分。**

??? note "资料来源"
    依据辐射笔记第 8–12 页整理：理论按“角系数 → 两表面封闭腔 → 多表面网络 → 遮热板”重排，题目放到对应知识点下面。笔记里很多题只写了网络图和中间数据，没有算完，复算的数值标“补算”；题号被批注遮住的按顺序推定并注明。

### 角系数 { #view-factor }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

动画讲角系数的定义和**相对性、完整性、可加性**，再用代数法和交叉线法算三角形封闭腔，正好是 2023–2024 学年卷的计算题。英文配音，配中英字幕，约 3 分钟。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/view-factor-video-poster.jpg?v=20261210a" style="width:100%;border-radius:8px">
  <source src="videos/view-factor.mp4?v=20261210a" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/view-factor.mp4">下载后观看</a>。
</video>

!!! definition "角系数 $X_{1,2}$"
    表面 1 发出的辐射能中落到表面 2 上的 **百分数** 称为表面 1 对表面 2 的角系数，记为 $X_{1,2}$（题 9-19）。它是 **几何因子**，只与两表面的相对位置有关，与表面温度和 $\varepsilon$ 无关。

**成立假定**（题 9-4 华中科大 2004）：① 所研究的表面是 **漫射** 的（把从能量传递角度定义的角系数视为一个纯几何量，只能在等强辐射表面，也就是漫射表面之间的辐射能量传递中才能成立）；② 在所研究表面的不同地点上向外发射的辐射热流密度是均匀的。

!!! key-point "角系数的三个性质（题 9-17、9-21、9-22 填空，必会）"
    1. **相对性**：$A_1X_{1,2}=A_2X_{2,1}$（微元：$\mathrm dA_1X_{d1,d2}=\mathrm dA_2X_{d2,d1}$）；
    2. **完整性**：封闭系统中任一表面对各表面的角系数之和为 1：

        $$
        X_{1,1}+X_{1,2}+\cdots+X_{1,n}=\sum_{i=1}^nX_{1,i}=1
        $$

        非凹表面 $X_{1,1}=0$；凹表面 $X_{1,1}\ne0$；
    3. **可加性**：$X_{1,2}=\sum_iX_{1,2i}$——**只有角系数符号中第二个角码（接收表面）是可加的**，第一个角码不可加；反过来用发射面分块时要乘面积权重：$X_{2,1}=X_{2a,1}\dfrac{A_{2a}}{A_2}+X_{2b,1}\dfrac{A_{2b}}{A_2}$。

!!! tip "题 9-23（浙大 2000）半球内壁对底部半圆的角系数"
    答案 $\dfrac14$。理由：底面整个圆盘对半球内壁 $X=1$，由相对性，半球内壁对整个圆盘的角系数 $=\dfrac{\pi r^2}{2\pi r^2}=\dfrac12$，对其中一半圆盘就是 $\dfrac14$（题 9-13 中的 $X_{3,1}=X_{3,2}=0.25$ 是同一结论）。

#### 角系数的求法

**代数分析法**（利用相对性、完整性、可加性列方程）：

!!! key-point "三个非凹表面组成的封闭系统（二维）"
    由 $X_{1,2}+X_{1,3}=1$、$X_{2,1}+X_{2,3}=1$、$X_{3,1}+X_{3,2}=1$ 与三个相对性，联立得

    $$
    X_{1,2}=\frac{A_1+A_2-A_3}{2A_1},\quad X_{1,3}=\frac{A_1+A_3-A_2}{2A_1},\quad X_{2,3}=\frac{A_2+A_3-A_1}{2A_2}
    $$

    垂直纸面方向无限长时，$A$ 换成断面长度 $l$：$X_{1,2}=\dfrac{l_1+l_2-l_3}{2l_1}$（其余类推）。

!!! key-point "任意两个非凹表面的交叉线法（二维）"
    对 **垂直于纸面方向无限延伸** 的二维系统，用辅助线构成封闭腔：

    $$
    X_{ab,cd}=\frac{(bc+ad)-(ac+bd)}{2\,ab}=\frac{\text{交叉线之和}-\text{不交叉线之和}}{2\times\text{表面 }A_1\text{ 的断面长度}}
    $$

??? example "题 9-2｜求图 9-7 中表面 1 对表面 4 的角系数 $X_{1,4}$（华中科大 2005）"
    已知各表面面积 $A_1,A_2,A_3,A_4$ 以及 $X_{1+2,3+4}$、$X_{1+2,3}$、$X_{2,3+4}$、$X_{2,3}$。利用可加性（只对第二角码可加）和相对性：

    $$
    A_{1+2}\left(X_{1+2,3+4}-X_{1+2,3}\right)=A_1X_{1,4}+A_2X_{2,4},\qquad
    A_2X_{2,4}=A_2\left(X_{2,3+4}-X_{2,3}\right)
    $$

    所以

    $$
    X_{1,4}=\frac{A_{1+2}\left(X_{1+2,3+4}-X_{1+2,3}\right)-A_2\left(X_{2,3+4}-X_{2,3}\right)}{A_1}
    $$

### 两个表面的封闭腔 { #two-surface }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

#### 两黑体表面

!!! key-point "黑体表面的净辐射换热与空间辐射热阻"
    黑体表面 1、2 之间的辐射传热量：

    $$
    \Phi_{1,2}=A_1X_{1,2}E_{b1}-A_2X_{2,1}E_{b2}=A_1X_{1,2}(E_{b1}-E_{b2})=\frac{E_{b1}-E_{b2}}{\dfrac{1}{A_1X_{1,2}}}
    $$

    $\dfrac{1}{A_1X_{1,2}}$ 称 **空间辐射热阻**（取决于几何，$A$ 取决于工艺条件，要改变它需调整辐射角系数）。符号约定：辐射 **离开为正、进入为负**，$\Phi_{1,2}=-\Phi_{2,1}$。

#### 漫灰表面：有效辐射与表面热阻

!!! definition "有效辐射 $J$ 与投入辐射 $G$"
    - **有效辐射 $J$**：单位时间内离开单位面积表面的总辐射能，W/m²；
    - **投入辐射 $G$**：单位时间内投射到单位面积上的总辐射能。

    有效辐射不仅包括表面的自身辐射 $E$，还包括投入辐射 $G$ 中被表面反射的部分 $\rho G$：

    $$
    J=E+\rho G=\varepsilon E_b+(1-\varepsilon)G
    $$

    （漫灰不透明表面：$\tau=0$，$\alpha+\rho=1$，$\alpha=\varepsilon$。）

表面的净辐射传热（以向外界的净放热量为 **正值**）：

$$
q=J-G=\varepsilon E_b-\alpha G=\varepsilon(E_b-G)
\quad\Longrightarrow\quad
\Phi=\frac{E_b-J}{\dfrac{1-\varepsilon}{\varepsilon A}}
$$

!!! key-point "表面辐射热阻"
    $$
    \frac{1-\varepsilon}{\varepsilon A}
    $$

    称为 **表面辐射热阻**。**黑体（$\varepsilon=1$）的表面热阻为零，$J=E_b$**；**重辐射面（绝热表面）**的 $J=E_b$，节点电势等于 $E_b$，也相当于不出现表面热阻（回忆卷填空“表面热阻为 0 的两种情形”：**黑体表面、绝热（重辐射）表面**）。

#### 两漫灰表面组成的封闭腔

!!! key-point "两表面封闭腔的辐射换热（必会公式）"
    $T_1>T_2$，表面 1 净损失、表面 2 净获得：

    $$
    \Phi_{1,2}=\frac{E_{b1}-E_{b2}}{\dfrac{1-\varepsilon_1}{\varepsilon_1A_1}+\dfrac{1}{A_1X_{1,2}}+\dfrac{1-\varepsilon_2}{\varepsilon_2A_2}}
    $$

    网络图：$E_{b1}$ —（表面热阻 1）— $J_1$ —（空间热阻）— $J_2$ —（表面热阻 2）— $E_{b2}$。

三个常用特例：

**① 表面 1 为平面或凸表面**（$X_{1,2}=1$，$X_{1,1}=0$）：

$$
\Phi_{1,2}=\frac{A_1(E_{b1}-E_{b2})}{\left(\dfrac1{\varepsilon_1}-1\right)+\dfrac{1}{X_{1,2}}+\dfrac{A_1}{A_2}\left(\dfrac1{\varepsilon_2}-1\right)}=\varepsilon_sA_1(E_{b1}-E_{b2}),\qquad
\varepsilon_s=\frac{1}{\dfrac1{\varepsilon_1}+\dfrac{A_1}{A_2}\left(\dfrac1{\varepsilon_2}-1\right)}
$$

$\varepsilon_s$ 称 **系统黑度**。

**② 两无限大平行平板**（$A_1/A_2\to1$）：

$$
\varepsilon_s=\frac{1}{\dfrac1{\varepsilon_1}+\dfrac1{\varepsilon_2}-1},\qquad \Phi_{1,2}=\varepsilon_sA(E_{b1}-E_{b2})
$$

**③ 大空间中的小物体**（$A_2\gg A_1$，$A_1/A_2\to0$）：

$$
\varepsilon_s=\varepsilon_1,\qquad \Phi_{1,2}=\varepsilon_1A_1(E_{b1}-E_{b2})
$$

（与外壳的 $\varepsilon_2$ 无关。）

!!! warning "易错点"
    - $E_b=\sigma T^4$，$T$ 用 K；$\Phi$ 的单位是 W（含面积 $A$），$q$ 的单位是 W/m²；
    - 空间热阻里是 $A_1X_{1,2}$，不要写成 $A_2$；用相对性换算时要小心；
    - 平行板公式只对 $A_1\approx A_2$（或 $X_{1,2}=1$ 的无限大平板）成立。

### 多表面系统：网络法 { #radiation-network }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会画网络</span></div>

动画从表面热阻和空间热阻讲起，画出两表面、三表面的网络，重点看**节点方程**、**遮热板**和**重辐射面为什么是浮动节点**。英文配音，配中英字幕，约 4 分 20 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/radiation-network-video-poster.jpg?v=20261210b" style="width:100%;border-radius:8px">
  <source src="videos/radiation-network.mp4?v=20261210b" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/radiation-network.mp4">下载后观看</a>。
</video>

!!! key-point "网络法的步骤"
    多个漫灰表面封闭空腔，任意一个表面 $i$ 净损失的辐射热流量等于该表面与所有表面交换的辐射热流量的代数和：

    1. 画出等效的网络图（每个表面一个“表面热阻 + $J_i$ 节点”，节点之间连空间热阻 $\dfrac{1}{A_iX_{i,j}}$）；
    2. 列出节点的电流方程（基尔霍夫电流定律：流入 $J_i$ 节点的代数和为零）；
    3. 求解代数方程得出节点电势 $J_i$；
    4. 按公式 $\Phi_i=\dfrac{E_{bi}-J_i}{\dfrac{1-\varepsilon_i}{A_i\varepsilon_i}}$ 确定每个表面的净辐射传热量。

!!! warning "压轴题的写法"
    每年必考，拿满分的人不多，丢分多半是因为写乱了。

    1. **画网络图**，第一个得分点。大空间、环境当作黑体的虚拟表面。
    2. **算角系数**。简单题直接给，不给就用相对性、完整性、可加性求。这一步错了后面全错。
    3. **列各表面的净辐射式和节点方程**。图加方程就有一半以上的分。
    4. **解出 $J_i$，逐个回答**。看清下标，$\Phi_{1,3}$ 和 $\Phi_{3,1}$ 差一个负号。很多问的量解方程时已经算过。
    5. **检查**：各表面净辐射之和为零。

三表面封闭系统中有两个特例可大大简化计算：

- **一个表面为黑体**：表面热阻为 0，该节点 $J=E_b$；
- **一个表面绝热（重辐射面）**：净辐射传热量 $\Phi=0$，$J_3=E_{b3}$，**表面温度未知、由其他表面决定**。

!!! tip "题 9-6、9-7（西交）重辐射表面；遮热罩材料"
    - **9-6** 重辐射表面是辐射换热系统中表面温度 **未定而净辐射换热量为零** 的表面。不能认为它就是反射率 $\rho=1$ 的表面：$\rho=1$ 意味着外界投入的总能量全部被反射，但表面 **还有自身发射**，净辐射传热量未必为零，不满足重辐射表面的定义。
    - **9-7**（题号被批注遮住，按顺序推定；西交 2003）为增强遮热罩的隔热效果，对遮热罩材料：反射率应 **高**（$\rho\uparrow\Rightarrow\alpha\downarrow$，由基尔霍夫 $\varepsilon\downarrow$，表面热阻 $\dfrac{1-\varepsilon}{\varepsilon A}$ 增加，总传热系数减小）；导热系数应 **低**（导热热阻 $\dfrac{\delta}{A\lambda}$ 增大）。

??? example "题 9-10｜四个灰体表面间的辐射网络图（上交 2002）"
    四个节点 $J_1\sim J_4$，每个节点经 $\dfrac{1-\varepsilon_i}{\varepsilon_iA_i}$ 连到 $E_{bi}$，任意两节点间连 $\dfrac{1}{A_iX_{i,j}}$（共 6 条空间热阻，四边形加两条对角线）。节点方程：

    $$
    \frac{E_{bi}-J_i}{\dfrac{1-\varepsilon_i}{\varepsilon_iA_i}}+\sum_{j\ne i}\frac{J_j-J_i}{\dfrac{1}{A_iX_{i,j}}}=0,\qquad i=1,2,3,4
    $$

### 例题：两表面、三表面、重辐射面 { #radiation-examples }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

??? example "题 9-1｜两平行同轴圆盘置于大房间内，一盘绝热（华中科大 2006）"
    两个直径 0.4 m 的平行同轴圆盘相距 0.1 m，两盘置于墙壁温度 $T_3=300$ K 的大房间内。一个圆盘表面温度 $T_1=500$ K、发射率 $\varepsilon_1=0.6$，另一圆盘绝热，背面均不参与换热。求绝热盘表面的温度（要画网络图）。已知两同轴圆盘间角系数 $X_{1,2}=0.62$。

    **解**：大房间为表面 3，视为黑体；表面 1 为 500 K、$\varepsilon_1=0.6$ 的圆盘；表面 2 为绝热圆盘（重辐射面，$J_2=E_{b2}$）。$A=\dfrac{\pi}{4}\times0.4^2=0.1257$ m²；

    $$
    X_{1,3}=1-X_{1,2}=0.38,\quad X_{2,1}=X_{1,2}=0.62,\quad X_{2,3}=0.38
    $$

    网络：$E_{b1}$ —$R_1=\dfrac{1-\varepsilon_1}{\varepsilon_1A_1}$— $J_1$，$J_1$ 到 $J_3=E_{b3}$ 有两条路：直达 $\dfrac{1}{A_1X_{1,3}}$；经 $J_2$：$\dfrac{1}{A_1X_{1,2}}$ 串 $\dfrac{1}{A_2X_{2,3}}$。

    $$
    \Phi_{1,3}=\frac{E_{b1}-E_{b3}}{R_1+\dfrac{R_{1,3}(R_{1,2}+R_{2,3})}{R_{1,3}+R_{1,2}+R_{2,3}}}=169.1\ \text{W}
    $$

    再由 $J_2=E_{b2}$ 在重辐射面上无净换热求出 $E_{b2}=E_{b3}+\dfrac{R_{2,3}}{R_{1,2}+R_{2,3}}(J_1-E_{b3})$，最后

    $$
    T_2=\left(\frac{E_{b2}}{\sigma}\right)^{1/4}\approx423\ \text{K}\quad(\text{补算})
    $$

??? example "题 9-3｜正方形炉子，炉子顶部开口，求保持炉底温度所需的电功率（华中科大 2005）"
    内腔 0.2 m×0.2 m×0.2 m 的正方形炉子，置于室温 27℃ 的大房间内。炉底电加热，底面温度为 427℃，$\varepsilon=0.8$。炉子顶部开口，内腔四周及炉底以上均敷设绝热材料。已知炉子底部对炉子顶部环境的角系数为 0.2，试确定不计对流换热时，为保持炉子恒定的地面温度所需供给的电功率（画网络图）。

    **解**：1 为炉底，2 为内腔四周（绝热，重辐射面），3 为环境（顶部开口，黑体）。

    $$
    X_{1,3}=0.2,\quad X_{1,2}=0.8,\quad X_{2,3}=0.2\ \text{（由 }A_2X_{2,3}=A_3X_{3,2}\text{ 得，}A_2=4\times0.04=0.16\ \text{m}^2\text{）}
    $$

    $R_1=\dfrac{1-\varepsilon_1}{\varepsilon_1A_1}=6.25$，$E_{b1}=\sigma T_1^4=13614$ W/m²，$E_{b3}=459.3$ W/m²；两条通路并联：$\dfrac{1}{A_1X_{1,3}}=125$ 与 $\dfrac{1}{A_1X_{1,2}}+\dfrac{1}{A_2X_{2,3}}=31.25+31.25=62.5$，并联为 $R^*=41.67$：

    $$
    \Phi=\frac{E_{b1}-E_{b3}}{R_1+R^*}=\frac{13614-459.3}{6.25+41.67}=274.5\ \text{W}
    $$

    保持炉底温度的电功率就是 $\Phi\approx274.5$ W。

??? example "题 9-5｜箱内抽真空，圆柱的四分之一（华中科大 2004，题号推定）"
    一个箱体，形状为圆柱的四分之一，箱内抽成真空。圆柱内表面半径 0.5 m，箱体长 10 m；平表面 $A_1$ 的温度为 50℃，黑度 0.8；圆柱内表面 $A_2$ 温度为 30℃，黑度 0.6；另一平表面 $A_3$ 为绝热表面。假定两端的辐射传热可忽略不计。试画出箱体内辐射系统网络图，并计算表面 $A_1$ 与 $A_2$ 之间的辐射传热量及表面 $A_3$ 的温度。

    **解**（笔记给出角系数与网络，数值我补算）：用断面长度：$l_1=l_3=0.5$ m，弧 $l_2=\dfrac{\pi}{2}\times0.5=0.785$ m；$A_2$ 对 $A_1$ 与它的弦 $A_{2'}$（长 $0.707$ m）等价，所以

    $$
    X_{1,2}=X_{1,2'}=\frac{l_1+l_{2'}-l_3}{2l_1}=\frac{0.5+0.707-0.5}{2\times0.5}=0.707,\quad X_{1,3}=0.293,\quad X_{3,2}=0.707
    $$

    网络与例 9-1 同型（$J_3$ 悬浮，$\Phi_3=0$）。$A_1=A_3=5$ m²，$A_2=7.854$ m²，$R_1=\dfrac{0.2}{0.8\times5}=0.05$，$R_2=\dfrac{0.4}{0.6\times7.854}=0.0849$，$R_{1,2}=\dfrac{1}{A_1X_{1,2}}=0.283$，$R_{1,3}=0.683$，$R_{3,2}=0.283$。补算：$\Phi_{1,2}\approx394$ W，$t_3\approx38.9$℃（介于 30℃ 与 50℃ 之间，合理）。

??? example "题 9-11｜两个互相垂直的正方形表面位于绝热房间内（上交 2001）"
    温度 $T_1=1000$ K，$T_2=500$ K，两个互相垂直的正方形表面（边长 1 m），黑度 $\varepsilon_1=0.6$，$\varepsilon_2=0.8$，位于一绝热的房间内，求 $X_{1,2}$ 及两表面间的净换热量。已知 $X_{1,A}=0.2$，$X_{1,A+2}=0.23$（A 为辅助面）。

    **解**：由可加性 $X_{1,2}=X_{1,A+2}-X_{1,A}=0.23-0.2=0.03$，$X_{2,1}=X_{1,2}=0.03$（面积相等），$X_{1,3}=X_{2,3}=1-0.03=0.97$（3 为绝热房间，重辐射面）。网络：$R_1+\left[R_{1,2}\parallel(R_{1,3}+R_{3,2})\right]+R_2$，$\Phi=\dfrac{E_{b1}-E_{b2}}{R}$。**补算**：$R=2.858$（单位 m⁻²），$\Phi\approx1.86\times10^4$ W。

??? example "题 9-12｜无限长矩形空腔，上下表面温度不同，两侧面绝热（上交 2000）"
    有一封闭矩形空腔，宽 4 m，高 3 m，假定它在垂直纸面方向上是无限长的。已知上表面 1 的温度 $t_1=25$℃，下表面 2 的温度 $t_2=13$℃，其余两个侧面（用 3 表示）均为绝热。所有表面黑度 $\varepsilon=0.8$。借用辐射网络图，计算上、下表面的净辐射换热量 $q_1$ 和 $q_2$（W/m²），以及侧面 3 的温度 $t_3$。

    **解**：取 **单位长度**（设 $A_1=A_2$，对无限长取单位长）。用交叉线/代数法：

    $$
    X_{1,2}=\frac{5+5-3-3}{2\times4}=0.5,\quad X_{1,3}=1-0.5=0.5,\quad X_{2,3}=0.5
    $$

    （$5$ 为对角线长，$3$ 为侧面高。）网络总热阻 $R=\dfrac{1-\varepsilon_1}{\varepsilon_1A_1}+\dfrac{1}{A_1X_{1,2}+\left(\dfrac{1}{A_1X_{1,3}}+\dfrac{1}{A_2X_{2,3}}\right)^{-1}}+\dfrac{1-\varepsilon_2}{\varepsilon_2A_2}$，$\Phi_{1,2}=q_1=\dfrac{\sigma(T_1^4-T_2^4)}{R}$，$q_2=-q_1$。**补算**：$q_1\approx37.0$ W/m²，$q_2\approx-37.0$ W/m²；绝热面 3 的温度由 $J_3=E_{b3}$ 且对称，位于两者之间（约 $(T_1^4+T_2^4)/2$ 的四次方根，≈292 K，即 19℃ 左右，补算）。

??? example "题 9-13｜半球表面 3 处于辐射平衡，半圆盘一半灰体、一半黑体（东南 2002）"
    一半球表面 3，其黑度 $\varepsilon_3=0.475$，并且处于辐射平衡中。被半球所覆盖的圆盘的一半为灰体表面，记为表面 1，其黑度 $\varepsilon_1=0.35$，温度 $T_1=555$ K，而圆盘的另一半表面即表面 2 为 $T_2=333$ K 的黑体。半球直径为 0.3 m。求：(1) 画出辐射网络图；(2) 计算表面 1 和 2 之间的辐射换热量。

    **解**：3 为重辐射面（$\varepsilon_3$ 不起作用）。$A_1=A_2=\dfrac{\pi r^2}{2}=0.0353$ m²，$A_3=2\pi r^2=0.1414$ m²；$X_{1,3}=X_{2,3}=1$（平面对包围它的曲面）；$X_{3,1}=X_{3,2}=\dfrac{A_1}{A_3}=0.25$（相对性，与题 9-23 同理）；$X_{1,2}=0$（两半圆盘共面）。

    网络串联：$E_{b1}$ —$\dfrac{1-\varepsilon_1}{\varepsilon_1A_1}$— $J_1$ —$\dfrac{1}{A_1X_{1,3}}$— $J_3$ —$\dfrac{1}{A_2X_{2,3}}$— $J_2=E_{b2}$（黑体无表面热阻）：

    $$
    \Phi_{1,2}=\frac{\sigma(T_1^4-T_2^4)}{R},\qquad R=\frac{1-\varepsilon_1}{\varepsilon_1A_1}+\frac{1}{A_1}+\frac{1}{A_2}
    $$

    **补算**：$\Phi_{1,2}\approx42.9$ W。

### 遮热板与辐射的强化、削弱 { #radiation-shield }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会计算</span></div>

!!! key-point "强化与削弱辐射传热的途径"
    - **强化**：① 增加发射率；② 增加角系数；
    - **削弱**：① 降低发射率；② 降低角系数；③ **加入遮热板**。

    思路：**控制表面热阻** $\dfrac{1-\varepsilon}{\varepsilon A}$（面积 $A$、发射率 $\varepsilon$），首先减小 **串联环节的最大热阻项**；**控制空间热阻** $\dfrac{1}{A_iX_{i,j}}$ 需要调整辐射角系数——例如要增加发热表面的散热量，就增加该表面与温度较低表面间的角系数（电子机箱里，对温度特别敏感的元件放在冷风入口处：对流温差最大，且对冷表面的角系数大）。

!!! definition "遮热板"
    插入两个辐射换热表面之间以削弱辐射传热的薄板，**插入遮热板相当于降低了表面发射率**，它能使两种辐射热阻（表面热阻、空间热阻）同时得到大幅度增加。

    **两无限大平行板中间加一块遮热板**（设均为灰体、三面发射率相同 $\varepsilon$）：

    $$
    q_{1,3}=\frac{E_{b1}-E_{b3}}{\dfrac2\varepsilon-1},\qquad q_{3,2}=\frac{E_{b3}-E_{b2}}{\dfrac2\varepsilon-1},\qquad
    q_{1,2}=\frac12\varepsilon_s(E_{b1}-E_{b2})
    $$

    即传热量减小一半（插入 $n$ 块相同遮热板，传热量变为原来的 $\dfrac{1}{n+1}$）；采用发射率 $\varepsilon$ 低的材料作遮热板效果更好。

??? example "题 9-29｜插入两面黑度不等的遮热板，反求遮热板黑度（高频题型）（浙大 2000）"
    在两板平行放置的相距很近的大平板 1 与 2 中插入一块很薄且两个表面黑度不等的第三块平板。已知 $t_1=300$℃，$t_2=100$℃，$\varepsilon_1=0.5$，$\varepsilon_2=0.8$。当板 3 的 A 面朝向表面 1 时，板 3 稳态温度为 170℃；当 B 面朝向表面 1 时，稳态时板 3 的温度为 260℃。试确定表面 A、B 各自的黑度（精确到 2 位有效数字）。

    **解**：每一对相对的灰面按无限大平行板 $\dfrac{1}{\varepsilon_a}+\dfrac{1}{\varepsilon_b}-1$ 计算，稳态时通过板 3 的热流量两侧相等（热流量串联）。

    A 面朝向表面 1：

    $$
    q=\frac{E_{b1}-E_{bA}}{\dfrac{1}{\varepsilon_1}+\dfrac{1}{\varepsilon_A}-1}=\frac{E_{bB}-E_{b2}}{\dfrac{1}{\varepsilon_B}+\dfrac{1}{\varepsilon_2}-1}\qquad(\text{①，}E_{bA}=E_{bB}=\sigma T_3^4,\ T_3=443\ \text{K})
    $$

    B 面朝向表面 1：

    $$
    q'=\frac{E_{b1}-E'_{bB}}{\dfrac{1}{\varepsilon_1}+\dfrac{1}{\varepsilon_B}-1}=\frac{E'_{bA}-E_{b2}}{\dfrac{1}{\varepsilon_A}+\dfrac{1}{\varepsilon_2}-1}\qquad(\text{②，}T_3'=533\ \text{K})
    $$

    联立①②解出 $\varepsilon_A,\varepsilon_B$（笔记只列到方程）。**补算**（数值求解）：$\varepsilon_A\approx0.18$，$\varepsilon_B\approx0.64$。

    思路总结：这类反求题 **列两个稳态方程（每个状态一个）、两个未知量**（2024–2025 卷：三块平板，由板 3 的稳态温度 177.4℃/255.5℃ 反求发射率，是同一题型）。

!!! example "保温杯为什么保温（往年真题简答）"
    保温杯是双层不锈钢中间抽真空，热量的三条路都被堵住了：

    1. **导热和对流**：夹层抽成真空，没有介质，两层壁之间的导热和对流几乎为零。
    2. **辐射**：夹层两侧壁面抛光或镀银，发射率很小，**表面辐射热阻**很大，相当于在内外壁之间加了遮热板。
    3. **杯口**：杯口是唯一的实体连接，做得细长，杯盖用导热系数小的塑料并加密封圈，减少导热和对流散热。

    所以热量只能通过杯口少量导热和夹层中微弱的辐射散失，保温时间很长。

!!! example "遮热板平移或翻面，隔热效果变不变（2023–2024 期末）"
    两块无限大平行平板之间插入一块遮热板，单位面积的总热阻（$X=1$）是

    $$
    r=\frac{1-\varepsilon_1}{\varepsilon_1}+1+\frac{1-\varepsilon_A}{\varepsilon_A}+\frac{1-\varepsilon_B}{\varepsilon_B}+1+\frac{1-\varepsilon_2}{\varepsilon_2}
    $$

    1. **平移遮热板**：无限大平板之间角系数始终为 1，上式各项都不变，**隔热效果不变**。
    2. **两面发射率不同时翻面**：只是 $\varepsilon_A$、$\varepsilon_B$ 两项交换位置，总和不变，**热流量不变，隔热效果不变**。但两侧热阻的分配变了，所以**遮热板本身的稳态温度会变**。2024–2025 卷的计算题正是利用这一点，由翻面前后的两个温度反求 $\varepsilon_A$、$\varepsilon_B$。

### 辐射与对流复合的实际问题 { #combined-radiation }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会计算</span></div>

??? example "题 9-14｜室内煤气管道的散热损失（东南 2002）"
    室内横放的一根煤气管道，直径 $d=150$ mm，表面黑度和温度分别为 $\varepsilon=0.8$、$t_w=60$℃，周围环境和空气的温度 $t_f=20$℃，空气处于自由运动状态。试计算每米管长的散热损失。准则关联式 $Nu=0.48(GrPr)^{0.25}$。

    **解**：总损失 = 辐射 + 自然对流。管道在大房间内（小物体、大空间），辐射：

    $$
    \Phi_1=\varepsilon\,\pi d\times1\times\sigma\left(T_w^4-T_f^4\right)\quad(\text{大空间中小物体，}\varepsilon_s=\varepsilon)
    $$

    对流：定性温度 $t_m=\dfrac{60+20}{2}=40$℃，$\alpha_v=\dfrac{1}{T_m}=\dfrac{1}{313}$，$Gr=\dfrac{g\alpha_v\Delta t\,d^3}{\nu^2}$（特征长度取外径，横圆柱），$h=\dfrac{\lambda}{d}Nu$，$\Phi_2=\pi d\,h\,(t_w-t_f)$。**补算**（40℃ 空气物性取第六章例 6-2 里的数据 $\nu=16.96\times10^{-6}$ m²/s，$\lambda=0.0276$ W/(m·℃)，$Pr=0.699$）：$Gr\approx1.47\times10^7$，$Nu\approx27.2$，$h\approx5.0$ W/(m²·℃)；$\Phi_1\approx105$ W/m，$\Phi_2\approx94$ W/m，总损失约 **200 W/m**。

??? example "题 9-15｜裸露热电偶测烟道内烟气温度（东南 2000）"
    用一裸露的热电偶测烟道内的烟气温度，其指示值为 280℃。已知烟道壁面温度为 250℃，热电偶的表面黑度 0.9，与烟气的对流换热系数为 $100$ W/(m²·K)，求烟气的实际温度。若烟气的实际温度为 317℃，热电偶的指示值为多少？

    **解**：稳态时热电偶得到的对流热量等于它向壁面的辐射散热（热电偶是大空间中的小物体）：

    $$
    A\,\varepsilon\,\sigma\left(T_{tc}^4-T_w^4\right)=hA\,(t_f-t_{tc})\ \Longrightarrow\ t_f=289.5\ ℃
    $$

    **补算**第二问：$t_f=317$℃ 时解同一方程，热电偶指示值 $t_{tc}\approx300$℃（误差 17℃）。

??? example "题 9-24｜为什么测量高温气体温度一般需要套管抽气热电偶（浙大 2006）"
    裸露热电偶：稳态后单位面积辐射传热量等于气流对它的对流传热量，$\varepsilon_1(E_{b1}-E_{bw})=h(t_f-t_1)$，所以

    $$
    t_f=t_1+\frac{\varepsilon_1C_0}{h}\left[\left(\frac{T_1}{100}\right)^4-\left(\frac{T_w}{100}\right)^4\right]
    $$

    热电偶显示的温度与实际气流温度间存在的误差是由 **辐射引起的**（$t_1>t_w\Rightarrow t_f>t_1$，测量偏低）。取 $t_1=792$℃、$t_w=600$℃、$h=58.2$ W/(m²·K)、$\varepsilon_1=0.3$ 代入得 $t_f=998.2$℃，**绝对误差 206.2℃，相对误差约 20%**。

    **抽气遮热罩热电偶**：热电偶与遮热罩内壁（温度 $t_s$）有辐射传热，遮热罩内外表面同时与高温气流对流，稳态时

    $$
    q_{r,tc}=q_{cv,tc},\qquad q_{r,rs}=2q_{cv,rs}\ \text{（遮热罩内、外两个面）}
    $$

    抽气使对流表面传热系数增加到 118 W/(m²·K) 时，$t_1=951.2$℃，测温相对误差降到 4.88%，所以测量高温气体温度一般需要套管抽气热电偶。

??? example "题 9-28｜温度计套管测气体温度：如何提高测温精度（浙大 2001）"
    套管测温的传热过程：套管与气体容器壁之间的辐射传热、温度计与流体之间的对流传热、温度计与套管之间的热传导。辐射和导热是主要的测温误差来源，所以措施：(1) 选择 **导热系数较小的绝热材料** 作气体容器材料，以提高气体容器壁温，从而减少辐射传热量；(2) **减小套管表面黑度** $\varepsilon$，减少辐射传热；(3) 选择导热系数较小的套管材料、**减小套管壁厚**，减少套管与温度计之间的导热；(4) 减少温度计探头与套管之间的 **接触热阻**。（还有一条：加强温度计与流体的对流换热，增大 $h$，同第五章题 5-8。）

??? example "题 9-25、9-26｜长套管内外管辐射与遮热（浙大 2006；2005）"
    **9-25**：一根长套管，外管 1 内径 400 mm，发射率 0.8，温度 227℃；内管 2 外径 200 mm，发射率 0.5，温度 427℃。画出网络图并算单位管长内管表面的净辐射热损失；为减少内外管间的辐射传热量，在内外管间同心套上外径 300 mm、厚 1 mm 的钢管，内外面发射率 0.7，忽略钢管导热热阻，求此时单位管长内管表面的净辐射热损失。

    **解**：内管 2 被外管 1 完全包围（$X_{2,1}=1$）：

    $$
    \Phi_{2,1}=\frac{\sigma\left(T_2^4-T_1^4\right)}{\dfrac{1-\varepsilon_2}{\varepsilon_2A_2}+\dfrac{1}{A_2X_{2,1}}+\dfrac{1-\varepsilon_1}{\varepsilon_1A_1}}
    $$

    补算（每米管长）：加遮热管前 $\Phi\approx2980$ W/m；加遮热管后，网络变成两个封闭腔串联（内管 2 与钢管内面、钢管外面与外管 1），多出钢管两个表面的表面热阻 $2\times\dfrac{1-\varepsilon_3}{\varepsilon_3A_3}$ 和一个空间热阻，$\Phi_{2,3}=\Phi_{4,1}\approx1883$ W/m（笔记中的结果）。

    **9-26**：同样的长套管（外管 1 内径 400 mm，$\varepsilon=0.8$，290℃；内管 2 外径 200 mm，$\varepsilon=0.5$，450℃）。外管外部空气和环境温度皆为 100℃，为自然对流和辐射传热，求外管外部表面和空气间的 **复合传热系数** $h$。**解**：稳态时内管到外管的净辐射量等于外管外表面对外的散热量，$\Phi=hA_1(t_1-t_f)=\dfrac{\sigma\left(T_2^4-T_1^4\right)}{R}$，**$h\approx12.1$ W/(m²·K)**（笔记写 12.13）。

??? example "题 9-27｜低温介质管道外套同心套管，抽真空（浙大 2004）"
    一种低温介质流过一根直径 $d_2=20$ mm 的长管道，其外表面可视为漫灰表面，且黑度为 $\varepsilon_2=0.02$，$T_2=77$ K；其外有一直径为 $d_1=50$ mm 的同心套管，内表面也为漫灰表面，黑度为 $\varepsilon_1=0.05$，温度 $T_1=300$ K，两管间抽真空。试问：(1) 这种情形下单位管长从环境传给低温介质的热量是多少？(2) 若在内外管之间再插一根直径为 $d_3=35$ mm 的薄壁管，两面黑度相同均为 $\varepsilon_3=0.02$，则单位管长从环境传给低温介质的热量是多少？(3) 画出上述两种情况的网络图；(4) 若要使加入薄壁管后，从外界传入的热量为未加前的 $\dfrac{1}{10}$，则薄壁管两面的黑度应该为多少？

    **解**（笔记列出了式子，数值补算）：(1) $\Phi_{1,2}=\dfrac{\sigma\left(T_1^4-T_2^4\right)}{\dfrac{1-\varepsilon_1}{\varepsilon_1A_1}+\dfrac{1}{A_1X_{1,2}}+\dfrac{1-\varepsilon_2}{\varepsilon_2A_2}}$（单位管长，$A=\pi d$），约 **0.50 W/m**；(2) 插入薄壁管后增加两个表面热阻和一个空间热阻，约 **0.25 W/m**（约减半）；(4) 令 $\Phi'_{1,3}=\dfrac{1}{10}\Phi_{1,3}$ 解出 $\varepsilon'$，约 0.0022（要求遮热管表面非常光亮，实际上很难做到，说明遮热管数量比一块更实际）。

---

## 第十章 · 传热过程分析与换热器的热计算 { #ch10 }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会算管长、面积</span></div>

!!! info "章节概览"
    热量从一种流体穿过壁面传给另一种流体，叫 **传热过程**，导热、对流、辐射在这里串起来。完成这件事的设备叫 **换热器**。

    **每份卷子都有一道逆流换热器大题**（回忆卷 14 分、2024–2025 卷 12 分），求的是传热面积或管长；填空考效能、顺流与逆流、肋片效率与效能；简答考临界热绝缘直径、逆流温度曲线的形状、保温层与肋片的比较。前人整理的不考范围：10.2.2 间壁式换热器的主要形式（只看套管式、管壳式中的垂直折流板换热器，以及平面板式换热器最后几句）；10.3.2 其他复杂布置时的平均温差（知道修正系数 $\psi$ 即可）；10.4.3 ε-NTU 法中的效能公式、图线和计算步骤（只留 NTU 定义）；10.5 换热器的选型；10.6.2 强化对流传热技术的分类、10.6.3 隔热保温技术、10.6.4 热阻分离法。

??? note "资料来源"
    对流、辐射笔记里没有这一章，本章依据 Typst 复习总结第 42–48 页和往年真题整理。例题用的是三份真题里的换热器计算题；回忆里没记下的数值不补，只写到能确定的那一步；另配了一道数值自定的完整练习，标明“练习”。

### 传热过程与传热系数 { #ht-overall }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会写总热阻</span></div>

**传热过程** = 热流体对壁面的对流 + 壁内导热 + 壁面对冷流体的对流，三段串联。用一个 **传热系数 $k$** 把它们合起来：

$$
\Phi=kA\,\Delta t,\qquad \frac{1}{kA}=\sum R=\frac{1}{h_1A_1}+R_{\text{壁}}+\frac{1}{h_2A_2}
$$

传热系数 $k$ 和第五章的表面传热系数 $h$ 不是一回事：$h$ 只描述一侧流体与壁面的对流，$k$ 描述 **从一种流体到另一种流体的全过程**，所以 $k$ 一定小于两侧 $h$ 中较小的那个。

!!! key-point "三种壁面的传热系数"
    **平壁**（多层，面积处处相等）：

    $$
    k=\frac{1}{\dfrac1{h_1}+\sum\limits_i\dfrac{\delta_i}{\lambda_i}+\dfrac1{h_2}}
    $$

    **圆筒壁**（面积随半径变，必须说明 **以哪一侧面积为基准**）。以外表面为基准：

    $$
    k_o=\frac{1}{\dfrac{1}{h_i}\dfrac{d_o}{d_i}+\dfrac{d_o}{2\lambda}\ln\dfrac{d_o}{d_i}+\dfrac{1}{h_o}},\qquad \Phi=k_o\,\pi d_ol\,\Delta t
    $$

    **肋壁**（肋侧面积 $A_o$ 含肋片，光侧面积 $A_i$）。以光侧面积为基准：

    $$
    k_i=\frac{1}{\dfrac1{h_i}+\dfrac{\delta}{\lambda}+\dfrac{1}{h_o\eta_o\beta}},\qquad
    \beta=\frac{A_o}{A_i}\ (\text{肋化系数}),\qquad
    \eta_o=\frac{A_1+\eta_fA_2}{A_o}\ (\text{肋面总效率})
    $$

    $A_1$ 为肋间光壁面积，$A_2$ 为肋片面积，$\eta_f$ 为第二章的肋效率。

!!! warning "易错：圆管的 $k$ 一定要配对应的面积"
    以外表面为基准算出的 $k_o$，就只能乘外表面积 $\pi d_ol$；以内表面为基准的 $k_i$ 乘 $\pi d_il$。两者数值不同，但 $k_oA_o=k_iA_i$。薄壁管（$d_o/d_i<2$）可近似按平壁算。

**污垢热阻**：换热器运行一段时间后表面结垢，相当于再串联一层热阻 $r_f$（单位 m²·K/W），以外表面为基准：

$$
k_o=\frac{1}{\dfrac{1}{h_i}\dfrac{A_o}{A_i}+r_i\dfrac{A_o}{A_i}+r_w\dfrac{A_o}{A_i}+\dfrac{r_o}{\eta_o}+\dfrac{1}{h_o\eta_o}}
$$

!!! example "空气–水换热器结垢，污垢热阻对哪一侧影响大（2023–2024 期末）"
    原题大意：空气与冷水换热的换热器长期未清洗，产生污垢热阻；两侧流速条件不变，问污垢热阻的影响对空气侧大还是水侧大。

    **参考思路**：

    1. 串联热阻 $\dfrac1k=\dfrac1{h_{\text{空气}}}+r_f+\dfrac{\delta}{\lambda}+\dfrac1{h_{\text{水}}}$。空气侧 $\dfrac1{h}$ 约 $10^{-2}\ \mathrm{m^2\cdot K/W}$，水侧约 $10^{-4}$，常见的污垢热阻也是 $10^{-4}$ 量级。
    2. 同样大小的 $r_f$，与水侧本身的热阻相当，**对水侧的相对影响大**：水侧原本很“通畅”，结垢后这一侧的热阻成倍增加。和空气侧热阻比起来，它却小得可以忽略。
    3. 从整个换热器看，总热阻主要在空气侧，所以结垢对总传热系数 $k$ 的影响不算大；但水侧更容易结水垢，实际中还是要定期清洗水侧。

    原题的问法回忆得不完整，作答时先写出串联热阻式，再按上面的量级分析即可。

!!! example "暖气片加大热水流速，能否显著增强散热（考生回忆简答）"
    **不能显著增强。** 暖气片散热是一个传热过程：热水 → 管壁（管内强制对流）→ 金属壁导热 → 室内空气（自然对流，加上对墙壁的辐射）。三段热阻串联：

    $$
    \frac1k=\frac1{h_{\text{水}}}+\frac{\delta}{\lambda}+\frac1{h_{\text{空气}}}
    $$

    水侧强制对流 $h$ 约 $10^3$–$10^4\ \mathrm{W/(m^2\cdot K)}$，空气侧自然对流只有约 $1$–$10\ \mathrm{W/(m^2\cdot K)}$，金属壁的导热热阻更小，**总热阻几乎全在空气侧**。加大水流速只减小了本来就很小的水侧热阻，$k$ 几乎不变。（流速加大后水沿程温降变小、平均水温略有升高，有一点帮助，但很有限。）

    要明显增强散热，应当针对空气侧：加装肋片增大面积、用风扇改成强制对流、把暖气片表面刷成发射率高的颜色。

### 临界热绝缘直径 { #critical-insulation }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导、会判断</span></div>

动画回答“包了保温层为什么散热反而变多”：**导热热阻和对流热阻此消彼长**，对总热阻求导得到 $d_{cr}=2\lambda/h$。英文配音，配中英字幕，约 2 分 40 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/critical-insulation-video-poster.jpg?v=20261210c" style="width:100%;border-radius:8px">
  <source src="videos/critical-insulation.mp4?v=20261210c" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/critical-insulation.mp4">下载后观看</a>。
</video>

管外包保温层，保温层越厚，导热热阻越大，但 **外表面积也越大，外侧对流热阻越小**。两个热阻一增一减，总热阻不一定单调增加。单位管长、保温层外径 $d$ 时：

$$
R_l(d)=\frac{1}{h_i\pi d_i}+\frac{1}{2\pi\lambda_w}\ln\frac{d_o}{d_i}+\frac{1}{2\pi\lambda_{\text{ins}}}\ln\frac{d}{d_o}+\frac{1}{h_o\pi d}
$$

对 $d$ 求导令其为零：

$$
\frac{\mathrm dR_l}{\mathrm dd}=\frac{1}{2\pi\lambda_{\text{ins}}d}-\frac{1}{h_o\pi d^2}=0
\quad\Longrightarrow\quad
\boxed{d_{cr}=\frac{2\lambda_{\text{ins}}}{h_o}}
$$

二阶导数大于零，所以 $d=d_{cr}$ 时总热阻 **最小**、散热量 **最大**。

!!! key-point "判断规则（2024–2025 卷简答、回忆卷简答 ③）"
    - **管外径 $d_o<d_{cr}$**：刚加保温层时散热反而 **增加**，直到保温层外径超过 $d_{cr}$ 后才开始减少。这时包保温层可能 **强化传热**（电线包绝缘层就是利用这一点散热）；
    - **管外径 $d_o\ge d_{cr}$**：一加保温层散热就减少，保温层起 **保温** 作用。
    - 工程上的蒸汽管、热水管，管径一般远大于 $d_{cr}$（例如 $\lambda_{\text{ins}}=0.04$ W/(m·K)、$h_o=10$ W/(m²·K) 时 $d_{cr}=8$ mm），所以保温层总是起保温作用。

!!! tip "简答：从热阻角度比较加保温层与加肋片（回忆卷简答 ③）"
    - **加保温层**：增加一层导热热阻 $\dfrac{1}{2\pi\lambda}\ln\dfrac{d}{d_o}$，同时外表面积变大、外侧对流热阻变小。$d_o\ge d_{cr}$ 时总热阻增加，**削弱传热**；$d_o<d_{cr}$ 时总热阻先减小，**可能强化传热**。
    - **加肋片**：增大换热面积，减小肋侧的对流热阻 $\dfrac{1}{h\eta_oA}$；但肋片本身有导热热阻（肋效率 $\eta_f<1$）。一般用于 $h$ 小的一侧，**强化传热**；若肋片很厚、很长或导热系数很小，使肋效率极低，肋片导热热阻超过它减少的对流热阻，加肋片反而可能 **削弱传热**（判据：第二章的肋片效能 $\varepsilon_f<1$，或 $Bi=h\delta/\lambda$ 过大）。
    - **共同点**：都是同时改变了导热热阻和对流热阻两项，结果取决于哪一项变化更大，所以都 **不一定** 只起一种作用。

### 换热器的类型 { #exchanger-types }

<div class="exam-tags"><span class="exam-tag exam-tag--mid">考试可能性：中</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：认识类型</span></div>

按工作原理分为 **间壁式**（两种流体被壁面隔开，最常用）、**混合式**（两种流体直接接触，如冷却塔）、**回热式**（蓄热体交替接触冷热流体）。本章只讲间壁式。

| 类型 | 结构 | 要点 |
|------|------|------|
| 套管式 | 两根同心管，一种流体走内管，另一种走环隙 | 最简单，可做成纯 **顺流** 或纯 **逆流**；环隙特征长度用当量直径 $d_e=D-d$ |
| 管壳式 | 管束装在壳体里，流体分走 **管程**、**壳程** | 工业最常用；壳程装垂直折流板增加扰动；“1-2 型”指壳程 1 次、管程 2 次 |
| 板式 | 波纹板片叠成，流体在相邻板间流过 | 结构紧凑、传热系数高，但耐压、耐温性能较差 |

### 平均传热温差 { #lmtd }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：会推导、会计算</span></div>

动画从一小段面积 dA 的热平衡推出对数平均温差，重点看**Δt 为什么沿面积指数衰减**，以及顺流和逆流最后为什么是同一个公式；结尾用一道完整算例（热平衡 → 两端温差 → 对数平均温差 → 面积）把考试步骤走一遍。英文配音，配中英字幕，约 4 分 20 秒。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/lmtd-video-poster.jpg?v=20261210b" style="width:100%;border-radius:8px">
  <source src="videos/lmtd.mp4?v=20261210b" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/lmtd.mp4">下载后观看</a>。
</video>

换热器里，冷热流体的温度沿传热面不断变化，局部温差 $\Delta t$ 处处不同，计算 $\Phi=kA\,\Delta t_m$ 时要用合适的平均温差 $\Delta t_m$。下标约定：$'$ 表示进口，$''$ 表示出口；下标 $h$ 热流体，$c$ 冷流体；热容量 $C=q_mc_p$（W/K）。

#### 推导：对数平均温差

!!! definition "推导（以顺流为例）"
    **微元传热面** $\mathrm dA$ 上：

    $$
    \mathrm d\Phi=k\,\Delta t\,\mathrm dA,\qquad
    \mathrm d\Phi=-C_h\,\mathrm dt_h=C_c\,\mathrm dt_c
    $$

    **温差的变化**：$\Delta t=t_h-t_c$，所以

    $$
    \mathrm d(\Delta t)=\mathrm dt_h-\mathrm dt_c=-\left(\frac1{C_h}+\frac1{C_c}\right)\mathrm d\Phi=-\mu\,\mathrm d\Phi,\qquad \mu=\frac1{C_h}+\frac1{C_c}
    $$

    代入 $\mathrm d\Phi=k\Delta t\,\mathrm dA$，分离变量积分：

    $$
    \frac{\mathrm d(\Delta t)}{\Delta t}=-\mu k\,\mathrm dA
    \quad\Longrightarrow\quad
    \Delta t=\Delta t'\,\mathrm e^{-\mu kA_x},\qquad \ln\frac{\Delta t''}{\Delta t'}=-\mu kA
    $$

    **平均温差**：$\Delta t_m=\dfrac1A\displaystyle\int_0^A\Delta t\,\mathrm dA=\dfrac{\Delta t'}{-\mu kA}\left(\mathrm e^{-\mu kA}-1\right)=\dfrac{\Delta t''-\Delta t'}{-\mu kA}$，再把 $-\mu kA=\ln(\Delta t''/\Delta t')$ 代入：

    $$
    \boxed{\Delta t_m=\frac{\Delta t'-\Delta t''}{\ln\dfrac{\Delta t'}{\Delta t''}}=\frac{\Delta t_{\max}-\Delta t_{\min}}{\ln\dfrac{\Delta t_{\max}}{\Delta t_{\min}}}}
    $$

    **逆流** 只有一处不同：两种流体沿 $A$ 的方向相反，$\mathrm d\Phi=-C_h\,\mathrm dt_h=-C_c\,\mathrm dt_c$，于是 $\mu=\dfrac1{C_h}-\dfrac1{C_c}$，最后得到形式完全相同的公式。$\Delta t'$、$\Delta t''$ 分别取换热器 **两端** 的温差。

!!! warning "易错：两端温差怎么取"
    - **顺流**：$\Delta t'=t_h'-t_c'$（进口端），$\Delta t''=t_h''-t_c''$（出口端）；
    - **逆流**：一端是 $t_h'-t_c''$（热进、冷出），另一端是 $t_h''-t_c'$（热出、冷进）；
    - 两端温差之比 $\Delta t_{\max}/\Delta t_{\min}\le2$ 时，可用算术平均 $\dfrac{\Delta t_{\max}+\Delta t_{\min}}{2}$ 近似，误差小于 4%；
    - 一侧发生相变（温度不变）时，顺流、逆流的 $\Delta t_m$ 相同。

#### 顺流与逆流的比较 { #parallel-vs-counter }

!!! key-point "顺流与逆流（填空、简答高频）"
    | | 顺流 | 逆流 |
    |---|------|------|
    | 流向 | 两流体同向 | 两流体反向 |
    | 平均温差 | 较小 | **较大**（进出口温度相同时） |
    | 换热量（同面积、同进口温度） | 较小 | **较大** |
    | 冷流体出口温度 | 一定低于热流体出口温度 | **可以高于** 热流体出口温度 |
    | 壁温 | 进口端温差大，壁温分布不均 | 温差较均匀 |
    | 缺点 | 换热效果差 | 热流体进口与冷流体出口在同一端，**该端壁温最高**，对材料不利 |

    所以一般尽量采用逆流；需要限制壁温或冷流体出口温度时，才考虑顺流。**一侧有相变时，两种布置没有区别。**

!!! tip "简答：逆流换热器的温度曲线是否一定下凹（2024–2025 卷）"
    **不一定。** 由推导，$\dfrac{\mathrm d(\Delta t)}{\mathrm dA}=-\mu k\Delta t$，逆流时 $\mu=\dfrac1{C_h}-\dfrac1{C_c}$，温度曲线的弯曲方向取决于两种流体热容量 $C=q_mc_p$ 的相对大小：

    - $C_h<C_c$（$\mu>0$）：沿热流体流向，温差逐渐减小，两条曲线向一个方向弯；
    - $C_h>C_c$（$\mu<0$）：温差沿热流体流向逐渐增大，弯曲方向相反；
    - $C_h=C_c$（$\mu=0$）：温差处处相等，两条温度线是 **平行直线**，不弯曲。

    答题时画三张 $t$–$A$ 草图最清楚。热容量小的流体温度变化大，曲线更陡。

**复杂布置的修正**：管壳式等交叉流动，先按逆流算 $\Delta t_{m,\text{逆}}$，再乘修正系数 $\varphi$（查图）：$\Delta t_m=\varphi\,\Delta t_{m,\text{逆}}$，$\varphi=\varphi(P,R)$，$P=\dfrac{t_c''-t_c'}{t_h'-t_c'}$，$R=\dfrac{t_h'-t_h''}{t_c''-t_c'}$。$\varphi\le1$，知道它的含义即可，不用背图。

### 效能与传热单元数 { #effectiveness-ntu }

<div class="exam-tags"><span class="exam-tag exam-tag--high">考试可能性：高</span><span class="exam-tag">重要程度：★★☆</span><span class="exam-tag">掌握程度：会定义，会用两个特例</span></div>

!!! definition "换热器效能 $\varepsilon$ 与传热单元数 NTU"
    **效能**：实际传热量与理论上可能的最大传热量之比。最大传热量出现在热容量小的流体温度变化达到两流体进口温差时：

    $$
    \varepsilon=\frac{\Phi}{\Phi_{\max}}=\frac{\Phi}{C_{\min}(t_h'-t_c')}=\frac{(\Delta t)_{\max}}{t_h'-t_c'}
    $$

    $(\Delta t)_{\max}$ 是两种流体中进出口温度变化较大的那个（$C$ 小的那种流体）。

    **传热单元数**与 **热容比**：

    $$
    \text{NTU}=\frac{kA}{C_{\min}},\qquad C_r=\frac{C_{\min}}{C_{\max}}\le1
    $$

    NTU 越大，相对于流体热容量来说传热面积越大，效能越高。

下面这组 $\varepsilon$–NTU 公式属于 10.4.3 的第 2、3 部分，前人整理为不考；填空考过的“效能”指上面的定义。公式了解即可，大题用平均温差法。

!!! key-point exam-skip "常用的 $\varepsilon$–NTU 关系"
    **顺流**：

    $$
    \varepsilon=\frac{1-\exp\left[-\text{NTU}(1+C_r)\right]}{1+C_r}
    $$

    **逆流**：

    $$
    \varepsilon=\frac{1-\exp\left[-\text{NTU}(1-C_r)\right]}{1-C_r\exp\left[-\text{NTU}(1-C_r)\right]}
    $$

    **一侧相变**（$C_{\max}\to\infty$，$C_r=0$）：顺流、逆流都是

    $$
    \varepsilon=1-\mathrm e^{-\text{NTU}}
    $$

    **两侧热容相等**（$C_r=1$）：顺流 $\varepsilon=\dfrac{1-\mathrm e^{-2\text{NTU}}}{2}$（最高只到 0.5）；逆流 $\varepsilon=\dfrac{\text{NTU}}{1+\text{NTU}}$。

#### 两类计算与两种方法

换热器热计算有 8 个量：$C_h$、$C_c$、$k$、$A$、$\Phi$ 和四个进出口温度，热平衡式 $\Phi=C_h(t_h'-t_h'')=C_c(t_c''-t_c')$ 与传热方程 $\Phi=kA\Delta t_m$ 两个方程，所以要已知其中的若干个才能求解。

| | 设计计算 | 校核计算 |
|---|----------|----------|
| 已知 | 两侧热容量和四个温度中的三个 | 面积 $A$、两侧热容量、两个进口温度 |
| 求 | 传热面积 $A$（或管长） | 两个出口温度、传热量 |
| 平均温差法 | 热平衡求第四个温度 → $\Delta t_m$ → 算 $k$ → $A=\Phi/(k\Delta t_m)$ | 要先假设出口温度再迭代，较繁 |
| $\varepsilon$–NTU 法 | 由温度算 $\varepsilon$ → 查/算 NTU → $A$ | 算 NTU → $\varepsilon$ → 直接得出口温度，**不用迭代** |

考试的大题都是 **设计计算**，用平均温差法最直接。

### 换热器计算题 { #exchanger-problems }

<div class="exam-tags"><span class="exam-tag exam-tag--must">考试可能性：必考</span><span class="exam-tag">重要程度：★★★</span><span class="exam-tag">掌握程度：限时做出</span></div>

!!! key-point "逆流换热器求面积/管长：标准六步"
    1. **热平衡**：$\Phi=q_{mh}c_{ph}(t_h'-t_h'')=q_{mc}c_{pc}(t_c''-t_c')$，求出未知的那个温度（或 $\Phi$）；
    2. **对数平均温差**：按逆流取两端温差，$\Delta t_m=\dfrac{\Delta t_{\max}-\Delta t_{\min}}{\ln(\Delta t_{\max}/\Delta t_{\min})}$；
    3. **管内侧 $h_i$**：每根管的流量 $q_{m1}=q_m/n$ → $u=\dfrac{q_{m1}}{\rho\pi d_i^2/4}$ → $Re=\dfrac{ud_i}{\nu}$（判湍流）→ $Nu$（题给关联式，被冷却 $n=0.3$、被加热 $n=0.4$）→ $h_i=Nu\lambda/d_i$；
    4. **传热系数**：以外表面为基准 $\dfrac1{k_o}=\dfrac{d_o}{h_id_i}+\dfrac{d_o}{2\lambda_w}\ln\dfrac{d_o}{d_i}+\dfrac1{h_o}$（薄壁可按平壁）；
    5. **面积**：$A=\dfrac{\Phi}{k\Delta t_m}$；
    6. **管长**：$l=\dfrac{A}{n\pi d_o}$，**要除以管数 $n$**，最后检验 $l/d>60$。

??? example "练习（数值为我设定，按回忆卷计算题 ② 的结构出）：多管逆流换热器求管长"
    管壳式逆流换热器，热水走管内（单管程），冷水走管外。热水 90℃ 冷却到 70℃，冷水 20℃ 加热到 50℃，总传热量 $\Phi=200$ kW。管子 30 根，内径 $d_i=20$ mm，壁厚 2 mm（$d_o=24$ mm），管壁 $\lambda_w=50$ W/(m·K)，冷水侧 $h_o=3000$ W/(m²·K)。管内用 $Nu=0.023Re^{0.8}Pr^{0.3}$，忽略入口段与污垢。热水物性取定性温度 80℃：$\rho=971.8$ kg/m³，$c_p=4.195$ kJ/(kg·K)，$\lambda=0.674$ W/(m·K)，$\nu=0.365\times10^{-6}$ m²/s，$Pr=2.21$（教材附录饱和水物性，用前请对照附录核对）。求管长。

    **① 热平衡**：$q_{mh}=\dfrac{\Phi}{c_p\Delta t_h}=\dfrac{200\times10^3}{4195\times20}=2.384$ kg/s，每根管 $0.0795$ kg/s。

    **② 平均温差**（逆流两端）：$\Delta t_{\max}=70-20=50$℃，$\Delta t_{\min}=90-50=40$℃，

    $$
    \Delta t_m=\frac{50-40}{\ln(50/40)}=44.8\ ℃
    $$

    **③ 管内 $h_i$**：

    $$
    u=\frac{0.0795}{971.8\times\frac\pi4\times0.02^2}=0.260\ \text{m/s},\quad
    Re=\frac{0.260\times0.02}{0.365\times10^{-6}}=1.43\times10^4\ (\text{湍流})
    $$

    $$
    Nu=0.023Re^{0.8}Pr^{0.3}=61.4,\qquad h_i=\frac{61.4\times0.674}{0.02}=2070\ \text{W/(m}^2\cdot\text{K)}
    $$

    **④ 传热系数**（外表面基准）：

    $$
    \frac1{k_o}=\underbrace{\frac{0.024}{2070\times0.020}}_{5.80\times10^{-4}}+\underbrace{\frac{0.024}{2\times50}\ln\frac{24}{20}}_{4.4\times10^{-5}}+\underbrace{\frac{1}{3000}}_{3.33\times10^{-4}}
    \quad\Longrightarrow\quad k_o=1045\ \text{W/(m}^2\cdot\text{K)}
    $$

    **⑤⑥ 面积与管长**：

    $$
    A=\frac{\Phi}{k_o\Delta t_m}=\frac{200\times10^3}{1045\times44.8}=4.27\ \text{m}^2,\qquad
    l=\frac{A}{n\pi d_o}=\frac{4.27}{30\times\pi\times0.024}=1.89\ \text{m}
    $$

    检验：$l/d_i=94>60$，入口段影响可忽略。三项热阻里管内侧最大（约占 60%），要强化传热应先强化管内侧（第六章“抓主要热阻”）。

??? example "真题（年份未标的扫描卷，计算 ②）：同心套管逆流冷却机油"
    逆流同心套管换热器冷却机油：水 0.2 kg/s，油 0.1 kg/s，油从 100℃ 冷却到 60℃，水进口 30℃，$D_i=20$ mm，$D_o=40$ mm，求管长。

    回忆里没有记下题目给的物性和关联式，这里只写到能确定的步骤（物性按常用值 $c_{p,\text{油}}\approx2.13$ kJ/(kg·K)、$c_{p,\text{水}}\approx4.18$ kJ/(kg·K) 估算，考试以题给为准）：

    - **热平衡**：$\Phi=0.1\times2131\times(100-60)\approx8.52$ kW，水出口 $t_c''=30+\dfrac{8524}{0.2\times4178}\approx40.2$℃；
    - **平均温差**：两端 $100-40.2=59.8$℃、$60-30=30$℃，$\Delta t_m=\dfrac{59.8-30}{\ln(59.8/30)}\approx43.2$℃；
    - **两侧 $h$**：水走内管（特征长度 $D_i$），油走环隙（**当量直径 $d_e=D_o-D_i=20$ mm**，油粘度大，多半是层流，用题给的层流关联式）；
    - **管长**：$l=\dfrac{\Phi}{k\,\pi D_i\,\Delta t_m}$（薄壁，按内管面积算）。

??? example "真题（2024–2025 卷，计算 ②）：用冷却水冷却血液"
    逆流换热器冷却血液：血液流量 5 L/min，35℃ 冷却到 25℃；冷却水 0℃ 加热到 15℃；求传热面积。

    回忆没有记下传热系数和血液物性，这里写出可以确定的部分：

    - **两端温差**：热进冷出端 $35-15=20$℃，热出冷进端 $25-0=25$℃；
    - **平均温差**：$\Delta t_m=\dfrac{25-20}{\ln(25/20)}=22.4$℃（两端温差之比 1.25，用算术平均 22.5℃ 也几乎一样）；
    - **传热量**：$\Phi=\rho\,q_V\,c_p\,(35-25)$，$q_V=5\ \text{L/min}=8.33\times10^{-5}$ m³/s，代入题给血液 $\rho$、$c_p$；
    - **面积**：$A=\dfrac{\Phi}{k\,\Delta t_m}$。

    注意 **体积流量要先换成 m³/s**，再乘密度得质量流量。

### 强化与削弱传热 { #enhancement-overview .exam-skip }

<div class="exam-tags"><span class="exam-tag exam-tag--low">考试可能性：低</span><span class="exam-tag">重要程度：★☆☆</span><span class="exam-tag">掌握程度：了解，配合第六章</span></div>

10.5 前人整理为不考，但回忆卷考过“强化单相对流传热的原理与三种技术”，这里的分类可以补进答案（见第六章
 [强化单相对流传热](#enhance-single-phase)）。

- **无源技术**（不消耗外加动力）：涂层表面、粗糙表面、扩展表面（肋片）、扰流元件、涡流发生器、螺旋管、添加物、射流冲击；
- **有源技术**（需要外加动力）：机械搅拌、表面振动、流体振动、电磁场促进混合、喷射或抽吸流体；
- **强化的原则**：先找出 **热阻最大的环节** 再下手；
- **削弱传热**（保温）：保温效率 $\eta=\dfrac{\Phi_0-\Phi_x}{\Phi_0}$，$\Phi_0$ 为裸管散热量，$\Phi_x$ 为加保温层后的散热量；注意 [临界热绝缘直径](#critical-insulation)。

---

## 第十一章 · 传质学简介 { #ch11 .exam-skip }

<div class="exam-tags"><span class="exam-tag exam-tag--none">考试可能性：不考</span></div>

!!! info "章节概览"
    老师明确不考，这里不展开。

---

## 第十二章 · 传热学专题及近期进展 { #ch12 .exam-skip }

<div class="exam-tags"><span class="exam-tag exam-tag--none">考试可能性：不考</span></div>

!!! info "章节概览"
    老师明确不考，这里不展开。
