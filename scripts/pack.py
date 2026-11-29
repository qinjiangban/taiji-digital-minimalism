#!/usr/bin/env python3
"""太极数字极简主义 · 打包（唯一规则）
Taiji Digital Minimalism · the one and only packaging rule

CI 与本机都只跑这一支，不存在第二套命令。

    python scripts/pack.py                  # 产出 dist/taiji-digital-minimalism.zip + dist/SHA256SUMS.txt
    python scripts/pack.py --out /tmp/x      # 换输出目录
    python scripts/pack.py --check dist/taiji-digital-minimalism.zip   # 验收一个现成的包

规则（改这里就是改全部）:
    · 入包：SKILL.md / README.md / LICENSE + references/ scripts/ assets/ 全量
    · 不入包：docs/（落地页，给人看，不参与发版）、.github/、.workbuddy/、.git/
    · 不入包：scripts/pack.py 自己 —— 构建工具不属于技能内容
    · 压缩包里补一层顶层目录 taiji-digital-minimalism/，解压后可整目录放进平台技能目录
    · 剔除 __pycache__ / *.pyc / .DS_Store
    · 换行一律折成 LF：Windows 工作区是 CRLF，CI 是 LF，不折就会打出两个不同的包
    · 固定时间戳、固定权限、固定压缩级别 → 同一份源码反复打，字节一致
"""

from __future__ import annotations

import argparse
import hashlib
import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = "taiji-digital-minimalism"

# 入包清单：改这两个列表就是改规则
ROOT_FILES = ("SKILL.md", "README.md", "LICENSE")
ROOT_DIRS = ("references", "scripts", "assets")

# 剔除
SKIP_DIRS = {"__pycache__", ".DS_Store"}
SKIP_SUFFIX = {".pyc"}
# 构建工具自身不进包：它负责打包，不是包的内容
SKIP_REL = {"scripts/pack.py"}

# 会按文本折行的后缀。其余（png 等）一律按原始字节写，绝不碰
TEXT_SUFFIX = {
    ".md", ".py", ".css", ".tsx", ".ts", ".js", ".jsx",
    ".svg", ".html", ".json", ".txt", ".yml", ".yaml", "",
}

# 固定值：让同一个源码树在任何机器、任何时间打出同一串字节
FIXED_TIME = (1980, 1, 1, 0, 0, 0)
FIXED_ATTR = 0o644 << 16
FIXED_SYSTEM = 3  # Unix，避免 Windows 打出 0、Linux 打出 3
LEVEL = 9


def die(msg: str) -> "None":
    print(f"× {msg}", file=sys.stderr)
    raise SystemExit(1)


def read_version() -> str:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r"^version:\s*(\S+)\s*$", text, re.MULTILINE)
    if not m:
        die("SKILL.md frontmatter 里没有 version:")
    return m.group(1)


def collect() -> list[Path]:
    files: list[Path] = []
    for name in ROOT_FILES:
        p = ROOT / name
        if not p.is_file():
            die(f"缺少 {name}")
        files.append(p)
    for name in ROOT_DIRS:
        base = ROOT / name
        if not base.is_dir():
            die(f"缺少 {name}/")
        for p in sorted(base.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(ROOT).as_posix()
            if rel in SKIP_REL:
                continue
            if any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
                continue
            if p.suffix in SKIP_SUFFIX:
                continue
            files.append(p)
    return files


def read_bytes(p: Path) -> bytes:
    """取文件字节。文本类统一折成 LF。

    本机 Windows 工作区是 CRLF，CI 是 LF —— 同一个文件在两处差了 N 个 \\r。
    不折就会打出两个字节不同的包、两串不同的 SHA256，「以云端为准」这句话
    也就没法兑现。二进制原样返回，一个字节都不动。
    """
    b = p.read_bytes()
    if p.suffix.lower() in TEXT_SUFFIX:
        b = b.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return b


def build() -> tuple[bytes, list[str]]:
    files = collect()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=LEVEL) as zf:
        for p in files:
            arc = f"{PKG}/{p.relative_to(ROOT).as_posix()}"
            zi = zipfile.ZipInfo(arc, date_time=FIXED_TIME)
            zi.create_system = FIXED_SYSTEM
            zi.external_attr = FIXED_ATTR
            zi.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(zi, read_bytes(p), compresslevel=LEVEL)
    return buf.getvalue(), [p.relative_to(ROOT).as_posix() for p in files]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def cmd_pack(out_dir: Path) -> int:
    version = read_version()
    data, names = build()

    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"{PKG}.zip"
    zip_path.write_bytes(data)

    digest = sha256(data)
    sums = f"{digest}  {zip_path.name}\n"
    (out_dir / "SHA256SUMS.txt").write_text(sums, encoding="utf-8")

    kb = len(data) / 1024
    print(f"版本   {version}")
    print(f"文件   {len(names)} 个")
    print(f"包     {zip_path}  ({len(data):,} B / {kb:.0f} KB)")
    print(f"SHA256 {digest}")
    print()
    for n in names:
        print(f"  {n}")
    return 0


def cmd_check(zip_path: Path) -> int:
    if not zip_path.is_file():
        die(f"找不到 {zip_path}")
    version = read_version()
    data = zip_path.read_bytes()

    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        arcs = zf.namelist()
        bad = [a for a in arcs if not a.startswith(PKG + "/")]
        if bad:
            die("缺少顶层目录 " + PKG + "/：" + ", ".join(bad[:3]))
        inside = sorted(a[len(PKG) + 1 :] for a in arcs)
        try:
            embedded = re.search(
                r"^version:\s*(\S+)\s*$",
                zf.read(f"{PKG}/SKILL.md").decode("utf-8"),
                re.MULTILINE,
            ).group(1)
        except (KeyError, AttributeError):
            die("包内没有可读的 SKILL.md frontmatter version")

    expected = sorted(p.relative_to(ROOT).as_posix() for p in collect())
    missing = [n for n in expected if n not in inside]
    extra = [n for n in inside if n not in expected]

    print(f"包内版本   {embedded}")
    print(f"仓库版本   {version}")
    print(f"文件       {len(inside)} 个")
    print(f"SHA256     {sha256(data)}")

    ok = True
    if missing:
        print("× 少文件：" + ", ".join(missing))
        ok = False
    if extra:
        print("× 多文件：" + ", ".join(extra))
        ok = False
    if embedded != version:
        print(f"× 版本不一致：包内 {embedded} ≠ 仓库 {version}")
        ok = False

    sums = zip_path.parent / "SHA256SUMS.txt"
    if sums.is_file():
        want = sums.read_text(encoding="utf-8").split()[0]
        same = want == sha256(data)
        print(f"与 SUMS    {'一致' if same else '不一致'}")
        ok = ok and same

    print("✓ 通过" if ok else "× 未通过")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="pack.py",
        description="太极数字极简主义 · 打包（CI 与本机同一支脚本）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    ap.add_argument("--out", default="dist", help="输出目录，默认 dist/")
    ap.add_argument("--check", metavar="ZIP", help="验收一个现成的压缩包")
    args = ap.parse_args(argv)

    if args.check:
        return cmd_check(Path(args.check))
    return cmd_pack(Path(args.out))


if __name__ == "__main__":
    sys.exit(main())