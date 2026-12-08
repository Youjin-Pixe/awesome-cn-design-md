# -*- coding: utf-8 -*-
"""Compute full Ant Design v5 light/dark map+alias tokens using the official algorithm port."""
import sys, json, io, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'derive.py'), encoding='utf-8').read().split('out = {}')[0]
exec(src)
import math
def get_font_sizes(base):
    fs = []
    for index in range(10):
        i = index - 1
        bs = base * math.e ** (i / 5)
        int_size = math.floor(bs) if index > 1 else math.ceil(bs)
        fs.append(math.floor(int_size / 2) * 2)
    fs[1] = base
    return fs


def hx(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def get_alpha_color(front, bg):
    """port of components/theme/util/getAlphaColor.ts"""
    if front.startswith('rgba') or front.startswith('rgb('):
        return front
    fR, fG, fB = hx(front)
    bR, bG, bB = hx(bg)
    a = 0.01
    while a <= 1.0001:
        r = round((fR - bR * (1 - a)) / a)
        g = round((fG - bG * (1 - a)) / a)
        b = round((fB - bB * (1 - a)) / a)
        if all(0 <= v <= 255 for v in (r, g, b)):
            aa = round(a * 100) / 100
            return 'rgba(%d,%d,%d,%s)' % (r, g, b, aa)
        a += 0.01
    return 'rgb(%d,%d,%d)' % (fR, fG, fB)

SEED = {'colorPrimary': '#1677ff', 'colorSuccess': '#52c41a', 'colorWarning': '#faad14',
        'colorError': '#ff4d4f', 'colorInfo': '#1677ff'}

def gen_color_map_token(seed, pal_fn, neutral_fn, bg_base, text_base):
    p = {k: pal_fn(v) for k, v in seed.items()}
    neutral = neutral_fn(bg_base, text_base)
    link = seed.get('colorLink') or seed['colorInfo']
    lk = pal_fn(link)
    out = dict(neutral)
    out.update({
        'colorPrimaryBg': p['colorPrimary'][1], 'colorPrimaryBgHover': p['colorPrimary'][2],
        'colorPrimaryBorder': p['colorPrimary'][3], 'colorPrimaryBorderHover': p['colorPrimary'][4],
        'colorPrimaryHover': p['colorPrimary'][5], 'colorPrimary': p['colorPrimary'][6],
        'colorPrimaryActive': p['colorPrimary'][7], 'colorPrimaryTextHover': p['colorPrimary'][8],
        'colorPrimaryText': p['colorPrimary'][9], 'colorPrimaryTextActive': p['colorPrimary'][10],
        'colorSuccessBg': p['colorSuccess'][1], 'colorSuccessBgHover': p['colorSuccess'][2],
        'colorSuccessBorder': p['colorSuccess'][3], 'colorSuccessBorderHover': p['colorSuccess'][4],
        'colorSuccessHover': p['colorSuccess'][4], 'colorSuccess': p['colorSuccess'][6],
        'colorSuccessActive': p['colorSuccess'][7], 'colorSuccessTextHover': p['colorSuccess'][8],
        'colorSuccessText': p['colorSuccess'][9], 'colorSuccessTextActive': p['colorSuccess'][10],
        'colorErrorBg': p['colorError'][1], 'colorErrorBgHover': p['colorError'][2],
        'colorErrorBgFilledHover': FastColor(p['colorError'][1]).mix(FastColor(p['colorError'][3]), 50).to_hex(),
        'colorErrorBgActive': p['colorError'][3], 'colorErrorBorder': p['colorError'][3],
        'colorErrorBorderHover': p['colorError'][4], 'colorErrorHover': p['colorError'][5],
        'colorError': p['colorError'][6], 'colorErrorActive': p['colorError'][7],
        'colorErrorTextHover': p['colorError'][8], 'colorErrorText': p['colorError'][9],
        'colorErrorTextActive': p['colorError'][10],
        'colorWarningBg': p['colorWarning'][1], 'colorWarningBgHover': p['colorWarning'][2],
        'colorWarningBorder': p['colorWarning'][3], 'colorWarningBorderHover': p['colorWarning'][4],
        'colorWarningHover': p['colorWarning'][4], 'colorWarning': p['colorWarning'][6],
        'colorWarningActive': p['colorWarning'][7], 'colorWarningTextHover': p['colorWarning'][8],
        'colorWarningText': p['colorWarning'][9], 'colorWarningTextActive': p['colorWarning'][10],
        'colorInfoBg': p['colorInfo'][1], 'colorInfoBgHover': p['colorInfo'][2],
        'colorInfoBorder': p['colorInfo'][3], 'colorInfoBorderHover': p['colorInfo'][4],
        'colorInfoHover': p['colorInfo'][4], 'colorInfo': p['colorInfo'][6],
        'colorInfoActive': p['colorInfo'][7], 'colorInfoTextHover': p['colorInfo'][8],
        'colorInfoText': p['colorInfo'][9], 'colorInfoTextActive': p['colorInfo'][10],
        'colorLinkHover': lk[4], 'colorLink': lk[6], 'colorLinkActive': lk[7],
        'colorBgMask': FastColor('#000').set_a(0.45).to_rgb_str(),
        'colorWhite': '#fff',
    })
    return out, p

def neutral_light(bg, text):
    cb = bg or '#fff'; ct = text or '#000'; cs = '#000'
    return {
        'colorBgBase': cb, 'colorTextBase': ct, 'colorShadow': cs,
        'colorText': alpha(ct, 0.88), 'colorTextSecondary': alpha(ct, 0.65),
        'colorTextTertiary': alpha(ct, 0.45), 'colorTextQuaternary': alpha(ct, 0.25),
        'colorFill': alpha(ct, 0.15), 'colorFillSecondary': alpha(ct, 0.06),
        'colorFillTertiary': alpha(ct, 0.04), 'colorFillQuaternary': alpha(ct, 0.02),
        'colorBgSolid': alpha(ct, 1), 'colorBgSolidHover': alpha(ct, 0.75),
        'colorBgSolidActive': alpha(ct, 0.95),
        'colorBgLayout': solid_light(cb, 4), 'colorBgContainer': solid_light(cb, 0),
        'colorBgElevated': solid_light(cb, 0), 'colorBgSpotlight': alpha(ct, 0.85),
        'colorBgBlur': 'transparent',
        'colorBorder': solid_light(cb, 15), 'colorBorderDisabled': solid_light(cb, 15),
        'colorBorderSecondary': solid_light(cb, 6),
    }

def neutral_dark(bg, text):
    cb = bg or '#000'; ct = text or '#fff'; cs = 'rgba(255, 255, 255, 0.2)'
    return {
        'colorBgBase': cb, 'colorTextBase': ct, 'colorShadow': cs,
        'colorText': alpha(ct, 0.85), 'colorTextSecondary': alpha(ct, 0.65),
        'colorTextTertiary': alpha(ct, 0.45), 'colorTextQuaternary': alpha(ct, 0.25),
        'colorFill': alpha(ct, 0.18), 'colorFillSecondary': alpha(ct, 0.12),
        'colorFillTertiary': alpha(ct, 0.08), 'colorFillQuaternary': alpha(ct, 0.04),
        'colorBgSolid': alpha(ct, 0.95), 'colorBgSolidHover': alpha(ct, 1),
        'colorBgSolidActive': alpha(ct, 0.9),
        'colorBgElevated': solid_dark(cb, 12), 'colorBgContainer': solid_dark(cb, 8),
        'colorBgLayout': solid_dark(cb, 0), 'colorBgSpotlight': solid_dark(cb, 26),
        'colorBgBlur': alpha(ct, 0.04),
        'colorBorder': solid_dark(cb, 26), 'colorBorderDisabled': solid_dark(cb, 26),
        'colorBorderSecondary': solid_dark(cb, 19),
    }

light_map, light_pal = gen_color_map_token(SEED, lambda c: palette_map(generate(c)), neutral_light, '#fff', '#000')
# dark: use preset dark palettes when available (blue/green/gold/red presets exist)
PRESET_DARK = {
    '#1677ff': ["#111a2c", "#112545", "#15325b", "#15417e", "#1554ad", "#1668dc", "#3c89e8", "#65a9f3", "#8dc5f8", "#b7dcfa"],
    '#52c41a': ["#162312", "#1d3712", "#274916", "#306317", "#3c8618", "#49aa19", "#6abe39", "#8fd460", "#b2e58b", "#d5f2bb"],
    '#faad14': ["#2b2111", "#443111", "#594214", "#7c5914", "#aa7714", "#d89614", "#e8b339", "#f3cc62", "#f8df8b", "#faedb5"],
    '#ff4d4f': None,
}
def dark_pal_fn(c):
    key = c.lower()
    if key in PRESET_DARK and PRESET_DARK[key]:
        return dark_palette_map(PRESET_DARK[key])
    return dark_palette_map(generate(c, theme='dark'))

dark_map, dark_pal = gen_color_map_token(SEED, dark_pal_fn, neutral_dark, '#000', '#fff')

# dark index.ts overrides
dark_map['colorPrimaryBg'] = dark_map['colorPrimaryBorder']
dark_map['colorPrimaryBgHover'] = dark_map['colorPrimaryBorderHover']

# alias derived
for name, m, bgc in (('light', light_map, light_map['colorBgContainer']), ('dark', dark_map, dark_map['colorBgContainer'])):
    m['colorFillContent'] = m['colorFillSecondary']
    m['colorFillContentHover'] = m['colorFill']
    m['colorFillAlter'] = m['colorFillQuaternary']
    m['colorBgContainerDisabled'] = m['colorFillTertiary']
    m['colorBorderBg'] = bgc
    m['colorSplit'] = get_alpha_color(m['colorBorderSecondary'], bgc)
    m['colorTextPlaceholder'] = m['colorTextQuaternary']
    m['colorTextDisabled'] = m['colorTextQuaternary']
    m['colorTextHeading'] = m['colorText']
    m['colorTextLabel'] = m['colorTextSecondary']
    m['colorTextDescription'] = m['colorTextTertiary']
    m['colorTextLightSolid'] = m['colorWhite']
    m['colorHighlight'] = m['colorError']
    m['colorBgTextHover'] = m['colorFillSecondary']
    m['colorBgTextActive'] = m['colorFill']
    m['colorIcon'] = m['colorTextTertiary']
    m['colorIconHover'] = m['colorText']
    m['colorErrorOutline'] = get_alpha_color(m['colorErrorBg'], bgc)
    m['colorWarningOutline'] = get_alpha_color(m['colorWarningBg'], bgc)
    m['colorErrorAffix'] = m['colorError']
    m['colorWarningAffix'] = m['colorWarning']
    m['controlItemBgHover'] = m['colorFillTertiary']
    m['controlItemBgActive'] = m['colorPrimaryBg']
    m['controlItemBgActiveHover'] = m['colorPrimaryBgHover']
    m['controlItemBgActiveDisabled'] = m['colorFill']
    m['controlTmpOutline'] = m['colorFillQuaternary']
    m['controlOutline'] = get_alpha_color(m['colorPrimaryBg'], bgc)

# shadows
def shadow_color(shadow_base, a):
    c = FastColor(shadow_base) if not shadow_base.startswith('rgba') else None
    return shadow_base

def build_shadows(color_shadow, base_alpha=1.0):
    def sc(a):
        if color_shadow.startswith('rgba'):
            # parse rgba
            inner = color_shadow[color_shadow.index('(')+1:color_shadow.index(')')].split(',')
            r, g, b = [float(x) for x in inner[:3]]
            al = float(inner[3])
            return 'rgba(%d,%d,%d,%s)' % (r, g, b, round(al * a, 4))
        return alpha(color_shadow, a)
    return {
        'boxShadow': '0 6px 16px 0 %s, 0 3px 6px -4px %s, 0 9px 28px 8px %s' % (sc(0.08), sc(0.12), sc(0.05)),
        'boxShadowSecondary': '0 6px 16px 0 %s, 0 3px 6px -4px %s, 0 9px 28px 8px %s' % (sc(0.08), sc(0.12), sc(0.05)),
        'boxShadowTertiary': '0 1px 2px 0 %s, 0 1px 6px -1px %s, 0 2px 4px 0 %s' % (sc(0.05), sc(0.03), sc(0.03)),
        'boxShadowCard': '0 1px 2px -2px %s, 0 3px 6px 0 %s, 0 5px 12px 4px %s' % (sc(0.16), sc(0.12), sc(0.09)),
    }

light_map.update(build_shadows('#000'))
dark_map.update(build_shadows('rgba(255, 255, 255, 0.2)'))

# sizes / heights / radius / motion / fonts
def sizes(unit=4, step=4):
    return {'sizeXXL': unit*(step+8), 'sizeXL': unit*(step+4), 'sizeLG': unit*(step+2),
            'sizeMD': unit*(step+1), 'sizeMS': unit*step, 'size': unit*step,
            'sizeSM': unit*(step-1), 'sizeXS': unit*(step-2), 'sizeXXS': unit*(step-3)}
def heights(ch=32):
    return {'controlHeight': ch, 'controlHeightSM': ch*0.75, 'controlHeightXS': ch*0.5, 'controlHeightLG': ch*1.25}
def radius(b=6):
    rLG = b; rSM = b; rXS = b; rO = b
    if 5 <= b < 6: rLG = b+1
    elif 6 <= b < 16: rLG = b+2
    elif b >= 16: rLG = 16
    if 5 <= b < 7: rSM = 4
    elif 7 <= b < 8: rSM = 5
    elif 8 <= b < 14: rSM = 6
    elif 14 <= b < 16: rSM = 7
    elif b >= 16: rSM = 8
    if 2 <= b < 6: rXS = 1
    elif b >= 6: rXS = 2
    if 4 < b < 8: rO = 4
    elif b >= 8: rO = 6
    return {'borderRadius': b, 'borderRadiusXS': rXS, 'borderRadiusSM': rSM, 'borderRadiusLG': rLG, 'borderRadiusOuter': rO}
def fonts(base=14):
    fs = get_font_sizes(base)
    lh = [(s+8)/s for s in fs]
    return {'fontSizeSM': fs[0], 'fontSize': fs[1], 'fontSizeLG': fs[2], 'fontSizeXL': fs[3],
            'fontSizeHeading1': fs[6], 'fontSizeHeading2': fs[5], 'fontSizeHeading3': fs[4],
            'fontSizeHeading4': fs[3], 'fontSizeHeading5': fs[2],
            'lineHeight': lh[1], 'lineHeightLG': lh[2], 'lineHeightSM': lh[0],
            'fontHeight': round_int(lh[1]*fs[1]), 'fontHeightLG': round_int(lh[2]*fs[2]),
            'fontHeightSM': round_int(lh[0]*fs[0]),
            'lineHeightHeading1': lh[6], 'lineHeightHeading2': lh[5], 'lineHeightHeading3': lh[4],
            'lineHeightHeading4': lh[3], 'lineHeightHeading5': lh[2]}

common = {}
common.update(sizes()); common.update(heights()); common.update(radius()); common.update(fonts())
common['motionDurationFast'] = '0.1s'
common['motionDurationMid'] = '0.2s'
common['motionDurationSlow'] = '0.3s'
common['lineWidth'] = 1; common['lineWidthBold'] = 2; common['lineWidthFocus'] = 3
common['controlOutlineWidth'] = 2
common['controlInteractiveSize'] = 16
common['controlPaddingHorizontal'] = 12; common['controlPaddingHorizontalSM'] = 8
common['fontWeightStrong'] = 600
common['opacityLoading'] = 0.65
common['paddingXXS']=4; common['paddingXS']=8; common['paddingSM']=12; common['padding']=16
common['paddingMD']=20; common['paddingLG']=24; common['paddingXL']=32
common['paddingContentHorizontalLG']=24; common['paddingContentVerticalLG']=16
common['paddingContentHorizontal']=16; common['paddingContentVertical']=12
common['paddingContentHorizontalSM']=16; common['paddingContentVerticalSM']=8
common['marginXXS']=4; common['marginXS']=8; common['marginSM']=12; common['margin']=16
common['marginMD']=20; common['marginLG']=24; common['marginXL']=32; common['marginXXL']=48
common['fontSizeIcon'] = common['fontSizeSM']
common['screenXS']=480; common['screenSM']=576; common['screenMD']=768
common['screenLG']=992; common['screenXL']=1200; common['screenXXL']=1600; common['screenXXXL']=1920

out = {'light': light_map, 'dark': dark_map, 'common': common,
       'lightPalette': {k: {str(i): v[i] for i in sorted(v)} for k, v in light_pal.items()},
       'darkPalette': {k: {str(i): v[i] for i in sorted(v)} for k, v in dark_pal.items()}}
print(json.dumps(out, indent=1, ensure_ascii=False))
