# 05 · 品牌 · 平面 · 图像

> 这一份是「怎么让它成为一个品牌，而不只是一套 UI」。适用于 Logo、VI、海报、封面、社媒图、AI 生图。

---

## 一、品牌三原语

整个品牌只允许三种基本形。任何视觉资产都由它们构成。

| 原语 | 形 | 含义 | 用法 |
|---|---|---|---|
| **圆** | 完整的圆、弧、环 | 系统、循环、完整 | 主视觉、图标底、头像框、加载态 |
| **线** | 1px 直线、刻度、坐标 | 秩序、测量、理性 | 分隔、网格、图表轴、装饰刻度 |
| **点** | 4–6px 实心圆 | 意识、焦点、生 | 状态、标点、视觉锚点 |

**比例纪律**：一张画面里，圆与线是结构（占 90% 视觉面积），点是焦点（≤2%）。没有点，画面死；点太多，画面吵。

---

## 二、Logo 构造

### 2.1 构造法：负空间太极

不要直接画太极图。用两个等半径的圆做**负空间切分**，让「S」曲线自然浮现。

```
1. 画一个正方形，内切一个正圆（直径 D）
2. 以 D/2 为半径，在垂直中轴上下各画一个圆，圆心距为 D/2
3. 用这两个圆对主圆做「减去」，得到 S 形分界
4. 在两个小圆的圆心各放一个 r = D/12 的反色点
5. 全部转为单色填充（阴场用白，阳场用黑）
```

导出为 SVG，路径合并为单一路径，`fill="currentColor"`。

### 2.2 规范

| 项 | 规定 |
|---|---|
| 最小尺寸 | 数字 24px / 印刷 8mm（低于此改用简化标） |
| 安全区 | 四周 ≥ D/4（D 为标志外接圆直径） |
| 允许色 | 单色：墨 1 / 场色。**不做渐变、不做双色** |
| 组合 | 横版：标 + 字距 +8% 的字标，间距 0.5D；竖版：标上字下 |
| 禁止 | 描边化、加阴影、加发光、旋转、拉伸、放入圆角方块里做成 App Icon 后再加阴影 |

### 2.3 简化标
≤24px 时，S 曲线会糊。改用：**一个实心圆 + 一个反色小圆缺口**（像月相）。只有两个形，缩到 16px 仍可辨。

---

## 三、色彩配比（最重要的一个数）

```
场       92%
器        7%
墨 1 标记 ≤1%
```

这不是建议，是硬指标。任何一张品牌图，先按这个比例铺，再往里加内容。

注意第三个是**明度**贡献，不是颜色：无彩版没有能量色，标记点只是墨 1 的一个 4–6px 实心圆。场与器之间靠墨阶拉开，靠的是明度差，而明度差必须可测。

自检方法：把图导出为 64×64 缩略图。全图应只呈现灰阶；再把缩略图转成灰度，若此时仍能立刻找到那个点，就算合格。找不到，说明明度差不够，回到场与器的取值重算。

---

## 四、平面构图四式

所有海报、封面、Banner 从这四式里选一式，不要混。

### 式一 · 一分为二
画面被一条**看不见的**中轴分成两半，一半场、一半器，或一半满、一半空。
- 适用：对比、对立、双主体。
- 关键：分界不画线，靠明度差。

### 式二 · 中宫留白
主体极小，置于正中偏上，四周大量留白（≥70%）。
- 适用：宣言式海报、品牌主张、发布会主视觉。
- 关键：主体必须极精致（一个字、一个圆、一个数字），否则会显得「没做完」。

### 式三 · 偏置焦点
主体放在三分线交点，另一侧用细线或刻度平衡。
- 适用：信息型海报、报告封面。
- 关键：留白一侧必须有「极轻的结构」（一条线、一个坐标），否则会失衡。

### 式四 · 满场一点
整幅深色场，只有一个小亮点。
- 适用：氛围图、社媒封面、视频封面。
- 关键：场的质感必须够（颗粒、极缓渐变），否则就是一块纯黑。

---

## 五、版式参数

### 海报（A 系列 / 1080×1440）
- 边距：短边 × 8%（A2 约 34mm）——**大留白是这类海报的命**。
- 标题：占宽 ≤ 70%，字号按「标题高度 ≈ 画面高 × 12%」定。
- 信息块：集中在下方 1/5，用 12/Label 全大写字距 +8%。
- 页脚：一条 hairline + 三行小字（日期、地点、主办）。

### 报告 / 白皮书封面
- 上半 2/3 场，下半 1/3 器（或反之）。
- 标题左对齐，基线落在黄金分割处（距顶 38%）。
- 只放一个标记元素：一个墨 1 实心点，或一条 1px 墨 1 竖线。

### 名片
- 90×54mm，单面场色，单面器色。
- 正面只有 Logo + 姓名（15pt），背面只有一行联系方式（8pt，字距 +6%）。
- **不印二维码在正面。**

### PPT / 提案
- 16:9，边距 64px，标题区高 96px。
- 每页一个主张（一句话），不超过 20 字。
- 图表用黑灰阶 + 一处墨 1 反相高亮「你想让观众看的那个数」（其余降至墨 2/墨 3）。
- 禁：彩色图标、圆角卡片堆叠、渐变背景、阴影。

---

## 六、图像处理规范

| 项 | 规定 |
|---|---|
| 饱和度 | 降至 0（完全去彩）。只靠明度与颗粒分层 |
| 对比 | 提黑位，压高光（不要死白） |
| 颗粒 | 加 3–5% 胶片颗粒，与界面一致 |
| 暗角 | 轻微 `radial-gradient`，中心亮、边缘暗 15–35% |
| 裁切 | 优先圆形 / 正方形；横幅裁切保留主体偏置 |

**黑白不等于去饱和。** 好的黑白有冷暖：暗部偏冷（微蓝），亮部偏暖（微黄）。导出前用曲线分离通道微调。

---

## 七、AI 生图提示词

### 7.1 公式

```
[主体] + [场] + [光] + [材质] + [构图] + [质感] + [限制]
```

顺序不能乱：先定场，再定光，最后定质感。这正好对应「先立场，后造器，再发息」。

### 7.2 通用尾缀（每次都加）

```
monochrome near-black field #08090A, single soft light source from upper left,
frosted glass material, generous negative space 60%, fine 35mm film grain,
subtle atmospheric haze, editorial minimalism, pure monochrome greyscale,
no text, no letters, no watermark, no logo, no neon, no purple gradient,
no rainbow, no glossy 3D render, no cartoon
```

### 7.3 四个可直接用的场景

**A. 品牌主视觉（4:5）**
```
a single perfect circle of frosted glass floating in an infinite near-black void,
one thin cool white light grazing its lower edge, volumetric haze,
centered composition with 65% negative space, ultra minimal, cinematic still,
--ar 4:5
```

**B. 产品界面氛围图（16:9）**
```
a dark minimal software interface floating in space, thin 1px hairlines,
frosted glass panels layered two deep, one small white status dot,
soft top light, deep shadows, calm and orderly, no text,
shot on 85mm, shallow depth of field, --ar 16:9
```

**C. 东方意境（3:4）**
```
a single ink-black circle on warm rice-paper white, one hairline vertical stroke,
soft diffuse daylight, paper fiber texture, 80% empty space,
traditional Chinese ink painting meets Swiss minimalism, no text, --ar 3:4
```

**D. 视频封面（9:16）**
```
vertical composition, deep charcoal field, a human silhouette from behind
facing a faint circular light, heavy negative space at top for title,
film grain, strict monochrome with one bright highlight,
no text, no face visible, --ar 9:16
```

### 7.4 生图禁令

- 禁止出现文字（AI 生成的文字 99% 是错的，标题后期加）。
- 禁止紫蓝渐变、霓虹光、玻璃拟态插画、卡通吉祥物。
- 禁止「科技感」常见的粒子爆炸、DNA 螺旋、蓝色地球。
- 禁止多人脸（会抢焦点，且容易崩）。

---

## 八、导出与交付

| 用途 | 格式 | 规格 |
|---|---|---|
| Logo | SVG（单色，`currentColor`） | 24 / 48 / 256 三版 PNG 备用 |
| 界面图 | PNG @2x | 长边 ≤ 3200 |
| 印刷 | PDF/X-4，CMYK | 黑色用 K100 或 四色黑 C60 M50 Y40 K100（大面积） |
| 社媒 | JPG q88 | sRGB |
| 视频封面 | PNG | 1080×1440（4:5）或 1080×1920（9:16） |

**印刷注意**：屏幕上的 `#08090A` 印出来会发灰。大面积黑必须用四色黑配方，小字用 K100。这是这套系统在印刷上唯一的破格点，必须在交付说明里写明。

---

## 九、品牌语气（Tone of Voice）

视觉克制，语言也必须克制。

| 要 | 不要 |
|---|---|
| 陈述句，短 | 感叹句、营销腔 |
| 具体数字 | 「极致」「颠覆」「赋能」 |
| 留白（句号多，逗号少） | 长定语从句 |
| 说清一件事 | 一次说五件事 |

例：
- ✅「3 秒完成部署。不需要配置。」
- ❌「基于全新架构打造的极致轻量部署体验，赋能每一位开发者！」

**文案长度也是一种留白。** 能用 8 个字说清，就不要用 18 个。
