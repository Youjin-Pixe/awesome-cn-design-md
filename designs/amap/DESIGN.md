# 高德地图 DESIGN.md

> 以蓝为方向感的地图优先工具界面

> 目录：`designs/amap/` · 分类：地图与出行

## 1. Visual Theme & Atmosphere

高德的界面逻辑是「地图优先」：地图画布占据全部可视区域，UI 控件以浮层形式压在地图之上，而不是把地图塞进一个卡片里。品牌蓝 #0091FF 是导航语义色——它代表路线、当前定位、导航按钮、选中态，是「方向」本身的颜色。官方 JS API 文档把底图样式拆成 11 个命名主题（normal / dark / light / whitesmoke / fresh / grey / graffiti / macaron / blue / darkblue / wine），说明高德的色彩策略是「图层驱动」：底图是一套可替换的调色板，UI 层是另一套固定的蓝色导航语言。

形态语言围绕「浮层 + 图层」两个概念展开。搜索框、路线面板、底部抽屉、定位按钮、缩放控件全部是浮在地图上的独立白色容器，靠圆角与轻微投影与底图分离；底图本身则通过 featureType / elementType / stylers 三级 JSON 结构逐层着色（road geometry、building、water、green）。这种「UI 用容器、地图用样式」的双轨制，是高德区别于普通内容型 App 的核心形态特征。

层级机制是三层：高程靠投影（浮层高于底图）、同高程靠描边与分割线、图层内部靠样式透明度。官方自定义地图样式 JSON 的 stylers 支持 color、weight、opacity 等属性，因此地图图层之间的层级不靠阴影而靠明度与不透明度拉开；UI 浮层之间的层级则靠投影强度。品牌蓝在这套层级里只做一件事：标记「当前激活的导航状态」。

色彩上的关键约束来自对比度：品牌蓝 #0091FF 与白色对比度仅 3.23:1，只满足大字号（18px 以上或 14px 加粗）标准，因此它不适合直接作为正文文字色——正文必须用深色，蓝色只用于按钮底、图标、路线线条与选中态。这是高德作为工具型产品的典型取舍：强调色的面积必须小而准，因为地图本身已经是整屏最高饱和的信息源。

**关键词：** 地图优先 / 图层驱动 / 蓝色导航语义 / 浮层控件 / 样式 JSON / 对比度克制 / 工具型

**情绪：** 可靠 / 方向感 / 冷静 / 高信息量 / 实用

**信息密度：** 中等偏高：地图画布占 100% 视口，浮层控件一层（搜索框 + 底部抽屉 + 右侧定位/缩放按钮组），底部抽屉展开后一屏可见 4~6 条 POI 结果行，每行含名称、地址、距离三项信息。

**设计哲学：**

- 地图是画布不是内容：UI 永远浮在地图之上，不把地图装进卡片。
- 蓝色代表方向：#0091FF 只用于路线、定位、导航按钮与选中态。
- 底图可替换，UI 语言固定：11 个官方样式主题可切换，蓝色导航语言不变。
- 强调色面积必须小：整屏最饱和的已经是地图，UI 只做点缀。
- 浮层用投影表达高程，同层用描边与分割线表达分组。
- 图层靠明度与不透明度分层，不靠阴影。

**Key Characteristics:**

- 品牌蓝 #0091FF（第三方品牌色库，需人工复核）承担全部导航语义：路线、定位、导航按钮、选中态。
- 官方 JS API 提供 11 个命名底图样式：normal、dark、light、whitesmoke、fresh、grey、graffiti、macaron、blue、darkblue、wine。
- 底图着色走 featureType / elementType / stylers 三级 JSON 结构。
- 品牌蓝对白对比度仅 3.23:1，正文文字必须改用深色。
- 地图画布占满视口，搜索框、抽屉、控件全部以浮层形式叠加。
- 搜索框为浮层顶部的白色圆角容器，内含起终点输入与交换按钮。
- 底部抽屉承载 POI 列表与路线方案，可上拉展开为半屏或全屏。
- 右侧悬浮定位按钮与缩放按钮组固定在地图右下或右侧中部。
- 官方未公开任何 UI token（圆角、阴影、字阶、间距），全部需人工复核。
- 第三方品牌色库另收录 #0085FE、#0277CE 两个不同取值，说明品牌蓝本身存在多个第三方版本。

## 2. Color Palette & Roles

高德**未公开任何 UI 设计系统 token 站点**。本次实际抓取了官方来源 https://lbs.amap.com/api/javascript-api/reference/map/#MapOption （HTTP 200）、https://lbs.amap.com/api/javascript-api/guide/map/map-style （HTTP 200）、https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style （HTTP 200）与 https://www.amap.com/ （HTTP 200）：官方文档只公开**地图样式 ID 名称**与**自定义样式 JSON 机制**，不含任何 UI 色值、字号、圆角或阴影；官网首页为 base64 内联图片与 JS 渲染，未暴露可解析的 CSS 变量或字体栈。因此本表的品牌色与辅色全部来自第三方品牌色库（color5.com、brandfetch.com、logo.dev），**第三方来源，非官方，需人工复核**；且第三方之间对「高德蓝」给出了 #0091FF / #0085FE / #0277CE 三个不同取值。地图图层色值由样式 ID 决定，官方不公开具体 hex。

### 品牌与导航色

官方未公开品牌 VI 色值。以下三个蓝均为第三方收录值，彼此不一致，需人工复核。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand-blue | `#0091FF` | 高德蓝（主）：导航按钮、路线线条、当前定位点、选中态——全站唯一强调色 | [来源](https://www.color5.com/color-system/brand-color/50781.html) |
| brand-blue-alt | `#0085FE` | 第三方品牌资产库取值：与 #0091FF 并存的另一个「高德蓝」版本 | [来源](https://brandfetch.com/amap.com) |
| brand-blue-deep | `#0277CE` | 第三方 logo 库取值：更深一档的蓝，第三方间差异说明品牌色本身未统一公开 | [来源](https://www.logo.dev/search/brands/amap.com) |
| accent-green | `#B4ECAF` | 第三方品牌资产库辅色：可能对应地图绿地/生态图层，官方未确认 | [来源](https://brandfetch.com/amap.com) |
| neutral-dark | `#4D4D4D` | 第三方品牌资产库中性色：深色文字与图标候选 | [来源](https://brandfetch.com/amap.com) |
| route-line | `需人工复核` | 导航路线线条色：官方自定义样式 JSON 可通过 stylers.color 设置，但未给默认导航路线色值 | [来源](https://lbs.amap.com/api/javascript-api/guide/map/map-style) |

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

### 浮层与表面（推导值）

官方未公开任何 UI 表面色。以下为按工具型地图 App 惯例推导的推荐值，需人工复核。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| surface-overlay | `#FFFFFF` | 浮层容器：搜索框、底部抽屉、POI 卡片、控件按钮组 | — |
| surface-scrim | `rgba(0,0,0,0.40)` | 模态遮罩：全屏路线详情等强制打断场景 | — |
| text-primary | `#1A1A1A` | 浮层正文与 POI 名称：必须用深色而非品牌蓝（对比度约束） | — |
| text-secondary | `#666666` | POI 地址、距离、次要说明 | — |
| text-tertiary | `#999999` | 占位符、失效态、未选中控件 | — |
| line | `#E5E5E5` | 浮层内部分割线、输入框描边 | — |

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
| text-secondary | `#666666` | `#A6A6A6` | — |
| text-tertiary | `#999999` | `#737373` | — |
| line | `#E5E5E5` | `#333333` | — |
| brand-blue | `#0091FF` | `#2AA3FF` | — |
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
- 正文禁止使用品牌蓝 #0091FF（对白对比度仅 3.23:1），蓝色只用于按钮底、图标与路线。
- 导航主面板读数可以放大到 28px，但仅限数字，不用于中文短语。

## 4. Component Stylings

### 搜索框浮层 Search Bar Overlay

地图优先布局的顶部固定浮层：白色圆角容器压在地图上，含起终点输入与交换按钮。官方未公开任何尺寸，圆角与高度均为推荐值。

| 状态 | 表现 |
|---|---|
| default | 白底 #FFFFFF 容器，内含占位符文字 16px #999999；圆角与高度官方未公开，推荐 8px / 44px |
| focus | 官方未公开，需人工复核（推荐：描边色切换为品牌蓝 #0091FF） |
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

- 只有上边两角带圆角（12px），下边贴屏幕底边。
- 拖拽把手 36×4px 居中，颜色用最浅的分割线色。
- POI 行之间用 1px 分割线而不是卡片间距，因为列表密度高。

### 导航主按钮 Primary Nav Button

品牌蓝的主用武之地：路线规划页的「开始导航」、底部导航栏的选中项。

| 状态 | 表现 |
|---|---|
| default | 背景 #0091FF，文字 #FFFFFF 16px / 600，高度 48px，圆角 24px（全圆角，推荐值） |
| hover | 官方未公开，需人工复核（推荐：背景提亮至 #2AA3FF） |
| active / pressed | 官方未公开，需人工复核（推荐：背景压暗至 #0077D9） |
| disabled | 官方未公开，需人工复核（推荐：背景 #F2F3F5，文字 #999999） |

```css
.nav-btn{
  height:48px;padding:0 24px;border:0;border-radius:24px;
  background:#0091FF;color:#FFFFFF;
  font-size:16px;font-weight:600;line-height:1;
  display:inline-flex;align-items:center;justify-content:center;
}
.nav-btn[disabled]{background:#F2F3F5;color:#999999}
```

- 品牌蓝对白对比度 3.23:1，16px / 600 加粗刚好达标；因此按钮文字必须 ≥16px 或 14px 加粗。
- 导航按钮建议全圆角（24px），与地图上圆形定位点形成形状呼应。
- 整屏最多一个品牌蓝实心按钮，避免蓝色失去方向语义。

### 地图控件组 Map Controls

定位按钮与缩放按钮组，固定在地图右侧中部或右下角，是浮层里最小的一类容器。

| 状态 | 表现 |
|---|---|
| default | 白底 #FFFFFF 圆形或方形容器 40×40px（推荐值），图标 #666666，投影与搜索框同档 |
| locating（定位中） | 官方未公开，需人工复核（推荐：图标切换为品牌蓝 #0091FF 并加旋转动画） |
| located（已定位） | 官方未公开，需人工复核（推荐：图标保持品牌蓝 #0091FF） |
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
.map-ctrl .btn.is-active{color:#0091FF}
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

- AMapUI 组件库官方文档确认 SimpleMarker 支持 iconTheme（default / fresh / numv1 / numv2）与 iconStyle（red / black 等内置样式）。
- 标注文字必须带白色描边或半透明底，否则压在路网上不可读。
- 信息窗体底部三角与容器同色，指向标注点锚点。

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

## 7. Do's and Don'ts

### Do

- ✅ 让地图画布占满 100% 视口，所有 UI 以 position:absolute 浮层叠加，不把地图装进卡片。
- ✅ 把品牌蓝 #0091FF 严格限制在导航语义上：路线线条、定位点、导航按钮、选中态。
- ✅ 正文文字用 #1A1A1A 深色而非品牌蓝——品牌蓝对白对比度仅 3.23:1，不满足正文标准。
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
- ❌ 不要用品牌蓝写正文或长段落文字，对比度不达标且会破坏蓝色方向语义。
- ❌ 不要在整屏同时出现两个以上品牌蓝实心按钮，蓝色会失去「当前激活」的意义。
- ❌ 不要让底部抽屉遮挡地图控件组，控件必须始终可点。
- ❌ 不要给地图图层加 box-shadow，图层层级只能靠 stylers 的 color / opacity / weight。
- ❌ 不要用 8px 以下的圆角做浮层容器——浮层需要明显区别于地图上密集的路网线条。
- ❌ 不要在地图上直接放无描边的浅色文字，路网会让它完全不可读。
- ❌ 不要在低 zoom 级别平铺全部标注点，标注密度必须随 zoom 聚合。
- ❌ 不要自定义底图样式后又忘记同步深色模式，UI 变深而底图仍是 normal 会割裂。
- ❌ 不要用固定高度的底部抽屉，必须支持拖拽三档。
- ❌ 不要在搜索框内使用小于 16px 的字号。
- ❌ 不要把官方样式 ID（normal / dark / light / whitesmoke / fresh / grey / graffiti / macaron / blue / darkblue / wine）写成自定义 ID，官方样式必须带 amap://styles/ 前缀。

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
--primary: #0091FF;   /* 高德蓝 / 导航与选中态（第三方，需人工复核） */
--primary-press: #0077D9;   /* 主按钮按下态（推导值） */
--primary-tint: #E6F4FF;   /* 选中背景浅底（推导值） */
--on-primary: #FFFFFF;   /* 主色上的文字 */
--surface: #FFFFFF;   /* 浮层容器（推导值） */
--text-1: #1A1A1A;   /* POI 名称与正文（推导值） */
--text-2: #666666;   /* 地址与距离（推导值） */
--text-3: #999999;   /* 占位符（推导值） */
--line: #E5E5E5;   /* 浮层分割线（推导值） */
--fill: #F2F3F5;   /* 次级填充（推导值） */
--elev-1: 0 2px 8px rgba(0,0,0,0.12);   /* 浮层控件投影（推导值） */
--elev-2: 0 -2px 12px rgba(0,0,0,0.12);   /* 底部抽屉投影（推导值） */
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
height:48px;padding:0 24px;border-radius:24px;border:0;background:#0091FF;color:#FFFFFF;font-size:16px;font-weight:600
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
3. 做高德的 POI 结果行：左侧图标，右侧两段文字加一个右对齐距离。名称 16px / 500 / 行高 22px / 颜色 #1A1A1A；地址 13px / 400 / 行高 18px / 颜色 #666666；距离 13px 右对齐并使用数字专用字体栈保证纵向对齐。选中态用 #E6F4FF 浅蓝背景而不是蓝色文字，因为品牌蓝 #0091FF 对白对比度仅 3.23:1，不适合做正文色。
4. 做高德的导航主按钮与地图控件：导航主按钮高 48px、全圆角 24px、背景 #0091FF、文字 #FFFFFF 16px / 600（加粗是为了满足 3.23:1 对比度下限）。地图控件按钮 40×40px 圆形白底 #FFFFFF，图标 #666666，投影 0 2px 8px rgba(0,0,0,0.12)，激活态图标换成 #0091FF。整屏最多一个品牌蓝实心按钮，蓝色只表示「当前激活的导航状态」。
5. 做高德的地图标注与信息窗体：标注点下方文字 11px / 500 / #1A1A1A，必须加白色描边 text-shadow:0 0 2px #FFFFFF 重复三次，保证压在路网上可读。信息窗体白底 #FFFFFF、8px 圆角、内边距 8px 12px、投影 0 2px 8px rgba(0,0,0,0.16)，内含名称 14px #1A1A1A 与地址 12px #666666，底部带指向标注点的同色三角。深色场景把底图样式 ID 换成 amap://styles/darkblue，浮层换成 #1F1F1F。

### 需人工复核项

- 品牌蓝 #0091FF —— 来自第三方品牌色库 color5.com，**第三方来源，非官方，需人工复核**。已实际抓取官方来源 https://lbs.amap.com/api/javascript-api/reference/map/#MapOption （HTTP 200）、https://lbs.amap.com/api/javascript-api/guide/map/map-style （HTTP 200）、https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style （HTTP 200）、https://www.amap.com/ （HTTP 200）：官方文档只公开地图样式 ID 与自定义样式 JSON 机制，不含任何 UI 色值；官网首页为 base64 内联图片与 JS 渲染，未暴露可解析的 CSS 变量。来源：https://www.color5.com/color-system/brand-color/50781.html
- 品牌蓝 #0085FE —— 来自第三方品牌资产库 brandfetch.com，**第三方来源，非官方，需人工复核**。与 #0091FF 并存，说明第三方之间对「高德蓝」取值不一致。来源：https://brandfetch.com/amap.com
- 品牌蓝 #0277CE —— 来自第三方 logo 库 logo.dev，**第三方来源，非官方，需人工复核**。三个第三方取值互不相同，品牌色需人工以官方 VI 手册为准。来源：https://www.logo.dev/search/brands/amap.com
- 辅色 #B4ECAF 与中性色 #4D4D4D —— 来自第三方品牌资产库 brandfetch.com，**第三方来源，非官方，需人工复核**。#B4ECAF 推测对应地图绿地图层，但官方未确认。来源：https://brandfetch.com/amap.com
- 全部 11 个地图样式主题的具体色值 —— 官方 JS API v2.0 文档明文给出样式 ID 名称（normal / dark / light / whitesmoke / fresh / grey / graffiti / macaron / blue / darkblue / wine），本次实际抓到，但官方以图片展示各样式效果，未给出任何 hex。样式 ID 可确认为官方一手数据，色值需人工复核。来源：https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style
- 浮层表面色 #FFFFFF、文字色 #1A1A1A / #666666 / #999999、分割线 #E5E5E5、填充色 #F2F3F5 —— 官方完全未公开 UI 表面 token，本文档全部为按工具型地图 App 惯例推导的推荐值，需人工复核。已尝试来源：https://lbs.amap.com/api/javascript-api/reference/map/#MapOption
- 全部圆角 token（浮层 8px / 抽屉 12px / 按钮 24px / 气泡 8px）—— 官方未公开任何圆角数值，本文档均为推荐值，需人工复核。已尝试来源：https://lbs.amap.com/api/javascript-api/reference/map/#MapOption
- 全部阴影 token（0 2px 8px rgba(0,0,0,0.12) / 0 -2px 12px rgba(0,0,0,0.12) / 0 2px 8px rgba(0,0,0,0.16)）—— 官方未公开任何阴影数值，本文档均为推荐值，需人工复核。已尝试来源：https://lbs.amap.com/api/javascript-api/reference/map/#MapOption
- 全部字阶（16/14/13/12/11/20/18/22/28px）与字重 —— 官方未公开任何排版 token；本次抓取 https://www.amap.com/ 未暴露可解析的 font-family 声明。本文档字阶与字体栈均为推荐值，需人工复核。
- 全部间距 token（12px 边缘 / 8px 控件 / 12px·16px 行内边距 / 36×4px 把手 / 80px 抽屉收起）—— 官方未公开，本文档均为推荐值，需人工复核。
- 响应式断点（<768px / ≥768px / ≥1024px）—— 官方未公开任何断点；本文档为推导值，非官方，需人工复核。已尝试来源：https://lbs.amap.com/api/javascript-api/reference/map/#MapOption
- 路况三色 #00B578 / #FF9D00 / #F53F3F —— 官方未公开实时路况图层色值，本文档为按通用路况语义推导的推荐值，需人工复核。
- 导航偏航 / 超速警示色、路线线条默认色 —— 官方自定义样式 JSON 支持 stylers.color 设置，但未给出默认导航路线色值，需人工复核。来源：https://lbs.amap.com/api/javascript-api/guide/map/map-style
- 深色模式全部 UI 色值（#1F1F1F / #EDEDED / #A6A6A6 / #737373 / #333333 / #2AA3FF）—— **深色模式为推导值，非官方，需人工复核**。官方仅提供深色底图样式 ID（amap://styles/dark 幻影黑、amap://styles/darkblue 极夜蓝），这些是地图图层主题而非 UI 表面色。来源：https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style
- 品牌蓝 #0091FF 对白对比度 3.23:1 —— 该数值来自第三方品牌色库 color5.com 的对比度分析，**第三方来源，非官方，需人工复核**；本文档据此得出「正文不得使用品牌蓝」的结论。来源：https://www.color5.com/color-system/brand-color/50781.html
- AMapUI SimpleMarker 的 iconTheme（default / fresh / numv1 / numv2）与 iconStyle 内置样式 —— 来自高德官方 AMapUI 组件库文档，可确认为官方一手数据；但各主题的具体色值官方未以文本给出，需人工复核。来源：https://lbs.amap.com/api/amap-ui/reference-amap-ui/overlay/simplemarker

### 来源

- https://lbs.amap.com/api/javascript-api/reference/map/#MapOption
- https://lbs.amap.com/api/javascript-api/guide/map/map-style
- https://lbs.amap.com/api/javascript-api-v2/guide/map/map-style
- https://www.amap.com/
- https://lbs.amap.com/api/amap-ui/reference-amap-ui/overlay/simplemarker
- https://www.color5.com/color-system/brand-color/50781.html
- https://brandfetch.com/amap.com
- https://www.logo.dev/search/brands/amap.com
