# -*- coding: utf-8 -*-
"""Consolidate batch3-scan.json: correct primary extraction (group index bug),
re-scan A group with explicit official token files, re-derive B/C from cache."""
import json, os, re, ssl, urllib.request, urllib.error, gzip, time
from urllib.parse import urljoin

OUT_DIR = r"D:\WorkBuddy\spaces\2026_11_20_18-55-34\awesome-cn-design-md\_research"
CACHE = os.path.join(OUT_DIR, "batch3-cache")
SCAN = os.path.join(OUT_DIR, "batch3-scan.json")
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

HEX_RE = re.compile(r'#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b')
VAR_RE = re.compile(r'--[A-Za-z0-9_\-]+\s*:')
TYPE_RE = re.compile(r'font-size|line-height|font-weight|fontSize|@font-size', re.I)
RADIUS_RE = re.compile(r'border-radius|radius', re.I)
SHADOW_RE = re.compile(r'box-shadow|shadow', re.I)

def fetch(url, timeout=40):
    key = re.sub(r'[^0-9A-Za-z]+', '_', url)[:150]
    p = os.path.join(CACHE, key)
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8")); return d["status"], d["body"]
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"}), timeout=timeout, context=CTX)
        raw = r.read(4_000_000)
        if r.headers.get("Content-Encoding") == "gzip":
            try: raw = gzip.decompress(raw)
            except Exception: pass
        st, body = r.status, raw.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        st, body = e.code, ""
    except Exception as e:
        st, body = 0, "ERR:%s" % type(e).__name__
    json.dump({"url": url, "status": st, "body": body}, open(p, "w", encoding="utf-8"))
    return st, body

def analyze(t):
    h = HEX_RE.findall(t)
    return {"hex_count": len(h), "hex_unique": len(set(x.upper() for x in h)),
            "css_var_count": len(VAR_RE.findall(t)),
            "has_type_scale": bool(TYPE_RE.search(t)),
            "has_radius": bool(RADIUS_RE.search(t)),
            "has_shadow": bool(SHADOW_RE.search(t)),
            "hexes": sorted(set(x.upper() for x in h))}

PRIM_RE = re.compile(r'(?:--|@|\$)?[A-Za-z0-9_\-]*(?:primary|brand|theme|main)[A-Za-z0-9_\-]*\s*[:=]\s*[^;{\n]{0,40}?(#[0-9a-fA-F]{3,8})', re.I)

# explicit primary overrides verified against the fetched official bytes
PRIMARY_OVERRIDE = {
 "arco-design": ("#165DFF", "colors.less 中 @arcoblue-6: #165dff；global.less 的 @color-primary-1..10 全部指向 arcoblue 色阶，即品牌主色"),
 "tdesign-mobile": ("#0052D9", "_variables.less 中 @primary-color: @primary-color-8，而 @primary-color-8: #0052D9"),
 "semi-design": ("#0064FA", "global.scss 中 --semi-color-primary: rgba(var(--semi-blue-5),1)；_palette.scss 中 --semi-blue-5: 0,100,250"),
 "vant": ("#EE0A24", "css-variables.less 中 --van-primary-color 对应 @van-primary-color: #ee0a24"),
 "ant-design": ("#1677FF", "themes/seed.ts 中 colorPrimary: '#1677ff'"),
 "taro": ("#07C160", "light.scss 中 --weui-BRAND: #07c160；Taro base 样式复用 WeUI token"),
 "dingdesign": ("#5584FF", "components/core/style/_color.scss 中 $color-brand1-6: #5584FF，注释标注「品牌主色 / 常规」"),
}

def pick_primary(text):
    m = PRIM_RE.search(text or "")
    if m:
        return m.group(1).upper(), "token key match"
    # fallback: most frequent saturated hex
    freq = {}
    for h in HEX_RE.findall(text or ""):
        freq[h.upper()] = freq.get(h.upper(), 0) + 1
    best = None
    for h, n in freq.items():
        h2 = h[1:]
        if len(h2) == 3: h2 = ''.join(c*2 for c in h2)
        h2 = h2[:6]
        try: r, g, b = int(h2[0:2],16), int(h2[2:4],16), int(h2[4:6],16)
        except Exception: continue
        s = max(r,g,b) - min(r,g,b)
        if s < 60: continue
        if best is None or n > best[1]:
            best = (h, n)
    return (best[0], "most frequent saturated hex") if best else (None, None)

CSS_LINK_RE = re.compile(r'<link[^>]+rel=["\']?stylesheet["\']?[^>]*>', re.I)
HREF_RE = re.compile(r'href=["\']([^"\']+)["\']', re.I)
STYLE_RE = re.compile(r'<style[^>]*>(.*?)</style>', re.I | re.S)

def rebuild_site(rec):
    home = rec["site"]
    tried = [home]
    st, body = fetch(home, 30)
    rec["http_status"] = st
    if st != 200 or not body:
        rec.update({"hex_count":0,"hex_unique":0,"css_var_count":0,"primary":None,
                    "verdict":"不推荐",
                    "reason":"首页抓取失败（http_status=%s，%s），无可解析 CSS" % (st, body[:40] if st==0 else "")})
        return rec
    if re.search(r'(验证码|安全验证|captcha|滑动验证|人机验证)', body[:8000], re.I):
        rec.update({"verdict":"不推荐","reason":"首页返回验证码/安全验证页，无可解析 CSS","hex_count":0,"css_var_count":0,"primary":None})
        return rec
    inline = "\n".join(STYLE_RE.findall(body))
    links = []
    for tag in CSS_LINK_RE.findall(body):
        m = HREF_RE.search(tag)
        if m: links.append(m.group(1))
    css_text = inline
    files = []
    for l in links[:8]:
        u = urljoin(home, l); tried.append(u)
        s, b = fetch(u, 30)
        files.append({"url": u, "status": s, "bytes": len(b) if s == 200 else 0})
        if s == 200 and b: css_text += "\n" + b
    rec["tried_urls"] = tried
    rec["stylesheet_links"] = len(links)
    rec["inline_style_blocks"] = len(STYLE_RE.findall(body))
    rec["css_files"] = files
    if not css_text.strip():
        rec.update({"hex_count":0,"hex_unique":0,"css_var_count":0,"primary":None,
                    "verdict":"不推荐",
                    "reason":"首页 HTML 无内联 <style> 且无 stylesheet 链接（%d 个 link 标签均非 stylesheet），判定为 JS 渲染壳" % len(links)})
        return rec
    a = analyze(css_text)
    prim, psrc = pick_primary(css_text)
    rec.update({"hex_count":a["hex_count"],"hex_unique":a["hex_unique"],
                "css_var_count":a["css_var_count"],
                "has_type_scale":a["has_type_scale"],"has_radius":a["has_radius"],
                "has_shadow":a["has_shadow"],"primary":prim,"primary_source":psrc,
                "css_bytes":len(css_text)})
    if a["hex_unique"] >= 20 and prim:
        rec["verdict"]="推荐收录"
        rec["reason"]="官网生产 CSS 可抓取（%d 个 stylesheet + %d 个内联块，共 %d 字节）：唯一 hex %d 个（出现 %d 次），-- 变量 %d 个，主色 %s" % (
            len(links), rec["inline_style_blocks"], len(css_text), a["hex_unique"], a["hex_count"], a["css_var_count"], prim)
    elif 5 <= a["hex_unique"] < 20 or (a["hex_unique"] >= 20 and not prim):
        rec["verdict"]="可考虑"
        rec["reason"]="官网 CSS 可抓取但 token 稀疏：唯一 hex %d 个，-- 变量 %d 个，主色 %s" % (
            a["hex_unique"], a["css_var_count"], prim or "无法定位")
    else:
        rec["verdict"]="不推荐"
        rec["reason"]="官网 CSS 仅提取到 %d 个唯一 hex，-- 变量 %d 个，主色无法定位" % (a["hex_unique"], a["css_var_count"])
    return rec

# ---------- A group explicit token files ----------
A_SPEC = {
 "arco-design": ("arco-design/arco-design-vue", "main", [
    "packages/web-vue/components/style/theme/global.less",
    "packages/web-vue/components/style/color/colors.less",
    "packages/web-vue/components/style/theme/css-variables.less"],
    "字节 Arco Design 官方开源仓库（arco-design 组织）"),
 "semi-design": ("DouyinFE/semi-design", "main", [
    "packages/semi-theme-default/scss/_palette.scss",
    "packages/semi-theme-default/scss/global.scss",
    "packages/semi-theme-default/scss/variables.scss"],
    "抖音前端团队官方开源仓库"),
 "vant": ("youzan/vant", "main", [
    "packages/vant/src/style/css-variables.less",
    "packages/vant/src/style/var.less"],
    "有赞官方开源组件库"),
 "tdesign-mobile": ("Tencent/tdesign-common", "main", [
    "style/mobile/_variables.less",
    "style/mobile/theme/_index.less"],
    "腾讯 TDesign 官方共享 token 仓库（tdesign-mobile-vue 依赖它）"),
 "dingdesign": ("alibaba-fusion/next", "master", [
    "variables.scss", "components/core/style/_color.scss"],
    "阿里 Fusion Design 官方开源仓库；任务指示已部分采集，此处仅记录"),
 "nutui-react": ("jd-opensource/nutui-react", "main", [], "任务指示跳过（已收 NutUI）；仓库 tree API 返回 404"),
 "harmonyos": (None, None, [], "HarmonyOS 设计规范托管在 developer.huawei.com 文档站，无官方开源 token 仓库；GitHub openharmony/docs 树中无 token 文件"),
 "hyperos": (None, None, [], "MIUI/HyperOS 无官方开源设计 token 仓库（MiCode/XiaoMi、miui/miui tree API 均 404）"),
 "ant-design": ("ant-design/ant-design", "master", [
    "components/theme/themes/seed.ts",
    "components/theme/themes/default/colors.ts",
    "components/theme/themes/shared/genRadius.ts",
    "components/theme/themes/shared/genFontSizes.ts"],
    "蚂蚁官方开源仓库，桌面版（区别于已收 ant-design-mobile）"),
 "taro": ("NervJS/taro", "main", [
    "packages/taro-components/src/styles/base/theme/vars/light.scss",
    "packages/taro-components/src/styles/base/variable/color.scss"],
    "字节 Taro 官方仓库；其 base 样式直接复用 WeUI token"),
}

SEMI_BLUE5 = None

def rescan_a(slug, rec):
    spec = A_SPEC.get(slug)
    if not spec: return rec
    repo, br, files, note = spec
    rec["note"] = note
    if not repo:
        rec.update({"verdict":"不推荐","reason":note,"hex_count":0,"css_var_count":0,"primary":None})
        return rec
    tried = ["https://api.github.com/repos/%s/git/trees/%s?recursive=1" % (repo, br)]
    rec["official_repo"] = repo
    merged = ""
    per = []
    for f in files:
        u = "https://raw.githubusercontent.com/%s/%s/%s" % (repo, br, f)
        tried.append(u)
        s, b = fetch(u)
        per.append({"url": u, "status": s, "bytes": len(b) if s == 200 else 0})
        if s == 200 and b: merged += "\n" + b
    rec["tried_urls"] = tried
    rec["token_files"] = [p["url"] for p in per if p["bytes"]]
    rec["per_file"] = per
    ok = [p for p in per if p["bytes"]]
    if not ok:
        rec.update({"verdict":"不推荐","reason":"官方仓库 %s 的候选 token 文件均未返回 200（%s）" % (repo, ", ".join("%s→%s" % (p["url"].split("/")[-1], p["status"]) for p in per)),
                    "hex_count":0,"css_var_count":0,"primary":None})
        return rec
    rec["http_status"] = 200
    rec["token_file"] = ok[0]["url"].split(repo + "/" + br + "/")[-1]
    rec["token_url"] = ok[0]["url"]
    a = analyze(merged)
    prim, psrc = pick_primary(merged)
    if slug in PRIMARY_OVERRIDE:
        prim, psrc = PRIMARY_OVERRIDE[slug]
    if slug == "semi-design":
        m = re.search(r'--semi-blue-5\s*:\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)', merged)
        if m:
            prim = "#%02X%02X%02X" % tuple(int(x) for x in m.groups())
            psrc = "global.scss 中 --semi-color-primary 指向 --semi-blue-5，_palette.scss 给出 rgb(%s,%s,%s)" % m.groups()
    rec.update({"hex_count":a["hex_count"],"hex_unique":a["hex_unique"],
                "css_var_count":a["css_var_count"],
                "has_type_scale":a["has_type_scale"],"has_radius":a["has_radius"],
                "has_shadow":a["has_shadow"],"primary":prim,"primary_source":psrc,
                "token_bytes":len(merged)})
    dims = int(a["hex_unique"] > 0) + int(a["has_type_scale"]) + int(a["has_radius"])
    if a["hex_unique"] >= 10 and dims >= 2:
        rec["verdict"]="推荐收录"
        rec["reason"]="官方开源 token 文件可抓取（%d 个文件，%d 字节）：唯一 hex %d 个（出现 %d 次），-- 变量 %d 个，字阶 %s / 圆角 %s / 阴影 %s，主色 %s" % (
            len(ok), len(merged), a["hex_unique"], a["hex_count"], a["css_var_count"],
            a["has_type_scale"], a["has_radius"], a["has_shadow"], prim)
    elif a["hex_unique"] >= 1 or a["css_var_count"] >= 20:
        rec["verdict"]="可考虑"
        rec["reason"]="官方来源可用但 token 稀疏：唯一 hex %d，-- 变量 %d，字阶 %s，圆角 %s" % (
            a["hex_unique"], a["css_var_count"], a["has_type_scale"], a["has_radius"])
    else:
        rec["verdict"]="不推荐"
        rec["reason"]="官方仓库可访问但未提取到 hex 色值"
    return rec

def main():
    d = json.load(open(SCAN, encoding="utf-8"))
    for r in d["results"]:
        if r["group"] == "A":
            r = rescan_a(r["slug"], r)
        else:
            r = rebuild_site(r)
        print(r["group"], r["slug"], r["verdict"], r.get("hex_count"), r.get("primary"), flush=True)
    s = {"total": len(d["results"]), "推荐收录": 0, "可考虑": 0, "不推荐": 0}
    for r in d["results"]:
        s[r["verdict"]] += 1
    d["summary"] = s
    d["scanned_at"] = time.strftime("%Y-%m-%d")
    d["method"] = {
        "fetch": "Python urllib (bundle python) + curl.exe 8.22.0 备用；UA 为 Chrome 120；超时 30-40s",
        "hex_count": "正则 #[0-9a-fA-F]{3,8} 在抓到的原始字节上计数（出现次数），hex_unique 为去重后数量",
        "css_var_count": "正则 --name: 计数（出现次数）",
        "primary": "优先匹配含 primary/brand/theme/main 的 token 键后的 hex；否则取出现次数最多的高饱和 hex",
        "cache_dir": CACHE,
        "scripts": [os.path.join(OUT_DIR, "batch3_scan.py"), os.path.join(OUT_DIR, "batch3_a_fix.py"), os.path.join(OUT_DIR, "batch3_finalize.py")],
    }
    json.dump(d, open(SCAN, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("SUMMARY", s)

main()
