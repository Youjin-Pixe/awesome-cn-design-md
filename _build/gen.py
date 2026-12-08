# -*- coding: utf-8 -*-
"""awesome-cn-design-md 生成器。

从 _build/specs/<slug>.json 生成：
  designs/<slug>/DESIGN.md
  designs/<slug>/preview.html
  designs/<slug>/preview-dark.html

用法:
  python _build/gen.py                # 生成全部品牌
  python _build/gen.py wechat douyin  # 只生成指定品牌
"""
import json
import pathlib
import sys
import html

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPECS = ROOT / "_build" / "specs"
OUT = ROOT / "designs"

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


def e(s):
    return html.escape(str(s), quote=True)


# --------------------------------------------------------------------------
# DESIGN.md
# --------------------------------------------------------------------------
def render_design_md(s):
    L = []
    A = L.append
    A(f"# {s['name_zh']} DESIGN.md")
    A("")
    A(f"> {s['tagline']}")
    A("")
    A(f"> 目录：`designs/{s['slug']}/` · 分类：{s['category']}")
    A("")

    # 1
    A(f"## {CHAPTERS[0]}")
    A("")
    for p in s["theme"]["paragraphs"]:
        A(p)
        A("")
    A("**关键词：** " + " / ".join(s["theme"]["keywords"]))
    A("")
    A("**情绪：** " + " / ".join(s["theme"]["mood"]))
    A("")
    A("**信息密度：** " + s["theme"]["density"])
    A("")
    A("**设计哲学：**")
    A("")
    for p in s["theme"]["philosophy"]:
        A(f"- {p}")
    A("")
    A("**Key Characteristics:**")
    A("")
    for c in s["theme"]["characteristics"]:
        A(f"- {c}")
    A("")

    # 2
    A(f"## {CHAPTERS[1]}")
    A("")
    A(s["palette"]["intro"])
    A("")
    for group in s["palette"]["groups"]:
        A(f"### {group['title']}")
        A("")
        if group.get("note"):
            A(group["note"])
            A("")
        A("| 语义名 | 值 | 功能角色 | 来源 |")
        A("|---|---|---|---|")
        for c in group["colors"]:
            src = c.get("source", "")
            src = f"[来源]({src})" if src else "—"
            A(f"| {c['name']} | `{c['hex']}` | {c['role']} | {src} |")
        A("")
    if s["palette"].get("dark"):
        A("### 深色模式（Dark Mode）")
        A("")
        A(s["palette"]["dark"].get("note", ""))
        A("")
        A("| 语义名 | 浅色 | 深色 | 来源 |")
        A("|---|---|---|---|")
        for c in s["palette"]["dark"]["pairs"]:
            src = c.get("source", "")
            src = f"[来源]({src})" if src else "—"
            A(f"| {c['name']} | `{c['light']}` | `{c['dark']}` | {src} |")
        A("")

    # 3
    A(f"## {CHAPTERS[2]}")
    A("")
    A("### 字体族")
    A("")
    A("```css")
    A(f"font-family: {s['typography']['stack']};")
    A("```")
    A("")
    if s["typography"].get("digits"):
        A("数字专用字体族：")
        A("")
        A("```css")
        A(f"font-family: {s['typography']['digits']};")
        A("```")
        A("")
    if s["typography"].get("family_note"):
        A(s["typography"]["family_note"])
        A("")
    A("### 字阶表")
    A("")
    A("| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |")
    A("|---|---|---|---|---|---|")
    for t in s["typography"]["scale"]:
        src = t.get("source", "")
        src = f"[来源]({src})" if src else "—"
        A(f"| {t['token']} | {t['size']} | {t['weight']} | {t['lh']} | {t['usage']} | {src} |")
    A("")
    A("### 排版原则")
    A("")
    for p in s["typography"]["principles"]:
        A(f"- {p}")
    A("")

    # 4
    A(f"## {CHAPTERS[3]}")
    A("")
    for comp in s["components"]:
        A(f"### {comp['title']}")
        A("")
        if comp.get("intro"):
            A(comp["intro"])
            A("")
        if comp.get("states"):
            A("| 状态 | 表现 |")
            A("|---|---|")
            for st in comp["states"]:
                A(f"| {st['state']} | {st['desc']} |")
            A("")
        if comp.get("css"):
            A("```css")
            A(comp["css"])
            A("```")
            A("")
        # B 阶段扩展：HTML 结构
        if comp.get("html"):
            A("**HTML 结构：**")
            A("")
            A("```html")
            A(comp["html"])
            A("```")
            A("")
        # B 阶段扩展：框架组件代码
        if comp.get("frameworks"):
            for fw in comp["frameworks"]:
                A(f"**{fw['name']}：**")
                A("")
                A(f"```{fw.get('lang', 'jsx')}")
                A(fw["code"])
                A("```")
                A("")
        for b in comp.get("bullets", []):
            A(f"- {b}")
        if comp.get("bullets"):
            A("")

    # B 阶段扩展：宿主环境规范（小程序 / WebView 约束）
    host = s.get("host_env")
    if host:
        A("### 宿主环境规范")
        A("")
        if host.get("intro"):
            A(host["intro"])
            A("")
        for block in host.get("blocks", []):
            A(f"#### {block['title']}")
            A("")
            if block.get("note"):
                A(block["note"])
                A("")
            if block.get("rows"):
                A("| 项 | 值 | 说明 |")
                A("|---|---|---|")
                for row in block["rows"]:
                    A(f"| {row['key']} | `{row['value']}` | {row['desc']} |")
                A("")
            if block.get("css"):
                A("```css")
                A(block["css"])
                A("```")
                A("")
            if block.get("bullets"):
                for b in block["bullets"]:
                    A(f"- {b}")
                A("")

    # 5
    A(f"## {CHAPTERS[4]}")
    A("")
    for p in s["layout"]["paragraphs"]:
        A(p)
        A("")
    A("### 间距刻度")
    A("")
    A("| Token | 值 | 用途 | 来源 |")
    A("|---|---|---|---|")
    for sp in s["layout"]["spacing"]:
        src = sp.get("source", "")
        src = f"[来源]({src})" if src else "—"
        A(f"| {sp['token']} | `{sp['value']}` | {sp['usage']} | {src} |")
    A("")
    A("### 栅格与容器")
    A("")
    for g in s["layout"]["grid"]:
        A(f"- {g}")
    A("")
    A("### 留白哲学")
    A("")
    for w in s["layout"]["whitespace"]:
        A(f"- {w}")
    A("")

    # 6
    A(f"## {CHAPTERS[5]}")
    A("")
    for p in s["depth"]["paragraphs"]:
        A(p)
        A("")
    A("| 层级 | 处理 | 用途 | 来源 |")
    A("|---|---|---|---|")
    for lv in s["depth"]["levels"]:
        src = lv.get("source", "")
        src = f"[来源]({src})" if src else "—"
        A(f"| {lv['level']} | `{lv['treatment']}` | {lv['use']} | {src} |")
    A("")

    # B 阶段扩展：深色模式实现
    dark_impl = s.get("dark_implementation")
    if dark_impl:
        A("### 深色模式实现")
        A("")
        if dark_impl.get("intro"):
            A(dark_impl["intro"])
            A("")
        if dark_impl.get("strategy"):
            A(f"**切换策略：** {dark_impl['strategy']}")
            A("")
        if dark_impl.get("css"):
            A("```css")
            A(dark_impl["css"])
            A("```")
            A("")
        if dark_impl.get("bullets"):
            for b in dark_impl["bullets"]:
                A(f"- {b}")
            A("")

    # 7
    A(f"## {CHAPTERS[6]}")
    A("")
    A("### Do")
    A("")
    for d in s["dos"]:
        A(f"- ✅ {d}")
    A("")
    A("### Don't")
    A("")
    for d in s["donts"]:
        A(f"- ❌ {d}")
    A("")

    # B 阶段扩展：正反例对比
    contrast = s.get("contrast_examples")
    if contrast:
        A("### 正反例对比")
        A("")
        if contrast.get("intro"):
            A(contrast["intro"])
            A("")
        for ex in contrast.get("items", []):
            A(f"#### {ex['title']}")
            A("")
            if ex.get("note"):
                A(ex["note"])
                A("")
            A("**✅ 正确：**")
            A("")
            A("```css")
            A(ex["good"])
            A("```")
            A("")
            A("**❌ 错误：**")
            A("")
            A("```css")
            A(ex["bad"])
            A("```")
            A("")
            if ex.get("why"):
                A(f"**为什么：** {ex['why']}")
                A("")

    # 8
    A(f"## {CHAPTERS[7]}")
    A("")
    A("### 断点")
    A("")
    A("| 名称 | 宽度 | 布局 | 备注 |")
    A("|---|---|---|---|")
    for b in s["responsive"]["breakpoints"]:
        A(f"| {b['name']} | {b['width']} | {b['layout']} | {b['notes']} |")
    A("")
    A("### 触控目标")
    A("")
    for t in s["responsive"]["touch"]:
        A(f"- {t}")
    A("")
    A("### 折叠策略")
    A("")
    for c in s["responsive"]["collapse"]:
        A(f"- {c}")
    A("")
    if s["responsive"].get("type_note"):
        A("### 移动端字号")
        A("")
        A(s["responsive"]["type_note"])
        A("")

    # 9
    A(f"## {CHAPTERS[8]}")
    A("")
    A("### 速查色值表")
    A("")
    A("```css")
    for c in s["prompt"]["quick_colors"]:
        A(f"{c['var']}: {c['value']};   /* {c['role']} */")
    A("```")
    A("")
    A("### 速查字阶")
    A("")
    for t in s["prompt"]["quick_type"]:
        A(f"- {t}")
    A("")
    A("### 组件一行式")
    A("")
    A("```css")
    for c in s["prompt"]["oneliners"]:
        A(f"/* {c['name']} */")
        A(c["css"])
    A("```")
    A("")
    A("### 可直接复制的 Prompt")
    A("")
    for i, p in enumerate(s["prompt"]["prompts"], 1):
        A(f"{i}. {p}")
    A("")
    if s.get("verify"):
        A("### 需人工复核项")
        A("")
        for v in s["verify"]:
            A(f"- {v}")
        A("")
    A("### 来源")
    A("")
    for u in s["sources"]:
        A(f"- {u}")
    A("")
    return "\n".join(L)


# --------------------------------------------------------------------------
# preview.html
# --------------------------------------------------------------------------
PREVIEW_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:%(stack)s;background:var(--bg);color:var(--text);
  -webkit-font-smoothing:antialiased;padding:32px 24px 64px}
.wrap{max-width:960px;margin:0 auto}
h1{font-size:%(h1)s;font-weight:600;line-height:1.25}
.sub{color:var(--text2);font-size:14px;margin-top:8px}
.sec{margin-top:40px}
.sec>h2{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;
  color:var(--text3);margin-bottom:16px}
.swatches{display:grid;grid-template-columns:repeat(auto-fill,minmax(168px,1fr));gap:12px}
.sw{border-radius:%(r_card)s;overflow:hidden;border:1px solid var(--line);background:var(--surface)}
.sw .chip{height:72px}
.sw .meta{padding:10px 12px}
.sw .nm{font-size:13px;font-weight:500}
.sw .hx{font-size:12px;color:var(--text2);font-family:ui-monospace,Menlo,Consolas,monospace;
  margin-top:2px;word-break:break-all;line-height:1.35}
.sw .rl{font-size:11px;color:var(--text3);margin-top:4px;line-height:1.4;
  word-break:break-word}
.types{display:flex;flex-direction:column;gap:0;border:1px solid var(--line);
  border-radius:%(r_card)s;overflow:hidden;background:var(--surface)}
.ty{display:flex;align-items:baseline;gap:16px;padding:14px 16px;border-bottom:1px solid var(--line)}
.ty:last-child{border-bottom:0}
.ty .tk{width:112px;flex:none;font-size:11px;color:var(--text3);
  font-family:ui-monospace,Menlo,Consolas,monospace}
.ty .sp{width:118px;flex:none;font-size:11px;color:var(--text2)}
.ty .sm{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.row{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.btn{height:%(btn_h)s;padding:%(btn_pad)s;border-radius:%(r_btn)s;border:0;
  font-size:%(btn_fs)s;font-weight:%(btn_fw)s;font-family:inherit;cursor:pointer;
  display:inline-flex;align-items:center;justify-content:center}
.btn-primary{background:var(--primary);color:var(--on-primary)}
.btn-primary:hover{background:var(--primary-hover)}
.btn-primary:active{background:var(--primary-active)}
.btn-primary[disabled]{background:var(--fill);color:var(--text3);cursor:not-allowed}
.btn-secondary{background:var(--fill);color:var(--text)}
.btn-secondary:hover{background:var(--fill-hover)}
.btn-secondary:active{background:var(--fill-active)}
.btn-secondary[disabled]{opacity:.4;cursor:not-allowed}
.btn-ghost{background:transparent;color:var(--primary);border:1px solid var(--primary)}
.btn-ghost:hover{background:var(--primary-tint)}
.btn-ghost[disabled]{color:var(--text3);border-color:var(--line);cursor:not-allowed}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:%(gap)s}
.card{background:var(--surface);border-radius:%(r_card)s;%(card_extra)s}
.card .ph{height:120px;background:var(--fill);border-radius:%(r_card)s %(r_card)s 0 0}
.card .bd{padding:%(card_pad)s}
.card .ti{font-size:16px;font-weight:500;line-height:1.4}
.card .tx{font-size:14px;color:var(--text2);line-height:1.5;margin-top:6px}
.card .ft{display:flex;align-items:center;gap:8px;padding:0 %(card_pad)s %(card_pad)s;
  font-size:12px;color:var(--text3)}
.av{width:28px;height:28px;border-radius:50%%;background:var(--primary-tint);flex:none}
.inp{width:100%%;height:%(inp_h)s;border-radius:%(r_inp)s;border:1px solid var(--line);
  background:var(--input-bg);color:var(--text);font-size:%(inp_fs)s;font-family:inherit;
  padding:0 %(inp_pad)s}
.inp::placeholder{color:var(--text3)}
.inp:focus{outline:2px solid var(--primary);outline-offset:1px}
.nav{display:flex;align-items:center;justify-content:center;height:%(nav_h)s;
  background:var(--surface);border-bottom:1px solid var(--line);position:relative;
  border-radius:%(r_card)s %(r_card)s 0 0}
.nav .t{font-size:17px;font-weight:500}
.nav .l{position:absolute;left:16px;font-size:17px;color:var(--text2)}
.nav .r{position:absolute;right:16px;font-size:17px;color:var(--text2)}
.tabbar{display:flex;height:%(tab_h)s;background:var(--surface);border-top:1px solid var(--line);
  border-radius:0 0 %(r_card)s %(r_card)s}
.tab{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;
  gap:3px;font-size:%(tab_fs)s;color:var(--text3)}
.tab .ic{width:24px;height:24px;border-radius:6px;background:currentColor;opacity:.55}
.tab.on{color:var(--primary)}
.tab.on .ic{opacity:1}
.tags{display:flex;flex-wrap:wrap;gap:8px}
.tag{padding:4px 12px;border-radius:999px;font-size:12px;background:var(--fill);color:var(--text2)}
.tag.on{background:var(--primary);color:var(--on-primary)}
.note{font-size:12px;color:var(--text3);line-height:1.6;margin-top:16px}
.note code{font-family:ui-monospace,Menlo,Consolas,monospace;color:var(--text2)}
.foot{margin-top:48px;padding-top:20px;border-top:1px solid var(--line);
  font-size:12px;color:var(--text3);line-height:1.7}
"""

LIGHT_VARS = """:root{
--bg:%(bg)s;--surface:%(surface)s;--text:%(text)s;--text2:%(text2)s;--text3:%(text3)s;
--line:%(line)s;--fill:%(fill)s;--fill-hover:%(fill_hover)s;--fill-active:%(fill_active)s;
--primary:%(primary)s;--primary-hover:%(primary_hover)s;--primary-active:%(primary_active)s;
--on-primary:%(on_primary)s;--primary-tint:%(primary_tint)s;--input-bg:%(input_bg)s;
--elev-1:%(elev1)s;--elev-2:%(elev2)s}"""

DARK_VARS = """:root{
--bg:%(bg)s;--surface:%(surface)s;--text:%(text)s;--text2:%(text2)s;--text3:%(text3)s;
--line:%(line)s;--fill:%(fill)s;--fill-hover:%(fill_hover)s;--fill-active:%(fill_active)s;
--primary:%(primary)s;--primary-hover:%(primary_hover)s;--primary-active:%(primary_active)s;
--on-primary:%(on_primary)s;--primary-tint:%(primary_tint)s;--input-bg:%(input_bg)s;
--elev-1:%(elev1)s;--elev-2:%(elev2)s}"""


def render_preview(s, dark=False):
    p = s["preview"]
    theme = p["dark"] if dark else p["light"]
    vars_css = (DARK_VARS if dark else LIGHT_VARS) % theme
    css = PREVIEW_CSS % p["metrics"]
    title = f"{s['name_zh']} · {'深色' if dark else '浅色'}预览"
    other = "preview.html" if dark else "preview-dark.html"
    other_label = "浅色版" if dark else "深色版"

    sw = []
    for c in s["palette"]["flat"]:
        sw.append(
            f'<div class="sw"><div class="chip" style="background:{e(c["hex"])}"></div>'
            f'<div class="meta"><div class="nm">{e(c["name"])}</div>'
            f'<div class="hx">{e(c["hex"])}</div>'
            f'<div class="rl">{e(c["role"])}</div></div></div>'
        )
    swatches = "\n".join(sw)

    ty = []
    for t in s["typography"]["scale"]:
        ty.append(
            f'<div class="ty"><div class="tk">{e(t["token"])}</div>'
            f'<div class="sp">{e(t["size"])} / {e(t["weight"])} / {e(t["lh"])}</div>'
            f'<div class="sm" style="font-size:{e(t["size"])};font-weight:{e(t["weight"])};'
            f'line-height:{e(t["lh"])}">设计系统 Design System {e(t["usage"])}</div></div>'
        )
    types = "\n".join(ty)

    comps = s.get("preview_samples", {})
    cards = comps.get(
        "cards",
        [
            {"title": "卡片标题", "text": "次要说明文字，用于展示卡片的正文内容层级。"},
            {"title": "第二张卡片", "text": "卡片之间依靠背景色差与间距区分层级。"},
            {"title": "第三张卡片", "text": "圆角、留白与字阶共同决定品牌气质。"},
        ],
    )
    card_html = "\n".join(
        f'<div class="card"><div class="ph"></div><div class="bd">'
        f'<div class="ti">{e(c["title"])}</div><div class="tx">{e(c["text"])}</div></div>'
        f'<div class="ft"><div class="av"></div><span>{e(c.get("foot", "设计规范"))}</span></div></div>'
        for c in cards
    )
    tabs = comps.get("tabs", ["首页", "发现", "消息", "我的"])
    tab_html = "\n".join(
        f'<div class="tab{" on" if i == 0 else ""}"><div class="ic"></div>{e(t)}</div>'
        for i, t in enumerate(tabs)
    )
    tags = comps.get("tags", ["推荐", "热门", "最新", "关注"])
    tag_html = "\n".join(
        f'<span class="tag{" on" if i == 0 else ""}">{e(t)}</span>' for i, t in enumerate(tags)
    )
    nav_title = comps.get("nav_title", s["name_zh"])
    primary_label = comps.get("primary_label", "主要操作")
    secondary_label = comps.get("secondary_label", "次要操作")
    ghost_label = comps.get("ghost_label", "文字按钮")

    mode_note = (
        "本页为深色版：仅替换表面色与文本色，结构、间距、组件与浅色版完全一致。"
        if dark
        else "本页为浅色版：结构与深色版完全一致，仅替换表面色与文本色。"
    )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<style>
{vars_css}
{css}
</style>
</head>
<body>
<div class="wrap">
  <h1>{e(s['name_zh'])} 设计系统预览</h1>
  <div class="sub">{e(s['tagline'])}</div>
  <div class="sub">当前：<strong>{'深色' if dark else '浅色'}</strong> · 切换到 <a href="{other}" style="color:var(--primary)">{other_label}</a> · 返回 <a href="DESIGN.md" style="color:var(--primary)">DESIGN.md</a></div>

  <div class="sec">
    <h2>Color Palette · 色板</h2>
    <div class="swatches">
{swatches}
    </div>
    <div class="note">色值来自：{e(s['preview'].get('color_source', '见 DESIGN.md 第 2 章来源列'))}</div>
  </div>

  <div class="sec">
    <h2>Typography · 字阶</h2>
    <div class="types">
{types}
    </div>
  </div>

  <div class="sec">
    <h2>Buttons · 按钮各状态</h2>
    <div class="row">
      <button class="btn btn-primary">{e(primary_label)}</button>
      <button class="btn btn-primary" style="background:var(--primary-hover)">hover</button>
      <button class="btn btn-primary" style="background:var(--primary-active)">active</button>
      <button class="btn btn-primary" disabled>disabled</button>
    </div>
    <div class="row" style="margin-top:12px">
      <button class="btn btn-secondary">{e(secondary_label)}</button>
      <button class="btn btn-secondary" style="background:var(--fill-hover)">hover</button>
      <button class="btn btn-secondary" style="background:var(--fill-active)">active</button>
      <button class="btn btn-secondary" disabled>disabled</button>
    </div>
    <div class="row" style="margin-top:12px">
      <button class="btn btn-ghost">{e(ghost_label)}</button>
      <button class="btn btn-ghost" style="background:var(--primary-tint)">hover</button>
      <button class="btn btn-ghost" disabled>disabled</button>
    </div>
  </div>

  <div class="sec">
    <h2>Cards · 卡片</h2>
    <div class="cards">
{card_html}
    </div>
  </div>

  <div class="sec">
    <h2>Input · 输入框</h2>
    <div style="max-width:420px">
      <input class="inp" placeholder="{e(comps.get('placeholder', '搜索'))}">
    </div>
  </div>

  <div class="sec">
    <h2>Tags · 标签</h2>
    <div class="tags">
{tag_html}
    </div>
  </div>

  <div class="sec">
    <h2>Navigation · 导航条与标签栏</h2>
    <div style="max-width:420px;border:1px solid var(--line);border-radius:{e(p['metrics']['r_card'])}">
      <div class="nav"><span class="l">‹</span><span class="t">{e(nav_title)}</span><span class="r">···</span></div>
      <div class="tabbar">
{tab_html}
      </div>
    </div>
  </div>

  <div class="foot">
    <div>{e(mode_note)}</div>
    <div>本页由 <code>scripts/check.py</code> 校验结构，色值与字号来源见 <a href="DESIGN.md" style="color:var(--primary)">DESIGN.md</a>。</div>
    <div>设计特征归属 {e(s['name_zh'])} 原作者，本仓库仅作研究整理。</div>
  </div>
</div>
</body>
</html>
"""


def main():
    slugs = sys.argv[1:] or sorted(p.stem for p in SPECS.glob("*.json"))
    for slug in slugs:
        spec_path = SPECS / f"{slug}.json"
        if not spec_path.exists():
            print(f"[skip] 无 spec: {slug}")
            continue
        s = json.loads(spec_path.read_text(encoding="utf-8"))
        d = OUT / slug
        d.mkdir(parents=True, exist_ok=True)
        (d / "DESIGN.md").write_text(render_design_md(s), encoding="utf-8")
        (d / "preview.html").write_text(render_preview(s, False), encoding="utf-8")
        (d / "preview-dark.html").write_text(render_preview(s, True), encoding="utf-8")
        print(f"[ok] {slug}")


if __name__ == "__main__":
    main()
