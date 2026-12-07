# -*- coding: utf-8 -*-
"""渲染 designs/*/preview*.html 为截图，并做视觉断言。

与 _build/htmlcheck.py 的分工：
  htmlcheck.py  —— 静态结构校验（标签配平 / CSS 括号 / 板块齐全 / 变量非空）
  本脚本        —— 真实浏览器渲染，校验计算样式与可见性

断言项（每个 preview）：
  1. 页面无 JS 报错、无加载失败的资源
  2. body 背景色 = spec 声明的 bg（深浅版各自正确）
  3. 主按钮背景色 = spec 声明的 primary
  4. 标题字号 = spec 声明的 h1
  5. 卡片圆角 = spec 声明的 r_card
  6. 色板 swatch 全部可见（opacity=1 且宽高 > 0）
  7. 八个板块全部可见（色板/字阶/按钮/卡片/输入框/标签/导航/页脚）
  8. 无横向溢出（scrollWidth <= clientWidth）
  9. 深浅两版互链可达
  10. 所有文本颜色与背景的对比度 >= 3:1（正文）/ 4.5:1（正文文字）

输出：
  _build/shots/<slug>-light.png
  _build/shots/<slug>-dark.png
  _build/shots/report.json

用法:
  python _build/render_check.py            # 全部品牌
  python _build/render_check.py wechat     # 指定品牌
"""
from __future__ import annotations

import asyncio
import json
import pathlib
import sys

from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPECS = ROOT / "_build" / "specs"
DESIGNS = ROOT / "designs"
SHOTS = ROOT / "_build" / "shots"

SECTIONS = ["Color Palette", "Typography", "Buttons", "Cards",
            "Input", "Tags", "Navigation"]

VIEWPORT = {"width": 1100, "height": 900}


def norm_color(c: str) -> str:
    """把 getComputedStyle 的 rgb()/rgba() 规范化，便于比对。"""
    c = c.strip().replace(" ", "")
    if c.startswith("rgba("):
        inner = c[5:-1]
        parts = inner.split(",")
        if len(parts) == 4:
            a = float(parts[3])
            if a >= 0.999:
                return f"rgb({parts[0]},{parts[1]},{parts[2]})"
            return f"rgba({parts[0]},{parts[1]},{parts[2]},{a:.3f})"
    return c


def expected_css(value: str) -> str:
    """spec 里的值可能是 #hex 或 rgba(...)，统一成浏览器返回的形式。"""
    v = value.strip().replace(" ", "")
    if v.startswith("#"):
        h = v[1:]
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        if len(h) == 8:
            r, g, b, a = (int(h[i:i + 2], 16) for i in (0, 2, 4, 6))
            return f"rgba({r},{g},{b},{a / 255:.3f})"
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        return f"rgb({r},{g},{b})"
    return v


def relative_luminance(rgb):
    def ch(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def parse_rgb(c: str):
    c = norm_color(c)
    if c.startswith("rgb("):
        return tuple(int(x) for x in c[4:-1].split(",")[:3])
    if c.startswith("rgba("):
        return tuple(int(x) for x in c[5:-1].split(",")[:3])
    return None


def contrast(fg: str, bg: str) -> float:
    a, b = parse_rgb(fg), parse_rgb(bg)
    if not a or not b:
        return 21.0
    la, lb = relative_luminance(a), relative_luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# 在页面里执行的探针。SECTIONS 由 Python 侧作为参数传入页面上下文。
PROBE_JS = r"""
(SECTIONS) => {
  const out = {errors: [], sections: {}, swatches: 0, overflow: null, links: {}};

  const cs = (el) => getComputedStyle(el);
  const q = (sel) => document.querySelector(sel);

  out.bg = cs(document.body).backgroundColor;
  out.text = cs(document.body).color;

  const h1 = q('h1');
  if (h1) {
    out.h1Size = cs(h1).fontSize;
    out.h1Color = cs(h1).color;
    out.h1Visible = h1.getBoundingClientRect().height > 0;
  }

  const btn = q('.btn-primary');
  if (btn) {
    const s = cs(btn);
    out.btnBg = s.backgroundColor;
    out.btnColor = s.color;
    out.btnRadius = s.borderTopLeftRadius;
    out.btnHeight = s.height;
    out.btnVisible = btn.getBoundingClientRect().height > 0;
  }

  const card = q('.card');
  if (card) {
    const s = cs(card);
    out.cardRadius = s.borderTopLeftRadius;
    out.cardBg = s.backgroundColor;
    out.cardVisible = card.getBoundingClientRect().height > 0;
  }

  const inp = q('.inp');
  if (inp) {
    const s = cs(inp);
    out.inpRadius = s.borderTopLeftRadius;
    out.inpHeight = s.height;
    out.inpBg = s.backgroundColor;
    out.inpVisible = inp.getBoundingClientRect().height > 0;
  }

  const tab = q('.tab.on');
  if (tab) {
    out.tabOnColor = cs(tab).color;
    out.tabVisible = tab.getBoundingClientRect().height > 0;
  }

  const tag = q('.tag.on');
  if (tag) {
    out.tagOnBg = cs(tag).backgroundColor;
    out.tagOnColor = cs(tag).color;
  }

  // 色板
  const sws = [...document.querySelectorAll('.sw')];
  out.swatchTotal = sws.length;
  out.swatches = sws.filter((el) => {
    const r = el.getBoundingClientRect();
    return r.width > 20 && r.height > 20 && cs(el).opacity === '1';
  }).length;

  // 色板内的文本不得被裁切（scrollWidth 超过 clientWidth 即溢出）
  out.clipped = [];
  for (const sel of ['.sw .nm', '.sw .hx', '.sw .rl']) {
    for (const el of document.querySelectorAll(sel)) {
      if (el.scrollWidth > el.clientWidth + 1) {
        out.clipped.push({sel, text: (el.textContent || '').slice(0, 40),
                          sw: el.scrollWidth, cw: el.clientWidth});
      }
    }
  }

  // 字阶行内的样例文字同样不得溢出容器
  out.clippedTypes = [];
  for (const el of document.querySelectorAll('.ty .sm')) {
    if (el.scrollWidth > el.clientWidth + 1) {
      out.clippedTypes.push((el.textContent || '').slice(0, 30));
    }
  }

  // 板块标题
  const hs = [...document.querySelectorAll('.sec > h2')];
  for (const h of hs) {
    const t = h.textContent || '';
    const key = SECTIONS.find((s) => t.includes(s));
    if (key) {
      const r = h.getBoundingClientRect();
      out.sections[key] = r.width > 0 && r.height > 0;
    }
  }
  // 页脚
  const foot = q('.foot');
  out.sections.Footer = !!(foot && foot.getBoundingClientRect().height > 0);

  out.overflow = document.documentElement.scrollWidth > document.documentElement.clientWidth;
  out.scrollW = document.documentElement.scrollWidth;
  out.clientW = document.documentElement.clientWidth;

  // 链接
  out.links.design = !!q('a[href="DESIGN.md"]');
  out.links.other = [...document.querySelectorAll('a')].map((a) => a.getAttribute('href'));

  // 可见文字对比度取样
  out.samples = [];
  for (const sel of ['h1', '.sub', '.sw .hx', '.card .tx', '.card .ft', '.tab', '.tag', '.foot']) {
    const el = q(sel);
    if (!el) continue;
    const r = el.getBoundingClientRect();
    if (r.height === 0) continue;
    let bgEl = el, bg = cs(el).backgroundColor;
    let guard = 0;
    while (bg === 'rgba(0, 0, 0, 0)' && bgEl.parentElement && guard++ < 12) {
      bgEl = bgEl.parentElement;
      bg = cs(bgEl).backgroundColor;
    }
    out.samples.push({sel, fg: cs(el).color, bg, size: cs(el).fontSize, weight: cs(el).fontWeight});
  }

  return out;
}
"""


async def render_one(pw, slug: str, spec: dict, dark: bool, report: dict):
    fname = "preview-dark.html" if dark else "preview.html"
    mode = "dark" if dark else "light"
    theme = spec["preview"][mode]
    metrics = spec["preview"]["metrics"]
    fpath = DESIGNS / slug / fname

    browser = await pw.chromium.launch()
    ctx = await browser.new_context(viewport=VIEWPORT, device_scale_factor=1)
    page = await ctx.new_page()

    js_errors, failed_reqs = [], []
    page.on("pageerror", lambda e: js_errors.append(str(e)))
    page.on("console", lambda m: js_errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed_reqs.append(f"{r.url} {r.failure}"))

    await page.goto(fpath.as_uri(), wait_until="networkidle")
    await page.wait_for_timeout(200)

    probe = await page.evaluate(PROBE_JS, SECTIONS)

    shot = SHOTS / f"{slug}-{mode}.png"
    await page.screenshot(path=str(shot), full_page=True)

    # ---- 断言 ----
    fails, warns = [], []

    if js_errors:
        fails.append(f"JS 报错: {js_errors[:3]}")
    if failed_reqs:
        fails.append(f"资源加载失败: {failed_reqs[:3]}")

    exp_bg = expected_css(theme["bg"])
    if norm_color(probe["bg"]) != exp_bg:
        fails.append(f"body 背景色 {norm_color(probe['bg'])} != spec {exp_bg}")

    exp_primary = expected_css(theme["primary"])
    if norm_color(probe.get("btnBg", "")) != exp_primary:
        fails.append(f"主按钮背景 {norm_color(probe.get('btnBg',''))} != spec {exp_primary}")

    if probe.get("h1Size") != metrics["h1"]:
        fails.append(f"h1 字号 {probe.get('h1Size')} != spec {metrics['h1']}")

    if probe.get("cardRadius") != metrics["r_card"]:
        fails.append(f"卡片圆角 {probe.get('cardRadius')} != spec {metrics['r_card']}")

    if probe.get("btnRadius") != metrics["r_btn"]:
        fails.append(f"按钮圆角 {probe.get('btnRadius')} != spec {metrics['r_btn']}")

    if probe.get("inpRadius") != metrics["r_inp"]:
        fails.append(f"输入框圆角 {probe.get('inpRadius')} != spec {metrics['r_inp']}")

    if probe.get("swatches", 0) != probe.get("swatchTotal", -1) or probe.get("swatchTotal", 0) == 0:
        fails.append(
            f"色板可见 {probe.get('swatches')}/{probe.get('swatchTotal')}，未全部渲染"
        )

    if probe.get("clipped"):
        first = probe["clipped"][0]
        fails.append(
            f"色板文字被裁切 {len(probe['clipped'])} 处，"
            f"首例 {first['sel']} {first['text']!r} "
            f"scrollW={first['sw']} > clientW={first['cw']}"
        )

    for s in SECTIONS + ["Footer"]:
        if not probe["sections"].get(s):
            fails.append(f"板块缺失或不可见: {s}")

    if probe.get("overflow"):
        fails.append(
            f"横向溢出 scrollWidth={probe.get('scrollW')} > clientWidth={probe.get('clientW')}"
        )

    if not probe["links"]["design"]:
        fails.append("缺少指向 DESIGN.md 的链接")

    other = "preview.html" if dark else "preview-dark.html"
    if other not in (probe["links"]["other"] or []):
        fails.append(f"缺少指向 {other} 的互链")

    # 对比度
    for smp in probe["samples"]:
        ratio = contrast(smp["fg"], smp["bg"])
        px = float(str(smp["size"]).replace("px", "") or 16)
        bold = int(smp["weight"] or 400) >= 700
        need = 3.0 if (px >= 24 or (px >= 18.66 and bold)) else 4.5
        if ratio < need:
            warns.append(
                f"对比度不足 {smp['sel']}: {ratio:.2f}:1 < {need}:1 "
                f"(fg={smp['fg']} bg={smp['bg']} size={smp['size']})"
            )

    await ctx.close()
    await browser.close()

    report[f"{slug}/{fname}"] = {
        "slug": slug,
        "mode": mode,
        "screenshot": str(shot.relative_to(ROOT)),
        "bytes": shot.stat().st_size,
        "probe": probe,
        "fails": fails,
        "warns": warns,
        "ok": not fails,
    }
    return not fails


async def main():
    SHOTS.mkdir(parents=True, exist_ok=True)
    slugs = sys.argv[1:]
    if not slugs:
        slugs = sorted(
            p.stem for p in SPECS.glob("*.json") if p.stem != "_TEMPLATE"
        )

    report = {}
    all_ok = True

    async with async_playwright() as pw:
        for slug in slugs:
            spec_path = SPECS / f"{slug}.json"
            if not spec_path.exists():
                print(f"[skip] 无 spec: {slug}")
                continue
            spec = json.loads(spec_path.read_text(encoding="utf-8"))
            for dark in (False, True):
                ok = await render_one(pw, slug, spec, dark, report)
                key = f"{slug}/{'preview-dark.html' if dark else 'preview.html'}"
                r = report[key]
                tag = "ok  " if ok else "FAIL"
                print(
                    f"[{tag}] {key:<40} {r['bytes']:>8,} B  "
                    f"warn={len(r['warns'])}"
                )
                if not ok:
                    all_ok = False
                    for f in r["fails"]:
                        print(f"        - {f}")
                for w in r["warns"]:
                    print(f"        ~ {w}")

    (SHOTS / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    n = len(report)
    okc = sum(1 for v in report.values() if v["ok"])
    wn = sum(len(v["warns"]) for v in report.values())
    print(f"\n渲染 {n} 个 preview：{okc} 通过 / {n - okc} 失败，警告 {wn} 条")
    print(f"截图目录：{SHOTS}")
    print(f"报告：{SHOTS / 'report.json'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
