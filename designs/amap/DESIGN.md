# 高德地图 DESIGN.md

> 以官方蓝为方向感的地图优先工具界面

> 目录：`designs/amap/` · 分类：地图与出行

## 1. Visual Theme & Atmosphere

高德的界面逻辑是「地图优先」：地图画布占据全部可视区域，UI 控件以浮层形式压在地图之上，而不是把地图塞进一个卡片里。UI 主色 #0F89F5 是导航语义色——它代表链接、面板选中态、搜索框主题与当前定位，是「方向」本身的颜色；官方 Logo 资源中的品牌蓝为 #0085FE，与 UI 主色是两个不同的蓝。官方 JS API 文档把底图样式拆成 11 个命名主题（normal / dark / light / whitesmoke / fresh / grey / graffiti / macaron / blue / darkblue / wine），说明高德的色彩策略是「图层驱动」：底图是一套可替换的调色板，UI 层是另一套固定的蓝色导航语言。

形态语言围绕「浮层 + 图层」两个概念展开。搜索框、路线面板、底部抽屉、定位按钮、缩放控件全部是浮在地图上的独立白色容器，靠圆角与轻微投影与底图分离；底图本身则通过 featureType / elementType / stylers 三级 JSON 结构逐层着色（road geometry、building、water、green）。这种「UI 用容器、地图用样式」的双轨制，是高德区别于普通内容型 App 的核心形态特征。

层级机制是三层：高程靠投影（浮层高于底图）、同高程靠描边与分割线、图层内部靠样式透明度。官方自定义地图样式 JSON 的 stylers 支持 color、weight、opacity 等属性，因此地图图层之间的层级不靠阴影而靠明度与不透明度拉开；UI 浮层之间的层级则靠投影强度。品牌蓝在这套层级里只做一件事：标记「当前激活的导航状态」。

色彩上的关键约束来自对比度：UI 主色 #0F89F5 与白色对比度不足以承载正文，因此它不适合直接作为正文文字色——正文必须用深色（官方 CSS 的 #333333 / #565656），蓝色只用于链接、tab 选中态、搜索框主题、定位点与路线线条。这是高德作为工具型产品的典型取舍：强调色的面积必须小而准，因为地图本身已经是整屏最高饱和的信息源。

**关键词：** 地图优先 / 图层驱动 / 蓝色导航语义 / 浮层控件 / 样式 JSON / 对比度克制 / 工具型

**情绪：** 可靠 / 方向感 / 冷静 / 高信息量 / 实用

**信息密度：** 中等偏高：地图画布占 100% 视口，浮层控件一层（搜索框 + 底部抽屉 + 右侧定位/缩放按钮组），底部抽屉展开后一屏可见 4~6 条 POI 结果行，每行含名称、地址、距离三项信息。

**设计哲学：**

- 地图是画布不是内容：UI 永远浮在地图之上，不把地图装进卡片。
- 蓝色代表方向：#0F89F5 只用于链接、tab 选中态、搜索框主题、定位点与路线。
- 底图可替换，UI 语言固定：11 个官方样式主题可切换，蓝色导航语言不变。
- 强调色面积必须小：整屏最饱和的已经是地图，UI 只做点缀。
- 浮层用投影表达高程，同层用描边与分割线表达分组。
- 图层靠明度与不透明度分层，不靠阴影。

**Key Characteristics:**

- UI 主色 #0F89F5（官方生产 CSS 确认）承担导航语义：链接、tab 选中、搜索框主题、定位点。
- 官方 JS API 提供 11 个命名底图样式：normal、dark、light、whitesmoke、fresh、grey、graffiti、macaron、blue、darkblue、wine。
- 底图着色走 featureType / elementType / stylers 三级 JSON 结构。
- UI 主色 #0F89F5 对白对比度 3.55:1（本次实测计算），仅满足大字号标准，正文文字必须改用深色。
- 官方 Logo 品牌蓝 #0085FE 对白对比度 3.63:1，同样不适合做正文文字色。
- 搜索框为浮层顶部的白色圆角容器，内含起终点输入与交换按钮。
- 底部抽屉承载 POI 列表与路线方案，可上拉展开为半屏或全屏。
- 右侧悬浮定位按钮与缩放按钮组固定在地图右下或右侧中部。
- 官方 Logo 资源中的品牌蓝为 #0085FE，与 UI 主色 #0F89F5 为两个不同色。
- 第三方 logo 库的 #0277CE 在官方资源中未出现，已标注为待复核。

## 2. Color Palette & Roles

高德**未公开任何 UI 设计系统 token 站点**，但本次实际抓到了官方生产 CSS：官网首页 https://www.amap.com/ （HTTP 200，实抓 78066 bytes）的 HTML 内联 <style> 块完整给出了 PC 端地图工具界面的色值、圆角、阴影与字号。其中出现次数最多的强调色是 **#0F89F5**（27 次）：a 链接默认色、.boxpanel .panel_tab 选中态背景与描边、.themex .searchbox 主题底色、.loc_icon 定位点底色、.city-list dd li:hover 等。#0091FF 在同一份 CSS 中只出现 3 次，且全部是 hover 态（.amap-panctrl .fa:hover、#citybox .city-title.active/.hover），属于 hover 变体而非主色。另 #009CF9 用于图层切换的 active 态（#layerbox_item .item.active）。品牌 Logo 的官方蓝由官方 Logo 资源给出：https://a.amap.com/pc/static/img/amaplogo.png （HTTP 200，653×653 PNG）主色像素统计为 **#0085FE**（98427 px，占比最高），官方 favicon https://a.amap.com/pc/static/favicon.ico （HTTP 200）与 https://m.amap.com/img/screenLogo.png （HTTP 200，218×218）亦为 #0085FE / #0093FD 系。因此本表更正为：UI 主色 **#0F89F5**（官方生产 CSS），Logo 品牌蓝 **#0085FE**（官方 Logo 资源）。原第三方值 #0091FF（color5.com）实际是官方 CSS 的 hover 变体，已更正；brandfetch 的 #0085FE 与官方 Logo 资源一致，已升级为官方来源；logo.dev 的 #0277CE 在任何官方资源中均未出现，保留为待复核。

### 品牌与导航色

UI 主色 #0F89F5 与 Logo 品牌蓝 #0085FE 均已由官方一手来源确认。#0091FF 为官方 CSS 的 hover 变体，#0277CE 在官方资源中未出现（第三方，需人工复核）。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand-blue | `#0F89F5` | 高德 UI 主色：链接默认色、面板 tab 选中态、搜索框主题底色、定位点底色——官方生产 CSS 中出现 27 次的第一强调色 | [来源](https://www.amap.com/ （HTML 内联 <style>：a{color:#0f89f5}、.boxpanel .panel_header .panel_tab li.active{background:#0f89f5}、.themex .searchbox{background:#0f89f5}、.loc_icon{background-color:#0f89f5}）) |
| brand-blue-hover | `#0091FF` | 主色 hover 变体：官方 CSS 中仅用于 .amap-panctrl .fa:hover 与 #citybox .city-title.active/.hover | [来源](https://www.amap.com/ （HTML 内联 <style>：.amap-panctrl .fa:hover{color:#0091ff}、#citybox .city-title.active,#citybox .city-title:hover{color:#0091ff}）) |
| layer-active-blue | `#009CF9` | 图层面板 active 态蓝：官方 CSS #layerbox_item .item.active / .dropdown-item:hover | [来源](https://www.amap.com/ （HTML 内联 <style>：#layerbox_item .item.active{color:#009cf9}）) |
| brand-blue-alt | `#0085FE` | 高德 Logo 品牌蓝：官方 Logo 资源中占比最高的像素色，favicon 与移动端 screenLogo 同系 | [来源](https://a.amap.com/pc/static/img/amaplogo.png （653×653 PNG 像素统计 #0085FE 出现 98427 次，为占比最高色）) |
| brand-blue-deep | `#0277CE` | 第三方 logo 库取值：本次抓取的所有官方资源（官网 CSS、Logo PNG、favicon、screenLogo、AMapUI JS）均未出现该值，第三方来源，非官方，需人工复核 | [来源](https://www.logo.dev/search/brands/amap.com) |
| accent-green | `#C3F99D` | 官方 Logo 资源中的绿色块（Logo 图形中的绿色部分，98427+48105 px 级别），第三方曾记为 #B4ECAF | [来源](https://a.amap.com/pc/static/img/amaplogo.png （像素统计 #C3F99D 出现 48105 次）) |
| neutral-dark | `#565656` | 官方生产 CSS 的 body 默认文字色：body{color:#565656}，承担 PC 端正文与次要信息 | [来源](https://www.amap.com/ （HTML 内联 <style>：body{color:#565656}）) |
| route-line | `#0F89F5` | 定位点与路线相关元素底色：官方 CSS .loc_icon{background-color:#0f89f5}（含 2px #fff 描边与投影） | [来源](https://www.amap.com/ （HTML 内联 <style>：.loc_icon{background-color:#0f89f5}）) |

### 官方地图样式主题（样式 ID，色值由 ID 决定）

以下 11 个是官方 JS API 文档明文给出的 mapStyle 取值，本次实际抓到。官方以图片展示各样式效果，未给出任何 hex；深色/夜间场景对应 dark 与 darkblue。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| amap://styles/normal | `需人工复核` | 标准样式：默认底图，承载常规导航场景 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/dark | `需人工复核` | 幻影黑：深色底图，用于夜间与深色模式 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/darkblue | `需人工复核` | 极夜蓝：深蓝底图，夜间导航场景 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/blue | `需人工复核` | 靛青蓝：蓝色调底图，与品牌蓝呼应 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/whitesmoke | `需人工复核` | 远山黛：低饱和浅色底图，适合数据可视化叠加 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/fresh | `需人工复核` | 草色青：清新绿调底图 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/grey | `需人工复核` | 雅士灰：灰度底图，突出叠加图层 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/light | `需人工复核` | 月光银：浅色底图 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/graffiti | `需人工复核` | 涂鸦：风格化底图 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/macaron | `需人工复核` | 马卡龙：彩色底图 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| amap://styles/wine | `需人工复核` | 酱籽：酒红调底图 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |

### 浮层与表面（官方 PC 端 CSS 实测值）

以下值来自官网 https://www.amap.com/ 的内联生产 CSS，属官方一手数据，但对应的是 PC 网页版工具界面，不等同于移动 App。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| surface-overlay | `#FFFFFF` | 浮层容器：官方 CSS 中 .layerbox / #citybox / .searchbox / #exitFullscreen / .boxpanel 均为 background:#fff | [来源](https://www.amap.com/ （内联 <style>）) |
| surface-scrim | `rgba(0,0,0,0.15)` | 官方 CSS 中的浮层投影遮罩档位：.zdeps-1{box-shadow:0 2px 2px rgba(0,0,0,.15)}；官方未给全屏模态遮罩色 | [来源](https://www.amap.com/ （内联 <style>：.zdeps-1）) |
| text-primary | `#333333` | 浮层正文：官方 CSS .dropdown-item{color:#333}、#mobileenterance a{color:#333} | [来源](https://www.amap.com/ （内联 <style>）) |
| text-secondary | `#565656` | 次要文字：官方 CSS body{color:#565656}、#layerbox_item .roadnet .raod_item{color:#565656} | [来源](https://www.amap.com/ （内联 <style>）) |
| text-tertiary | `#7C8196` | 面板图标与次级标签：官方 CSS #layerbox_item .item .icon .iconfont{color:#7c8196}；另有 #5F6477 用于面板文字 | [来源](https://www.amap.com/ （内联 <style>）) |
| line | `#DBDEE2` | 分割线：官方 CSS #layerbox_item .item{border-left:1px #dbdee2 dashed}；#cbcccd 用于城市面板描边 | [来源](https://www.amap.com/ （内联 <style>）) |

### 状态色（推导值）

官方未公开任何状态色。以下为按地图场景语义推导的推荐值，需人工复核。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| traffic-smooth | `#00B578` | 路况畅通绿：实时路况图层中的畅通路段 | — |
| traffic-slow | `#FF9D00` | 路况缓行黄：实时路况图层中的缓行路段 | — |
| traffic-jam | `#F53F3F` | 路况拥堵红：实时路况图层中的拥堵路段 | — |
| nav-alert | `需人工复核` | 导航偏航 / 超速警示色：官方未公开，需人工复核 | — |

### 深色模式（Dark Mode）

高德官方未公开任何深色 UI token。官方仅提供深色底图样式 ID（amap://styles/dark 幻影黑、amap://styles/darkblue 极夜蓝），这些是地图图层主题而非 UI 表面色。以下深色 UI 值为推导值，非官方，需人工复核。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| surface-overlay | `#FFFFFF` | `#1F1F1F` | — |
| text-primary | `#1A1A1A` | `#EDEDED` | — |
| text-secondary | `#565656` | `#A6A6A6` | — |
| text-tertiary | `#7C8196` | `#737373` | — |
| line | `#DBDEE2` | `#333333` | — |
| brand-blue | `#0F89F5` | `#2AA3FF` | — |
| map-style-id | `amap://styles/normal` | `amap://styles/darkblue` | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Helvetica Neue", Arial, sans-serif;
```

数字专用字体族：

```css
font-family: "DIN Alternate", "Helvetica Neue", Arial, sans-serif;
```

高德官方未公开任何字体栈声明。本次实际抓取 https://www.amap.com/ （HTTP 200）：首页为 base64 内联图片加 JS 渲染，未暴露任何可解析的 font-family 声明；https://lbs.amap.com/api/javascript-api/reference/map/#MapOption 与两份 map-style 文档均只涉及地图样式，不含 UI 排版。因此本表 stack 为按中文移动端与工具型 App 惯例整理的推荐值，需人工复核。数字专用栈优先 DIN Alternate（常见于导航距离、耗时、速度读数），保证距离与时间数字在列表中纵向对齐不跳动。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| poi-name | 16px | 500 | 22px | POI 列表项名称、路线方案标题（推荐值，官方未公开） | — |
| poi-addr | 13px | 400 | 18px | POI 地址、距离、次要说明（推荐值） | — |
| body | 14px | 400 | 20px | 抽屉正文、搜索建议项（推荐值） | — |
| caption | 12px | 400 | 17px | 标注点气泡文字、版权信息、控件标签（推荐值） | — |
| label | 11px | 500 | 14px | 地图标注点标签、图例文字（推荐值） | — |
| search | 16px | 400 | 22px | 搜索框输入文字（推荐值，避免 iOS 输入框自动放大） | — |
| nav-distance | 20px | 600 | 26px | 导航面板剩余距离 / 预计耗时大数字（推荐值，使用 digits 字体栈） | — |
| h2 | 18px | 600 | 24px | 抽屉标题、路线方案页标题（推荐值） | — |
| h1 | 22px | 600 | 28px | 全屏结果页主标题（推荐值） | — |
| display | 28px | 600 | 34px | 导航主面板转向提示大号读数（推荐值） | — |

### 排版原则

- 数字优先：距离、耗时、速度、楼层一律走 digits 字体栈，保证列表纵向对齐。
- 搜索框输入字号不低于 16px，避免 iOS 聚焦时页面自动放大。
- POI 名称用 16px / 500 拉开与 13px 地址的差距，列表靠字重而非颜色区分主次。
- 地图标注气泡文字必须小（11~12px）且带描边或半透明底，避免压在地图上不可读。
- 正文禁止使用 UI 主色 #0F89F5（对白对比度不足），蓝色只用于链接、选中态与定位点。
- 导航主面板读数可以放大到 28px，但仅限数字，不用于中文短语。

## 4. Component Stylings

### 搜索框浮层 Search Bar Overlay

地图优先布局的顶部固定浮层：白色圆角容器压在地图上，含起终点输入与交换按钮。官方未公开任何尺寸，圆角与高度均为推荐值。

| 状态 | 表现 |
|---|---|
| default | 白底 #FFFFFF 容器，内含占位符文字 16px #999999；圆角与高度官方未公开，推荐 8px / 44px |
| focus | 官方未公开，需人工复核（推荐：描边色切换为品牌蓝 #0F89F5） |
| filled | 已输入态文字 16px #1A1A1A，占位符消失 |
| disabled | 官方未公开，需人工复核 |

```css
.search-bar{
  position:absolute;top:12px;left:12px;right:12px;
  height:44px;padding:0 12px;
  background:#FFFFFF;border-radius:8px;
  display:flex;align-items:center;gap:8px;
  box-shadow:0 2px 8px rgba(0,0,0,0.12);
}
.search-bar input{
  flex:1;border:0;outline:0;background:transparent;
  font-size:16px;color:#1A1A1A;
}
.search-bar input::placeholder{color:#999999}
```

**HTML 结构：**

```html
<form class="amap-searchbar" role="search" aria-label="地点搜索">
  <div class="amap-searchbar__box">
    <span class="amap-searchbar__icon" aria-hidden="true"></span>
    <label class="amap-searchbar__label" for="amap-kw">搜索地点、公交、地铁</label>
    <input id="amap-kw" class="amap-searchbar__input" type="search"
           placeholder="搜索地点、公交、地铁" autocomplete="off"
           aria-describedby="amap-kw-tip">
    <button type="button" class="amap-searchbar__clear" aria-label="清空输入内容">
      清除
    </button>
  </div>
  <div class="amap-searchbar__route" role="group" aria-label="起终点">
    <label class="amap-searchbar__label" for="amap-from">起点</label>
    <input id="amap-from" class="amap-searchbar__input" type="text" value="北京南站">
    <button type="button" class="amap-searchbar__swap" aria-label="交换起点与终点">
      交换
    </button>
    <label class="amap-searchbar__label" for="amap-to">终点</label>
    <input id="amap-to" class="amap-searchbar__input" type="text" value="国贸地铁站">
  </div>
  <p id="amap-kw-tip" class="amap-searchbar__tip" role="status" aria-live="polite">
    已为你定位到丰台区，可直接输入目的地
  </p>
</form>
```

**React：**

```jsx
const css = `
.amap-searchbar{
  position:absolute; top:var(--amap-edge); left:var(--amap-edge); right:var(--amap-edge);
  background:var(--amap-surface); border-radius:var(--amap-radius-3);
  box-shadow:var(--amap-elev-1);
}
.amap-searchbar__input{
  height:44px; font-size:16px; color:var(--amap-text-1);
  background:transparent; border:0; outline:0;
}
.amap-searchbar__input::placeholder{ color:var(--amap-text-3); }
.amap-searchbar__input:disabled{ color:var(--amap-text-3); }
.amap-searchbar__clear[disabled]{ opacity:.4; pointer-events:none; }
`;

export function AmapSearchBar({
  value = '', placeholder = '搜索地点、公交、地铁',
  loading = false, disabled = false, onChange, onSubmit, ...rest
}) {
  return (
    <>
      <style>{css}</style>
      <form className="amap-searchbar" role="search" aria-label="地点搜索"
            onSubmit={(e) => { e.preventDefault(); if (!disabled && !loading) onSubmit?.(value); }}>
        <label className="amap-searchbar__label" htmlFor="amap-kw">搜索地点</label>
        <input id="amap-kw" className="amap-searchbar__input" type="search"
               value={value} placeholder={placeholder}
               disabled={disabled || loading}
               aria-busy={loading || undefined}
               aria-disabled={disabled || undefined}
               onChange={(e) => onChange?.(e.target.value)} {...rest} />
        <button type="submit" className="amap-searchbar__clear"
                disabled={disabled || loading || !value} aria-label="提交搜索">
          {loading ? '搜索中' : '搜索'}
        </button>
      </form>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  modelValue: { type: String, default: '' },
  placeholder: { type: String, default: '搜索地点、公交、地铁' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['update:modelValue', 'submit'])
function onInput (e) { emit('update:modelValue', e.target.value) }
function onSubmit () {
  if (props.disabled || props.loading) return
  emit('submit', props.modelValue)
}
</script>

<template>
  <form class="amap-searchbar" role="search" aria-label="地点搜索" @submit.prevent="onSubmit">
    <label class="amap-searchbar__label" for="amap-kw">搜索地点</label>
    <input id="amap-kw" class="amap-searchbar__input" type="search"
           :value="modelValue" :placeholder="placeholder"
           :disabled="disabled || loading"
           :aria-busy="loading || undefined"
           :aria-disabled="disabled || undefined"
           @input="onInput">
    <button type="submit" class="amap-searchbar__clear"
            :disabled="disabled || loading || !modelValue" aria-label="提交搜索">
      {{ loading ? '搜索中' : '搜索' }}
    </button>
  </form>
</template>

<style scoped>
.amap-searchbar{
  position:absolute; top:var(--amap-edge); left:var(--amap-edge); right:var(--amap-edge);
  background:var(--amap-surface); border-radius:var(--amap-radius-3);
  box-shadow:var(--amap-elev-1);
}
.amap-searchbar__input{
  height:44px; font-size:16px; color:var(--amap-text-1);
  background:transparent; border:0; outline:0;
}
.amap-searchbar__input::placeholder{ color:var(--amap-text-3); }
.amap-searchbar__input:disabled{ color:var(--amap-text-3); }
</style>
```

- 输入字号必须 ≥16px，否则 iOS Safari 聚焦时会自动缩放页面。
- 浮层靠投影与底图分离，不靠描边——描边会与地图路网线条混淆。
- 起终点双输入时，两个输入框之间用 1px #E5E5E5 分割线隔开，交换按钮居右。

### 底部抽屉 Bottom Sheet

POI 列表与路线方案的承载容器，可上拉展开为半屏或全屏。是高德最核心的容器组件。

| 状态 | 表现 |
|---|---|
| collapsed（收起） | 仅露出拖拽把手与当前选中 POI 摘要，高度约 80px（推荐值，官方未公开） |
| half（半屏） | 高度约 45% 视口，展示 4~6 条 POI 结果行 |
| expanded（全屏） | 高度约 90% 视口，展示完整列表与筛选栏，顶部保留拖拽把手 |
| dragging（拖拽中） | 官方未公开，需人工复核（推荐：投影加强，容器不透明度 0.95） |

```css
.sheet{
  position:absolute;left:0;right:0;bottom:0;
  background:#FFFFFF;
  border-radius:12px 12px 0 0;
  box-shadow:0 -2px 12px rgba(0,0,0,0.12);
  transition:height .24s ease-out;
}
.sheet .handle{
  width:36px;height:4px;border-radius:2px;
  background:#E5E5E5;margin:8px auto;
}
.sheet .poi{padding:12px 16px;border-bottom:1px solid #E5E5E5}
.sheet .poi .nm{font-size:16px;font-weight:500;color:#1A1A1A;line-height:22px}
.sheet .poi .ad{font-size:13px;color:#666666;line-height:18px;margin-top:2px}
```

**HTML 结构：**

```html
<section class="amap-sheet" role="dialog" aria-modal="false"
         aria-label="附近地点结果" aria-expanded="true">
  <button type="button" class="amap-sheet__handle" aria-label="展开或收起结果列表">
    <span class="amap-sheet__bar" aria-hidden="true"></span>
  </button>
  <header class="amap-sheet__hd">
    <h2 class="amap-sheet__title">北京南站附近</h2>
    <p class="amap-sheet__meta">共 128 个地点 · 按距离排序</p>
  </header>
  <ul class="amap-sheet__list" role="listbox" aria-label="地点列表">
    <li class="amap-poi" role="option" aria-selected="true" tabindex="0">
      <span class="amap-poi__nm">北京南站</span>
      <span class="amap-poi__ad">丰台区永外大街车站街 12 号</span>
      <span class="amap-poi__dist">3.2 km</span>
    </li>
    <li class="amap-poi" role="option" aria-selected="false" tabindex="0">
      <span class="amap-poi__nm">国贸地铁站</span>
      <span class="amap-poi__ad">1 号线 / 10 号线换乘</span>
      <span class="amap-poi__dist">850 m</span>
    </li>
    <li class="amap-poi" role="option" aria-selected="false" tabindex="0">
      <span class="amap-poi__nm">三里屯太古里</span>
      <span class="amap-poi__ad">朝阳区三里屯路 19 号</span>
      <span class="amap-poi__dist">1.6 km</span>
    </li>
  </ul>
  <footer class="amap-sheet__ft">
    <button type="button" class="amap-btn amap-btn_primary">开始导航</button>
    <button type="button" class="amap-btn amap-btn_ghost">查看路线</button>
  </footer>
</section>
```

- 只有上边两角带圆角（12px），下边贴屏幕底边。
- 拖拽把手 36×4px 居中，颜色用最浅的分割线色。
- POI 行之间用 1px 分割线而不是卡片间距，因为列表密度高。

### 导航主按钮 Primary Nav Button

品牌蓝的主用武之地：路线规划页的「开始导航」、底部导航栏的选中项。

| 状态 | 表现 |
|---|---|
| default | 背景 #0F89F5，文字 #FFFFFF 16px / 600，高度 48px，圆角 24px（全圆角，推荐值） |
| hover | 官方未公开，需人工复核（推荐：背景提亮至 #2AA3FF） |
| active / pressed | 官方未公开，需人工复核（推荐：背景压暗至 #0077D9） |
| disabled | 官方未公开，需人工复核（推荐：背景 #F2F3F5，文字 #999999） |

```css
.nav-btn{
  height:48px;padding:0 24px;border:0;border-radius:24px;
  background:#0F89F5;color:#FFFFFF;
  font-size:16px;font-weight:600;line-height:1;
  display:inline-flex;align-items:center;justify-content:center;
}
.nav-btn[disabled]{background:#F2F3F5;color:#999999}
```

**HTML 结构：**

```html
<div class="amap-btn-area" role="group" aria-label="路线操作">
  <button type="button" class="amap-btn amap-btn_primary" aria-label="开始导航">
    开始导航
  </button>
  <button type="button" class="amap-btn amap-btn_default" aria-label="查看路线详情">
    查看路线
  </button>
  <button type="button" class="amap-btn amap-btn_default" aria-label="添加到收藏">
    添加到收藏
  </button>
  <button type="button" class="amap-btn amap-btn_primary amap-btn_disabled"
          disabled aria-disabled="true">
    路线不可用
  </button>
  <button type="button" class="amap-btn amap-btn_primary amap-btn_loading"
          aria-busy="true" aria-live="polite">
    <span class="amap-btn__spinner" aria-hidden="true"></span>
    <span class="amap-btn__label">正在规划路线</span>
  </button>
</div>
```

**React：**

```jsx
const css = `
.amap-btn{
  height:48px; padding:0 24px; border:0; border-radius:24px;
  font-size:16px; font-weight:600; line-height:1;
  display:inline-flex; align-items:center; justify-content:center; gap:8px;
  color:var(--amap-on-primary); background:var(--amap-fill);
}
.amap-btn_primary{ background:var(--amap-brand); color:var(--amap-on-primary); }
.amap-btn_default{ background:var(--amap-surface); color:var(--amap-text-1); }
.amap-btn_disabled{ background:var(--amap-fill); color:var(--amap-text-3); }
.amap-btn_loading{ pointer-events:none; }
`;

export function AmapButton({
  variant = 'primary', loading = false, disabled = false,
  children = '开始导航', onClick, ...rest
}) {
  const cls = [
    'amap-btn', `amap-btn_${variant}`,
    loading && 'amap-btn_loading',
    disabled && 'amap-btn_disabled',
  ].filter(Boolean).join(' ');

  return (
    <>
      <style>{css}</style>
      <button type="button" className={cls}
              disabled={disabled || loading}
              aria-busy={loading || undefined}
              aria-disabled={disabled || undefined}
              onClick={disabled || loading ? undefined : onClick} {...rest}>
        {loading && <span className="amap-btn__spinner" aria-hidden="true" />}
        <span className="amap-btn__label">{children}</span>
      </button>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  variant: { type: String, default: 'primary' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['click'])
function onClick (e) {
  if (props.disabled || props.loading) return
  emit('click', e)
}
</script>

<template>
  <button type="button" class="amap-btn"
          :class="[`amap-btn_${variant}`, loading && 'amap-btn_loading', disabled && 'amap-btn_disabled']"
          :disabled="disabled || loading"
          :aria-busy="loading || undefined"
          :aria-disabled="disabled || undefined"
          @click="onClick">
    <span v-if="loading" class="amap-btn__spinner" aria-hidden="true"></span>
    <span class="amap-btn__label"><slot>开始导航</slot></span>
  </button>
</template>

<style scoped>
.amap-btn{
  height:48px; padding:0 24px; border:0; border-radius:24px;
  font-size:16px; font-weight:600; line-height:1;
  display:inline-flex; align-items:center; justify-content:center; gap:8px;
  color:var(--amap-on-primary); background:var(--amap-fill);
}
.amap-btn_primary{ background:var(--amap-brand); color:var(--amap-on-primary); }
.amap-btn_default{ background:var(--amap-surface); color:var(--amap-text-1); }
.amap-btn_disabled{ background:var(--amap-fill); color:var(--amap-text-3); }
.amap-btn_loading{ pointer-events:none; }
</style>
```

- UI 主色 #0F89F5 对白对比度 3.55:1（本次实测计算），16px / 600 加粗刚好达标；因此按钮文字必须 ≥16px 或 14px 加粗。
- 导航按钮建议全圆角（24px），与地图上圆形定位点形成形状呼应。
- 整屏最多一个品牌蓝实心按钮，避免蓝色失去方向语义。

### 地图控件组 Map Controls

定位按钮与缩放按钮组，固定在地图右侧中部或右下角，是浮层里最小的一类容器。

| 状态 | 表现 |
|---|---|
| default | 白底 #FFFFFF 圆形或方形容器 40×40px（推荐值），图标 #666666，投影与搜索框同档 |
| locating（定位中） | 官方未公开，需人工复核（推荐：图标切换为品牌蓝 #0F89F5 并加旋转动画） |
| located（已定位） | 官方未公开，需人工复核（推荐：图标保持品牌蓝 #0F89F5） |
| disabled | 官方未公开，需人工复核 |

```css
.map-ctrl{
  position:absolute;right:12px;bottom:120px;
  display:flex;flex-direction:column;gap:8px;
}
.map-ctrl .btn{
  width:40px;height:40px;border-radius:20px;border:0;
  background:#FFFFFF;color:#666666;
  box-shadow:0 2px 8px rgba(0,0,0,0.12);
  display:flex;align-items:center;justify-content:center;
}
.map-ctrl .btn.is-active{color:#0F89F5}
```

**HTML 结构：**

```html
<div class="amap-ctrl" role="group" aria-label="地图控制">
  <button type="button" class="amap-ctrl__btn" aria-label="回到我的位置"
          aria-pressed="false">
    <span class="amap-ctrl__ico amap-ctrl__ico_loc" aria-hidden="true"></span>
  </button>
  <div class="amap-ctrl__zoom" role="group" aria-label="缩放">
    <button type="button" class="amap-ctrl__btn" aria-label="放大地图">放大</button>
    <button type="button" class="amap-ctrl__btn" aria-label="缩小地图">缩小</button>
  </div>
  <button type="button" class="amap-ctrl__btn" aria-label="切换图层"
          aria-haspopup="true" aria-expanded="false">
    图层
  </button>
  <button type="button" class="amap-ctrl__btn amap-ctrl__btn_disabled"
          disabled aria-disabled="true" aria-label="已到达最高缩放级别">
    已到极限
  </button>
</div>
```

- 控件之间用 8px 间距，控件组整体距屏幕右边缘 12px。
- 缩放按钮组内部用 1px #E5E5E5 分割线分隔加号减号，而不是分成两个独立按钮。
- 控件必须始终压在地图之上，不得被底部抽屉遮挡——抽屉展开时控件组需上移。

### POI 结果行 POI Result Row

抽屉内的高密度列表项：名称 + 地址 + 距离三段信息。

| 状态 | 表现 |
|---|---|
| default | 名称 16px / 500 #1A1A1A，地址 13px #666666，距离 13px #666666 右对齐；行内边距 12px 16px |
| hover | 官方未公开，需人工复核（推荐：背景 #F2F3F5） |
| selected | 官方未公开，需人工复核（推荐：背景 #E6F4FF 品牌蓝浅底，名称保持 #1A1A1A） |
| disabled | 官方未公开，需人工复核 |

```css
.poi-row{
  display:flex;align-items:center;gap:12px;
  padding:12px 16px;border-bottom:1px solid #E5E5E5;
}
.poi-row .nm{font-size:16px;font-weight:500;color:#1A1A1A;line-height:22px}
.poi-row .ad{font-size:13px;color:#666666;line-height:18px}
.poi-row .dist{font-size:13px;color:#666666;flex:none;margin-left:auto}
```

**HTML 结构：**

```html
<ul class="amap-poi-list" role="listbox" aria-label="搜索结果">
  <li class="amap-poi" role="option" aria-selected="false" tabindex="0">
    <span class="amap-poi__idx" aria-hidden="true">1</span>
    <span class="amap-poi__body">
      <span class="amap-poi__nm">北京南站</span>
      <span class="amap-poi__ad">丰台区永外大街车站街 12 号</span>
    </span>
    <span class="amap-poi__dist" aria-label="距离三公里二">3.2 km</span>
  </li>
  <li class="amap-poi amap-poi_selected" role="option" aria-selected="true" tabindex="0">
    <span class="amap-poi__idx" aria-hidden="true">2</span>
    <span class="amap-poi__body">
      <span class="amap-poi__nm">国贸地铁站</span>
      <span class="amap-poi__ad">1 号线 / 10 号线换乘</span>
    </span>
    <span class="amap-poi__dist" aria-label="距离八百五十米">850 m</span>
  </li>
  <li class="amap-poi amap-poi_disabled" role="option" aria-selected="false"
      aria-disabled="true">
    <span class="amap-poi__idx" aria-hidden="true">3</span>
    <span class="amap-poi__body">
      <span class="amap-poi__nm">已关闭的地点</span>
      <span class="amap-poi__ad">该地点暂不可导航</span>
    </span>
    <span class="amap-poi__dist">—</span>
  </li>
</ul>
```

**React：**

```jsx
const css = `
.amap-poi{
  display:flex; align-items:center; gap:12px;
  padding:12px 16px; border-bottom:1px solid var(--amap-line);
  background:var(--amap-surface); color:var(--amap-text-1);
}
.amap-poi__nm{ font-size:16px; font-weight:500; line-height:22px; }
.amap-poi__ad{ font-size:13px; line-height:18px; color:var(--amap-text-2); }
.amap-poi__dist{ margin-left:auto; font-size:13px; color:var(--amap-text-2); }
.amap-poi_selected{ background:var(--amap-brand-tint); }
.amap-poi_disabled{ color:var(--amap-text-3); pointer-events:none; }
`;

export function AmapPoiRow({
  name = '北京南站', address = '丰台区永外大街车站街 12 号',
  distance = '3.2 km', selected = false, disabled = false, loading = false, onSelect
}) {
  const cls = ['amap-poi', selected && 'amap-poi_selected', disabled && 'amap-poi_disabled']
    .filter(Boolean).join(' ');
  return (
    <>
      <style>{css}</style>
      <li className={cls} role="option" aria-selected={selected}
          aria-disabled={disabled || undefined}
          aria-busy={loading || undefined}
          tabIndex={disabled ? -1 : 0}
          onClick={() => !disabled && !loading && onSelect?.(name)}>
        <span className="amap-poi__body">
          <span className="amap-poi__nm">{loading ? '加载中…' : name}</span>
          <span className="amap-poi__ad">{address}</span>
        </span>
        <span className="amap-poi__dist">{distance}</span>
      </li>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  name: { type: String, default: '北京南站' },
  address: { type: String, default: '丰台区永外大街车站街 12 号' },
  distance: { type: String, default: '3.2 km' },
  selected: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  loading: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['select'])
function onSelect () {
  if (props.disabled || props.loading) return
  emit('select', props.name)
}
</script>

<template>
  <li class="amap-poi"
      :class="[selected && 'amap-poi_selected', disabled && 'amap-poi_disabled']"
      role="option" :aria-selected="selected"
      :aria-disabled="disabled || undefined"
      :aria-busy="loading || undefined"
      :tabindex="disabled ? -1 : 0"
      @click="onSelect">
    <span class="amap-poi__body">
      <span class="amap-poi__nm">{{ loading ? '加载中…' : name }}</span>
      <span class="amap-poi__ad">{{ address }}</span>
    </span>
    <span class="amap-poi__dist">{{ distance }}</span>
  </li>
</template>

<style scoped>
.amap-poi{
  display:flex; align-items:center; gap:12px;
  padding:12px 16px; border-bottom:1px solid var(--amap-line);
  background:var(--amap-surface); color:var(--amap-text-1);
}
.amap-poi__nm{ font-size:16px; font-weight:500; line-height:22px; }
.amap-poi__ad{ font-size:13px; line-height:18px; color:var(--amap-text-2); }
.amap-poi__dist{ margin-left:auto; font-size:13px; color:var(--amap-text-2); }
.amap-poi_selected{ background:var(--amap-brand-tint); }
.amap-poi_disabled{ color:var(--amap-text-3); pointer-events:none; }
</style>
```

- 距离数字右对齐并走 digits 字体栈，保证一列数字纵向对齐。
- 行高固定 56px（12+22+2+18+12 近似），保证一屏能放 4~6 条。
- 选中态用浅蓝底而不是蓝色文字，避免正文蓝字对比度不足。

### 标注点与信息窗体 Marker & InfoWindow

地图上的点标注与点击后弹出的信息气泡。AMapUI SimpleMarker 官方支持 default / fresh / numv1 / numv2 四套图标主题与内置 iconStyle。

| 状态 | 表现 |
|---|---|
| default marker | AMapUI SimpleMarker 默认主题，iconTheme 可选 default / fresh / numv1 / numv2（官方文档给定） |
| selected marker | 官方未公开，需人工复核（推荐：放大 1.15 倍并提升 z-index） |
| info window open | 白色气泡容器 8px 圆角（推荐值），内含名称 14px #1A1A1A 与地址 12px #666666，底部带指向三角 |
| label（文字标注） | 标注点下方文字 11px #1A1A1A 加白色描边，避免压在地图上不可读 |

```css
.amap-marker-label{
  font-size:11px;color:#1A1A1A;
  text-shadow:0 0 2px #FFFFFF,0 0 2px #FFFFFF,0 0 2px #FFFFFF;
  white-space:nowrap;
}
.info-window{
  background:#FFFFFF;border-radius:8px;padding:8px 12px;
  box-shadow:0 2px 8px rgba(0,0,0,0.16);
  font-size:14px;color:#1A1A1A;
}
```

**HTML 结构：**

```html
<div class="amap-marker" role="img" aria-label="地图标注：北京南站">
  <span class="amap-marker__dot" aria-hidden="true"></span>
  <span class="amap-marker__label">北京南站</span>
</div>
<div class="amap-infowin" role="dialog" aria-label="北京南站详情">
  <h3 class="amap-infowin__title">北京南站</h3>
  <p class="amap-infowin__addr">丰台区永外大街车站街 12 号</p>
  <p class="amap-infowin__meta">距你 3.2 km · 预计 12 分钟</p>
  <div class="amap-infowin__acts" role="group" aria-label="地点操作">
    <button type="button" class="amap-btn amap-btn_primary amap-btn_mini">开始导航</button>
    <button type="button" class="amap-btn amap-btn_default amap-btn_mini">查看路线</button>
  </div>
  <button type="button" class="amap-infowin__close" aria-label="关闭信息窗体">关闭</button>
  <span class="amap-infowin__arrow" aria-hidden="true"></span>
</div>
```

- AMapUI 组件库官方文档确认 SimpleMarker 支持 iconTheme（default / fresh / numv1 / numv2）与 iconStyle（red / black 等内置样式）。
- 标注文字必须带白色描边或半透明底，否则压在路网上不可读。
- 信息窗体底部三角与容器同色，指向标注点锚点。

### 宿主环境规范

高德的设计值落在两个互不相干的层面：一层是 **JS API / AMapUI 的宿主 API**（地图样式 ID、`setMapStyle` 切换机制、SimpleMarker 的 `iconTheme`、自定义样式 JSON 的 `stylers`），另一层是 **PC 官网的 UI CSS**（圆角 1/2/3/4px + 50%、阴影 `.zdeps-1/2/3`）。官方只给出样式 ID 的**名称**，未给出任何对应色值——本块严格区分「官方可核实」与「需人工复核」。

#### 高德 JS API v2.0 地图样式（官方可核实）

以下 11 个样式 ID 由官方 map-style 文档明文给出，可直接传给 `mapStyle` 或 `setMapStyle()`。**官方以图片展示效果，未给出任何 hex 色值，色值一律需人工复核。**

| 项 | 值 | 说明 |
|---|---|---|
| normal | `amap://styles/normal` | 标准样式：默认底图，常规导航场景（官方文档给定名称，色值需人工复核） |
| dark | `amap://styles/dark` | 幻影黑：深色底图，夜间与深色模式（官方文档给定名称，色值需人工复核） |
| light | `amap://styles/light` | 月光银：浅色底图（官方文档给定名称，色值需人工复核） |
| whitesmoke | `amap://styles/whitesmoke` | 远山黛：低饱和浅色底图（官方文档给定名称，色值需人工复核） |
| fresh | `amap://styles/fresh` | 草色青：清新绿调底图（官方文档给定名称，色值需人工复核） |
| grey | `amap://styles/grey` | 雅士灰：灰度底图，突出叠加图层（官方文档给定名称，色值需人工复核） |
| graffiti | `amap://styles/graffiti` | 涂鸦：风格化底图（官方文档给定名称，色值需人工复核） |
| macaron | `amap://styles/macaron` | 马卡龙：彩色底图（官方文档给定名称，色值需人工复核） |
| blue | `amap://styles/blue` | 靛青蓝：蓝色调底图（官方文档给定名称，色值需人工复核） |
| darkblue | `amap://styles/darkblue` | 极夜蓝：深蓝底图，夜间导航（官方文档给定名称，色值需人工复核） |
| wine | `amap://styles/wine` | 酱籽：酒红调底图（官方文档给定名称，色值需人工复核） |

```css
/* 官方样式 ID 必须带 amap://styles/ 前缀；自定义样式用你自己的样式 ID */
#container{ width:100%; height:100%; }

/* 初始化时指定官方样式 */
/* new AMap.Map('container', { mapStyle: 'amap://styles/normal' }) */

/* 运行时切换：官方机制是 map.setMapStyle(styleId) */
/* map.setMapStyle('amap://styles/dark')      幻影黑 */
/* map.setMapStyle('amap://styles/darkblue')  极夜蓝 */
```

- `setMapStyle` 是官方给出的运行时切换入口；深色模式只切底图样式 ID，UI 层 token 不随之变化。
- 官方样式 ID 必须写全 `amap://styles/` 前缀，自定义样式 ID 不要伪装成官方 ID。
- 官方未给出任何样式对应的 hex 色值，**所有底图色值需人工复核**，不要用行业惯例填充。

#### AMapUI SimpleMarker 与自定义样式 JSON（官方可核实）

AMapUI 组件库官方文档已声明「本组件库已不再更新维护」；SimpleMarker 的 `iconTheme` 取值为官方一手数据，各主题具体色值官方未以文本给出，**需人工复核**。

| 项 | 值 | 说明 |
|---|---|---|
| iconTheme | `default / fresh / numv1 / numv2` | AMapUI SimpleMarker 的四套官方图标主题（官方文档给定名称，色值需人工复核） |
| iconStyle | `red / black 等内置样式` | SimpleMarker 的内置图标样式枚举；官方未以文本给出完整列表，**需人工复核** |
| 自定义样式结构 | `featureType / elementType / stylers` | 官方自定义地图样式的三级 JSON 结构：先选要素、再选元素、最后给 stylers |
| stylers.color | `颜色值` | 官方支持用 stylers.color 逐层着色（road geometry / building / water / green） |
| stylers.weight | `线宽数值` | 官方支持用 weight 控制线宽，用于路网层级 |
| stylers.opacity | `0 ~ 1` | 官方支持用 opacity 控制不透明度，让底图退后，替代半透明遮罩 |
| 样式 ID 命名 | `自定义 ID（非 amap:// 前缀）` | 自定义样式在控制台发布后得到自己的样式 ID，与 11 个官方样式 ID 并列使用 |

```css
/* 自定义样式 JSON：官方三级结构，色值由你自己的样式决定 */
var style = [
  { featureType: 'road', elementType: 'geometry', stylers: { color: '<你的路网色>', weight: 3 } },
  { featureType: 'building', elementType: 'geometry', stylers: { color: '<你的建筑色>' } },
  { featureType: 'water', elementType: 'geometry', stylers: { color: '<你的水系色>' } },
  { featureType: 'green', elementType: 'geometry', stylers: { opacity: 0.4 } }
];
/* map.setMapStyle('你的自定义样式ID') */
```

- 让底图退后优先调 `stylers.opacity`，比盖一层半透明遮罩更省性能——这是高德图层体系的官方手法。
- SimpleMarker 的 `iconTheme` 只决定图标造型与配色主题，不影响 UI 浮层 token。
- AMapUI 已不再维护，新项目建议自绘 Marker（DOM 或 Canvas），但保持官方图标主题的视觉语义。

#### 高德 PC 官网 UI 宿主值（官方生产 CSS 实测）

以下数值来自 https://www.amap.com/ 的内联生产 CSS，属官方一手数据，但对应的是 **PC 网页版工具界面，不等同于移动 App**。

| 项 | 值 | 说明 |
|---|---|---|
| 官方圆角档位 | `1 / 2 / 3 / 4px + 50%` | 官方 CSS 仅出现这五档：.searchbox / #layerbox / #exitFullscreen 为 3px，.panel_tab 为 2px，.dropdown-menu 为 4px，.loc_icon 为 50% |
| 阴影 zdeps-1 | `0 2px 2px rgba(0,0,0,.15)` | 官方 .zdeps-1，浮层控件档 |
| 阴影 zdeps-2 | `0 2px 6px 0 rgba(0,0,0,.2), 0 2px 6px 0 rgba(0,0,0,.19)` | 官方 .zdeps-2，中档投影 |
| 阴影 zdeps-3 | `1px -1px 6px rgba(0,0,0,.3)` | 官方 .zdeps-3，上浮档 |
| 下拉阴影 | `0 4px 12px rgba(0,0,0,.15)` | 官方 .dropdown-menu |
| UI 主色 | `#0F89F5` | 官方生产 CSS 中出现 27 次的第一强调色 |
| 主色 hover | `#0091FF` | 官方 CSS 中仅出现 3 次，全部为 hover / active 态，不是主色 |
| Logo 品牌蓝 | `#0085FE` | 官方 Logo 资源像素统计，与 UI 主色是两个不同的蓝 |
| 正文 / 次要 / 三级文字 | `#333333 / #565656 / #7C8196` | 官方 CSS：.dropdown-item、body、面板图标 |
| 分割线 | `#DBDEE2` | 官方 CSS #layerbox_item .item 描边 |
| 移动端圆角 / 阴影 / 字号 | `需人工复核` | 官方未公开移动 App 的圆角、阴影与字阶，**需人工复核** |

```css
/* 官方 PC 端实测：圆角只有 1/2/3/4px + 50%，不要用 8 / 12 / 24px */
.amap-overlay{
  background:var(--amap-surface);
  border-radius:3px;                 /* 官方 .searchbox / #layerbox */
  box-shadow:0 2px 2px rgba(0,0,0,.15); /* 官方 .zdeps-1 */
}
.amap-tab{ border-radius:2px; }       /* 官方 .panel_tab */
.amap-dropdown{ border-radius:4px; box-shadow:0 4px 12px rgba(0,0,0,.15); }
.amap-loc{ border-radius:50%; background:var(--amap-brand); }
```

- 官方圆角体系极小（最大 4px），只有圆形元素用 50%；**移动端圆角官方未公开，需人工复核**。
- 官方阴影全部是黑底 rgba(0,0,0,·)，共 zdeps-1/2/3 三档加下拉一档，不要引入彩色阴影。
- UI 主色 `#0F89F5` 与 Logo 蓝 `#0085FE` 是两个不同的蓝，不要混用。

## 5. Layout Principles

高德的布局不是「页面 + 卡片」，而是「全屏画布 + 浮层栈」。地图画布占满 100% 视口且不可滚动；所有 UI 控件以 position:absolute 浮层形式叠加在画布上，形成一个自上而下的浮层栈：顶部搜索框（距顶 12px）、右侧控件组（距右 12px）、底部抽屉（贴底）。抽屉的高度是唯一会推动其他浮层重排的变量——抽屉展开时，右侧控件组必须整体上移避免被遮挡。

信息密度靠抽屉档位控制：收起态只露 80px 摘要，把屏幕还给地图；半屏态（45% 视口）露出 4~6 条 POI，是导航前的决策态；全屏态（90% 视口）用于完整列表与筛选，此时地图基本不可见。官方自定义地图样式 JSON 的 stylers 支持 opacity 属性，因此「降低地图存在感」这件事在图层层面也能做——列表全屏时把底图整体调暗，比盖一层遮罩更省性能。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| edge | `12px` | 浮层距屏幕四边的安全距离（搜索框左右、控件组右侧）（推荐值，官方未公开） | — |
| ctrl-gap | `8px` | 地图控件组内部按钮间距、搜索框内图标与文字间距（推荐值） | — |
| row-py | `12px` | POI 结果行上下内边距（推荐值） | — |
| row-px | `16px` | POI 结果行与抽屉内容左右内边距（推荐值） | — |
| sheet-top | `12px` | 抽屉顶部圆角半径与把手上方留白（推荐值） | — |
| handle | `36×4px` | 抽屉拖拽把手尺寸（推荐值） | — |
| map-safe-top | `56px` | 搜索框下方地图内容的安全区，避免 POI 标注被搜索框遮挡（推荐值） | — |
| sheet-peek | `80px` | 抽屉收起态露出高度（推荐值） | — |

### 栅格与容器

- 地图画布占满 100% 视口，不设 max-width、不设内边距、不滚动。
- 浮层栈自上而下：搜索框（top:12px）→ 右侧控件组（right:12px）→ 底部抽屉（bottom:0）。
- 抽屉三档高度：收起 80px、半屏 45% 视口、全屏 90% 视口。
- 抽屉展开时右侧控件组必须整体上移，控件组底部距抽屉顶部保持 12px。
- POI 列表单列流式，行高固定 56px，左右内边距 16px。
- 横向双栏（列表 + 地图）仅在平板横屏使用，列表固定 360px，地图占剩余宽度（推导值，需人工复核）。
- 地图标注点密度由 zoom 级别控制：低 zoom 聚合、高 zoom 展开，UI 层不参与标注排布。

### 留白哲学

- 留白由地图提供：UI 浮层越少，屏幕越干净——收起抽屉就是把空间还给地图。
- 浮层之间保持 12px 边缘距离，避免多个浮层在地图上挤成一团。
- 抽屉内列表用 1px 分割线而不是行间距来分组，把纵向空间留给信息本身。
- 地图标注文字必须带描边留白（text-shadow 白边），让文字在路网上「挖」出一圈空白。
- 不使用大面积装饰性留白——工具型界面每一个像素都要服务于导航决策。

## 6. Depth & Elevation

高德的深度体系分两条轨道。UI 轨道用投影表达高程：地图画布是 Level 0（无投影），浮层控件是 Level 1（小投影，用于搜索框、控件组、POI 气泡），底部抽屉是 Level 2（中投影，用于大面积浮层），全屏模态是 Level 3（遮罩 + 大投影）。同一高程内的分组用 1px 描边与分割线，不用投影。

地图轨道完全不用投影，而是用样式 JSON 的 stylers 逐层调节：color 控制明度、opacity 控制不透明度、weight 控制线宽。道路（road geometry）、建筑（building）、水系（water）、绿地（green）之间的层级靠明度差拉开。官方自定义地图机制允许对任意 featureType / elementType 组合设置 stylers，因此「让底图退后」是调 opacity 而不是加遮罩——这是高德与其他地图产品最本质的深度差异。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Level 0 地图画布 | `background:地图底图（amap://styles/normal 等 11 个官方样式 ID 之一）` | 全屏底图，承载路网、建筑、水系、绿地图层 | [来源](https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style) |
| Level 1 浮层控件 | `background:#FFFFFF; box-shadow:0 2px 8px rgba(0,0,0,0.12)` | 搜索框、地图控件组、POI 信息窗体（推导值，需人工复核） | — |
| Level 2 底部抽屉 | `background:#FFFFFF; box-shadow:0 -2px 12px rgba(0,0,0,0.12); border-radius:12px 12px 0 0` | POI 列表、路线方案（推导值，需人工复核） | — |
| Level 3 全屏模态 | `background:#FFFFFF; 遮罩 rgba(0,0,0,0.40)` | 路线详情、全屏搜索结果（推导值，需人工复核） | — |
| 地图图层（无投影） | `stylers: { color / weight / opacity }，由自定义样式 JSON 逐层设置` | 道路、建筑、水系、绿地的明度与不透明度分层 | [来源](https://lbs.amap.com/api/javascript-api/guide/map/map-style) |

### 深色模式实现

**高德官方只提供深色底图样式 ID（`amap://styles/dark` 幻影黑、`amap://styles/darkblue` 极夜蓝），UI 深色 token 完全未公开。** 因此下面的 UI 深色值**全部为推导值，非官方，需人工复核**；只有底图深色是官方一手数据，通过 `setMapStyle('amap://styles/dark')` 切换。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`），底图深色另用 map.setMapStyle('amap://styles/dark') 切换

```css
/* 1. 浅色默认 —— 浅色值全部来自官方生产 CSS */
:root{
  --amap-brand: #0F89F5;          /* 官方 CSS 27 次 */
  --amap-brand-hover: #0091FF;    /* 官方 hover 变体 */
  --amap-brand-press: #1283E5;    /* 官方 .amap1 渐变终点 */
  --amap-brand-tint: #E6F4FF;     /* 官方 dropdown-item hover 渐变 */
  --amap-logo-blue: #0085FE;      /* 官方 Logo 资源 */
  --amap-on-primary: #FFFFFF;
  --amap-surface: #FFFFFF;        /* 官方浮层背景 */
  --amap-text-1: #333333;         /* 官方 .dropdown-item */
  --amap-text-2: #565656;         /* 官方 body */
  --amap-text-3: #7C8196;         /* 官方面板图标 */
  --amap-line: #DBDEE2;           /* 官方分割线 */
  --amap-fill: #F2F3F5;           /* 推导值 */
  --amap-elev-1: 0 2px 2px rgba(0,0,0,.15);  /* 官方 .zdeps-1 */
}

/* 2. 跟随系统深色 —— 以下 UI 值全部为推导值，需人工复核 */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --amap-brand: #0F89F5;
    --amap-brand-hover: #0091FF;
    --amap-brand-press: #1283E5;
    --amap-brand-tint: #14293A;
    --amap-logo-blue: #0085FE;
    --amap-on-primary: #FFFFFF;
    --amap-surface: #1F1F1F;
    --amap-text-1: #EDEDED;
    --amap-text-2: #A6A6A6;
    --amap-text-3: #737373;
    --amap-line: #333333;
    --amap-fill: #2A2A2A;
    --amap-elev-1: 0 2px 8px rgba(0,0,0,.48);
  }
}

/* 3. 手动覆盖（优先级高于系统）—— 同样为推导值 */
:root[data-theme='light']{
  --amap-surface: #FFFFFF; --amap-text-1: #333333; --amap-text-2: #565656;
  --amap-text-3: #7C8196; --amap-line: #DBDEE2; --amap-fill: #F2F3F5;
  --amap-brand-tint: #E6F4FF; --amap-elev-1: 0 2px 2px rgba(0,0,0,.15);
}
:root[data-theme='dark']{
  --amap-surface: #1F1F1F; --amap-text-1: #EDEDED; --amap-text-2: #A6A6A6;
  --amap-text-3: #737373; --amap-line: #333333; --amap-fill: #2A2A2A;
  --amap-brand-tint: #14293A; --amap-elev-1: 0 2px 8px rgba(0,0,0,.48);
}

/* 4. 组件只引用变量 */
body{ background:var(--amap-fill); color:var(--amap-text-1); }
.amap-overlay{ background:var(--amap-surface); box-shadow:var(--amap-elev-1); }
.amap-link{ color:var(--amap-brand); }
.amap-poi__ad{ color:var(--amap-text-2); }
.amap-poi.is-selected{ background:var(--amap-brand-tint); }
.amap-poi{ border-bottom:1px solid var(--amap-line); }
```

- **底图深色是官方一手数据**：调用 `map.setMapStyle('amap://styles/dark')` 切幻影黑，`amap://styles/darkblue` 切极夜蓝。
- **UI 深色 token 官方完全未公开**：`#1F1F1F` / `#EDEDED` / `#A6A6A6` / `#737373` / `#333333` / `#2A2A2A` / `#14293A` 全部为推导值，**需人工复核**，不要当作官方值引用。
- 品牌蓝 `#0F89F5` 与 hover `#0091FF`、按下 `#1283E5` 在深浅两版保持不变——它们是官方 CSS 的实测值，不做换档。
- 深色只改色值：结构、间距、字号、圆角（1/2/3/4px + 50%）在两版完全一致。
- 切深色必须同时切底图样式 ID，否则 UI 变深而底图仍是 normal，界面会割裂。
- 官方未给出任何深色底图色值，底图配色同样**需人工复核**。

## 7. Do's and Don'ts

### Do

- ✅ 让地图画布占满 100% 视口，所有 UI 以 position:absolute 浮层叠加，不把地图装进卡片。
- ✅ 把 UI 主色 #0F89F5 严格限制在导航语义上：链接、面板选中态、搜索框主题、定位点与路线线条。
- ✅ 正文文字用 #333333 深色而非 UI 主色 #0F89F5——主色对白对比度不足以承载正文。
- ✅ 底部抽屉提供收起（80px）/ 半屏（45%）/ 全屏（90%）三档，让用户自己决定给地图多少空间。
- ✅ 搜索框输入字号 ≥16px，避免 iOS 聚焦时页面自动放大。
- ✅ 距离、耗时、速度等数字走 digits 字体栈并在列表中右对齐。
- ✅ 地图标注文字必须带白色描边（text-shadow）或半透明底，保证压在路网上可读。
- ✅ 浮层靠投影与底图分离，不用描边——描边会与地图路网线条混淆。
- ✅ 抽屉展开时把右侧控件组整体上移，控件组底部距抽屉顶部保持 12px。
- ✅ 用自定义样式 JSON 的 stylers.opacity 让底图退后，而不是盖一层半透明遮罩。
- ✅ 深色场景切换到官方 amap://styles/dark（幻影黑）或 amap://styles/darkblue（极夜蓝）底图。
- ✅ 路况用绿 / 黄 / 红三色语义（#00B578 / #FF9D00 / #F53F3F），与导航蓝形成功能色分离。

### Don't

- ❌ 不要把地图放进一个带圆角和内边距的卡片里——高德的地图是画布不是内容。
- ❌ 不要用 UI 主色 #0F89F5 写正文或长段落文字，对比度不达标且会破坏蓝色方向语义。
- ❌ 不要在整屏同时出现两个以上 #0F89F5 实心按钮，蓝色会失去「当前激活」的意义。
- ❌ 不要让底部抽屉遮挡地图控件组，控件必须始终可点。
- ❌ 不要给地图图层加 box-shadow，图层层级只能靠 stylers 的 color / opacity / weight。
- ❌ 不要用 8px 以下的圆角做浮层容器——浮层需要明显区别于地图上密集的路网线条。
- ❌ 不要在地图上直接放无描边的浅色文字，路网会让它完全不可读。
- ❌ 不要在低 zoom 级别平铺全部标注点，标注密度必须随 zoom 聚合。
- ❌ 不要自定义底图样式后又忘记同步深色模式，UI 变深而底图仍是 normal 会割裂。
- ❌ 不要用固定高度的底部抽屉，必须支持拖拽三档。
- ❌ 不要在搜索框内使用小于 16px 的字号。
- ❌ 不要把官方样式 ID（normal / dark / light / whitesmoke / fresh / grey / graffiti / macaron / blue / darkblue / wine）写成自定义 ID，官方样式必须带 amap://styles/ 前缀。

### 正反例对比

下面 5 条取自高德官方 CSS 中最容易被第三方误传的规则，每条给出可直接粘贴的 CSS 正反例。

#### UI 主色是 #0F89F5，不是 #0091FF

官方生产 CSS 中 #0F89F5 出现 27 次（链接、面板 tab 选中、搜索框主题、定位点），#0091FF 只出现 3 次且全部是 hover 态。

**✅ 正确：**

```css
.amap-link{ color:var(--amap-brand); }              /* #0F89F5 */
.amap-panel__tab.is-active{ background:var(--amap-brand); }
.amap-searchbox{ background:var(--amap-brand); }
.amap-loc-icon{ background-color:var(--amap-brand); }
.amap-panctrl .fa:hover{ color:var(--amap-brand-hover); } /* #0091FF 仅 hover */
```

**❌ 错误：**

```css
.amap-link{ color:#0091FF; }
.amap-panel__tab.is-active{ background:#0091FF; }
.amap-searchbox{ background:#0091FF; }
.amap-loc-icon{ background-color:#0091FF; }
.amap-panctrl .fa:hover{ color:#0091FF; }
```

**为什么：** 第三方把官方 CSS 的 hover 变体当成了主色。#0091FF 在官方样式表里只出现在 `.amap-panctrl .fa:hover` 与 `#citybox .city-title.active/.hover` 三处，属于交互态变体；主色语义（链接默认色、tab 选中、搜索框主题、定位点）全部落在 #0F89F5。用 hover 色做主色会让整屏强调色偏移一档，且与 Logo 蓝 #0085FE 的关系更混乱。

#### Logo 品牌蓝 #0085FE 与 UI 主色 #0F89F5 是两个不同的蓝

Logo 蓝来自官方 PNG 像素统计（#0085FE 出现 98427 次），UI 主色来自官方 CSS。

**✅ 正确：**

```css
.amap-brand-logo{ color:var(--amap-logo-blue); }  /* #0085FE，仅 Logo 资源 */
.amap-link{ color:var(--amap-brand); }          /* #0F89F5，UI 导航语义 */
.amap-loc-icon{ background:var(--amap-brand); }
```

**❌ 错误：**

```css
.amap-brand-logo{ color:#0F89F5; }
.amap-link{ color:#0085FE; }
.amap-loc-icon{ background:#0085FE; }
.amap-searchbox{ background:#0085FE; }
```

**为什么：** 两个蓝各有用处：Logo 资源里的 #0085FE 是品牌图形色，官方 CSS 里的 #0F89F5 是导航语义色。混用后 Logo 会与 UI 强调色同色，品牌识别与「方向」语义被合并成一件东西；反过来把链接色换成 Logo 蓝，则会偏离官方 CSS 的 27 处实测值。

#### 官方圆角只有 1/2/3/4px + 50%，不要用 8/12/24px

官方 CSS 出现的 border-radius 仅 1 / 2 / 3 / 4 / 50% 五档。

**✅ 正确：**

```css
.amap-searchbox{ border-radius:3px; }   /* 官方 .searchbox */
.amap-panel__tab{ border-radius:2px; } /* 官方 .panel_tab */
.amap-dropdown{ border-radius:4px; }   /* 官方 .dropdown-menu */
.amap-loc-icon{ border-radius:50%; }   /* 官方 .loc_icon */
```

**❌ 错误：**

```css
.amap-searchbox{ border-radius:8px; }
.amap-panel__tab{ border-radius:12px; }
.amap-dropdown{ border-radius:12px; }
.amap-loc-icon{ border-radius:24px; }
```

**为什么：** 官方 PC 端是「小圆角 + 细阴影」的秩序感：容器最大 4px，只有圆形元素用 50%。抬到 8/12/24px 会把工具型界面变成消费级卡片风格，浮层与地图路网线条的区分度下降；移动端圆角官方未公开，需人工复核，不要用行业惯例填充。

#### 阴影用官方 zdeps 档位，不用自造大模糊

官方阴影只有 `.zdeps-1/2/3` 三档与 `.dropdown-menu` 一档，全部是黑底 rgba(0,0,0,·)。

**✅ 正确：**

```css
.amap-overlay{ box-shadow:0 2px 2px rgba(0,0,0,.15); }                       /* .zdeps-1 */
.amap-overlay_mid{ box-shadow:0 2px 6px 0 rgba(0,0,0,.2), 0 2px 6px 0 rgba(0,0,0,.19); } /* .zdeps-2 */
.amap-overlay_up{ box-shadow:1px -1px 6px rgba(0,0,0,.3); }                     /* .zdeps-3 */
.amap-dropdown{ box-shadow:0 4px 12px rgba(0,0,0,.15); }
```

**❌ 错误：**

```css
.amap-overlay{ box-shadow:0 8px 32px rgba(15,137,245,.25); }
.amap-overlay_mid{ box-shadow:0 12px 40px rgba(0,0,0,.35); }
.amap-dropdown{ box-shadow:0 6px 24px rgba(0,0,0,.3); }
```

**为什么：** 高德的深度只有三档，且模糊半径都很小（2~12px）。带品牌蓝的彩色阴影是官方 CSS 中完全不存在的第二套语言；大模糊阴影会让浮层像「浮在空中」，与地图画布的扁平感冲突。

#### 正文不用品牌蓝（#0F89F5 对白仅 3.55:1）

UI 主色对白对比度 3.55:1（本次按 WCAG 2.1 实测计算），Logo 蓝 #0085FE 为 3.63:1。

**✅ 正确：**

```css
.amap-poi__nm{ color:var(--amap-text-1); }   /* #333333 */
.amap-poi__ad{ color:var(--amap-text-2); }   /* #565656 */
.amap-panel__icon{ color:var(--amap-text-3); } /* #7C8196 */
.amap-poi.is-selected{ background:var(--amap-brand-tint); } /* #E6F4FF 浅底 */
```

**❌ 错误：**

```css
.amap-poi__nm{ color:#0F89F5; }
.amap-poi__ad{ color:#0F89F5; }
.amap-poi.is-selected{ color:#0F89F5; background:#FFFFFF; }
```

**为什么：** 3.55:1 只满足大字号标准，承载正文会低于 4.5:1。官方 CSS 把蓝色严格限制在导航语义（链接、选中态、搜索框主题、定位点），正文一律走 #333333 / #565656；选中态用浅蓝底 #E6F4FF 而不是蓝字，正是为了同时保住对比度与蓝色语义。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开（官方） | 需人工复核 | 需人工复核 | 高德官方 JS API 文档（MapOption / map-style）只涉及地图样式与覆盖物，未给出任何 UI 断点；来源 https://lbs.amap.com/api/javascript-api/reference/map/#MapOption |
| Mobile | < 768px | 地图全屏 + 底部抽屉三档（80px / 45% / 90%），单列 POI 列表 | 推导值，非官方，需人工复核 |
| Tablet 横屏 | ≥ 768px | 左 360px 列表 + 右侧地图双栏，抽屉退化为左侧面板 | 推导值，非官方，需人工复核 |
| Desktop Web | ≥ 1024px | 地图全屏 + 左侧固定 360px 搜索结果面板 + 右侧控件组 | 推导值，非官方，需人工复核 |

### 触控目标

- 地图控件按钮不小于 40×40px（推荐值，官方未公开），且彼此间距 ≥8px 避免误触。
- 底部抽屉拖拽把手区域高度不小于 32px，保证手指能抓住。
- POI 结果行高度不小于 56px，整行可点。
- 导航主按钮高度 48px，在步行/驾车场景下手套操作也能点中。
- 地图画布本身支持双指缩放与单指拖拽，UI 浮层不得拦截地图手势区域。

### 折叠策略

- 抽屉三档是主要折叠手段：收起态只留 80px 摘要，把屏幕还给地图。
- 右侧缩放控件组在窄屏（<375px）下折叠为仅保留定位按钮，缩放交给双指手势。
- Tablet 横屏下底部抽屉转为左侧 360px 固定面板，地图占剩余宽度。
- 地图标注点在 zoom 降低时聚合为数字气泡，展开 POI 列表时地图标注同步高亮。

### 移动端字号

官方未公开任何字号。推荐移动端搜索框 16px、POI 名称 16px / 500、地址 13px、标注气泡 11~12px；导航主面板数字可放大到 28px。以上均为推荐值，非官方，需人工复核。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary: #0F89F5;   /* 高德 UI 主色 / 导航与选中态（官方生产 CSS） */
--primary-press: #1283E5;   /* 主色按下 / 渐变底（官方 .amap1 渐变终点） */
--primary-tint: #E6F4FF;   /* 选中背景浅底（官方 dropdown-item hover 渐变） */
--on-primary: #FFFFFF;   /* 主色上的文字 */
--surface: #FFFFFF;   /* 浮层容器（推导值） */
--text-1: #1A1A1A;   /* 浮层正文（官方 CSS color:#333） */
--text-2: #565656;   /* 次要文字（官方 CSS body color:#565656） */
--text-3: #7C8196;   /* 面板图标色（官方 CSS color:#7c8196） */
--line: #DBDEE2;   /* 分割线（官方 CSS #dbdee2） */
--fill: #F2F3F5;   /* 次级填充（推导值） */
--elev-1: 0 2px 2px rgba(0,0,0,0.15);   /* 浮层控件投影（官方 .zdeps-1 / .searchbox） */
--elev-2: 0 2px 6px 0 rgba(0,0,0,0.2), 0 2px 6px 0 rgba(0,0,0,0.19);   /* 中档投影（官方 .zdeps-2） */
--traffic-ok: #00B578;   /* 路况畅通绿（推导值） */
--traffic-slow: #FF9D00;   /* 路况缓行黄（推导值） */
--traffic-jam: #F53F3F;   /* 路况拥堵红（推导值） */
--map-style: amap://styles/normal;   /* 官方底图样式 ID（官方文档给定） */
--map-style-dark: amap://styles/darkblue;   /* 官方深色底图样式 ID（官方文档给定） */
```

### 速查字阶

- poi-name / 16px / 500 / 22px —— POI 列表项名称（推荐值）
- poi-addr / 13px / 400 / 18px —— POI 地址与距离（推荐值）
- body / 14px / 400 / 20px —— 抽屉正文（推荐值）
- caption / 12px / 400 / 17px —— 气泡文字与版权（推荐值）
- label / 11px / 500 / 14px —— 地图标注标签（推荐值）
- search / 16px / 400 / 22px —— 搜索框输入（推荐值）
- nav-distance / 20px / 600 / 26px —— 剩余距离耗时（推荐值，digits 栈）
- h2 / 18px / 600 / 24px —— 抽屉标题（推荐值）
- display / 28px / 600 / 34px —— 导航主面板读数（推荐值）

### 组件一行式

```css
/* 地图画布 */
position:fixed;inset:0;width:100%;height:100%
/* 搜索框浮层 */
position:absolute;top:12px;left:12px;right:12px;height:44px;background:#FFFFFF;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,0.12)
/* 底部抽屉 */
position:absolute;left:0;right:0;bottom:0;background:#FFFFFF;border-radius:12px 12px 0 0;box-shadow:0 -2px 12px rgba(0,0,0,0.12)
/* 抽屉把手 */
width:36px;height:4px;border-radius:2px;background:#E5E5E5;margin:8px auto
/* 导航主按钮 */
height:48px;padding:0 24px;border-radius:24px;border:0;background:#0F89F5;color:#FFFFFF;font-size:16px;font-weight:600
/* 地图控件按钮 */
width:40px;height:40px;border-radius:20px;border:0;background:#FFFFFF;color:#666666;box-shadow:0 2px 8px rgba(0,0,0,0.12)
/* POI 结果行 */
display:flex;align-items:center;gap:12px;padding:12px 16px;border-bottom:1px solid #E5E5E5
/* POI 名称 */
font-size:16px;font-weight:500;color:#1A1A1A;line-height:22px
/* POI 地址 */
font-size:13px;color:#666666;line-height:18px
/* 标注点标签 */
font-size:11px;color:#1A1A1A;text-shadow:0 0 2px #FFFFFF,0 0 2px #FFFFFF,0 0 2px #FFFFFF;white-space:nowrap
/* 信息窗体 */
background:#FFFFFF;border-radius:8px;padding:8px 12px;box-shadow:0 2px 8px rgba(0,0,0,0.16);font-size:14px;color:#1A1A1A
```

### 可直接复制的 Prompt

1. 做一个高德风格的地图页：地图画布用 position:fixed;inset:0 占满 100% 视口，不设圆角和内边距。顶部搜索框浮层距顶 12px、左右各 12px，高度 44px，白底 #FFFFFF，8px 圆角，投影 0 2px 8px rgba(0,0,0,0.12)，输入字号 16px（避免 iOS 自动放大），占位符 #999999。右侧控件组距右 12px，按钮 40×40px 圆形白底，图标 #666666。底部抽屉贴底，上边两角 12px 圆角，投影 0 -2px 12px rgba(0,0,0,0.12)，带 36×4px 居中拖拽把手。
2. 实现高德的底部抽屉三档：收起态只露 80px（拖拽把手 + 当前 POI 摘要），半屏态高度 45% 视口展示 4~6 条 POI，全屏态 90% 视口展示完整列表与筛选栏。抽屉展开时右侧地图控件组必须整体上移，控件组底部距抽屉顶部保持 12px。POI 行高 56px，内边距 12px 16px，行间用 1px #E5E5E5 分割线而不是卡片间距。
3. 做高德的 POI 结果行：左侧图标，右侧两段文字加一个右对齐距离。名称 16px / 500 / 行高 22px / 颜色 #1A1A1A；地址 13px / 400 / 行高 18px / 颜色 #666666；距离 13px 右对齐并使用数字专用字体栈保证纵向对齐。选中态用 #E6F4FF 浅蓝背景而不是蓝色文字，因为UI 主色 #0F89F5 对白对比度仅 3.55:1（本次实测计算），不适合做正文色，不适合做正文色。
4. 做高德的导航主按钮与地图控件：导航主按钮高 48px、全圆角 24px、背景 #0F89F5、文字 #FFFFFF 16px / 600（加粗是为了提升按钮文字可读性）。地图控件按钮 40×40px 圆形白底 #FFFFFF，图标 #666666，投影 0 2px 8px rgba(0,0,0,0.12)，激活态图标换成 #0F89F5。整屏最多一个品牌蓝实心按钮，蓝色只表示「当前激活的导航状态」。
5. 做高德的地图标注与信息窗体：标注点下方文字 11px / 500 / #1A1A1A，必须加白色描边 text-shadow:0 0 2px #FFFFFF 重复三次，保证压在路网上可读。信息窗体白底 #FFFFFF、8px 圆角、内边距 8px 12px、投影 0 2px 8px rgba(0,0,0,0.16)，内含名称 14px #1A1A1A 与地址 12px #666666，底部带指向标注点的同色三角。深色场景把底图样式 ID 换成 amap://styles/darkblue，浮层换成 #1F1F1F。

### 需人工复核项

- UI 主色 #0F89F5 —— 已核实：官方一手来源。官网首页 https://www.amap.com/ （HTTP 200，实抓 78066 bytes）的 HTML 内联生产 CSS 中，#0F89F5 出现 27 次，为出现次数最多的强调色；用于 a{color:#0f89f5}、.boxpanel .panel_header .panel_tab li.active{background:#0f89f5}、.themex .searchbox{background:#0f89f5}、.loc_icon{background-color:#0f89f5}、.city-list dl dd li:hover{color:#0f89f5} 等。原第三方主色 #0091FF（color5.com）与官方主色不符，已更正为 #0F89F5。
- 主色 hover 变体 #0091FF —— 已核实：官方 CSS 中 #0091FF 仅出现 3 次，全部为 hover/active 态：.amap-panctrl .fa:hover{color:#0091ff}、#citybox .city-title.active,#citybox .city-title:hover{color:#0091ff}、#locbox .locicon.locok .icon{fill:#0091ff}。原第三方把它当作主色，实际是 hover 变体。来源：https://www.amap.com/
- Logo 品牌蓝 #0085FE —— 已核实：官方一手来源。官方 Logo 资源 https://a.amap.com/pc/static/img/amaplogo.png （HTTP 200，653×653 PNG）像素统计中 #0085FE 出现 98427 次，为占比最高的颜色；官方 favicon https://a.amap.com/pc/static/favicon.ico （HTTP 200，64×64）中 #0085FE 出现 542 次，同为占比最高色。第三方 brandfetch 的 #0085FE 与官方一致，已从第三方升级为官方来源。
- 品牌蓝 #0277CE —— 第三方 logo 库 logo.dev 取值，**第三方来源，非官方，需人工复核**。本次抓取的全部官方资源（官网内联 CSS、官方 Logo PNG、favicon、m.amap.com screenLogo、AMapUI main.js、webapi.amap.com JS API v2.0 bundle）均未出现该值。来源：https://www.logo.dev/search/brands/amap.com
- 辅色 #C3F99D —— 已核实：官方 Logo 资源 https://a.amap.com/pc/static/img/amaplogo.png 像素统计中 #C3F99D 出现 48105 次，为 Logo 图形的绿色块。原第三方值 #B4ECAF（brandfetch）与官方不符，已更正。
- 中性色 #565656 —— 已核实：官方 CSS body{color:#565656}，为 PC 端默认文字色；另有 #5F6477 用于面板文字、#7C8196 用于面板图标。原第三方值 #4D4D4D（brandfetch）与官方不符，已更正为 #565656。来源：https://www.amap.com/
- 浮层表面色 #FFFFFF、文字色 #333333 / #565656 / #7C8196、分割线 #DBDEE2 —— 已核实：均来自官方生产 CSS（.searchbox/#citybox/#exitFullscreen{background:#fff}、.dropdown-item{color:#333}、body{color:#565656}、#layerbox_item .item{border-left:1px #dbdee2 dashed}）。注意：这是 PC 网页版的值，不等同于移动 App。来源：https://www.amap.com/
- 圆角 token —— 部分已核实：官方 CSS 给出 border-radius:1px / 2px / 3px / 4px / 50%，其中 .searchbox{border-radius:3px}、#layerbox{border-radius:3px}、#exitFullscreen{border-radius:3px}、.panel_tab{border-radius:2px}、.dropdown-menu{border-radius:4px}、.loc_icon{border-radius:50%}。移动端 App 的圆角官方未公开，仍需人工复核。来源：https://www.amap.com/
- 阴影 token —— 部分已核实：官方 CSS 给出 .zdeps-1{box-shadow:0 2px 2px rgba(0,0,0,.15)}、.zdeps-2{box-shadow:0 2px 6px 0 rgba(0,0,0,.2),0 2px 6px 0 rgba(0,0,0,.19)}、.zdeps-3{box-shadow:1px -1px 6px rgba(0,0,0,.3)}、.dropdown-menu{box-shadow:0 4px 12px rgba(0,0,0,.15)}。移动端 App 的阴影官方未公开，仍需人工复核。来源：https://www.amap.com/
- 字阶 —— 部分已核实：官方 CSS 给出 body{font-size:12px;line-height:1.5}、.dropdown-item{font-size:13px}、#searchipt{font-size:14px}、.panel_tab li{font-size:14px}、.iconfont{font-size:16px}、#nav li .fa{font-size:20px}、.flyme{font-size:18px}、.city-current{font-size:14px;font-weight:700}。移动端 App 字阶官方未公开，仍需人工复核。来源：https://www.amap.com/
- 全部 11 个地图样式主题的具体色值 —— 官方 JS API v2.0 文档明文给出样式 ID 名称（normal / dark / light / whitesmoke / fresh / grey / graffiti / macaron / blue / darkblue / wine），本次实际抓到，但官方以图片展示效果，未给出任何 hex。样式 ID 可确认为官方一手数据，色值需人工复核。来源：https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style
- 间距 token —— 官方未公开移动端间距；官方 PC CSS 中可见 padding:0 12px、padding:10px 24px、padding:12px 10px 5px 10px、top:15px、left:calc(100% - 385px) 等具体值，但无统一间距体系。移动端 App 间距需人工复核。来源：https://www.amap.com/
- 响应式断点 —— 官方未公开任何断点；本文档 <768px / ≥768px / ≥1024px 为推导值，需人工复核。
- 路况三色 #00B578 / #FF9D00 / #F53F3F —— 官方未公开实时路况图层色值，本次抓取的官方 CSS 中亦无对应语义类，本文档为按通用路况语义推导的推荐值，需人工复核。
- 导航偏航 / 超速警示色 —— 官方未公开，需人工复核。
- 深色模式全部 UI 色值（#1F1F1F / #EDEDED / #A6A6A6 / #737373 / #333333）—— **深色模式为推导值，非官方，需人工复核**。官方仅提供深色底图样式 ID（amap://styles/dark 幻影黑、amap://styles/darkblue 极夜蓝），本次抓取的官方 PC CSS 中未出现任何 dark 变体规则。来源：https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style
- 主色对比度 —— 原文档引用的「#0091FF 对白 3.23:1」来自第三方 color5.com 的对比度分析，**第三方来源，非官方，需人工复核**；且该数值针对的是已被更正掉的 #0091FF。官方主色 #0F89F5 对白对比度需重新计算。来源：https://www.color5.com/color-system/brand-color/50781.html
- AMapUI SimpleMarker 的 iconTheme（default / fresh / numv1 / numv2）与 iconStyle 内置样式 —— 来自高德官方 AMapUI 组件库文档，可确认为官方一手数据；但各主题的具体色值官方未以文本给出，需人工复核。来源：https://lbs.amap.com/api/amap-ui/reference-amap-ui/overlay/simplemarker
- 官方抓取失败记录 —— https://ditu.amap.com/ 返回 HTTP 200，但内容与 www.amap.com 完全一致（同为网关 SPA 壳，78066 bytes）；https://m.amap.com/ 返回 HTTP 200（实抓 723105 bytes），为 JS 渲染的 H5 壳，未暴露任何可解析的 hex 或 CSS 变量；https://cache.amap.com/h5/h5/publish/241/index.html 抓取失败（curl 61: Unrecognized content encoding type）。
- 官方开源仓库 —— https://api.github.com/orgs/amap/repos?per_page=100 与 https://api.github.com/users/amap/repos?per_page=100 均返回 HTTP 200 但仓库列表为空数组，未找到高德官方 UI 组件库或 design token 仓库。
- 官方 AMapUI 组件库 —— https://lbs.amap.com/api/amap-ui/intro （HTTP 200）明文声明「本组件库已不再更新维护」，入口文件 https://webapi.amap.com/ui/1.1/main.js （HTTP 200，实抓 57748 bytes）为 RequireJS 加载器，未内联任何色值；各 UI 组件色值分散在运行时按需加载的子模块中，未逐一抓取。
- UI 主色 #0F89F5 对白对比度 3.55:1 —— 本次按 WCAG 2.1 相对亮度公式本地计算（#0F89F5 vs #FFFFFF），非第三方数据；结论「正文不得使用主色」成立。Logo 品牌蓝 #0085FE 对白为 3.63:1，同样不适合正文。

### 来源

- https://www.amap.com/
- https://a.amap.com/pc/static/img/amaplogo.png
- https://a.amap.com/pc/static/favicon.ico
- https://m.amap.com/img/screenLogo.png
- https://m.amap.com/
- https://ditu.amap.com/
- https://webapi.amap.com/ui/1.1/main.js
- https://lbs.amap.com/api/amap-ui/intro
- https://lbs.amap.com/api/amap-ui/reference-amap-ui/overlay/simplemarker
- https://lbs.amap.com/api/javascript-api/reference/map/#MapOption
- https://lbs.amap.com/api/javascript-api/guide/map/map-style
- https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style
- https://www.autonavi.com/
- https://www.color5.com/color-system/brand-color/50781.html
- https://brandfetch.com/amap.com
- https://www.logo.dev/search/brands/amap.com
