# -*- coding: utf-8 -*-
"""从 _build/specs/*.json 生成 README.md 的 Collection 区块。

按场景分组，条目格式：
| **品牌名** — 一句话设计特征 | [`slug/`](designs/slug/) | 核实状态 | preview |

同时更新 README 顶部的 [Count] 徽章数字。

用法:
  python _build/fill_collection.py
  python _build/fill_collection.py --check   # 只校验，不写
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPECS = ROOT / "_build" / "specs"
README = ROOT / "README.md"

PRIMARY_RE = re.compile(
    r"primary|主色|brand|品牌|QQ蓝|强调红|京东红|正红|明黄|橙红|青蓝|功能蓝"
    r"|品牌蓝|蓝主色|主题色|Primary|Brand"
)
EXCLUDE_RE = re.compile(
    r"hover|active|disabled|tint|deep|浅|深|end|辅|渐变|background|容器|logo|标识",
    re.I,
)

# 主色条目命名不在正则覆盖范围内的品牌，手工登记（来源已核实）
KNOWN_PRIMARY = {
    "meituan": ("#FFD100", "https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css"),
    "pinduoduo": ("#E02E24", "https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css"),
    "taobao": ("#FF5000", "https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css"),
    "zhihu": ("#1772F6", "https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css"),
    "netease-music": ("#C20C0C", "https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css"),
}

BEGIN = "<!-- COLLECTION:BEGIN -->"
END = "<!-- COLLECTION:END -->"

# README 章节要求的分组顺序
CATEGORY_ORDER = [
    "社交与通讯",
    "内容与社区",
    "电商与本地生活",
    "工具与效率",
    "金融与支付",
    "地图与出行",
    "音乐与娱乐",
]

CATEGORY_BLURB = {
    "社交与通讯": "IM 与熟人社交。列表优先、单一强调色、高信息密度。",
    "内容与社区": "信息流与 UGC。内容是主角，界面是画框。",
    "电商与本地生活": "交易与履约。价格、促销、SKU 的视觉权重最高。",
    "工具与效率": "B 端协作与办公。蓝白留白、紧凑列表、状态明确。",
    "金融与支付": "金融与支付。克制可信，数字与安全提示优先。",
    "地图与出行": "地图与导航。图层优先，定位与路线是视觉重心。",
    "音乐与娱乐": "音视频消费。沉浸式全屏，播放控件是唯一强调。",
}


def verified_state(spec):
    """判定核实状态。

    规则：
      - 主色有官方来源 → 「主色已核实」
      - 主色只有第三方来源 → 「主色需人工复核」
      - verify 条目里半数以上是第三方来源 → 「多数需人工复核」
    """
    v = spec.get("verify", [])
    third = sum(1 for x in v if "第三方" in x and "已核实" not in x[:60])
    if v and third / len(v) > 0.5:
        return "多数需人工复核", "warn"

    OFFICIAL = (
        "github.com", "raw.githubusercontent.com", "alicdn.com", "126.net",
        "hdslb.com", "zhihu.com", "pddpic.com", "meituan.com", "meituan.net",
        "kuaishou.com", "wskwai.com", "sinaimg.cn", "amap.com", "feishu.cn",
        "larkenterprise.com", "dingtalk.com", "qq.design", "gtimg.cn",
        "douyin.com", "xiaohongshu.com", "tdesign.tencent.com", "yximgs.com",
        "ant-design", "nutui", "weui", "npmjs.org",
    )
    for g in spec.get("palette", {}).get("groups", []):
        for c in g.get("colors", []):
            nm = c.get("name", "")
            if not PRIMARY_RE.search(nm) or EXCLUDE_RE.search(nm):
                continue
            src = c.get("source", "") or ""
            if any(k in src for k in OFFICIAL):
                return "主色已核实", "ok"
            return "主色需人工复核", "warn"

    # 主色条目命名不在正则范围内时，用手工登记表
    known = KNOWN_PRIMARY.get(spec["slug"])
    if known and any(k in known[1] for k in OFFICIAL):
        return "主色已核实", "ok"

    # 退回到看 verify 是否有第三方标记
    if third:
        return "部分需人工复核", "partial"
    return "主色已核实", "ok"


def load_specs():
    specs = []
    for p in sorted(SPECS.glob("*.json")):
        if p.stem == "_TEMPLATE":
            continue
        specs.append(json.loads(p.read_text(encoding="utf-8")))
    return specs


def render(specs):
    by_cat = {}
    for s in specs:
        by_cat.setdefault(s["category"], []).append(s)

    L = [BEGIN, ""]
    for cat in CATEGORY_ORDER:
        items = by_cat.get(cat)
        if not items:
            continue
        L.append(f"### {cat}")
        L.append("")
        L.append(CATEGORY_BLURB.get(cat, ""))
        L.append("")
        L.append("| 品牌 | 设计特征 | 核实状态 | 预览 |")
        L.append("|---|---|---|---|")
        for s in sorted(items, key=lambda x: x["slug"]):
            state, _ = verified_state(s)
            L.append(
                f"| **{s['name_zh']}** | {s['tagline']} | {state} "
                f"| [浅色](designs/{s['slug']}/preview.html) · "
                f"[深色](designs/{s['slug']}/preview-dark.html) |"
            )
        L.append("")

    # 未归类的品牌（category 不在白名单）
    unknown = [
        s for s in specs if s["category"] not in CATEGORY_ORDER
    ]
    if unknown:
        print(
            "[warn] 以下品牌的 category 不在白名单："
            + ", ".join(f"{s['slug']}({s['category']})" for s in unknown),
            file=sys.stderr,
        )

    L.append(END)
    return "\n".join(L)


def update_badge(text, count):
    return re.sub(
        r"(badge/brands-)\d+(-)",
        rf"\g<1>{count}\g<2>",
        text,
        count=1,
    )


def main():
    check_only = "--check" in sys.argv
    specs = load_specs()
    if not specs:
        print("[fail] _build/specs/ 下没有品牌 spec", file=sys.stderr)
        return 1

    text = README.read_text(encoding="utf-8")
    if BEGIN not in text or END not in text:
        print("[fail] README.md 缺少 COLLECTION 标记", file=sys.stderr)
        return 1

    block = render(specs)
    new = re.sub(
        re.escape(BEGIN) + r".*?" + re.escape(END),
        lambda m: block,
        text,
        flags=re.S,
    )
    new = update_badge(new, len(specs))

    if check_only:
        if new == text:
            print(f"[ok] Collection 已是最新（{len(specs)} 个品牌）")
            return 0
        print(f"[stale] Collection 需要更新（应为 {len(specs)} 个品牌）")
        return 1

    README.write_text(new, encoding="utf-8")
    print(f"[ok] README Collection 已更新：{len(specs)} 个品牌")
    for s in sorted(specs, key=lambda x: (x["category"], x["slug"])):
        state, _ = verified_state(s)
        print(f"  {s['category']:<10} {s['slug']:<16} {state}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
