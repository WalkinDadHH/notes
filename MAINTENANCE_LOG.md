# Maintenance Log

## 2026-12-29 — 传热学（甲）讲义：按新题型调整复习策略表

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`

Changed:
- “题型与复习策略”表按课程群通知重排：按分值从高到低排成简答、计算、填空，新增“约占”一列。计算题分值群里没给，按总分 100 推算为 36–40 分，表前注明是推算。
- 各题型的准备方法补了与新分值相关的要点：简答先背高频清单，计算按步骤给分，填空每题 2 分、可能有两个空。
- 表下加一句时间不够时的复习顺序。

Why: 填空从每空 1 分改为每题 2 分、题量变为 10–12，所有者要求复习策略跟着调整。

Validation: `./scripts/validate-mkdocs.sh` 构建通过；推送后核对线上页面。

## 2026-12-30 — 自控讲义重排复习重点，补全第九章

Scope: `docs/major/foundation/automatic-control/`、`scripts/figures/automatic_control.py`、`docs/changelog.md`

Changed:
- 考试范围改成优先级表，只列题目和掌握程度，措辞从简；更新考试形式，课程信息只列任课教师姓名，不分章节。
- 第九章由存根写成完整一章：标准型、状态方程的解、能控能观、李雅普诺夫、状态反馈与观测器，作业四类题带解答。
- 第一至六章补定性内容：传递函数三种写法、赫尔维茨判据、减小稳态误差的办法、极点位置与性能、低频段三特征、增益变化的影响、滞后-超前校正等；检验题相应增加。
- 新增图 4-2（附加零极点）、图 6-2（滞后-超前网络）。

Why: 考前整理，补齐缺的章节和定性题。

Validation: 第九章例题数值用 Python 重算；构建后无残留 `$`，锚点有效无重复；390 px 下块级公式无一超宽，页面无横向溢出。

## 2026-12-29 — 传热学（甲）讲义：按课程群通知更新期末题型

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`

Changed:
- “课程信息”和“题型与复习策略”表里的题型改成助教 12-29 在课程群里发的版本：填空 10–12 道、每道 2 分；简答 8 道、每道 5 分；计算 3 道。
- 群里没说计算题分值，保留“往年共 36 分”作参考；填空注明往年是 12 题 24 空、每空 1 分。

Why: 所有者转来课程群通知，原来写的填空题数和计分方式与通知不一致。

Validation: `./scripts/validate-mkdocs.sh` 构建通过；推送后核对 Actions 运行和线上页面。

## 2026-12-30 — 甲Ⅱ更正题型说明

Scope: `docs/major/foundation/fluid-mechanics-2/index.md`。

Changed:
- 题型改为选择、辨析、问答、证明、计算，删掉误写的填空；简算和综合合并成计算。
- 原来的“填空 10 题”保留，改名为概念自测，注明考试没有这个题型。

Why: 对照两年回忆卷，甲Ⅱ没有填空题，之前写错了。

Validation: 构建通过，无残留 `$`，锚点有效。

## 2026-12-30 — 甲Ⅱ重排复习重点，新增综合例题

Scope: `docs/major/foundation/fluid-mechanics-2/index.md`、更新记录。

Changed:
- 复习重点改成甲Ⅰ那样的优先级表，只列题目和掌握程度，措辞从简。
- 新增“综合例题”：七道题带解答、常见的两套写法对照、面积比公式。
- 新增辨析 8 道、四选一 8 道；补起动涡、圆管层流对照、喷管设计与校核、混合边界层合成公式。

Why: 考前最后一轮整理；所有者要求重点直接列题目、说法含蓄。

Validation: 例题数值用 Python 全部重算；构建后无残留 `$`，锚点全部有效；390 px 下块级公式无一超宽，页面无横向溢出，MathJax 无报错。

## 2026-12-24 — 甲Ⅱ六个视频换成 4K 版，视频改放 Cloudflare R2

Scope: `docs/major/foundation/fluid-mechanics-2/`（`index.md`、`videos/`、封面）、`docs/javascripts/site.js`、`CLAUDE.md`、`notes-guide.md`。

Changed:
- 六个视频重新渲染：背景流场的粒子减到原来的三分之一，内容、配音、时长不变。
- 每个视频有三个来源：R2 上的 4K AV1、R2 上的 1080p H.264、站内 `videos/` 的 1080p 备用。浏览器从上往下选能播的。
- `site.js` 加了自动切换：来源打不开就换下一个，15 秒没有数据就用站内备用；手机没有 AV1 硬件解码时用 1080p；电脑持续掉帧时降到 1080p，并接着原位置播放。

Why: 旧的压缩版太糊；粒子太密，看着晕。

Validation: 本地构建页面上六个视频都加载到 3840×2160，从中间播放 5 秒，掉帧为 0；手机宽度下用 1080p，页面无横向溢出。R2 上 12 个文件都能分段读取。之前测过：来源失效和中途出错都能切换。未测：微信内打开、没有 AV1 的旧 iPhone。

已知问题：R2 用的是 `r2.dev` 临时网址，Cloudflare 会限速，访问量大时可能变慢，届时会落到站内备用版。以后有域名可以换掉，地址集中在讲义的六个 `<video>` 里。

## 2026-12-23 — 工程热力学长公式适配手机宽度

Scope: `docs/major/foundation/thermodynamics/index.md`。

Changed: 25 条超宽的块级公式在等号、逗号处拆行，公式内容和数值不变。

Why: 公式恢复正常大小后，这些在手机上要横滑才能看完。

Validation: 脚本逐条比对拆行前后内容一致；390 px、展开全部折叠框，块级公式无一超宽，页面无横向溢出，MathJax 无报错。

## 2026-12-23 — 甲Ⅱ讲义补齐推导来历，修复全站公式过小

Scope: `docs/major/foundation/fluid-mechanics-2/index.md`、`docs/javascripts/mathjax.js`（影响全站）、更新记录。

Changed:
- 第零章新增随体加速度、五条底层规则（含“公式从哪推回来、加了什么假设”总表）、控制体三本账、沿线沿面累加四节；伯努利方程、散度改为从头推出。后面的小节顺延编号，锚点不变。
- 第七到第十章每章开头写明从哪条规则出发；补上等熵关系、马赫角、偶极流势函数、切应力成对相等、黏性项、边界层厚度等处原来直接给结论的推导。
- 约 40 条手机上放不下的公式拆行。
- `mathjax.js` 关掉 `matchFontHeight`：霞鹜文楷报出的 x 高度偏小，字体有缓存时公式会被缩到正文的 52%。现在和正文一样大。
- 块级公式放不下时自动缩小，最多缩到 72%，还放不下才横滑。

Why: 所有者要求零基础也能看懂、从基本原理讲起；公式过小在手机上几乎看不清。

Validation: 新增公式和数值用 Python 核对过；构建后无残留 `$`，站内锚点全部有效。390 px、展开全部折叠框：甲Ⅱ、传热学、制冷、自控的块级公式无一超宽，五门课页面无横向溢出，MathJax 无报错。

## 2026-12-23 — 甲Ⅱ讲义加入六个讲解视频

Scope: `docs/major/foundation/fluid-mechanics-2/`（`index.md`、`videos/`、`imgs/*-video-poster.jpg`）、更新记录。

Changed:
- 五个考点视频：有旋无旋与环量（8.2）、流函数与势函数（8.6）、偶极流到绕圆柱和升力（8.7）、位移厚度与动量损失厚度（9.5）、拉瓦尔喷管变工况（7.7）。
- 一个 N-S 方程致敬片（9.3），从欧拉讲到 2026 年 OpenAI 公布的解。说明段写明进展截至 2026 年 12 月、仍在核验。
- 视频是 4K 渲染、缩到 1080p60，带配音、配乐、音效和中英字幕。粒子画面难压缩，发布用的是二次压缩版，单个不超过 95 MB。

Why: 不少同学说不清这几处在讲什么，光看公式不直观；N-S 片是所有者想向前人致谢。

Validation: 六个成片都整片抽帧看过，查过时长、音轨和响度；喷管、边界层的数值与讲义例题一致。validate-mkdocs.sh 通过，390 px 下页面无横向溢出，公式无报错。

已知问题：视频加入后 `docs/` 约 830 MB，GitHub Pages 建议整站不超过 1 GB，再加视频前要先压缩或换地方存放。

## 2026-12-22 — 传热学长公式全部适配手机宽度

- Scope: `docs/major/foundation/heat-transfer/index.md`。
- Changed: 剩余 87 条超宽公式在等号、加减号处断行；个别算式改了写法（如公因子提到括号外），数值不变。
- Why: 手机上要左右滑才能看完整，读例题很费劲。
- Validation: 390 px 宽度下连测三次，超宽公式为 0，页面无横向溢出；MathJax 无报错；断行后的公式逐条看过渲染图；校验构建通过。

## 2026-12-22 — 传热学按零基础标准改写，三门讲义插图全部重画

- Scope: `docs/major/foundation/{heat-transfer,refrigeration,automatic-control}/`、`scripts/figures/`。
- Changed: 传热学补零基础内容、学习路线和章末检验；三门课的插图改由 `scripts/figures/` 里的脚本统一重画，设备画成实物剖面，颜色含义固定，图注同步更新；传热学并列的长公式拆成多行，方便手机看。
- Why: 旧图用文字框代替设备、标签压线，手机上看不清；传热学讲义要能让没听过课的人学到能考试。
- Validation: 出图脚本的标签碰撞检查为零，逐图看过渲染结果；`./scripts/validate-mkdocs.sh` 构建通过。传热学仍有部分单条长公式在手机上需要左右滑动。

## 2026-12-22 — 甲Ⅱ讲义补零基础内容、推导台阶和判断题专练

Scope: `docs/major/foundation/fluid-mechanics-2/index.md`、更新记录。

Changed:
- 开头加“第一次学 / 考前复习”两条路线，新增第零章（偏导数、散度旋度、全微分、极坐标、量级、热力学量、换坐标系）和名词小词典。
- 新增例题 7-4（拉瓦尔喷管扩张段内有正激波）、8-6、8-7、9-1、9-5，按出现顺序重排了例题编号。
- 补出流量系数 0.0404、最大流量、斯托克斯定理、点源点涡、湍流边界层系数 0.37 等推导，加空气等熵流动小表和激波的空气专用写法。
- 新增“判断题与填空题专练”：34 道判断（写理由）和 10 道填空。

Why: 所有者要求继续完善内容；讲义要让没听过课的读者也能学到能考试，往年判断题占 30 分而原页面没有练习。

Validation: 新例题数值用 Python 核算。validate-mkdocs.sh 通过，1430 条公式无报错，无断链、无裸 `$`；390 px（折叠块和标签页全展开）与 1440 px 无横向溢出。没有请零基础读者实际试读。

## 2026-12-22 — 新增工程流体力学（甲）Ⅱ 复习讲义

Scope: `docs/major/foundation/fluid-mechanics-2/`、`scripts/figures/fluid_mechanics_2.py`、mkdocs.yml 导航、专业基础课索引、首页推荐、甲Ⅰ附录链接、更新记录、notes-guide 课程名清单。

Changed:
- 新页面按期末复习提纲写第七至第十章，开头有“这门课到底要学什么”、老师划的重点（带日期）、证明题清单、提纲对照表和公式速查，每章末尾有带答案的检验题。
- “往年回忆卷与解答”收录 2024–2025、2025–2026 两份 CC98 回忆卷，答案自拟，未写发帖人信息。
- 6 张插图由 `scripts/figures/fluid_mechanics_2.py` 生成。
- 手写讲义 PDF 和字幕没有放进 docs/。

Why: 老师 12 月 20 日发了甲Ⅱ期末复习提纲；同学反映不清楚这门课要学什么。

Validation: 通读 7 次课字幕和全部手写讲义后编写；例题和回忆卷数值用 Python 核算。validate-mkdocs.sh 通过，甲Ⅰ、甲Ⅱ 两页无断链、无裸 `$`。甲Ⅱ 在 390 px 和 1440 px 下折叠块全展开检查，1073 条公式无报错，页面无横向溢出。线上页面写本条时尚未核对。

已知问题（未改）：页面公式按正文字体的 x 高度自动缩放，霞鹜文楷的 x 高度很小，预览里公式只有正文约 52% 大，甲Ⅰ 页也这样。可在 `docs/javascripts/mathjax.js` 关掉 MathJax 的 `matchFontHeight`，会影响全站，改后要重查手机溢出。

## 2026-12-22 — 制冷和自控讲义补零基础内容，分“第一次学”和“考前复习”两条路线

Scope: 制冷原理、自动控制理论两页，imgs/00-*.svg 三张新图，scripts/figures/refrigeration.py、automatic_control.py，notes-guide.md，更新记录。

Changed:
- 两页开头各加“怎么用这份讲义”，用标签页分两条路线。考情标签、公式速查、真题索引保留不动。
- 两页各加第零章（零基础预备）、本章自测和名词小词典。制冷讲饱和、干度、焓、熵、查表、压焓图和一道完整的 R134a 计算；自控讲复数、指数、拉氏变换、极点、反馈、分贝。
- 正文补推导台阶和入门例子：制冷的 1.3、1.5、1.6、2.1、2.5、3.1、3.2、3.5、4.1、5.3；自控的传递函数、梅森公式、劳斯表、稳态误差、根轨迹、频率特性、伯德图、奈氏判据、裕度。
- 制冷第一至五章、自控第二至六章末尾各加带答案的“学完检验”。
- 修复制冷页手机上被行内长公式撑宽的问题，以前的检查脚本漏报了这一类。

Why: 所有者要求讲义能让没听过课的零基础读者看完就去考试，同时保留考前复习功能。

Validation: 新增例题的数值用 Python 或 CoolProp 验算。validate-mkdocs.sh 通过，页内锚点无断链，无残留标记。390 px（折叠块全展开）和 1440 px 下检查超宽公式与横向溢出。没有请零基础读者实际试读。

## 2026-12-22 — 自动部署改由 GitHub Actions 完成

Scope: `.github/workflows/deploy.yml`、`scripts/sync-notes.sh`、`.claude/settings.local.json` 的 Stop 钩子、`requirements.txt`、CLAUDE.md、README.md、SKILL.md、notes-guide.md。

Changed:
- 新增 deploy 工作流：`main` 上的 docs、overrides、mkdocs.yml、requirements.txt 有变化就构建，并用 `mkdocs gh-deploy --force` 发布到 `gh-pages`，也可以手动触发。
- Stop 钩子改为调用 `scripts/sync-notes.sh`：提交 docs/ 和 mkdocs.yml，推送失败重试 3 次，补推上次没推上去的提交，成功或失败都会提示。钩子不再运行 mkdocs。
- `requirements.txt` 限定 mkdocs 小于 2，避免服务器装到不兼容的大版本。

Why: 所有者要求修好自动部署。原钩子写死了 Mac 的 mkdocs 路径，在 Linux 环境里执行时找不到，导致只推送、不发布；而且 Mac 连 GitHub 不稳定，失败后没有提示。

Validation: 推送 2986c26 触发 Actions 运行 51072148549，1 分 8 秒成功，gh-pages 更新为 8cfd47e。Stop 钩子调用新脚本的完整流程尚未单独核对。

## 2026-12-22 — 制冷讲义补卷面答案和第九题步骤，修复漏部署

Scope: 制冷原理单页、refrigeration/imgs/04-effect.svg、scripts/figures/refrigeration.py、更新记录、gh-pages 部署。

Changed:
- 新增三道简答的完整卷面写法：25–26 第 3 题（逆卡诺与洛伦茨）、24–25 第 6 题（复叠式）、23–24 第 6 题（两级与双效）。
- 3.5 节新增“第九题的通用步骤”八步。
- 2.3、2.4、2.6、3.3、4.1、4.3、4.4、5.2～5.5 各节开头补直观解释。
- 新增两级吸收与双效吸收对比图 04-effect.svg（fig_effect()）。资料说明更正 R134a 三张图的来源。
- 部署：12-15 16:18 之后的提交都没有发布到 gh-pages，制冷页线上一直是 404。改从 Mac 上手动执行 mkdocs gh-deploy。

Why: 所有者反映线上看不到制冷讲义，并要求继续改进。漏部署的原因是 Stop 钩子写死了 Mac 的 mkdocs 路径，而会话的钩子在 Linux 环境里执行，那里没有这个文件，所以只提交、推送了源文件。钩子尚未修改。

Validation: validate-mkdocs.sh 通过，裸 $ 为 0，页内锚点无断链。390 px（折叠块全展开）和 1440 px 下无横向溢出、无超宽公式。

## 2026-12-15 — 讲解视频制作流程整理成项目 skill

Scope: `.claude/skills/explainer-video/SKILL.md`

Changed:
- 新增项目 skill `explainer-video`，把传热学讲解视频的 manimgl 管线写成步骤：写配音稿（`script.py` 格式）、建项目（`newproj.sh`/`port.sh`）、配音队列（`tts_queue.sh`）、`scenes.py` 写法和 `gl_base.py` 接口、草稿与抽帧检查（`render.sh draft`、`sheet.sh`）、4K 成片与混音（`final_queue.sh`、`finish.sh`）、成片 QC、`publish.py` 发布进讲义。
- 记录了 Mac/Linux 分工、必须带 BGM 和音效、Fish S2 Pro 仅限非商用，以及 manimgl 的两个坑（`\!`、“结”字）。

Why: 所有者要求把目前的视频制作流程总结成 skill，下次做视频直接照着走。

Validation: 对照 `wip-videos/glkit/` 各脚本的用法和参数逐条核对。没有拿新视频完整跑一遍。注意 `.claude/skills/` 目前没有进 Git。

## 2026-12-15 — 制冷例题补解题思路，R134a 工况图重画，两页手机排版检查

Scope: 制冷原理、自动控制理论两页，refrigeration/imgs，scripts/figures/figstyle.py、refrigeration.py，更新记录。

Changed:
- 制冷讲义约 19 道例题（贮罐放气、三种膨胀出口温度、涡流管、冷水机组、例 2-2、例 3-1～3-3、仿题、R22 15 K 工况、复叠拓展、蒸发冷却自测、液冷、加湿等）在解答前加“思路”，先说为什么这样做再列式。
- R134a 三张工况图（0/40、0/50、−10/40 ℃）改由 refrigeration.py 的 fig_r134a() 按 CoolProp 物性画出，统一坐标并叠加基准循环虚线；q₀、w₀ 与正文表格一致。删去 imgs/sci/ 目录。
- 自控讲义 35 个块级公式在 390 px 宽手机上超出版心，改用 gathered/aligned 拆成上下多行；残余直引号改中文引号。
- figstyle 设 svg.hashsalt，重跑脚本不再产生只改内部 id 的 SVG diff。

Why: 用户要求按同一风格重画剩余插图、把例题解答讲成人话，并实际检查手机与桌面排版。

Validation: ./scripts/validate-mkdocs.sh 通过；两页裸 $ 为 0。用 Chrome DevTools 协议在 390 px（展开全部折叠块）和 1440 px 下截图检查，两页均无横向溢出、无超宽公式；暗色模式下图片与表格显示正常。

## 2026-12-15 — 制冷讲义补直观解释，十六幅图换成物性计算图

Scope: 制冷原理单页、refrigeration/imgs、scripts/figures/refrigeration.py、更新记录。

Changed:
- 以 Codex 当天的版本为底稿（保留全部锚点、回忆题索引、R22 练习卷、R134a 三组工况与全部算例），首页简介和五章“章节概览”改为先讲这一章在解决什么问题；相变吸热、三种绝热膨胀、节流效应、涡流管、洛伦茨循环、完善度、命名口诀、混合物温度滑移、压焓图、工况变化、两级与复叠、吸收式、跨临界 CO₂、蒸发冷却等处补上直观解释和生活类比。
- “课堂依据”表去掉回放时间戳，只留日期，与自控讲义一致。
- 16 幅图改用 scripts/figures/refrigeration.py 输出（压焓、温熵、相图按 CoolProp 8.1.0 计算），图注重写；删去被替代的 imgs/sci/ 示意图和复叠两张压焓图（由 R744/R134a 温熵图代替）。R22 底图、R134a 三组工况图、热泵水路图保留 Codex 版。
- 两页正文的直引号统一为中文引号。

Why: 用户认为原稿不讲人话、图难看；改稿期间 Codex 也在编辑此页，按用户要求等其停止 15 分钟后再动手，在其成果上修改而非覆盖。

Validation: scripts/validate-mkdocs.sh 构建通过；两页输出 HTML 无裸 $、无残留 admonition 语法、页内锚点无失效；制冷页 23 处图片路径存在，81 个折叠块与改前一致。

## 2026-12-15 — 制冷原理的工况比较、压焓图练习与回忆卷

主稿在 `docs/major/foundation/refrigeration/index.md`。沿用工流和传热学单页的章节结构、考试标签、折叠例题和 Material 标签页。手机和打印样式限于本页的 `reading.css`。

- 标明正课依据和日期，区分讨论课、讲座与历年考题。本届第二章表格是作业 1。三届各 9 题按原顺序关联到具体小节。
- 3.4 节对照三组 R134a 工况，分别计算吸气体积流量固定和制冷量固定时的功率。3.8 节区分 15 K 回忆题与 20 K 课堂题、有效与无效过热。回忆中缺失的工质名按配套问答补作 R22，补算物性与教材表值分开。练习单在 `practice/ref-r22-worksheet.pdf`。
- 采用 SCI-Skills 5.0.2 的科学绘图流程，正文引用 18 幅原理图和 6 幅物性图。20 幅放在 `imgs/sci/`，其余为 `imgs/03-r22-*.svg` 与 `imgs/05-heatpump.svg`。保留其他工具的同名源文件。原理图和坐标图分开，物性由 CoolProp 8.1.0 复算。
- 桌面与手机核对 633 处公式、81 个折叠块、两组共 9 个标签页、37 条速查公式及 27 道回忆题。检查 360、390、412、768、1440 像素宽度。SVG 结构、布局和来源检查均通过。本机缺 SimSun，中文用 Songti SC 回退，若指定 SimSun 排印需另验字距。
- 本地合订本由 Material 正文排印，正文 58 页，另附 9 页回忆卷与 1 页作图练习。卷面题目和卷末指引均可离线跳回相应小节。

## 2026-12-15 — 自控讲义改写成口语讲解，十一幅图用 matplotlib 重画

Scope: 自动控制理论单页、automatic-control/imgs 下 11 幅 SVG、scripts/figures/（figstyle.py、automatic_control.py）、删除 diagrams.js 与 diagrams.css、更新记录。

Changed:
- 正文逐节重写：每节先讲这个工具要解决什么问题、怎么直观理解，再给公式，最后逐步算例题。保留全部锚点、考情标签、考试范围和已核对过的例题结论，去掉碎片化的条目式表述。
- 11 幅插图改由 scripts/figures/automatic_control.py 按题目参数计算后用 matplotlib 输出：框图、信号流图、二阶阶跃响应、根轨迹、5-8 伯德图、5-9(b) 反求、5-9(c) 谐振峰、5-11 十幅奈氏图（每幅用真实传递函数并断言闭环右半平面极点数）、5-12 奈氏图、5-12 裕度读法、超前/滞后网络。
- 删除 GPT 版交互滑块用的 diagrams.js、diagrams.css，图改为静态矢量图。

Why: 原稿表述生硬、不讲道理，图形粗糙。按课堂转录和课件核对后改成能直接拿来复习的讲义。

Validation: scripts/validate-mkdocs.sh 构建通过；输出 HTML 中无裸 $；11 处图片路径均存在。制冷原理讲义此次未改（同时有另一个工具在编辑）。

## 2026-12-15 — 自控频域分析图解与习题补充

Scope: 自动控制理论单页、diagrams.js、三张矢量图、更新记录与本地预览。

Changed:
- 题 5-8(2) 补相频曲线和转折点读数，题 5-9(c) 补阻尼比对峰值的影响。题 5-12 奈氏图采用等比例坐标和单位圆，标出与伯德图对应的两种交越点。
- 题 5-11 逐图列出穿越方向和 N、Z。补劳斯表两类特殊情况、题 4-6、由裕度反求增益、闭环带宽与校正前指标的例题。常用公式可跳转正文，自测增加反求题。
- 本次从已跟踪的课程源文件单独构建，未纳入其他课程的未提交变动。

Why: 对照本届习题课补齐作图、判稳和计算中容易遗漏的中间步骤，保留原考查范围。

Validation: MkDocs 构建通过，390、1390 px 宽度检查通过。890 处公式、50 处折叠、11 幅图。题 5-11 改用两列，逐行列式，390 px 下无需横滑。子题号改为中文括号，防止排版时转为版权符号。核对 5-11 十组示意参数的闭环极点，扫描交互参数并复核 5-8、5-9(c)、5-12 的计算。打印预览保留默认参数。

## 2026-12-14 — 制冷原理复习讲义与三届回忆卷

Scope: 制冷原理单页、专业课程与专业基础课索引、首页推荐、更新记录、导航及本地 output/refrigeration/。

Changed:
- 讲义以 docs/major/foundation/refrigeration/index.md 为主稿，沿用站内 Material 主题和扩展。公式速查改为五组标签页，28 条公式链接到对应小节，新增五处易错提示。早期独立 HTML 和打印版保留为旧版导出。
- 按工流和传热学讲义组织五章及实验附录。区分正课、实验、讨论与讲座。命名表按本届课后作业标注，往届 Quiz 与开课时成绩安排分列。
- 收录 2023–2024 至 2025–2026 秋冬三届 27 题。重算教材 50 kW 例题、课堂 20 K 与回忆 15 K 两版 3 kW 题，补查物性单列。R22 使用 CoolProp 8.1.0。
- 按用户确认的 A 方案和 SCI-Skills 5.0.2 scientific-figures 重绘 14 张可编辑工程图。未复制课堂原图。中文字体在本机由 Songti SC 显示。

Why: 支持考前按题型回查，辨明课程范围与回忆题缺项。

Validation: 最新站内版已在 390 px 和 1440 px 下切换全部标签，399 处公式无报错，页内无失效锚点。已检查节号跳转及折叠解答。

初版验证记录：用 scripts/validate-mkdocs.sh 输出到独立临时目录。网页版、离线单文件在 390 px 下无整页横向溢出，377 处公式无解析错误，60 处折叠、14 幅图均生成。A4 合订版正文 34 页、附卷 9 页，核验 3 个去卷链接与 27 个回正文链接，并逐页渲染检查。本地构建，未部署。

## 2026-12-14 — 自控讲义考查范围前置

Scope: 自控讲义正文、更新记录和本地预览。

Changed:
- 课程信息后直接列出第五章必考的作图、判稳、裕度计算和明确不考范围。第四章标重点，第六章区分校正前计算和完整设计，第九章保留待定。
- 删去回放表、课堂引语及全篇时间戳，保留原小节链接。题 6-2 的完整参数设计沿用传热学的灰色不考样式。

Why: 在正文中直接区分考查要求、复习建议及旧卷题型。

Validation: MkDocs 构建通过，正文无回放时间戳，390 和 1390 px 预览通过。保留 706 处公式、40 处折叠、10 幅图和 7 个交互控件。

## 2026-12-14 — 自控讲义矢量图与参数演示

Scope: 自控讲义正文、课程目录下的 diagrams.js、diagrams.css、imgs 和更新记录。

Changed:
- 10 幅插图按题设重绘为 SVG。在本课程目录运行 node diagrams.js 可由同一组公式重建静态图。题 5-11 沿用示意参数，十幅正频曲线在窄屏分两列显示。
- 梅森通路、阻尼比、根轨迹增益、伯德图取值、题 5-12 增益及校正网络转折频率可调。图 5-4、5-5 共用增益，并可从图注相互跳转。无脚本环境及打印版保留原题参数和静态图。
- 样式与脚本只在自控正文加载。原讲义章节、考情标签及折叠例题不变。

Why: 将作图过程、交点和数值计算放在同一幅图上，便于对照课堂例题。

Validation: MkDocs 构建、SVG 解析与再生成一致性检查通过。Chrome 390 与 1390 px 预览检查了参数变化和双向同步。K=1、1.5、2 分别稳定、临界稳定、不稳定，根轨迹在 K*=84 处穿过虚轴。打印预览显示 10 幅默认图，隐藏操作控件。

## 2026-12-14 — 自动控制理论讲义版式与例题修订

Scope: 自控讲义、更新记录及本地预览。

Changed:
- 沿用工程流体力学和传热学的课程信息、章节概览表、考情标签和折叠例题。删去额外的卡片、快捷按钮、增益滑块及其独立页面，回放时间并入考查范围表。
- 修改各章概览及作图步骤。题 5-12 补入临界增益下的特征式分解，联系奈氏图交点、稳定裕度与虚轴根。第九章保留预习标注。

Why: 统一三门课的阅读方式，让图和计算直接对应题目。

Validation: MkDocs 校验构建通过，文内链接与插图路径检查通过。桌面和 390 px 宽屏幕下检查第五章，706 处公式渲染无报错，40 处折叠、10 幅图，正文无自定义卡片、按钮或嵌入页面。

## 2026-12-14 — 自控讲义标题规范与网站发布

Scope: `docs/major/foundation/automatic-control/index.md`、`docs/changelog.md`、本地离线版与打印版。

Changed:
- 各章小节、例题、提示框和表头统一采用教材术语，保留原有锚点与习题编号。网站入口为首页推荐阅读及专业课程下的专业基础课。
- 发布 Markdown 源码与 MkDocs 页面。首次部署时本地远端跟踪引用较旧，已在发布分支合并保留前次部署记录，页面内容未变。后续部署使用独立构建目录。

Why: 与工流、传热学单页讲义的章节命名和网站阅读方式保持一致。

Validation: 校验构建通过，标题锚点无变化。站点和本地版共用同一份 Markdown，682 处公式、40 处折叠内容、10 幅图，390 px 视口检查通过。

## 2026-12-14 — 自动控制理论秋冬学期复习讲义

Scope: `docs/major/foundation/automatic-control/`、首页推荐、两级专业课程索引、`mkdocs.yml`、`docs/changelog.md`、本地 `output/automatic-control/`。

Changed:
- 新增自控单页，按 12 份中文字幕、11 月 4 日投屏、第五版教材、本届作业与习题课交叉整理。首页列老师谈范围的时间，旧届回忆单列，第九章为预习，保留总复习待核实项。
- 第五章两次作业配图讲解，订正 5-9(c) 旧作业稿的起始斜率；5-12 配增益滑块，分别用奈氏、劳斯和裕度核对。共 10 幅重绘图、40 处折叠内容。原作业及教材未放进站点。
- 网站以 `index.md` 为正文，入口在专业基础课、首页推荐阅读和更新记录。离线单文件 HTML 与 26 页 A4 打印稿仅留本地。

Why: 课程从秋学期改为秋冬学期，需要区分本届明确要求和往年题型，方便按作业题号查漏补缺。

Validation: 用 miniforge Python 运行 scripts/validate-mkdocs.sh 通过。Chrome 验证站点与离线版 682 处公式无排版错误，390 px 视口无整页横向溢出，锚点正常。核验 K = 1、1.5、2 的三种状态与特征根一致。逐页渲染 PDF 检查，抽查重点页。未刷新跟踪的 site/。

## 2026-12-10 — 传热学（甲）讲义：正文里的不考内容标灰

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/stylesheets/extra.css`、`docs/changelog.md`

Changed:
- 按“考纲取舍”里前人整理的不考范围，在正文里把对应内容标灰：
    - 4.2.1 泰勒展开法的提示框；
    - 4.3.3 “代数方程组的迭代解法”一节（标题标灰，考试可能性改为“不考”）；
    - 6.2.3 管束排数修正一条；
    - 7.3.2 管内凝结一条；
    - 7.6.1 过冷度、液位高度、重力加速度三条；
    - 10.4.3 的 ε–NTU 公式提示框，前面补一句说明填空考的是效能的定义。
- 前人整理为不考、但往年真题考过的内容照常显示，不标灰：雷诺比拟（5.4.4–5.4.5，旁边补了一句说明）、不凝性气体对沸腾的影响、热管、遮热板的保温杯例题、肋片效能。
- 讲义里大多数不考的节本来就没写进正文，所以标灰的地方不多。“考纲取舍”开头补了一句标灰规则的说明。
- `extra.css` 复用已有的 `.exam-skip` 类：标题和行内文字沿用原来的浅色；新增提示框整体变淡，标题后注“（不考）”。

Why: 所有者要求不考的节在正文里也标出来。

Validation: `./scripts/validate-mkdocs.sh` 构建通过；输出 HTML 里 5 处行内标灰、2 个提示框和 1 个标题都带上了 `exam-skip`，行内加粗和公式正常。没有在浏览器里看实际效果。

## 2026-12-10 — 传热学（甲）讲义：不考范围写明节标题

Scope: `docs/major/foundation/heat-transfer/index.md`（考纲取舍、第 1–10 章“章节概览”）、`docs/changelog.md`

Changed:
- 所有者反馈“前人整理的不考范围：1.4–1.7”这类只写节号的说法不够明确。现在“考纲取舍”里的不考范围都写成“节号 + 教材标题”，括号注明这一节里仍然要看的部分；原来写“第 5–10 章：见各章”的地方也逐章列全。
- 第 1–10 章开头“章节概览”里的不考范围同步写上节标题；第 6 章补一句指向考纲取舍的链接。
- 顺手改正第 7 章概览：原来写的“7.5–7.8”会把 7.6.3 强化沸腾传热的原则和技术也算成不考，按前人整理的原表改为只列 7.6.1 和 7.6.2。
- 节标题对照的是 `references/heat-transfer/` 里陶文铨《传热学》第 6 版的目录和正文页（该 PDF 为扫描件，页码偏移约 +15）。

Why: 只写节号的话，读者要翻教材才知道哪些内容不用看。

Validation: `./scripts/validate-mkdocs.sh` 构建通过；在输出 HTML 里检查考纲取舍列表能正常渲染。

## 2026-12-10 — 传热学（甲）讲义：变导热系数、基尔霍夫定律动画换成加长讲解版（13 段全部完成）

Scope: `docs/major/foundation/heat-transfer/videos/{variable-lambda,kirchhoff}.mp4`、对应两张海报、`docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`

Changed:
- 最后两段重做的动画上线（manimgl，4K 渲染、1080p60 发布，带背景音乐和音效）：变导热系数约 2 分 30 秒（补了 q 为常数时 λ 大处斜率小的道理、b>0/b<0 两种弯曲方向、分离变量积分得到平均导热系数 λ_m 的完整推导，以及常见判断题/作图题）；基尔霍夫定律约 2 分 40 秒（补了两平板热平衡推导 α=ε、两个推论、隐藏条件“投入辐射来自同温黑体”、选择性涂层的光谱加权、灰体为什么能让网络法用同一个 ε、定律成立的三个层次）。
- 至此讲义里 13 段动画全部换成新版，防缓存参数为 `20261209d`～`20261210d`。

Why: 所有者要求每段动画都讲得更清楚，包括已经上线的。

Validation: 看过两段成片的抽帧拼图和海报；核对讲义里 13 个视频链接都指向新版本、时长说明都已更新；`./scripts/validate-mkdocs.sh` 构建通过。配音没有人工试听。

## 2026-12-10 — 传热学（甲）讲义：临界热绝缘直径、圆筒壁动画换成加长讲解版

Scope: `docs/major/foundation/heat-transfer/videos/{critical-insulation,cylinder-wall}.mp4`、对应两张海报、`docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`

Changed:
- 继续替换重做的动画（manimgl，4K 渲染、1080p60 发布，带背景音乐和音效）：临界热绝缘直径约 2 分 40 秒（补了导热热阻和对流热阻随直径此消彼长、求导得 d_cr=2λ/h 并验证是最小值、电线包塑料的数值例子、裸管外径和 d_cr 比较的判断方法，以及和肋片的类比）；圆筒壁约 2 分 30 秒（先讲平壁的直线分布，再讲圆筒壁热流越走越散导致对数分布，r₂=2r₁ 时中点约 41.5 ℃ 而不是 50 ℃，热阻公式、薄壁近似和球壳）。
- 防缓存参数改为 `?v=20261210c`，时长说明同步更新。

Why: 所有者要求每段动画都讲得更清楚。

Validation: 看过两段成片的抽帧拼图和海报；`./scripts/validate-mkdocs.sh` 构建通过。配音没有人工试听。

## 2026-12-10 — 传热学（甲）讲义：辐射网络、对数平均温差动画换成加长讲解版

Scope: `docs/major/foundation/heat-transfer/videos/{radiation-network,lmtd}.mp4`、对应两张海报、`docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`、`wip-videos/glkit/publish.py`

Changed:
- 继续替换重做的动画（manimgl，4K 渲染、1080p60 发布，带背景音乐和音效）：辐射网络约 4 分 20 秒（补了有效辐射 J 的来历、表面热阻和空间热阻、两平板算例、遮热板和低发射率板的对比、三表面和重辐射面）；对数平均温差约 4 分 20 秒（补了顺流/逆流温差分布对比、热容量对曲线形状的影响，结尾加一道完整算例），讲义里该段说明同步补一句。
- 防缓存参数改为 `?v=20261210b`，时长说明同步更新。`publish.py` 的时长替换现在也能识别“约 3 分半”这类写法。

Why: 所有者要求每段动画都讲得更清楚。

Validation: 看过两段成片的抽帧拼图和海报；`./scripts/validate-mkdocs.sh` 构建通过。配音没有人工试听。

## 2026-12-10 — 传热学（甲）讲义：沸腾曲线、角系数动画换成加长讲解版

Scope: `docs/major/foundation/heat-transfer/videos/{boiling-curve,view-factor}.mp4`、对应两张海报、`docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`

Changed:
- 继续替换重做的动画（manimgl，4K 渲染、1080p60 发布，带背景音乐和音效）：沸腾曲线约 2 分 50 秒（补了自然对流、核态、过渡、膜态四段各自的机理，临界热流密度的量级，控制壁温和控制热流两种加热方式的区别）；角系数约 3 分钟（补了“射线落到 2 上的比例”的直观定义、相对性/完整性/可加性三条性质的例子、三角形封闭腔推导和交叉线法）。
- 防缓存参数改为 `?v=20261210a`，时长说明同步更新。

Why: 所有者要求每段动画都讲得更清楚。

Validation: 看过两段成片的抽帧拼图和海报；`./scripts/validate-mkdocs.sh` 构建通过。配音没有人工试听。

## 2026-12-09 — 传热学（甲）讲义：集总参数、边界层、普朗特数动画换成加长讲解版

Scope: `docs/major/foundation/heat-transfer/videos/{lumped,boundary-layer,prandtl}.mp4`、对应三张海报、`docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`

Changed:
- 接着替换重做的第 3–5 段动画（manimgl，4K 渲染、1080p60 发布，带背景音乐和音效）：集总参数约 4 分 20 秒（补了 Bi 的热阻比解释、Bi_V·Fo_V 的写法、时间常数和铜球例题）；边界层约 3 分 10 秒（补了无滑移、δ∝√x 的扩散解释、换热微分方程、平均 h=2h_L 的面积图）；普朗特数约 2 分 30 秒（补了 ν 和 a 的物理意义、油/空气/液态金属三种情况和 δ/δ_t≈Pr^(1/3)）。
- 边界层热边界层一幕里两行对比标签和左上角术语卡重叠，已挪到画面中间后单独重渲该场景。
- 防缓存参数改为 `?v=20261209e`，时长说明同步更新；`glkit/publish.py` 支持按项目指定海报截帧时间。

Why: 所有者要求每段动画都讲得更清楚。

Validation: 看过三段成片的抽帧拼图和海报；混音日志人声约 -20 dB、人声下音乐约 -39 dB；`./scripts/validate-mkdocs.sh` 构建通过。配音没有人工试听。

## 2026-12-09 — 传热学（甲）讲义：肋片、导热微分方程动画换成加长讲解版

Scope: `docs/major/foundation/heat-transfer/videos/fins.mp4`、`docs/major/foundation/heat-transfer/videos/conduction-equation.mp4`、两张对应海报、`docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`

Changed:
- 所有者要求 13 段动画都讲得更细，包括刚上线的导热微分方程。本条先换上做完的两段，都用 manimgl 重写了脚本、配音和画面：肋片从约 3 分 20 秒加到约 5 分 50 秒，补了微元能量平衡、m 的物理意义、端部绝热解的推导、肋效率和“肋片加在哪一侧”的数值对比；导热微分方程从约 2 分钟加到约 3 分 40 秒，补了每一项的来历、热扩散率的两种直观解释，以及简答题的答法。
- 都是先按 4K 渲染，再缩到 1080p60 发布，带背景音乐和音效。
- 视频和海报的防缓存参数改为 `?v=20261209d`，讲义里的时长说明同步更新。
- 其余 11 段已经写好新脚本和画面，草稿逐场景看过拼图，正在排队配音和 4K 渲染，做完后再换。
- 工作流：`wip-videos/glkit/` 新增 `final_queue.sh`（配音完成后自动 4K 渲染并混音）和 `publish.py`（拷贝成片、截海报、改防缓存参数和时长说明）。manimgl 的两个坑已经记下：Tex 里不能写 `\!`，PingFang 下“结”字会渲染成乱形。

Why: 所有者觉得原来的动画有些地方讲得太简略。

Validation: 看过两段成片的抽帧拼图；混音日志里人声约 -21 dB，人声下的音乐约 -39 dB；`./scripts/validate-mkdocs.sh` 构建通过。配音没有人工试听。

## 2026-12-09 — 传热学（甲）讲义：导热微分方程动画补回背景音乐和音效

Scope: `docs/major/foundation/heat-transfer/videos/conduction-equation.mp4`、`docs/major/foundation/heat-transfer/index.md`

Changed:
- 上午换上的 manimgl 重制版漏了混音这一步，只有配音。现已补回原来的合成背景音乐，以及按动画事件触发的音效，音乐和旧版是同一段。
- 防缓存参数改为 `?v=20261209c`。
- 工作流：manimgl 版本的渲染、拼接、混音脚本统一放在 `wip-videos/glkit/`。用 `finish.sh` 一步完成拼接、配音和混音。渲染改用 GitHub master 版的 manimgl。

Why: 所有者发现新版视频没有 BGM。

Validation: 新旧成片的平均响度都是 -23.6 dB；音画逐场景对齐，误差在 0.01 s 以内。

## 2026-12-09 — 传热学（甲）讲义：导热微分方程动画换成 manimgl 重制版

Scope: `docs/major/foundation/heat-transfer/videos/conduction-equation.mp4`、`docs/major/foundation/heat-transfer/imgs/conduction-equation-video-poster.jpg`、`docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`

Changed:
- “导热微分方程与热扩散率”小节的视频换成用 manimgl（3b1b 自己用的引擎）重做的版本，配音和字幕不变。新版的变化：两根杆按解析解实时传热，并画出温度曲线；微元体改成真 3D，带光照和镜头运动；内热源画成发光点；推导用逐符号变形；泊松方程和拉普拉斯方程配了 3D 温度曲面。
- 先按 4K 渲染，再用 lanczos 缩到 1080p60，文件大小约 12 MB。
- 视频和海报的防缓存参数改为 `?v=20261209b`，海报换成 3D 微元体那一帧。
- 工程源文件在 `wip-videos/heateq_gl/`，未跟踪，不发布。

Why: 所有者认为原版视频质感不够，看过新旧对比后要求替换。

Validation: 逐场景核对画面时长和音频计划，误差在 0.01 s 以内；看过成片抽帧拼图；`./scripts/validate-mkdocs.sh` 构建通过。配音没有人工试听。

## 2026-12-08 — 传热学（甲）讲义：插入 13 段讲解动画

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/major/foundation/heat-transfer/videos/`、`docs/major/foundation/heat-transfer/imgs/*-video-poster.jpg`、`docs/changelog.md`

Changed:
- 新增 13 段 3b1b 风格动画（英文配音、中英字幕，Fish Audio S2 Pro 配音，Mac 上用 3b1b-explainer-video skill 生成），放进对应小节的考情标签下方：导热微分方程、圆筒壁对数分布、变导热系数、肋片、集总参数法、边界层、普朗特数、沸腾曲线、基尔霍夫定律、角系数、辐射网络、临界热绝缘直径、对数平均温差
- 每段视频前加一句说明；嵌入方式与流体力学页一致，`?v=20261209` 防缓存；海报从成片 60% 处截帧
- 动画工程源文件在 `wip-videos/`（未跟踪、不发布）

Why: 所有者要求把 A 类重点做成讲解视频插进讲义。

Validation: 每段成片看过 hq 截图拼图，检查重叠和溢出；配音跑过 ASR 和音调/语速 QC（音频本身没有人工试听）；`./scripts/validate-mkdocs.sh` 构建通过。

## 2026-12-08 — 传热学（甲）讲义：整页改写语气，去掉 AI 腔

Scope: `docs/major/foundation/heat-transfer/index.md`

Changed:
- 开头、考试攻略和第一至十章的导语、正文段落改成短句：删掉“这一节…”“先说几个…”“对比一下：”“——这正是…”“这就是…的好处”这类说明腔和总结腔，删掉第一人称（“我加的”“我用 Python 复算”）。
- 第九章考研题标题“例 9-x”统一改为“题 9-x”（出处是辐射笔记里的考研真题，不是教材例题）。
- 公式、锚点、事实和转录的题目答案都没有改动。

Why: 所有者反馈讲义读起来像 AI 写的。

Validation: Mac 上 `mkdocs build` 通过；输出 HTML 里没有失效的 `#` 锚点，也没有裸 `$`。

## 2026-12-08 — 传热学（甲）讲义：按课堂录音补“老师课上强调的重点”

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/changelog.md`、`references/heat-transfer/lecture-transcripts/`

Changed:
- “考前怎么用这一页”新增“老师课上强调的重点”一节：最要紧的三条、考试不给必须自己记的公式、一般会给的公式和表、各章课上点到的地方（表格链到对应小节）
- 题型表和计算题清单标明三表面辐射网络是每年的压轴题；考纲取舍补充“打星号的节一般不出题”
- 各章补充：传热学定义常考填空、圆筒壁热阻公式考试不给、两支温度计时间常数的经典题、δ/δt 关系不一定给、σ=5.67 要背、光谱选择性简答的答法、三表面网络压轴题的拿分步骤
- 当天按用户反馈重写这部分文字：去掉“是我的转述”等说明腔，改成短句，节名改为“老师课上划的重点”
- 24 次课的中文字幕复制到 `references/heat-transfer/lecture-transcripts/`（不发布）

Why: 用户提供了老师上课的语音转录，要求用自己的话改写、把重点标出来补进讲义。

Validation: Mac 上 `mkdocs build` 通过，无裸 `$`，新锚点链接有效。

## 2026-12-07 — 传热学（甲）历年真题：补全《传热学练习》，标注回忆作者

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/major/foundation/heat-transfer/exams/`

Changed:
- 原“年份不详残卷”的首页找到了，原卷题为《传热学练习》：补全填空 11 题（含 TikZ 画的三角形通道图）和简答 1–2 题，改名为 `ht-exam-practice.pdf`，删去 `ht-exam-unknown.pdf`
- 每份 PDF 抬头新增“回忆作者”一行，写明 cc98 回忆帖作者 ID（2023—2024：loyu_Nemo 及楼下补充者；2024—2025 对照帖：笃、lx；2025—2026：勾心豆角、狂答cs）；讲义“历年真题”表同步注明
- 2025—2026 卷按原帖措辞把“单位面积热阻”改回“单位热阻”

Why: 用户补充了练习卷首页和 2025—2026 两份回忆帖截图，并要求在 PDF 里标注各份回忆卷的作者。

Validation: 五个 PDF 用 `latexmk -xelatex` 重新编译并逐页检查；Mac 上 `mkdocs build` 通过。

## 2026-12-07 — 传热学（甲）历年真题：补 2023—2024 回忆卷，校对 2024—2025 卷

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/major/foundation/heat-transfer/exams/`

Changed:
- 新增 `ht-exam-2023-2024.pdf`：据 cc98 回忆帖（2024-01-12）及楼下补充整理，填空只有考点，计算题无数值；合订本改为四份，按学年排序
- 2024—2025 卷与另一份 cc98 回忆帖逐题对照，两者题目一致；计算 1 与简答 6 的不同说法在题下注明
- 讲义补“雷诺比拟”（第五章，2023—2024 卷简答考过），以及遮热板平移/翻面、空气–水换热器污垢热阻两道简答的答题思路；“历年真题”表和简答高频清单同步更新

Why: 用户补充了 cc98 上的 2023—2024 回忆帖和另一份 2024—2025 回忆帖。

Validation: 五个 PDF 用 `latexmk -xelatex` 编译无错误、无 overfull，逐页检查版式；PDF 中引用的锚点在讲义中全部存在；Mac 上 `mkdocs build` 通过。

## 2026-12-07 — 传热学（甲）讲义：历年期末真题整理成 LaTeX 试卷

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/major/foundation/heat-transfer/exams/`

Changed:
- 新增 `exams/` 目录：2024—2025 秋冬（学长电子版，完整）、2025—2026 秋冬（考生回忆，两份回忆帖合并）、年份不详（扫描残卷，只存后半部分）三份试卷 PDF，外加一本合订本
- 用 XeLaTeX + ctex 排版，样式统一放在 `exams/src/htexam.sty`；每份试卷正文在 `body-*.tex`，单卷和合订本只是外壳文件。卷末附“复习指引”表，每道题都链到在线讲义的对应锚点
- 讲义开头（章节概览之前）新增“历年真题”一节：试卷列表、下载链接、合订本按钮和使用建议
- 回忆卷里存疑的地方在题下注明（辐射题温度单位 K 还是 ℃、计算题缺数值）；残卷缺失部分不补写

Why: 用户要求把收集到的历年题目按年份整理成 PDF，放在讲义开头方便同学使用。

Validation: 本地 `latexmk -xelatex` 编译四个 PDF 均无错误、无 overfull；逐页渲染检查版式。Mac 上 `mkdocs build` 通过，PDF 已复制到站点，页面没有裸 `$`；PDF 里引用的 35 个锚点在讲义中全部存在。重新编译：在 `exams/src/` 下运行 `latexmk -xelatex ht-exam-2024-2025.tex` 等，再把 PDF 复制到上一级目录。

## 2026-12-07 — 传热学（甲）讲义：补第十章，全文按工流讲义的标准润色

Scope: `docs/major/foundation/heat-transfer/index.md`

Changed:
- 第十章（传热过程与换热器）写成讲义：传热系数与污垢热阻、临界热绝缘直径、对数平均温差推导、顺流与逆流、效能–NTU、换热器计算题模板与三道真题/练习
- 页首仿照工流页面重写：加 `comments: true`；章节概览表加锚点、一句话、考试可能性、重要程度；新增“考前怎么用这一页”（标签说明、考纲取舍、题型与策略、计算题清单、简答高频清单）和分章标签页的“公式速查”
- 第一至四章从“原样转录”改写成讲义：第一章补三种传热方式、热阻与生活现象正文；第二至四章重写理论部分，每节先说考什么，再给公式、推导、易错点；89 道作业与考研题按知识点归位，统一成折叠的“题号｜题意（出处）”格式；题 2-41 改正为 B（原书答案方向写反）
- 第五至十章：给章与小节加锚点和考情标签，例题统一折叠并统一标题格式，“整理说明”改为折叠的“资料来源”；补写往年简答里没覆盖的四题（窗玻璃起雾、微波炉、保温杯、暖气片加大流速）
- 第十一、十二章标为不考，去掉“施工中”

Why: 用户要求讲义质量向工程流体力学页面看齐，并补上必考的第十章。

Validation: 在 Mac 上 `mkdocs build` 通过，约 2277 个公式节点，输出 HTML 里没有残留的裸 `$`，页内锚点链接全部有效。

## 2026-12-07 — 传热学（甲）讲义：第八、九章（热辐射）整理成讲义

Scope: `docs/major/foundation/heat-transfer/index.md`

Changed:
- 第八章：热辐射本质与特点、吸收/反射/透射、黑体与灰体、斯忒藩–玻耳兹曼、普朗克、维恩位移、波段辐射函数、兰贝特定律、发射率与漫射体、吸收比、基尔霍夫三个层次，以及颜色、玻璃温室、结霜等生活现象类题（题 8-1 至 8-33）
- 第九章：角系数的性质与求法、两黑体与两漫灰表面封闭腔、有效辐射与表面热阻、三表面及多表面网络法、重辐射面、遮热板与强化/削弱辐射，例 9-1、9-3、9-5、9-11、9-12、9-13、9-14、9-15、9-24、9-25、9-26、9-27、9-29 及热电偶测温题
- 笔记里只写了网络图和中间数据的题，用 Python 复算并标“补算”；题号被遮住的按顺序推定并注明
- 章节概览表第八、九章状态更新；第十章（换热器）笔记里没有对应内容，仍是存根

Why: 延续对流部分的做法，把辐射笔记按知识点重排成讲义，题目放在对应知识点下。

Validation: 在 Mac 上 `mkdocs build` 通过，约 2044 个公式节点，输出 HTML 里没有残留的裸 `$`（中途发现第九章“三个特例”的编号列表里嵌套块级公式渲染失败，已改成加粗小标题）。

## 2026-12-07 — 传热学（甲）讲义：第五至七章（对流、相变）整理成讲义

Scope: `docs/major/foundation/heat-transfer/index.md`

Changed:
- 第五章：对流换热的影响因素与 h 的定义、微分方程组、边界层、外掠平板层流分析解、Pr 与两层边界层、相似原理与特征数（Bi/Nu 辨析），生活现象类简答，例 5-23、5-25（补算）、5-31
- 第六章：管内强制对流（流态、入口段、两种热边界条件与对数平均温差、Dittus–Boelter 与修正、当量直径）、横掠单管与管束、自然对流（Gr 推导、大空间与有限空间），例 6-1、6-2、6-6、6-7、6-12，并单列“强化单相对流传热”的原理与技术（回忆卷考过）
- 第七章：膜状/珠状凝结、不凝性气体、沸腾曲线四个区与 q_max、汽化核心与影响因素、题 7-1 至 7-24 的要点，补一小段热管（笔记没讲，标“补充”）
- 与前四章不同，这三章按知识点重排成讲义，不是逐页转录；题号被遮住的按顺序推定并标注；章节概览表状态更新

Why: 用户要求做的是讲义而不是纯转录，对流笔记按知识点整理，题目放在对应知识点下。

Validation: 在 Mac 上 `mkdocs build` 通过，约 1615 个公式节点，输出 HTML 里没有残留的裸 `$`；例题数值用 Python 复算（6-6 管长按公式算得 2.56 m，笔记写 2.53 m，已注明）。

## 2026-12-06 — 新增传热学（甲）讲义骨架，参考资料归档

Scope: `docs/major/foundation/heat-transfer/index.md`、`docs/major/foundation/index.md`、`mkdocs.yml` 导航、`references/heat-transfer/`、`references/README.md`

Changed:
- 新建传热学（甲）单页讲义：课程信息、考纲说明（老师明确不考的节、前人整理的大概不考的节）、12 章概览表和各章存根，章节标题取自第 6 版教材目录，每章带考情标签
- 第一章转录了笔记扫描件第 2 页的作业和考研真题（1-3、1-4、1-5、1-9、1-10、1-13、1-20 与例 1-2、1-4、1-5、1-7），原样转录，保留原笔记红笔批注的要点
- 第二至四章转录了导热笔记第 3–17 页：导热微分方程及圆柱、球坐标推导、平壁、圆筒壁、球壳、变导热系数、内热源、肋片的理论和推导，集总参数法、半无限大物体、显式差分稳定性条件等理论要点，以及第二章 2-1 至 2-80、第三章 3-1 至 3-44、第四章 4-1 至 4-5 的考研题和解答。原样转录，缺失的数值结果标“补算”，发现原书答案疑似有误的标“核对”（2-41）
- 导航在专业基础课下加“传热学（甲）”入口，专业基础课索引页加一条
- `references/heat-transfer/` 收入教材第 6 版扫描版、Typst 复习总结，以及 `notes/` 下的导热、对流、辐射分章笔记和真题扫描件（不发布）

Why: 用户开始写传热学讲义，作业、真题和推导将逐章转录进讲义。

Validation: 检查了块级公式前后空行和 $ 配对；当时本机没有 mkdocs，未构建；之后已在 Mac 上用 miniforge 的 mkdocs 构建通过（见 2026-12-07 条）。

## 2026-11-07 — 流体力学：圆管层流动画结尾补平均流速

Scope: `docs/major/foundation/fluid-mechanics/videos/poiseuille-flow.mp4`、视频地址版本号

Changed:
- 结尾解释四次方时加入 $V=u_{\max}/2$ 和 $Q=VA$，用平均流速乘面积得到十六分之一
- 视频地址版本号改为 `20261107b`

Why: 用户指出流量应该用平均流速，只写最大流速不够直观。

Validation: `./scripts/validate-mkdocs.sh` 通过；新配音听写比对 1.00，未人工试听；1080p 抽帧确认版面，线上文件大小与本地一致。

## 2026-11-07 — 流体力学：改掉圆管层流里“层流湍流都成立”的说法

Scope: `docs/major/foundation/fluid-mechanics/videos/poiseuille-flow.mp4`、`index.md`

Changed:
- 受力平衡段结尾改为“τ 还只是未知的力，只用了受力平衡，下一步才用 τ 和速度的关系”，旁白、字幕和画面同步修改
- 讲义对应句子同步改写，视频地址版本号改为 `20261107a`

Why: 用户指出“没用黏性却有切应力”和“层流湍流都成立”让人困惑。

Validation: `./scripts/validate-mkdocs.sh` 通过；新配音听写比对 0.96，未人工试听；1080p 缩略图目视确认，线上文件大小与本地一致。

## 2026-11-06 — 流体力学：Π 定理动画重做为零基础版

Scope: `docs/major/foundation/fluid-mechanics/videos/pi-theorem.mp4`、封面、`index.md` 的说明和版本号

Changed:
- 视频由 4:13 扩到 8:43：新增量纲概念、单摆练手、量纲来历、重复变量反例、幂运算展开、指数表和函数 f 的含义
- 作业 6-2、6-6 改为用指数表逐行解
- 地址版本号改为 `20261106g`

Why: 用户要求讲到没学过这个方法也能看懂。

Validation: `./scripts/validate-mkdocs.sh` 通过；配音对齐无错配，听写比对标出的 3 段只是数字和字母写法差异，未人工试听；1080p 缩略图目视检查，各场景时长误差 ≤ 0.02 秒，线上文件大小与本地一致。

## 2026-11-06 — 流体力学：补齐第二章作业

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第二章、公式速查、第四章题目标题）

Changed:
- 压强计一节新增作业 3-1、3-7，相对平衡一节新增作业 3-13，公式速查加一行水平减速压强分布
- 3-7 没有原题和图，卡片按手写解答整理并标注题干待补
- 3-17 边缘压强的算式改用 ω=62.8，并说明精确值 20π 得 2867 kPa
- 3-17、3-19、6-17、6-25、6-35、6-38 确认是布置的作业，标题统一为“作业”，“流量类补充习题”改名“流量类作业题”

Why: 用户提供完整作业 PDF，核对后发现第二章缺 3-1、3-7、3-13

Validation: 三题和 3-17 数值用脚本验算；`./scripts/validate-mkdocs.sh` 通过，检查公式和内部链接

## 2026-11-06 — 流体力学：新增 Π 定理动画

Scope: `docs/major/foundation/fluid-mechanics/videos/pi-theorem.mp4`、`imgs/pi-theorem-video-poster.jpg`、`index.md`、`docs/changelog.md`

Changed:
- 新增 Π 定理动画（4:13，1080p 60 帧，英文配音，中英字幕，纯电子配乐和音效）：管流压降完整走四步，再快速过作业 6-2、6-6
- 嵌入 Π 定理小节

Why: 用户要求证明题清单里的 Π 定理也配视频，并用老师布置的作业题。

Validation: `./scripts/validate-mkdocs.sh` 通过；配音经指标和听写比对（0 段标记），未人工试听；1080p 缩略图目视检查，各场景时长误差 ≤ 0.02 秒，线上文件大小与本地一致。

## 2026-11-06 — 流体力学：散度和伯努利动画补配乐音效

Scope: `docs/major/foundation/fluid-mechanics/videos/bernoulli-derivation.mp4`、`divergence-explained.mp4`、`index.md` 版本号、`docs/changelog.md`

Changed:
- 两段旧动画混入同款纯电子配乐和音效，音量与另外三段一致；画面和旁白未变
- 视频地址版本号改为 `20261106f`

Why: 用户要求所有视频都配乐。

Validation: `./scripts/validate-mkdocs.sh` 通过；线上文件大小与本地一致。人声由原始配音片段重建，混音未试听。

## 2026-11-06 — 流体力学：动画配乐改回纯电子并调低音量

Scope: `docs/major/foundation/fluid-mechanics/videos/`（三段新动画）、视频地址版本号

Changed:
- 去掉钢琴，配乐改回程序合成的纯电子氛围音乐，音量比首版低 2.5 dB（有人声时约低于人声 18 dB）；音效不变
- 视频地址版本号改为 `20261106f`

Why: 用户觉得钢琴不适配，背景音乐要小一点，但不能小到听不到。先发的低 5 dB 版已被这版替换。

Validation: `./scripts/validate-mkdocs.sh` 通过；线上文件大小与本地一致。这版音量未试听。

## 2026-11-06 — 流体力学：修正欧拉动画的压力箭头

Scope: `docs/major/foundation/fluid-mechanics/videos/euler-equation.mp4`、视频地址版本号

Changed:
- 微元四个方向的压力箭头改为对齐过中心 M 的轴线，重力箭头缩短，避免和底面箭头重叠
- 视频地址版本号改为 `20261106d`

Why: 用户发现箭头没有对齐，这是画图时位置取得不准，不是物理含义。

Validation: `./scripts/validate-mkdocs.sh` 通过；1080p 抽帧确认箭头对齐，线上文件大小与本地一致。

## 2026-11-06 — 流体力学：三段新动画加背景音乐和音效

Scope: `docs/major/foundation/fluid-mechanics/videos/`（`euler-equation.mp4`、`pitot-venturi.mp4`、`poiseuille-flow.mp4`）、`index.md` 的视频地址版本号

Changed:
- 混入程序合成的原创配乐：电子氛围铺底加稀疏钢琴，人声出现时自动压低
- 按动画触发时间加入书写、箭头、变形、淡入和高亮音效
- 视频地址版本号改为 `20261106c`；画面和旁白未变

Why: 用户希望更接近 3b1b 的观感，并喜欢 Minecraft 配乐的感觉。原曲有版权，所以只做风格相近的原创配乐，不使用原曲。

Validation: `./scripts/validate-mkdocs.sh` 通过；有人声时音乐比人声低约 16 dB，音效峰值 -25 dB，混音峰值低于 0.9；用户试听过纯电子版样片确认音量，电子加钢琴版未试听。

## 2026-11-06 — 流体力学：重写圆管层流动画的压差和达西公式段

Scope: `docs/major/foundation/fluid-mechanics/videos/poiseuille-flow.mp4`、对应封面、`index.md` 的视频说明和地址版本号

Changed:
- 受力平衡段分开讲两端压力，画出合力，再得到 $\Delta p\,\pi r^2$
- 沿程损失段从黏性伯努利方程推出 $h_f=\Delta p/(\rho g)$，把平均流速公式放进画面变形，再按手写笔记思路推出达西公式和 $\lambda=64/\mathrm{Re}$
- 视频由 3:59 变为 4:53，地址版本号改为 `20261106b`

Why: 用户看片后指出“往前推”和“白送的结论”没讲清，$\Delta p$ 太抽象，达西公式应推导而不是直接给出。

Validation: `./scripts/validate-mkdocs.sh` 通过；新增配音经对齐、指标和听写比对检查，未人工试听；1080p 缩略图和抽帧目视确认，各场景时长误差 ≤ 0.01 秒。

## 2026-11-06 — 流体力学：修正毕托管和文丘里管动画的测压结构

Scope: `docs/major/foundation/fluid-mechanics/videos/pitot-venturi.mp4`、对应封面和地址版本号

Changed:
- 毕托管改成头部开口的弯管，静压直管停在管壁并开孔，不再伸入管内
- 文丘里管两个测压点的管壁开口，U 形管与管内连通
- 视频和封面地址版本号改为 `20261106b`；旁白和字幕未变

Why: 用户看片后指出原图管头封闭、管壁没有开口，测不到压强。

Validation: `./scripts/validate-mkdocs.sh` 通过；1080p 缩略图目视确认三处结构，各场景时长误差 ≤ 0.02 秒。

## 2026-11-06 — 流体力学：三段推导动画和层流修正系数

Scope: `docs/major/foundation/fluid-mechanics/`、`docs/changelog.md`

Changed:
- 新增欧拉运动微分方程、毕托管与文丘里管、圆管层流三段动画（1080p 60 帧，英文配音，中英字幕），分别嵌入对应小节，封面放在 `imgs/`
- 圆管层流小节的结果速查表增加 $\alpha=2$、$\beta=4/3$，并补积分推导

Why: 用户要求这三段推导配 3b1b 风格视频，并同意把网课笔记里的两个修正系数补进讲义。

Validation: `./scripts/validate-mkdocs.sh` 通过，输出 HTML 含 5 个视频、无裸 `$$`；三条视频均为 1920×1080 60 帧 H.264 + AAC，各场景时长误差 ≤ 0.02 秒。配音经音高、语速、响度指标和听写比对检查，未人工试听。

## 2026-11-06 — 能环概：发布作者大修的碎碎念

Scope: `docs/major/foundation/energy-environment/index.md`

Changed:
- 发布作者亲自修改的“一些碎碎念”，内容按作者原文，未再改动

Why: 用户要求上传修改后的版本。

Validation: `./scripts/validate-mkdocs.sh` 通过；页面扫描未发现姓名、学号、手机号、邮箱或本机路径。

## 2026-11-06 — PDF 提速、文案和友站借鉴

Scope: `docs/javascripts/site.js`、`docs/stylesheets/`、`docs/changelog.md`、`docs/_includes/site_stats.py`、各栏目页、`docs/major/foundation/energy-environment/index.md`、`mkdocs.yml`、`requirements.txt`、`CLAUDE.md`

Changed:
- PDF 改由 jsDelivr 提供，预览上方加图片模式提示，单页图片按需加载
- 改写首页、关于页和各栏目的描述，修正与实际内容不符的说法；流体力学正文不动
- 能环概增加项目过程和给学弟学妹的建议，组员使用外号
- 新增更新记录页和首页站点统计；图片可点击放大；改用霞鹜文楷屏幕版，移除未使用的 Noto Serif SC；开启中英文自动间距

Why: 用户反馈 PDF 预览打不开、描述 AI 味重、能环概太官方，并要求继续借鉴友站。实测 GitHub Pages 下载约 100 KB/s，jsDelivr 约 660 KB/s。

Validation: `./scripts/validate-mkdocs.sh` 通过；Chrome 实测站内嵌入 jsDelivr PDF 能进入查看器，图片放大和站点统计正常；9 份 PDF 经 CDN 分段请求成功。Playwright 截图拍不到 PDF 插件内容，未目视确认页面渲染。

## 2026-11-06 — 能环概：PDF 阅读页、源码包和报告清理

Scope: `docs/major/foundation/energy-environment/`、`docs/index.md`、`docs/stylesheets/extra.css`、`mkdocs.yml`

Changed:
- 删除首页题词后的闲章
- 设计说明书和课程论文改用站内 PDF 页面模板，提供 PDF 预览、下载和图片模式；课程页去掉新窗口链接
- 设计说明书删去复现方法附录和正文里的本地路径说明，共 47 页；公开版作者栏不含成员信息
- 新增脱敏后的敦煌项目源码包

Why: 用户反馈 PDF 打不开、不需要闲章和本地路径说明，并要求放出源码。

Validation: `./scripts/validate-mkdocs.sh` 通过；PDF 和源码包扫描未发现姓名、学号、电话、本机路径或密钥；源码包内 `tests.test_balance` 通过。未能复现用户的 PDF 打不开现象，改法基于链接方式的差异判断。

## 2026-11-06 — 能源与环境系统工程概论、中文搜索和细节打磨

Scope: `docs/major/foundation/energy-environment/`、`docs/major/foundation/index.md`、`docs/index.md`、`docs/javascripts/`、`docs/stylesheets/extra.css`、`overrides/404.html`、`mkdocs.yml`、`requirements.txt`、`CLAUDE.md`、`.claude/commands/notes-guide.md`

Changed:
- 新增能源与环境系统工程概论页面：敦煌离网生态监测站设计说明书、海报、答辩 PPT、交互网页，以及游泳馆 PVT 课程论文
- 公开文件去掉成员姓名、学号、电话和邮箱，正文不变；不收录课件、文献 PDF 和代码
- 安装 `jieba` 并修改搜索分隔符，修复中文搜索；搜索结果里的公式改为渲染显示
- 修复 MathJax 首次加载报错；公式横滑提示改用 `ResizeObserver` 重新判断
- 补 `site_url`，404 页在深层路径下也能加载资源；`mkdocs serve` 地址因此带 `/notes/`
- 推荐阅读加入工程流体力学；首页增加流函数小注和闲章；长文增加朱砂阅读进度线；404 页改为驻点主题
- `notes-guide.md` 增加公开前隐私检查

Why: 用户要求解决遗留问题、让站点“骚气但低调”、把流体力学放进推荐阅读，并收录能环概的重要报告。

Validation: `./scripts/validate-mkdocs.sh` 通过；`pdftotext` 和全站文本扫描未发现姓名、学号、电话；说明书与原版对比只有作者栏不同。Chrome 实测中文搜索和公式渲染；Playwright WebKit 模拟 iPhone 13 和桌面 Safari。机器没有 Xcode，未在 iOS 模拟器或真机上测试。检测器补齐依赖后 16 条提示，已修页脚小字，其余属于主题内部或有意的宣纸底色。

## 2026-11-06 — 全站配色、首页动效和友链

Scope: `docs/stylesheets/extra.css`、`docs/index.md`、`docs/friends.md`、`docs/_includes/friends.html`、`docs/javascripts/mathjax.js`、`docs/javascripts/site.js`、`overrides/partials/comments.html`、`mkdocs.yml`、`CLAUDE.md`

Changed:
- 全站配色改为宣纸与矿物颜料，浅色、深色分别配色；`primary`、`accent` 改为 `custom`
- 红队测试 15 条中修复配色和交互问题：提示框与折叠框语义色、手机抽屉图标、深色按钮、深色图片、搜索建议重影、焦点环、考情标签权重、代码行号、导航状态
- Giscus 评论改为跟随站内深浅色切换
- 放不下的公式由脚本标记，边缘显示阴影提示
- 导航箭头改用边框绘制，并去掉主题的圆形 hover 底
- 首页加入流线绘入动画和按势流速度运动的示踪点，首屏增加入口行；动效遵守减弱动效设置，长文页不加入场动画
- 新增 GZTime's Blog、咸鱼暄的代码空间；友链改为印章卡片，友链页和首页共用 `docs/_includes/friends.html`，导航移到首页之后
- 页面标题下显示字数和预计阅读时长

Why: 用户要求提升配色和配图质感、解释导航小圆球、借鉴三个站的动效和写法，并让友链更显眼。

Validation: `./scripts/validate-mkdocs.sh` 通过；Playwright 实测 1280 和 375 宽度、浅色和深色、动画完成状态、减弱动效和页面横向溢出。未在 iOS Safari 真机上测试。检测器因缺依赖退回正则模式，结果不完整。

## 2026-11-06 — 流体力学：标题考情标签和排版优化

Scope: `docs/major/foundation/fluid-mechanics/index.md`、`docs/stylesheets/extra.css`、`.claude/commands/notes-guide.md`、`CLAUDE.md`

Changed:
- 71 个正文标题下新增考试可能性、重要程度、掌握程度标签，不考的标题变灰
- 新增标签说明；章节概览增加考试可能性和重要程度两列
- 页面顺序改为章节概览、考前指南、公式速查、手写讲义、回忆卷，考前内容排到最前
- 全站 H2–H4 增加层级间距，H2 加分隔线；图注统一样式；手机上过宽的公式改为框内滑动，不再被裁切
- 约定文档补充考情标签写法

Why: 用户要求在正文标题标注考试可能性、重要程度和掌握程度，并整体优化排版

Validation: `./scripts/validate-mkdocs.sh` 通过，内部链接无断链；浏览器检查桌面 1280 宽和手机 375 宽，手机无页面横向溢出，行内公式无裁切

## 2026-11-05 — 流体力学：新增局部损失详解例题

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第四章）

Changed:
- 局部损失一节新增三道逐步详解例题：喷向大气、两水箱之间、突然扩大的串联管路
- 新增喷向大气与进入大容器的对比表
- 习题 6-35、6-38、6-25、6-17 改为逐步解答

Why: 用户反馈原解答步骤太略，看不懂；局部损失可能在网课中漏看

Validation: 全部数值用脚本验算；`./scripts/validate-mkdocs.sh` 通过，检查公式和内部链接

## 2026-11-05 — 流体力学：新增流量类补充习题

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第四章）

Changed:
- 新增习题 6-35、6-38、6-25、6-17 的完整解答
- 管路练习顺序加入这组习题
- 标注 6-38 书上喉部流速疑似印刷错误

Why: 用户提供四道管内流动习题和 6-17 的原图，要求放进讲义

Validation: 四题数值用脚本验算；`./scripts/validate-mkdocs.sh` 通过，检查公式和内部链接

## 2026-11-05 — 流体力学：新增两道 Π 定理作业题

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第五章、考前指南链接）

Changed:
- 第五章新增「$\Pi$ 定理作业题」：球的运动阻力、圆球沉降速度，题号标明为老版本书
- 优先级表的作业说明改为链接到这两题

Why: 范老师说考试里会有类似题，用户要求放进讲义

Validation: `./scripts/validate-mkdocs.sh` 通过，检查公式和内部链接；6-6 的结论式在用户照片里未拍全，表达式为自行推出

## 2026-11-05 — 流体力学：按全部课程字幕校正重点

Scope: `docs/major/foundation/fluid-mechanics/index.md`（考前指南、公式速查、第一、三、四章标注和填空速记）

Changed:
- $\Pi$ 定理上调为很可能有一题，加入证明题清单第一组和计算题优先项
- 哈根–泊肃叶公式改为要记住（俞老师 10 月 22 日说必考），修正此前“不用死背”的说法
- 边界层确认不考；新增混合长度、对数律、黏性底层厚度公式、相似准则为不考或不用背
- 填空速记补充文丘里管写法、水的运动黏度量级、$h_f$ 与 $V$ 的关系

Why: 用户提供 9 节课字幕，要求分析重点；边界层是否考由用户确认

Validation: 关键句回到字幕和时间戳核对；`./scripts/validate-mkdocs.sh` 通过，检查内部链接和新增公式

## 2026-11-05 — 流体力学：按最后两节课更新考试范围

Scope: `docs/major/foundation/fluid-mechanics/index.md`（课程信息、考前指南、公式速查、第一、三、四章标注）

Changed:
- 题型改为填空 10 题 40 分（每题 2 空）、证明 2 题、问答 2 题、计算 2 题
- 重写优先级表，新增「概念翻译」和明确不考清单
- 证明题清单调整：两平板降为看懂，极坐标移出
- 迭代法、水力直径、边界层、环路管网、极坐标等章节加「本次不考」提示，填空速记同步标注

Why: 用户提供 11-03、11-05 两节课字幕；俞老师 11-03 更新题型并划定不考内容

Validation: 关键句回到带时间戳的字幕核对；`./scripts/validate-mkdocs.sh` 通过；检查新增内容的公式与内部链接

## 2026-11-05 — 流体力学：重做散度动画

Scope: `docs/major/foundation/fluid-mechanics/videos/divergence-explained.mp4`、`imgs/divergence-video-poster.jpg`、`index.md`（第三章说明文字）

Changed:
- 动画用 Manim 重做，1080p 60 帧，约 3 分 40 秒：方块谜题、拆符号、一维拉伸、面积小角略去、五种流动、不可压缩与收缩管、$\nabla\cdot\boldsymbol V$ 和 $\boldsymbol V\cdot\nabla$ 的区别
- 配音改为 Fish Audio S2 Pro 英文配音，配中英字幕和术语翻译
- 视频与封面地址加版本参数，避免浏览器继续用缓存的旧视频
- 制作流程提炼为全局 skill `3b1b-explainer-video`，环境和模型装在 `~/.local/share/explainer-video`，不在本仓库

Why: 用户要求散度动画达到伯努利新版的 3b1b 标准

Validation: 词级对齐无不符，听写比对 4 段标记均为写法差异，各场景时长误差 ≤ 0.01 秒，成片逐场景抽帧检查；`./scripts/validate-mkdocs.sh` 通过。声音本身未人工试听

## 2026-11-05 — 流体力学：重写散度讲解

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第三章「散度：动画讲解与证明」）

Changed:
- 散度讲解改为四步：拆开符号、看每一项的拉伸率、三个方向相加、代入速度场
- 新增剪切流为何散度为零、与 $V_1A_1=V_2A_2$ 的联系，以及 $\nabla\cdot\boldsymbol V$、$\boldsymbol V\cdot\nabla$、$\nabla p$ 对照表

Why: 用户问倒三角加 V 到底是什么意思，要求散度部分按同样的讲法重做

Validation: `./scripts/validate-mkdocs.sh` 通过；散度小节输出 HTML 无裸 `$`，警告框内表格正常渲染

## 2026-11-05 — 流体力学：替换伯努利推导动画

Scope: `docs/major/foundation/fluid-mechanics/videos/bernoulli-derivation.mp4`、`imgs/bernoulli-video-poster.jpg`、`index.md`（第三章说明文字）

Changed:
- 动画改用 Manim 重做：新增开头谜题和结尾能量条，公式连续变形，黑底 60 帧
- 配音改为 Fish Audio S2 Pro 英文配音，配中英字幕和术语翻译
- 视频与封面地址加版本参数，避免浏览器继续用缓存的旧视频

Why: 用户要求更接近 3b1b 的讲解手法，并换用开源声音模型；个人非商用笔记站

Validation: `./scripts/validate-mkdocs.sh` 通过；视频 287.95 s，H.264 + AAC，1080p 60 帧；35 段配音语音识别回查无标记；10 个场景时长误差不超过 0.02 s

## 2026-11-05 — 流体力学：按复习课调整考点优先级

Scope: `docs/major/foundation/fluid-mechanics/index.md`（考前指南、公式速查、第二至四章标注）

Changed:
- 新增「复习课划的重点」表；证明题清单重排为三组；计算题预测改为以管路求流量和伯努利 + 连续性为主
- 新增物质导数必考卡片和管路流量题提示
- 标注莫迪图不考、哈根–泊肃叶公式不用死背、静力学第五到八节看看就行、动量淡化、极坐标题看懂即可

Why: 用户提供 2026-11-05 复习课笔记和课后答疑内容，确认后要求调整

Validation: `./scripts/validate-mkdocs.sh` 通过；输出 HTML 无裸 `$`，页内锚点无断链

## 2026-11-05 — 流体力学：新增伯努利推导动画和复习课版证明

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第三章伯努利方程、欧拉方程）、`videos/bernoulli-derivation.mp4`、`imgs/bernoulli-video-poster.jpg`

Changed:
- 新增配音动画，讲清沿流线取微元、压强项泰勒展开、重力投影 $\cos\theta$ 和五个条件
- 新增复习课版证明卡片，保留手写稿版并改名「流管动量方程」；说明两版 $\theta$ 取法不同
- 欧拉方程证明加指向说明的链接

Why: 用户看不懂压强项和重力投影，老师复习课要求这段推导必须走一遍

Validation: `./scripts/validate-mkdocs.sh` 通过；新增段落无裸 `$`，admonition 标题公式正常，旧锚点 `#proof-bernoulli` 保留；视频 357.75 s，H.264 + AAC，32 段配音起点与画面节拍误差不超过 0.04 s

## 2026-11-04 — 流体力学：修复手写回忆卷原图打不开

Scope: `docs/major/foundation/fluid-mechanics/index.md`（甲Ⅰ手写回忆卷）

Changed:
- `<details>` 内的 Markdown 图片语法改为 `<img>`。原写法在 raw HTML 块内不被转换，页面只显示 `![...](...)` 文字，图片文件本身一直正常发布

Why: CC98 读者反馈回忆卷图片打不开

Note: raw HTML 块（如 `<details>`）内不要写 Markdown 语法，用 HTML 标签，或给标签加 `markdown` 属性

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；全站输出 HTML 未发现残留的 Markdown 图片语法；浏览器展开后图片加载正常（1439×1919）

## 2026-11-04 — 流体力学：新增第三、四章作业例题卡片

Scope: `docs/major/foundation/fluid-mechanics/index.md`（新增「第三章作业例题」「第四章作业例题」）

Changed:
- 第三章新增作业 4-13、4-15、4-18、4-30、4-34 卡片（4-34 标注提纲外）
- 第四章新增作业 6-7、6-9、6-14 卡片；6-14 注明书后答案单位有误

Why: 用户提供作业，要求整理进笔记

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`、无断链；各题数值已重算核对

## 2026-11-04 — 流体力学：强调伯努利方程的压强基准

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第三章伯努利应用、第三章填空速记）

Changed:
- 「伯努利计算题四步」后新增警示框：表压与绝对压强都可用但两端须一致，分情形对照表，混用的后果和答题写法
- 第三章填空速记补一条

Why: 用户认为此点重要，要求写入笔记

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`、无断链

## 2026-11-04 — 流体力学：补充总流伯努利方程的适用条件

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第四章黏性伯努利方程、公式速查、第四章填空速记）

Changed:
- 新增总流的含义、动能修正系数 $\alpha$ 的来历及定义式
- 新增适用条件提示框（定常、不可压缩、质量力只有重力、缓变流断面、$\alpha$ 取值）和方程意义；说明缓变流对选断面的要求
- 公式速查第四章和第四章填空速记同步补充

Why: 用户要求把课件上的适用条件加入笔记

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`、无断链

## 2026-11-04 — 流体力学：补充水头的几何意义与叫法差异

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第三章伯努利方程、第三章填空速记）

Changed:
- 三个水头表增加「几何意义」列；说明水头单位为米的原因，以及能量形式与水头形式的区别
- 新增警示框：课件教材把 $p/\rho g$ 称测压管水头，手写稿把 $z+p/\rho g$ 称测压管水头，给出答题写法
- 新增有旋与无旋流动的总水头说明；第三章填空速记补一条

Why: 用户看到课件叫法与笔记不一致，要求补入

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`、无断链

## 2026-11-04 — 流体力学：新增散度配音动画、证明题与练习

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第三章、证明题清单、提纲对照表、公式速查、第五章标题）、`docs/major/foundation/fluid-mechanics/videos/divergence-explained.mp4`（新增，约 12.6 MB）、`docs/major/foundation/fluid-mechanics/imgs/divergence-video-poster.jpg`（新增）

Changed:
- 第三章新增「散度：动画讲解与证明」：内嵌 149 秒配音视频、五种流动对照表、证明题（散度 = 相对体积变化率，并推出不可压缩时 $\nabla\cdot\boldsymbol V=0$）、速度场判断练习
- 散度提示框、证明题清单、提纲对照表、公式速查第三章加入链接或条目
- 第五章标题 `$\Pi$ 定理` 改为 `Π 定理`，修复右侧目录显示 `\(\Pi\)` 的问题
- 新建 `videos/` 目录存放页面内嵌视频；`index.md` 页面的 `<video>` 用相对路径 `videos/文件.mp4`

Why: 用户看不懂散度，要求做视频辅助理解、配音，并放入笔记

Note: 视频用 matplotlib 画帧、macOS `say`（Tingting）生成旁白、Swift AVFoundation 编码合成，未下载新依赖；旁白与静音先拼成一条连续音轨再合入，避免依赖 mp4 编辑表导致部分浏览器音画错位

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`、无断链；解码成片逐幕核对旁白起止时间；浏览器中视频可播放（149.5 s，1280×720，音频解码正常），公式无 merror

## 2026-11-03 — 流体力学：精简文末资料说明

Scope: `docs/major/foundation/fluid-mechanics/index.md`（「资料说明」节）

Changed:
- 资料说明只保留到「平面压力部分参考了惯性矩课件。」，删去作业照片、课件截图、自拟题和回忆卷来源的说明

Why: 用户要求

Validation: `./scripts/validate-mkdocs.sh` 构建通过

## 2026-11-03 — 流体力学：角速度统一用小写 ω

Scope: `docs/major/foundation/fluid-mechanics/index.md`

Changed:
- 旋转容器部分（证明、表压/绝压警示框、体积守恒提示、习题 3-19、公式速查、填空速记）中的 $\Omega$ 全部改为 $\omega$，与第一章转轴、圆盘和各习题一致；符号表合并为一行「$\omega$ 角速度」

Why: 用户反映大写 Ω 表示角速度太抽象，全页统一用小写

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`；源文件中无 `\Omega` 残留

## 2026-11-03 — 流体力学：新增油水分层旋转容器习题 3-19

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第二章旋转容器、公式速查第二章）、`docs/major/foundation/fluid-mechanics/imgs/rotating-oil-water.svg`（新增）

Changed:
- 习题 3-17 后新增可折叠例题卡片 3-19：物理图景、分界面为何是抛物面（等压面形状与密度无关）、油体积守恒求 $r_1$、求临界转速、从小孔基准沿同种液体逐段推出四点计示压强（分步公式 + 结果表），附分界面压强相等的验算和易错点
- 新增油水分层旋转容器示意图 SVG
- 公式速查第二章补「等压面形状与密度无关」一行

Why: 用户要求把该题收进笔记

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`；浏览器中卡片展开后公式无 merror，示意图与提示框正常

## 2026-11-03 — 流体力学：强调旋转液体压强的表压与绝对压强

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第二章旋转容器、习题 3-17、公式速查、第二章填空速记）

Changed:
- 旋转液面证明后新增警示框：$p_0$ 决定结果是表压还是绝压；四种情形对照表（开口取 $p_a$ / 取 0、密闭有气体、充满无自由液面）；何时用表压（计示压强、外侧为大气的壁面受力）、何时必须用绝压（汽化判断、气体状态方程、外侧非大气）
- 习题 3-17 第①步注明「计示压强 = 表压」，以及取绝压时常数为 $p_a$
- 公式速查第二章、第二章填空速记各补一条

Why: 用户指出旋转液体压强公式的表压 / 绝压容易混淆，需要强调

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`

## 2026-11-03 — 流体力学：习题 3-17 补充积分面与压力体解释

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第二章习题 3-17 卡片）

Changed:
- 第③步后新增提示框：车轮上表面即上箱内表面（型腔顶面）；侧壁、分型面以下为何不产生向上的力；台阶状顶面需分段积分
- 积分结果后新增提示框：被积高度即到旋转抛物面（假想自由液面）的距离，$F_p$ 等于压力体液重，链接第二章曲面总压力

Why: 用户问为什么在车轮上表面而不是上箱内表面积分

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；卡片内无裸 `$`，两个提示框正常嵌套

## 2026-11-03 — 流体力学：开头新增分章公式速查表；习题 3-17 讲清积分

Scope: `docs/major/foundation/fluid-mechanics/index.md`、`docs/major/foundation/fluid-mechanics/imgs/rotating-lid-ring.svg`（新增）

Changed:
- 页首新增「公式速查」：参照工程热力学页的速查写法，用标签页分为符号 / 第一至五章 / 附录，每章按主题分组，表格列「公式｜条件 / 说明｜详见」，链接到正文推导或例题
- 原「符号速查」并入速查表的「符号」页（补充分组和 $\mu$ 作流量系数的歧义说明）；删除文末「考前一页纸」（内容已被速查表覆盖）
- 习题 3-17 第④步改写：解释「压强×面积」何时失效（列出三种错误做法的结果），为什么按圆环切分，3 环粗算 865 kN 逼近积分结果 916.5 kN，以及受力 ∝ r³ 的规律；新增圆环微元与 p(r) 分布示意图

Why: 用户看不懂 3-17 为什么要积分；要求每章计算公式速查表放在开头，质量对齐工程热力学页

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`、无断链；浏览器中 7 个标签页正常切换，公式全部渲染（无 merror），例题卡片内嵌提示框与示意图正常显示

## 2026-11-03 — 流体力学：新增离心铸造习题 3-17

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第二章「相对平衡」旋转容器部分）

Changed:
- 在「旋转容器题的体积守恒」提示后新增可折叠例题卡片：教材习题 3-17 离心铸造车轮，含边缘压强、上箱受力分析表、圆环积分求总压力和螺栓群拉力

Why: 用户看讲解视频时没看懂螺栓群 A–A 的受力；视频板书末尾数值有误（705 kN），按教材答案 905 kN 重算

Validation: `./scripts/validate-mkdocs.sh` 构建通过；输出 HTML 无裸 `$`

## 2026-11-03 — 流体力学讲义改写为期末复习版

Scope: `docs/major/foundation/fluid-mechanics/index.md`（整页改写）、`docs/major/foundation/fluid-mechanics/imgs/plane-surface-force.svg`（新增）、`docs/major/foundation/index.md`（入口说明）

Changed:
- 章节按《2026–2027 秋〈工程流体力学〉（甲）Ⅰ期末复习提纲》重排为五章：第四章「黏性流体的管内流动」，第五章「量纲分析与相似原理」；可压缩一维流动提纲未列，移到文末附录
- 新增「考前怎么用这一页」：考试时间与题型分值、证明题清单（10 项，链接到各推导）、提纲 → 本页位置对照表
- 每章统一为「章节概览 → 定义/必背 → 证明题标准写法 → 例题 → 填空速记」，正文改为口语化解释，减少空泛表述
- 按老师手写稿补全推导：静压各向同性（楔形微元）、欧拉平衡方程、平面总压力与压力中心（含惯性积、常用截面 $I_C$ 表）、曲面压力体、旋转液面、连续性方程、欧拉方程、积分动量方程、沿流线伯努利方程及六个条件、皮托管/文丘里/虹吸、圆管层流与哈根–泊肃叶、突扩损失、串联管路流量系数、水击、边界层分离
- 第四章补入课堂 OneNote（6.4–6.8）内容：$\lambda=8\tau_w/\rho V^2$ 的普遍推导、管流三类问题与迭代法（例 6.9、6.11）、水力直径、等效管长、阀门/弯头/突缩/扩压器损失系数、泵功率例题 E6.16、并联例 6.18、三水库问题与管网规律
- 第一章课件窄缝例题从原第四章移回第一章；删除已过期的「第一次课堂测验速查」
- 新增文末「考前一页纸」公式表与易混点
- 新增倾斜平面受压示意图 SVG（据手写稿第 10 页重绘）

Why: 原讲义偏书面、结构按教学指南六章排列，与期末提纲和题型不对应；用户要求「说人话、面向考试」

Note: OneNote `.one` 文件的手写墨迹不能直接读，本次用开源 `one2html`（Rust，`cargo install`，需 `RUSTC_BOOTSTRAP=1`）转成 HTML 后用浏览器渲染截图阅读；Rust 工具链装在 `~/.cargo`

Validation: `./scripts/validate-mkdocs.sh` 通过、无警告；输出 HTML 无裸 `$`、页内锚点无断链；浏览器中 1272 个公式全部由 MathJax 渲染，无 merror

## 2026-11-03 — 流体力学：补全平面静水总压力与压力中心推导

Scope: `docs/major/foundation/fluid-mechanics/index.md`（第二章“平面上的静水总压力”）

Changed:
- 坐标记号统一为课件图 2-17 的 $l$、$l_C$、$l_D$、$I_m$、$I_C$（原为 $s$、$s_c$、$s_{cp}$、$I_G$）
- 补全推导：$h=l\sin\alpha$ → 微元力 → 静矩求总压力 → 对 $Om$ 轴取矩得式 (2-54) $l_D=I_m/(l_C A)$ → 平行移轴得 $l_D=l_C+I_C/(l_C A)$
- 新增竖直矩形闸门 $l_D=2b/3$ 的检验 tip

Why: 课件只给出 (2-54) 的等式链，每一步的来历没有交代

Validation: `./scripts/validate-mkdocs.sh` 构建通过；输出 HTML 中该节无残留裸 `$`

## 2026-10-30 — 修复 PDF 页面链接路径 + 忽略 .DS_Store

Scope: `docs/physics/optics/interference.md`、`docs/physics/optics/geometrical-optics.md`、`docs/major/foundation/engineering-mechanics.md`、`.gitignore`

Changed:
- 光学两页 iframe 由 `src="xxx.pdf"` 改为 `src="../xxx.pdf"`：页面以目录 URL（`.../interference/`）发布，raw HTML 不经 MkDocs 改写，原写法解析到 `.../interference/interference.pdf` 导致 PDF 预览 404
- 工程力学下载按钮 Markdown 链接由 `../engineering-mechanics.pdf` 改为 `engineering-mechanics.pdf`（MkDocs 会自动改写为 `../`），消除构建警告，输出不变
- `.gitignore` 增加 `.DS_Store`

Note: 约定——PDF 页面中 raw HTML（iframe）写 `../文件.pdf`，Markdown 链接写 `文件.pdf`（相对源文件）

Validation: `./scripts/validate-mkdocs.sh` 通过，无警告；三页输出的 iframe/下载链接均为 `../xxx.pdf`

## 2026-10-30 — 迁移到 macOS：更新部署钩子与维护文档路径

Scope: `.claude/settings.local.json`、`.claude/commands/notes-guide.md`、`SKILL.md`、`README.md`、`scripts/validate-mkdocs.sh`（新增）、`CLAUDE.md`（新增）

Changed:
- Stop 钩子由 `cd /d/Unbili` + Windows `mkdocs.exe` 改为 `cd /Users/kaneki/Documents/unbili` + `/Users/kaneki/miniforge3/bin/mkdocs`，自动提交/推送/部署流程保持不变
- `notes-guide.md`、`SKILL.md` 中项目目录、Python、mkdocs、gh 路径改为 macOS 路径
- 新增 `scripts/validate-mkdocs.sh`（与 `.ps1` 等价，输出到 `.tmp_site_validation/`），README/SKILL/notes-guide 改为优先引用；`.ps1` 保留供 Windows 使用
- 新增中文 `CLAUDE.md`，汇总常用命令、部署规则与内容约定

Why:
- 仓库已迁移到 macOS，原钩子第一步 `cd /d/Unbili` 即失败，自动部署实际失效

Validation: `./scripts/validate-mkdocs.sh` 通过（仅既有警告：`engineering-mechanics.md` 中 `../engineering-mechanics.pdf` 链接目标不存在）

## 2026-09-23 — 回忆卷原题移入对应知识点

Completed:
- 将六张甲Ⅰ手写回忆题卡片从集中附录移入第三至六章的对应公式旁
- 顶部仅保留原图与题目索引，每张卡片提供返回原图的入口

Validation:
- MkDocs 临时目录构建，核对章节锚点、卡片位置及页面链接

Files changed:
- `docs/major/foundation/fluid-mechanics/index.md`

## 2026-09-23 — 收录甲Ⅰ手写回忆卷与前三章手写讲义

Completed:
- 收录用户提供的手写原图，制作两道证明题与三组计算题的可展开解析卡片
- 管路题拆成阻力系数及水头损失两张卡片，缺失图形与数值处注明条件
- 修正讲义的资料说明，明确存在一份未注明年份的甲Ⅰ回忆卷
- 收录四份前三章手写 PDF 为核心原稿，并在正文补充气体静压、旋转液面、截面平均流速、文丘里管和皮托管推导

Validation:
- MkDocs 临时目录构建并检查回忆题卡片及原图链接

Files changed:
- `docs/major/foundation/fluid-mechanics/index.md`
- `docs/major/foundation/fluid-mechanics/imgs/fluid-i-recall-undated.png`
- `docs/major/foundation/fluid-mechanics/sources/*.pdf`

## 2026-09-23 — 补齐工流甲Ⅰ帕斯卡定理与例题卡片

Completed:
- 在工程流体力学（甲）Ⅰ讲义前部增加第一次课堂测验速查和目录入口
- 为帕斯卡定理单列章节，补充压强传递、液压机演示题及适用条件
- 按工程热力学的可展开例题格式整理 2026 秋红笔作业题和三道课件窄缝流动题
- 对照甲Ⅰ复习提纲移除甲Ⅱ回忆卷附录、正激波及边界层积分内容；现有甲Ⅰ资料无可核验年份的历年真题

Validation:
- MkDocs 临时目录构建成功；检查帕斯卡、作业及课件例题卡片均在生成页面中

Files changed:
- `docs/major/foundation/fluid-mechanics/index.md`

## 2026-09-23 — 补充圆柱旋转与往复活塞黏性阻力例题

Completed:
- 增加同心圆柱窄环隙旋转例题，推导阻力矩与驱动功率
- 增加往复活塞例题，按给定振幅、频率和油液参数计算周期平均摩擦功率
- 为两种流动新增中文示意图，并说明薄隙线性速度分布与忽略端面效应的假设

Validation:
- MkDocs 临时目录构建成功；平均功率复算为约 128.6 W，与讲义取整值 129 W 一致

Files changed:
- `docs/major/foundation/fluid-mechanics/index.md`
- `docs/major/foundation/fluid-mechanics/imgs/coaxial-cylinder-gap.svg`
- `docs/major/foundation/fluid-mechanics/imgs/reciprocating-piston-gap.svg`

## 2026-09-23 — 补充圆盘窄缝黏性阻力矩例题

Completed:
- 在工程流体力学（甲）Ⅰ讲义的黏性流动章节加入圆盘窄缝转动例题，逐步解释局部速度、切应力、微元环带面积和力矩积分
- 新绘制剖面与环带示意图，并说明单侧盘面、窄缝线性速度分布和边缘效应忽略等适用条件

Validation:
- MkDocs 临时目录构建成功，页面与 SVG 均已生成并发布

Files changed:
- `docs/major/foundation/fluid-mechanics/index.md`
- `docs/major/foundation/fluid-mechanics/imgs/rotating-disk-gap.svg`

## 2026-09-23 — 新增工程流体力学（甲）Ⅰ讲义

Completed:
- 新增六章单页讲义，整理流体性质、静力学、理想流动、黏性流动、可压缩流动与量纲分析
- 加入公式速查、课件原图、典型推导、边界层和正激波例题，以及按课程归属标注的回忆卷考点
- 发布前移除甲Ⅱ专属附录与仅见于甲Ⅱ资料的题目；回忆题解析仅按用户提供的题干线索整理
- 上线校对后进一步移除甲Ⅱ卷的具体数值题，改用明确标注的演示题，并修复升力公式的表格排版
- 在专业基础课索引和站点导航中增加课程入口

Validation:
- `scripts/validate-mkdocs.ps1` 临时目录构建成功；构建输出一条既有工程力学 PDF 相对链接警告，与本次页面无关

Files changed:
- `docs/major/foundation/fluid-mechanics/index.md`
- `docs/major/foundation/fluid-mechanics/imgs/`
- `docs/major/foundation/index.md`
- `mkdocs.yml`


## 2026-07-03 — 工程热力学：修正热力系分类口径

Scope: `docs/major/foundation/thermodynamics/index.md`

Changed:
- 第一章「热力学系统」分类表拆分为物质交换与能量交换两个维度：开口系/闭口系归入物质交换，绝热系/孤立系/简单热力系归入能量交换
- 修正 24-25 春夏真题答案，按题干「能量交换关系」回答绝热系、孤立系、简单热力系，并补充开口系/闭口系属于物质交换分类

Why:
- 原答案把开口系、闭口系与绝热系、孤立系混列，未区分物质交换分类和能量交换分类；用户指出孤立系应放在能量交换口径下，需同步修正笔记与站点


## 2026-06-20 — 修复行内/块级公式渲染 bug（裸 $ 显示）+ 图注改纯文本

Scope: `docs/major/foundation/thermodynamics/index.md`、`docs/math/ode/index.md`、`docs/major/foundation/thermodynamics/imgs/10-clearance-volume.png`

Problem: 多处公式在页面上以源码 `$...$`／`$$...$$` 原样显示。两类根因：
1. **块级公式被挤在文字行之间（缺空行）**：单行 `$$公式$$` 若上一行/下一行不是空行，pymdownx.arithmatex 的块级规则不触发，退而把里层 `$公式$` 当行内转换，外层一对 `$` 残留为裸美元符号（HTML 形如 `$<span class="arithmatex">\(…\)</span>$`）。两条相邻 `$$…$$`（中间无空行）同理被合并、中间留裸 `$$`（ode 页特征方程）。
2. **图注里的行内 `$…$` 不被解析**：figcaption 是 `md_in_html` 的 raw HTML（`markdown="span"`），arithmatex 行内规则在该上下文不生效，`$…$` 原样输出。

Fix:
- 用脚本对 `docs/**/*.md` 中所有「单行 `$$…$$` 但前后缺空行」的块级公式自动补空行（热力学页 39 处、ode 页 3 处）。构建后全站 HTML 裸 `$` 归零（验证：`grep -rF '$<span class=\"arithmatex\"'` 与裸 `$` 计数均为 0），arithmatex span 数不变（1314）
- 第 6/7 批新增的 15 条 figcaption 内的 `$…$` 改为纯文本/Unicode（如 W=Q₁−Q₂、ε=T₂/(T₁−T₂)、T_d<T_w<T、ΔH⁰、μ_J、2ₜ/2ₙ/2ₛ 等），与早期批次「图注用纯文本」的约定一致
- 顺手修正 `10-clearance-volume.png` 顶部残留的幻灯片标题（y0 0.11→0.16 重裁）

Note: 约定补充——**块级公式 `$$…$$` 前后必须留空行**（尤其在 admonition 缩进内容里）；**图注一律用纯文本，不写 `$…$`**

Validation: `scripts/validate-mkdocs.ps1` 通过；全站 HTML 无裸 `$` 残留

## 2026-06-20 — 工程热力学：第三、九章配入原理图（课件配图·第7批，PPTX 章节）

Scope: `docs/major/foundation/thermodynamics/index.md`、`docs/major/foundation/thermodynamics/imgs/`

Workflow: 第三/四/九章课件为 `.pptx`，PyMuPDF 不能直接读取。先用 **PowerPoint COM 自动化**（PowerShell `New-Object -ComObject PowerPoint.Application` → `Presentations.Open` → `SaveAs(pdf, 32)`）批量转成 PDF，再按既有流程渲染裁切。

Changed:
- 第三章（熵与热力学第二定律）从《第三章 熵与热力学第二定律-新.pptx》《第三章 热力系的有效能.pptx》选 4 图：
  - `03-carnot-theorem`（卡诺定理一反证：热机 E vs 可逆热机 R，第二类永动机）→ 卡诺定理 key-point 后
  - `03-reverse-carnot`（逆卡诺循环 Rc 装置图 + 制冷/供暖系数 COP）→ 制冷循环与热泵
  - `03-ts-diagram`（T-s 示热图：δQ=TdS，吸热/绝热/放热三过程）→ 熵的定义
  - `03-exergy-loss`（㶲损失计算思维导图：㶲平衡方程 vs 先求熵产 I=T₀Sg）→ 㶲损与㶲平衡 Gouy-Stodola key-point 后
- 第九章（气体与蒸汽的流动）从《第九章 气体与蒸汽的流动.pptx》选 3 图：
  - `09-nozzle-shapes`（喷管/扩压管 × Ma<1/Ma>1 形状表 + 缩放拉伐尔喷管）→ 喷管形状与流动方向 key-point 后
  - `09-friction-hs`（有摩擦绝热流动 h-s 图，1*→2 理想 / 1*→2′ 实际）→ 有摩擦的实际流动
  - `09-throttle`（绝热节流装置 = 焦耳-汤姆逊实验，上下游 p/T 表）→ 绝热节流
- 仍沿用 `<figure markdown="span">` + 「图源：课程课件」；PNG 保存，局部裁切 clip + Matrix 2.2–4.5

Notes:
- 第四章（热力学一般关系）课件几乎全为公式（吉布斯方程、Maxwell 关系、热系数），与正文已排版的表格/公式重复，无独立原理图可配，本批**跳过第四章**
- ch3 卡诺循环改用「卡诺定理双热机反证图」(p7) 与「逆卡诺单机制冷图」(p17)，二者视觉区分明显，避免相邻小节出现近乎相同的热机方框图
- 分批策略收尾：本批 2 章（第三/九章，PPTX 转 PDF）；**全书 13 章已全部配图完毕**（除第四章无图可配），累计 61 图。剩余仅第四章纯公式章节无需配图

Validation: `scripts/validate-mkdocs.ps1` 通过（1.28s）

## 2026-06-20 — 工程热力学：第七、十、十四章配入原理图（课件配图·第6批）

Scope: `docs/major/foundation/thermodynamics/index.md`、`docs/major/foundation/thermodynamics/imgs/`

Changed:
- 第七章（理想气体混合物与湿空气）从《第7章 理想气体混合物与湿空气-3.pdf》选 3 图：
  - `07-mixture-concept`（单元物质→多元系→湿空气=干空气+水蒸气）→ 一、理想气体混合物开头
  - `07-humid-air-temps`（露点/湿球/绝热饱和在 p-v、T-s 上，$T_d<T_w<T$）→ 四种特征温度 key-point 后
  - `07-hd-chart`（焓湿图 h-d 线簇结构：定d/定h/定t/定φ线，135°）→ 焓湿图（h-d 图）小节
- 第十章（气体的压缩）从《第十章 气体的压缩(1).pdf》选 5 图：
  - `10-piston-indicator`（活塞式压气机示功图，$w_t=\int v\,dp$）→ 单级压缩的理论耗功
  - `10-three-process`（三种压缩过程 p-v、T-s 比较，定温<多变<绝热）→ 定温压缩最省功 key-point 后
  - `10-clearance-volume`（余隙容积 p-v 示功图 1-2-3-4 + 气缸）→ 余隙容积与容积效率
  - `10-multistage-device`（两级压缩中间冷却装置：储气罐/高低压缸/中冷器/冷却水）→ 多级压缩中间冷却开头
  - `10-twostage-saving`（两级 vs 单级 p-v「省功」阴影）→ 最佳增压比 paragraph 后
- 第十四章（化学反应系统的热力学原理）从《第十四章 化学反应系统的热力学原理2026.pdf》选 3 图：
  - `14-hess-law`（盖斯定律途径图 A→C→D→B / A→E→B，$Q_1+Q_2+Q_3=Q_4+Q_5$）→ 盖斯定律 key-point 后
  - `14-adiabatic-flame`（绝热燃烧温度焓-温图，反应物/生成物焓线，$\Delta H^0$、$T_{ad}$）→ 理论燃烧温度
  - `14-equilibrium-criteria`（热力系平衡判据树：熵判据/功势函数判据）→ 反应方向与最大功开头
- 仍沿用 `<figure markdown="span">` + 「图源：课程课件」；本批为局部裁切（clip 取幻灯片中图区），Matrix 2.4–3.8、PNG 保存（线条图无损）

Notes:
- 修正一处页码错位：分级压缩中间冷却装置图实际在第20页（第19页为另一张余隙耗功 p-v，与 clearance 重复，已弃用）
- 干-湿球温度计幻灯片（p18）为带电商水印的产品照，弃用；露点/湿球概念改用 p16 的 p-v、T-s 图
- 幻灯片渲染告警（image masks / shadings 不支持）仅影响缩略拼版，最终裁切由 `page.get_pixmap(clip=...)` 直渲，质量完整
- 分批策略续：本批 3 章（第七/十/十四章，均 PDF）；已配 11 章共 54 图；剩余 PPTX 章节第三/四/九待 PowerPoint 渲染（PyMuPDF 不直接读 pptx）

Validation: `scripts/validate-mkdocs.ps1` 通过（1.40s）

## 2026-06-20 — 工程热力学：第十二、十三章配入原理图（课件配图·第5批）

Scope: `docs/major/foundation/thermodynamics/index.md`、`docs/major/foundation/thermodynamics/imgs/`

Changed:
- 第十二章（气体动力循环）从《第十二章 气体动力循环 2026.pdf》选 6 图：
  - `12-otto-cycle`（定容加热/奥托循环 p-v、T-s）→ 活塞式内燃机理想循环·奥托公式后
  - `12-diesel-cycle`（定压加热/狄塞尔循环 p-v、T-s）→ 狄塞尔公式后
  - `12-dual-cycle`（混合加热/萨巴德循环 p-v、T-s）→ 萨巴德公式后
  - `12-cycle-comparison`（三种循环效率比较·平均温度法）→ 效率比较 tip 后
  - `12-brayton-device`（燃气轮机装置构造/开式布雷顿，压气机-燃烧室-透平）→ 燃气轮机循环开头
  - `12-regeneration-ts`（回热在 T-s 图上的表示）→ 提高热效率措施 note 后
- 第十三章（制冷循环）从《第十三章-制冷循环-2026.pdf》选 6 图：
  - `13-refrigeration-types`（制冷循环分类树）→ 章节概览后
  - `13-reverse-carnot-ts`（逆卡诺循环 T-s 矩形，理论上限）→ 制冷系数与供热系数
  - `13-air-cycle`（空气压缩制冷循环 p-v、T-s）→ 空气压缩制冷循环
  - `13-vapor-device`（蒸气压缩制冷装置流程：压缩机-冷凝器-节流阀-蒸发器）→ 蒸汽压缩制冷循环开头
  - `13-vapor-ts`（蒸气压缩制冷循环 T-s，两相区）→ 四个过程表后
  - `13-throttle-vs-expander`（节流阀 vs 膨胀机对比）→ 为何用节流阀 key-point 后
- 仍沿用 `<figure markdown="span">` + 「图源：课程课件」；渲染裁切 Matrix 2.4、clip ≈0.11–0.965

Notes:
- 幻灯片渲染告警（image masks / shadings 不支持）仅影响三联/校验拼图，最终裁切由 `page.get_pixmap` 直接渲染，质量完整
- 三联拼图页码相对正片有 1–2 页偏移，已用 `verify`（按页直渲）逐一校准后再裁切
- 分批策略续：本批 2 章（第十二、十三章，均 PDF）；已配 8 章（十一/一/二/五/六/八/十二/十三），共 43 图；剩余 PDF 章节第七/十/十四，PPTX 章节第三/四/九待 PowerPoint 渲染

Validation: `scripts/validate-mkdocs.ps1` 通过

## 2026-06-20 — 工程热力学：第六、八章配入原理图（课件配图·第4批）

Scope: `docs/major/foundation/thermodynamics/index.md`、`docs/major/foundation/thermodynamics/imgs/`

Changed:
- 第六章（蒸汽的热力性质）从《第6章 蒸气的热力性质-2.pdf》选 6 图：
  - `06-isobaric-generation`（三缸定压发生过程：液体加热→气化→过热）→ 纯物质相变与定压发生过程
  - `06-critical-generation`（p-v 图亚临界/超临界定压发生）→ 纯物质相变与定压发生过程
  - `06-pv-saturation-dome`（p-v 三区两线，饱和液线/饱和气线/临界点）→ 相图与三区两线
  - `06-ts-isotherms`（T-s 等温线群，两相区水平）→ 相图与三区两线
  - `06-mollier-hs`（莫里尔焓熵 h-s 图）→ 水蒸气表与焓熵图
  - `06-pt-phase-diagram`（p-T 相图，三相点/临界点/三区）→ 吉布斯相律
- 第八章（理想气体的热力过程）从《第8章 理想气体的热力过程-3.pdf》选 4 图：
  - `08-polytropic-special-cases`（四基本过程是多变过程特例 n=0/1/γ/∞）→ 多变过程
  - `08-processes-pv-ts`（四基本过程在 p-v、T-s 图上的相对走向）→ 过程走向
  - `08-heat-direction`（p-v、T-s 图上 w/Δu/q 正负分区，吸放热判断）→ 用图判断过程性质
  - `08-process-exercise`（压缩升温放热的终态区域判断练习）→ 例题后、真题前
- 仍沿用 `<figure markdown="span">` + 「图源：课程课件」；渲染裁切 Matrix 2.4、clip ≈0.11–0.965

Notes:
- 幻灯片渲染告警（image masks / shadings 不支持）仅影响三联/校验拼图，最终裁切由 `page.get_pixmap` 直接渲染，质量完整
- 分批策略续：本批 2 章（第六、八章，均 PDF）；剩余 PDF 章节第七/十/十二/十三/十四，PPTX 章节第三/四/九待 PowerPoint 渲染

Validation: `scripts/validate-mkdocs.ps1` 通过（2.77s）

## 2026-06-19 — 工程热力学：第二、五章配入原理图（课件配图·第3批）

Scope: `docs/major/foundation/thermodynamics/index.md`、`docs/major/foundation/thermodynamics/imgs/`

Changed:
- 第二章（能量与热力学第一定律）从《第二章 热力学第一定律.pdf》选 6 图：
  - `02-flow-work`（流动功 w=pv 示意）→ 流动功与推进功
  - `02-cycle-internal-energy`（循环 ∮(δQ−δW)=0 → 内能是状态量）→ 闭口系
  - `02-open-system-energy`（控制体能量平衡）→ 开口系能量方程
  - `02-steady-flow`（稳定流动条件 CV）→ 稳定流动能量方程
  - `02-turbine`（透平机械，输出轴功 w=h₁−h₂，例1 p45）→ SFEE 应用
  - `02-technical-work-pv`（技术功 −∫v dp 曲线左侧面积）→ 技术功
- 第五章（气体的热力性质）从《第5章 气体的热力性质-4.pdf》选 4 图：
  - `05-ideal-gas-model`（理想气体分子模型）→ 理想气体模型
  - `05-mean-specific-heat`（真实/平均比热随温度）→ 平均比热容
  - `05-vdw-isotherms`（范德瓦尔斯等温线）、`05-compressibility-chart`（通用压缩因子图）→ 新增小节
- 第五章新增「实际气体状态方程与压缩因子」小节（范德瓦尔斯方程 + 压缩因子 Z + 对比态定律），承接原有「压缩因子」真题，补全此前缺失的实际气体内容
- 仍沿用 `<figure markdown="span">` + 「图源：课程课件」；渲染裁切 Matrix 2.4、clip ≈0.10–0.97

Notes:
- 第二章 p44/p46 为纯文字应用清单，弃用；改用 p45（透平机械示意，输出轴功 w=h₁−h₂>0）契合「绝热 w=h₁−h₂」结论
- 分批策略：本批 2 章（第二、五章），批次间用户 /compact 控制上下文

Validation: `scripts/validate-mkdocs.ps1` 通过（1.19s）

## 2026-06-19 — 工程热力学：第一章配入原理图（课件配图·第2批）

Scope: `docs/major/foundation/thermodynamics/index.md`、`docs/major/foundation/thermodynamics/imgs/`

Changed:
- 配图铺开第 1 章（基本概念）：从《第一章 基本概念和定义.pdf》选 5 图，渲染裁切（Matrix 2.4，clip 0.12–0.97）后插入：
  - `01-system-classification`（闭口/开口系分类）→ 热力学系统
  - `01-state-coordinates`（状态参数坐标图）→ 热力学状态与平衡态
  - `01-quasistatic-process`（准静态过程 p-v）→ 热力学过程
  - `01-heat-ts`（热量 T-s 面积）、`01-volume-work`（膨胀功 p-v 面积）→ 热量与功
- 仍用 `<figure markdown="span">` + 「图源：课程课件」

Notes:
- 该章为概念章，本批 5 图（系统/状态/过程/功/热），无清晰的表压-绝压条形图故未收
- 分批策略：本章为一批，批次间用户 /compact 控制上下文；validation 通过（1.02s）

## 2026-06-19 — 工程热力学：第四章补全 u/h/s 全微分表达式

Scope: `docs/major/foundation/thermodynamics/index.md`

Changed:
- 第四章原「熵的一般微分表达式」只有 $\mathrm{d}s$ 两式，遗漏了 $\mathrm{d}u$、$\mathrm{d}h$ 的全微分表达式（用户指出且非常重要）
- 改名为「热力学能、焓、熵的全微分表达式」，补全三组式子并给出经 Maxwell 关系的推导中间步：
  - $\mathrm{d}u = c_v\mathrm{d}T + [T(\partial p/\partial T)_v - p]\mathrm{d}v$
  - $\mathrm{d}h = c_p\mathrm{d}T - [T(\partial v/\partial T)_p - v]\mathrm{d}p$
  - $\mathrm{d}s$ 两式（保留）
- 新增 key-point 说明其意义（把不可测的 u/h/s 变化化为可测 $c_v,c_p,pvT$ 积分；理想气体退化、实际气体代状态方程）

Why:
- 这组式子是「热力学一般关系」的核心结论，是实际气体状态变化量计算的出发点；参考 czy1101kksk.github.io 第四章口径

Validation: `scripts/validate-mkdocs.ps1` 通过（1.10s）

## 2026-06-19 — 工程热力学：第十一章配入原理图（课件配图·试点）

Scope: `docs/major/foundation/thermodynamics/index.md`、新增 `docs/major/foundation/thermodynamics/imgs/`

Changed:
- 课件配图功能**试点章节**：第十一章 蒸汽动力循环，从课程课件《第十一章 蒸汽动力循环-2026.pdf》(71 页) 选取 6 张原理图，渲染裁切（去标题带/页码条，PyMuPDF Matrix 2.4，clip 0.13–0.94）后插入对应小节：
  - `11-carnot-steam-ts`（蒸汽卡诺循环 T-s）→ 为什么不用蒸汽卡诺循环
  - `11-rankine-plant-schematic`（朗肯装置示意图）、`11-rankine-ts-process`（朗肯 T-s 分过程）→ 朗肯循环
  - `11-initial-temp-effect`（初温对效率影响）→ 提高效率途径
  - `11-reheat-cycle`（再热装置图+T-s）、`11-regenerative-cycle`（回热 T-s）→ 再热与回热
- 采用 Material `<figure markdown="span">` + `<figcaption>`，每图标注「图源：课程课件」（attr_list + md_in_html 已启用）

Why:
- 用户反馈原理部分需配图辅助理解；课件（用户上课所用，2026-06-18 下载于 `Downloads/工程热力学（甲）/`）图源贴合教学
- 先做单章试点验证版式/密度/裁切风格，确认后再铺开到其他章

Notes:
- 课件图多为 wmf/emf 矢量，故采用「整页渲染 + 裁切」而非抽取嵌入图；3 个仅 pptx 的章节（3/4/9）后续需 PowerPoint 渲染
- Validation: `scripts/validate-mkdocs.ps1` 通过（0.98s），6 图均已构建进站点

## 2026-06-19 — 回退浅色模式对比度改动（git revert）

Scope: `docs/stylesheets/extra.css`

Changed:
- 按用户要求 `git revert` 掉本日「提升浅色模式对比度」提交（52aba6a），`extra.css` 恢复到改动前配色（正文 `rgba(22,44,72,.82)`、次要 `.56`、背景 `#f5f9ff`、链接 `accent--light`）
- 重新 `gh-deploy --force` 同步线上站点

Why:
- 用户选择回退该视觉改动；如后续需要可重新做更克制的对比度微调（非整段回退）

## 2026-06-19 — 工程热力学：整合历年题册，各章新增「真题精选」

Scope: `docs/major/foundation/thermodynamics/index.md`

Changed:
- 依据浙大能源工程学院《工程热力学习题册》（2024-2025 第二学期，41 页历年简答+计算题，含 24-25/23-24/22-23/20-21/19-20/19/17 春夏及模拟题）整合「可取部分」
- 全 14 章每章末尾新增 `### 真题精选` 子节，共 66 个 `??? question` 折叠块（简答 + 计算，标题标注学期来源，与既有 `??? example` 例题区分）
- 取舍原则：保留有真实题干的简答与完整数值计算题；合并去重（盖斯定律 4→1、干/湿球/露点三温比较、蒸汽 vs 空气制冷 2→1 等）；删除 3 道「参数同百度文库/类似例 9-1」占位题，但把其通用方法救回为 `!!! tip`（喷管计算通用步骤、回热器两种形式与乏汽干度）；附录 A 物理常数未收（笔记已有符号速查）
- 顶部「章节概览」与「如何使用本页」说明同步更新，加入真题精选指引
- 题册第 1/16 章（绪论、热力循环工程应用）无考题，对应笔记无新增

Why:
- 该课程考核为约 8 道简答 + 3 道计算大题，历年题是高价值备考素材；按章就近放置便于「学完即自测」
- 标题保持纯文本（沿用本日早些时候的修复约定），避免侧栏目录显示 LaTeX 源码

Validation: `scripts/validate-mkdocs.ps1` 通过（0.97s，仅有与本次无关的 engineering-mechanics.pdf 链接旧告警）

## 2026-06-19 — 工程热力学：标题内 LaTeX 改为纯文本（修复侧栏目录乱码）

Scope: `docs/major/foundation/thermodynamics/index.md`

Changed:
- 将 7 处标题中的 `$...$` 行内公式改为纯文本，避免 MathJax 不处理侧栏 TOC 导致显示 `\(c_v\)` 等源码：定容比热容 c_v、定压比热容 c_p、体膨胀系数 α_v、等温压缩率 κ_T、焦汤系数 μ_J、焓湿图（h-d 图）、p-v 图与 T-s 图上的过程走向

Why:
- 侧栏目录（TOC）不经过 MathJax 渲染，标题里的 LaTeX 会原样显示源码，影响阅读
- 已全仓 grep，确认仅此文件存在标题内公式

## 2026-06-19 — 工程热力学：新增㶲/有效能专节 + 后半章节细节补充

Scope: `docs/major/foundation/thermodynamics/index.md`

Changed:
- 第三章末新增「能量的品位与㶲（有效能）」专节：能量品位三分类、㶲/火无定义、热量㶲（卡诺因子）、闭口系㶲与稳流焓㶲、Gouy–Stodola 㶲损定理（$I = T_0 S_g$）、㶲平衡方程、㶲效率，并附例题 3-2（定容升温的㶲分析：直接加热 vs 可逆热泵）
- 「符号速查」增补有效能符号组：$E_x$、$E_{x,Q}$、$I$、$\eta_{ex}$
- 「章节概览」第三章标题更新为「熵与热力学第二定律（含㶲/有效能分析）」
- 第 9 章补充滞止参数、有摩擦的实际流动；第 11 章补充循环评价指标（汽耗率/循环功比/相对内效率）；第 12 章补充空气标准假设五条；第 13 章新增例题 13-2（空气压缩制冷循环，增压比影响）；第 14 章补充理论燃烧温度、反应方向与最大功判据、热力学第三定律（奈斯特定理），并与第三章㶲概念呼应

Why:
- 㶲分析是工程热力学第二定律的核心应用、能源系统节能的关键视角，原笔记缺该专节
- 后半计算章节补充评价指标与判据，降低阅读与做题门槛

Verified:
- `scripts/validate-mkdocs.ps1` 非破坏式构建（待运行确认）

## 2026-06-18 — 工程热力学第 6–14 章补全 + 仓库参考资料归位

Scope: `docs/major/foundation/thermodynamics/index.md`、`docs/major/foundation/index.md`、新增 `references/` 目录

Changed（内容）:
- 补全工程热力学第 6–14 章（原为「施工中」存根），延续 1–5 章单页滚动风格：每章 `!!! info "章节概览"` 开篇 + `###/####` 概念小节（`definition`/`key-point`/`tip`/`note`）+ 折叠式 `??? example` 典型例题
  - 6 蒸汽性质（相图/干度/克劳修斯-克拉贝龙/吉布斯相律）、7 混合物与湿空气（分压/φ/d/h-d 图）、8 理想气体热力过程（多变过程）、9 流动（声速/马赫数/喷管/临界压力比/节流）、10 压缩（定温最省功/余隙/多级中冷）、11 蒸汽动力循环（朗肯/再热/回热）、12 气体动力循环（Otto/Diesel/混合/Brayton）、13 制冷循环（逆卡诺/蒸汽压缩 COP）、14 化学反应（反应热/Hess/Kirchhoff/化学平衡/第三定律）
- 更新「章节概览」表：6–14 全部 ✅，移除施工中 warning，新增使用提示
- 「符号速查」增补蒸汽/混合物/循环新符号（x、v'/v''、r、g_i/x_i、φ、d、t_d/t_w、n、c_n、a/Ma、ν_cr、ε(压缩比)、ρ/λ、π、ΔH_f°、K_p），并标注 ε 与 p_v 的上下文歧义
- `foundation/index.md` 课程说明由「第6-14章施工中」改为「全 14 章完整」

Changed（仓库整理）:
- 新建 `references/`（位于 `docs/` 之外，**不发布到站点**），按科目归类散落的参考资料：
  - `references/math-ode/`：5 个《常微分方程》PDF + `ODEnotes_beamer-xxu-2026.pdf`
  - `references/thermodynamics/`：何雅玲《工程热力学精要分析及典型题精解》PDF（已重命名为简洁文件名）
  - `references/misc/`：4 个无引用的哈希命名 PNG
  - 新增 `references/README.md` 说明归档约定
- 这些文件原散落在 `docs/` 根目录、会被构建发布（含完整教材 PDF，有版权风险），现移出 `docs/`

Why:
- 第 6–14 章为课程后半与计算重点（蒸汽、湿空气、循环），补全后全书完整可用
- 参考源 PDF 为扫描版（无文本层），例题采用对应题型的代表性标准值并标注「查表得」，重在展示解题方法
- 参考资料移出 `docs/` 既避免公开发布受版权保护的完整教材，又消除 `docs/` 根目录杂乱

Verified:
- `scripts/validate-mkdocs.ps1` 非破坏式构建成功（1.04s），热力学页无警告
- 例题数值已逐一手算复核

Files changed:
- `docs/major/foundation/thermodynamics/index.md`
- `docs/major/foundation/index.md`
- `references/`（新增，含 README）
- `MAINTENANCE_LOG.md`

---

## 2026-04-22 - ODE 第三章特殊系数法拆分与 3.4~3.6 口径统一

Scope: `docs/math/ode/index.md`

Changed:
- 第三章方法总览表更新：把“某些特殊系数可化为常系数”从原 Liouville（刘维尔）公式附近单独拆成新 `§3.5`
- 原 `§3.5` 常数变易法顺延为 `§3.6`
- `§3.4` 改为“设 `y=uy_1` 降阶”口径，补出 Liouville（刘维尔）公式的推导步骤
- 新增 `§3.5` 特殊系数法的板书式推导与例题 `4y'' + 4xy' + (x^2+1)y = 0`
- `§3.6` 常数变易法改成“先列关于 `u_1',u_2'` 的方程组，再直接消元”口径，并新增一题课堂板书风格例题
- 同步重写现有常数变易例题步骤，去掉例题中不必要的 Wronskian（朗斯基）行列式展开；其中 `(x-2)y'' + 2y' - (x-2)y = x^2-2x-2` 的特解改正为 `y^*=-x`

## 2026-04-21 - ODE §1.6 例题 (23-24) 双符号勘误

Scope: `docs/math/ode/index.md`

Fixed:
- 原方程 `(1 + xy)dy` 改为 `(1 − xy)dy`（N 符号错误导致后续推导全部失效）
- 乘以积分因子 μ=y⁻³ 后中间方程 `+ x/y²` 改为 `− x/y²`

验证：N=1−xy → Nx=−y → (Nx−My)/M=(−3y−9xy²)/(y²(1+3xy))=−3/y ✓；μN=(1−xy)/y³=1/y³−x/y²；φ'(y)=1/y³ → φ=−1/(2y²)；通解不变。

## 2026-04-19 - ODE 讲义例题步骤细化

Scope: `docs/math/ode/index.md`

变更：大幅扩充各章例题的推导步骤，降低阅读门槛：

- §1.1 例题：补充偏分式分解过程，展示 $\int\mathrm{d}y/(1-y^2)$ 的完整计算，并说明遗漏解检查
- §1.2 例题：补充分离变量、换元积分、回代 $u=y/x$、代初值的逐步推导
- §1.3：新增完整例题（$y'-2y/x=x^2$，含积分因子推导与初值代入）
- §1.4 例题：展开 $z=y^{1/2}$ 的代换推导、积分因子 $x^{-2}$ 的求法、积分过程及回代
- §1.5 例题：补充特解验证（$a^2-a-2=0$）、代换展开（$u=y-2/x$）、Bernoulli→线性的逐步推导、线性方程求解全程
- §1.8 例题1：补全互换变量后的线性方程完整求解（积分因子 $y^2$、积分、回代）
- §2.1 例题：展开对 $(12x^2-6)e^{-x}$ 的分部积分两步，补充两次积分求 $y$ 的过程
- §2.2 例题1：展开积分因子求解、两次初值代入，给出最终显式解 $y=e^{2(e^x-1)}$
- §3.2 例题1：展开 ${y^*}''$ 的计算，逐项比较 $\cos 2x$、$\sin 2x$ 系数，确定 $A=B=-1/8$

## 2026-04-19 - ODE 笔记 2.x / 3.x 勘误（对照 Savia 第 2、3 讲）

Scope: `docs/math/ode/index.md` 第二章、第三章

Fixed:
- §2.1 例题（20-21）：方程阶数错误，`y'' - y' = 12x²-6` 改为三阶 `y''' - y'' = 12x²-6`；解改为两次积分，答案 `y = -x⁴ - 4x³ - 9x² + C₁eˣ + C₂x + C₃`
- §3.1 例题（23-24 春）：方程系数符号全错，`y⁴+2y'''+3y''+2y'+y=0` 改为 `y⁴-2y'''+3y''-2y'+y=0`；特征根 α 从 -1/2 改为 +1/2；通解由 e^(-x/2) 改为 e^(x/2)

## 2026-04-18 - ODE 笔记 4.x 勘误（对照 Savia 第 4 讲）

Scope:
- `docs/math/ode/index.md` 第四章内容勘误
- 依据 `docs/《常微分方程》第 4 讲  线性微分方程组.pdf` 完整三页

Fixed:
- 4.1 广义特征向量链递推式方向写反：原 `(A-λE)v_{j+1}=v_j` 改为 `(A-λE)v_{j-1}=v_j`，并补全 `(A-λE)^k v_0 = 0` 的种子步骤与链底为普通特征向量的说明
- 4.1 例题（23-24 夏）矩阵符号错：y、z 两行符号原本写反（`-2y-2z / +4y+2z / -5y-3z` → 正确为 `+2y+2z / -4y-2z / +5y+3z`），导致特征向量 $(1,1,0),(1,1,1),(0,1,1)$ 也全错（正确为 $(1,-1,0),(1,-1,1),(0,-1,1)$），通解中 y 应带负号。已重写为 ①写矩阵求特征值 ②逐个求特征向量 ③组合通解 三步完整过程
- 4.2 例题（23-24 夏）题面、初值、基本解矩阵全部按参考原题重写（`x'=2x+y, y'=x+2y-2e^{2t}, x(0)=y(0)=1`），求解展开为 ①②③ 三步

备注：
- 4.2 例题 2 (24-25) 已对照 `C:/Users/KANEKI/Desktop/24-25春学期常微分方程期末卷.pdf` II.2，题面/特征值/特征向量/特解常向量/通解全部一致，无需改
- 4.3 消元法、4.4 二阶化一阶例题在 Savia 第 4 讲与两份期末回忆卷中均无对应题，本次未改
- 4.x 章节至此已与所有可用参考源（Savia 第 4 讲、23-24 夏回忆卷、24-25 春期末卷）完整比对

## 2026-04-16 - Codex first-round repo maintenance

Scope:
- Repository hygiene only
- No note content changes
- No visual/site behavior changes intended

Completed:
- Added a repository-level `README.md`
- Added `.gitignore` for generated/transient local artifacts
- Updated Claude maintenance guidance to match the current collaboration model
- Wrote a Codex memory snapshot for this project

Findings preserved for follow-up:
- `site/` is still tracked in Git and currently produces frequent dirty diffs
- Root-level `_ode*.txt` files are transient extraction outputs from note generation
- `.claude/commands/notes-guide.md` had drifted from the real repository state
- Auto publish on session stop is an intentional owner workflow and must be treated as repository policy

Decisions:
- Do not remove tracked `site/` files in this round, because that is a repository policy change with broad diff impact
- Keep the existing auto-commit/auto-deploy behavior because it is an explicit owner requirement
- Treat `README.md`, this log, and `.claude/commands/notes-guide.md` as the shared maintenance contract for Codex and Claude

Recommended next maintenance round:
- Decide whether `site/` should remain tracked or move fully to build artifacts only
- Add a small scripted validation flow that builds into a disposable directory
- Move PDF/text extraction utilities into a dedicated script directory
- Normalize temporary-workflow docs between human README and Claude guidance

## 2026-04-16 - Codex second-round repo maintenance

Scope:
- Maintenance workflow only
- No note content changes
- No generated-site refresh

Completed:
- Added `scripts/validate-mkdocs.ps1` for disposable MkDocs validation builds
- Documented validation workflow in `README.md`
- Synced Claude guidance nav example with the current repository structure

Why:
- `site/` is tracked, so direct `mkdocs build` is noisy even for routine validation
- The maintenance guide should reflect the actual current nav, including the ODE entry

Follow-up:
- Consider moving more repeatable maintenance actions into `scripts/`
- If `site/` is ever untracked, simplify validation and deployment docs accordingly

Validation result:
- `scripts/validate-mkdocs.ps1` executed successfully with the repository's Python 3.13 path
- Build output was written to `.tmp_site_validation/` and did not require refreshing tracked `site/`

Warnings observed during validation:
- `docs/major/foundation/engineering-mechanics.md` has a PDF link path warning
- `docs/physics/optics/geometrical-optics.md` has a PDF link path warning
- `docs/physics/optics/interference.md` has a PDF link path warning
- `docs/major/foundation/thermodynamics/index.md` has at least one broken same-page anchor
- `docs/major/index.md` and `docs/notes/*` exist but are not included in `nav`

## 2026-04-16 - Codex content maintenance and Claude handoff prep

Scope:
- ODE note quality fixes
- Handoff documentation only
- No repository policy changes

Completed:
- Removed proof-ending `\blacksquare` markers from `docs/math/ode/index.md` to eliminate meaningless black square blocks in the rendered page
- Added a theorem-and-tools overview at the start of ODE section 5 to explain the proof questions' prerequisite machinery
- Preserved the existing section structure while making section 5 easier to study sequentially
- Expanded this maintenance log into a handoff-oriented record for Claude

Files changed in this round:
- `docs/math/ode/index.md`
- `MAINTENANCE_LOG.md`

Reason for the ODE fix:
- The rendered proof section showed visually meaningless black squares at line ends
- Section 5 used several results without a local recap, increasing reading friction

Outstanding maintenance items for Claude:
- Review the three PDF link-path warnings reported by MkDocs validation
- Fix the broken same-page anchor in `docs/major/foundation/thermodynamics/index.md`
- Decide whether `docs/major/index.md` and `docs/notes/*` should enter `nav` or remain intentionally hidden
- Decide whether temporary root files `_ode*.txt` should be moved into a dedicated workspace or scripted pipeline
- Decide whether tracked `site/` output should remain repository policy long-term

Suggested next order for Claude:
1. Run `powershell -ExecutionPolicy Bypass -File .\scripts\validate-mkdocs.ps1`
2. Fix MkDocs warnings with the lowest behavioral risk first
3. Rebuild into the disposable directory again
4. Only refresh tracked `site/` when the owner explicitly wants generated output updated

Handoff notes:
- Auto publish on Claude session stop is intentional owner policy; do not remove it without explicit instruction
- `site/` is noisy because it is tracked; prefer disposable validation builds for routine checks
- Repository workflow docs now live in `README.md`, `.claude/commands/notes-guide.md`, and this file

## 2026-04-16 - Claude content build-out and maintenance continuation

Scope:
- ODE notes full build-out from source materials and exam papers
- Site-wide bug fixes and maintenance handoff from Codex

### ODE 讲义完整构建

Source materials processed:
- `_ode1.txt` ~ `_ode4.txt`, `_ode_types.txt` (Savia 讲义 + Duo Xu 类型整理)
- `ODEnotes_beamer-xxu-2026.pdf` (徐翔 25-26 学年讲义, 444 pages)
- 三份历年卷: 24-25 春 (Intl.), 23-24 夏, 24-25 夏

Content added to `docs/math/ode/index.md`:
- 基本概念速览 (阶、通解、特解、初值问题、Picard 定理)
- 1.5 Riccati 方程 (方法 + 例题 y'+y²=2/x²)
- 1.6 全微分方程例题 2 (24-25 凑微分技巧)
- 1.8 x,y 互换例题 2 (24-25夏)
- 1.9 Clairaut 方程与参数表示 (全新题型, 24-25)
- 2.2 不显含 x 的方程例题 2-3 (24-25, 24-25夏)
- 3.2 非齐次例题 2 (23-24 三角化简 + warning)
- 3.3 欧拉方程例题 2-3 (非齐次: 重根+xlnx, 单根+x³)
- 3.4 已知一解例题 1-2 (观察法 + 三阶降阶)
- 4.2 非齐次方程组例题 2 (常向量特解技巧)
- 4.4 二阶方程组化为一阶方程组 (全新题型)
- 五、证明题选讲 (5.1-5.4 四道典型证明, 后由 Codex 补充工具表)

### 站点 bug 修复

Rendering fixes:
- MathJax `\boldsymbol` 渲染失败 → 加载 boldsymbol 扩展 (`docs/javascripts/mathjax.js`)
- 目录中 `\(x,y\)` 等显示源码 → 标题改用纯文本 (1.7/2.1/2.2/3.1)
- 讲义说明修正: 适用范围改为 "1 学分工科常微分方程", 删除参考来源

Navigation fixes:
- `mkdocs.yml` 新增 ODE 导航入口和 `major/index.md` 入口
- `docs/math/index.md` 重写: 仅展示已完成讲义, 不罗列未写课程

### Codex 维护接续

Completed (from Codex outstanding items):
- ✅ 3 个 PDF 链接路径警告: `../xx.pdf` → `xx.pdf` (engineering-mechanics, geometrical-optics, interference)
- ✅ `major/index.md` 加入 nav
- ✅ `.gitignore` 移除 `site/` 排除规则 (项目需要追踪 site/ 用于 GitHub Pages 部署)
- ✅ 热力学锚点警告: 确认是 Windows 控制台中文编码假警告, 实际页面跳转正常

Remaining (policy decisions for owner):
- `notes/` 脚手架内容是否删除 (当前不在 nav 中, 不影响站点)
- `_ode*.txt` 源文件已被 .gitignore 排除, 本地可自行清理

Files changed:
- `docs/math/ode/index.md` — ODE 讲义主体
- `docs/math/index.md` — 数学板块首页
- `docs/javascripts/mathjax.js` — MathJax boldsymbol 扩展
- `docs/major/foundation/engineering-mechanics.md` — PDF 路径修复
- `docs/physics/optics/geometrical-optics.md` — PDF 路径修复
- `docs/physics/optics/interference.md` — PDF 路径修复
- `mkdocs.yml` — 导航更新
- `.gitignore` — 移除 site/ 排除
- `MAINTENANCE_LOG.md` — 本记录

## 2026-04-16 - ODE example block consistency fix and deploy

Scope:
- Restore visual separation between example problems and body text in ODE sections 1.7 and 1.8
- Validate the rendered page and publish the update to GitHub Pages

Completed:
- Wrapped the inline examples in `docs/math/ode/index.md` section `1.7 变量代换` into `!!! example` blocks:
  - `例题 1 (20-21)`
  - `例题 2 (20-21)`
- Wrapped the inline example in section `1.8 x, y 互换` into a `!!! example` block:
  - `例题 (23-24)`
- Kept the existing example styling pipeline unchanged and reused the repository's established `.example` admonition rendering
- Ran `scripts/validate-mkdocs.ps1` to confirm the page builds cleanly without touching tracked `site/`
- Verified generated HTML in `.tmp_site_validation/math/ode/index.html` shows these items as `<div class="admonition example">`
- Deployed with `python -m mkdocs gh-deploy --force`

Files changed:
- `docs/math/ode/index.md` — converted 1.7/1.8 inline examples into example blocks
- `MAINTENANCE_LOG.md` — appended this record

## 2026-04-16 - Added project SKILL.md logging rule

Scope:
- Add a repository-level `SKILL.md` so future agents inherit project maintenance rules directly
- Make "important updates must be logged" an explicit project skill requirement

Completed:
- Created `SKILL.md` at the repository root for Unbili maintenance workflows
- Added an explicit rule that important updates must be recorded in `MAINTENANCE_LOG.md` before ending work
- Defined important updates broadly to include content, style, structure, workflow, and deployment changes
- Updated `README.md` so repository convention changes now explicitly require reading `SKILL.md`

Files changed:
- `SKILL.md` — new project-level maintenance skill
- `README.md` — added `SKILL.md` to collaboration prerequisites
- `MAINTENANCE_LOG.md` — appended this record

## 2026-04-16 - Synced logging rule into Claude guide

Scope:
- Mirror the project-level logging requirement into `.claude/commands/notes-guide.md`
- Ensure Claude-side repo instructions directly require reading `SKILL.md` and writing logs for important updates

Completed:
- Added `SKILL.md` to the pre-read list in `.claude/commands/notes-guide.md`
- Added an explicit rule that important updates must be logged by default
- Listed the default important-update categories: content, style, structure, workflow, and deployment
- Added a fallback rule to log even short entries when there is uncertainty

Files changed:
- `.claude/commands/notes-guide.md` — synced project logging policy
- `MAINTENANCE_LOG.md` — appended this record

## 2026-04-16 - Standard site upgrade inspired by TonyCrane note

Scope:
- Standard visual and structural site upgrade
- No changes to course-note body content
- No tracked `site/` refresh in this round

Completed:
- Reworked `docs/index.md` into a landing-style homepage with hero section, status strip, subject cards, and quick-entry blocks
- Upgraded section landing pages in `docs/math/index.md`, `docs/physics/index.md`, `docs/chemistry/index.md`, `docs/major/index.md`, and `docs/notes/index.md`
- Rewrote `docs/about.md` to better explain site purpose, maintenance direction, and feedback path
- Added `docs/updates.md` and `docs/friends.md` as auxiliary pages inspired by reference notebook sites
- Reorganized `mkdocs.yml` navigation to expose `笔记`, `最近更新`, and `友链` as first-class entries
- Rebuilt `docs/stylesheets/extra.css` into a fuller visual system with hero components, card variants, badges, info/timeline blocks, and refreshed light/dark theme variables

Why:
- The previous site structure worked as a course directory but lacked a distinctive homepage and consistent section-entry experience
- The upgrade target was to move from a lightly customized Material site toward a more intentional personal notebook site
- The reference value taken from TonyCrane's notebook was mainly product structure and supporting pages, not direct visual copying

Validation:
- Ran `powershell -ExecutionPolicy Bypass -File .\scripts\validate-mkdocs.ps1`
- Validation build completed successfully in `.tmp_site_validation/`
- Confirmed generated HTML contains the new homepage and auxiliary page component classes (`hero-panel`, `cards--landing`, `section-hero`, `timeline`, `cards--friends`)

Files changed:
- `mkdocs.yml`
- `docs/index.md`
- `docs/about.md`
- `docs/math/index.md`
- `docs/physics/index.md`
- `docs/chemistry/index.md`
- `docs/major/index.md`
- `docs/notes/index.md`
- `docs/updates.md`
- `docs/friends.md`
- `docs/stylesheets/extra.css`
- `MAINTENANCE_LOG.md`

## 2026-04-16 - Homepage signature and blue-tone refinement

Scope:
- Visual refinement only
- No navigation or note-content changes

Completed:
- Refined the site palette in `docs/stylesheets/extra.css` toward a quieter, more melancholic blue-gray direction
- Reduced overly bright blue highlights in headers, hero glow, buttons, cards, and supporting surfaces while preserving the established blue identity
- Added the homepage signature line `或许是不知梦的缘故，流离之人追逐幻影。` below the status strip in `docs/index.md`
- Styled the signature as a restrained left-border quote block so it reads like a site motto rather than a main headline

Validation:
- Ran `powershell -ExecutionPolicy Bypass -File .\scripts\validate-mkdocs.ps1`
- Validation build completed successfully in `.tmp_site_validation/`

Files changed:
- `docs/index.md`
- `docs/stylesheets/extra.css`
- `MAINTENANCE_LOG.md`

## 2026-04-16 - Homepage opening compressed further

Scope:
- Homepage first-screen compression only
- No structural changes below the hero opening

Completed:
- Shortened the homepage opening copy in `docs/index.md`
- Tightened the three hero metric items so they take less vertical space
- Reduced compact-hero padding and heading spacing in `docs/stylesheets/extra.css`
- Kept the same melancholic blue-gray treatment while making the page get to content faster

Validation:
- Ran `powershell -ExecutionPolicy Bypass -File .\scripts\validate-mkdocs.ps1`
- Validation build completed successfully in `.tmp_site_validation/`

Note:
- A direct `mkdocs build --clean` into tracked `site/` was blocked because `site/index.html` was open and locked by another process

Files changed:
- `docs/index.md`
- `docs/stylesheets/extra.css`
- `MAINTENANCE_LOG.md`

## 2026-04-16 - Hero readability pass and updates page timeline upgrade

Scope:
- Homepage hero readability refinement
- Updates page structural/visual upgrade

Completed:
- Tuned the homepage hero image in `docs/stylesheets/extra.css` to be darker, less saturated, and slightly more contrast-controlled so the left-side heading area feels steadier
- Strengthened the hero overlay to better hold the site's melancholic blue-gray tone against the inserted illustration
- Rebuilt `docs/updates.md` from a simple dated list into a more intentional updates page with:
  - a summary block
  - timeline entries
  - update category badges
  - recommended follow-up entry cards
- Added timeline-specific styling in `docs/stylesheets/extra.css` for `updates-summary`, `updates-timeline`, `updates-entry`, and `update-badge`

Why:
- The inserted hero illustration was visually correct but still a little too bright in the window/sea area relative to the surrounding homepage copy
- The updates page was still structurally behind the rest of the upgraded site and needed to feel like a first-class page rather than a plain note list

Validation:
- Ran `powershell -ExecutionPolicy Bypass -File .\scripts\validate-mkdocs.ps1`
- Validation build completed successfully in `.tmp_site_validation/`
- Confirmed generated homepage still references `assets/images/hero/hero.png`
- Confirmed generated updates page includes `updates-summary`, `updates-timeline`, `updates-entry`, and `update-badge`

Files changed:
- `docs/updates.md`
- `docs/stylesheets/extra.css`
- `MAINTENANCE_LOG.md`

## 2026-04-16 - Homepage hero image rolled back to compact layout

Scope:
- Homepage layout correction only
- Remove oversized hero illustration treatment that harmed page rhythm

Completed:
- Removed the split hero image layout from `docs/index.md`
- Replaced it with a shorter, denser homepage opening more aligned with the site's content-first direction
- Preserved the melancholic blue-gray mood through background layers and typography instead of relying on a large illustration block
- Added compact inline quick links near the homepage introduction, taking inspiration from the reference notebook's short, high-density top section
- Removed now-unused large hero-art layout rules from `docs/stylesheets/extra.css`

Why:
- The large illustration card made the homepage too tall, visually heavy, and structurally inconsistent with the rest of the site
- The better reference to borrow from TonyCrane's homepage is compactness, direct entry points, and high information density, not a large decorative hero block

Validation:
- Rebuilt `site/` with `python -m mkdocs build --clean`
- Confirmed `site/index.html` now renders `hero-panel--compact` and inline quick links instead of the image-first hero block

Files changed:
- `docs/index.md`
- `docs/stylesheets/extra.css`
- `MAINTENANCE_LOG.md`

## 2026-04-16 - Homepage hero image integrated

Scope:
- Homepage hero image integration only
- No navigation or note-content changes

Completed:
- Replaced the CSS-only hero illustration placeholder in `docs/index.md` with the provided image asset at `docs/assets/images/hero/hero.png`
- Updated the hero visual caption to reflect that the homepage now uses a final illustration rather than a placeholder slot
- Tuned `docs/stylesheets/extra.css` so the hero image uses `object-fit: cover`, a slightly right-shifted crop, and a restrained blue-gray overlay for text harmony
- Added mobile-safe cropping behavior so the figure and window area remain readable on smaller screens

Validation:
- Ran `powershell -ExecutionPolicy Bypass -File .\scripts\validate-mkdocs.ps1`
- Validation build completed successfully in `.tmp_site_validation/`
- Confirmed generated output includes the `hero.png` asset and the homepage `<img>` tag wired to it

Files changed:
- `docs/index.md`
- `docs/stylesheets/extra.css`
- `MAINTENANCE_LOG.md`

## 2026-04-16 - Second refinement round for homepage, sub-index pages, and friends

Scope:
- Second-round site refinement only
- No course-note body edits
- Focus on homepage information architecture and section landing consistency

Completed:
- Expanded `docs/index.md` with three new homepage modules: `精选笔记`, `施工中`, and `推荐阅读顺序`
- Upgraded `docs/major/foundation/index.md` into a proper landing page with course cards, state badges, and reading guidance
- Upgraded `docs/physics/optics/index.md` into the same landing-page pattern for consistency with the rest of the site
- Reworked `docs/friends.md` into a fuller reference-card wall and limited entries to the three explicitly confirmed inspiration sites:
  - `https://note.isshikih.top/`
  - `https://savia7582.github.io/Exterior/`
  - `https://note.tonycrane.cc/`
- Added explicit “what was borrowed” framing so the references are documented as visual, structural, and product-level inspiration respectively
- Added supporting styles in `docs/stylesheets/extra.css` for muted feature cards, reading-path block, and friend tags

Why:
- The homepage needed stronger next-step guidance after the first visual overhaul
- The `专业基础课` and `光学` index pages lagged behind the new section-entry style used elsewhere
- The friend-links page should reflect the actual reference set and make the inspiration relationship explicit

Validation:
- Ran `powershell -ExecutionPolicy Bypass -File .\scripts\validate-mkdocs.ps1`
- Validation build completed successfully in `.tmp_site_validation/`
- Confirmed generated HTML includes homepage second-round sections, upgraded sub-index pages, and tagged friend cards

Files changed:
- `docs/index.md`
- `docs/major/foundation/index.md`
- `docs/physics/optics/index.md`
- `docs/friends.md`
- `docs/stylesheets/extra.css`
- `MAINTENANCE_LOG.md`

## 2026-04-16 - Homepage hero illustration slot and CSS fallback atmosphere

Scope:
- Homepage hero refinement only
- Prepare for future illustrated banner without requiring external image generation now

Completed:
- Reworked the homepage hero in `docs/index.md` into a two-column layout with text on the left and a dedicated illustration slot on the right
- Added a project-ready hero-art placeholder area meant for a future custom banner image
- Implemented a pure CSS fallback scene in `docs/stylesheets/extra.css` that evokes an empty classroom, cold sea light, and a solitary blue-gray figure silhouette
- Added a small caption under the hero visual so the placeholder reads as intentional and replaceable

Why:
- The user only has ChatGPT Plus and cannot use the OpenAI Images API fallback route
- The site still benefits from having a strong visual hero structure now, while preserving a clean upgrade path for a future final illustration

Validation:
- Ran `powershell -ExecutionPolicy Bypass -File .\scripts\validate-mkdocs.ps1`
- Validation build completed successfully in `.tmp_site_validation/`
- Confirmed generated homepage HTML includes `hero-panel--illustrated`, `hero-visual`, and `hero-art` blocks

Files changed:
- `docs/index.md`
- `docs/stylesheets/extra.css`
- `MAINTENANCE_LOG.md`

---

## 2026-04-18 — ODE 笔记 3.x 审阅比对

Completed:
- Fixed sign error in 3.5 例题 1 (23-24): `(x+2)` → `(x-2)` throughout (方程、标准形、p(x)、代换、基础解系、Wronskian、最终通解); reference is 23-24夏期末回忆卷第 I.6 题
- Enriched 3.3 例题 (23-24) with initial conditions `y(-1)=1, y'(1)=-3` and particular solution `y=(1-8ln|x|)x^4`, matching Savia 第 3 讲 方程 10 例题

Why:
- 3.5 例题 1 原方程系数与 23-24夏期末卷原题不一致，虽然两版本都能用同一方法求解，但应忠实于真题
- 3.3 欧拉方程例题原本只给出通解，补齐 IVP 与定解后更贴近考试题目完整流程

Verified against references:
- `D:\Unbili\docs\《常微分方程》第 3 讲  高阶线性微分方程.pdf`
- `C:\Users\KANEKI\Desktop\23-24夏常微分方程期末卷.pdf`
- `C:\Users\KANEKI\Desktop\24-25春学期常微分方程期末卷.pdf`（II.1 x²y''-5xy'+9y=xlnx 与站点 3.3 例题 2 匹配；II.2 与 3.4 例题 2 匹配）

Not changed:
- 3.1、3.2、3.3 例题 2/3、3.4 例题 1/2 已与各自参考源匹配，无需修改

Files changed:
- `docs/math/ode/index.md`
