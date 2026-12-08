# -*- coding: utf-8 -*-
"""Batch-3 official design-token availability scan.
Writes _research/batch3-scan.json. All counts are measured from fetched bytes.
"""
import json, os, re, sys, time, ssl, urllib.request, urllib.error, gzip, io

OUT_DIR = r"D:\WorkBuddy\spaces\2026_11_20_18-55-34\awesome-cn-design-md\_research"
CACHE = os.path.join(OUT_DIR, "batch3-cache")
os.makedirs(CACHE, exist_ok=True)

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

HEX_RE = re.compile(r'#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b')
VAR_RE = re.compile(r'--[A-Za-z0-9_\-]+\s*:')
TYPE_RE = re.compile(r'font-size|font-size-|@font-size|--.*font.*size|text-\d|line-height|font-weight', re.I)
RADIUS_RE = re.compile(r'border-radius|--.*radius|radius-', re.I)
SHADOW_RE = re.compile(r'box-shadow|--.*shadow|shadow-', re.I)
PRIMARY_KEY_RE = re.compile(r'@?[\-_]*(primary|brand|theme)[\-_]*(color|main)?[\-_]*\s*[:=]\s*[^;{]*?(#[0-9a-fA-F]{3,8})', re.I)

def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "*/*",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Accept-Encoding": "gzip",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            raw = r.read(4_000_000)
            enc = r.headers.get("Content-Encoding", "")
            if enc == "gzip":
                try:
                    raw = gzip.decompress(raw)
                except Exception:
                    pass
            return r.status, raw.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return 0, "ERR:%s" % type(e).__name__

def fetch_cached(url, timeout=25):
    key = re.sub(r'[^0-9A-Za-z]+', '_', url)[:150]
    p = os.path.join(CACHE, key)
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            d = json.load(f)
        return d["status"], d["body"]
    st, body = fetch(url, timeout)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"url": url, "status": st, "body": body}, f)
    return st, body

def analyze_css(text):
    hexes = HEX_RE.findall(text)
    uniq = sorted(set(h.upper() for h in hexes))
    vars_ = VAR_RE.findall(text)
    return {
        "hex_count": len(hexes),
        "hex_unique": len(uniq),
        "css_var_count": len(vars_),
        "has_type_scale": bool(TYPE_RE.search(text)),
        "has_radius": bool(RADIUS_RE.search(text)),
        "has_shadow": bool(SHADOW_RE.search(text)),
        "hexes": uniq,
    }

def sat(hexs):
    """return list of (hex, r,g,b) with saturation"""
    out = []
    for h in hexs:
        h2 = h.lstrip('#')
        if len(h2) == 3:
            h2 = ''.join(c*2 for c in h2)
        if len(h2) == 8:
            h2 = h2[:6]
        try:
            r, g, b = int(h2[0:2], 16), int(h2[2:4], 16), int(h2[4:6], 16)
        except Exception:
            continue
        mx, mn = max(r, g, b), min(r, g, b)
        out.append((h, mx - mn, r, g, b))
    return out

def pick_primary(text, hexes):
    m = PRIMARY_KEY_RE.search(text or "")
    if m:
        return m.group(1).upper(), "token key match"
    cands = [c for c in sat(hexes) if c[1] >= 60 and not (c[0][1:7].upper() in ("FFFFFF", "000000"))]
    if not cands:
        return None, None
    freq = {}
    for h in HEX_RE.findall(text or ""):
        freq[h.upper()] = freq.get(h.upper(), 0) + 1
    cands.sort(key=lambda c: -freq.get(c[0].upper(), 0))
    return cands[0][0].upper(), "most frequent saturated hex"

def gh_tree(org, repo):
    for br in ("main", "master"):
        url = "https://api.github.com/repos/%s/%s/git/trees/%s?recursive=1" % (org, repo, br)
        st, body = fetch_cached(url)
        if st == 200 and body:
            try:
                return url, st, json.loads(body), br
            except Exception:
                pass
    return url, st, None, None

TOKEN_PAT = re.compile(
    r'(variables|theme|tokens?|design-?token|color|palette)'
    r'.*\.(less|scss|css|ts|js|json|styl)$', re.I)
TOKEN_HINT = re.compile(
    r'(style|styles|theme|themes|token|tokens|design|variables|common)', re.I)

def pick_token_files(tree, limit=6):
    paths = [t.get("path", "") for t in tree.get("tree", []) if t.get("type") == "blob"]
    scored = []
    for p in paths:
        low = p.lower()
        if low.endswith((".md", ".svg", ".png", ".jpg", ".lock", ".map")):
            continue
        if "node_modules" in low or "/dist/" in low or low.startswith("dist/") or "/lib/" in low or "/es/" in low:
            continue
        if not TOKEN_PAT.search(low):
            continue
        score = 0
        if re.search(r'(variables|token)', low):
            score += 5
        if re.search(r'(theme|color|palette)', low):
            score += 3
        if re.search(r'(style|styles)', low):
            score += 2
        score -= p.count("/") * 0.2
        if re.search(r'\.(less|scss|css)$', low):
            score += 1.5
        scored.append((score, p))
    scored.sort(reverse=True)
    return [p for _, p in scored[:limit]]

def scan_group_a(slug, name_zh, org, repo, extra_repos=(), note=None):
    tried = []
    official = "%s/%s" % (org, repo)
    tree_url, st, tree, br = gh_tree(org, repo)
    tried.append(tree_url)
    rec = {
        "slug": slug, "name_zh": name_zh, "group": "A",
        "official_repo": official, "http_status": st, "tried_urls": tried,
        "hex_count": 0, "css_var_count": 0,
        "has_type_scale": False, "has_radius": False, "has_shadow": False,
        "primary": None,
    }
    if note:
        rec["note"] = note
    if not tree:
        # try extra repos
        for (o2, r2) in extra_repos:
            u2, s2, t2, b2 = gh_tree(o2, r2)
            tried.append(u2)
            if t2:
                tree, br, st = t2, b2, s2
                official = "%s/%s" % (o2, r2)
                rec["official_repo"] = official
                rec["http_status"] = s2
                break
    if not tree:
        rec["verdict"] = "不推荐"
        rec["reason"] = "GitHub tree API 未返回可用仓库树（status=%s）" % st
        return rec
    files = pick_token_files(tree)
    best = None
    for p in files:
        raw = "https://raw.githubusercontent.com/%s/%s/%s/%s" % (org if official == "%s/%s" % (org, repo) else official.split("/")[0], official.split("/")[1], br, p)
        tried.append(raw)
        s, body = fetch_cached(raw)
        if s != 200 or not body:
            continue
        a = analyze_css(body)
        a["path"] = p
        a["url"] = raw
        a["status"] = s
        a["body_len"] = len(body)
        a["body"] = body
        score = a["hex_unique"] + a["css_var_count"] + (5 if a["has_type_scale"] else 0) + (5 if a["has_radius"] else 0)
        if best is None or score > best[0]:
            best = (score, a)
    if best is None:
        rec["verdict"] = "不推荐"
        rec["reason"] = "仓库存在但未定位到可抓取的 token 文件（候选 %d 个均非 200）" % len(files)
        return rec
    a = best[1]
    prim, prim_src = pick_primary(a["body"], a["hexes"])
    rec.update({
        "token_file": a["path"], "token_url": a["url"], "http_status": a["status"],
        "hex_count": a["hex_count"], "hex_unique": a["hex_unique"],
        "css_var_count": a["css_var_count"],
        "has_type_scale": a["has_type_scale"],
        "has_radius": a["has_radius"],
        "has_shadow": a["has_shadow"],
        "primary": prim,
        "primary_source": prim_src,
        "token_file_bytes": a["body_len"],
        "candidate_token_files": files,
    })
    dims = sum([bool(a["hex_unique"]), a["has_type_scale"], a["has_radius"]])
    if a["hex_unique"] >= 10 and dims >= 2:
        rec["verdict"] = "推荐收录"
        rec["reason"] = "官方开源仓库 token 文件可抓取，色值 %d 个（唯一 %d），字阶/圆角/阴影：%s/%s/%s" % (
            a["hex_count"], a["hex_unique"], a["has_type_scale"], a["has_radius"], a["has_shadow"])
    elif a["hex_unique"] >= 1:
        rec["verdict"] = "可考虑"
        rec["reason"] = "官方来源可用但 token 稀疏：唯一色值 %d，字阶 %s，圆角 %s" % (
            a["hex_unique"], a["has_type_scale"], a["has_radius"])
    else:
        rec["verdict"] = "不推荐"
        rec["reason"] = "定位到的 token 文件内未提取到 hex 色值"
    return rec

CSS_LINK_RE = re.compile(r'<link[^>]+rel=["\']?stylesheet["\']?[^>]*>', re.I)
HREF_RE = re.compile(r'href=["\']([^"\']+)["\']', re.I)
STYLE_RE = re.compile(r'<style[^>]*>(.*?)</style>', re.I | re.S)
SCRIPT_SHELL_HINT = re.compile(r'<div id="(app|root|__next|__nuxt)"', re.I)

def scan_site(slug, name_zh, group, home, extra_homes=()):
    tried = [home]
    st, body = fetch_cached(home, 30)
    if st != 200 and extra_homes:
        for h in extra_homes:
            tried.append(h)
            s2, b2 = fetch_cached(h, 30)
            if s2 == 200 and b2:
                st, body, home = s2, b2, h
                break
    rec = {"slug": slug, "name_zh": name_zh, "group": group,
           "site": home, "http_status": st, "tried_urls": tried,
           "hex_count": 0, "hex_unique": 0, "css_var_count": 0,
           "has_type_scale": False, "has_radius": False, "has_shadow": False,
           "primary": None}
    if st != 200 or not body:
        rec["verdict"] = "不推荐"
        rec["reason"] = "首页抓取失败（http_status=%s），无可解析 CSS" % st
        return rec
    if re.search(r'(验证码|安全验证|captcha|滑动验证|人机验证)', body[:8000], re.I):
        rec["verdict"] = "不推荐"
        rec["reason"] = "首页返回验证码/安全验证页，无可解析 CSS"
        return rec
    inline = "\n".join(STYLE_RE.findall(body))
    links = []
    for tag in CSS_LINK_RE.findall(body):
        m = HREF_RE.search(tag)
        if m:
            links.append(m.group(1))
    rec["stylesheet_links"] = len(links)
    rec["inline_style_blocks"] = len(STYLE_RE.findall(body))
    base = re.match(r'https?://[^/]+', home)
    b0 = base.group(0) if base else ""
    from urllib.parse import urljoin
    css_text = inline
    fetched_css = []
    for l in links[:8]:
        u = urljoin(home, l)
        tried.append(u)
        s, b = fetch_cached(u, 30)
        if s == 200 and b:
            css_text += "\n" + b
            fetched_css.append({"url": u, "status": s, "bytes": len(b)})
        else:
            fetched_css.append({"url": u, "status": s, "bytes": 0})
    rec["css_files"] = fetched_css
    if not css_text.strip():
        rec["verdict"] = "不推荐"
        rec["reason"] = "首页无内联 <style> 且无 stylesheet 链接（%s）" % (
            "JS 渲染壳" if SCRIPT_SHELL_HINT.search(body) else "无可解析 CSS")
        return rec
    a = analyze_css(css_text)
    prim, prim_src = pick_primary(css_text, a["hexes"])
    rec.update({
        "hex_count": a["hex_count"], "hex_unique": a["hex_unique"],
        "css_var_count": a["css_var_count"],
        "has_type_scale": a["has_type_scale"],
        "has_radius": a["has_radius"], "has_shadow": a["has_shadow"],
        "primary": prim, "primary_source": prim_src,
        "css_bytes": len(css_text),
    })
    if a["hex_unique"] >= 20 and prim:
        rec["verdict"] = "推荐收录"
        rec["reason"] = "官网生产 CSS 可抓取：唯一 hex %d 个（出现 %d 次），-- 变量 %d 个，主色可定位 %s" % (
            a["hex_unique"], a["hex_count"], a["css_var_count"], prim)
    elif 5 <= a["hex_unique"] < 20 or (a["hex_unique"] >= 20 and not prim):
        rec["verdict"] = "可考虑"
        rec["reason"] = "官网 CSS 可抓取但 token 稀疏：唯一 hex %d 个，-- 变量 %d 个，主色 %s" % (
            a["hex_unique"], a["css_var_count"], prim or "无法定位")
    else:
        rec["verdict"] = "不推荐"
        rec["reason"] = "官网 CSS 中仅提取到 %d 个唯一 hex，-- 变量 %d 个，主色无法定位" % (
            a["hex_unique"], a["css_var_count"])
    return rec

def main():
    results = []
    A = [
        ("arco-design", "字节 Arco Design", "arco-design", "arco-design-vue", [("arco-design", "arco-design-react")], None),
        ("semi-design", "字节 Semi Design", "DouyinFE", "semi-design", [], None),
        ("vant", "有赞 Vant", "youzan", "vant", [], None),
        ("tdesign-mobile", "腾讯 TDesign 移动端", "Tencent", "tdesign-mobile-vue", [("Tencent", "tdesign-miniprogram"), ("Tencent", "tdesign-common")], None),
        ("dingdesign", "阿里 Fusion Design / 钉钉 DingDesign", "alibaba", "fusion-design", [("alibaba-fusion", "next")], "已部分采集，按任务指示跳过"),
        ("nutui-react", "京东 NutUI React", "jd-opensource", "nutui-react", [("jd-opensource", "nutui")], "已收 NutUI，按任务指示跳过"),
        ("harmonyos", "华为 HarmonyOS 设计规范", "openharmony", "docs", [("openharmony", "arkui_ace_engine")], "官方设计规范在 developer.huawei.com，非 GitHub token 仓库"),
        ("hyperos", "小米 MIUI / HyperOS 设计规范", "MiCode", "XiaoMi", [("miui", "miui")], "无官方开源设计 token 仓库"),
        ("ant-design", "蚂蚁 Ant Design 桌面版", "ant-design", "ant-design", [], None),
        ("taro", "字节 Taro", "NervJS", "taro", [], None),
    ]
    for slug, name, org, repo, extra, note in A:
        results.append(scan_group_a(slug, name, org, repo, extra, note))
        print("A", slug, results[-1]["verdict"], results[-1]["hex_count"], flush=True)

    B = [
        ("tencent-video", "腾讯视频", "https://v.qq.com/", ()),
        ("iqiyi", "爱奇艺", "https://www.iqiyi.com/", ()),
        ("mgtv", "芒果TV", "https://www.mgtv.com/", ()),
        ("yanxuan", "网易严选", "https://www.yanxuan.com/", ()),
        ("freshippo", "盒马", "https://www.freshippo.com/", ()),
        ("eleme", "饿了么", "https://www.ele.me/", ()),
        ("ctrip", "携程", "https://www.ctrip.com/", ()),
        ("fliggy", "飞猪", "https://www.fliggy.com/", ()),
        ("didiglobal", "滴滴", "https://www.didiglobal.com/", ()),
        ("sf-express", "顺丰", "https://www.sf-express.com/", ()),
        ("cainiao", "菜鸟", "https://www.cainiao.com/", ()),
        ("goofish", "闲鱼", "https://www.goofish.com/", ()),
        ("ke", "贝壳找房", "https://www.ke.com/", ()),
        ("cmbchina", "招行", "https://www.cmbchina.com/", ()),
        ("pingan", "平安", "https://www.pingan.com/", ()),
        ("10jqka", "同花顺", "https://www.10jqka.com.cn/", ()),
        ("eastmoney", "东方财富", "https://www.eastmoney.com/", ()),
        ("xueqiu", "雪球", "https://xueqiu.com/", ()),
        ("douban", "豆瓣", "https://www.douban.com/", ()),
        ("weread", "微信读书", "https://weread.qq.com/", ()),
    ]
    for slug, name, url, extra in B:
        results.append(scan_site(slug, name, "B", url, extra))
        print("B", slug, results[-1]["verdict"], results[-1]["hex_count"], flush=True)

    C = [
        ("keep", "Keep", "https://www.gotokeep.com/", ()),
        ("yuepaoquan", "悦跑圈", "https://www.thejoyrun.com/", ()),
        ("dedao", "得到", "https://www.dedao.cn/", ()),
        ("ximalaya", "喜马拉雅", "https://www.ximalaya.com/", ()),
        ("fandeng", "樊登读书", "https://www.dushu.io/", ("https://www.fanshu.cn/",)),
        ("dxy", "丁香医生", "https://www.dxy.cn/", ("https://dxy.com/",)),
        ("pingan-haoyisheng", "平安好医生", "https://www.paht.com/", ("https://www.paht.com.cn/", "https://www.jk.cn/")),
        ("tuhu", "途虎养车", "https://www.tuhu.cn/", ()),
        ("huolala", "货拉拉", "https://www.huolala.cn/", ()),
        ("hellobike", "哈啰", "https://www.hellobike.com/", ()),
    ]
    for slug, name, url, extra in C:
        results.append(scan_site(slug, name, "C", url, extra))
        print("C", slug, results[-1]["verdict"], results[-1]["hex_count"], flush=True)

    summary = {"total": len(results), "推荐收录": 0, "可考虑": 0, "不推荐": 0}
    for r in results:
        summary[r["verdict"]] += 1
    out = {"scanned_at": time.strftime("%Y-%m-%d"), "results": results, "summary": summary}
    p = os.path.join(OUT_DIR, "batch3-scan.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("WROTE", p, summary)

main()
