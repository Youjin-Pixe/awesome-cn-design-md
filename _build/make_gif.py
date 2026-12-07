# -*- coding: utf-8 -*-
"""生成 docs/assets/before-after.gif —— README 顶部演示动图。

左侧「丢入 DESIGN.md 之前」：通用 AI 生成的页面（默认蓝紫渐变 + Inter + 大圆角 + 阴影）。
右侧「丢入 DESIGN.md 之后」：带品牌视觉特征的页面（微信绿 / 17px / 8px 圆角 / 无阴影）。
4 帧循环：静态对比 → 高亮差异点 → 扫光 → 回到静态。

用法:  python _build/make_gif.py
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "assets" / "before-after.gif"
OUT.parent.mkdir(parents=True, exist_ok=True)

W, H = 1200, 620
BG = (245, 245, 245)
INK = (26, 26, 26)
MUTED = (110, 110, 118)
LINE = (226, 226, 230)

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\msyhbd.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
    r"C:\Windows\Fonts\simsun.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/System/Library/Fonts/PingFang.ttc",
]


def font(size, bold=False):
    for path in FONT_CANDIDATES:
        if not pathlib.Path(path).exists():
            continue
        if bold and "bd" not in path.lower() and "bold" not in path.lower():
            continue
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    # 回退：找任意可用字体
    for path in FONT_CANDIDATES:
        if pathlib.Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


F_TITLE = font(34, bold=True)
F_SUB = font(17)
F_LABEL = font(19, bold=True)
F_H2 = font(16, bold=True)
F_BODY = font(15)
F_SMALL = font(13)
F_TINY = font(12)
F_MONO = font(12)

# 通用 AI 生成页面的配色（刻意做「典型 AI 味」）
GEN_BG = (248, 250, 252)
GEN_GRAD_A = (99, 102, 241)   # indigo-500
GEN_GRAD_B = (168, 85, 247)   # purple-500
GEN_TEXT = (17, 24, 39)
GEN_MUTED = (107, 114, 128)
GEN_CARD = (255, 255, 255)

# 微信规范配色（真实 WeUI token）
WX_BG = (237, 237, 237)        # --weui-BG-0
WX_CARD = (255, 255, 255)      # --weui-BG-2
WX_GREEN = (7, 193, 96)        # --weui-BRAND
WX_GREEN_ACT = (6, 174, 86)    # --weui-TEXTGREEN
WX_TEXT = (26, 26, 26)         # rgba(0,0,0,.9) on white
WX_DESC = (115, 115, 115)      # rgba(0,0,0,.55)
WX_TIPS = (178, 178, 178)      # rgba(0,0,0,.3)
WX_LINE = (229, 229, 229)      # rgba(0,0,0,.1)


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def gradient(w, h, c1, c2):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for x in range(w):
        t = x / max(w - 1, 1)
        for y in range(h):
            s = (x + y) / max(w + h - 2, 1)
            px[x, y] = (
                int(c1[0] + (c2[0] - c1[0]) * s),
                int(c1[1] + (c2[1] - c1[1]) * s),
                int(c1[2] + (c2[2] - c1[2]) * s),
            )
    return img


def draw_generic(d, x0, y0, w, h):
    """左侧：通用 AI 生成的页面。"""
    rrect(d, (x0, y0, x0 + w, y0 + h), 14, fill=GEN_BG, outline=LINE)

    # 渐变 hero（AI 味重灾区）
    hero = gradient(w - 48, 96, GEN_GRAD_A, GEN_GRAD_B)
    base = Image.new("RGB", (W, H), BG)
    base.paste(hero, (x0 + 24, y0 + 24))
    d2 = ImageDraw.Draw(base)
    d2.text((x0 + 44, y0 + 46), "Welcome back", font=F_H2, fill=(255, 255, 255))
    d2.text((x0 + 44, y0 + 74), "Sign in to continue", font=F_SMALL, fill=(235, 235, 255))

    # 卡片带阴影 + 大圆角
    cy = y0 + 128
    for i, title in enumerate(["Profile", "Security", "Billing"]):
        top = cy + i * 66
        # 阴影
        d2.rounded_rectangle(
            (x0 + 24 + 2, top + 4, x0 + w - 24 + 2, top + 54 + 4),
            radius=20, fill=(226, 230, 238),
        )
        rrect(d2, (x0 + 24, top, x0 + w - 24, top + 54), 20, fill=GEN_CARD)
        d2.text((x0 + 44, top + 11), title, font=F_BODY, fill=GEN_TEXT)
        d2.text((x0 + 44, top + 31), "Manage your account settings",
                font=F_TINY, fill=GEN_MUTED)
        # 渐变胶囊按钮
        rrect(d2, (x0 + w - 118, top + 14, x0 + w - 40, top + 40), 13,
              fill=(129, 140, 248))

    # 底部大圆角渐变按钮
    by = y0 + h - 60
    rrect(d2, (x0 + 24, by, x0 + w - 24, by + 42), 21, fill=(129, 140, 248))
    d2.text((x0 + w // 2 - 26, by + 12), "Continue", font=F_BODY, fill=(255, 255, 255))
    return base


def draw_wechat(d, x0, y0, w, h):
    """右侧：带微信视觉特征的页面。"""
    rrect(d, (x0, y0, x0 + w, y0 + h), 8, fill=WX_BG, outline=LINE)

    # 导航栏 56px，标题居中 17px
    rrect(d, (x0 + 1, y0 + 1, x0 + w - 1, y0 + 57), 8, fill=WX_CARD)
    d.rectangle((x0 + 1, y0 + 49, x0 + w - 1, y0 + 57), fill=WX_CARD)
    d.line((x0 + 1, y0 + 57, x0 + w - 1, y0 + 57), fill=WX_LINE, width=1)
    d.text((x0 + 16, y0 + 19), "‹", font=F_LABEL, fill=WX_DESC)
    tw = d.textlength("设置", font=F_LABEL)
    d.text((x0 + w // 2 - tw / 2, y0 + 19), "设置", font=F_LABEL, fill=WX_TEXT)
    d.text((x0 + w - 32, y0 + 19), "···", font=F_LABEL, fill=WX_DESC)

    # 分组卡片：8px 圆角 + 上下发丝线，无阴影
    cy = y0 + 73
    rrect(d, (x0 + 16, cy, x0 + w - 16, cy + 168), 8, fill=WX_CARD)
    rows = [
        ("账号与安全", "已保护"),
        ("消息通知", "已开启"),
        ("隐私", ""),
        ("通用", ""),
    ]
    for i, (label, val) in enumerate(rows):
        ry = cy + i * 42
        if i:
            d.line((x0 + 32, ry, x0 + w - 32, ry), fill=WX_LINE, width=1)
        d.text((x0 + 32, ry + 12), label, font=F_BODY, fill=WX_TEXT)
        if val:
            vw = d.textlength(val, font=F_SMALL)
            d.text((x0 + w - 56 - vw, ry + 14), val, font=F_SMALL, fill=WX_DESC)
        d.text((x0 + w - 42, ry + 12), "›", font=F_BODY, fill=WX_TIPS)

    # 分组标题 15px/500
    d.text((x0 + 32, cy + 180), "其他设置", font=F_SMALL, fill=WX_DESC)
    # 主按钮 48px / 8px 圆角 / 微信绿（放在标签栏之上）
    by = y0 + h - 126
    rrect(d, (x0 + 16, by, x0 + w - 16, by + 48), 8, fill=WX_GREEN)
    lbl = "退出登录"
    lw = d.textlength(lbl, font=F_BODY)
    d.text((x0 + w // 2 - lw / 2, by + 15), lbl, font=F_BODY, fill=(255, 255, 255))

    # 标签栏 60px，#F7F7F7，文字 10px
    ty = y0 + h
    d.rectangle((x0 + 1, ty - 60, x0 + w - 1, ty - 1), fill=(247, 247, 247))
    d.line((x0 + 1, ty - 60, x0 + w - 1, ty - 60), fill=WX_LINE, width=1)
    tabs = ["微信", "通讯录", "发现", "我"]
    for i, t in enumerate(tabs):
        cx = x0 + int(w * (i + 0.5) / len(tabs))
        col = WX_GREEN if i == 0 else WX_DESC
        d.rounded_rectangle((cx - 12, ty - 46, cx + 12, ty - 24), 4, fill=col)
        tw = d.textlength(t, font=F_TINY)
        d.text((cx - tw / 2, ty - 20), t, font=F_TINY, fill=col)
    return d


def frame(t):
    """t: 0..3 帧序号。"""
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # 标题区
    d.text((40, 30), "awesome-cn-design-md", font=F_TITLE, fill=INK)
    d.text((40, 76), "把 DESIGN.md 丢进项目，AI 生成的界面立刻带上品牌视觉特征",
           font=F_SUB, fill=MUTED)

    # 两栏标签
    lx, rx = 40, 620
    pw, ph = 540, 400
    py = 130

    d.text((lx, py - 28), "丢入 DESIGN.md 之前", font=F_LABEL, fill=MUTED)
    d.text((lx, py - 8), "通用 AI 生成：渐变 hero、20px 圆角、阴影、紫蓝按钮",
           font=F_TINY, fill=MUTED)
    d.text((rx, py - 28), "丢入 DESIGN.md 之后", font=F_LABEL, fill=WX_GREEN_ACT)
    d.text((rx, py - 8), "微信规范：#07C160、17px 正文、8px 圆角、无阴影、发丝线",
           font=F_TINY, fill=MUTED)

    img = draw_generic(d, lx, py, pw, ph)
    d = ImageDraw.Draw(img)
    draw_wechat(d, rx, py, pw, ph)
    d = ImageDraw.Draw(img)

    # 中间箭头
    ax = 592
    d.polygon([(ax, py + 190), (ax + 22, py + 200), (ax, py + 210)], fill=MUTED)

    # 底部标注
    d.text((lx, py + ph + 14), "font-family: Inter  ·  border-radius: 20px  ·  box-shadow: 有",
           font=F_MONO, fill=MUTED)
    d.text((rx, py + ph + 14),
           "font-family: system-ui / PingFang SC  ·  border-radius: 8px  ·  box-shadow: none",
           font=F_MONO, fill=MUTED)

    # 帧 1：高亮右侧的差异点
    if t == 1:
        hl = (255, 210, 60)
        # 主按钮
        d.rounded_rectangle((rx + 12, py + ph - 130, rx + pw - 12, py + ph - 74),
                            radius=11, outline=hl, width=3)
        # 卡片分组
        d.rounded_rectangle((rx + 12, py + 69, rx + pw - 12, py + 245),
                            radius=11, outline=hl, width=3)
        # 导航栏
        d.rounded_rectangle((rx + 6, py + 6, rx + pw - 6, py + 62),
                            radius=11, outline=hl, width=3)
        d.text((rx + pw - 152, py + ph - 148), "8px 圆角 · 无阴影",
               font=F_TINY, fill=(180, 130, 0))

    # 帧 2：扫光（用半透明白条覆盖右栏）
    if t == 2:
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        sweep_x = rx + 60 + int((pw - 120) * 0.5)
        od.rectangle((sweep_x, py, sweep_x + 70, py + ph), fill=(255, 255, 255, 60))
        img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
        d = ImageDraw.Draw(img)

    # 帧 3：给右栏加一圈品牌绿描边
    if t == 3:
        d.rounded_rectangle((rx - 4, py - 4, rx + pw + 4, py + ph + 4),
                            radius=12, outline=WX_GREEN, width=3)

    return img


def main():
    frames = [frame(i) for i in range(4)]
    # 每帧停 1.1s，最后一帧停久一点形成循环
    durations = [1100, 1100, 700, 1400]
    frames[0].save(
        OUT,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    print(f"[ok] {OUT}  {OUT.stat().st_size} bytes  {W}x{H}  {len(frames)} frames")


if __name__ == "__main__":
    main()
