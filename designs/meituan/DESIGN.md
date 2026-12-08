# 美团 DESIGN.md

> 明黄 #FFD100 配黑字 #111925：街头效率感，一次点击解决一顿饭

> 目录：`designs/meituan/` · 分类：电商与本地生活

## 1. Visual Theme & Atmosphere

美团的界面是一张外卖小票，不是画册。它服务的是「我现在饿，30 分钟内要吃上」这个场景，所以整个系统的时间预算是以秒计的：搜索框、定位、品类金刚区、商家列表、送达时间，每一屏都必须让用户最快做出「点哪家」的决定。视觉上不追求高级感，追求**可扫读**——黄底黑字是全站对比度最高的组合，被用来标记「可以点的」。

配色策略是「明黄 + 深墨 + 极少量功能色」。官方 CSS 中 `#FFD100` 出现 12 次、`#111925` 出现 5 次，黄色是全站唯一的主强调色。值得注意的是美团同时存在**两个黄**：`#FFD100`（主色，用于背景与品牌）与 `#FFC300`（CSS 中以 `.text-[#FFC300]` 形式出现，用于文字）——官方用它们区分「黄底」和「黄字」两种场景。深墨不是纯黑而是 `#111925`（带冷蓝倾向的近黑），这让黄底上的文字比纯黑更柔和。状态色则直接复用了 antd-mobile 的 token：warning `#FF8F1F`、danger `#FF3141`、success `#00B578` 都在美团官网 CSS 里原样出现，说明官网前端复用了 antd-mobile 主题体系。

形态语言是「小圆角 + 极轻阴影」。圆角集中在 `6px`（5 次）、`8px`（4 次）、`4px`（3 次）、`3px`（4 次）四档——这是三个品牌里圆角最克制的之一，接近直角。阴影也只有两档：`0 4px 12px 0 rgba(0,0,0,.1)` 与 `0 4px 10px 0 rgba(0,0,0,.08)`，另有特色的黄色 focus ring `0 0 0 2px rgba(255,209,0,.15)`。美团不做浮起感，它做的是「贴地」——卡片就是卡片，不需要飘起来。底部操作栏的阴影方向是负 Y 偏移（投影向上），因为光从上方来。

排版是 rem 与 px 混用。官方 CSS 中 `font-size:.875rem`（13 次）、`1rem`（11 次）、`.75rem`（8 次）与 `16px`（7 次）、`14px`（7 次）、`18px`（6 次）并存。字体族以 `PingFang SC` 为主，但有两个关键例外：标题用自研的 `MTTiJ` / `MTTiF` 字体（美团自研拉丁/数字字体），以及官方把 **Ant Design Mobile 的状态色 token 直接搬了进来**——`--adm-color-warning:#ff8f1f`、`--adm-color-danger:#ff3141`、`--adm-color-success:#00b578` 都在美团官网 CSS 里原样出现，说明美团官网前端复用 antd-mobile 主题。字体栈里还包含 `Source Han Sans CN`（思源黑体），这是美团与淘宝、拼多多都不同的一点，也是它在无 PingFang 的 Linux / Android 环境下保持中文一致性的回退方案。官网 Hero 字号可达 52px 与 64px，但这两档在 App 内不使用。

**关键词：** 明黄主色 / 黑字高对比 / 街头效率感 / 小圆角 / 极轻阴影 / 可扫读 / MTTiJ 自研字体

**情绪：** 高效 / 直接 / 街头感 / 可靠 / 烟火气

**信息密度：** 中高。首页首屏容纳 15~25 个可点击元素：定位 + 搜索框 + 8~10 个品类金刚区图标 + 2~3 张横幅 + 3~4 个商家卡。商家卡内含 4~6 行信息（店名、评分、月售、配送费、送达时间、距离）。

**设计哲学：**

- 黄底配黑字。`#FFD100` 底 + `#111925` 字是全站对比度最高的组合，只用在真正要用户点的地方。
- 两个黄分场景：`#FFD100` 做背景，`#FFC300` 做文字。不要混用。
- 深墨不是纯黑。`#111925` 带冷蓝倾向，在黄底上比 `#000` 更柔和。
- 圆角保持小。`6px` 是主档位，不要超过 `8px`——美团的效率感来自贴地而不是浮起。
- 阴影极轻。最高只到 `0 4px 12px 0 rgba(0,0,0,.1)`，不要做双层投影。
- 状态色直接用 antd-mobile token：warning `#FF8F1F`、danger `#FF3141`、success `#00B578`——这是官方做法，不要自己发明。

**Key Characteristics:**

- 主色明黄 `#FFD100`（CSS 中 12 次），用于背景、品牌、主 CTA
- 文字黄 `#FFC300`（以 `.text-[#FFC300]` 形式声明），用于黄色文字场景
- 深墨 `#111925`（5 次），带冷蓝倾向的近黑，黄底上的文字色
- 次墨 `#343B45`、弱化 `#95989E`，构成三级文字
- 描边 `#E7E8E9`（6 次），美团的分割线主力
- 圆角四档：`6px`（5 次）/ `8px`（4 次）/ `3px`（4 次）/ `4px`（3 次）
- 阴影两档：`0 4px 12px 0 rgba(0,0,0,.1)` 与 `0 4px 10px 0 rgba(0,0,0,.08)`
- 黄色 focus ring `0 0 0 2px rgba(255,209,0,.15)`，是美团独有的焦点样式
- 自研标题字体 `MTTiJ` / `MTTiF`，正文字体 `PingFang SC`
- 状态色直接复用 antd-mobile：warning `#FF8F1F`、danger `#FF3141`、success `#00B578`
- 信息蓝 `#166FF7` / `#197FFE`，是美团唯一的非黄非黑主色

## 2. Color Palette & Roles

全部色值取自美团官网 `https://www.meituan.com` 线上生产环境的官方 CSS（`s3plus.meituan.net` 为美团官方静态资源域）。本次复核新增三个官方 CSS 文件（`a08b97a674bb24b3.css` / `80a228e99994b2b0.css` / `e3d5eba980b5d2b6.css`）与 `https://i.meituan.com` 的内联 CSS。**关键结论**：官网 CSS 的 `:root` 中 `--adm-color-primary` 被美团覆盖为 `#ffd100`（antd-mobile 默认是 `#1677ff`），而 `--adm-color-success/warning/danger` 与 antd-mobile 默认值**完全一致**（`#00b578` / `#ff8f1f` / `#ff3141`）——因此这三个状态色是**第三方库默认值经官方 CSS 携带**，不是美团品牌自定义值。`--adm-radius-s` 被美团从 antd 默认 `4px` 覆盖为 `6px`，`--adm-radius-m:8px`、`--adm-radius-l:12px` 与 antd 默认一致。**深色模式：官网 CSS 中不存在 dark 媒体查询或深色 token；`tech.meituan.com` 的 `[data-theme=dark]` 属于 VitePress 博客主题，不是美团产品 token，因此本文深色列全部为推导值。**

### 品牌与主色 Brand & Primary

美团有**两个官方黄**，按「做背景」还是「做文字」分工。选错是最常见的生成失误。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Primary Yellow / 背景黄 | `#FFD100` | **官方主色**。主 CTA 背景、品牌标识、强调区块底色、选中态。CSS 中出现 12 次（`.bg-[#FFD100]`、`.border-[#FFD100]`），HTML 中 SVG `fill="#FFD100"` 多次 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Text Yellow / 文字黄 | `#FFC300` | 黄色**文字**专用。CSS 中以 `.text-[#FFC300]` 声明。**不要用它做背景**——黄底黄字不可读 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Yellow Pressed | `#D99100` | 主色深阶。CSS 中声明为 `.active:bg-[#d99100]:active`——**这是官方明确的按压态，语义已确认** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Yellow Hover | `#FFE366` | 主色浅阶。CSS 中声明为 `.hover:bg-[#ffe366]:hover`——**这是官方明确的 hover 态，语义已确认** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Yellow Alt | `#FFDD00` | 另一个黄变体。CSS 中以 `.bg-[#ffdd00]` 声明。角色未确认，**需人工复核** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Yellow Alt 2 | `#FFD12A` | 黄变体。CSS 中以 `.bg-[#FFD12A]` 声明。角色未确认，**需人工复核** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Yellow Tint | `#FFFBE6` | 黄极浅底（CSS 中 `background-color:#fffbe6`）。用于黄色提示区、选中背景 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Yellow Tint 2 | `#FFF8CC` | 黄浅底第二档（CSS 中 `background-color:#fff8cc`） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Yellow Ring | `rgba(255,209,0,.15)` | 黄色 focus ring。CSS 中 `box-shadow:0 0 0 2px rgba(255,209,0,.15)!important`（3 次）与不带 `!important` 的版本（1 次）。**美团独有的焦点样式** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Yellow Alt 3 | `#FFA100` | 黄变体。`/technology` 页官方 CSS `a08b97a674bb24b3.css` 中出现。角色未确认，**需人工复核** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/a08b97a674bb24b3.css) |

### 文字与深色 Text & Ink

美团的「黑」是 `#111925`，带冷蓝倾向。这让它在黄底上比纯黑更柔和，也让白底上的正文显得更克制。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Ink / 深墨 | `#111925` | **主文字与深色底**。标题、正文、黄底上的文字。CSS 中 5 次（`.text-[#111925]`、`.text-[#111925a6]`），HTML 中 SVG `fill="#111925"` 多次。**不是纯黑** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Ink Alpha | `#111925A6` | 深墨 65% 透明版。CSS 中以 `.text-[#111925a6]` 声明。用于次级文字 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Ink 2 | `#343B45` | 次级深墨（CSS 中 `color:#343b45`）。用于副标题、商家信息 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Ink Weak | `#95989E` | 弱化文字（CSS 中以 `.text-[#95989e]` 声明）。用于月售、距离、辅助说明 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| White | `#FFFFFF` | 页面与卡片表面、黄色主色上的反白文字。CSS 中 1 次，HTML 中 6 次 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Pure Black | `#000000` | HTML 中出现 14 次，但**主要用于 SVG 图标与遮罩**，不是文字色。CSS 中未作为文字色声明 | [来源](https://www.meituan.com/) |

### 背景与线条 Background & Line

美团的分割线主力是 `#E7E8E9`（6 次）。背景有四档极浅灰，用于区分页面 / 区块 / 卡片内侧。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Line / 描边 | `#E7E8E9` | **描边与分割线主力**。CSS 中 6 次（`.md:bg-[#e7e8e9]`、`border-color:#e7e8e9`） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Line 2 | `#EBEBEB` | 分割线第二档（CSS 中 1 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Line 3 | `#E5E5E5` | 分割线第三档（CSS 中 1 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Line 4 | `#E8E8EA` | 分割线第四档（CSS 中 1 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Bg 1 | `#F7F8F9` | 页面底色（CSS 中 `.bg-[#F7F8F9]` 与 `.bg-[#f7f8f9]` 各 1 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Bg 2 | `#F5F5F5` | 填充块底（CSS 中 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Bg 3 | `#FAFAFA` | 最浅底（CSS 中 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Bg 4 | `#F3F3F4` | 填充底（CSS 中 1 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Bg 5 | `#F6F7F8` | 填充底（CSS 中 1 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Bg 6 | `#F1F1F1` | 填充底（CSS 中 1 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |

### 状态与功能色 Semantic（部分直接复用 antd-mobile token）

**本次复核修正**：官网 CSS 中 `--adm-color-warning:#ff8f1f`、`--adm-color-danger:#ff3141`、`--adm-color-success:#00b578` 与 antd-mobile 上游默认值**逐字相同**（已抓取上游 theme-default.less 比对）。因此这三个值应归类为「**第三方库默认值，经官方 CSS 携带**」，不能当作美团品牌自定义状态色。唯一被美团覆盖的是 `--adm-color-primary:#ffd100`（antd 默认 `#1677ff`）。美团产品内是否真的用这三个值做状态色**未确认，需人工复核**。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Warning | `#FF8F1F` | `--adm-color-warning`（antd-mobile token，美团官网 CSS 原样包含）。警告状态 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Danger | `#FF3141` | `--adm-color-danger`。错误/危险状态 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Success | `#00B578` | `--adm-color-success`。成功状态 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Info Blue | `#166FF7` | 信息蓝（CSS 中 `color:#166ff7`，同时是 tailwind `--tw-ring-color:rgba(22,111,247,.5)`）。链接、focus ring 蓝 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Info Blue 2 | `#197FFE` | 信息蓝变体（CSS 中 `.bg-[#197FFE]`）。角色未确认，**需人工复核** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Green | `#26C445` | 绿（HTML 中 SVG `fill="#26C445"`）。与 antd 的 `#00B578` 不同，角色未确认，**需人工复核** | [来源](https://www.meituan.com/) |
| Red | `#E71F19` | 红（HTML 中 SVG `fill="#E71F19"`）。角色未确认，**需人工复核** | [来源](https://www.meituan.com/) |
| Orange | `#FF6633` | 橙（HTML 中 SVG `fill="#FF6633"`）。角色未确认，**需人工复核** | [来源](https://www.meituan.com/) |
| Amber | `#F5AA15` | 琥珀（HTML 中 SVG `fill="#F5AA15"` 2 次）。角色未确认，**需人工复核** | [来源](https://www.meituan.com/) |
| Amber 2 | `#FD9219` | 琥珀变体（HTML 中 1 次）。角色未确认，**需人工复核** | [来源](https://www.meituan.com/) |

### 官方 Alpha 文本与遮罩（官方 CSS 实测）

官网 CSS 中美团定义了一整套基于深墨 `#111925` 的 alpha 文本/描边阶梯与黑色遮罩，以下全部为官方一手值。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Ink 35 | `rgba(17,25,37,0.35)` | 页脚弱化文字。官方 `.jv p{color:rgba(17,25,37,.35)}`、`.jw{color:rgba(17,25,37,.35)}`、`.text-black-35` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Ink 45 | `rgba(17,25,37,0.45)` | 图片备注 / 次级说明。官方 `.mt-image-remark{color:rgba(17,25,37,.45)}`、`.lk{color:rgba(17,25,37,.45)}`、`.border-[rgba(17,25,37,0.45)]` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Ink 60 | `rgba(17,25,37,0.6)` | 次级文字。官方 `.text-black\/60{color:rgba(17,25,37,.6)}`（注意 `.text-black-60` 用的是 `rgba(15,25,37,.6)`，官方存在 17/15 两套基色，需人工复核） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Ink 65 | `rgba(17,25,37,0.65)` | 引用块文字。官方 `.mt-rich-editor-view blockquote{color:rgba(17,25,37,.65)}`。**本文原「蒙层色 rgba(17,25,37,.65)」的推断得到官方印证：该值确实是官方声明值，但用途是引用块文字而非蒙层** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Ink 6 / 描边 | `rgba(17,25,37,0.06)` | 细分割线。官方 `.mn{border-bottom:1px solid rgba(17,25,37,.06)}`、`.border-black-6` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Ink 20 / 描边 | `rgba(17,25,37,0.2)` | 常规描边。官方 `.border-black-20{border-color:rgba(17,25,37,.2)}`（desktop 端 6 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Overlay Black 85 | `rgba(0,0,0,0.85)` | **全屏遮罩**。官方 `.S{backdrop-filter:blur(3px);background:rgba(0,0,0,.85)}`（fixed、z-index 10001）。本文原「蒙层色」推导值 `rgba(17,25,37,.65)` 与官方遮罩不一致，**已按官方补充此项** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Overlay Black 50 | `rgba(0,0,0,0.5)` | 抽屉遮罩 / 视频播放按钮底。官方 `.kP{background-color:rgba(0,0,0,.5)}`、`.vjs-big-play-button{backdrop-filter:blur(5px);background:rgba(0,0,0,.35)}` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Header Blur White 85 | `hsla(0,0%,100%,0.85)` | 吸顶导航毛玻璃底。官方 `@media (min-width:1024px){.header-light>.iM{background-color:hsla(0,0%,100%,.85)}}`（配 `backdrop-filter:blur(28px)`） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Header Dark 85 | `rgba(16,11,0,0.85)` | 深色导航毛玻璃底。官方 `.header-dark>.iM{background-color:rgba(16,11,0,.85)}` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| On-Dark Text 65 | `hsla(0,0%,100%,0.65)` | 深色区块次级文字。官方 `--dark-text-color:hsla(0,0%,100%,.65)`、`.text-white-65` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| On-Dark Text 45 | `hsla(0,0%,100%,0.45)` | 深色区块弱化文字。官方 `.jf .jv a{color:hsla(0,0%,100%,.45)}`、`.la{color:hsla(0,0%,100%,.45)}` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| On-Dark Border 10 | `hsla(0,0%,100%,0.1)` | 深色区块描边。官方 `--dark-border-color:hsla(0,0%,100%,.1)` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Body Bg | `#F3F3F3` | 页面 body 背景。官方 `body{background-color:#f3f3f3;color:#111925}`。**注意与 `.bg-[#F7F8F9]` 并存，官方两套底色** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Section Bg | `#F3F3F4` | 区块背景。官方 `.je{background-color:#f3f3f4}`（`.je.jf` 为 `#000`） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Gray 30 | `#B8BABE` | 弱化文字。官方 `.text-gray-30{color:rgb(184 186 190)}`、`.jA{color:rgb(184 186 190)}` | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Gray Num | `#656A72` | 深色导航数字。官方 `.mz{color:rgb(101 106 114)}`（desktop） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |

### 深色模式（Dark Mode）

**本次复核确认：美团官网 CSS 中不存在深色模式**。已逐个检索 5 个官方 CSS 文件（668dfb85b065198e / 55bc25df599c39da / a08b97a674bb24b3 / 80a228e99994b2b0 / e3d5eba980b5d2b6），`prefers-color-scheme` 与 `[data-theme=dark]` 命中数均为 0。`tech.meituan.com/assets/style-BA0FsBoQ.css` 中确实有 `[data-theme=dark]{--vp-c-bg:#1b1b1f;--vp-c-text:rgb(235 235 245 / 86%)...}`，但那是 **VitePress 博客主题**的深色变量（`--vp-*` 命名空间），**不是美团产品 design token，不能采用**。下表深色列**全部为推导值，非官方，需人工复核**。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| Surface | `#FFFFFF` | `#1A2028` | — |
| Canvas | `#F7F8F9` | `#111925` | — |
| Ink / 主文字 | `#111925` | `#F7F8F9` | — |
| Ink 2 | `#343B45` | `#B8BEC6` | — |
| Ink Weak | `#95989E` | `#6E7681` | — |
| Primary Yellow | `#FFD100` | `#FFD100` | — |
| Yellow Tint | `#FFFBE6` | `rgba(255,209,0,.14)` | — |
| Line | `#E7E8E9` | `#2A323C` | — |
| Info Blue | `#166FF7` | `#4A94FF` | — |

## 3. Typography Rules

### 字体族

```css
font-family: PingFang SC, Microsoft YaHei UI, Microsoft YaHei, Source Han Sans CN, Helvetica Neue, Helvetica, Arial, sans-serif;
```

数字专用字体族：

```css
font-family: MTTiJ, PingFang SC, Microsoft YaHei UI, Microsoft YaHei, Source Han Sans CN, sans-serif;
```

官方 CSS 声明了多套字体栈。**正文主力**是 `PingFang SC,Microsoft YaHei UI,Microsoft YaHei,Source Han Sans CN,sans-serif,Helvetica Neue,Helvetica,Arial`（2 次）。**标题/数字用美团自研字体**：`MTTiJ,PingFang SC,Microsoft YaHei UI,Microsoft YaHei,Source Han Sans CN` 与 `MTTiF,PingFang SC,...` 各 1 次——`MTTiJ` / `MTTiF` 是美团（Meituan Typeface）自研字体，必须带完整 fallback 链。另有 `PingFangSC-Regular`（3 次，@font-face 别名）、`monospace`（1 次）以及一套完整的 tailwind 默认栈 `-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,Ubuntu,Helvetica Neue,Helvetica,Arial,Apple Color Emoji,Segoe UI Emoji,Noto Color Emoji`。**注意 `Source Han Sans CN`（思源黑体）出现在官方栈里**，这是美团与淘宝/拼多多都不同的一点。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| fs-10 | 10px | 需人工复核 | 需人工复核 | 角标 / 最小标签（CSS 中 `font-size:10px` 出现 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-12 | 12px | 400 | 18px | 辅助说明、月售、距离（CSS 中 `12px` 出现 3 次、`.75rem` 出现 8 次；`line-height:18px` 出现 3 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-13 | 13px | 400 | 需人工复核 | 次级正文（CSS 中 `13px` 出现 3 次、`13px!important` 出现 4 次、`.875rem` 出现 13 次——**`.875rem` 是最高频字号**） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-14 | 14px | 400 | 22px | **主正文**。商家名、商品名、列表项（CSS 中 `14px` 出现 7 次；`line-height:22px` 出现 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-16 | 16px | 500 | 24px | 区块标题、商家名强调（CSS 中 `16px` 出现 7 次、`1rem` 出现 11 次；`line-height:24px` 出现 5 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-18 | 18px | 500 | 28px | 小标题、价格整数（CSS 中 `18px` 出现 6 次、`1.125rem` 出现 4 次；`line-height:28px` 出现 4 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-20 | 20px | 600 | 需人工复核 | 页面标题（CSS 中 `20px` 出现 2 次、`1.25rem` 出现 4 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-24 | 24px | 600 | 需人工复核 | 大标题（CSS 中 `24px` 出现 2 次、`1.5rem` 出现 5 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-28 | 28px | 700 | 需人工复核 | 区块大标题（CSS 中 `28px` 出现 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-32 | 32px | 700 | 需人工复核 | 页面主标题（CSS 中 `32px` 出现 2 次、`2rem` 出现 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-36 | 36px | 700 | 需人工复核 | Hero 标题（CSS 中 `36px` 出现 2 次、`2.25rem` 出现 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-52 | 52px | 700 | 56px | 官网 Hero 大字（CSS 中 `52px` 出现 2 次；`line-height:56px` 出现 2 次）。**官网专用，App 内不使用** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| fs-64 | 64px | 700 | 72px | 官网 Hero 最大字（CSS 中 `4rem` 出现 2 次；`line-height:72px` 出现 2 次）。**官网专用** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| lh-115 | — | — | 1.15rem | 小字行高（CSS 中出现 2 次，配 `.875rem` / `.75rem`） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| lh-1375 | — | — | 1.375rem | 正文行高（CSS 中出现 4 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| lh-150 | — | — | 1.5rem | 大正文行高（CSS 中出现 3 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| weight-500 | — | 500 | — | **主力字重**。`font-weight:500` 出现 9 次 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| weight-400 | — | 400 | — | 常规字重（出现 6 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| weight-600 | — | 600 | — | 半粗字重（出现 3 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| weight-700 | — | 700 | — | 粗字重（出现 2 次），主要用于官网 Hero | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |

### 排版原则

- **rem 与 px 混用。** 官方 CSS 中 `.875rem`（13 次）/ `1rem`（11 次）/ `.75rem`（8 次）与 `16px`（7 次）/ `14px`（7 次）/ `18px`（6 次）并存——这是 Next.js + tailwind 项目常见的混合写法。写美团风格时，标题用 px、正文可用 rem。
- **`.875rem`（=14px）是最高频字号**（13 次），`1rem`（=16px）次之（11 次）。美团的正文基准是 14px。
- **500 是主力字重**（9 次），高于 400（6 次）。这让美团的正文比淘宝更「实」，可扫读性更好。
- **标题与数字用自研字体 `MTTiJ` / `MTTiF`**，正文用 `PingFang SC`。`MTTiJ` 必须带完整 fallback 链。
- **字体栈里包含 `Source Han Sans CN`（思源黑体）**——这是美团与淘宝/拼多多都不同的一点，说明美团在无 PingFang 的 Linux/Android 环境下回退到思源黑体。
- **App 内不使用 52px / 64px 字号。** 这两档只属于官网 Hero（配 `line-height:56px` / `72px`）。

## 4. Component Stylings

### 按钮 Button

美团按钮是**黄底黑字**——这是三个品牌里唯一用「深色字配亮色底」做主按钮的。对比度极高，是效率感的来源。

| 状态 | 表现 |
|---|---|
| primary default | 背景 `#FFD100`，文字 `#111925`（深墨，不是纯黑），圆角 `6px`，字号 16px / 字重 500 |
| primary hover | 背景 `#FFE366`。**官方明确声明**：CSS 中 `.hover:bg-[#ffe366]:hover`。语义已确认 |
| primary active | 背景 `#D99100`。**官方明确声明**：CSS 中 `.active:bg-[#d99100]:active`。语义已确认 |
| primary focus | `box-shadow: 0 0 0 2px rgba(255,209,0,.15)`。**官方明确声明**（带 `!important`，3 次）。美团独有的黄色 focus ring，不用蓝色 outline |
| primary disabled | 官方未公开 disabled 色值。推荐背景 `#F5F5F5`、文字 `#95989E`，**需人工复核** |
| secondary | 背景 `#FFFFFF`，边框 `1px solid #E7E8E9`，文字 `#111925`，圆角 `6px`。官方未声明次级按钮 token，此为按官方描边色推导，**需人工复核** |
| ink / 深色按钮 | 背景 `#111925`，文字 `#FFFFFF`，圆角 `6px`。用于与黄底形成反差的次级主操作 |

```css
.mt-btn-primary{
  background:#FFD100; color:#111925;
  border:0; border-radius:6px;
  height:44px; padding:0 20px;
  font-family:'PingFang SC','Microsoft YaHei UI','Microsoft YaHei','Source Han Sans CN',sans-serif;
  font-size:16px; font-weight:500; line-height:24px;
}
.mt-btn-primary:hover{ background:#FFE366; }   /* 官方确认 */
.mt-btn-primary:active{ background:#D99100; }  /* 官方确认 */
.mt-btn-primary:focus-visible{
  box-shadow:0 0 0 2px rgba(255,209,0,.15);   /* 官方确认 */
  outline:none;
}
.mt-btn-primary:disabled{ background:#F5F5F5; color:#95989E; cursor:not-allowed; }  /* 推断 */
.mt-btn-secondary{
  background:#FFFFFF; color:#111925;
  border:1px solid #E7E8E9; border-radius:6px;
}
.mt-btn-ink{ background:#111925; color:#FFFFFF; border:0; border-radius:6px; }
```

- **美团的 focus ring 是黄色的**（`rgba(255,209,0,.15)`），不是浏览器默认的蓝色 outline。这是美团独有的可访问性样式。
- **黄底必须配 `#111925` 深墨字，不要配白字**——白字在 `#FFD100` 上对比度不足 2:1，不可读。
- 按钮高度官方未在 token 层暴露，44px 为推荐值（触控下限），**需人工复核**。

### 商家卡片 Merchant Card

美团商家卡是全站最高频组件，承载「店名 / 评分 / 月售 / 配送费 / 送达时间 / 距离」六项决策信息。

| 状态 | 表现 |
|---|---|
| default | 背景 `#FFFFFF`，圆角 `8px`，无阴影；左侧 80×80px 商家图（圆角 `6px`），右侧信息区 |
| bordered | 边框 `1px solid #E7E8E9`（官方描边主力，CSS 中 6 次） |
| hover（PC） | 官方未公开卡片 hover token。推荐 `box-shadow: 0 4px 12px 0 rgba(0,0,0,.1)`（官方 CSS 中的实际阴影值，原始使用场景未确认为卡片 hover），**需人工复核** |
| 休息中 / 不可点 | 图片上叠 `rgba(17,25,37,.65)` 蒙层 + `#FFFFFF` 文字。蒙层色为推荐值，**需人工复核** |

```css
.mt-merchant{
  display:flex; gap:12px; padding:12px;
  background:#FFFFFF; border-radius:8px; box-shadow:none;
}
.mt-merchant--bordered{ border:1px solid #E7E8E9; }
.mt-merchant__img{ width:80px; height:80px; border-radius:6px; flex:none; object-fit:cover; }
.mt-merchant__body{ flex:1; min-width:0; }
.mt-merchant__name{ font-size:16px; font-weight:500; line-height:24px; color:#111925; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.mt-merchant__meta{ font-size:13px; color:#95989E; margin-top:4px; }
.mt-merchant__tags{ display:flex; gap:4px; margin-top:8px; }
.mt-merchant:hover{ box-shadow:0 4px 12px 0 rgba(0,0,0,.1); }  /* 推断 */
```

- 商家卡的信息层级固定六层：店名 → 评分 → 月售 → 配送费 → 送达时间 → 距离。
- **送达时间用黄色底标签强调**——它是用户做决策的最后一个关键变量。
- 卡片圆角 `8px`，商家图圆角 `6px`——图比卡小一档，这是官方圆角档位的常见用法。

### 搜索框 Search

美团搜索框是全站第一入口，白底 + `6px` 圆角 + 左侧定位 + 右侧搜索按钮。

| 状态 | 表现 |
|---|---|
| default | 背景 `#FFFFFF`，边框 `1px solid #E7E8E9`，圆角 `6px`，文字 `#111925`，占位符 `#95989E` |
| focus | 官方未公开 focus 边框色。推荐 `border-color: #FFD100` + `box-shadow: 0 0 0 2px rgba(255,209,0,.15)`（后者是官方确认的 focus ring 值），**边框色需人工复核** |
| with 按钮 | 右侧黄底黑字按钮 `background:#FFD100; color:#111925; border-radius:6px; font-size:14px; font-weight:500` |
| disabled | 官方未公开。推荐背景 `#F5F5F5`、文字 `#95989E`，**需人工复核** |

```css
.mt-search{
  display:flex; align-items:center;
  background:#FFFFFF; border:1px solid #E7E8E9; border-radius:6px;
  height:40px; padding-left:12px; overflow:hidden;
}
.mt-search__input{
  flex:1; border:0; outline:0; background:transparent;
  font-size:14px; line-height:22px; color:#111925;
}
.mt-search__input::placeholder{ color:#95989E; }
.mt-search__btn{
  height:32px; padding:0 16px;
  background:#FFD100; color:#111925; border:0; border-radius:6px;
  font-size:14px; font-weight:500;
}
.mt-search:focus-within{
  border-color:#FFD100;                              /* 推断，需人工复核 */
  box-shadow:0 0 0 2px rgba(255,209,0,.15);          /* 官方确认 */
}
```

- 搜索框圆角 `6px`（官方圆角主档位），不要用胶囊。
- 搜索框高度官方未公开 token，40px 为推荐值，**需人工复核**。

### 品类金刚区 Category Grid

美团的品类入口：8~10 个图标 + 文字，是首屏的第二决策层。

| 状态 | 表现 |
|---|---|
| default | 图标约 48×48px（圆角 `12px` 或圆形），文字 `12px` `#343B45`，每行 5 个 |
| active / 选中 | 图标底色 `#FFFBE6`（官方黄极浅底），文字 `#111925` 字重提到 500。**官方未声明金刚区选中态，此为推荐，需人工复核** |
| badge | 图标右上角红色角标 `#FF3141`（官方 danger token）+ `#FFFFFF` 文字，圆形，最小 16×16px |
| hover（PC） | 官方未公开。推荐图标底色 `#F7F8F9`，**需人工复核** |

```css
.mt-cat{ display:flex; flex-direction:column; align-items:center; gap:6px; }
.mt-cat__icon{ width:48px; height:48px; border-radius:12px; background:#F7F8F9; }
.mt-cat__label{ font-size:12px; line-height:18px; color:#343B45; }
.mt-cat.is-active .mt-cat__icon{ background:#FFFBE6; }
.mt-cat.is-active .mt-cat__label{ color:#111925; font-weight:500; }
.mt-cat__badge{
  position:absolute; top:-4px; right:-4px;
  min-width:16px; height:16px; border-radius:50%;
  background:#FF3141; color:#FFFFFF; font-size:10px; font-weight:500;
}
```

- 金刚区一行 5 个是美团的通行做法（首屏 8~10 个品类折成两行）。
- 图标底色用 `#F7F8F9`（官方页面底色），不要用纯白——纯白图标在白底上会失去边界。

### 标签与角标 Tags & Badges

美团的标签分三类：黄色促销标签、深墨信息标签、描边保障标签。

| 状态 | 表现 |
|---|---|
| promo / 黄色标签 | 背景 `#FFD100`，文字 `#111925`，圆角 `4px`，`padding: 2px 6px`，字号 12px / 字重 500 |
| tint / 黄浅底标签 | 背景 `#FFFBE6`（官方 `background-color:#fffbe6`），文字 `#111925`，圆角 `4px` |
| ink / 深墨标签 | 背景 `#111925`，文字 `#FFFFFF`，圆角 `4px`。用于「准时达」「品质商家」这类信任标签 |
| line / 描边标签 | 背景透明，边框 `1px solid #E7E8E9`，文字 `#343B45`，圆角 `4px`。用于配送费、起送价等中性信息 |
| numeric badge | 背景 `#FF3141`（官方 danger token），文字 `#FFFFFF`，圆角 `50%`，最小 16×16px，字号 10px |
| delivery time tag | 背景 `#FFD100`，文字 `#111925`，圆角 `4px`，字号 12px / 字重 500。用于「30 分钟送达」——**这是美团最关键的决策标签** |

```css
.mt-tag{ display:inline-flex; align-items:center; border-radius:4px; padding:2px 6px; font-size:12px; font-weight:500; line-height:18px; }
.mt-tag--promo{ background:#FFD100; color:#111925; }
.mt-tag--tint{ background:#FFFBE6; color:#111925; }
.mt-tag--ink{ background:#111925; color:#FFFFFF; }
.mt-tag--line{ background:transparent; color:#343B45; border:1px solid #E7E8E9; }
.mt-badge{ min-width:16px; height:16px; padding:0 4px; border-radius:50%; background:#FF3141; color:#FFFFFF; font-size:10px; font-weight:500; display:inline-flex; align-items:center; justify-content:center; }
```

- **黄色标签上的字必须是 `#111925`，绝不能是白字。** 白字在 `#FFD100` 上不可读。
- 标签圆角用 `4px`（官方圆角档位之一），比卡片的 `8px` 小一档。

### 底部操作栏 / Tab Bar

美团 App 的底部导航与结算栏。

| 状态 | 表现 |
|---|---|
| tab bar | 背景 `#FFFFFF`，上边线 `1px solid #E7E8E9`，高 50px；4~5 个 tab，图标 24px + 文字 10px；激活项 `#FFD100`（图标与文字）或 `#111925` |
| checkout bar | 背景 `#FFFFFF`，上边线 `1px solid #E7E8E9`，高 56px；左侧合计金额（`18px` / 700 / `#111925`）+ 配送费说明（`12px` `#95989E`）；右侧黄底黑字结算按钮 `background:#FFD100; color:#111925; border-radius:6px; height:40px` |
| disabled | 结算按钮不可点时背景 `#F5F5F5`、文字 `#95989E`。**推荐值，需人工复核** |

```css
.mt-tabbar{ display:flex; height:50px; background:#FFFFFF; border-top:1px solid #E7E8E9; }
.mt-tab{ flex:1; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:3px; font-size:10px; color:#95989E; }
.mt-tab.is-active{ color:#111925; }
.mt-tab.is-active .mt-tab__icon{ color:#FFD100; }
.mt-checkout{ display:flex; align-items:center; height:56px; padding:0 12px; background:#FFFFFF; border-top:1px solid #E7E8E9; }
.mt-checkout__total{ font-size:18px; font-weight:700; color:#111925; }
.mt-checkout__fee{ font-size:12px; color:#95989E; }
.mt-checkout__btn{ height:40px; padding:0 24px; background:#FFD100; color:#111925; border:0; border-radius:6px; font-size:16px; font-weight:500; }
```

- **激活 tab 的图标用 `#FFD100`，文字用 `#111925`**——黄字在白底上不可读，所以文字保持深墨。
- 结算栏高度 56px 为推荐值，官方未公开，**需人工复核**。

### 浮层 / 弹窗 Popover & Modal

美团的浮层是三个品牌里最轻的——单层淡影，贴地感强。

| 状态 | 表现 |
|---|---|
| popover | 背景 `#FFFFFF`，圆角 `8px`，阴影 `0 4px 12px 0 rgba(0,0,0,.1)`（官方 CSS 原文，3 次） |
| soft popover | 背景 `#FFFFFF`，圆角 `8px`，阴影 `0 4px 10px 0 rgba(0,0,0,.08)`（官方 CSS 原文，1 次）。更轻一档 |
| bottom bar（底部浮层） | 背景 `#FFFFFF`，上边线 `1px solid #E7E8E9`，阴影 `0 -2px 10px 0 rgba(0,0,0,.1)`（官方 CSS 原文，1 次——**注意这是负 Y 偏移的向上投影**） |
| focus ring | `box-shadow: 0 0 0 2px rgba(255,209,0,.15)`（官方 CSS 原文，带 `!important`）。用于所有可聚焦元素的黄色焦点环 |
| scrim | 官方未声明蒙层 token。推荐 `rgba(17,25,37,.65)`（复用深墨 `#111925` 的透明版），**需人工复核** |

```css
.mt-popover{
  background:#FFFFFF; border-radius:8px;
  box-shadow:0 4px 12px 0 rgba(0,0,0,.1);
}
.mt-popover--soft{
  background:#FFFFFF; border-radius:8px;
  box-shadow:0 4px 10px 0 rgba(0,0,0,.08);
}
.mt-bottombar{
  background:#FFFFFF; border-top:1px solid #E7E8E9;
  box-shadow:0 -2px 10px 0 rgba(0,0,0,.1);
}
.mt-focus-ring{ box-shadow:0 0 0 2px rgba(255,209,0,.15); outline:none; }
.mt-scrim{ background:rgba(17,25,37,.65); }  /* 推断，需人工复核 */
```

- **美团只有单层阴影，没有双层投影。** 这与淘宝的双层促销投影完全相反。
- **底部浮层的阴影是负 Y 偏移**（`0 -2px 10px 0`）——投影向上打，因为光从上方来。复刻时照抄这个方向。

## 5. Layout Principles

美团的布局是「决策优先」的信息架构。首屏从上到下固定为：定位 + 搜索框 → 品类金刚区（8~10 个）→ 横幅 → 商家列表。商家列表是全站主体，每张卡固定六项决策信息。这个结构不做视觉花样——用户打开 App 的 3 秒内必须能点进一家店。

官方 CSS 中 padding/margin 用 tailwind 的 rem 刻度（`.25rem` / `.375rem` / `.5rem` / `.75rem` / `1rem` / `1.5rem`）与 px 混用。圆角集中在 `6px` / `8px` / `4px` / `3px` 四档。以下间距为按官方 CSS 中出现的 padding/radius 量级归纳的推荐值，**官方未公开布局 token，需人工复核**。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| 2xs | `3px` | 最小圆角档位（官方 `border-radius:3px` 出现 4 次）。标签内最小 padding | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| xs | `4px` | 标签内 padding、图标与文字间距（官方 `border-radius:4px` 出现 3 次、`.25rem` 出现 3 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| sm | `6px` | **主圆角档位**。按钮、搜索框、商家图（官方 `border-radius:6px` 出现 5 次、`.375rem` 出现 3 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| md | `8px` | 卡片圆角、卡片内小间距（官方 `border-radius:8px` 出现 4 次、`.5rem` 出现 3 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| lg | `12px` | 卡片内 padding、商家图与信息区间距（官方 `.75rem` 出现 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| xl | `16px` | 区块内间距、列表项间距（官方 `1rem` 出现 11 次作为字号，`16px` 出现 7 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| 2xl | `24px` | 区块间距（官方 `1.5rem` 出现 5 次作为字号，`24px` 出现 2 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| section | `32px / 40px` | 页面级区块间距（官方 `2rem` 出现 2 次、`2.5rem` 出现 3 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |

### 栅格与容器

- 商家列表：单列，卡片高约 104px（80px 图 + 12px×2 padding），卡片间距 8px。**具体数值为推荐，官方未公开栅格 token，需人工复核**
- 品类金刚区：一行 5 个图标（首屏 8~10 个折成两行），图标 48px，文字 12px，间距 8px。
- 搜索框：通栏，外边距 12px，高 40px（推荐值）。
- 底部 tab 栏：4~5 个 tab，高 50px，图标 24px + 文字 10px。
- 结算栏：高 56px，左侧金额区自适应，右侧按钮固定宽。
- 商家卡内信息固定六层：店名 → 评分 → 月售 → 配送费 → 送达时间 → 距离，层间间距 4px。
- 官网（meituan.com）不是 App 栅格——它是 Next.js + tailwind 的营销站布局，Hero 字号可达 52px / 64px。

### 留白哲学

- 留白服务于扫读，不是服务于情绪。区块之间留 16~24px，让用户在快速滚动时能分辨「这是新的一组」。
- 商家卡内部 padding 固定 12px——六项信息必须在 104px 高度内全部可见。
- 黄色只用在真正需要决策的地方（主 CTA、送达时间、促销标签），不给留白装饰用。
- 页面底色 `#F7F8F9` 与卡片 `#FFFFFF` 的 2% 亮度差是主要分隔手段。
- 官网 Hero 允许大留白（配 52px / 64px 大字），但 App 内不做——App 是决策工具，不是品牌画册。

## 6. Depth & Elevation

美团的深度系统是**三个品牌里最轻的**。官方 CSS 中实质性阴影声明只有四条：`0 4px 12px 0 rgba(0,0,0,.1)`（3 次）、`0 4px 10px 0 rgba(0,0,0,.08)`（1 次）、`0 -2px 10px 0 rgba(0,0,0,.1)`（1 次，负 Y 偏移）、以及黄色 focus ring `0 0 0 2px rgba(255,209,0,.15)`（3 次 + 1 次无 `!important`）。没有任何双层投影，没有大范围扩散。

这个选择与美团的产品定位一致：它做的是「贴地」而不是「浮起」。卡片就是卡片，躺在列表里；只有弹层和底部栏才抬起一点。值得注意的是美团的 focus ring 用的是**品牌黄而不是通用蓝**——这是把品牌色带进可访问性样式的做法，在三个品牌里是独有的。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat (0) | `none` | 默认——商家卡、标签、按钮、列表项、品类图标 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Hairline | `border: 1px solid #E7E8E9` | 列表分割、输入框边框、卡片描边。替代阴影的主要分隔手段（`#E7E8E9` 出现 6 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Soft (1) | `0 4px 10px 0 rgba(0,0,0,.08)` | 轻浮层、气泡。官方 CSS 原文 | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Popover (2) | `0 4px 12px 0 rgba(0,0,0,.1)` | 标准浮层、下拉、弹窗。官方 CSS 原文，最常用一档（3 次） | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Bottom Bar | `0 -2px 10px 0 rgba(0,0,0,.1)` | 底部操作栏 / 结算栏。**负 Y 偏移，投影向上** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Focus Ring | `0 0 0 2px rgba(255,209,0,.15)` | 所有可聚焦元素的黄色焦点环。官方 CSS 原文（带 `!important`），**美团独有** | [来源](https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css) |
| Scrim | `rgba(17,25,37,.65)` | 弹窗蒙层。复用深墨 `#111925` 透明版，**推荐值，需人工复核** | — |

## 7. Do's and Don'ts

### Do

- ✅ 黄底配黑字：背景 `#FFD100` + 文字 `#111925`。这是美团对比度最高的组合，只用在真正要用户点的地方。
- ✅ 两个黄分场景：`#FFD100` 做背景，`#FFC300` 做文字。不要混用。
- ✅ 按钮 hover 用 `#FFE366`、active 用 `#D99100`——这两个是官方明确声明的值，直接照抄。
- ✅ 焦点环用黄色 `0 0 0 2px rgba(255,209,0,.15)`，不要用浏览器默认蓝色 outline。
- ✅ 深墨用 `#111925`（冷蓝近黑），次级用 `#343B45`，弱化用 `#95989E`。
- ✅ 圆角保持小：`6px` 是主档位（按钮/搜索框/商家图），`8px` 给卡片，`4px` 给标签，`3px` 给最小元素。
- ✅ 阴影只用单层，且最高只到 `0 4px 12px 0 rgba(0,0,0,.1)`。
- ✅ 状态色直接用 antd-mobile token：warning `#FF8F1F`、danger `#FF3141`、success `#00B578`。
- ✅ 标题与数字用 `MTTiJ` / `MTTiF`（带完整 fallback），正文用 `PingFang SC`，fallback 链里保留 `Source Han Sans CN`。
- ✅ 送达时间用黄色底标签强调——它是用户做决策的最后一个关键变量。

### Don't

- ❌ 不要在 `#FFD100` 黄底上用白字。白字在明黄上对比度不足 2:1，完全不可读——必须用 `#111925`。
- ❌ 不要把 `#FFC300` 当背景色用。它是官方声明的**文字黄**（`.text-[#FFC300]`）。
- ❌ 不要用双层投影或大范围扩散阴影。美团只有单层淡影，最重一档是 `0 4px 12px 0 rgba(0,0,0,.1)`。
- ❌ 不要用胶囊圆角按钮。美团按钮圆角是 `6px`，胶囊化会立刻失去效率感。
- ❌ 不要用 `#000000` 做文字色。美团的墨是 `#111925`（带冷蓝倾向）。
- ❌ 不要用淘宝式的双层促销投影或小红书式的零阴影大圆角。美团是「小圆角 + 极轻阴影」的中间态。
- ❌ 不要给底部栏加正向 Y 偏移阴影。官方底部栏阴影是 `0 -2px 10px 0 rgba(0,0,0,.1)`（投影向上）。
- ❌ 不要在 App 内用 52px / 64px 字号。这两档只属于官网 Hero。
- ❌ 不要把 `#26C445` / `#E71F19` / `#FF6633` / `#F5AA15` / `#FD9219` 当作语义色使用——它们只在官网 SVG 图标中出现，角色未确认。
- ❌ 不要自己发明状态色。官方 CSS 直接包含 antd-mobile 的 `--adm-color-*` token，用它们。
- ❌ 不要单独引用 `MTTiJ` / `MTTiF` 字体族——它们是美团自研字体，终端用户没装，必须带完整 fallback 链。
- ❌ 不要把「品类金刚区」的图标底色设成纯白。纯白图标在白底上会失去边界，用 `#F7F8F9`。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 官方未公开 | 需人工复核 | 需人工复核 | 美团官网 CSS（668dfb85b065198e.css）中**未发现显式断点 token**。官方使用 tailwind 的 `md:` 前缀（如 `.md:bg-[#e7e8e9]`），说明采用 tailwind 默认断点体系（md=768px），但未在 CSS 中显式声明 |
| Mobile（App 为主） | < 768px | 单列商家列表，5 图标/行金刚区，底部 tab 栏 | 美团主体产品是移动 App。768px 为 tailwind `md:` 默认值，**需人工复核** |
| Tablet / 官网 | ≥ 768px | 官网营销站布局，Hero 大字 52px / 64px | 官网 `https://www.meituan.com` 是 Next.js + tailwind 营销站，与 App 栅格不同 |
| 官网断点 | 需人工复核 | 需人工复核 | 官网 CSS 中存在 `.md:bg-[#e7e8e9]` 等 `md:` 前缀类，证实使用 tailwind 响应式前缀，但具体断点值未在 CSS 中声明 |

### 触控目标

- 移动端最小触控目标 44×44px。主按钮高 44px（推荐值，官方未公开，**需人工复核**）。
- 品类金刚区图标 48×48px 视觉 + 48px 热区，文字 12px 在图标下方。
- 底部 tab 栏高 50px，每个 tab 热区为 50×(视口宽/4 或 /5)。
- 商家卡整卡可点，热区为整张卡（104px 高），不要只让店名可点。
- 结算栏按钮高 40px，热区外扩到 44px。

### 折叠策略

- 品类金刚区从 10 个（两行 ×5）收敛为 8 个或 5 个（单行），图标尺寸不变。
- 商家卡在窄屏下把「配送费 / 送达时间 / 距离」三项从单行折成两行，卡片高度从 104px 增长到 120px。
- 官网（meituan.com）在 < 768px 时导航菜单塌成汉堡抽屉，Hero 字号从 52px/64px 降到 32px/36px。
- 官网的双栏图文区块在窄屏塌成单列纵向堆叠。

### 移动端字号

App 内正文基准 14px（`.875rem`，官方 CSS 中 13 次），标题 16px（`1rem`，11 次），小标题 18px（`1.125rem`）。辅助文字下限 12px（`.75rem`，8 次）。官网 Hero 的 52px / 64px 不适用于 App。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary: #FFD100;   /* 官方主色（背景黄）/ 主 CTA */
--primary-text: #FFC300;   /* 文字黄（勿做背景） */
--primary-hover: #FFE366;   /* 官方 hover 态 */
--primary-active: #D99100;   /* 官方 active 态 */
--primary-tint: #FFFBE6;   /* 黄极浅底 / 提示区 */
--primary-ring: rgba(255,209,0,.15);   /* 黄色 focus ring（美团独有） */
--ink: #111925;   /* 主文字 / 深色底（冷蓝近黑） */
--ink-2: #343B45;   /* 次级文字 */
--ink-weak: #95989E;   /* 弱化 / 月售 / 距离 */
--info: #166FF7;   /* 链接 / 蓝色 focus ring */
--warning: #FF8F1F;   /* 警告（antd-mobile token） */
--danger: #FF3141;   /* 错误 / 角标（antd-mobile token） */
--success: #00B578;   /* 成功（antd-mobile token） */
--line: #E7E8E9;   /* 描边 / 分割线主力 */
--surface: #FFFFFF;   /* 卡片 / 弹窗 */
--bg: #F7F8F9;   /* 页面底色 */
--fill: #F5F5F5;   /* 填充块底 */
--radius-btn: 6px;   /* 按钮 / 搜索框 / 商家图圆角 */
--radius-card: 8px;   /* 卡片 / 浮层圆角 */
--radius-tag: 4px;   /* 标签圆角 */
```

### 速查字阶

- 正文：`PingFang SC, Microsoft YaHei UI, Microsoft YaHei, Source Han Sans CN, Helvetica Neue, Helvetica, Arial, sans-serif`
- 标题/数字：`MTTiJ, PingFang SC, Microsoft YaHei UI, Microsoft YaHei, Source Han Sans CN, sans-serif`（自研字体，必须带 fallback）
- 主正文：14px（`.875rem`）/ 400 / 22px —— 官方 CSS 中 `.875rem` 出现 13 次，是最高频字号
- 区块标题：16px（`1rem`）/ 500 / 24px
- 小标题 / 价格：18px（`1.125rem`）/ 500 / 28px
- 页面标题：20px（`1.25rem`）/ 600
- 辅助文字：12px（`.75rem`）/ 400 / 18px
- 角标：10px / 500
- 官网 Hero：52px / 700 / 56px 与 64px / 700 / 72px（**App 内不使用**）
- 字重四档：400（6 次）/ 500（9 次，**主力**）/ 600（3 次）/ 700（2 次，官网 Hero）

### 组件一行式

```css
/* 主按钮（黄底黑字） */
background:#FFD100; color:#111925; border:0; border-radius:6px; height:44px; padding:0 20px; font-size:16px; font-weight:500;
/* 主按钮 hover / active */
hover{background:#FFE366} active{background:#D99100}  /* 官方明确声明 */
/* 黄色 focus ring */
box-shadow:0 0 0 2px rgba(255,209,0,.15); outline:none;  /* 官方确认，美团独有 */
/* 次级按钮 */
background:#FFFFFF; color:#111925; border:1px solid #E7E8E9; border-radius:6px;
/* 深墨按钮 */
background:#111925; color:#FFFFFF; border:0; border-radius:6px;
/* 商家卡片 */
display:flex; gap:12px; padding:12px; background:#FFFFFF; border-radius:8px; box-shadow:none;  /* 图 80x80 圆角 6px */
/* 商家名 */
font-size:16px; font-weight:500; line-height:24px; color:#111925; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;
/* 商家元数据 */
font-size:13px; color:#95989E; margin-top:4px;  /* 月售 / 距离 */
/* 送达时间标签 */
background:#FFD100; color:#111925; border-radius:4px; padding:2px 6px; font-size:12px; font-weight:500;
/* 促销标签 */
background:#FFD100; color:#111925; border-radius:4px; padding:2px 6px; font-size:12px; font-weight:500;
/* 描边标签 */
background:transparent; color:#343B45; border:1px solid #E7E8E9; border-radius:4px; padding:2px 6px; font-size:12px;
/* 数字角标 */
min-width:16px; height:16px; border-radius:50%; background:#FF3141; color:#FFFFFF; font-size:10px; font-weight:500;
/* 搜索框 */
background:#FFFFFF; border:1px solid #E7E8E9; border-radius:6px; height:40px;  /* 按钮 #FFD100 底 #111925 字 */
/* 浮层 */
background:#FFFFFF; border-radius:8px; box-shadow:0 4px 12px 0 rgba(0,0,0,.1);
/* 底部栏 */
background:#FFFFFF; border-top:1px solid #E7E8E9; box-shadow:0 -2px 10px 0 rgba(0,0,0,.1);
/* 页面画布 */
background:#F7F8F9; color:#111925; font-family:'PingFang SC','Microsoft YaHei','Source Han Sans CN',sans-serif; font-size:14px; line-height:22px;
```

### 可直接复制的 Prompt

1. 做一个美团风格的商家列表页：页面底色 `#F7F8F9`，单列商家卡间距 8px；每张卡 `background:#FFFFFF; border-radius:8px; box-shadow:none; padding:12px; display:flex; gap:12px`（无阴影，分隔靠页面底色差）；左侧 80×80px 商家图圆角 `6px`；右侧店名 `16px/500/24px` `#111925` 单行省略；评分行 `13px` `#343B45`；月售与距离 `13px` `#95989E`；下方标签行：送达时间用黄底黑字 `background:#FFD100; color:#111925; border-radius:4px; padding:2px 6px; font-size:12px; font-weight:500`（**黄底上绝不能用白字**），配送费与起送价用描边标签 `border:1px solid #E7E8E9; color:#343B45`。全页只有黄色一个饱和色。
2. 做一个美团风格的首屏：顶部定位行 + 搜索框 `background:#FFFFFF; border:1px solid #E7E8E9; border-radius:6px; height:40px`（圆角 6px，不要胶囊），右侧搜索按钮 `background:#FFD100; color:#111925; border-radius:6px; font-size:14px; font-weight:500`；下方品类金刚区一行 5 个图标（图标 48×48px 圆角 12px 底色 `#F7F8F9`——**不要用纯白，纯白图标在白底上会失去边界**，文字 `12px/18px` `#343B45`），共 10 个折两行；再下方两张横幅 `border-radius:8px`；底部 tab 栏 4 个 tab 高 50px，`border-top:1px solid #E7E8E9`，激活 tab 图标 `#FFD100`、文字 `#111925`（黄字在白底上不可读，所以文字保持深墨），未激活 `#95989E`。
3. 做一个美团风格的结算栏（底部固定）：`background:#FFFFFF; border-top:1px solid #E7E8E9; box-shadow:0 -2px 10px 0 rgba(0,0,0,.1); height:56px; display:flex; align-items:center; padding:0 12px`——注意阴影是负 Y 偏移、投影向上，因为光从上方来，不要写成正向偏移；左侧合计金额 `18px/700` `#111925`、配送费说明 `12px` `#95989E`；右侧结算按钮 `background:#FFD100; color:#111925; border:0; border-radius:6px; height:40px; padding:0 24px; font-size:16px; font-weight:500`，按钮 hover 背景 `#FFE366`、active 背景 `#D99100`（这两个是官方 CSS 中带伪类前缀明确声明的值）、focus 时 `box-shadow:0 0 0 2px rgba(255,209,0,.15); outline:none`（黄色焦点环是美团独有样式，不要用浏览器默认蓝色 outline）。
4. 做一个美团风格的商家详情页：顶部通栏商家图；下方店名 `20px/600` `#111925`；评分与月售 `13px` `#95989E`；保障标签行用深墨标签 `background:#111925; color:#FFFFFF; border-radius:4px; padding:2px 6px; font-size:12px`（准时达 / 品质商家 / 放心吃）；商品分类 tab 为纯文字 + 黄色下划线 `height:2px; background:#FFD100`，激活文字 `#111925` / 500，未激活 `#95989E` / 400；商品行左侧 60×60px 图圆角 `6px`，右侧商品名 `14px/400/22px` `#111925`、月售 `12px` `#95989E`、价格 `18px/700` `#111925`；右下角圆形加购按钮 `width:28px; height:28px; border-radius:50%; background:#FFD100; color:#111925`。
5. 做一个美团风格的下拉浮层与状态提示：浮层 `background:#FFFFFF; border-radius:8px; box-shadow:0 4px 12px 0 rgba(0,0,0,.1)`（单层淡影，不要双层投影），内含筛选项列表，每项高 44px、文字 `14px` `#111925`、分割线 `1px solid #E7E8E9`，选中项背景 `#FFFBE6`、文字 `#111925` / 500 并在右侧打勾 `#FFD100`；浮层顶部有定位提示条 `background:#FFFBE6; color:#111925; font-size:13px; padding:8px 12px`；状态提示：成功 `#00B578`、警告 `#FF8F1F`、错误 `#FF3141`（这三个是官方 CSS 中的 antd-mobile token 值，不要自己发明），链接 `#166FF7`；蒙层 `rgba(17,25,37,.65)`；所有可聚焦元素的焦点环用黄色 `box-shadow:0 0 0 2px rgba(255,209,0,.15); outline:none`，不要用浏览器默认蓝色 outline。

### 需人工复核项

- **按钮 hover / active 语义已确认**：`#FFE366`（`.hover:bg-[#ffe366]:hover`）与 `#D99100`（`.active:bg-[#d99100]:active`）在官方 CSS 中带明确伪类前缀声明。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **状态色归类需修正** —— 官方 CSS 中 `--adm-color-success:#00b578` / `--adm-color-warning:#ff8f1f` / `--adm-color-danger:#ff3141` 与 antd-mobile 上游 `theme-default.less` 的默认值**逐字相同**（本次已抓取上游比对）。因此这三者是「**第三方库默认值经官方 CSS 携带**」，不是美团品牌自定义值。唯一被美团覆盖的是 `--adm-color-primary:#ffd100`（antd 默认 `#1677ff`）。美团产品内是否真的用这三个值做状态色**未确认，需人工复核**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css 与 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less
- **圆角 token 部分已核实** —— 官方 `:root` 中 `--adm-radius-s:6px`（**美团覆盖了 antd 默认的 4px**）、`--adm-radius-m:8px`、`--adm-radius-l:12px`（后两者与 antd 默认一致）。另有 `.ant-input-affix-wrapper{border-radius:6px!important}`、`.ant-select-selector{border-radius:6px!important}`、`.tippy-box{border-radius:6px}`、`.k8{border-radius:8px}`、`.lh .ant-modal-content{border-radius:16px}`。「哪个档位用于按钮/卡片/标签」仍是本文归纳，**需人工复核**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **字阶 token 已核实** —— 官方 `:root` 中 `--adm-font-size-1:9px` 至 `--adm-font-size-10:18px` 完整 10 档，`--adm-font-size-main: var(--adm-font-size-5)`（即 13px）。**字重与行高的配对仍无官方成对 token 表**，本文配对为按出现频次归纳，**需人工复核**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **字体栈已核实** —— 官方 `body{font-family:PingFang SC,Microsoft YaHei UI,Microsoft YaHei,Source Han Sans CN,sans-serif,Helvetica Neue,Helvetica,Arial}`；`--adm-font-family:"PingFang SC","Microsoft YaHei","Helvetica Neue","Helvetica","Arial","Heiti SC","Hiragino Sans GB","Sans-serif"`；英文/数字专用字体 `MTTiJ`（woff2，`https://s3plus.meituan.net/smart/meituan-type-daily-words.woff2`）。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **断点已核实** —— 官方 CSS 的 `.container` 断点为 `640px / 768px / 1024px / 1280px / 1536px`（tailwind 默认），另有自定义 `@media (min-width:1080px / 1180px / 1320px)`。原「未发现显式断点 token」的结论**需修正**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **遮罩色已更正** —— 原推导值 `rgba(17,25,37,.65)` 在官方 CSS 中确实存在，但用途是**引用块文字**（`.mt-rich-editor-view blockquote{color:rgba(17,25,37,.65)}`），不是蒙层。官方真正的全屏遮罩是 `rgba(0,0,0,.85)` + `backdrop-filter:blur(3px)`（`.S`），抽屉遮罩 `rgba(0,0,0,.5)`（`.kP`）。**已按官方补充 Overlay Black 85 / 50 两项**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **深色模式确认无官方值** —— 已检索 5 个官方 CSS，`prefers-color-scheme` 与 `[data-theme=dark]` 命中数均为 0。`tech.meituan.com` 的 `[data-theme=dark]{--vp-c-bg:#1b1b1f...}` 是 **VitePress 博客主题**变量（`--vp-*`），**不是美团产品 token，不可采用**。`palette.dark.pairs` 与 `preview.dark` 的 17 个键**全部为推导值，需人工复核**。来源：https://tech.meituan.com/assets/style-BA0FsBoQ.css
- **`#FFC300` 的官方性已二次确认** —— 除官网 CSS 的 `.text-[#FFC300]` 外，`https://i.meituan.com` 内联 CSS 中`.header{border-bottom:3px solid #FFC300}` 也使用该值。**但官方主色仍是 `#FFD100`**（CSS 12 次 + `--adm-color-primary`）。「`#FFC300` 是文字黄、`#FFD100` 是背景黄」的分工是本文推断，**需人工复核**。来源：https://i.meituan.com
- **`#FFDD00` / `#FFD12A` / `#FFA100` 的角色** —— 三者分别出现在官方 CSS 的 `.bg-[#ffdd00]`、`.bg-[#FFD12A]` 与 `a08b97a674bb24b3.css`，**具体使用场景未确认，需人工复核**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css 与 https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/a08b97a674bb24b3.css
- **`#26C445` / `#E71F19` / `#FF6633` / `#F5AA15` / `#FD9219` 的角色** —— 这五个色只出现在 `meituan.com` HTML 的内联 SVG `fill` 属性中（图标填充），**语义未确认，需人工复核**。其中 `#FF6633` 另在 `i.meituan.com` 的 `.dpHeader` （大众点评主题）中使用。来源：https://www.meituan.com/ 与 https://i.meituan.com
- **`#197FFE` 与 `#166FF7` 的关系** —— `#166FF7` 已确认为官方链接色（`.mt-rich-editor-view a{color:#166ff7}`），`#197FFE` 仅以 `.bg-[#197FFE]` 出现，角色未确认，**需人工复核**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **按钮 disabled 色值** —— 官方 CSS 中**未找到** disabled 背景色声明。本文 `background:#F5F5F5; color:#95989E` 为推荐值，**需人工复核**。
- **按钮高度 / 搜索框高度 / tab 栏高度 / 结算栏高度** —— 44px / 40px / 50px / 56px 均为推荐值，官方未公开组件尺寸 token，**需人工复核**。
- **间距刻度** —— `3px` / `4px` / `6px` / `8px` / `.25rem` / `.375rem` / `.5rem` / `.75rem` 均有官方 CSS 实际声明支撑，但「哪个档位用于哪个场景」是本文归纳，**需人工复核**。
- **栅格与组件尺寸** —— 单列商家列表、卡片高 104px、卡片间距 8px、金刚区 5 图标/行、图标 48px、商家图 80px 均为推荐值，**官方未公开，需人工复核**。
- **触控目标尺寸** —— 44×44px 下限为行业通用基准，官方未公开，**需人工复核**。
- **输入框 focus 边框色** —— 官方已确认 `border-color:#ffd100!important` + `box-shadow:0 0 0 2px rgba(255,209,0,.15)!important`（`.ant-input:focus` / `.ant-select-focused` / `.ant-btn:hover` 共 6 处）。**原「边框色需人工复核」的结论需修正：边框色就是 #FFD100，官方已声明**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **卡片 hover 阴影** —— 官方 CSS 中 `0 4px 12px 0 rgba(0,0,0,.1)`（3 次，用于 `.k8` / `.ms` / `.mN .mO` 下拉菜单）、`0 4px 10px 0 rgba(0,0,0,.08)`（`.box-s` / `.with-filter-background>.iM` 吸顶导航）、`0 -2px 10px 0 rgba(0,0,0,.1)`（tippy 气泡）、`0 4px 20px rgba(0,0,0,.08)`（`.lg:hover:shadow-...` 卡片 hover）。**原「卡片 hover 用 0 4px 12px」的归纳需修正：官方卡片 hover 是 `0 4px 20px rgba(0,0,0,.08)`**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **金刚区选中态** —— `#FFFBE6` 图标底 + `#111925` / 500 文字为推荐值。官方 `#FFFBE6` 的实际用途是 `.ant-select-item-option-active{background-color:#fffbe6}`（下拉 hover），`#FFF8CC` 是 `.ant-select-item-option-selected`（下拉选中）。**需人工复核**。来源：https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- **preview 色板** —— `preview.light` 的 `primary` / `primary_hover` / `primary_active` / `text` / `text2` / `text3` / `line` / `bg` / `surface` / `fill` / `primary_tint` 取自官方 CSS；`on_primary` / `fill_hover` / `fill_active` / `input_bg` / `elev1` / `elev2` 及**全部 dark 键为推导值，需人工复核**。
- **美团官网与美团 App 的差异** —— 本次抓取的是官网（Next.js + tailwind 营销站）。官网 Hero 字号（52px / 64px）、`4rem` 大标题**不适用于美团 App**。美团 App 的 design token 体系（学术论文《Design and Implementation of the Meituan Design System Tool Based on Design Token》）**未公开数值**；本次检索 GitHub（`meituan design token` / `meituan design system` / `org:meituan design`）**全部返回 total_count=0**，未找到美团官方开源设计系统仓库。App 相关组件与布局数值均为推荐值，**需人工复核**。
- **此前研究前提需要修正** —— `_research/tokens-a.json` 中「美团主色 `#FFC300` 来自第三方 colorarchive.org、非官方」的结论**需要修正**。`#FFC300` 确实在官方 CSS 中以 `.text-[#FFC300]` 形式出现（是官方值），但**官方主色是 `#FFD100`**（CSS 中 12 次 + `--adm-color-primary:#ffd100` + HTML 中 SVG `fill="#FFD100"` 多次）。建议同步修正 `_research/tokens-a.json`。
- **抓取失败记录** —— `https://open.meituan.com` 返回 HTTP 200 但内容是 OpenResty 默认页（"Welcome to OpenResty!"），无任何 token；`https://i.meituan.com` 返回 HTTP 200 但是**验证码页**（yoda 验证中心），仅有少量内联 CSS；`https://open.kuaishou.com` HTTP 200 但页面由 JS 渲染，HTML 中无 hex 与 CSS 链接。`https://www.kuaishou.com`（HTTP 200）HTML 中仅 2 个 hex（`#171820` / `#222A4D`，用于登录横幅渐变）。

### 来源

- https://www.meituan.com/
- https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/668dfb85b065198e.css
- https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/55bc25df599c39da.css
- https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/a08b97a674bb24b3.css
- https://s3plus.meituan.net/static-prod01/com.sankuai.fspfecap.officeweb-files/_next/static/css/80a228e99994b2b0.css
- https://tech.meituan.com/assets/style-BA0FsBoQ.css
- https://i.meituan.com
- https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less
