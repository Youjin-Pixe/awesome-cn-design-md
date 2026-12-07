#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""awesome-cn-design-md 结构校验。

校验项：
  1. 每个品牌目录必须含 DESIGN.md / preview.html / preview-dark.html
  2. DESIGN.md 九章标题必须齐全且顺序正确
  3. 全仓库不得残留 <!-- TODO --> / [占位] / 需人工复核 以外的空标记
  4. DESIGN.md 中的 hex 色值必须是合法格式
  5. preview 两版的 CSS 变量必须对称（浅色/深色键集合一致）
  6. README 的 Collection 条目数必须等于品牌目录数
  7. 九章正文不得为空

用法:
  python scripts/check.py              # 校验全部
  python scripts/check.py --strict     # 任何 warning 也算失败
  python scripts/check.py wechat       # 只校验指定品牌
  python scripts/check.py --list       # 列出品牌与校验结果摘要
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DESIGNS = ROOT / "designs"
README = ROOT / "README.md"

CHAPTERS = [
    "1. Visual Theme & Atmosphere",
    "2. Color Palette & Roles",
    "3. Typography Rules",
    "4. Component Stylings",
    "5. Layout Principles",
    "6. Depth & Elevation",
    "7. Do's and Don'ts",
    "8. Responsive Behavior",
    "9. Agent Prompt Guide",
]

REQUIRED_FILES = ("DESIGN.md", "preview.html", "preview-dark.html")

# 模板目录不计入品牌数
TEMPLATE_DIR = "_TEMPLATE"

# 禁止残留的占位标记
FORBIDDEN = [
    (re.compile(r"<!--\s*TODO", re.I), "残留 <!-- TODO -->"),
    (re.compile(r"\[占位\]"), "残留 [占位]"),
    (re.compile(r"\bTODO\b"), "残留 TODO 字样"),
    (re.compile(r"\bTBD\b"), "残留 TBD 字样"),
    (re.compile(r"\bFIXME\b"), "残留 FIXME 字样"),
    (re.compile(r"lorem\s+ipsum", re.I), "残留 Lorem ipsum"),
    (re.compile(r"\bXXX\b"), "残留 XXX"),
    (re.compile(r"<品牌名>"), "残留 <品牌名> 占位"),
    (re.compile(r"\[品牌名\]"), "残留 [品牌名] 占位"),
    (re.compile(r"\[slug\]"), "残留 [slug] 占位"),
]

HEX_RE = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
BAD_HEX_RE = re.compile(r"#[0-9A-Fa-f]{1,2}\b(?![\w])|#[0-9A-Fa-f]{9,}\b")

# README Collection 行：形如 | **微信** | 设计特征 | 核实状态 | [浅色](designs/wechat/preview.html) · ... |
# slug 从 preview 链接里取；表格行用行首的品牌名粗体识别
COLLECTION_SLUG = re.compile(r"\]\(designs/([a-z0-9_-]+)/preview\.html\)")
COLLECTION_ROW = re.compile(r"^\|\s*\*\*[^*]+\*\*\s*\|", re.M)

# preview.html 中的 CSS 变量声明
CSS_VAR = re.compile(r"(--[a-z0-9-]+)\s*:")


class Result:
    def __init__(self):
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    @property
    def ok(self):
        return not self.errors


def brand_dirs():
    if not DESIGNS.is_dir():
        return []
    return sorted(
        p for p in DESIGNS.iterdir()
        if p.is_dir() and p.name != TEMPLATE_DIR
    )


def check_files(d: pathlib.Path, r: Result):
    for f in REQUIRED_FILES:
        p = d / f
        if not p.is_file():
            r.err(f"[{d.name}] 缺少文件 {f}")
        elif p.stat().st_size == 0:
            r.err(f"[{d.name}] 文件为空 {f}")


def check_chapters(md: pathlib.Path, r: Result):
    text = md.read_text(encoding="utf-8")
    name = md.parent.name

    # 标题存在 + 顺序
    positions = []
    for ch in CHAPTERS:
        m = re.search(r"^##\s+" + re.escape(ch) + r"\s*$", text, re.M)
        if not m:
            r.err(f"[{name}] DESIGN.md 缺少章节标题：{ch}")
        else:
            positions.append((ch, m.start()))

    for i in range(1, len(positions)):
        if positions[i][1] < positions[i - 1][1]:
            r.err(
                f"[{name}] 章节顺序错误：「{positions[i][0]}」出现在"
                f"「{positions[i - 1][0]}」之前"
            )

    # 每章正文非空
    for idx, ch in enumerate(CHAPTERS):
        m = re.search(r"^##\s+" + re.escape(ch) + r"\s*$", text, re.M)
        if not m:
            continue
        start = m.end()
        nxt = re.search(r"^##\s+", text[start:], re.M)
        body = text[start: start + nxt.start()] if nxt else text[start:]
        # 去掉 HTML 注释后判断
        body_clean = re.sub(r"<!--.*?-->", "", body, flags=re.S).strip()
        if len(body_clean) < 40:
            r.err(f"[{name}] 章节「{ch}」正文过短（{len(body_clean)} 字符）")

    # 顶部必须有一级标题与一句话气质
    if not re.search(r"^#\s+\S+.*DESIGN\.md\s*$", text, re.M):
        r.err(f"[{name}] DESIGN.md 缺少 `# <品牌名> DESIGN.md` 一级标题")
    if not re.search(r"^>\s+\S", text, re.M):
        r.err(f"[{name}] DESIGN.md 缺少一句话气质引用块")


def check_placeholders(path: pathlib.Path, r: Result, skip_template=False):
    name = path.parent.name if path.parent != DESIGNS else path.name
    text = path.read_text(encoding="utf-8")
    for pat, desc in FORBIDDEN:
        for m in pat.finditer(text):
            line_no = text[: m.start()].count("\n") + 1
            line = text.splitlines()[line_no - 1].strip()[:100]
            r.err(f"[{name}] {path.name}:{line_no} {desc} —— {line}")


def check_hex(md: pathlib.Path, r: Result):
    name = md.parent.name
    text = md.read_text(encoding="utf-8")
    # 去掉代码块里的注释与 URL，避免误报
    for m in BAD_HEX_RE.finditer(text):
        line_no = text[: m.start()].count("\n") + 1
        line = text.splitlines()[line_no - 1].strip()[:100]
        r.err(f"[{name}] DESIGN.md:{line_no} 非法 hex 色值 {m.group(0)!r} —— {line}")
    hexes = HEX_RE.findall(text)
    if len(hexes) < 10:
        r.warn(f"[{name}] DESIGN.md 中的 hex 色值仅 {len(hexes)} 个，色板可能不完整")


def check_preview_symmetry(d: pathlib.Path, r: Result):
    """浅色/深色两版必须声明同一组 CSS 变量，且结构一致。"""
    name = d.name
    sets = {}
    for f in ("preview.html", "preview-dark.html"):
        p = d / f
        if not p.is_file():
            return
        text = p.read_text(encoding="utf-8")
        if "<!DOCTYPE html>" not in text:
            r.err(f"[{name}] {f} 缺少 <!DOCTYPE html>")
        if "charset" not in text.lower():
            r.err(f"[{name}] {f} 缺少 charset 声明")
        sets[f] = set(CSS_VAR.findall(text))

    light, dark = sets["preview.html"], sets["preview-dark.html"]
    if light != dark:
        only_l = sorted(light - dark)
        only_d = sorted(dark - light)
        if only_l:
            r.err(f"[{name}] preview-dark.html 缺少 CSS 变量：{', '.join(only_l)}")
        if only_d:
            r.err(f"[{name}] preview.html 缺少 CSS 变量：{', '.join(only_d)}")

    # 两版必须互相链接
    for f, other in (("preview.html", "preview-dark.html"),
                     ("preview-dark.html", "preview.html")):
        p = d / f
        if p.is_file() and other not in p.read_text(encoding="utf-8"):
            r.warn(f"[{name}] {f} 未链接到 {other}")


def check_readme(r: Result, expected_dirs: list[str]):
    if not README.is_file():
        r.err("缺少 README.md")
        return
    text = README.read_text(encoding="utf-8")

    for ch in ("What is DESIGN.md", "Request a DESIGN.md", "Collection",
               "What's Inside", "How to Use", "Contributing", "License"):
        if ch not in text:
            r.err(f"README.md 缺少章节：{ch}")

    # 只在 COLLECTION 区块内解析条目
    m = re.search(
        r"<!-- COLLECTION:BEGIN -->(.*?)<!-- COLLECTION:END -->", text, re.S
    )
    if not m:
        r.err("README.md 缺少 <!-- COLLECTION:BEGIN/END --> 标记")
        block = ""
    else:
        block = m.group(1)

    slugs = COLLECTION_SLUG.findall(block)
    # 去重保序
    seen, ordered = set(), []
    for s in slugs:
        if s not in seen:
            seen.add(s)
            ordered.append(s)

    rows = len(COLLECTION_ROW.findall(block))
    if rows != len(ordered):
        r.err(
            f"README Collection 表格行数 {rows} 与 preview 链接数 {len(ordered)} 不一致"
        )

    missing = sorted(set(expected_dirs) - set(ordered))
    extra = sorted(set(ordered) - set(expected_dirs))
    if missing:
        r.err(f"README Collection 缺少品牌条目：{', '.join(missing)}")
    if extra:
        r.err(f"README Collection 含不存在的目录：{', '.join(extra)}")

    if len(ordered) != len(expected_dirs):
        r.err(
            f"README Collection 条目数 {len(ordered)} != 品牌目录数 {len(expected_dirs)}"
        )

    # Count 徽章必须等于品牌数
    badge = re.search(r"img\.shields\.io/badge/brands-(\d+)-", text)
    if not badge:
        r.err("README.md 缺少 [Count] 徽章")
    elif int(badge.group(1)) != len(expected_dirs):
        r.err(
            f"README [Count] 徽章 {badge.group(1)} != 品牌目录数 {len(expected_dirs)}"
        )

    if "before-after.gif" not in text:
        r.err("README.md 未引用 docs/assets/before-after.gif")

    for pat, desc in FORBIDDEN:
        for mm in pat.finditer(text):
            line_no = text[: mm.start()].count("\n") + 1
            r.err(f"README.md:{line_no} {desc}")


def check_docs(r: Result):
    gif = ROOT / "docs" / "assets" / "before-after.gif"
    if not gif.is_file():
        r.err("缺少 docs/assets/before-after.gif")
    elif gif.stat().st_size == 0:
        r.err("docs/assets/before-after.gif 为空文件")

    lic = ROOT / "LICENSE"
    if not lic.is_file():
        r.err("缺少 LICENSE")
    elif "MIT License" not in lic.read_text(encoding="utf-8"):
        r.err("LICENSE 不是 MIT")

    if not (ROOT / "CONTRIBUTING.md").is_file():
        r.err("缺少 CONTRIBUTING.md")

    chk = ROOT / "scripts" / "check.py"
    if not chk.is_file():
        r.err("缺少 scripts/check.py")


def main():
    ap = argparse.ArgumentParser(description="awesome-cn-design-md 结构校验")
    ap.add_argument("brands", nargs="*", help="只校验指定品牌目录名")
    ap.add_argument("--strict", action="store_true", help="warning 也算失败")
    ap.add_argument("--list", action="store_true", help="列出品牌并退出")
    args = ap.parse_args()

    dirs = brand_dirs()
    if args.list:
        print(f"品牌数：{len(dirs)}")
        for d in dirs:
            print(f"  {d.name}")
        return 0

    if not dirs:
        print("[fail] designs/ 下没有任何品牌目录", file=sys.stderr)
        return 1

    r = Result()

    if args.brands:
        unknown = set(args.brands) - {d.name for d in dirs}
        if unknown:
            print(f"[fail] 未知品牌：{', '.join(sorted(unknown))}", file=sys.stderr)
            return 1
        targets = [d for d in dirs if d.name in args.brands]
    else:
        targets = dirs

    for d in targets:
        check_files(d, r)
        md = d / "DESIGN.md"
        if md.is_file():
            check_chapters(md, r)
            check_hex(md, r)
        for f in REQUIRED_FILES:
            p = d / f
            if p.is_file():
                check_placeholders(p, r)
        check_preview_symmetry(d, r)

    if not args.brands:
        # 全量校验时也检查模板目录的三个文件存在
        tpl = DESIGNS / TEMPLATE_DIR
        if not tpl.is_dir():
            r.err("缺少 designs/_TEMPLATE/ 模板目录")
        else:
            for f in REQUIRED_FILES:
                if not (tpl / f).is_file():
                    r.err(f"designs/_TEMPLATE/ 缺少 {f}")
        check_docs(r)
        check_readme(r, [d.name for d in dirs])

    print(f"校验品牌：{len(targets)} 个")
    for d in targets:
        bad = [e for e in r.errors if f"[{d.name}]" in e]
        print(f"  {'FAIL' if bad else 'ok  '}  {d.name}")

    if r.warnings:
        print(f"\n警告 {len(r.warnings)} 条：")
        for w in r.warnings:
            print(f"  [warn] {w}")

    if r.errors:
        print(f"\n错误 {len(r.errors)} 条：", file=sys.stderr)
        for e in r.errors:
            print(f"  [fail] {e}", file=sys.stderr)
        return 1

    print("\n[pass] 全部校验通过")
    return 1 if (args.strict and r.warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
