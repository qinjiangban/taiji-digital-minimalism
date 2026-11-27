/**
 * 太极数字极简主义的设计哲学理念 · React 组件
 * Taiji Digital Minimalism · 版本见 SKILL.md
 *
 * 无外部依赖（不依赖 cn / clsx / next-themes），可直接放入任意 React 项目。
 * 需要 class 合并时，把 cx 换成项目里的 cn 即可。
 */

import * as React from "react";

/* ------------------------------------------------------------------ */
/* 工具                                                                */
/* ------------------------------------------------------------------ */

export function cx(...parts: Array<string | false | null | undefined>) {
  return parts.filter(Boolean).join(" ");
}

/* ------------------------------------------------------------------ */
/* 场 Field —— 页面最外层                                               */
/* ------------------------------------------------------------------ */

export interface FieldProps extends React.HTMLAttributes<HTMLDivElement> {
  /** 是否叠加颗粒。默认开。纯色场景（如打印预览）可关 */
  grain?: boolean;
}

export const Field = React.forwardRef<HTMLDivElement, FieldProps>(
  ({ className, grain = true, children, ...props }, ref) => (
    <div
      ref={ref}
      className={cx("tj-field", grain && "tj-grain", className)}
      {...props}
    >
      {children}
    </div>
  )
);
Field.displayName = "Field";

/* ------------------------------------------------------------------ */
/* 器 Vessel —— 容器                                                   */
/* ------------------------------------------------------------------ */

export interface VesselProps extends React.HTMLAttributes<HTMLDivElement> {
  /** 层级：1 最贴近场，3 最高 */
  level?: 1 | 2 | 3;
  /** 是否使用毛玻璃。仅在容器浮于场之上时开启 */
  glass?: boolean;
  /** 玻璃档位。1 导航 / 2 浮层 / 3 模态 */
  glassTier?: 1 | 2 | 3;
}

export const Vessel = React.forwardRef<HTMLDivElement, VesselProps>(
  (
    { className, level = 1, glass = false, glassTier = 2, children, ...props },
    ref
  ) => (
    <div
      ref={ref}
      data-level={level}
      className={cx(
        "rounded-[var(--tj-r-lg)] border border-[var(--tj-hairline)]",
        glass
          ? `tj-glass-${glassTier} relative`
          : level === 1
            ? "bg-[var(--tj-vessel-1)]"
            : level === 2
              ? "bg-[var(--tj-vessel-2)]"
              : "bg-[var(--tj-vessel-3)]",
        className
      )}
      {...props}
    >
      {children}
    </div>
  )
);
Vessel.displayName = "Vessel";

/* ------------------------------------------------------------------ */
/* 离火 EmberDot —— 阳中之阴                                           */
/* ------------------------------------------------------------------ */

export interface EmberDotProps extends React.HTMLAttributes<HTMLSpanElement> {
  /** 直径，默认 6。禁止超过 6 */
  size?: number;
  /** 是否呼吸。一个界面只允许一个呼吸点 */
  breathe?: boolean;
}

export function EmberDot({
  size = 6,
  breathe = true,
  className,
  style,
  ...props
}: EmberDotProps) {
  return (
    <span
      aria-hidden
      className={cx(
        "inline-block shrink-0 rounded-full",
        breathe && "tj-ember-dot",
        className
      )}
      style={{
        width: size,
        height: size,
        background: "var(--tj-ember)",
        boxShadow: "0 0 16px var(--tj-ember-45)",
        ...style,
      }}
      {...props}
    />
  );
}

/* ------------------------------------------------------------------ */
/* 阴阳切换                                                            */
/* ------------------------------------------------------------------ */

export interface YinYangToggleProps
  extends Omit<React.ButtonHTMLAttributes<HTMLButtonElement>, "onChange"> {
  /** 受控值。不传则自行操作 documentElement */
  value?: "light" | "dark";
  onChange?: (next: "light" | "dark") => void;
  /** 受控模式下使用的当前主题（同 value，语义化别名） */
  theme?: "light" | "dark";
}

export function YinYangToggle({
  className,
  value,
  theme,
  onChange,
  ...props
}: YinYangToggleProps) {
  const controlled = value ?? theme;
  const [internal, setInternal] = React.useState<"light" | "dark">("dark");
  const [mounted, setMounted] = React.useState(false);

  React.useEffect(() => {
    setMounted(true);
    const isDark = document.documentElement.classList.contains("dark");
    setInternal(isDark ? "dark" : "light");
  }, []);

  const current = controlled ?? internal;
  const isDark = current === "dark";

  const toggle = () => {
    const next = isDark ? "light" : "dark";
    if (onChange) {
      onChange(next);
    } else {
      const root = document.documentElement;
      root.classList.toggle("dark", next === "dark");
      root.dataset.theme = next;
      try {
        localStorage.setItem("tj-theme", next);
      } catch {
        /* 隐私模式忽略 */
      }
    }
    setInternal(next);
  };

  if (!mounted) return <div className="size-9" aria-hidden />;

  return (
    <button
      type="button"
      onClick={toggle}
      aria-label={isDark ? "切换到明场" : "切换到暗场"}
      aria-pressed={isDark}
      className={cx(
        "relative grid size-9 place-items-center rounded-full",
        "border border-[var(--tj-hairline)]",
        "transition-colors duration-[120ms]",
        "hover:bg-[var(--tj-glass)]",
        className
      )}
      {...props}
    >
      {/* 外环 */}
      <span
        aria-hidden
        className="block size-4 rounded-full border"
        style={{ borderColor: "var(--tj-ink-2)" }}
      >
        {/* 内点：明场在左，暗场在右 */}
        <span
          aria-hidden
          className="block size-1.5 rounded-full transition-transform duration-[240ms]"
          style={{
            background: "var(--tj-ink-1)",
            transform: isDark ? "translate(9px, 9px)" : "translate(1px, 9px)",
            transitionTimingFunction: "cubic-bezier(0.22, 1, 0.36, 1)",
          }}
        />
      </span>
    </button>
  );
}

/* ------------------------------------------------------------------ */
/* 示例：一张符合规范的卡片                                             */
/* ------------------------------------------------------------------ */

export function SpecimenCard() {
  return (
    <Vessel className="max-w-[420px] p-6">
      <div className="flex items-center gap-2">
        <EmberDot />
        <span
          className="text-[12px] font-medium uppercase"
          style={{ letterSpacing: "0.08em", color: "var(--tj-ink-3)" }}
        >
          进行中
        </span>
      </div>

      <h3
        className="mt-4 text-[24px] font-medium"
        style={{ lineHeight: 1.25, letterSpacing: "-0.01em" }}
      >
        场 · 器 · 息
      </h3>

      <p
        className="mt-2 text-[15px]"
        style={{ lineHeight: 1.5, color: "var(--tj-ink-2)" }}
      >
        先立场，后造器，再发息。装饰全部消失之后，留下的一像素就必须负责。
      </p>

      <div className="mt-6 flex gap-3">
        <button
          className="h-10 rounded-[var(--tj-r-sm)] px-4 text-[15px] font-medium transition-opacity duration-[120ms] hover:opacity-90 active:scale-[.985]"
          style={{
            background: "var(--tj-ink-1)",
            color: "var(--tj-vessel-1)",
          }}
        >
          开始
        </button>
        <button
          className="h-10 rounded-[var(--tj-r-sm)] border px-4 text-[15px] transition-colors duration-[120ms]"
          style={{
            borderColor: "var(--tj-hairline)",
            color: "var(--tj-ink-2)",
          }}
        >
          稍后
        </button>
      </div>
    </Vessel>
  );
}
