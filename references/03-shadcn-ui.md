# 03 · shadcn/ui + Tailwind 实现

> 这一份是「怎么落地成代码」。目标：把任意 shadcn/ui 项目在 20 分钟内改造成太极数字极简主义。

---

## 一、迁移七步

1. 备份 `app/globals.css`。
2. 用 `assets/shadcn-globals.css` 的内容整体替换 `globals.css`（或只替换 `:root` / `.dark` 两段）。
3. 确认 `tailwindcss` 为 v4。v3 项目见第七节。
4. 挂上 `ThemeProvider`（`next-themes`），`attribute="class"`，`disableTransitionOnChange`。
5. 给 `<body>` 加 `className="tj-field tj-grain"`。
6. 逐个把组件里的 `bg-white` / `bg-gray-*` / `shadow-md` / `text-gray-500` 换成语义 token（对照下表）。
7. 跑 `python scripts/taiji.py audit ./src` 扫一遍残留。

### 替换对照表

| 常见写法 | 换成 |
|---|---|
| `bg-white` / `bg-black` | `bg-background` / `bg-card` |
| `bg-gray-50/100/200` | `bg-tj-vessel-2` / `bg-tj-vessel-3` |
| `text-gray-900` | `text-foreground` |
| `text-gray-500` | `text-tj-ink-2` |
| `text-gray-400` | `text-tj-ink-3` |
| `border-gray-200` | `border-border` |
| `shadow-sm` / `shadow-md` / `shadow-lg` | 删除。需要浮起时用 `shadow-[var(--tj-shadow)]` |
| `rounded-lg`（默认 8px） | 本主题下 `rounded-lg` = 20px，`rounded-sm` = 8px |
| `bg-blue-600` | `bg-primary`（阴场白、阳场黑的反相按钮） |
| `bg-red-500` | `text-destructive` 或 `bg-destructive`（映射到离火） |

---

## 二、globals.css（Tailwind v4 完整版）

```css
@import "tailwindcss";
@custom-variant dark (&:is(.dark *));

/* ============ 阳 · Light ============ */
:root {
  /* 场 */
  --tj-field: #F7F6F3;
  /* 器 */
  --tj-vessel-1: #FFFFFF;
  --tj-vessel-2: #FBFAF8;
  --tj-vessel-3: #F1F0EC;
  /* 墨 */
  --tj-ink-1: #121316;
  --tj-ink-2: #5C5D61;
  --tj-ink-3: #6C6D71;
  /* 界 */
  --tj-hairline: rgba(18, 19, 22, 0.07);
  --tj-hairline-strong: rgba(18, 19, 22, 0.12);
  /* 玻璃 */
  --tj-glass: rgba(255, 255, 255, 0.62);
  --tj-glass-2: rgba(255, 255, 255, 0.78);
  --tj-glass-3: rgba(250, 250, 248, 0.86);
  /* 离火 */
  --tj-ember: #C4402C;
  --tj-ember-text: #C4402C;   /* 文字用；标记用 --tj-ember */
  --tj-ember-6: color-mix(in oklab, var(--tj-ember) 6%, transparent);
  --tj-ember-12: color-mix(in oklab, var(--tj-ember) 12%, transparent);
  --tj-ember-45: color-mix(in oklab, var(--tj-ember) 45%, transparent);
  /* 影 */
  --tj-shadow: 0 16px 48px -16px rgba(18, 19, 22, 0.10);
  /* 动 */
  --tj-ease: cubic-bezier(0.22, 1, 0.36, 1);

  /* ---- shadcn 语义映射 ---- */
  --background: var(--tj-field);
  --foreground: var(--tj-ink-1);
  --card: var(--tj-vessel-1);
  --card-foreground: var(--tj-ink-1);
  --popover: var(--tj-vessel-1);
  --popover-foreground: var(--tj-ink-1);
  --primary: var(--tj-ink-1);
  --primary-foreground: #FAFAF8;
  --secondary: var(--tj-vessel-3);
  --secondary-foreground: var(--tj-ink-1);
  --muted: var(--tj-vessel-2);
  --muted-foreground: var(--tj-ink-3);
  --accent: color-mix(in oklab, var(--tj-ink-1) 5%, transparent);
  --accent-foreground: var(--tj-ink-1);
  --destructive: var(--tj-ember);
  --border: var(--tj-hairline);
  --input: var(--tj-hairline);
  --ring: var(--tj-ember-45);
  --radius: 12px;

  color-scheme: light;
}

/* ============ 阴 · Dark ============ */
.dark {
  --tj-field: #08090A;
  --tj-vessel-1: #101113;
  --tj-vessel-2: #17181B;
  --tj-vessel-3: #1F2125;
  --tj-ink-1: #F2F2F0;
  --tj-ink-2: #A3A3A0;
  --tj-ink-3: #80817C;
  --tj-hairline: rgba(255, 255, 255, 0.08);
  --tj-hairline-strong: rgba(255, 255, 255, 0.14);
  --tj-glass: rgba(255, 255, 255, 0.045);
  --tj-glass-2: rgba(22, 23, 26, 0.72);
  --tj-glass-3: rgba(8, 9, 10, 0.80);
  --tj-ember-text: #CA5341;   /* 阴场需提亮以达 4.5:1 */
  --tj-shadow: 0 24px 64px -16px rgba(0, 0, 0, 0.55);

  --background: var(--tj-field);
  --foreground: var(--tj-ink-1);
  --card: var(--tj-vessel-1);
  --card-foreground: var(--tj-ink-1);
  --popover: var(--tj-vessel-1);
  --popover-foreground: var(--tj-ink-1);
  --primary: var(--tj-ink-1);
  --primary-foreground: #0A0B0C;
  --secondary: var(--tj-vessel-3);
  --secondary-foreground: var(--tj-ink-1);
  --muted: var(--tj-vessel-2);
  --muted-foreground: var(--tj-ink-3);
  --accent: rgba(255, 255, 255, 0.05);
  --accent-foreground: var(--tj-ink-1);
  --destructive: var(--tj-ember);
  --border: var(--tj-hairline);
  --input: var(--tj-hairline);
  --ring: var(--tj-ember-45);
  --radius: 12px;

  color-scheme: dark;
}

/* ============ 主题暴露给 Tailwind ============ */
@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-card: var(--card);
  --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);
  --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent);
  --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-ring: var(--ring);

  --color-tj-field: var(--tj-field);
  --color-tj-vessel-1: var(--tj-vessel-1);
  --color-tj-vessel-2: var(--tj-vessel-2);
  --color-tj-vessel-3: var(--tj-vessel-3);
  --color-tj-ink-1: var(--tj-ink-1);
  --color-tj-ink-2: var(--tj-ink-2);
  --color-tj-ink-3: var(--tj-ink-3);
  --color-tj-ember: var(--tj-ember);
  --color-tj-ember-text: var(--tj-ember-text);
  --color-tj-hairline: var(--tj-hairline);

  /* 圆角五档，覆盖 shadcn 默认的 calc 链 */
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 20px;
  --radius-xl: 28px;

  --font-sans: "PingFang SC", "HarmonyOS Sans SC", "Source Han Sans SC",
               "Noto Sans SC", "Inter", -apple-system, BlinkMacSystemFont,
               system-ui, sans-serif;
  --font-mono: "SF Mono", "JetBrains Mono", "Roboto Mono", ui-monospace, monospace;

  --ease-tai: cubic-bezier(0.22, 1, 0.36, 1);
  --shadow-yy: var(--tj-shadow);
  --blur-glass: 24px;
}

/* ============ 基础层 ============ */
@layer base {
  * { @apply border-border outline-ring/50; }

  html {
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
    text-rendering: optimizeLegibility;
  }

  body {
    @apply bg-background text-foreground;
    font-family: var(--font-sans);
    font-feature-settings: "kern" 1, "liga" 1;
    letter-spacing: 0;
  }

  /* 数字等宽，表格与价格必需 */
  .tabular, table, [data-numeric] {
    font-variant-numeric: tabular-nums;
  }

  ::selection {
    background: var(--tj-ember-12);
    color: var(--tj-ink-1);
  }

  /* 滚动条：细到几乎不存在 */
  ::-webkit-scrollbar { width: 8px; height: 8px; }
  ::-webkit-scrollbar-track { background: transparent; }
  ::-webkit-scrollbar-thumb {
    background: var(--tj-hairline-strong);
    border-radius: 999px;
    border: 2px solid transparent;
    background-clip: content-box;
  }

  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: .01ms !important;
      animation-iteration-count: 1 !important;
      transition-duration: .01ms !important;
    }
  }
}

/* ============ 组件层 ============ */
@layer components {
  /* 场：任何页面的最外层 */
  .tj-field {
    position: relative;
    isolation: isolate;              /* 建立层叠上下文，玻璃才不会错位 */
    background-color: var(--tj-field);
    min-height: 100dvh;
  }

  /* 颗粒：场必须有质感，但不能脏 */
  .tj-grain::after {
    content: "";
    position: absolute;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    opacity: 0.022;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='3'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");
    mix-blend-mode: overlay;
  }
  .dark .tj-grain::after { opacity: 0.035; }

  /* 器：玻璃三档 */
  .tj-glass-1 {
    background: var(--tj-glass);
    -webkit-backdrop-filter: blur(24px) saturate(180%);
    backdrop-filter: blur(24px) saturate(180%);
    border: 1px solid var(--tj-hairline);
  }
  .tj-glass-2 {
    background: var(--tj-glass-2);
    -webkit-backdrop-filter: blur(40px) saturate(170%);
    backdrop-filter: blur(40px) saturate(170%);
    border: 1px solid var(--tj-hairline);
    box-shadow: var(--tj-shadow);
  }
  .tj-glass-3 {
    background: var(--tj-glass-3);
    -webkit-backdrop-filter: blur(64px) saturate(160%);
    backdrop-filter: blur(64px) saturate(160%);
    border: 1px solid var(--tj-hairline);
  }

  /* 阳中之阴：呼吸的能量点。一个界面只允许一个 */
  .tj-ember-dot {
    width: 6px;
    height: 6px;
    border-radius: 999px;
    background: var(--tj-ember);
    box-shadow: 0 0 16px var(--tj-ember-45);
    animation: tj-breathe 4s ease-in-out infinite;
  }
  @keyframes tj-breathe {
    0%, 100% { opacity: .55; transform: scale(1); }
    50%      { opacity: 1;   transform: scale(1.06); }
  }
}
```

---

## 三、组件配方

### 3.1 Button

```tsx
// components/ui/button.tsx
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const buttonVariants = cva(
  [
    "inline-flex items-center justify-center gap-2 whitespace-nowrap select-none",
    "rounded-sm text-[15px] font-medium tracking-[0]",
    "transition-[background-color,color,opacity,transform] duration-[120ms] ease-tai",
    "active:scale-[.985]",
    "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background",
    "disabled:pointer-events-none disabled:opacity-40",
    "[&_svg]:size-4 [&_svg]:shrink-0",
  ].join(" "),
  {
    variants: {
      variant: {
        // 震 · 主行动：反相填充，不用品牌色。全屏不超过 1 个
        primary: "bg-primary text-primary-foreground hover:opacity-88",
        secondary: "bg-secondary text-secondary-foreground hover:bg-tj-vessel-3",
        ghost: "text-tj-ink-2 hover:bg-accent hover:text-tj-ink-1",
        outline: "border border-border text-tj-ink-1 hover:bg-accent",
        // 离火只做文字与浅底，永不做实心填充
        ember: "text-tj-ember-text hover:bg-tj-ember-6",
        link: "text-tj-ink-1 underline-offset-4 hover:underline",
      },
      size: {
        sm: "h-8 rounded-sm px-3 text-[13px]",
        md: "h-10 px-4",
        lg: "h-12 rounded-md px-6 text-[17px]",
        icon: "size-10",
      },
    },
    defaultVariants: { variant: "primary", size: "md" },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {}

export function Button({ className, variant, size, ...props }: ButtonProps) {
  return <button className={cn(buttonVariants({ variant, size }), className)} {...props} />;
}
```

### 3.2 Card（艮 · 山）

```tsx
export function Card({ className, ...props }: React.ComponentProps<"div">) {
  return (
    <div
      className={cn("rounded-lg border border-border bg-card p-6", className)}
      {...props}
    />
  );
}

export function CardTitle({ className, ...props }: React.ComponentProps<"h3">) {
  return <h3 className={cn("text-[24px] leading-[1.25] tracking-[-0.01em] font-medium text-tj-ink-1", className)} {...props} />;
}

export function CardDescription({ className, ...props }: React.ComponentProps<"p">) {
  return <p className={cn("mt-2 text-[15px] leading-[1.5] text-tj-ink-2", className)} {...props} />;
}
```

卡片**不加阴影**。它与场的区分只靠 `bg-card` 的明度差 + 一条 hairline。

### 3.3 Input（坎 · 水）

```tsx
export function Input({ className, ...props }: React.ComponentProps<"input">) {
  return (
    <input
      className={cn(
        "flex h-10 w-full rounded-sm bg-transparent px-3 text-[15px] text-tj-ink-1",
        "border border-border",
        "placeholder:text-tj-ink-3",
        "transition-colors duration-[120ms] ease-tai",
        "hover:border-[var(--tj-hairline-strong)]",
        "focus-visible:outline-none focus-visible:border-[var(--tj-ember-45)] focus-visible:ring-2 focus-visible:ring-[var(--tj-ember-12)]",
        "disabled:cursor-not-allowed disabled:opacity-40",
        className
      )}
      {...props}
    />
  );
}
```

输入框**无填充**。填充会让「器」比「息」更强，违反承载律。

### 3.4 Dialog（兑 · 泽）

```tsx
<DialogContent
  className={cn(
    "tj-glass-2 rounded-xl p-8",
    "text-tj-ink-1",
    "duration-[240ms] ease-tai",
    "data-[state=open]:animate-in data-[state=closed]:animate-out",
    "data-[state=open]:fade-in-0 data-[state=closed]:fade-out-0",
    "data-[state=open]:zoom-in-[.98] data-[state=closed]:zoom-out-[.98]"
  )}
>
```

遮罩层：

```tsx
<DialogOverlay className="fixed inset-0 z-50 bg-black/40 backdrop-blur-[2px] data-[state=open]:animate-in data-[state=open]:fade-in-0" />
```

### 3.5 Tabs

```tsx
// 指示器用离火 2px 细线，不用胶囊填充
<TabsList className="h-10 gap-8 border-b border-border bg-transparent p-0">
  <TabsTrigger
    className={cn(
      "rounded-none border-b-2 border-transparent bg-transparent px-0 pb-3 pt-2",
      "text-[15px] text-tj-ink-2 transition-colors duration-[120ms]",
      "data-[state=active]:border-tj-ember data-[state=active]:text-tj-ink-1"
    )}
  >
```

### 3.6 Badge

```tsx
// 胶囊 + 浅底 + 无边框
<span className="inline-flex h-6 items-center gap-1.5 rounded-full bg-secondary px-2.5 text-[12px] font-medium text-tj-ink-2">
  <span className="tj-ember-dot size-1.5" /> 进行中
</span>
```

---

## 四、布局原语

```tsx
// 场：页面最外层
<main className="tj-field tj-grain">
  <div className="mx-auto w-full max-w-[1200px] px-6 md:px-16">
    {/* 器 */}
    <section className="mt-24 grid gap-6 md:grid-cols-12">
      <article className="md:col-span-7 rounded-lg border border-border bg-card p-8">
        {/* 息 */}
        <h2 className="text-[32px] leading-[1.15] tracking-[-0.015em] text-tj-ink-1">标题</h2>
        <p className="mt-4 max-w-[560px] text-[15px] leading-[1.6] text-tj-ink-2">正文</p>
      </article>
      <aside className="md:col-span-5 rounded-lg border border-border bg-tj-vessel-2 p-8">
        {/* 器的第二层：明度差，不加边 */}
      </aside>
    </section>
  </div>
</main>
```

**间距速记**：区块之间 `mt-24`（96px）/ `mt-32`（128px）；卡片之间 `gap-6`（24px）；卡片内部 `p-8`（32px）。

---

## 五、主题切换

```tsx
// app/providers.tsx
"use client";
import { ThemeProvider } from "next-themes";

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <ThemeProvider attribute="class" defaultTheme="dark" disableTransitionOnChange>
      {children}
    </ThemeProvider>
  );
}
```

```tsx
// components/yin-yang-toggle.tsx
"use client";
import { useTheme } from "next-themes";
import { useEffect, useState } from "react";

export function YinYangToggle() {
  const { resolvedTheme, setTheme } = useTheme();
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);
  if (!mounted) return <div className="size-9" />;

  const isDark = resolvedTheme === "dark";
  return (
    <button
      aria-label={isDark ? "切换到明场" : "切换到暗场"}
      onClick={() => setTheme(isDark ? "light" : "dark")}
      className="group relative size-9 rounded-full border border-border transition-colors duration-[120ms] hover:bg-accent"
    >
      <span
        className="absolute left-1/2 top-1/2 size-3 -translate-x-1/2 -translate-y-1/2 rounded-full transition-transform duration-[240ms] ease-tai"
        style={{
          background: isDark ? "var(--tj-ink-1)" : "var(--tj-ink-1)",
          clipPath: isDark
            ? "none"
            : "polygon(100% 0, 100% 100%, 50% 100%, 50% 50%, 0 50%, 0 0)",
        }}
      />
    </button>
  );
}
```

图标本身不做旋转。切换只做 240ms 的形状过渡。

---

## 六、八个必须知道的坑

1. **`--accent` 不是品牌色。** shadcn 的 `--accent` 语义是「悬停/选中背景面」。品牌色请用 `--tj-ember` 或 `--primary`。把品牌色塞进 `--accent` 会导致所有 hover 变成彩色的。
2. **玻璃的祖先不能有 `filter` / `opacity < 1` / `transform` 动画。** 否则 `backdrop-filter` 会失效或错位。玻璃不要放进正在做 `transform` 动画的容器里。
3. **Safari 必须写 `-webkit-backdrop-filter`。** 两行都要。
4. **`overflow: hidden` + 圆角 + 内部滚动**会让玻璃边缘出现硬切。用外层 `isolate`，内容区单独 `overflow-y-auto`。
5. **hairline 不要用实色。** `border-gray-200` 在暗场会变成一条亮边。永远用 `rgba` 变量。
6. **不要在 `--radius` 上做 calc 链。** shadcn 默认 `--radius-lg: var(--radius)`，本系统直接给固定 px，避免出现 6px/10px 这类不在五档内的值。
7. **`bg-primary` 在阴场是白色，在阳场是黑色。** 这是刻意的反相逻辑（Apple 式）。若业务需要「永远是黑色按钮」，用 `bg-tj-ink-1 text-tj-vessel-1` 并接受它在暗场消失——通常不该这样做。
8. **离火当文字用时必须换成 `--tj-ember-text`。** `--tj-ember` 是标记色（点、线、环），在暗场只有 3.91:1，直接拿来写文字会不合格。Tailwind 里分别是 `text-tj-ember`（标记）与 `text-tj-ember-text`（文字）。

---

## 七、Tailwind v3 项目的等价配置

```js
// tailwind.config.js
module.exports = {
  darkMode: ["class"],
  theme: {
    extend: {
      colors: {
        background: "var(--tj-field)",
        foreground: "var(--tj-ink-1)",
        border: "var(--tj-hairline)",
        card: { DEFAULT: "var(--tj-vessel-1)", foreground: "var(--tj-ink-1)" },
        primary: { DEFAULT: "var(--tj-ink-1)", foreground: "var(--tj-vessel-1)" },
        muted: { DEFAULT: "var(--tj-vessel-2)", foreground: "var(--tj-ink-3)" },
        yy: {
          field: "var(--tj-field)",
          vessel: { 1: "var(--tj-vessel-1)", 2: "var(--tj-vessel-2)", 3: "var(--tj-vessel-3)" },
          ink: { 1: "var(--tj-ink-1)", 2: "var(--tj-ink-2)", 3: "var(--tj-ink-3)" },
          ember: "var(--tj-ember)",
        },
      },
      borderRadius: { sm: "8px", DEFAULT: "12px", md: "12px", lg: "20px", xl: "28px" },
      transitionTimingFunction: { tai: "cubic-bezier(0.22, 1, 0.36, 1)" },
      boxShadow: { yy: "var(--tj-shadow)" },
      fontFamily: { sans: ["PingFang SC", "HarmonyOS Sans SC", "Inter", "system-ui", "sans-serif"] },
    },
  },
};
```

---

## 八、验收命令

```bash
# 扫违规：色相数、圆角数、字重数、禁用类名
python scripts/taiji.py audit ./src --strict

# 校验对比度
python scripts/taiji.py contrast --fg "#A3A3A0" --bg "#08090A"
```

需要放行某个文件（演示页、示例代码）时，在文件任意位置写一行 `tj-ignore-file` 即可跳过。
