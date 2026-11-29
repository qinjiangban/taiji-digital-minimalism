<p align="center">
  <img src="./docs/logo.png" width="88" alt="太极数字极简主义" />
</p>

<h1 align="center">太极数字极简主义的设计哲学理念</h1>

<p align="center">
  以太极宇宙观为内核，以黑白灰毛玻璃为表层。<br />
  用最少的元素，承载最大的系统感。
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

## 它解决什么

做设计时最常卡住的不是不会画，是说不清：

- 这个页面为什么显得高级，那个为什么显得廉价
- 同一个产品，官网、App、海报、视频为什么像四个团队做的
- 改完之后，怎么判断是真的改好了

这套规范把三件事变成可执行的：**判断有依据、跨介质有共同语言、交付有验收标准**。

## 怎么用

**命令安装** · 需要 Node.js 22.20+

```bash
npx skills add qinjiangban/taiji-digital-minimalism
```

不写 `-a` 时，会自动识别本机已安装的助手。`-g` 装到用户全局，`-a` 选择助手。指定多个助手：

```bash
npx skills add qinjiangban/taiji-digital-minimalism -g -a cursor -a codex -a openclaw -a codebuddy
```

`--agent` 名称以 [官方列表](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) 为准（截至 2026-11-29）。和这里相关的有：Cursor `cursor`、Codex `codex`、OpenClaw / 龙虾 `openclaw`、CodeBuddy 腾讯云代码助手 `codebuddy`（全局 `~/.codebuddy/skills/`，项目 `.codebuddy/skills/`，[文档](https://www.codebuddy.cn/docs/cli/skills)）、Trae `trae`、Trae 国内版 `trae-cn`、Qoder `qoder`、Qoder 国内版 `qoder-cn`、通义灵码 Lingma `lingma`、Qwen Code `qwen-code`、Kimi Code CLI `kimi-code-cli`、MiniMax Code `minimax-code`、iFlow CLI `iflow-cli`、华为云 CodeArts Agent `codearts-agent`。

WorkBuddy（腾讯桌面 AI 助手）和 CodeBuddy 不是同一个产品，不在官方 `npx skills` 列表里，不要使用 `-a workbuddy`。手动安装：把包含 `SKILL.md`、`references/`、`scripts/`、`assets/` 的整个技能目录复制到 `%USERPROFILE%\.workbuddy\skills\`（Windows）或 `~/.workbuddy/skills/`（macOS）；或在新对话里让它从 https://github.com/qinjiangban/taiji-digital-minimalism 安装。千问办公、豆包电脑版也不在该列表里，需要在应用内手动安装。

**一句话安装**
打开[在线预览](https://qinjiangban.github.io/taiji-digital-minimalism/)，点「复制提示词」，把那段话发给能读写文件的助手。它会先执行 `npx skills add qinjiangban/taiji-digital-minimalism`（需要 Node.js 22.20+）。这条命令不适用时，再用 zip 或手动拷贝。

**命令不适用时**
WorkBuddy、千问办公、豆包电脑版，或助手跑不了 npx：下载 zip，解压，把含 `SKILL.md`、`references/`、`scripts/`、`assets/` 的整个目录放进技能目录。不确定位置就先问。

**直接用**
把 [`SKILL.md`](./SKILL.md) 的内容贴给任何模型，它就能按这套规范工作。

## 五条硬指标

判断一个界面是否合规，先看这五个数：

| 指标 | 上限 |
|---|---|
| 色相数量 | 0 |
| 一屏焦点 | 1 |
| 反相焦点面积 | ≤ 2% |
| 首屏留白 | ≥ 40% |
| 字重种类 | ≤ 3 |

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
│   └── taiji.py              tokens / contrast / audit
├── docs/                     在线预览页（GitHub Pages 源）
├── README.md
└── LICENSE
```

分工只有两条：**`SKILL.md` + `references/` + `scripts/` + `assets/` 是技能本体**，`docs/` 是给人看的落地页，不参与发版。

## 三个命令

装上之后，这三条能直接用在你的项目里：

```bash
# 生成双模 token，并输出对比度报告
python scripts/taiji.py tokens --out tokens.css

# 校验任意前景 / 背景的对比度
python scripts/taiji.py contrast --fg "#A3A3A0" --bg "#08090A"

# 扫描项目违规：出现色相 / 非法圆角 / 700+ 字重
python scripts/taiji.py audit ./src --strict
```

## English

**Taiji Digital Minimalism** — a design philosophy and system rooted in the Taiji worldview, expressed through monochrome frosted glass.

It ships a Field–Vessel–Signal build order, five design laws mapped to the Five Elements, eight component archetypes mapped to the trigrams, dual-mode design tokens, a shadcn/ui + Tailwind v4 implementation, and a 25-point review checklist.

Install with the standard command first (Node.js 22.20+). The site prompt tells an assistant to run that command, and to use a zip or a manual copy only when the command does not apply.

```bash
npx skills add qinjiangban/taiji-digital-minimalism
```

Omit `-a` to auto-detect installed agents; `-g` installs user-globally and `-a` selects an agent. Names follow the [official agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). WorkBuddy is a different product from CodeBuddy, so copy its skill folder to `%USERPROFILE%\.workbuddy\skills\` or `~/.workbuddy/skills/`. 千问办公 and 豆包电脑版 need an in-app install. Paste `SKILL.md` into a model when you are not installing the skill.

## 版本

所有版本在 [Releases](https://github.com/qinjiangban/taiji-digital-minimalism/releases)。
下载链接始终指向最新版，长期可用，不用 bookmark 具体版本。
