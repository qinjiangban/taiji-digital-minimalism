<p align="center">
  <img src="./logo.png" width="88" alt="阴阳极简" />
</p>

<h1 align="center">阴阳极简设计理念</h1>

<p align="center">
  以太极宇宙观为内核，以黑白灰毛玻璃为表层。<br />
  用最少的元素，承载最大的系统感。
</p>

<p align="center">
  <a href="https://github.com/qinjiangban/yinyang-minimal-design/raw/main/yinyang-minimal-design.zip"><b>下载技能包 ↓</b></a>
  &nbsp;·&nbsp; v1.0.0 &nbsp;·&nbsp; 159 KB &nbsp;·&nbsp; 无依赖
</p>

![预览](./preview.png)

> 预览页：[`index.html`](./index.html)。开启 GitHub Pages（main / root）后可直接访问，
> 也可把 `index.html` 放到任意静态托管。

---

## 这是什么

一个可安装的 **WorkBuddy 技能**，同时是一份公开的设计规范。
装上它，AI 会按这套系统做界面；不装，把 `SKILL.md` 贴给任何模型也一样生效。

它解决三个问题：

- **判断依据**：不再用「高级」「大气」争论，每条规则都有可数的判据。
- **跨介质一致**：UI、品牌、Figma、代码、视频，共用一套 token。
- **可验收**：25 项清单 + 打分表，评审只对着表说话。

## 四条硬指标

| 指标 | 上限 |
|---|---|
| 能量色面积 | ≤ 2% |
| 首屏留白 | ≥ 40% |
| 字重种类 | ≤ 3 |
| 一屏焦点 | 1 |

## 安装

**方式一 · 装进 WorkBuddy**
下载 `yinyang-minimal-design.zip` → WorkBuddy → 技能 → 上传技能包。

**方式二 · 命令行**

```bash
unzip yinyang-minimal-design.zip -d ~/.workbuddy/skills/
```

**方式三 · 零安装**
把 [`SKILL.md`](./yinyang-minimal-design/SKILL.md) 的内容直接贴给任意模型。

## 里面有什么

```
yinyang-minimal-design/
├── SKILL.md                  技能定义：三层结构 / 五行五律 / 八卦原型 / 工作流
├── references/
│   ├── 01-philosophy.md      宇宙观：为什么是太极
│   ├── 02-visual-system.md   视觉系统：色 / 字 / 间距 / 玻璃 / 动效
│   ├── 03-shadcn-ui.md       shadcn/ui + Tailwind v4 完整实现
│   ├── 04-figma.md           Figma 变量、组件库、交付规范
│   ├── 05-brand-graphic.md   品牌、平面、AI 生图提示词
│   ├── 06-video-visual.md    竖屏视频排版与字幕动效
│   └── 07-review.md          25 项验收清单与评分
├── assets/
│   ├── tokens.css            双模 token，可直接引入
│   ├── shadcn-globals.css    替换即用的主题文件
│   ├── glass.tsx             Field / Vessel / EmberDot / YinYangToggle
│   ├── taiji-mark.svg        负空间太极标
│   ├── taiji-grid.svg        构图网格
│   ├── logo.png              品牌标 1:1
│   └── showcase.html         全系统演示页
└── scripts/
    └── yinyang.py            tokens / contrast / audit
```

## 三个命令

```bash
# 生成双模 token，并输出对比度报告
python scripts/yinyang.py tokens --preset danhuo --out tokens.css

# 校验任意前景/背景的对比度
python scripts/yinyang.py contrast --fg "#A3A3A0" --bg "#08090A"

# 扫描项目违规：色相超预算 / 非法圆角 / 700+ 字重
python scripts/yinyang.py audit ./src --strict
```

## English

**Yin-Yang Minimalism** — a design philosophy and system rooted in the Taiji worldview, expressed through monochrome frosted glass.

It ships a Field–Vessel–Signal build order, five design laws mapped to the Five Elements, eight component archetypes mapped to the trigrams, dual-mode design tokens, a shadcn/ui + Tailwind v4 implementation, and a 25-point review checklist.

Install as a WorkBuddy skill, or paste `SKILL.md` into any model.

## 作者

覃江扮 · [jiangban.eth](https://jiangban.eth.limo) · [@qinjiangban](https://github.com/qinjiangban)

页面演示：[jiangban.eth.limo/yin-yang/](https://jiangban.eth.limo/yin-yang/)
