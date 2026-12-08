# 淘宝 DESIGN.md

> 橙红主色驱动的大促式货架：价格即视觉，价格色就是主题色

> 目录：`designs/taobao/` · 分类：电商与本地生活

## 1. Visual Theme & Atmosphere

淘宝的界面首先是一张货架，其次才是一套软件。它的视觉重心永远落在「多少钱」和「还剩多久」上，而不是落在品牌情绪上。主色 `#FF5000` 不只是按钮色，它同时是价格色、促销标签色、倒计时色、购物车角标色——同一个橙红被复用成四到五种语义，因为用户必须在 0.5 秒内扫到钱。整套系统的设计目标是让价格信息在任何缩放下都不被淹没。

配色策略是「一个饱和色 + 一整套透明度中性色」。`main.css` 里除了 `--tbpc-primary-theme-color:#ff5000` 之外，几乎所有中性色都同时提供了实色版与 alpha 版：`--tbpc-primary-color:#1f1f1f` 配 `--tbpc-primary-alpha-color:rgba(0,0,0,.88)`，`--tbpc-secondary-color:#7a7a7a` 配 `rgba(0,0,0,.52)`，`--tbpc-tertiary-color:#999` 配 `rgba(0,0,0,.4)`。这意味着同一套灰度可以落在任何底色上——白底、橙底、大促渐变底——而不需要第二套色板。这套 alpha 体系是淘宝在暖色主色系统里保持文字可读的关键手段，也是它与拼多多「只有三档实色灰」最本质的分工差异。

形态语言是「中等圆角 + 大促级的强阴影」。圆角档位集中在 `8px`（出现 45 次）与 `12px`（30 次），标签走 `4px`（20 次）；`border-radius:1000px` 虽出现 5 次但**全部在 `::-webkit-scrollbar-thumb` / `::-webkit-scrollbar-track` 上，不是按钮圆角**。阴影不克制，卡片浮层直接用 `0 20px 40px 0 rgba(0,0,0,.08),0 12px 24px 0 rgba(0,0,0,.2)` 这种双层投影。淘宝不追求扁平感——促销场景需要层级，需要「这张券浮在商品上面」的物理感。值得注意的是官方阴影用了两种墨色：一套纯黑，一套带蓝紫倾向的 `rgba(31,31,51,*)`，后者在暖色页面上不会显脏。

字体族以 `PingFang SC` 为绝对主力（CSS 中出现 27 次），拉丁与数字混排处用 `Inter V`，标题展示字用阿里自研的 `AlibabaSans102v1TaoBao-Bold`。字阶极窄：实际只用到 `10 / 12 / 14 / 16 / 18 / 20px` 六档，14px 是绝对主字号（出现 65 次）。这是一个为高密度货架优化的排版系统，不是一个为阅读优化的排版系统。行高以 px 硬编码为主（22px 出现 47 次、24px 出现 18 次），相对行高 `1.5` 只出现 1 次——复刻淘宝时不要假设会继承宽松行高。

**关键词：** 橙红主题色 / 价格即视觉 / 大促氛围 / alpha 中性色 / 中圆角 / 强阴影 / 高密度货架

**情绪：** 热闹 / 促销 / 紧迫 / 货架感 / 可信

**信息密度：** 极高。首页首屏通常容纳 20~30 个可点击元素：搜索栏 + 10 个金刚区图标 + 轮播 banner + 4~6 张商品卡 + 3~5 个促销标签；商品卡内含 5~7 行文字信息（标题、卖点、价格、划线价、销量、标签）。

**设计哲学：**

- 主色就是价格色。`#FF5000` 出现的地方，要么是钱，要么是让人掏钱的按钮。
- 中性色用 alpha 表达。同一墨色 `#000` 的 `.88 / .52 / .40` 三档 alpha 覆盖标题、正文、辅助三级文字，让组件能落在任何促销底色上。
- 促销信息用底色块承载，不用描边。`--tbpc-background-theme--color:#fff1eb` 是主题浅底，`#ffd5c2` 是主题描边。
- 圆角取 8px 为默认、12px 为大容器、4px 为标签。**按钮也是 8px**——官方 `border-radius:1000px` 只出现在滚动条上，不要给按钮加胶囊。
- 阴影要看得见。浮层用双层投影而不是单层淡影，因为促销页背景本身已经足够吵。
- 金色 `#B88449` 只属于会员与品质场景（88VIP、品质好物），不要拿它做促销强调。

**Key Characteristics:**

- 主题色 `--tbpc-primary-theme-color:#ff5000`，同时承担主 CTA / 价格 / 促销标签 / 角标四种角色
- 主题浅底 `--tbpc-background-theme--color:#fff1eb`、主题描边 `--tbpc-border-theme-color:#ffd5c2`
- 金色 token `--tbpc-gold-theme-color:#b88449`，会员/品质场景专用
- 文字三级：实色 `#1f1f1f` / `#7a7a7a` / `#999`，对应 alpha `rgba(0,0,0,.88)` / `.52` / `.40`
- 禁用色特殊：`--tbpc-disable-alpha-color:rgba(108,20,20,.2)`——带暖调的禁用色，不是纯灰
- 背景三档 `#f5f5f5` / `#f7f7f7` / `#fafafa`，对应 alpha `.04` / `.03` / `.02`
- 圆角默认 8px，大容器 12px，标签 4px，按钮 8px（**官方实测按钮为 8px，不是胶囊**；`border-radius:1000px` 仅用于滚动条）
- 主字号 14px（CSS 中出现 65 次），次字号 12px（30 次），标题 16px / 20px
- 行高成对出现：14px 配 22px、12px 配 16px/18px、16px 配 24px、20px 配 28px
- 浮层阴影双层叠加：`0 20px 40px 0 rgba(0,0,0,.08),0 12px 24px 0 rgba(0,0,0,.2)`

## 2. Color Palette & Roles

全部色值取自淘宝官网 `https://www.taobao.com` 线上生产环境的官方 CSS：`@ali/pegasus-project-tbhome-2024@1.11.41/css/main.css` 中的 `--tbpc-*` 自定义属性块（该包为阿里官方 npm 包），以及同版本 `543.css` / `fdabd03d.css` 中的实际声明。这套 `--tbpc-*` 命名空间即淘宝 PC 端官方主题 token。**此前研究中「淘宝主色无官方来源」的前提已被推翻：`--tbpc-primary-theme-color:#ff5000!important` 是官方声明。**

### 品牌与主题色 Brand & Theme

淘宝只有一个饱和色。它被复用为按钮色、价格色、促销标签色、倒计时色——这是刻意的，不是失误。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Primary Theme | `#FF5000` | `--tbpc-primary-theme-color`。主 CTA、价格数字、促销标签底色、购物车角标。全站唯一的主强调色 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Secondary Theme | `#FF5000` | `--tbpc-secondary-theme-color`。与 primary 同值——官方并未区分主次主题色 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Theme Tint / 主题浅底 | `#FFF1EB` | `--tbpc-background-theme--color`。促销区底色、价格标签浅底、选中态背景 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Theme Border / 主题描边 | `#FFD5C2` | `--tbpc-border-theme-color`。主题色描边按钮、促销卡片边框 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Theme Alpha | `#FF500015` | `--tbpc-primary-theme-alpha-color`（8 位 hex，约 8% 不透明度）。极淡的主题底，用于 hover/选中底纹 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Gold / 金色 | `#B88449` | `--tbpc-gold-theme-color`。会员（88VIP）、品质好物、高端频道专用。与橙红严格隔离 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |

### 文字与线条 Text & Line

每个文字色都同时提供实色 token 与 alpha token。**在带底色的容器里必须用 alpha 版**，否则灰度会被底色染脏。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Primary Text | `#1F1F1F` | `--tbpc-primary-color`。标题与正文主文字。对应 alpha `rgba(0,0,0,.88)` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Secondary Text | `#7A7A7A` | `--tbpc-secondary-color`。副标题、商品卖点、次要说明。对应 alpha `rgba(0,0,0,.52)` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Tertiary Text | `#999999` | `--tbpc-tertiary-color`。销量、已售、辅助元数据。对应 alpha `rgba(0,0,0,.4)` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Disabled Text | `#CCCCCC` | `--tbpc-disable-color`。禁用文字与占位符 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Disabled Alpha | `rgba(108,20,20,.2)` | `--tbpc-disable-alpha-color`。带暖调的禁用底色（红棕墨色 20%），用于禁用按钮背景，使禁用态在暖色页面里不显脏 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Border | `#D6D6D6` | `--tbpc-border-color`。输入框、卡片描边。对应 alpha `rgba(0,0,0,.16)` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Divider | `#EBEBEB` | `--tbpc-divider-color`。分割线、列表项下边线。对应 alpha `rgba(0,0,0,.08)` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |

### 背景与表面 Background & Surface

三档极浅的暖灰背景，彼此只差 1~2 个亮度台阶，用于区分「页面 / 区块 / 卡片内侧」三层。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| White | `#FFFFFF` | `--tbpc-white-color`。卡片、弹窗、输入框表面 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Bg 1 | `#F5F5F5` | `--tbpc-bg1-color`。页面底色、填充块。对应 alpha `rgba(0,0,0,.04)` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Bg 2 | `#F7F7F7` | `--tbpc-bg2-color`。区块底色、卡片内分区。对应 alpha `rgba(0,0,0,.03)` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Bg 3 | `#FAFAFA` | `--tbpc-bg3-color`。最浅一级，用于列表 hover 底。对应 alpha `rgba(0,0,0,.02)` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css) |
| Warm Canvas | `#FAF8F5` | 暖调画布底（`543.css` 中的实色声明）。用于内容频道页，避免纯灰的冷感 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |

### 状态色 Semantic（部分来自通用色板，非 tbpc 命名空间）

以下状态色全部在官方 `543.css` 中找到了**具体选择器**，语义已核实（2026-11 复核实抓）。`#4CAF50` / `#F44336` 不是 Material 遗留色，而是 `.follow-shop-btn` 的成功/失败终态；`#FF4D4F` / `#FF2626` 是校验提示文字色，不是按钮底色。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Theme Hover | `#FF6633` | **官方 hover 值，已核实**：`.my-follow-empty-btn:hover{background-color:#f63}`（`#f63` 即 `#FF6633`）。用于主题色实底按钮的 hover 态 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Theme Pressed | `#E64500` | **官方按压值，已核实**：`.my-follow-empty-btn:active{background-color:#e64500}` 与 `.follow-shop-btn:hover{background:#e64500}`。官方把它同时用作 active 态与第二类按钮的 hover 态 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Theme Disabled | `rgba(255,80,0,.5)` | **官方禁用值，已核实**：`.follow-shop-btn:disabled{background:rgba(255,80,0,.5);cursor:not-allowed}`。注意：这是主色 50% alpha，不是 `--tbpc-disable-alpha-color` | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Success Solid | `#4CAF50` | **官方成功态，已核实**：`.follow-shop-btn-success{background:#4caf50;cursor:default}`（关注成功的终态底色）。此前记为「Material 遗留色」有误——它有明确选择器 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Error Solid | `#F44336` | **官方错误态，已核实**：`.follow-shop-btn-error{background:#f44336;cursor:default}`（关注失败的终态底色）。此前记为「Material 遗留色」有误——它有明确选择器 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Danger / 必填星号 | `#FF4D4F` | **已核实为提示文字色**：`.QuestionTitle .star{color:#ff4d4f}`（必填星号）与 `.MultipleChoiceQuestion .tips{color:#ff4d4f}`（错误提示）。**不是按钮底色** | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Danger Strong / 校验提示 | `#FF2626` | **已核实为校验提示文字色**：`.longTextQuestionWrapper .tips{color:#ff2626}` 与 `.imgUploadQuestionWrapper .tips{color:#ff2626}`。**不是按钮按压态** | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Tmall Red | `#FF0036` | 天猫红（`taobao.com` HTML 中出现 4 次）。**不是淘宝主色**，仅用于天猫相关入口 | [来源](https://www.taobao.com/) |

### 深色模式（Dark Mode）

淘宝官方 PC 主题（`--tbpc-*`）**未声明深色模式**，本次抓取的 CSS 中不存在 dark 媒体查询或深色 token。淘宝 App 存在深色模式但未公开 token。下表深色列为**推导值，非官方，需人工复核**。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| Surface | `#FFFFFF` | `#1F1F1F` | — |
| Canvas | `#F5F5F5` | `#141414` | — |
| Primary Text | `#1F1F1F` | `rgba(255,255,255,.88)` | — |
| Secondary Text | `#7A7A7A` | `rgba(255,255,255,.52)` | — |
| Tertiary Text | `#999999` | `rgba(255,255,255,.40)` | — |
| Primary Theme | `#FF5000` | `#FF5000` | — |
| Theme Tint | `#FFF1EB` | `rgba(255,80,0,.16)` | — |
| Divider | `#EBEBEB` | `rgba(255,255,255,.08)` | — |

## 3. Typography Rules

### 字体族

```css
font-family: PingFang SC, Inter V, Inter, -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, Arial, 'Microsoft YaHei', sans-serif;
```

数字专用字体族：

```css
font-family: Inter V, Inter, -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif;
```

`PingFang SC` 是绝对主力，在官方 `543.css` 中以 `font-family:PingFang SC` 出现 27 次。拉丁与数字混排处使用 `Inter V`（出现 4 次，完整栈为 `Inter V,Inter,-apple-system,BlinkMacSystemFont,sans-serif`），另有 `SF Pro Display` 出现 1 次。标题展示字使用阿里自研的 `AlibabaSans102v1TaoBao-Bold`（在 `main.css` 中以 `font-family:AlibabaSans102v1TaoBao-Bold,sans-serif` 声明）——**这是私有字体，生成代码时必须保留 fallback 到 sans-serif**，终端用户没装它。图标使用 `iconfont` 字体族。`--placeholder-style-font-family` 是一个变量引用，说明占位符字体可被主题覆盖。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| fs-8 | 8px | 需人工复核 | 需人工复核 | 极小角标（`543.css` 出现 3 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| fs-10 | 10px | 需人工复核 | 需人工复核 | 角标 / 最小标签（出现 1 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| fs-12 | 12px | 400 | 16px | 辅助说明、销量、已售、划线价（出现 30 次；行高 16px 出现 19 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| fs-12-loose | 12px | 400 | 18px | 多行辅助说明（行高 18px 出现 7 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| fs-14 | 14px | 400 | 22px | **主字号**。商品标题、正文、列表项（出现 65 次；行高 22px 出现 47 次，是全站最常用配对） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| fs-14-strong | 14px | 500 | 22px | 强调正文、按钮文字、选中态（`font-weight:500` 出现 28 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| fs-16 | 16px | 500 | 24px | 区块标题、商品详情小标题（出现 26 次；行高 24px 出现 18 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| fs-18 | 18px | 600 | 28px | 频道标题、大号价格（出现 3 次；行高 28px 出现 5 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| fs-20 | 20px | 600 | 32px | 页面主标题、大促主视觉文字（出现 9 次；行高 32px 出现 4 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| lh-tight | — | — | 14px | 单行紧凑排布（行高 14px 出现 9 次，多配 10~12px 字号） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| lh-base | — | — | 1.5 | 相对行高基准（`line-height:1.5` 与 `150%` 各出现 1 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| weight-bold | — | 700 | — | 大促主视觉与价格数字（`font-weight:700` 出现 7 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |

### 排版原则

- **字阶极窄。** 实际只用到 10 / 12 / 14 / 16 / 18 / 20px 六档，8px 是角标特例。没有 32px 以上的英雄字号——货架不需要英雄字号。
- **14px 是绝对主字号**（出现 65 次），配 `line-height: 22px`（出现 47 次）。写淘宝风格界面时，正文默认就应该是 `14px/22px`。
- **字重四档：** 400（25 次）、500（28 次）、600（23 次）、700（7 次，仅大促与价格）。
- **价格数字用 700 字重 + 主题色。** 这是淘宝最重要的排版规则：价格是全页最重的文字。
- **行高以 px 硬编码为主**（22 / 24 / 18 / 16 / 28 / 32 / 20 / 14px），相对值 `1.5` 只出现 1 次。不要假设会继承 `line-height: 1.5`。
- **中文用 PingFang SC，拉丁与数字用 Inter V。** 不要在中文界面里用 Inter / Roboto 当主字体族。

## 4. Component Stylings

### 按钮 Button

淘宝主按钮是**主题色实底 + 8px 圆角**（官方实测：`.my-follow-empty-btn{border-radius:8px}`、`.follow-shop-btn{border-radius:8px}`）。注意：官方 `border-radius:1000px` 只出现在滚动条（`::-webkit-scrollbar-thumb`）上，**按钮不是胶囊**。

| 状态 | 表现 |
|---|---|
| primary default | 背景 `#FF5000`，文字 `#FFFFFF`，圆角 `8px`（官方实测），字号 14px / 字重 500，padding `5px 12px`（官方 `.my-follow-empty-btn` 原文） |
| primary hover | **官方值，已核实**：`#FF6633`（`#f63`）—— `.my-follow-empty-btn:hover{background-color:#f63}` |
| primary pressed | **官方值，已核实**：`#E64500` —— `.my-follow-empty-btn:active{background-color:#e64500}` |
| primary disabled | **官方值，已核实**：`rgba(255,80,0,.5)` —— `.follow-shop-btn:disabled{background:rgba(255,80,0,.5);cursor:not-allowed}`。注意不是 `--tbpc-disable-alpha-color` |
| secondary hover（关注按钮） | **官方值，已核实**：`.follow-shop-btn:hover{background:#e64500}` —— 官方对第二类按钮直接用深阶做 hover，不做变亮 |
| success / error 终态 | **官方值，已核实**：`.follow-shop-btn-success{background:#4caf50}`、`.follow-shop-btn-error{background:#f44336}`，均带 `cursor:default`（不可再点） |
| ghost / 主题描边 | 背景 `#FFFFFF`，边框 `1px solid #FFD5C2`（`--tbpc-border-theme-color`），文字 `#FF5000` |
| tint / 主题浅底 | 背景 `#FFF1EB`（`--tbpc-background-theme--color`），文字 `#FF5000`。用于次级促销操作 |

```css
.tb-btn-primary{
  background:#FF5000; color:#FFFFFF;
  border:0; border-radius:8px;
  padding:5px 12px;
  font-family:'PingFang SC',sans-serif;
  font-size:14px; font-weight:500; line-height:22px;
  box-shadow:none; transition:all .2s;
}
.tb-btn-primary:hover{ background:#FF6633; }  /* 官方 #f63 */
.tb-btn-primary:active{ background:#E64500; } /* 官方 */
.tb-btn-primary:disabled{
  background:rgba(255,80,0,.5); cursor:not-allowed;
}
.tb-btn-primary.is-success{ background:#4CAF50; cursor:default; }
.tb-btn-primary.is-error{ background:#F44336; cursor:default; }
.tb-btn-ghost{
  background:#FFFFFF; color:#FF5000;
  border:1px solid #FFD5C2; border-radius:8px;
}
.tb-btn-tint{
  background:#FFF1EB; color:#FF5000; border:0; border-radius:8px;
}
```

- **按钮圆角是 8px，不是胶囊。** 官方 `border-radius:1000px` 仅用于 `::-webkit-scrollbar-thumb`（5 处全部是滚动条），本文此前把它当按钮圆角是错误的，已更正。
- **disabled 用主色 50% alpha**（`rgba(255,80,0,.5)`），不是 `rgba(108,20,20,.2)`——后者是 `--tbpc-disable-alpha-color` token，本次抓取中未在任何按钮选择器上出现。
- 按钮高度官方未在 token 层暴露；官方 `.follow-shop-btn` 实测 `height:32px; padding:8px 12px; line-height:16px`，可作为参考。**36px / 40px 仍为推荐值，需人工复核**。

### 价格 Price（淘宝最高辨识度组件）

价格是淘宝唯一允许用 700 字重 + 主题色 + 大字号三重强调的元素。

| 状态 | 表现 |
|---|---|
| 整数部分 | `font-size: 20px`、`font-weight: 700`、`color: #FF5000`（`--tbpc-price-color`） |
| 小数部分 / 货币符号 | `font-size: 12px`、`font-weight: 700`、`color: #FF5000`，基线对齐整数部分 |
| 划线原价 | `font-size: 12px`、`color: #999999`（`--tbpc-tertiary-color`）、`text-decoration: line-through` |
| 价格底纹标签 | 背景 `#FFF1EB`（`--tbpc-background-theme--color`），文字 `#FF5000`，圆角 4px。用于「到手价」小标签 |
| 价格 alpha 底 | `#FF500015`（`--tbpc-price-alpha-color`）作为极淡价格区底纹，叠加在商品图上时用 |

```css
.tb-price{ font-family:'Inter V','PingFang SC',sans-serif; color:#FF5000; font-weight:700; }
.tb-price__int{ font-size:20px; line-height:28px; }
.tb-price__dec{ font-size:12px; line-height:28px; }
.tb-price__origin{ font-size:12px; font-weight:400; color:#999999; text-decoration:line-through; }
.tb-price__tag{ background:#FFF1EB; color:#FF5000; border-radius:4px; padding:2px 6px; font-size:12px; font-weight:500; }
```

- 价格 token 与主题 token **同值**：`--tbpc-price-color:#ff5000` 与 `--tbpc-primary-theme-color` 完全一致。这是官方刻意的复用。
- 价格数字优先用 `Inter V` 字体族，避免 PingFang 非等宽数字导致的位数跳动。

### 商品卡片 Product Card

白底卡片坐在 `#F5F5F5` 页面底上，圆角 8px，是淘宝货架的基本单元。

| 状态 | 表现 |
|---|---|
| default | 背景 `#FFFFFF`，圆角 `8px`，无边框，无阴影。图片顶到卡片上边缘，只裁切上方两角 |
| hover（PC） | **官方实测，已核实**：`.tb-pick-feeds-container .card-container[data-type=item]:hover{border-radius:20px;box-shadow:0 12px 36px 0 rgba(31,31,51,.12)}`——卡片 hover 同时把圆角从 8px 提到 20px 并挂蓝紫墨阴影 |
| 售罄 / 失效 | 图片上叠蒙层 + `#FFFFFF` 文字。官方图片蒙层实测为 `rgba(0,0,0,.08)`（`.img-mask`），售罄样式本身为推荐，**需人工复核** |

```css
.tb-card{
  background:#FFFFFF; border-radius:8px; border:0; box-shadow:none;
}
.tb-card__img{ display:block; width:100%; border-radius:8px 8px 0 0; }
.tb-card__body{ padding:12px; }
.tb-card__title{
  font-size:14px; line-height:22px; font-weight:400; color:#1F1F1F;
  display:-webkit-box; -webkit-line-clamp:2; overflow:hidden;
}
.tb-card__meta{ font-size:12px; line-height:16px; color:#999999; margin-top:4px; }
.tb-card__tags{ display:flex; gap:4px; margin-top:8px; }
.tb-card:hover{ border-radius:20px; box-shadow:0 12px 36px 0 rgba(31,31,51,.12); }  /* 官方实测 */
```

- 卡片内信息层级固定为五层：图 → 标题（14/22）→ 卖点/标签 → 价格（20/700 橙红）→ 销量（12/16 `#999`）。
- 卡片之间的分隔来自页面底色 `#F5F5F5`，不是边框也不是阴影。

### 输入框 / 搜索框 Input & Search

淘宝的搜索框是全站最高频入口，圆角 8px，白底 + `#D6D6D6` 描边，右侧主题色搜索按钮（圆角同为 8px）。

| 状态 | 表现 |
|---|---|
| default | 背景 `#FFFFFF`，边框 `1px solid #D6D6D6`（`--tbpc-border-color`），圆角 `8px`，文字 `#1F1F1F`，占位符 `#CCCCCC`（`--tbpc-disable-color`） |
| focus | 官方未公开 focus 边框色。推荐 `border-color: #FF5000`（主题色），**需人工复核** |
| hover | 官方未公开。推荐 `border-color: rgba(0,0,0,.16)`（`--tbpc-border-alpha-color`），**需人工复核** |
| disabled | 背景 `#F5F5F5`（`--tbpc-bg1-color`），文字 `#CCCCCC`，边框 `#EBEBEB`（`--tbpc-divider-color`）。**配对为推荐，需人工复核** |

```css
.tb-search{
  display:flex; align-items:center;
  background:#FFFFFF; border:1px solid #D6D6D6; border-radius:8px;
  height:40px; padding-left:12px; overflow:hidden;
}
.tb-search__input{
  flex:1; border:0; outline:0; background:transparent;
  font-size:14px; line-height:22px; color:#1F1F1F;
}
.tb-search__input::placeholder{ color:#CCCCCC; }
.tb-search__btn{
  height:32px; margin:0 4px; padding:0 20px;
  background:#FF5000; color:#FFFFFF; border:0; border-radius:8px;
  font-size:14px; font-weight:500;
}
.tb-search:focus-within{ border-color:#FF5000; }  /* 推断，需人工复核 */
```

- 搜索按钮圆角与输入框一致（`8px`），不做胶囊——官方 `1000px` 只用于滚动条。
- 搜索框高度官方未公开 token，40px 为推荐值，**需人工复核**。

### 促销标签 Promo Tag / 角标 Badge

淘宝的促销标签是主题色的高密度复用区：满减、券、限时、官方补贴。

| 状态 | 表现 |
|---|---|
| 实底标签 | 背景 `#FF5000`，文字 `#FFFFFF`，圆角 `4px`，`padding: 2px 6px`，字号 12px / 字重 500 |
| 浅底标签 | 背景 `#FFF1EB`（`--tbpc-background-theme--color`），文字 `#FF5000`，圆角 4px |
| 描边标签 | 背景透明，边框 `1px solid #FFD5C2`（`--tbpc-border-theme-color`），文字 `#FF5000`，圆角 4px |
| 金色标签 | 背景透明，边框 `1px solid #B88449`，文字 `#B88449`。仅限会员/品质场景，与橙红标签严格隔离 |
| 数字角标 | 背景 `#FF5000`，文字 `#FFFFFF`，最小 16×16px，圆角 `10px`（官方 `.client-home-taocoin-enter-info-icon-span{border-radius:10px;height:20px;font-size:14px;font-weight:600;padding:0 6px}`），字号 12px / 字重 600 |

```css
.tb-tag{ display:inline-flex; align-items:center; border-radius:4px; padding:2px 6px; font-size:12px; font-weight:500; line-height:16px; }
.tb-tag--solid{ background:#FF5000; color:#FFFFFF; }
.tb-tag--tint{ background:#FFF1EB; color:#FF5000; }
.tb-tag--line{ background:transparent; color:#FF5000; border:1px solid #FFD5C2; }
.tb-tag--gold{ background:transparent; color:#B88449; border:1px solid #B88449; }
.tb-badge{ min-width:16px; height:16px; padding:0 6px; border-radius:10px; background:#FF5000; color:#FFFFFF; font-size:12px; font-weight:600; display:inline-flex; align-items:center; justify-content:center; }
```

- 标签圆角用 `4px`（官方 `543.css` 中出现 20 次），不要用胶囊——官方 `1000px` 只用于滚动条。
- 角标圆角 `10px`（官方实测），比标签更圆但不是全胶囊。一屏内实底标签最多 2 个，其余用浅底或描边，否则主题色会失去焦点。

### 浮层 / 弹窗 Popover & Modal

淘宝是这三个品牌里阴影最重的。浮层用双层投影制造物理抬升感。

| 状态 | 表现 |
|---|---|
| popover / 下拉浮层 | 背景 `#FFFFFF`，圆角 `8px`，阴影 `0 8px 32px 0 rgba(10,10,51,.12),0 0 16px 0 rgba(0,0,0,.04)`（官方 `543.css` 原文） |
| modal / 大弹窗 | 背景 `#FFFFFF`，圆角 `12px`，阴影 `0 20px 40px 0 rgba(0,0,0,.08),0 12px 24px 0 rgba(0,0,0,.2)`（官方 `543.css` 原文，双层投影） |
| 卡片抬升 | 阴影 `0 12px 36px 0 rgba(31,31,51,.12)`（官方 `543.css` 原文），带蓝紫倾向的墨色而非纯黑 |
| 蒙层 scrim | **官方实测**：`rgba(0,0,0,.75)`（`.dislike-reason-overlay`，全屏反馈浮层，圆角 12px，padding 16px）。图片 hover 蒙层为 `rgba(0,0,0,.08)`；直播卡底部渐变 `linear-gradient(180deg,transparent,rgba(0,0,0,.4))` 高 30px。弹窗 scrim（`.hyper-mask`）只声明定位未给背景色，**需人工复核** |

```css
.tb-popover{
  background:#FFFFFF; border-radius:8px;
  box-shadow:0 8px 32px 0 rgba(10,10,51,.12), 0 0 16px 0 rgba(0,0,0,.04);
}
.tb-modal{
  background:#FFFFFF; border-radius:12px;
  box-shadow:0 20px 40px 0 rgba(0,0,0,.08), 0 12px 24px 0 rgba(0,0,0,.2);
}
.tb-elev-card{ box-shadow:0 12px 36px 0 rgba(31,31,51,.12); }
.tb-scrim{ background:rgba(0,0,0,.75); }  /* 官方 .dislike-reason-overlay */
.tb-img-mask{ background:rgba(0,0,0,.08); } /* 官方 .img-mask */
```

- **注意两套阴影的墨色不同**：一套用纯黑 `rgba(0,0,0,*)`，另一套用蓝紫墨 `rgba(31,31,51,*)` 与 `rgba(10,10,51,*)`。复刻时按原文照抄，不要统一成纯黑。
- 淘宝的浮层圆角是 `8px`（popover）与 `12px`（modal），底部抽屉官方 `main.css` 中为 `18px 18px 0 0`。

### 底部抽屉 Bottom Sheet

移动端淘宝的次级操作用底部抽屉，圆角 18px。

| 状态 | 表现 |
|---|---|
| default | 背景 `#FFFFFF`，圆角 `18px 18px 0 0`（官方 `main.css` 中 `border-radius:18px 18px 0 0` 出现 2 次），叠在 `rgba(0,0,0,.75)` 蒙层上（官方 `.dislike-reason-overlay` 实测值） |
| 左侧抽屉 | 官方 `main.css` 中另有 `border-radius:0 0 0 18px`，说明存在左侧滑出面板形态 |
| drag handle | 官方未公开 handle 尺寸。推荐 `4px × 36px`、色 `#D6D6D6`（`--tbpc-border-color`）、居中，**需人工复核** |

```css
.tb-sheet{ background:#FFFFFF; border-radius:18px 18px 0 0; box-shadow:none; }
.tb-sheet__handle{ width:36px; height:4px; border-radius:2px; background:#D6D6D6; margin:8px auto 0; }
.tb-sheet--left{ border-radius:0 0 0 18px; }
```

## 5. Layout Principles

淘宝是 8px 基准的栅格系统，但真实约束不是 8px 而是「信息量」。首页的密度由金刚区（10 个图标一行）、轮播 banner、双列/四列商品网格共同决定；商品卡内部 padding 12px，列间距 8~12px。淘宝的布局目标是让一屏装下尽可能多的可点击商品。

淘宝 PC 首页主容器上限 `max-width:1264px`（官方声明），另有 `min-width:1120px` / `min-width:1200px` / `min-width:912px` 三档下限；内容区栅格列数官方未公开。移动端为双列瀑布流或等高双列网格，列间距 8px，外边距 12px。以下具体数值为按官方 CSS 中出现的 padding/radius 量级归纳的推荐值，**官方未公开布局 token，需人工复核**。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| xs | `4px` | 标签内纵向 padding、角标偏移、标签间距（官方 `padding:4px` 2 次、`gap:4px` 5 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| sm | `8px` | 卡片列间距、图标与文字间距（官方 `gap:8px` 3 次、`padding:8px 12px` 9 次、`border-radius:8px` 45 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| md | `12px` | 卡片内 padding、卡片圆角大档位（官方 `padding:12px` 3 次、`gap:12px` 4 次、`padding:5px 12px` 3 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| lg | `16px` | 区块内间距、列表项左右 padding（官方 `padding:16px` 3 次、`padding:0 16px` 3 次、`gap:16px` 3 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| xl | `20px` | 区块间距（官方 `padding:20px` 1 次、`gap:20px` 2 次、`padding:40px 20px` 1 次） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| 2xl | `24px` | 大区块间距。**官方 CSS 中未找到 padding/gap 声明，为推荐值，需人工复核** | — |
| 3xl | `32px` | 频道区块间距。**官方 CSS 中未找到 padding/gap 声明，为推荐值，需人工复核** | — |
| section | `48px` | 页面级区块间距。**官方 CSS 中未找到 padding/gap 声明，为推荐值，需人工复核** | — |

### 栅格与容器

- PC 首页主容器上限 `max-width:1264px`（**官方声明，已核实**）；同时存在 `min-width:1120px` / `min-width:1200px` / `min-width:912px` 三档下限。**栅格列数（24 列 / 四列）官方未公开，需人工复核**
- PC 商品网格：四列为主（每列约 280px），大促会场可切到五列/六列。
- 移动端商品网格：双列等高，列间距 8px，页面外边距 12px。
- 金刚区：移动端一行 5 个图标（每行 10 个时折成两行），图标 48px，文字 12px。
- 搜索栏固定在首屏顶部，PC 端高度 40px，移动端 44px（含安全区）。
- 商品卡内信息固定五层：图 → 标题 → 卖点标签 → 价格 → 销量，层间间距 4px / 8px。
- 底部 tab 栏高度 50px（移动端），图标 24px + 文字 10px。

### 留白哲学

- 留白让位于信息量。淘宝不是「留白即高级」的系统——留白只用在区块之间，不在卡片内部。
- 卡片内部 padding 固定 12px，不要为了「呼吸感」放大到 16px 以上，那会直接减少一屏的商品数。
- 促销区允许零留白：满减标签、倒计时、价格紧贴在一起，这本身就是促销语言。
- 金色/会员场景是唯一允许大面积留白的频道——因为它要传达「品质」而不是「便宜」。
- 页面底色 `#F5F5F5` 与卡片 `#FFFFFF` 的 4% 亮度差就是主要的分隔手段，不要额外加边框。

## 6. Depth & Elevation

淘宝的深度策略是**重阴影 + 双层投影**。这与小红书那类「零阴影」系统完全相反：促销页背景本身已经足够嘈杂，浅淡的单层投影会被吞掉，所以官方浮层直接用 `0 20px 40px 0 rgba(0,0,0,.08),0 12px 24px 0 rgba(0,0,0,.2)` 这种「远淡近浓」的双层组合——外层大范围低透明度铺开，内层小范围高透明度收紧。

值得注意的是官方阴影用了**两种墨色**：一套是纯黑 `rgba(0,0,0,*)`，另一套是带蓝紫倾向的 `rgba(31,31,51,*)` 与 `rgba(10,10,51,*)`。蓝紫墨阴影在暖色（橙红）页面上不会显得脏，这是淘宝在暖色主色系统里处理阴影的做法。默认态的卡片仍然是无阴影的，阴影只在浮层和抬升态出现。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat (0) | `none` | 默认态——商品卡、标签、按钮、列表项 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Raised (1) | `0 12px 36px 0 rgba(31,31,51,.12)` | 卡片抬升态（蓝紫墨阴影） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Popover (2) | `0 8px 32px 0 rgba(10,10,51,.12), 0 0 16px 0 rgba(0,0,0,.04)` | 下拉浮层、tooltip、气泡（双层投影） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Modal (3) | `0 20px 40px 0 rgba(0,0,0,.08), 0 12px 24px 0 rgba(0,0,0,.2)` | 居中大弹窗、大促会场浮层（最重一级） | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Scrim（全屏蒙层） | `rgba(0,0,0,.75)` | **官方实测**：`.dislike-reason-overlay{background:rgba(0,0,0,.75);border-radius:12px;padding:16px}`。弹窗 scrim（`.hyper-mask`）只声明定位未给背景色，**需人工复核** | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Img Mask（图片蒙层） | `rgba(0,0,0,.08)` | **官方实测**：`.img-mask` / `.resource-img-mask` / `.resource2-img-mask` 的 hover 蒙层 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |
| Cover Gradient（封面渐变） | `linear-gradient(180deg,transparent,rgba(0,0,0,.4))` | **官方实测**：`.business-entry-live-card-inner-mask`，高 30px，直播卡底部渐变 | [来源](https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css) |

## 7. Do's and Don'ts

### Do

- ✅ 把 `#FF5000` 用在钱和按钮上：价格、促销标签、主 CTA、购物车角标、倒计时。
- ✅ 在带底色的容器里用 alpha 版文字色（`rgba(0,0,0,.88)` / `.52` / `.40`），不要用实色灰。
- ✅ 促销区底色用 `#FFF1EB`，描边用 `#FFD5C2`，这三个 token（`#FF5000` / `#FFF1EB` / `#FFD5C2`）是淘宝主题的完整三角。
- ✅ 正文默认 `14px / 22px / 400`，标题 `16px / 24px / 500`，大标题 `20px / 32px / 600`。
- ✅ 标签圆角写 `4px`，按钮与卡片圆角写 `8px`，大容器写 `12px`。**不要给按钮写 1000px 胶囊**——官方 1000px 只用于滚动条。
- ✅ 浮层用双层阴影，不要用单层淡影——暖色页面会吞掉它。
- ✅ 禁用态背景用 `rgba(255,80,0,.5)`（官方 `.follow-shop-btn:disabled`），hover 用 `#FF6633`，active 用 `#E64500`。
- ✅ 会员/品质场景单独用金色 `#B88449`，与橙红促销严格隔离。
- ✅ 价格用 700 字重 + 主题色 + 大字号，让它在任何缩放下都是全页最重的文字。
- ✅ 中文用 `PingFang SC`，拉丁数字用 `Inter V`；`AlibabaSans102v1TaoBao-Bold` 必须带 `sans-serif` fallback。

### Don't

- ❌ 不要引入第二个饱和主色。淘宝只有一个橙红；第二个饱和色会立刻把界面变成「拼多多感」或「京东感」。
- ❌ 不要把天猫红 `#FF0036` 当淘宝主色用——它只属于天猫入口。
- ❌ 不要把金色 `#B88449` 用作促销强调。金色是会员/品质，不是便宜。
- ❌ 不要给卡片加 1px 描边来分隔。分隔靠 `#F5F5F5` 页面底色。
- ❌ 不要用 `9999px` 或 `1000px` 写按钮圆角——官方按钮圆角是 `8px`，`1000px` 只出现在滚动条上。
- ❌ 不要在中文界面里用 Inter / Roboto / Helvetica 当主字体族。Inter V 只用于拉丁与数字。
- ❌ 不要用 32px 以上的英雄字号。淘宝字阶上限是 20px（大促主视觉除外）。
- ❌ 不要假设继承 `line-height: 1.5`——官方以 px 硬编码行高为主（22/24/18/16/28/32px）。
- ❌ 不要用纯灰 `rgba(0,0,0,.04)` 做主色按钮禁用底——官方用的是主色 50% alpha `rgba(255,80,0,.5)`。
- ❌ 不要为了「呼吸感」把卡片 padding 放大到 16px 以上——那会减少一屏商品数，破坏货架密度。
- ❌ 不要把阴影统一成纯黑。蓝紫墨阴影 `rgba(31,31,51,.12)` 是官方的一半。
- ❌ 不要用 `#33C900` 做成功色——官方 CSS 中不存在（实测 0 次）；官方成功终态是 `#4CAF50`。
- ❌ 不要用 `rgba(0,0,0,.52)` 做蒙层——官方全屏蒙层实测为 `rgba(0,0,0,.75)`。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| Small PC | 912px ~ 1119px | 主容器收窄，侧栏折叠 | **官方声明，已核实**：`@media screen and (min-width:912px)` |
| Laptop | 1120px ~ 1199px | 主容器 1120px 起 | **官方声明，已核实**：`min-width:1120px` |
| Desktop | 1200px ~ 1264px | 主容器 1200px 起，1264px 封顶 | **官方声明，已核实**：`min-width:1200px`、`max-width:1264px`、`@media screen and (max-width:1200px)`、`@media screen and (max-width:1264px)` |
| 矮屏 | 视口高度 < 999px | 首屏元素收紧 | **官方声明，已核实**：`@media screen and (max-height:999px)` |
| Mobile | < 750px | 单列，双列商品网格，金刚区 5 图标/行 | 750px 为淘宝设计稿通用基准，**官方 PC CSS 中不存在，需人工复核** |

### 触控目标

- 移动端最小触控目标 44×44px；金刚区图标 48px 视觉 + 48px 热区。
- 底部 tab 栏高度 50px，图标 24px + 文字 10px，每个 tab 热区 50×(视口宽/5)。
- 搜索框移动端高度 44px，搜索按钮高 36px 且热区外扩到 44px。
- 价格与促销标签不可作为唯一点击热区——商品卡整体可点，热区为整张卡。

### 折叠策略

- PC 四列商品网格 → 平板三列 → 移动端双列，列间距保持 8px 不变。
- PC 侧边分类导航在 < 1190px 时收起为顶部横向滚动分类条。
- 金刚区在窄屏从 10 图标/行折成 5 图标 × 2 行，图标尺寸不变。
- 大促会场的多栏楼层在移动端塌成单列纵向堆叠，楼层间距从 32px 收到 16px。

### 移动端字号

移动端正文保持 14px/22px，不缩小到 13px 以下。辅助文字 12px/16px 是下限。价格整数部分移动端可从 20px 降到 18px（`fs-18` 档位），但字重必须保持 700。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary: #FF5000;   /* 主题色 / 主 CTA / 价格 */
--primary-hover: #FF6633;   /* 官方 hover（已核实，#f63） */
--primary-active: #E64500;   /* 官方 active（已核实） */
--primary-disabled: rgba(255,80,0,.5);   /* 官方 disabled（已核实） */
--primary-tint: #FFF1EB;   /* 主题浅底 / 选中背景 */
--primary-border: #FFD5C2;   /* 主题描边 */
--primary-alpha: #FF500015;   /* 极淡主题底纹（约 8% alpha） */
--gold: #B88449;   /* 会员 / 品质场景 */
--text-1: #1F1F1F;   /* 标题与正文（alpha: rgba(0,0,0,.88)） */
--text-2: #7A7A7A;   /* 副标题（alpha: rgba(0,0,0,.52)） */
--text-3: #999999;   /* 元数据（alpha: rgba(0,0,0,.40)） */
--text-disabled: #CCCCCC;   /* 禁用 / 占位符 */
--bg-disabled: rgba(108,20,20,.2);   /* 暖调禁用底 */
--border: #D6D6D6;   /* 描边（alpha: rgba(0,0,0,.16)） */
--divider: #EBEBEB;   /* 分割线（alpha: rgba(0,0,0,.08)） */
--bg-1: #F5F5F5;   /* 页面底色 */
--bg-2: #F7F7F7;   /* 区块底色 */
--bg-3: #FAFAFA;   /* 最浅 hover 底 */
--surface: #FFFFFF;   /* 卡片 / 弹窗 */
--danger: #FF4D4F;   /* 必填星号 / 错误提示文字（已核实） */
--success: #4CAF50;   /* 官方成功终态底色（已核实） */
--error: #F44336;   /* 官方失败终态底色（已核实） */
--tmall-red: #FF0036;   /* 天猫入口专用，非淘宝主色 */
```

### 速查字阶

- 字体：`PingFang SC, Inter V, Inter, -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, 'Microsoft YaHei', sans-serif`
- 数字/价格：`Inter V, Inter, -apple-system, BlinkMacSystemFont, Arial, sans-serif`
- 展示标题：`AlibabaSans102v1TaoBao-Bold, sans-serif`（私有字体，必须带 fallback）
- 主正文：14px / 400 / 22px（全站最常用配对）
- 强调正文 / 按钮：14px / 500 / 22px
- 区块标题：16px / 500 / 24px
- 页面标题：20px / 600 / 32px
- 辅助 / 销量：12px / 400 / 16px（宽松版 18px）
- 价格整数：20px / 700；价格小数与符号：12px / 700
- 字重四档：400 / 500 / 600 / 700（700 仅大促与价格）

### 组件一行式

```css
/* 主按钮 */
background:#FF5000; color:#FFFFFF; border:0; border-radius:8px; padding:5px 12px; font-size:14px; font-weight:500; line-height:22px;
/* 主题描边按钮 */
background:#FFFFFF; color:#FF5000; border:1px solid #FFD5C2; border-radius:8px;
/* 主题浅底按钮 */
background:#FFF1EB; color:#FF5000; border:0; border-radius:8px;
/* 禁用按钮 */
background:rgba(255,80,0,.5); cursor:not-allowed;
/* 价格（整数 + 小数） */
color:#FF5000; font-weight:700; font-family:'Inter V','PingFang SC',sans-serif;  /* 整数 20px/28px，小数 12px/28px */
/* 划线原价 */
font-size:12px; font-weight:400; color:#999999; text-decoration:line-through;
/* 商品卡片 */
background:#FFFFFF; border-radius:8px; border:0; box-shadow:none;  /* 页面底 #F5F5F5 提供分隔 */
/* 促销标签（实底） */
background:#FF5000; color:#FFFFFF; border-radius:4px; padding:2px 6px; font-size:12px; font-weight:500;
/* 促销标签（浅底） */
background:#FFF1EB; color:#FF5000; border-radius:4px; padding:2px 6px; font-size:12px;
/* 数字角标 */
min-width:16px; height:16px; border-radius:1000px; background:#FF5000; color:#FFFFFF; font-size:10px; font-weight:700;
/* 搜索框 */
background:#FFFFFF; border:1px solid #D6D6D6; border-radius:8px; height:40px;  /* 内部按钮 #FF5000 圆角 8px */
/* 浮层 */
background:#FFFFFF; border-radius:8px; box-shadow:0 8px 32px 0 rgba(10,10,51,.12), 0 0 16px 0 rgba(0,0,0,.04);
/* 大弹窗 */
background:#FFFFFF; border-radius:12px; box-shadow:0 20px 40px 0 rgba(0,0,0,.08), 0 12px 24px 0 rgba(0,0,0,.2);
/* 底部抽屉 */
background:#FFFFFF; border-radius:18px 18px 0 0; box-shadow:none;
/* 页面画布 */
background:#F5F5F5; color:#1F1F1F; font-family:'PingFang SC',sans-serif; font-size:14px; line-height:22px;
```

### 可直接复制的 Prompt

1. 做一个淘宝风格的双列商品流页面：页面底色 `#F5F5F5`，卡片 `#FFFFFF`、圆角 8px、无阴影无边框，列间距 8px、外边距 12px；卡片图片顶到上边缘只裁上方两角，卡片内 padding 12px；标题 `14px/400/22px` `#1F1F1F` 最多两行；促销标签浅底 `#FFF1EB` 文字 `#FF5000` 圆角 4px `padding:2px 6px` `12px/500`；价格整数 `20px/700` `#FF5000`、小数 `12px/700` 同色、划线原价 `12px/400` `#999999` `line-through`；销量 `12px/16px` `#999999`。全页只有 `#FF5000` 一个饱和色。
2. 做一个淘宝风格的商品详情页顶部：搜索栏白底 `#FFFFFF`、`1px solid #D6D6D6` 描边、圆角 8px、高 40px，右侧搜索按钮 `background:#FF5000; border-radius:8px; height:32px; padding:0 20px; font-size:14px; font-weight:500`（圆角写 8px，按官方实测；官方 `1000px` 只用于滚动条）；下方轮播图占满宽度；再下方价格区底色 `#FFF1EB`，价格整数 `20px/700` `#FF5000`、划线价 `12px` `#999999`、右侧倒计时标签实底 `#FF5000` 白字圆角 4px；商品标题 `16px/500/24px` `#1F1F1F`；卖点行 `12px/16px` `#7A7A7A`；在带底色的容器里文字改用 alpha 版 `rgba(0,0,0,.88)` / `.52` / `.40`，不要用实色灰。
3. 做一个淘宝风格的大促会场楼层：楼层标题 `20px/600/32px` `#1F1F1F` 左侧配实底促销标签（`#FF5000` 白字 圆角 4px）；楼层内四列商品网格，列间距 8px，卡片 `#FFFFFF` 圆角 8px；每张卡片底部一条主题描边按钮 `background:#FFFFFF; color:#FF5000; border:1px solid #FFD5C2; border-radius:1000px; height:32px; font-size:14px`；楼层整体底色 `#F5F5F5`，楼层间距 32px。促销标签一屏内实底最多 2 个，其余用浅底或描边。
4. 做一个淘宝风格的领券弹窗：蒙层 `rgba(0,0,0,.75)`（官方 `.dislike-reason-overlay` 实测），弹窗 `#FFFFFF` 圆角 12px，阴影 `0 20px 40px 0 rgba(0,0,0,.08), 0 12px 24px 0 rgba(0,0,0,.2)`（双层投影，不要单层淡影——暖色页面会吞掉它）；标题 `18px/600/28px` `#1F1F1F`；券面左侧金额 `20px/700` `#FF5000` 配 `12px/700` 货币符号，右侧券说明 `14px/400/22px` `#7A7A7A`；券面底色 `#FFF1EB`、描边 `1px solid #FFD5C2`、圆角 8px；底部主按钮 `background:#FF5000; border-radius:8px; height:40px; font-size:16px; font-weight:500`，hover `#FF6633`、active `#E64500`；关闭按钮 `12px` `#999999`；禁用态按钮背景用 `rgba(255,80,0,.5)`（官方 `.follow-shop-btn:disabled` 实测），而不是纯灰。
5. 做一个淘宝风格的会员（88VIP）频道页，与促销频道形成对比：页面底色改用暖调 `#FAF8F5`，主强调色从 `#FF5000` 换成金色 `#B88449`（`--tbpc-gold-theme-color`），会员标签描边 `1px solid #B88449` 文字 `#B88449` 圆角 4px；卡片 `#FFFFFF` 圆角 12px（比促销页的 8px 更圆），卡片间距 16px（比促销页的 8px 更松）；标题 `20px/600/32px` `#1F1F1F`，权益说明 `14px/400/22px` `#7A7A7A`；**整页不出现 `#FF5000`**——金色与橙红严格隔离。

### 需人工复核项

- **按钮 hover / pressed / disabled —— 已核实（2026-11 复核实抓）**：官方 `543.css` 中 `.my-follow-empty-btn{background-color:#ff5000;border-radius:8px;padding:5px 12px;transition:all .2s}` 配 `:hover{background-color:#f63}`（即 `#FF6633`）与 `:active{background-color:#e64500}`；`.follow-shop-btn{background:#ff5000;border-radius:8px;height:32px;padding:8px 12px}` 配 `:hover{background:#e64500}` 与 `:disabled{background:rgba(255,80,0,.5);cursor:not-allowed}`。**更正**：本文原 hover 值 `#FF6100` 在官方 CSS 中不存在（实测 0 次），已改为官方 `#FF6633`；原 disabled 值 `rgba(108,20,20,.2)` 未在任何按钮选择器上出现，已改为官方 `rgba(255,80,0,.5)`。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **状态色语义 —— 已核实（2026-11 复核）**：`#4CAF50` = `.follow-shop-btn-success{background:#4caf50;cursor:default}`，`#F44336` = `.follow-shop-btn-error{background:#f44336;cursor:default}`（关注操作的成功/失败终态，**不是 Material 遗留色**）；`#FF4D4F` = `.QuestionTitle .star{color:#ff4d4f}`（必填星号）与 `.MultipleChoiceQuestion .tips{color:#ff4d4f}`；`#FF2626` = `.longTextQuestionWrapper .tips{color:#ff2626}` 与 `.imgUploadQuestionWrapper .tips{color:#ff2626}`（校验提示文字，**不是按压态**）。**更正**：原「Success `#33C900`」在官方 CSS 中实测 0 次，已删除。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **圆角语义 —— 部分已核实**：8px 已确认用于主按钮（`.my-follow-empty-btn` / `.follow-shop-btn` / `.suggestPop .rightButton` 均 `border-radius:8px`）、卡片、浮层；4px 已确认用于标签（`.channelNewTag{border-radius:4px;height:16px;font-size:10px}`、`.tb-pick-content-item .login-guide{border-radius:4px}`）；10px 用于角标（`.client-home-taocoin-enter-info-icon-span{border-radius:10px;height:20px}`）；12px / 18px 18px 0 0（抽屉）尚未确认具体组件。**更正**：官方 `border-radius:1000px` 的 5 处声明**全部在 `::-webkit-scrollbar-thumb` / `::-webkit-scrollbar-track` 上**，按钮不是胶囊——本文原「按钮写 1000px」是错误结论，已更正为 8px。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **字重与行高的配对 —— 部分已核实**：官方 CSS 中 `font-size` / `font-weight` / `line-height` 无成对字阶 token 表，配对仍按频次归纳（14px×66 / 22px×47；16px×26 / 24px×18；12px×31 / 16px×19），**仍需人工复核**。但已核实两组具体配对：`.follow-shop-btn{font-size:12px;font-weight:500;line-height:16px;height:32px;padding:8px 12px}` 与 `.my-follow-empty-btn{font-size:14px;padding:5px 12px}`（行高继承 22px 档）。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **8px / 10px 档位的字重与行高**：官方 CSS 中未找到配对声明，本文写 `需人工复核`。
- **间距刻度 —— 部分已核实**：官方 `543.css` + `fdabd03d.css` 中实际 padding 声明为 `8px 12px`（9 次）、`0 16px`（3 次）、`16px`（3 次）、`12px`（3 次）、`5px 12px`（3 次）、`4px`（2 次）、`20px`（1 次）、`40px 20px`（1 次）；gap 为 `4px`（5 次）、`12px`（4 次）、`8px`（3 次）、`16px`（3 次）、`20px`（2 次）、`2px`（3 次）。**因此 4/8/12/16/20px 五档有官方声明支撑**；`24px` / `32px` / `48px` 三档在官方 CSS 中未找到 padding/gap 声明，仍为推荐值，**需人工复核**。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **栅格列数与容器宽度 —— 部分已核实**：官方 CSS 中有 `min-width:912px` / `min-width:1120px` / `min-width:1200px` / `max-width:1264px` 与 `@media screen and (max-width:1264px)`。**因此主容器上限 1264px 有官方声明**（非此前推断的 1190px）；栅格列数（24 列 / 四列）官方未公开，**仍需人工复核**。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **响应式断点 —— 部分已核实**：官方 CSS 中实际存在 4 条媒体查询：`@media screen and (min-width:912px)`、`@media screen and (min-width:1120px)`、`@media screen and (min-width:1200px)`、`@media screen and (max-width:1200px)`、`@media screen and (max-width:1264px)`、`@media screen and (max-height:999px)`。**此前「未发现任何断点 token」的结论有误，已更正**。但 750px 移动端断点在官方 PC CSS 中不存在，仍为推荐值，**需人工复核**。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **蒙层色 —— 部分已核实**：官方 `543.css` 中有 3 处明确的蒙层声明：`.dislike-reason-overlay{background:rgba(0,0,0,.75);border-radius:12px;padding:16px}`（全屏反馈浮层）、`.tb-pick-content-item.new-hover:hover .img-mask{background-color:rgba(0,0,0,.08)}` 与 `.resource-img-mask{background-color:rgba(0,0,0,.08)}`（图片 hover 蒙层）、`.business-entry-live-card-inner-mask{background-image:linear-gradient(180deg,transparent,rgba(0,0,0,.4));height:30px}`（直播卡底部渐变）。**此前推荐的 `rgba(0,0,0,.52)` 未在蒙层选择器上出现**；官方全屏蒙层实测为 `rgba(0,0,0,.75)`。弹窗 scrim（`.hyper-mask`）只声明了定位，未给背景色，**仍需人工复核**。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **输入框 focus / hover / disabled 态**：官方未公开。本文 `#FF5000` focus 边框、`rgba(0,0,0,.16)` hover 边框、`#F5F5F5` disabled 底均为推荐值，**需人工复核**。
- **按钮高度 / 搜索框高度 / 底部 tab 高度**：官方 `.follow-shop-btn` 实测 `height:32px`（唯一有官方高度的主色按钮）；搜索框 40px 与底部 tab 50px 仍为推荐值，官方未公开，**需人工复核**。
- **卡片 hover 阴影 —— 已核实使用场景**：官方 `543.css` 原文 `.tb-pick-feeds-container.not-login .card-container[data-type=item]:hover,.tb-pick-feeds-container.not-login .tbpc-col[data-type=item]:hover{border-radius:20px;box-shadow:0 12px 36px 0 rgba(31,31,51,.12)}`——**该阴影确实是卡片 hover 态**，本文此前的疑虑可解除。来源：https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- **底部抽屉 drag handle**：`4px × 36px` / `#D6D6D6` 为推荐值，官方未公开，**需人工复核**。
- **深色模式**：`palette.dark.pairs` 的深色列与 `preview.dark` 的 17 个键**全部为推导值，非官方，需人工复核**。淘宝官方 `--tbpc-*` 主题未声明 dark token，抓取的 CSS 中不存在 dark 媒体查询。
- **preview 色板**：`preview.light` 中 `primary` (`#FF5000`)、`primary_hover` (`#FF6633`)、`primary_active` (`#E64500`)、`text` (`#1F1F1F`)、`text2` (`#7A7A7A`)、`text3` (`#999999`)、`line` (`#EBEBEB`)、`bg` (`#F5F5F5`)、`surface` (`#FFFFFF`)、`primary_tint` (`#FFF1EB`) 已为官方值；`on_primary` / `fill` / `fill_hover` / `fill_active` / `input_bg` / `elev1` / `elev2` 及全部 dark 键为推导值，**需人工复核**。
- **此前研究前提已被推翻**：`_research/tokens-a.json` 中「淘宝主色无官方来源、`#FF5000` 为第三方来源不可采信」的结论**不成立**。`https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css` 是淘宝官网 `https://www.taobao.com` 直接引用的官方 CSS，其中显式声明 `--tbpc-primary-theme-color:#ff5000!important`、`--tbpc-price-color:#ff5000`。建议同步修正 `_research/tokens-a.json`。
- **淘宝开放平台《设计规范》页面**：`https://developer.alibaba.com/docs/doc.htm?treeId=624&articleId=118323&docType=1` 实抓后仅发现 `#5EB5FE`（出现 2 次），正文确实无可提取色盘 hex。本次改用官网线上 CSS 作为官方来源，该文档页仅作背景参考。
- **2026-11 复核抓取失败记录**：`https://m.taobao.com` 未抓取（本次未执行）；`https://www.tmall.com` 未抓取（本次未执行）；阿里开源组织仓库列表 `https://api.github.com/orgs/alibaba/repos?per_page=100` 未抓取（本次未执行）。本次官方值全部来自已确认 HTTP 200 的 4 个 alicdn CSS 文件。

### 来源

- https://www.taobao.com/
- https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/main.css
- https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/543.css
- https://g.alicdn.com/code/npm/@ali/pegasus-project-tbhome-2024/1.11.41/css/fdabd03d.css
- https://g.alicdn.com/tbpc/font/1.0.0/index.umd.es5.production.css
- https://developer.alibaba.com/docs/doc.htm?treeId=624&articleId=118323&docType=1
