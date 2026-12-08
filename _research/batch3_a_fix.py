# -*- coding: utf-8 -*-
"""Targeted A-group token re-scan with explicit official token files."""
import json, os, re, ssl, urllib.request, urllib.error, gzip, time

OUT_DIR = r"D:\WorkBuddy\spaces\2026_11_20_18-55-34\awesome-cn-design-md\_research"
CACHE = os.path.join(OUT_DIR, "batch3-cache")
os.makedirs(CACHE, exist_ok=True)
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

HEX_RE = re.compile(r'#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b')
VAR_RE = re.compile(r'--[A-Za-z0-9_\-]+\s*:')
TYPE_RE = re.compile(r'font-size|line-height|font-weight|fontSize|fontSize\b|@font-size|--td-font|typography', re.I)
RADIUS_RE = re.compile(r'border-radius|radius', re.I)
SHADOW_RE = re.compile(r'box-shadow|shadow', re.I)

def fetch(url, timeout=40):
    key = re.sub(r'[^0-9A-Za-z]+', '_', url)[:150]
    p = os.path.join(CACHE, key)
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8"))
        return d["status"], d["body"]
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

def analyze(text):
    hexes = HEX_RE.findall(text)
    uniq = sorted(set(h.upper() for h in hexes))
    return {"hex_count": len(hexes), "hex_unique": len(uniq),
            "css_var_count": len(VAR_RE.findall(text)),
            "has_type_scale": bool(TYPE_RE.search(text)),
            "has_radius": bool(RADIUS_RE.search(text)),
            "has_shadow": bool(SHADOW_RE.search(text)),
            "hexes": uniq, "bytes": len(text)}

PRIM_PATTERNS = [
    r'(?:--|@|\$)?[A-Za-z0-9_\-]*(?:primary|brand|theme)[A-Za-z0-9_\-]*\s*[:=]\s*["\']?(#[0-9a-fA-F]{3,8})',
    r'colorPrimary\s*[:=]\s*["\']?(#[0-9a-fA-F]{3,8})',
    r'blue-6\s*[:=]\s*["\']?(#[0-9a-fA-F]{3,8})',
]
def pick_primary(text):
    for pat in PRIM_PATTERNS:
        m = re.search(pat, text, re.I)
        if m:
            return m.group(1).upper(), "token key match"
    return None, None

A = {
 "arco-design": ("arco-design/arco-design-vue", "main", [
    "packages/web-vue/components/style/theme/global.less",
    "packages/web-vue/components/style/color/colors.less",
    "packages/web-vue/components/style/theme/css-variables.less",
 ]),
 "semi-design": ("DouyinFE/semi-design", "main", [
    "packages/semi-theme-default/scss/_palette.scss",
    "packages/semi-theme-default/scss/variables.scss",
 ]),
 "tdesign-mobile": ("Tencent/tdesign-common", "main", [
    "style/mobile/_variables.less",
 ]),
 "ant-design": ("ant-design/ant-design", "master", [
    "components/theme/themes/seed.ts",
    "components/theme/themes/default/colors.ts",
    "components/theme/themes/shared/genRadius.ts",
    "components/theme/themes/shared/genFontSizes.ts",
 ]),
 "taro": ("NervJS/taro", "main", [
    "packages/taro-components/src/styles/base/theme/vars/light.scss",
    "packages/taro-components/src/styles/base/variable/color.scss",
 ]),
 "nutui-react": ("jd-opensource/nutui-react", "main", [
    "src/styles/variables.scss",
    "src/styles/theme-default.scss",
 ]),
}

out = {}
for slug, (repo, br, files) in A.items():
    tried, merged, per = [], "", []
    for f in files:
        u = "https://raw.githubusercontent.com/%s/%s/%s" % (repo, br, f)
        tried.append(u)
        st, body = fetch(u)
        if st == 200 and body:
            merged += "\n" + body
            per.append({"url": u, "status": st, "bytes": len(body), "hex_unique": len(set(HEX_RE.findall(body)))})
        else:
            per.append({"url": u, "status": st, "bytes": 0})
    a = analyze(merged) if merged else analyze("")
    prim, psrc = pick_primary(merged)
    out[slug] = {"official_repo": repo, "branch": br, "token_files": [p["url"] for p in per if p["bytes"]],
                 "per_file": per, "tried_urls": tried,
                 "hex_count": a["hex_count"], "hex_unique": a["hex_unique"],
                 "css_var_count": a["css_var_count"],
                 "has_type_scale": a["has_type_scale"], "has_radius": a["has_radius"],
                 "has_shadow": a["has_shadow"], "primary": prim, "primary_source": psrc,
                 "hexes_sample": a["hexes"][:40]}
    print(slug, a["hex_count"], a["hex_unique"], a["css_var_count"], a["has_type_scale"], a["has_radius"], a["has_shadow"], prim, flush=True)

json.dump(out, open(os.path.join(OUT_DIR, "batch3-a-detail.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("WROTE detail")
