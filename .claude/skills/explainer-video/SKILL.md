---
name: explainer-video
description: 本仓库讲解视频（3b1b 风格，manimgl + Fish 英文配音 + 中英字幕 + BGM/音效）的完整制作流程：写配音稿、建项目、配音、草稿、4K 渲染、混音、QC、发布进讲义。用户提到做/重做/改讲解视频、动画、配音、重渲染、视频插进讲义、某个视频有问题（字幕、标签重叠、公式不对、没有背景音乐）时都要用这个 skill，即使没说“skill”或“manimgl”。只讨论分镜、列清单时也先读它，但不要动手开工。
---

# 讲解视频制作流程（glkit / manimgl）

传热学讲义的 13 个讲解视频都是按这套流程做的。工具在 `wip-videos/glkit/`，每个视频一个项目目录 `wip-videos/<名字>_gl/`。`wip-videos/` 不提交，只有成片和封面进 `docs/`。

## 先弄清在哪台机器上跑

- **渲染、配音、ffmpeg 全在 Mac 上跑**：用 `mcp__computer__run_command`（没加载就用 ToolSearch `select:mcp__computer__run_command,mcp__computer__command_job`）。超过两分钟的任务用 `background` 跑，再用 `command_job` 看结果，不要前台干等。
- Linux 沙箱和 Mac 共享 `/Users/kaneki/Documents/unbili`，但沙箱里没有 ffmpeg、pango、manimgl，**不要在沙箱里装 Manim 自己渲染**。沙箱只用来读写文件、用 Read 看 Mac 生成的缩略图。
- Mac 环境：`EV_HOME=~/.local/share/explainer-video`。manimgl 是 GitHub master 版，在 `$EV_HOME/manimgl_git`；配音用的 Python 是 `$EV_HOME/tts/bin/python`；ffmpeg 在 `$EV_HOME/manim/bin/`。`render.sh` 和 `common.sh` 会自己设好 PATH。
- Mac 内存吃紧（交换常到 28 GB）。配音期间不要并行开多个渲染。
- 还有一个更通用的 skill 在 Mac 的 `~/.claude/skills/3b1b-explainer-video`（沙箱的 skill 列表看不到，要用 run_command 读）。画面风格拿不准时去看它，本 skill 记录的是这个仓库实际在用的 manimgl 管线。

## 开工前

- 用户只让列清单、写分镜或讨论时，只给文字，不要建项目、不要生成配音、不要渲染。用户明确说开工才动手。
- 每个视频都要讲细：不只给结论，要有推导、物理图像、和考点的对应（往年题怎么考）。用户嫌过“讲得太浅”，13 个都重写过。
- 配音用的 Fish Audio S2 Pro 只能非商用。讲义里每个视频的说明段都写了“配音由开源模型 Fish Audio S2 Pro 生成”，新视频照抄。

## 流程

### 1. 建项目、写配音稿

```bash
cd /Users/kaneki/Documents/unbili/wip-videos
glkit/newproj.sh <旧项目>   # 复制配音管线（gen/post/align/merge_align/qc/asr、voice_ref.wav、common.sh）和旧 script.py
glkit/port.sh <旧项目>      # 沿用旧配音（script.py、timing.json、fast/），只重写画面时用
```

全新视频没有旧项目时，从任意 `*_gl` 复制那几样文件，再从头写 `script.py`。

`script.py` 的格式（`kirchhoff_gl/script.py` 是好例子）：

```python
S={
'Hook':[  # 场景名 = scenes.py 里的类名，按顺序拼接
  [("A good emitter is also a good absorber.","善于发射的物体，也善于吸收。"),   # 一个 beat = 一段连续配音
   ("That is Kirchhoff's law.","这就是基尔霍夫定律。")],                      # 每句 (英文配音, 中文字幕)
  [("Now look at a solar collector coating.","再看太阳能集热器的涂层。")]],
...}
SPOKEN=[(r'\b[Aa]lpha\b','α'),(r'\bE b\b','E_b'), ...]  # 字幕里把口语读法换回符号
```

- 英文要写成**念出来的样子**（"E over E b"、"one minus alpha"），因为 TTS 照字念；字幕里再用 `SPOKEN` 换成符号。
- 一个 beat 内几句连着生成，语气连贯；画面切换点放在 beat 或句子边界。
- 场景一般 6–9 个：Hook（问题）→ Setup → 推导 → 推论 → 易错/考点 → Recap（回到开头的问题）。

### 2. 配音（排队，在 Mac 后台跑）

把项目名加进 `glkit/queue.txt`（一行一个，最后写 `END` 表示不再加），再后台跑 `glkit/tts_queue.sh`。每个项目依次跑：

- `gen.py`：Fish 每个 beat 生成一个 wav，放在 `audio/`。单独重生成某段：`python gen.py audio/Scene_2.wav`。
- `post.py`：调语速（`TARGET` 默认 3.08 词/秒），写 `fast/` 和 `timing.json`。
- `align.py`、`merge_align.py`：把每句对齐到时间轴。
- `qc.py`：查音高、音量异常的段。
- `asr.py`：用 Qwen3-ASR 转写回来和稿子比对，报出念错、漏字的句子。

完成的项目会写进 `glkit/tts_done.txt`。看 `qc.py`、`asr.py` 的输出，有问题的 beat 用 `gen.py` 重生成，再跑 post 之后的步骤。

配音还没好时，在项目目录里跑 `python3 ../glkit/fake_timing.py`，按每秒 3.08 个词写一份估计的 `timing.json`，先画草稿；`post.py` 之后会覆盖它。

### 3. 写场景 `scenes.py`

```python
from gl_base import *
class Hook(Base):
    def construct(self):
        self.s(0,0)                       # 等到 beat 0 第 0 句开始
        t=Z('善于发射也善于吸收',36,YEL); self.play(Write(t),run_time=self.dur(0,0))
        self.s(0,1); self.term("Kirchhoff's law",'基尔霍夫定律')   # 左上角术语卡
        self.s(1,0,.3)                    # 第 3 个参数是偏移秒数
        ...
        self.finish()                     # 等到场景结束、记录音效事件、淡出
```

`gl_base.py` 提供的东西：

- **计时**：`self.s(b,i,off)` 等到第 b 个 beat 第 i 句；`self.dur(b,i)` 是这句的长度；`self.left(b,i)` 是到这句结束还剩多久。动画时长都用这几个函数算，画面才跟得上配音。公式书写和变形例外：约 1 秒（`min(1.2,self.left(b,i))`）就写完、停住，只有连续运动才用 `self.left` 铺满整句。
- **文字**：`Z(中文,字号,颜色)` 中文（PingFang SC）；`LB(中,英)` 中英双行标签；`M(tex,缩放)` 公式；`bs(m)` 加黑描边。
- **颜色**：`INK DIM BLU YEL RED GRN ORG PUR TEA`；温度色带 `tcol(f)`、`color_by`。
- **动画**：`flash`、`trace`、`fly`（带弧线的 TransformFromCopy）、`dim/undim`、`DoubleArrow`、3D 箭头 `arrow3d/grow3d`、`Rod`。
- 字幕条（底部黑带，中文 27 号、英文 18 号）由 `Base.setup` 根据 `timing.json` 自动加。画面内容不要放到 y < -2.7 的区域，否则会被字幕挡住。
- `self.play` 会把动画名记进 `ev_<Scene>.json`，`mix.py` 据此配音效，所以动画一律走 `self.play`。

### 4. 草稿与检查

```bash
glkit/render.sh <项目> draft [Scene ...]    # 540p30，几分钟一个场景；不写场景名就渲染全部
glkit/sheet.sh <项目> draft <Scene> 8        # 抽 8 帧拼成 sheet/draft_<Scene>.png
```

在沙箱里用 Read 看 `sheet/*.png`，逐场景检查：

- 标签、公式、箭头有没有重叠，有没有出画面或压住字幕带；
- 画面和配音对得上（说到什么就出现什么）；
- 公式渲染对不对，中文标签有没有变成乱形。

渲染报错看项目里的 `log_<Scene>.txt`。

### 5. 4K 成片、配音、混音

把项目加进 `glkit/final.txt`，后台跑 `glkit/final_queue.sh`。它会等该项目的配音完成（出现在 `tts_done.txt`），再依次：

- `render.sh <项目> final`：4K60 渲染到 `out_final/`；
- `finish.sh <项目>`：
    - `build.py` 拼接场景、缩到 1080p60、铺上配音并统一响度，得到 `out.mp4`；
    - `mix.py` 加原创合成的 BGM 和音效，得到 **`out_final.mp4`**。

**成片必须带 BGM 和音效。** 第一版重制漏了 `mix.py`，被用户发现过。默认音量是音乐 -35.5 dB、音效 -25 dB（`mix.py [music_db] [sfx_db]`）。设 `STYLE=piano` 或 `STYLE=both` 可以加钢琴。

完成的项目会写进 `glkit/final_done.txt`。`build.py` 会打印 `scene length minus audio plan`，差值明显不为 0 时说明场景没用 `self.finish()` 收尾或时间算错。

### 6. 成片 QC

- 用 `sheet.sh <项目> final <Scene>` 抽帧再看一遍（4K 下偶尔会露出草稿看不出的毛边、重叠）。
- 用 ffprobe 确认 1920×1080、60 fps、有音轨，时长和配音计划一致。
- 抽听开头、中间、结尾三处，确认配音、BGM、音效都在。
- 有新中文标签时，跑 `glkit/test/t3.py`（先改里面的项目目录）扫所有 `*_gl/scenes.py` 里的中文标签，报出高度异常的字。

### 6.5 压缩（粒子画面必做）

成片满屏粒子时 CRF 16 常有 200–500 MB，GitHub 单文件上限 100 MB。跑 `glkit/web.sh <项目> [...]` 生成 `out_web.mp4`，它从 CRF 29 往上试，直到不超过 80 MB；3 分钟左右的片子通常一次就够，6 分钟的要到 33–35，可以改脚本直接从 33 开始，省掉前几遍。`publish.py` 会优先用 `out_web.mp4`，它比 `out_final.mp4` 旧或文件超过 95 MB 时会报错。GitHub Pages 建议整站不超过 1 GB，发布前用 `du -sh docs` 看一眼。

### 7. 发布进讲义

**甲Ⅱ起用 R2 发布 4K**（传热学旧视频仍按下面的 `publish.py`）：

1. 每个成片压三份：`web_4k.mp4`（从 `out_final/` 的 4K 场景压，svtav1 preset 6 crf 42）、`web_1080.mp4`（H.264 crf 18）、`web_site.mp4`（crf 23，超过 95 MB 就用 26 或 28）。参照 `wip-videos/calm/{web4k,site1080}.sh`。
2. 用 `glkit/r2_put.sh <文件> <讲义>/<slug>-{4k,1080}.mp4` 上传。脚本自己读 `~/.config/unbili-r2.key`，不要打开或输出这个文件。
3. 照 `wip-videos/calm/publish_r2.py` 把三个来源写进讲义，再构建、实测播放。
4. 每个视频单独提交，正文最后提交，用 `glkit/push_split.sh` 在后台推送。

压制时要测网页可以 `pkill -STOP` 暂停 ffmpeg，测完必须 `pkill -CONT`。


```bash
cd /Users/kaneki/Documents/unbili/wip-videos
python3 glkit/publish.py <版本号> <项目_gl> [...]    # 版本号如 20261215a，同一天多次发布依次用 b、c…
```

`publish.py` 会：

- 把 `out_final.mp4` 复制到 `docs/major/foundation/heat-transfer/videos/<slug>.mp4`；
- 截一帧封面到 `imgs/<slug>-video-poster.jpg`；
- 把讲义里这个视频和封面的 `?v=` 改成新版本号（换掉浏览器和 jsDelivr 的缓存）；
- 改视频上方说明段里的“约 X 分 Y 秒”。

新视频要先在 `publish.py` 的 `SLUG`（项目 → 文件名）和 `POSTER_T`（封面取第几秒，挑一个画面完整、有公式的时刻）里加一项，并在讲义相应小节插入：

```html
动画从……讲起，重点看**……**。英文配音，配中英字幕，约 3 分钟。配音由开源模型 Fish Audio S2 Pro 生成。

<video controls preload="metadata" playsinline poster="imgs/<slug>-video-poster.jpg?v=<版本号>" style="width:100%;border-radius:8px">
  <source src="videos/<slug>.mp4?v=<版本号>" type="video/mp4">
  你的浏览器不支持视频播放，可以<a href="videos/<slug>.mp4">下载后观看</a>。
</video>
```

`publish.py` 打印 `dur-text NOT FOUND` 时，说明段的时长要手动改。

然后按仓库惯例收尾：

1. `MAINTENANCE_LOG.md` 顶部加一条（Scope / Changed / Why / Validation），`docs/changelog.md` 加一行（用本人的语气）。
2. `rm -rf .tmp_site_validation; ./scripts/validate-mkdocs.sh` 校验构建。
3. 只提交 `docs/` 和日志，不提交 `site/`、`wip-videos/`。推送：`git -c http.version=HTTP/1.1 push -q origin main`，失败就隔 40 秒重试几次。
   视频多时一次推几百 MB 容易断：每个视频单独提交、讲义正文最后提交，再后台跑 `glkit/push_split.sh` 逐个推送。
4. 推送后 GitHub Actions 自动部署，用 `gh run list` 和线上页面核对；Actions 出问题时才手动 `mkdocs gh-deploy --force`。
5. 说：主人！您的更新完成了，请登录您的站点进行查看吧！

`publish.py` 也支持工程流体力学（甲）Ⅱ：在 `FL2` 字典里写（文件名、封面秒、讲义锚点、说明文字），首次发布会自动把说明段和 `<video>` 插到该锚点标题下。一次只能发布同一门课。

## 渲染期间

- Mac 合盖会睡眠，渲染暂停，开盖后接着跑，文件不坏，但总时间会拉长。长渲染前提醒用户插电、别合盖。
- 4K 渲染一次只开一个。

## manimgl 已知的坑

- `always_redraw` 的对象不要用 `FadeIn`，每帧重画会盖掉透明度动画；直接 `add`，或先淡入静态副本再替换。

- **Tex 里不要写 `\!`，`\;` 也尽量避开（2026-12 又遇到一次，第二行公式渲染成第一行）**：它会悄悄渲染成上一个公式（缓存串了），不报错。
- **PingFang 下 `Text('结')` 会变成约 3 个单位高的乱形**。标签里避开“结”字（比如“凝结”改写成别的说法），不确定的字跑 `t3.py` 查。
- 3D 场景里的文字要用 `billboard` 或 `fix_in_frame`，否则会跟着相机转。
- 音效按动画类型配（`mix.py` 第 80 行起）：Flash 类配铃声，`Write` 配书写声，Transform 类配“嗖”声，`ShowCreation`、`GrowFrom…` 配轻响。想让某处有声音，就用对应的动画。
