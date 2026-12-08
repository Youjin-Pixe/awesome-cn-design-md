# -*- coding: utf-8 -*-
"""核实状态汇总：统计每个品牌的主色来源与 verify 条目构成。

输出到 _build/verify_report.json，供 README 与 Release 说明引用。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPECS = ROOT / "_build" / "specs"

# 官方来源域名白名单
OFFICIAL = (
    "github.com", "raw.githubusercontent.com", "alicdn.com", "126.net",
    "hdslb.com", "zhihu.com", "pddpic.com", "meituan.com", "meituan.net",
    "kuaishou.com", "wskwai.com", "sinaimg.cn", "amap.com", "feishu.cn",
    "larkenterprise.com", "dingtalk.com", "qq.design", "gtimg.cn",
    "douyin.com", "xiaohongshu.com", "tdesign.tencent.com", "yximgs.com",
    "ant-design", "nutui", "weui", "npmjs.org",
)

# 已知主色来源（脚本正则匹配不到的品牌，手工登记来源）
KNOWN = {
    "meituan": ("#FFD100", "https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css"),
    "pinduoduo": ("#E02E24", "https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css"),
    "taobao": ("#FF5000", "https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css"),
    "xiaohongshu": ("#FF2442", "https://www.xiaohongshu.com/explore"),
    "netease-music": ("#C20C0C", "https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css"),
    "zhihu": ("#1772F6", "https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css"),
}

PRIMARY_RE = re.compile(r"primary|主色|brand|品牌|QQ蓝|强调红|京东红|正红|明黄|橙红|青蓝|功能蓝")
EXCLUDE_RE = re.compile(r"hover|active|disabled|tint|deep|浅|深|end|辅|渐变|background|容器", re.I)


def find_primary(spec):
    slug = spec["slug"]
    if slug in KNOWN:
        return KNOWN[slug]
    for g in spec["palette"]["groups"]:
        for c in g["colors"]:
            nm = c["name"]
            if PRIMARY_RE.search(nm) and not EXCLUDE_RE.search(nm):
                return (c["hex"], c.get("source", "") or "")
    return ("?", "")


def is_official(url):
    return bool(url) and any(k in url for k in OFFICIAL)


rows = []
for f in sorted(SPECS.glob("*.json")):
    if f.stem == "_TEMPLATE":
        continue
    s = json.loads(f.read_text(encoding="utf-8"))
    hexv, src = find_primary(s)
    v = s.get("verify", [])
    rows.append({
        "slug": s["slug"],
        "name_zh": s["name_zh"],
        "category": s["category"],
        "primary": hexv,
        "primary_source": src,
        "primary_official": is_official(src),
        "verify_total": len(v),
        "verify_confirmed": sum(1 for x in v if "已核实" in x[:60] or "已确认" in x[:60]),
        "verify_third_party": sum(1 for x in v if "第三方" in x and "已核实" not in x[:60]),
        "sources": len(s.get("sources", [])),
    })

official = [r for r in rows if r["primary_official"]]
not_official = [r for r in rows if not r["primary_official"]]

report = {
    "brands": len(rows),
    "primary_official": len(official),
    "primary_not_official": [r["slug"] for r in not_official],
    "verify_total": sum(r["verify_total"] for r in rows),
    "verify_confirmed": sum(r["verify_confirmed"] for r in rows),
    "verify_third_party": sum(r["verify_third_party"] for r in rows),
    "sources_total": sum(r["sources"] for r in rows),
    "rows": rows,
}

out = ROOT / "_build" / "verify_report.json"
out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

print("品牌数: %d" % report["brands"])
print("主色官方来源: %d / %d" % (report["primary_official"], report["brands"]))
if not_official:
    print("主色非官方: %s" % ", ".join(r["slug"] for r in not_official))
print("verify 总条数: %d" % report["verify_total"])
print("  其中已核实标记: %d" % report["verify_confirmed"])
print("  仍标第三方: %d" % report["verify_third_party"])
print("sources 总数: %d" % report["sources_total"])
print()
print("%-16s %-9s %-9s %6s %6s %6s %5s" % (
    "slug", "primary", "src", "verify", "已核", "第三", "srcs"))
for r in rows:
    print("%-16s %-9s %-9s %6d %6d %6d %5d" % (
        r["slug"], r["primary"][:9],
        "OFFICIAL" if r["primary_official"] else "CHECK",
        r["verify_total"], r["verify_confirmed"],
        r["verify_third_party"], r["sources"]))
print("\n报告: %s" % out)
