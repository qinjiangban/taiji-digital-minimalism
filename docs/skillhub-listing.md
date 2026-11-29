# SkillHub 上架资料 · 太极数字极简主义

> 提交入口：应用内「技能」页 → 卡片右上「更新版本」
> 上架包：**从云端下载**，不要用本地 `dist/` ——
> https://github.com/qinjiangban/taiji-digital-minimalism/releases/latest/download/taiji-digital-minimalism.zip
> 图标：`docs/icon.png`（512×512 RGBA，暗场底 + 白太极，源文件 `docs/icon.svg`）

---

## 一、基础字段

| 字段 | 值 |
|---|---|
| Skill 名称 | 太极数字极简主义 |
| 英文名 / slug | `taiji-digital-minimalism` |
| 版本 | 见 `SKILL.md` frontmatter 的 `version`（与 GitHub latest Release 一致） |
| 分类 | 设计 / 前端 / 品牌视觉 |
| 作者 | 覃江扮 |
| 主页 | https://github.com/qinjiangban/taiji-digital-minimalism |
| 在线预览 | https://qinjiangban.github.io/taiji-digital-minimalism/ |
| 下载包 | https://github.com/qinjiangban/taiji-digital-minimalism/releases/latest/download/taiji-digital-minimalism.zip |
| 许可证 | MIT |
| 图标 | `docs/icon.png` |

---

## 二、一句话简介（≤30 字）

> 一套可以照着做、可以拿去验收的黑白灰毛玻璃设计系统。

备选：

- 先立场、后造器、再发息：把东方美学拆成可执行的数值。
- 不是贴个太极图，是让界面的结构本身符合太极。

---

## 三、详细描述

### 它解决什么

做设计时最常卡住的不是不会画，是说不清：

- 这个页面为什么显得高级，那个为什么显得廉价
- 同一款产品，官网、App、海报、视频为什么像四个团队做的
- 改完之后，怎么判断是真的改好了

这套规范把三件事变成可执行的：**判断有依据、跨介质有共同语言、交付有验收标准**。

### 核心结构

**场 · 器 · 息**——所有界面都由三层构成，顺序不可颠倒。先定背景与留白（场），再造容器与玻璃（器），最后落信息与焦点（息）。开工前必须回答三问：场在哪、器几层、息的一点在哪。答不出第三问就不许开始画。

**五行五律**——五条法则各自附带可检验的判据，不是感觉而是数值。焦点律要求一屏只有一个最强焦点；承载律要求容器永远弱于它装的内容；克制律要求一个元素只用一种强调手段。

**八卦八类**——组件不按功能分类，按它在界面中的角色分类。团队争论「该做卡片还是浮层」时，问一句「它是山还是泽」，答案立刻清楚。

### 无彩

全套系统零色相。焦点不靠颜色，靠墨 1 的反相：阴场是白点，阳场是黑点，同一个 token 自动反相。状态（错误 / 警告 / 成功）用「符号 + 文案 + 明度」三重编码，绝不靠红绿灯单独传意。

这不是审美洁癖。颜色是最省力也最廉价的注意力手段，它借的是债；把对比度压到明度本身上，界面的秩序才不依赖某一个色值活着。

### 可直接用的东西

- 双模设计 token（CSS 变量，`@import` 即用）
- shadcn/ui + Tailwind v4 主题文件，整体替换 `globals.css`
- React 组件：`Field` / `Vessel` / `MarkDot` / `YinYangToggle`
- 负空间太极标 SVG，单路径、`currentColor`
- Figma 变量、组件库、交付规范
- 竖屏视频排版与字幕动效参数
- 25 项验收清单与 100 分评分表
- 命令行工具：生成 token、校验 WCAG 对比度、扫描违规

### 适用场景

产品 UI、品牌视觉、平面与海报、Figma 设计系统、shadcn/ui 前端实现、视频排版与字幕。当需要「高级感 / 极简 / 黑白灰 / 毛玻璃 / 苹果风 / 东方美学 / 克制」的视觉，或要为产品建立视觉世界观、设计规范、评审既有界面时使用。

### 不适用

- 需要强烈情绪表达的营销物料（这套系统刻意反情绪）
- 儿童、游戏、娱乐类产品（明度克制会显得冷淡）
- 已经有一套成熟品牌色的产品（本系统会要求把品牌色转灰阶）

---

## 四、触发词

高级感、极简、黑白灰、毛玻璃、苹果风、东方美学、克制、科技感、设计规范、设计系统、视觉世界观、组件库、配色、评审界面、太极

---

## 五、上架检查清单

- [x] `SKILL.md` frontmatter 合规（name / description / agent_created）
- [x] 官方 `quick_validate.py` 通过（`Skill is valid!`）
- [x] 发布包由 CI 产出，顶层目录 `taiji-digital-minimalism/`
- [x] 打包规则唯一：`scripts/pack.py`，CI 与本机同一支命令，无第二套
- [x] 包内 21 文件，含 README 与 LICENSE，无 `.git` / `__pycache__` / `docs`
- [x] 版本号以 `SKILL.md` 的 `version` 为唯一来源，与 GitHub latest Release 的 tag 一致
- [x] 上架包取自云端 latest 下载链接，不是本地 `dist/`
- [x] 本地 `pack.py --check` 通过，SHA256 与云端 `SHA256SUMS.txt` 可对
- [x] 三个子命令实测可跑（`tokens` / `contrast` / `audit`）
- [x] 全仓 audit 0 错误 0 提示（含 showcase 与落地页运行时核验）
- [x] 图标 512×512 RGBA，明暗底均可辨，16px 仍可识
- [x] 品牌标位图结构正确：中轴取样 7 段明暗交替
- [x] 简化标为真月相（`d+r=104 > R=88`，咬入 9.1% D）
- [x] MIT 许可证
- [x] 已上架 v1.0.2，本次为版本更新
- [ ] 点「更新版本」提交（由本人操作）
- [ ] 过三线安全审核（内容合规 / 漏洞扫描 / 模型安全）

---

## 六、审核关注点自查

平台会跑「内容合规过滤 + 科恩实验室漏洞扫描 + 云鼎实验室 AI 模型安全评估」三线审核。本包的自查：

- **无网络请求**：`scripts/taiji.py` 只用标准库，不发起任何 HTTP 调用。
- **无文件系统风险**：只读扫描指定路径，`audit` 不写文件；`tokens --out` 需显式指定输出路径。
- **无凭据**：不含任何 key、token、账号信息。
- **无可执行二进制**：只有 Python 脚本与静态资源。
- **无外链风险**：文档中的链接仅指向项目自身仓库与演示页。