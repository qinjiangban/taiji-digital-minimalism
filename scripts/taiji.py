#!/usr/bin/env python3
"""太极数字极简主义的设计哲学理念 · 命令行工具
Taiji Digital Minimalism CLI · 版本见 SKILL.md

用法:
    python taiji.py tokens --preset danhuo --out tokens.css
    python taiji.py tokens --format json --out tokens.json
    python taiji.py contrast --fg "#A3A3A0" --bg "#08090A"
    python taiji.py audit ./src
    python taiji.py audit ./src --strict

子命令:
    tokens    生成双模设计 token（CSS 或 JSON），并输出对比度报告
    contrast  计算 WCAG 对比度
    audit     扫描代码中的违规：色相超预算、非法圆角/字重、禁用类名
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Iterable

# ---------------------------------------------------------------------------
# 调色板
# ---------------------------------------------------------------------------

LIGHT = {
    "field": "#F7F6F3",
    "vessel-1": "#FFFFFF",
    "vessel-2": "#FBFAF8",
    "vessel-3": "#F1F0EC",
    "ink-1": "#121316",
    "ink-2": "#5C5D61",
    "ink-3": "#6C6D71",
    "hairline": "rgba(18,19,22,0.07)",
    "hairline-strong": "rgba(18,19,22,0.12)",
    "glass": "rgba(255,255,255,0.62)",
    "glass-2": "rgba(255,255,255,0.78)",
    "glass-3": "rgba(250,250,248,0.86)",
}

DARK = {
    "field": "#08090A",
    "vessel-1": "#101113",
    "vessel-2": "#17181B",
    "vessel-3": "#1F2125",
    "ink-1": "#F2F2F0",
    "ink-2": "#A3A3A0",
    "ink-3": "#80817C",
    "hairline": "rgba(255,255,255,0.08)",
    "hairline-strong": "rgba(255,255,255,0.14)",
    "glass": "rgba(255,255,255,0.045)",
    "glass-2": "rgba(22,23,26,0.72)",
    "glass-3": "rgba(8,9,10,0.80)",
}

PRESETS = {
    "zhusha": ("#C4402C", "朱砂 · 传统克制的红"),
    "danhuo": ("#EA7411", "丹火 · 暖而有生命力"),
    "shiqing": ("#35586E", "石青 · 冷而理性"),
}

SCALE = {
    "space": [4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192],
    "radius": [8, 12, 20, 28, 999],
    "type": [12, 13, 15, 17, 20, 24, 32, 44, 64],
    "weight": [300, 400, 500, 600],
    "duration": [120, 240, 480, 4000],
}

# ---------------------------------------------------------------------------
# 颜色
# ---------------------------------------------------------------------------

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3,8})$")


def parse_color(value: str) -> tuple[int, int, int, float] | None:
    """解析 #rgb / #rrggbb / #rrggbbaa / rgb() / rgba()。失败返回 None。"""
    value = value.strip()
    m = HEX_RE.match(value)
    if m:
        h = m.group(1)
        if len(h) == 3:
            r, g, b = (int(c * 2, 16) for c in h)
            return r, g, b, 1.0
        if len(h) == 6:
            return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0
        if len(h) == 8:
            return (
                int(h[0:2], 16),
                int(h[2:4], 16),
                int(h[4:6], 16),
                int(h[6:8], 16) / 255,
            )
        return None

    m = re.match(
        r"rgba?\(\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([\d.]+)(?:[\s,/]+([\d.]+))?\s*\)",
        value,
        re.IGNORECASE,
    )
    if m:
        r, g, b = (int(float(m.group(i))) for i in (1, 2, 3))
        a = float(m.group(4)) if m.group(4) else 1.0
        return r, g, b, a
    return None


def to_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def blend(fg: tuple[int, int, int, float], bg: tuple[int, int, int, float]) -> tuple[int, int, int]:
    """把带 alpha 的前景色合成到底色上。"""
    a = fg[3]
    return (
        round(fg[0] * a + bg[0] * (1 - a)),
        round(fg[1] * a + bg[1] * (1 - a)),
        round(fg[2] * a + bg[2] * (1 - a)),
    )


def luminance(rgb: tuple[int, int, int]) -> float:
    def lin(c: float) -> float:
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg: str, bg: str) -> float:
    f = parse_color(fg)
    b = parse_color(bg)
    if not f or not b:
        raise ValueError(f"无法解析颜色: {fg} / {bg}")
    b_rgb = (b[0], b[1], b[2]) if b[3] >= 1 else blend(b, (255, 255, 255, 1))
    f_rgb = (f[0], f[1], f[2]) if f[3] >= 1 else blend(f, b_rgb)
    l1, l2 = luminance(f_rgb), luminance(b_rgb)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def rgb_to_hsl(r: int, g: int, b: int) -> tuple[float, float, float]:
    r_, g_, b_ = r / 255, g / 255, b / 255
    mx, mn = max(r_, g_, b_), min(r_, g_, b_)
    l = (mx + mn) / 2
    if mx == mn:
        return 0.0, 0.0, l
    d = mx - mn
    s = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
    if mx == r_:
        h = ((g_ - b_) / d) % 6
    elif mx == g_:
        h = (b_ - r_) / d + 2
    else:
        h = (r_ - g_) / d + 4
    return h * 60, s, l


def verdict(ratio: float, large: bool = False) -> str:
    if ratio >= 7:
        return "AAA ✓"
    if ratio >= 4.5:
        return "AA ✓"
    if large and ratio >= 3:
        return "AA 大字 ✓"
    return "✗ 不足"


def _dw(s: str) -> int:
    """按显示宽度计数（中文算 2 列），用于终端对齐。"""
    return sum(2 if ord(c) > 0x2E80 else 1 for c in s)


def _pad(s: str, width: int) -> str:
    return s + " " * max(0, width - _dw(s))


# ---------------------------------------------------------------------------
# tokens
# ---------------------------------------------------------------------------


def mix_hex(color: str, target: str, t: float) -> str:
    a = parse_color(color)
    b = parse_color(target)
    if not a or not b:
        return color
    return to_hex(tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)))


def derive_text_accent(accent: str, field: str, target: float = 4.5) -> str:
    """把能量色朝黑/白方向混合，直到在场色上达到 target 对比度。

    离火用于「标点」时不需要满足文字对比度；用于「文字」时必须有独立取值。
    亮场往黑混，暗场往白混。
    """
    if contrast_ratio(accent, field) >= target:
        return accent.upper()
    toward = "#000000" if luminance(parse_color(field)[:3]) > 0.5 else "#FFFFFF"
    for i in range(1, 101):
        candidate = mix_hex(accent, toward, i / 100)
        if contrast_ratio(candidate, field) >= target:
            return candidate.upper()
    return toward


def skill_version() -> str:
    """从 SKILL.md 读取版本号，避免在脚本里重复写死。"""
    here = Path(__file__).resolve().parent
    for candidate in (here.parent / "SKILL.md", here / "SKILL.md"):
        try:
            text = candidate.read_text(encoding="utf-8")
        except OSError:
            continue
        match = re.search(r"^version:\s*([0-9A-Za-z.+-]+)", text, re.M)
        if match:
            return match.group(1)
    return "0.0.0"


def build_tokens(accent: str) -> dict:
    return {
        "meta": {
            "system": "太极数字极简主义的设计哲学理念",
            "version": skill_version(),
            "accent": accent.upper(),
            "scale": SCALE,
        },
        "light": {
            **LIGHT,
            "ember": accent.upper(),
            "ember-text": derive_text_accent(accent, LIGHT["field"]),
        },
        "dark": {
            **DARK,
            "ember": accent.upper(),
            "ember-text": derive_text_accent(accent, DARK["field"]),
        },
    }


CSS_TEMPLATE = """/* 太极数字极简主义的设计哲学理念 · 由 taiji.py 生成
   离火: {accent}   生成时间: {stamp}
   ------------------------------------------------------------
   纪律：项目内不得出现此文件之外的 hex 值。
   ============================================================ */

:root {{
  /* 场 */
  --tj-field: {l_field};
  /* 器 */
  --tj-vessel-1: {l_v1};
  --tj-vessel-2: {l_v2};
  --tj-vessel-3: {l_v3};
  /* 墨 */
  --tj-ink-1: {l_i1};
  --tj-ink-2: {l_i2};
  --tj-ink-3: {l_i3};
  /* 界 */
  --tj-hairline: {l_hair};
  --tj-hairline-strong: {l_hair_s};
  /* 玻璃 */
  --tj-glass: {l_glass};
  --tj-glass-2: {l_glass2};
  --tj-glass-3: {l_glass3};
  /* 离火 */
  --tj-ember: {accent};
  --tj-ember-text: {l_ember_text};
  --tj-ember-6: color-mix(in oklab, var(--tj-ember) 6%, transparent);
  --tj-ember-12: color-mix(in oklab, var(--tj-ember) 12%, transparent);
  --tj-ember-45: color-mix(in oklab, var(--tj-ember) 45%, transparent);

  /* 影 · 全站唯一 */
  --tj-shadow: 0 16px 48px -16px rgba(18, 19, 22, 0.10);
  --tj-shadow-float: 0 24px 64px -16px rgba(0, 0, 0, 0.55);

  /* 动 */
  --tj-ease: cubic-bezier(0.22, 1, 0.36, 1);
  --tj-dur-1: 120ms;
  --tj-dur-2: 240ms;
  --tj-dur-3: 480ms;
  --tj-dur-breath: 4000ms;

  /* 尺度 */
  --tj-s-1: 4px;   --tj-s-2: 8px;   --tj-s-3: 12px;
  --tj-s-4: 16px;  --tj-s-5: 24px;  --tj-s-6: 32px;
  --tj-s-7: 48px;  --tj-s-8: 64px;  --tj-s-9: 96px;
  --tj-s-10: 128px; --tj-s-11: 192px;

  /* 圆角 */
  --tj-r-sm: 8px;  --tj-r-md: 12px; --tj-r-lg: 20px;
  --tj-r-xl: 28px; --tj-r-full: 999px;

  color-scheme: light;
}}

.dark {{
  --tj-field: {d_field};
  --tj-vessel-1: {d_v1};
  --tj-vessel-2: {d_v2};
  --tj-vessel-3: {d_v3};
  --tj-ink-1: {d_i1};
  --tj-ink-2: {d_i2};
  --tj-ink-3: {d_i3};
  --tj-hairline: {d_hair};
  --tj-hairline-strong: {d_hair_s};
  --tj-glass: {d_glass};
  --tj-glass-2: {d_glass2};
  --tj-glass-3: {d_glass3};
  --tj-ember-text: {d_ember_text};
  --tj-shadow: 0 24px 64px -16px rgba(0, 0, 0, 0.55);

  color-scheme: dark;
}}
"""


def render_css(accent: str) -> str:
    from datetime import datetime

    l_ember_text = derive_text_accent(accent, LIGHT["field"])
    d_ember_text = derive_text_accent(accent, DARK["field"])

    return CSS_TEMPLATE.format(
        accent=accent.upper(),
        l_ember_text=l_ember_text,
        d_ember_text=d_ember_text,
        stamp=datetime.now().strftime("%Y-%m-%d %H:%M"),
        l_field=LIGHT["field"],
        l_v1=LIGHT["vessel-1"],
        l_v2=LIGHT["vessel-2"],
        l_v3=LIGHT["vessel-3"],
        l_i1=LIGHT["ink-1"],
        l_i2=LIGHT["ink-2"],
        l_i3=LIGHT["ink-3"],
        l_hair=LIGHT["hairline"],
        l_hair_s=LIGHT["hairline-strong"],
        l_glass=LIGHT["glass"],
        l_glass2=LIGHT["glass-2"],
        l_glass3=LIGHT["glass-3"],
        d_field=DARK["field"],
        d_v1=DARK["vessel-1"],
        d_v2=DARK["vessel-2"],
        d_v3=DARK["vessel-3"],
        d_i1=DARK["ink-1"],
        d_i2=DARK["ink-2"],
        d_i3=DARK["ink-3"],
        d_hair=DARK["hairline"],
        d_hair_s=DARK["hairline-strong"],
        d_glass=DARK["glass"],
        d_glass2=DARK["glass-2"],
        d_glass3=DARK["glass-3"],
    )


def contrast_report(accent: str) -> str:
    rows = []
    for mode, pal, label in (("阴场", DARK, "dark"), ("阳场", LIGHT, "light")):
        rows.append(f"\n  {mode}（{label}）")
        field = pal["field"]
        text_accent = derive_text_accent(accent, field)
        pairs = [
            ("墨 1 / 场", pal["ink-1"], field),
            ("墨 2 / 场", pal["ink-2"], field),
            ("墨 3 / 场", pal["ink-3"], field),
            ("墨 2 / 器一", pal["ink-2"], pal["vessel-1"]),
            ("墨 3 / 器一", pal["ink-3"], pal["vessel-1"]),
            ("离火文字 / 场", text_accent, field),
        ]
        for name, fg, bg in pairs:
            try:
                r = contrast_ratio(fg, bg)
            except ValueError:
                continue
            rows.append(f"    {_pad(name, 24)}{r:>5.2f}:1   {verdict(r)}")

        mark = contrast_ratio(accent, field)
        rows.append(f"    {_pad('离火标记 / 场', 24)}{mark:>5.2f}:1   装饰 · 不适用文字")
    return "\n".join(rows)


def cmd_tokens(args: argparse.Namespace) -> int:
    accent = args.accent
    if not accent:
        preset = PRESETS.get(args.preset)
        if not preset:
            print(f"未知预设: {args.preset}，可选: {', '.join(PRESETS)}", file=sys.stderr)
            return 2
        accent = preset[0]
    if not parse_color(accent):
        print(f"无法解析颜色: {accent}", file=sys.stderr)
        return 2

    content = (
        json.dumps(build_tokens(accent), ensure_ascii=False, indent=2)
        if args.format == "json"
        else render_css(accent)
    )

    if args.out:
        path = os.path.abspath(args.out)
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"已写入 {path}")
    else:
        print(content)

    print("\n对比度自检" + contrast_report(accent), file=sys.stderr)
    return 0


# ---------------------------------------------------------------------------
# contrast
# ---------------------------------------------------------------------------


def cmd_contrast(args: argparse.Namespace) -> int:
    try:
        ratio = contrast_ratio(args.fg, args.bg)
    except ValueError as e:
        print(f"错误: {e}", file=sys.stderr)
        return 2

    print(f"前景 {args.fg}  /  背景 {args.bg}")
    print(f"对比度 {ratio:.2f}:1")
    print(f"正文（≥4.5:1）  {verdict(ratio)}")
    print(f"大字（≥3.0:1）  {verdict(ratio, large=True)}")

    if ratio >= 7:
        print("评级 AAA")
    elif ratio >= 4.5:
        print("评级 AA")
    elif ratio >= 3:
        print("评级 AA（仅限大字 / 非正文）")
    else:
        print("评级 不合格")
    return 0 if ratio >= 4.5 or (args.large and ratio >= 3) else 1


# ---------------------------------------------------------------------------
# audit
# ---------------------------------------------------------------------------

CODE_EXT = {".css", ".scss", ".sass", ".less", ".tsx", ".jsx", ".ts", ".js",
            ".html", ".htm", ".vue", ".svelte", ".astro"}

# 在文件任意位置写这行，即可让该文件跳过扫描（用于演示页、示例代码）
IGNORE_MARK = "tj-ignore-file"

HEX_FIND = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
RADIUS_CSS = re.compile(r"border-radius\s*:\s*([^;}\n]+)")
RADIUS_TW = re.compile(r"rounded(?:-[trblxyse]{1,2})?-\[([^\]]+)\]")
RADIUS_TW_NAMED = re.compile(r"rounded-(none|sm|md|lg|xl|2xl|3xl|full)\b")
WEIGHT_CSS = re.compile(r"font-weight\s*:\s*(\d{3})")
WEIGHT_TW = re.compile(r"\bfont-(thin|extralight|light|normal|medium|semibold|bold|extrabold|black)\b")
BANNED = {
    r"\bshadow-(?:sm|md|lg|xl|2xl)\b": "使用非系统阴影，应删除或改用 shadow-[var(--tj-shadow)]",
    r"\bbg-gradient-to-[trbl]{1,2}\b": "渐变底不在系统内，场应使用纯色 + 颗粒",
    r"\banimate-(?:bounce|spin|ping)\b": "禁用弹跳 / 旋转 / 扩散动效",
    r"\bfrom-(?:purple|violet|fuchsia|indigo|blue)-\d{3}\b": "紫蓝渐变属于反面清单",
    r"\btext-(?:purple|violet|fuchsia|indigo|blue|cyan|teal|green|yellow|orange|red|pink)-\d{3}\b": "彩色文字破坏色相预算",
    r"\bfont-(?:bold|extrabold|black)\b": "系统上限 600，禁用 bold 及以上",
}

# 三个合法能量色的色相中心
ACCENT_HUES = [(8, "朱砂"), (27, "丹火"), (203, "石青")]

ALLOWED_HEX = set()
for _pal in (LIGHT, DARK):
    for _v in _pal.values():
        p = parse_color(_v)
        if p:
            ALLOWED_HEX.add(to_hex((p[0], p[1], p[2])).upper())
for _h, _ in PRESETS.values():
    ALLOWED_HEX.add(_h.upper())
    ALLOWED_HEX.add(derive_text_accent(_h, LIGHT["field"]))
    ALLOWED_HEX.add(derive_text_accent(_h, DARK["field"]))

# 系统内部的合法取值：反相文字、K 值印刷近似
ALLOWED_HEX |= {"#FAFAF8", "#0A0B0C", "#333333", "#666666"}

# 中性极值允许出现，但在报告中提示
SOFT_HEX = {"#000000", "#FFFFFF"}


def hue_distance(a: float, b: float) -> float:
    d = abs(a - b) % 360
    return min(d, 360 - d)


def nearest_family(hue: float) -> tuple[str | None, float]:
    name, best = None, 999.0
    for center, label in ACCENT_HUES:
        d = hue_distance(hue, center)
        if d < best:
            name, best = label, d
    return (name if best <= 28 else None), best


def iter_files(root: str) -> Iterable[str]:
    if os.path.isfile(root):
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames
            if d not in {"node_modules", ".git", ".next", "dist", "build", ".turbo", "coverage"}
        ]
        for name in filenames:
            if os.path.splitext(name)[1].lower() in CODE_EXT:
                yield os.path.join(dirpath, name)


def cmd_audit(args: argparse.Namespace) -> int:
    if not os.path.exists(args.path):
        print(f"路径不存在: {args.path}", file=sys.stderr)
        return 2

    issues: list[str] = []
    warnings: list[str] = []
    hues: dict[int, list[str]] = {}
    radii: dict[str, list[str]] = {}
    weights: dict[str, list[str]] = {}
    hexes: dict[str, list[str]] = {}
    file_count = 0
    ignored = 0

    for path in iter_files(args.path):
        file_count += 1
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
        except OSError:
            continue

        # 文件级忽略：在文件任意位置写 tj-ignore-file 即可
        if IGNORE_MARK in text:
            ignored += 1
            continue

        rel = os.path.relpath(path, args.path if os.path.isdir(args.path) else os.path.dirname(args.path))
        lines = text.splitlines()

        for lineno, line in enumerate(lines, 1):
            where = f"{rel}:{lineno}"
            low = line.lower()

            for m in HEX_FIND.finditer(line):
                hx = "#" + m.group(1).upper()
                hexes.setdefault(hx, []).append(where)
                p = parse_color(hx)
                if not p:
                    continue
                hue, sat, light = rgb_to_hsl(p[0], p[1], p[2])
                if sat > 0.18 and 0.08 < light < 0.94:
                    fam, _dist = nearest_family(hue)
                    key = fam or f"其他 {int(hue // 30) * 30}°"
                    hues.setdefault(key, []).append(f"{hx} @ {where}")

            for m in RADIUS_CSS.finditer(line):
                for part in m.group(1).split():
                    radii.setdefault(part.strip(), []).append(where)
            for m in RADIUS_TW.finditer(line):
                radii.setdefault(m.group(1).strip(), []).append(where)

            for m in WEIGHT_CSS.finditer(line):
                weights.setdefault(m.group(1), []).append(where)
            for m in WEIGHT_TW.finditer(line):
                weights.setdefault(m.group(1), []).append(where)

            for pattern, msg in BANNED.items():
                if re.search(pattern, line):
                    issues.append(f"{where}  {msg}")

            # 原生 CSS 也要查：线性渐变 / 非系统阴影
            if "linear-gradient(" in low and "radial-gradient" not in low:
                warnings.append(f"{where}  场与器不使用线性渐变，改用纯色 + 颗粒（图片暗角除外）")
            shadow = re.search(r"box-shadow\s*:\s*([^;}]*)", low)
            if shadow and "text-shadow" not in low:
                value = shadow.group(1)
                if (
                    "var(--tj-shadow" not in value
                    and "var(--tj-ember" not in value
                    and "inset" not in value
                    and "none" not in value
                ):
                    warnings.append(f"{where}  非系统阴影，全站只允许一条")

    # ---- 色相预算 ----
    families = {k: v for k, v in hues.items() if v}
    foreign = {k: v for k, v in families.items() if k.startswith("其他")}
    if foreign:
        issues.append("出现非能量色色相（只允许朱砂 / 丹火 / 石青三者之一）")
        for k in sorted(foreign):
            for sample in foreign[k][:3]:
                issues.append(f"    ↳ {k} · {sample}")
    known = [k for k in families if not k.startswith("其他")]
    if len(known) > 1:
        issues.append(f"同时出现多种能量色（{' / '.join(known)}），同一次设计只能选一种")

    # ---- 非法圆角 ----
    allowed_radius_tokens = {"8px", "12px", "20px", "28px", "999px", "0", "0px",
                             "inherit", "initial", "unset", "50%", "var(--tj-r-sm)",
                             "var(--tj-r-md)", "var(--tj-r-lg)", "var(--tj-r-xl)",
                             "var(--tj-r-full)"}
    bad_radii = [r for r in radii if r not in allowed_radius_tokens and not r.startswith("var(")]
    if bad_radii:
        warnings.append(f"圆角不在五档内：{', '.join(sorted(bad_radii)[:12])}")

    # ---- 字重 ----
    heavy = [w for w in weights if w.isdigit() and int(w) >= 700]
    heavy += [w for w in weights if w in {"bold", "extrabold", "black"}]
    if heavy:
        issues.append(f"出现 700 及以上字重：{', '.join(sorted(set(heavy)))}（系统上限 600）")

    # ---- 离色 token 的 hex ----
    off = sorted(h for h in hexes if h not in ALLOWED_HEX and h not in SOFT_HEX)
    if off:
        warnings.append(
            f"{len(off)} 个非 token 颜色：{', '.join(off[:12])}"
            + (" …" if len(off) > 12 else "")
        )

    # ---- 输出 ----
    print("太极数字极简主义 · 合规扫描")
    print(f"路径 {os.path.abspath(args.path)}")
    print(f"文件 {file_count} · 跳过 {ignored} · 错误 {len(issues)} · 提示 {len(warnings)}\n")

    if issues:
        print("【错误】")
        for i in issues:
            print(f"  ✗ {i}")
        print()

    if warnings:
        print("【提示】")
        for w in warnings:
            print(f"  ! {w}")
        print()

    if not issues and not warnings:
        print("  ✓ 未发现违规。")

    print("\n参考：references/07-review.md 二十项检查")

    if args.strict and issues:
        return 1
    return 0


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="taiji",
        description="太极数字极简主义的设计哲学理念 · 命令行工具",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_tokens = sub.add_parser("tokens", help="生成设计 token")
    p_tokens.add_argument("--preset", default="zhusha", choices=list(PRESETS), help="离火预设")
    p_tokens.add_argument("--accent", help="自定义离火色，如 #EA7411")
    p_tokens.add_argument("--format", default="css", choices=["css", "json"])
    p_tokens.add_argument("--out", help="输出文件路径")
    p_tokens.set_defaults(func=cmd_tokens)

    p_contrast = sub.add_parser("contrast", help="计算 WCAG 对比度")
    p_contrast.add_argument("--fg", required=True, help="前景色")
    p_contrast.add_argument("--bg", required=True, help="背景色")
    p_contrast.add_argument("--large", action="store_true", help="按大字标准判定（≥3:1）")
    p_contrast.set_defaults(func=cmd_contrast)

    p_audit = sub.add_parser("audit", help="扫描项目违规")
    p_audit.add_argument("path", help="目录或文件")
    p_audit.add_argument("--strict", action="store_true", help="有错误时返回非零退出码")
    p_audit.set_defaults(func=cmd_audit)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
