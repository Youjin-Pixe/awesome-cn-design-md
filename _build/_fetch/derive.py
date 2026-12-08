# -*- coding: utf-8 -*-
"""Port of @ant-design/colors generate() + @ant-design/fast-color for token derivation."""
import math, json

def hex2rgb(h):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c*2 for c in h)
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def rgb2hex(r, g, b):
    def f(v):
        v = int(round(v))
        v = max(0, min(255, v))
        s = format(v, 'x')
        return s if len(s) == 2 else '0' + s
    return '#' + f(r) + f(g) + f(b)

def round_int(v):
    return int(math.floor(v + 0.5)) if v >= 0 else -int(math.floor(-v + 0.5))

class FastColor:
    def __init__(self, inp):
        if isinstance(inp, str):
            self.r, self.g, self.b = hex2rgb(inp)
            self.a = 1
        elif isinstance(inp, dict):
            if 'r' in inp:
                self.r, self.g, self.b, self.a = inp['r'], inp['g'], inp['b'], inp.get('a', 1)
            elif 'h' in inp and 'l' in inp:
                self.from_hsl(inp)
            elif 'h' in inp:
                self.from_hsv(inp)
        else:
            raise ValueError(inp)
    def get_max(self): return max(self.r, self.g, self.b)
    def get_min(self): return min(self.r, self.g, self.b)
    def get_hue(self):
        d = self.get_max() - self.get_min()
        if d == 0: return 0
        if self.r == self.get_max():
            h = 60 * ((self.g - self.b) / d + (6 if self.g < self.b else 0))
        elif self.g == self.get_max():
            h = 60 * ((self.b - self.r) / d + 2)
        else:
            h = 60 * ((self.r - self.g) / d + 4)
        return round_int(h)
    def get_hsv_s(self):
        d = self.get_max() - self.get_min()
        return 0 if d == 0 else d / self.get_max()
    def get_lightness(self):
        return (self.get_max() + self.get_min()) / 510
    def from_hsl(self, o):
        h = (o['h'] % 360 + 360) % 360
        s = o['s']; l = o['l']
        self.a = o.get('a', 1)
        if s <= 0:
            v = round_int(l * 255)
            self.r = self.g = self.b = v
            return
        hp = h / 60
        chroma = (1 - abs(2 * l - 1)) * s
        sc = chroma * (1 - abs(hp % 2 - 1))
        r = g = b = 0
        if 0 <= hp < 1: r, g = chroma, sc
        elif 1 <= hp < 2: r, g = sc, chroma
        elif 2 <= hp < 3: g, b = chroma, sc
        elif 3 <= hp < 4: g, b = sc, chroma
        elif 4 <= hp < 5: r, b = sc, chroma
        else: r, b = chroma, sc
        lm = l - chroma / 2
        self.r = round_int((r + lm) * 255)
        self.g = round_int((g + lm) * 255)
        self.b = round_int((b + lm) * 255)
    def from_hsv(self, o):
        h = (o['h'] % 360 + 360) % 360
        s = o['s']; v = o['v']
        self.a = o.get('a', 1)
        vv = round_int(v * 255)
        self.r = self.g = self.b = vv
        if s <= 0: return
        hh = h / 60
        i = math.floor(hh)
        ff = hh - i
        p = round_int(v * (1.0 - s) * 255)
        q = round_int(v * (1.0 - s * ff) * 255)
        t = round_int(v * (1.0 - s * (1.0 - ff)) * 255)
        i = int(i)
        if i == 0: self.g, self.b = t, p
        elif i == 1: self.r, self.b = q, p
        elif i == 2: self.r, self.b = p, t
        elif i == 3: self.r, self.g = p, q
        elif i == 4: self.r, self.g = t, p
        else: self.g, self.b = p, q
    def darken(self, amount=10):
        l = self.get_lightness() - amount / 100
        if l < 0: l = 0
        return FastColor({'h': self.get_hue(), 's': self.get_hsv_s(), 'l': l, 'a': self.a})
    def lighten(self, amount=10):
        l = self.get_lightness() + amount / 100
        if l > 1: l = 1
        return FastColor({'h': self.get_hue(), 's': self.get_hsv_s(), 'l': l, 'a': self.a})
    def mix(self, other, amount=50):
        c = other if isinstance(other, FastColor) else FastColor(other)
        p = amount / 100
        calc = lambda k: (c.__dict__[k] - self.__dict__[k]) * p + self.__dict__[k]
        return FastColor({'r': round_int(calc('r')), 'g': round_int(calc('g')),
                          'b': round_int(calc('b')), 'a': round_int(calc('a') * 100) / 100})
    def to_hex(self):
        def f(v):
            s = format(int(round(v)), 'x')
            return s if len(s) == 2 else '0' + s
        h = '#' + f(self.r) + f(self.g) + f(self.b)
        if isinstance(self.a, float) and 0 <= self.a < 1:
            s = format(round_int(self.a * 255), 'x')
            h += s if len(s) == 2 else '0' + s
        return h
    def to_rgb_str(self):
        if self.a != 1:
            return 'rgba(%d,%d,%d,%s)' % (self.r, self.g, self.b, self.a)
        return 'rgb(%d,%d,%d)' % (self.r, self.g, self.b)
    def set_a(self, v):
        c = FastColor({'r': self.r, 'g': self.g, 'b': self.b, 'a': v})
        return c

hueStep = 2
saturationStep = 0.16
saturationStep2 = 0.05
brightnessStep1 = 0.05
brightnessStep2 = 0.15
lightColorCount = 5
darkColorCount = 4
darkColorMap = [(7,15),(6,25),(5,30),(5,45),(5,65),(5,85),(4,90),(3,95),(2,97),(1,98)]

def get_hue(hsv, i, light):
    h0 = round_int(hsv['h'])
    if 60 <= h0 <= 240:
        hue = h0 - hueStep * i if light else h0 + hueStep * i
    else:
        hue = h0 + hueStep * i if light else h0 - hueStep * i
    if hue < 0: hue += 360
    elif hue >= 360: hue -= 360
    return hue

def get_saturation(hsv, i, light):
    if hsv['h'] == 0 and hsv['s'] == 0:
        return hsv['s']
    if light:
        s = hsv['s'] - saturationStep * i
    elif i == darkColorCount:
        s = hsv['s'] + saturationStep
    else:
        s = hsv['s'] + saturationStep2 * i
    if s > 1: s = 1
    if light and i == lightColorCount and s > 0.1: s = 0.1
    if s < 0.06: s = 0.06
    return round_int(s * 100) / 100

def get_value(hsv, i, light):
    v = hsv['v'] + brightnessStep1 * i if light else hsv['v'] - brightnessStep2 * i
    v = max(0.0, min(1.0, v))
    return round_int(v * 100) / 100

def to_hsv(color):
    c = FastColor(color)
    return {'h': c.get_hue(), 's': c.get_hsv_s(), 'v': c.get_max() / 255}

def generate(color, theme=None, background='#141414'):
    hsv = to_hsv(color)
    patterns = []
    for i in range(lightColorCount, 0, -1):
        patterns.append(FastColor({'h': get_hue(hsv, i, True), 's': get_saturation(hsv, i, True), 'v': get_value(hsv, i, True)}))
    patterns.append(FastColor(color))
    for i in range(1, darkColorCount + 1):
        patterns.append(FastColor({'h': get_hue(hsv, i, False), 's': get_saturation(hsv, i, False), 'v': get_value(hsv, i, False)}))
    if theme == 'dark':
        return [FastColor(background).mix(patterns[idx], amt).to_hex() for idx, amt in darkColorMap]
    return [p.to_hex() for p in patterns]

def palette_map(colors):
    return {1: colors[0], 2: colors[1], 3: colors[2], 4: colors[3], 5: colors[4],
            6: colors[5], 7: colors[6], 8: colors[4], 9: colors[5], 10: colors[6]}

def dark_palette_map(colors):
    return {1: colors[0], 2: colors[1], 3: colors[2], 4: colors[3], 5: colors[6],
            6: colors[5], 7: colors[4], 8: colors[6], 9: colors[5], 10: colors[4]}

def alpha(base, a):
    return FastColor(base).set_a(a).to_rgb_str()

def solid_light(base, b):
    return FastColor(base).darken(b).to_hex()

def solid_dark(base, b):
    return FastColor(base).lighten(b).to_hex()

out = {}
seed = {'colorPrimary': '#1677ff', 'colorSuccess': '#52c41a', 'colorWarning': '#faad14',
        'colorError': '#ff4d4f', 'colorInfo': '#1677ff'}
for k, v in seed.items():
    out['light_' + k] = generate(v)
    out['lightmap_' + k] = palette_map(generate(v))

# dark: preset dark palettes for blue/error? use generate dark
out['darkmap_colorPrimary'] = dark_palette_map(generate('#1677ff', theme='dark'))
out['darkmap_colorError'] = dark_palette_map(generate('#ff4d4f', theme='dark'))
out['darkmap_colorSuccess'] = dark_palette_map(generate('#52c41a', theme='dark'))
out['darkmap_colorWarning'] = dark_palette_map(generate('#faad14', theme='dark'))

# neutral light
out['neutral_light'] = {
    'colorText': alpha('#000', 0.88), 'colorTextSecondary': alpha('#000', 0.65),
    'colorTextTertiary': alpha('#000', 0.45), 'colorTextQuaternary': alpha('#000', 0.25),
    'colorFill': alpha('#000', 0.15), 'colorFillSecondary': alpha('#000', 0.06),
    'colorFillTertiary': alpha('#000', 0.04), 'colorFillQuaternary': alpha('#000', 0.02),
    'colorBgSolid': alpha('#000', 1), 'colorBgSolidHover': alpha('#000', 0.75),
    'colorBgSolidActive': alpha('#000', 0.95),
    'colorBgLayout': solid_light('#fff', 4), 'colorBgContainer': solid_light('#fff', 0),
    'colorBgElevated': solid_light('#fff', 0), 'colorBgSpotlight': alpha('#000', 0.85),
    'colorBgBlur': 'transparent',
    'colorBorder': solid_light('#fff', 15), 'colorBorderDisabled': solid_light('#fff', 15),
    'colorBorderSecondary': solid_light('#fff', 6),
}
out['neutral_dark'] = {
    'colorText': alpha('#fff', 0.85), 'colorTextSecondary': alpha('#fff', 0.65),
    'colorTextTertiary': alpha('#fff', 0.45), 'colorTextQuaternary': alpha('#fff', 0.25),
    'colorFill': alpha('#fff', 0.18), 'colorFillSecondary': alpha('#fff', 0.12),
    'colorFillTertiary': alpha('#fff', 0.08), 'colorFillQuaternary': alpha('#fff', 0.04),
    'colorBgSolid': alpha('#fff', 0.95), 'colorBgSolidHover': alpha('#fff', 1),
    'colorBgSolidActive': alpha('#fff', 0.9),
    'colorBgElevated': solid_dark('#000', 12), 'colorBgContainer': solid_dark('#000', 8),
    'colorBgLayout': solid_dark('#000', 0), 'colorBgSpotlight': solid_dark('#000', 26),
    'colorBgBlur': alpha('#fff', 0.04),
    'colorBorder': solid_dark('#000', 26), 'colorBorderDisabled': solid_dark('#000', 26),
    'colorBorderSecondary': solid_dark('#000', 19),
}
# colorErrorBgFilledHover = mix(errorColors[1], errorColors[3], 50)
em = out['lightmap_colorError']
out['colorErrorBgFilledHover'] = FastColor(em[1]).mix(FastColor(em[3]), 50).to_hex()
out['colorBgMask'] = FastColor('#000').set_a(0.45).to_rgb_str()

# font sizes
def get_font_sizes(base):
    fs = []
    for index in range(10):
        i = index - 1
        bs = base * math.e ** (i / 5)
        int_size = math.floor(bs) if index > 1 else math.ceil(bs)
        fs.append(math.floor(int_size / 2) * 2)
    fs[1] = base
    return fs
fs = get_font_sizes(14)
lh = [(s + 8) / s for s in fs]
out['fontSizes'] = fs
out['lineHeights'] = [round(x, 4) for x in lh]
out['fontHeight'] = round_int(lh[1] * fs[1])
out['fontHeightLG'] = round_int(lh[2] * fs[2])
out['fontHeightSM'] = round_int(lh[0] * fs[0])
print(json.dumps(out, indent=1, ensure_ascii=False))
