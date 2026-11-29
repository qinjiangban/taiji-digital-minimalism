<p align="center">
  <img src="./docs/logo.png" width="88" alt="太极数字极简主义" />
</p>

<h1 align="center">太极数字极简主义的设计哲学理念</h1>

<p align="center">
  <b>用最少元素，构建最大系统。</b><br />
  以太极宇宙观为内核，以黑白灰毛玻璃为表层。
</p>

<p align="center">
  <a href="https://github.com/qinjiangban/taiji-digital-minimalism/releases/latest/download/taiji-digital-minimalism.zip"><b>下载规范包 ↓</b></a>
  &nbsp;·&nbsp; 无依赖 &nbsp;·&nbsp; 可离线使用
</p>

![预览](./docs/preview.png)

<p align="center">
  <a href="https://qinjiangban.github.io/taiji-digital-minimalism/">在线预览</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/qinjiangban/taiji-digital-minimalism/releases">版本历史</a>
</p>

---

## 为什么是黑白灰

互联网五颜六色，这是典型的「阳」，信息向外爆发。

到了 AI 时代，它开始越来越深、静、冷、隐藏、克制，这是「阴」。

强的品牌，反而开始留白、沉默、降噪 —— 这也是一种「道」，大道至简。

**0 和 1 构成了计算机，那么世界，也可以用阴阳来构建。**

太极图只有黑白两色，却表达了对立、平衡、流动、系统、无限循环。这是人类最早的「信息压缩」设计：两个状态位，承载一整个宇宙模型。

这套规范把这件事变成可执行的：不是把太极图贴上去，而是**让界面的结构本身符合太极**。产品品牌设计也有自己的气场和视觉风水。

## 它解决什么

做设计时最常卡住的不是不会画，是说不清：

- 这个页面为什么显得高级，那个为什么显得廉价
- 同一个产品，官网、App、海报、视频为什么像四个团队做的
- 改完之后，怎么判断是真的改好了

所以这套规范只做三件事：**判断有依据、跨介质有共同语言、交付有验收标准。**

依据来自三处 —— 场·器·息的建造顺序、五行五律的可检验判据、八卦组件原型的角色共识。不靠「高级」「大气」「科技感」这类词，每一条都能落到具体数值。

## 怎么用

一条命令。不写 `-a` 会自动识别本机助手，需要 Node.js 22.20+：

```bash
npx skills add qinjiangban/taiji-digital-minimalism
```

装到全局、并指定多个助手：

```bash
npx skills add qinjiangban/taiji-digital-minimalism -g -a cursor -a codex -a openclaw -a codebuddy
```

<details>
<summary><b>支持的助手</b> · 14 个 <code>-a</code> 取值</summary>

<br />

| 助手 | `-a` | 助手 | `-a` |
|---|---|---|---|
| Cursor | `cursor` | Codex | `codex` |
| OpenClaw / 龙虾 | `openclaw` | CodeBuddy 腾讯云代码助手 | `codebuddy` |
| Trae | `trae` | Trae 国内版 | `trae-cn` |
| Qoder | `qoder` | Qoder 国内版 | `qoder-cn` |
| 通义灵码 | `lingma` | Qwen Code | `qwen-code` |
| Kimi Code CLI | `kimi-code-cli` | MiniMax Code | `minimax-code` |
| iFlow CLI | `iflow-cli` | 华为云 CodeArts Agent | `codearts-agent` |

取值以 [官方列表](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) 为准（截至 2026-11-29）。`codebuddy` 装在 `~/.codebuddy/skills/` 或项目 `.codebuddy/skills/`，见 [文档](https://www.codebuddy.cn/docs/cli/skills)。

助手不在这 14 个里也不用担心 —— 装不进去不算失败，把整个技能目录复制过去一样生效。

</details>

<details>
<summary><b>命令跑不了</b> · WorkBuddy、千问办公、豆包</summary>

<br />

**WorkBuddy** 与 CodeBuddy 不是同一个产品，不在官方列表里，不要写 `-a workbuddy`。把整个技能目录复制到：

| 系统 | 路径 |
|---|---|
| Windows | `%USERPROFILE%\.workbuddy\skills\` |
| macOS | `~/.workbuddy/skills/` |

千问办公、豆包电脑版在应用内手动安装，不要猜路径。下载 zip 解压后就是上面这个目录。

目录里必须有 `SKILL.md`，否则助手不会认。放好后开新对话说一句「按太极规范做」，能答上来就是装好了。

</details>

<details>
<summary><b>发给助手的一句话</b> · 不想自己动手时用</summary>

<br />

```text
帮我安装一个设计规范技能。

先跑这条命令（需要 Node.js 22.20+）：
npx skills add qinjiangban/taiji-digital-minimalism

只有命令跑不了时才换方式 —— 比如 WorkBuddy、千问办公、豆包电脑版，或本机没有 Node.js：
· 下载 https://github.com/qinjiangban/taiji-digital-minimalism/releases/latest/download/taiji-digital-minimalism.zip 解压
· 把整个技能目录（含 SKILL.md、references/、scripts/、assets/）放进技能目录
· WorkBuddy 放 %USERPROFILE%\.workbuddy\skills\ 或 ~/.workbuddy/skills/，不要用 -a workbuddy（它不是 CodeBuddy）
· 不确定位置就先问我，别猜

装好后读一遍 SKILL.md，用三句话复述核心规则，确认已生效。
之后做界面、品牌、视频排版时默认按它执行。
```

</details>

**都不装也能用**：把 [`SKILL.md`](./SKILL.md) 贴给任何模型，它就能按这套规范工作。

## 它长这样

落地页上那五屏本身就是这套规范生成的 —— 不是效果图，是规范跑出来的结果：

| 屏 | 内容 |
|---|---|
| 01 · 为什么是黑白灰 | 从外放到内收，立论 |
| 02 · 它长这样 | 全系统演示，全部由这套规范生成 |
| 03 · 黑白灰 | 无彩 · 七阶明度 |
| 04 · 三档字重 | 300 / 400 / 500 |
| 05 · 八件器 | 乾 坤 震 巽 坎 离 艮 兑 |

## 五条硬指标

判断一个界面是否合规，先看这五个数：

| 指标 | 上限 |
|---|---|
| 色相数量 | 0 |
| 一屏焦点 | 1 |
| 反相焦点面积 | ≤ 2% |
| 首屏留白 | ≥ 40% |
| 字重种类 | ≤ 3 |

这五个数背后是五行五律 —— 水·藏（深度律）、木·生（生长律）、火·明（焦点律）、土·载（承载律）、金·断（克制律）。每条都带可检验的判据，例如「把界面转成灰度，层级仍应清晰可辨」「任意两个相邻间距之比 ≤ 2」。

八个组件原型按卦位分角色，不按功能分类：乾为导航、坤为画布、震为主行动、巽为动效、坎为表单、离为状态点、艮为卡片、兑为浮层。这样命名，团队对层级才有共识。

## 里面有什么

仓库根目录就是技能包本身，解压 / 克隆后可直接放进平台技能目录：

```
taiji-digital-minimalism/
├── SKILL.md                  规范主文件：三层结构 / 五行五律 / 八卦原型 / 工作流
├── references/
│   ├── 01-philosophy.md      为什么是太极
│   ├── 02-visual-system.md   色 / 字 / 间距 / 玻璃 / 动效
│   ├── 03-shadcn-ui.md       shadcn/ui + Tailwind v4 实现
│   ├── 04-figma.md           Figma 变量、组件库、交付规范
│   ├── 05-brand-graphic.md   品牌、平面、生图提示词
│   ├── 06-video-visual.md    竖屏视频排版与字幕动效
│   └── 07-review.md          25 项验收清单与评分
├── assets/
│   ├── tokens.css            双模 token，可直接引入
│   ├── shadcn-globals.css    替换即用的主题文件
│   ├── glass.tsx             Field / Vessel / MarkDot / YinYangToggle
│   ├── taiji-mark.svg        负空间太极标（currentColor）
│   ├── taiji-compact.svg     ≤24px 简化标（月相形）
│   ├── taiji-grid.svg        构图网格
│   ├── logo.png              品牌标 · 浅底
│   ├── logo-dark.png         品牌标 · 暗底
│   ├── logo-compact.png      简化标位图
│   └── showcase.html         全系统演示页
├── scripts/
│   ├── taiji.py              tokens / contrast / audit
│   └── pack.py               唯一的打包入口（CI 与本机同一支，不进包）
├── docs/                     在线预览页（GitHub Pages 源，不进包）
├── README.md
└── LICENSE
```

分工只有两条：**`SKILL.md` + `references/` + `scripts/` + `assets/` 是技能本体**，`docs/` 是给人看的落地页，不参与发版。

## 发版包只有一个来源：云端

**要装、要上架、要发给别人，一律从这条链接取，不要用本地打的包：**

https://github.com/qinjiangban/taiji-digital-minimalism/releases/latest/download/taiji-digital-minimalism.zip

`latest` 永远指向最新 Release，不用记版本号。下载后解压得到一层 `taiji-digital-minimalism/`，整个目录放进平台技能目录即可。旁边有 `SHA256SUMS.txt`，校验一下能确认拿到的是原包：

```bash
shasum -a 256 taiji-digital-minimalism.zip   # macOS / Linux
certutil -hashfile taiji-digital-minimalism.zip SHA256   # Windows
```

### 本地打包：只用来复现与验收

`dist/` 下的包**不是发布物**，是本地复现 CI 的产物，用来确认「推上去之后云端会打出什么样的包」。规则只有一处，写在 [`scripts/pack.py`](./scripts/pack.py) 里，CI 与本机跑的是同一支命令：

```bash
# 出包到 dist/，同时生成 SHA256SUMS.txt
python scripts/pack.py

# 验收：清单 / 顶层目录 / 包内版本 / 哈希
python scripts/pack.py --check dist/taiji-digital-minimalism.zip
```

同一份源码反复打包，字节与 SHA256 完全一致 —— 文本一律折成 LF（Windows 工作区是 CRLF，不折就会和云端差出一串 `\r`），时间戳、权限、压缩级别都写死。所以本地包的哈希可以和云端 `SHA256SUMS.txt` 直接对，对得上就说明云端的包正是当前源码打的。

`docs/` 不进包；`scripts/pack.py` 自己也不进包 —— 它是构建工具，不是技能内容。

## 三个命令

装上之后，这三条能直接用在你的项目里。只用 Python 标准库，不联网：

```bash
python scripts/taiji.py tokens --out tokens.css
python scripts/taiji.py contrast --fg "#A3A3A0" --bg "#08090A"
python scripts/taiji.py audit ./src --strict
```

第一条生成双模 token 并输出对比度报告；第二条校验任意前景/背景的对比度；第三条扫描项目违规 —— 色相、非法圆角、700+ 字重都会被点出来。

## English

**Taiji Digital Minimalism** — a design philosophy and system rooted in the Taiji worldview, expressed through monochrome frosted glass.

> **Build the largest system with the fewest elements.**

The monochrome palette is not a style choice but a reading of the times: the open, saturated web was *yang* — information bursting outward. The AI era is *yin* — deeper, quieter, colder, more restrained. Strong brands now answer with silence and negative space. Two states, one universe: the oldest compression format there is.

It ships a Field–Vessel–Signal build order, five design laws mapped to the Five Elements, eight component archetypes mapped to the trigrams, dual-mode design tokens, a shadcn/ui + Tailwind v4 implementation, and a 25-point review checklist.

Install with one command (Node.js 22.20+):

```bash
npx skills add qinjiangban/taiji-digital-minimalism
```

Omit `-a` to auto-detect installed agents; `-g` installs user-globally. Names follow the [official agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

WorkBuddy is not CodeBuddy and is not on that list — copy the skill folder to `%USERPROFILE%\.workbuddy\skills\` (Windows) or `~/.workbuddy/skills/` (macOS) instead. 千问办公 and 豆包电脑版 need an in-app install. When you are not installing the skill at all, paste `SKILL.md` into any model.

## 版本

当前 **2.0.7**。所有版本在 [Releases](https://github.com/qinjiangban/taiji-digital-minimalism/releases)，下载链接始终指向最新版，长期可用，不用 bookmark 具体版本。

版本号只有一个来源：`SKILL.md` frontmatter 的 `version`。发版由 CI 完成，打包规则也只有一处（`scripts/pack.py`）。