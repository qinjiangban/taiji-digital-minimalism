<p align="center">
  <img src="./logo.png" width="88" alt="太极数字极简主义" />
</p>

<h1 align="center">太极数字极简主义的设计哲学理念</h1>

<p align="center">
  以太极宇宙观为内核，以黑白灰毛玻璃为表层。<br />
  用最少的元素，承载最大的系统感。
</p>

<p align="center">
  <a href="https://github.com/qinjiangban/taiji-digital-minimalism/releases/latest/download/taiji-digital-minimalism.zip"><b>下载规范包 ↓</b></a>
  &nbsp;·&nbsp; 无依赖 &nbsp;·&nbsp; 随 Release 更新
</p>

![预览](./preview.png)

> 线上预览：开启 GitHub Pages（main / root）后，直接访问仓库站点即可。

---

## 这是什么

一个设计系统，也是一段可以直接发给模型的提示词。

装上它，模型会按这套规范产出；不装，把 `SKILL.md` 或首页那段提示词贴给任意模型，效果一样。

它解决三个问题：

- **判断依据**：不再用「高级」「大气」争论，每条规则都有可数判据。
- **跨介质一致**：UI、品牌、Figma、代码、视频，共用一套 token。
- **可验收**：25 项清单 + 打分表，评审只对着表说话。

## 四条硬指标

| 指标 | 上限 |
|---|---|
| 能量色面积 | ≤ 2% |
| 首屏留白 | ≥ 40% |
| 字重种类 | ≤ 3 |
| 一屏焦点 | 1 |

## 怎么用

**方式一 · 一句话安装**
打开站点首页，点「复制提示词」，把那段安装指令发给能读写文件的助手——它会自己下载、解压、确认生效。

**方式二 · 下载规范包**
下载 `taiji-digital-minimalism.zip`，导入到支持技能包的工具；或解压后放到你的技能目录。

**方式三 · 直接读**
[`SKILL.md`](./taiji-digital-minimalism/SKILL.md) 是完整规范，可直接作为上下文投喂。

## 里面有什么

```
taiji-digital-minimalism/
├── SKILL.md                  技能定义：三层结构 / 五行五律 / 八卦原型 / 工作流
├── references/
│   ├── 01-philosophy.md      宇宙观：为什么是太极
│   ├── 02-visual-system.md   视觉系统：色 / 字 / 间距 / 玻璃 / 动效
│   ├── 03-shadcn-ui.md       shadcn/ui + Tailwind v4 完整实现
│   ├── 04-figma.md           Figma 变量、组件库、交付规范
│   ├── 05-brand-graphic.md   品牌、平面、生图提示词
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
    └── taiji.py            tokens / contrast / audit
```

## 三个命令

```bash
# 生成双模 token，并输出对比度报告
python scripts/taiji.py tokens --preset danhuo --out tokens.css

# 校验任意前景/背景的对比度
python scripts/taiji.py contrast --fg "#A3A3A0" --bg "#08090A"

# 扫描项目违规：色相超预算 / 非法圆角 / 700+ 字重
python scripts/taiji.py audit ./src --strict
```

## English

**Taiji Digital Minimalism** — a design philosophy and system rooted in the Taiji worldview, expressed through monochrome frosted glass.

It ships a Field–Vessel–Signal build order, five design laws mapped to the Five Elements, eight component archetypes mapped to the trigrams, dual-mode design tokens, a shadcn/ui + Tailwind v4 implementation, and a 25-point review checklist.

Watch it, copy the prompt, or paste `SKILL.md` into any model.

## 版本管理

版本号**只写在一个地方**：`taiji-digital-minimalism/SKILL.md` 的 `version` 字段。
页面、README、下载链接都不写版本号，统一指向 `releases/latest`，所以不存在"多处不一致"。

仓库里只放源码，zip 由 Release 产出。下载地址恒定：

```
https://github.com/qinjiangban/taiji-digital-minimalism/releases/latest/download/taiji-digital-minimalism.zip
```

**发新版本只做两步：**

```bash
# 1. 改 SKILL.md 里的 version
# 2. 用同一个值打标签并推送，避免手抄出错
VERSION=$(grep -m1 '^version:' taiji-digital-minimalism/SKILL.md | sed 's/version:[[:space:]]*//' | tr -d '')
git tag "v$VERSION" && git push origin "v$VERSION"
```

标签推上去后，Actions 自动校验标签与 `version` 是否一致 → 打包 → 创建 Release（附 `SHA256SUMS.txt`）。
版本历史见 [Releases](https://github.com/qinjiangban/taiji-digital-minimalism/releases)。
