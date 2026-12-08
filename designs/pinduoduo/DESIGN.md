# 拼多多 DESIGN.md

> 正红 #E02E24 + 0.02rem 极小圆角：把促销密度做到物理极限

> 目录：`designs/pinduoduo/` · 分类：电商与本地生活

## 1. Visual Theme & Atmosphere

拼多多的界面是一张被压到极限的促销海报。它不追求「好看」，追求「便宜」被立刻相信。首页一屏之内可以塞进搜索栏、二十四个分类词条、六到八个入口图标、限时秒杀倒计时、补贴多人团、多多果园入口和一组滚动商品流——所有元素都在争夺同一个注意力预算，而系统用正红 `#E02E24` 作为唯一的裁决者：谁红谁重要。

配色策略是「正红 + 纯白 + 极少灰」。官方 CSS 中 `#E02E24` 出现 25 次、`#FFFFFF` 与 `#FCFCFC` 合计 24 次，而灰阶只有 `#151516`（13 次）、`#9C9C9C`（12 次）、`#444444`（HTML 中 45 次）三档。没有任何第二个饱和色参与主流程——唯一的例外是 `#25B513` 绿（HTML 中 16 次）与一组金色渐变 `linear-gradient(135deg,#e9c68c,#f8e2bd 50%,#eaca93)`，后者专属于「黑卡/省钱月卡」这类付费身份体系。绿色只用于保障类信息（正品保障、极速退款、可提现），金色只用于付费身份——两者都有严格的语义边界，绝不与正红混用。这套「一主色 + 两限定色」的分工是拼多多与淘宝「单色 + alpha 中性色」策略的根本差异。

形态语言是**极小圆角**。官方 CSS 中 `border-radius:.02rem` 出现 14 次，是全站最常用的圆角值——在 100px 基准下等于 2px。这与小红书、淘宝的胶囊/中圆角完全相反：拼多多的圆角小到几乎看不见，因为圆角会带来「精致感」，而拼多多要的是「量大管饱」的货架感。按钮与卡片几乎都是直角或 2px 微圆角，唯一的例外是数字角标用 `.09rem` 或 `50%`——它要读成圆点而不是方块。

排版是 rem 驱动的全屏缩放体系。`html{font-size:128px}` / `110.4px` / `109.87px` 说明官方按设备宽度动态设置根字号，字号写成 `.12rem`（12px 等效，出现 17 次）、`.14rem`（11 次）、`.11rem`（7 次）。字重以 700 为主（15 次）——这是三个品牌里最「重」的排版，因为要在极小字号下保持可读。行高多为 1（13 次）与 1.2，压得极紧。字体栈是完整的跨平台链 `PingFang SC, Helvetica, STHeiti STXihei, Microsoft YaHei, Microsoft JhengHei, Arial`，另有一个内嵌的 `pingfangsc-regular` @font-face 别名——它不能单独引用。

**关键词：** 正红主导 / 极小圆角 / 促销密度 / rem 全屏缩放 / 重字重 / 纯白货架 / 限时紧迫

**情绪：** 便宜 / 热闹 / 紧迫 / 直给 / 管饱

**信息密度：** 三个品牌中最高。首页首屏可容纳 40~60 个可点击元素：搜索栏 + 24 个横向分类词 + 6~8 个金刚区图标 + 限时秒杀倒计时条 + 3~4 个入口卡 + 2~3 张商品卡。商品卡内含 4~6 行信息（标题、标签、价格、已拼件数、按钮）。

**设计哲学：**

- 正红只有一个：`#E02E24`。价格、按钮、倒计时、角标、已拼人数全部用它，不做语义区分。
- 圆角小到 2px。`border-radius:.02rem` 是默认值——不要给拼多多加圆角感，那会立刻变成淘宝或小红书。
- 字重要重。700 出现 15 次、400 出现 9 次、500 出现 8 次、600 出现 5 次——700 是主力，不是强调。
- 字号用 rem 写，不写 px。根字号由 `html{font-size:...}` 按设备宽度动态设定，写死 px 会破坏官方缩放。
- 行高压到 1 或 1.2。`line-height:1` 出现 13 次——文字要挤在一起，才有「信息量大」的感觉。
- 金色渐变是身份色，不是促销色。它只给省钱月卡/黑卡这类付费权益用，绝不与正红混用。

**Key Characteristics:**

- 正红 `#E02E24`（CSS 中 25 次），同时承担价格 / 按钮 / 倒计时 / 角标 / 已拼人数
- **官方 active 态**：`background-color:#C51E14` + `color:#EDBBB8`（`.pdd-go-to-app:active`，已核实）
- 正红中间阶 `#DA2E24`（1 次，PC 版悬浮按钮 `.pdd-go-to-app-pc` 底色，**不是 hover**）与浅阶 `#FF6969`（1 次，语义未确认）
- **官方无 `:hover` 规则**（移动端为主，全文 `:hover` 出现 0 次），也**无 `:disabled` 规则**
- 促销渐变 `linear-gradient(90deg,#ef4961 0,#ff634a)`，唯一的红色渐变
- 灰阶只有三档：`#151516`（主文字）、`#58595B` / `#444444`（次级）、`#9C9C9C`（弱化）
- 默认圆角 `.02rem`（约 2px，出现 14 次），大档位 `.04rem`（4px）/ `.08rem`（8px）
- 表面 `#FFFFFF` / `#FCFCFC`（9 次），填充 `#F4F4F4` / `#F8F8F8` / `#FAFAFA` / `#EDEDED`
- 绿色 `#25B513`（HTML 中 16 次，**官方 CSS 中实测 0 次**），用于成功/保障/可提现类信息
- **官方 CSS 中不存在任何状态色 token**（成功绿/警示黄/信息蓝均无），错误态直接复用正红
- 金色身份渐变 `linear-gradient(135deg,#e9c68c,#f8e2bd 50%,#eaca93)` + 金色文字 `#683B03` / `#7E4500` / `#572600`
- 根字号动态：`html{font-size:128px}` / `110.4px` / `109.8666666667px`
- 字重 700 为主力（15 次），`line-height:1` 出现 13 次

## 2. Color Palette & Roles

全部色值取自拼多多官方移动端站点 `https://mobile.yangkeduo.com/` 线上生产环境的官方 CSS：`https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css`（`pddpic.com` 为拼多多官方静态资源域），以及该页面 HTML 中的内联样式。**此前研究中「拼多多主色 `#FC475D` 来自第三方 color5.com、非官方」的结论已被推翻：官方 CSS 中 `#E02E24` 出现 25 次，是拼多多真正的官方主色。**

### 品牌与促销色 Brand & Promo

拼多多只有一个饱和红。它不做语义区分——价格是红的、按钮是红的、倒计时是红的、已拼人数也是红的。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Primary Red | `#E02E24` | **官方主色**。价格数字、主 CTA、倒计时底、角标、已拼人数。CSS 中出现 25 次，HTML 中 24 次 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Red Dark | `#C51E14` | **官方 active 值，已核实**：`.pdd-go-to-app:active{color:#edbbb8;background-color:#c51e14}`。主色按钮的按压态 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Red Mid | `#DA2E24` | 正红中间阶（CSS 中 `background-color:#da2e24`，1 次，仅出现在 `.pdd-go-to-app-pc` 的 PC 版悬浮按钮底色）。**不是 hover 态——官方 hover 态在移动端 CSS 中不存在，需人工复核** | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Red Light | `#FF6969` | 正红浅阶（CSS 中 `background-color:#ff6969!important`，1 次）。**未在任何按钮选择器上出现，语义未确认，需人工复核** | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Promo Gradient | `linear-gradient(90deg,#EF4961 0,#FF634A)` | 促销渐变（CSS 中 `background:linear-gradient(90deg,#ef4961 0,#ff634a)`）。用于大促按钮与横幅 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Red Tint | `#FDF0F0` | 正红极浅底（CSS 中 `background-color:#fdf0f0`）。用于价格区浅底、选中态背景 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Red Tint Text | `#EDBBB8` | **官方 active 文字色，已核实**：`.pdd-go-to-app:active{color:#edbbb8;background-color:#c51e14}`——按压态下文字从 `#FFFFFF` 降为 `#EDBBB8` | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |

### 文字与线条 Text & Line

拼多多的灰阶比淘宝、小红书都少——只有三档实色，没有 alpha 体系。这让它的文字在彩色底上不如淘宝灵活，但换来了更快的渲染与更硬朗的对比。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Grey 200 / 主文字 | `#151516` | `var(--color_grey_200,#151516)`。标题与正文主文字。CSS 中出现 13 次。**不是纯黑**，是带极轻微冷调的近黑 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Grey 450 / 次文字 | `#58595B` | `var(--color_grey_450_2,#58595b)`。次级文字、商品卖点。CSS 中出现 4 次 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Grey Mid | `#444444` | 次级文字（HTML 中出现 45 次，是 HTML 层最常用的灰）。CSS 中未直接出现 | [来源](https://mobile.yangkeduo.com/) |
| Grey 弱化 | `#9C9C9C` | 弱化文字、已拼件数、划线原价。CSS 中出现 12 次 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Grey 深弱化 | `#777777` | 次弱化文字（CSS 中 `color:#777` 出现 4 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Grey 辅助 | `#666666` | 辅助文字（CSS 中 `color:#666` 出现 4 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Grey 禁用 | `#333333` | 深灰（CSS 中 `color:#333` 出现 2 次）。角色为推断，**需人工复核** | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Line 1 | `#E0E0E0` | 描边与分割线（CSS 中出现 3 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Line 2 | `#EDEDED` | 分割线（CSS 中出现 4 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Line 3 | `#E8E8E8` | 分割线（CSS 中出现 2 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |

### 背景与表面 Background & Surface

白与极浅灰交替。`#FCFCFC` 出现 9 次，是拼多多特有的「不是纯白的白」——用它做卡片底，可以在纯白页面上形成极轻的分区。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| White | `#FFFFFF` | 页面与卡片表面（CSS 中 `background-color:#fff` 出现 19 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Off White | `#FCFCFC` | 卡片/区块底（CSS 中出现 9 次）。拼多多特有的近白，用于在纯白页上分区 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Fill 1 | `#FAFAFA` | 最浅填充（CSS 中出现 3 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Fill 2 | `#F8F8F8` | 填充（CSS 中出现 3 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Fill 3 | `#F4F4F4` | 填充块（CSS 中出现 4 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Fill 4 | `#EDEDED` | 较深填充（CSS 中出现 4 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |

### 状态与身份色 Semantic & Identity

绿色是拼多多唯一的非红饱和色。金色渐变是付费身份体系（省钱月卡/黑卡）的专属语言。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Green | `#25B513` | 成功/保障/可提现类信息（HTML 中出现 16 次）。**本次实抓官方 CSS 中实测 0 次，且官方 CSS 无任何状态色 token，需人工复核** | [来源](https://mobile.yangkeduo.com/) |
| Gold Gradient | `linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93)` | 金色身份渐变（CSS 原文）。省钱月卡/黑卡等付费权益卡面底 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Gold Text Dark | `#683B03` | 金色卡面上的深色文字（CSS 中 `color:#683b03`） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Gold Text Mid | `#7E4500` | 金色卡面上的中色文字（CSS 中 `color:#7e4500`） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Gold Text Deep | `#572600` | 金色卡面上的最深文字（CSS 中 `color:#572600`） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Gold Light | `#FCDFB2` | 金色浅文字（CSS 中 `color:#fcdfb2`） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Gold Tint | `#FFE6C8` | 金色浅底（CSS 中 `background:#ffe6c8`） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Warning / 纯黄 | `#FFFF00` | CSS 中 `background:#ff0` 出现 1 次。角色不明，**需人工复核** | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |

### 深色模式（Dark Mode）

拼多多官方 CSS（`index_645613707ea76085d1b9.css`）**未声明深色模式**，抓取内容中不存在 dark 媒体查询或深色 token。下表深色列为**推导值，非官方，需人工复核**。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| Surface | `#FFFFFF` | `#151516` | — |
| Off White | `#FCFCFC` | `#1C1C1E` | — |
| Primary Text | `#151516` | `#FCFCFC` | — |
| Secondary Text | `#58595B` | `#9C9C9C` | — |
| Weak Text | `#9C9C9C` | `#666666` | — |
| Primary Red | `#E02E24` | `#E02E24` | — |
| Red Tint | `#FDF0F0` | `rgba(224,46,36,.16)` | — |
| Divider | `#EDEDED` | `#2A2A2C` | — |
| Green | `#25B513` | `#25B513` | — |

## 3. Typography Rules

### 字体族

```css
font-family: PingFang SC, Helvetica, STHeiti STXihei, Microsoft YaHei, Microsoft JhengHei, Arial, sans-serif;
```

数字专用字体族：

```css
font-family: PingFang SC, Helvetica, Arial, sans-serif;
```

官方 CSS 中声明了三套字体栈：`PingFang SC,Helvetica,STHeiti STXihei,Microsoft YaHei,Microsoft JhengHei,Arial`（3 次，完整跨平台栈）、`pingfangsc-regular,stheiti stxihei,microsoft yahei,microsoft jhenghei,miui`（6 次，通过 @font-face 别名 `pingfangsc-regular` 引入）、以及 `PingFangSC-Regular` / `SFPro-Regular` / `group` / `icomoon` 四个 @font-face 别名。**`pingfangsc-regular` 是内嵌字体包，不是系统字体**——终端用户没有它会回退到 `stheiti stxihei` / `microsoft yahei`。`group` 与 `icomoon` 是图标字体。官方未声明数字专用字体族。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| fs-08 | .08rem | 需人工复核 | 需人工复核 | 极小角标（CSS 中 `font-size:.08rem` 出现 1 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-10 | .10rem | 需人工复核 | 需人工复核 | 角标 / 最小标签（出现 5 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-11 | .11rem | 需人工复核 | .11rem | 小辅助文字、tab 文字（出现 7 次；`line-height:.11rem` 出现 2 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-12 | .12rem | 400 | .12rem | **辅助文字主力**。已拼件数、标签、划线价（`font-size:.12rem` 出现 17 次，是全站最高频；`line-height:.12rem` 出现 4 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-13 | .13rem | 400 | .14rem | 次级正文、商品卖点（出现 7 次；`line-height:.14rem` 出现 8 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-14 | .14rem | 500 | .16rem | **主正文**。商品标题、列表项（`font-size:.14rem` 出现 11 次；`line-height:.16rem` 出现 6 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-15 | .15rem | 500 | .15rem | 强调正文（出现 5 次；`line-height:.15rem` 出现 3 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-16 | .16rem | 600 | .18rem | 区块标题、价格整数（出现 4 次；`line-height:.18rem` 出现 4 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-17 | .17rem | 700 | .21rem | 大标题、大价格（出现 6 次；`line-height:.21rem` 出现 2 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| fs-big | 1.5em | 700 | 1 | 相对放大（CSS 中 `font-size:2em` 与 `1.5em` 各 1 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| lh-1 | — | — | 1 | **主力行高**。`line-height:1` 出现 13 次——文字压到最紧 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| lh-12 | — | — | 1.2 | 次要行高（`line-height:1.2` 出现 2 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| weight-700 | — | 700 | — | **主力字重**。`font-weight:700` 出现 15 次——价格、标题、按钮 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| weight-400 | — | 400 | — | 常规字重（出现 9 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| weight-500 | — | 500 | — | 中等字重（出现 8 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| weight-600 | — | 600 | — | 半粗字重（出现 5 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |

### 排版原则

- **字号用 rem 写，不写 px。** 官方根字号由 `html{font-size:128px}` / `110.4px` / `109.8666666667px` 动态设定（按设备宽度），写死 px 会破坏官方缩放体系。
- **`.12rem` 是最高频字号**（17 次），`.14rem` 是主正文（11 次）。拼多多的正文比淘宝的 14px 基准更小。
- **700 是主力字重**（15 次），不是强调字重。这在三个品牌里是最重的——小字号必须靠重字重保持可读。
- **行高压到 1**（13 次）。文字要挤，才有「信息量大」的观感。不要给拼多多加 1.5 的宽松行高。
- **行高用 rem 配对**：`.14rem` 配 `.16rem`、`.13rem` 配 `.14rem`、`.16rem` 配 `.18rem`、`.17rem` 配 `.21rem`。
- **字体栈要完整跨平台**：`PingFang SC, Helvetica, STHeiti STXihei, Microsoft YaHei, Microsoft JhengHei, Arial`。`pingfangsc-regular` 是内嵌别名，单独引用会静默回退。

## 4. Component Stylings

### 按钮 Button

拼多多按钮是**近乎直角的正红块**。圆角只有 `.02rem`（约 2px），是三个品牌里最锐利的。

| 状态 | 表现 |
|---|---|
| primary default | 背景 `#E02E24`，文字 `#FFFFFF`，圆角 `.02rem`（约 2px），字号 `.14rem`，字重 700。**官方实测参考**：`.pdd-go-to-app{background-color:#e02e24;border-bottom-left-radius:.04rem;border-top-left-radius:.04rem;height:.32rem;line-height:.32rem;font-size:.13rem}` |
| primary hover | **官方移动端 CSS 中不存在 hover 态**（移动端为主，`pdd.css` 中仅 2 条 `:active` 规则、无任何 `:hover` 规则）。本文 `#DA2E24` 不是 hover——它只出现在 `.pdd-go-to-app-pc` 的底色上。**hover 态需人工复核** |
| primary pressed | **官方值，已核实**：`background-color:#C51E14` + `color:#EDBBB8` —— `.pdd-go-to-app:active{color:#edbbb8;background-color:#c51e14}` |
| primary disabled | **官方 CSS 中不存在 disabled 态**（无 `:disabled` 规则）。本文 `#FF6969` 未在任何按钮选择器上出现，**需人工复核** |
| promo gradient | 背景 `linear-gradient(90deg,#EF4961 0,#FF634A)`（官方 CSS 原文）。用于大促主 CTA、限时秒杀入口 |
| secondary | 背景 `#F4F4F4`，文字 `#151516`，圆角 `.02rem`。官方未声明次级按钮 token，此为按官方填充色推导，**需人工复核** |

```css
.pdd-btn-primary{
  background:#E02E24; color:#FFFFFF;
  border:0; border-radius:.02rem;
  height:.4rem; padding:0 .16rem;
  font-family:'PingFang SC',Helvetica,'Microsoft YaHei',Arial,sans-serif;
  font-size:.14rem; font-weight:700; line-height:1;
}
.pdd-btn-primary:active{ background:#C51E14; color:#EDBBB8; }  /* 官方 .pdd-go-to-app:active */
.pdd-btn-promo{
  background:linear-gradient(90deg,#EF4961 0,#FF634A);
  color:#FFFFFF; border:0; border-radius:.02rem;
  font-size:.14rem; font-weight:700;
}
.pdd-btn-secondary{
  background:#F4F4F4; color:#151516; border:0; border-radius:.02rem;
}
```

**HTML 结构：**

```html
<div class="pdd-btn-area" role="group" aria-label="商品操作">
  <button type="button" class="pdd-btn pdd-btn-primary" aria-label="立即拼单">
    立即拼单
  </button>
  <button type="button" class="pdd-btn pdd-btn-promo" aria-label="限时秒杀">
    限时秒杀
  </button>
  <button type="button" class="pdd-btn pdd-btn-secondary" aria-label="单独购买">
    单独购买
  </button>
  <button type="button" class="pdd-btn pdd-btn-primary"
          aria-busy="true" aria-live="polite">
    <span class="pdd-btn__spinner" aria-hidden="true"></span>
    <span class="pdd-btn__label">正在发起拼单</span>
  </button>
  <button type="button" class="pdd-btn pdd-btn-primary" disabled aria-disabled="true">
    已售罄
  </button>
</div>
<p class="pdd-btn-note">
  官方移动端 CSS 中 <code>:hover</code> 与 <code>:disabled</code> 出现 0 次，
  上面的 disabled / busy 仅为无障碍语义占位，样式需人工复核。
</p>
```

**React：**

```jsx
const btnCss = `
.pdd-btn{
  display:inline-flex; align-items:center; justify-content:center;
  border:0; border-radius:.02rem;
  height:.4rem; padding:0 .16rem;
  font-family:'PingFang SC',Helvetica,'Microsoft YaHei',Arial,sans-serif;
  font-size:.14rem; font-weight:700; line-height:1;
}
.pdd-btn-primary{
  background:var(--pdd-primary-color);
  color:var(--pdd-on-primary-color);
}
.pdd-btn-primary:active{
  background:var(--pdd-primary-active-color);
  color:var(--pdd-primary-active-text-color);
}
.pdd-btn-promo{
  background:var(--pdd-promo-gradient);
  color:var(--pdd-on-primary-color);
}
.pdd-btn-secondary{
  background:var(--pdd-fill-color);
  color:var(--color_grey_200);
}
.pdd-btn_loading{ pointer-events:none; }
.pdd-btn__spinner{
  width:.12rem; height:.12rem; margin-right:.04rem; border-radius:50%;
  border:2px solid var(--pdd-on-primary-color); border-top-color:transparent;
  animation:pdd-spin .8s linear infinite;
}
@keyframes pdd-spin{ to{ transform:rotate(360deg); } }
`;

export function PddButton({
  variant = 'primary', loading = false, disabled = false,
  children, onClick, ...rest
}) {
  const cls = [
    'pdd-btn', `pdd-btn-${variant}`,
    loading && 'pdd-btn_loading',
  ].filter(Boolean).join(' ');

  return (
    <>
      <style>{btnCss}</style>
      <button
        type="button"
        className={cls}
        disabled={disabled || loading}
        aria-busy={loading || undefined}
        aria-disabled={disabled || undefined}
        onClick={disabled || loading ? undefined : onClick}
        {...rest}
      >
        {loading && <span className="pdd-btn__spinner" aria-hidden="true" />}
        <span className="pdd-btn__label">{children}</span>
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
  <button
    type="button"
    class="pdd-btn"
    :class="[`pdd-btn-${variant}`, loading && 'pdd-btn_loading']"
    :disabled="disabled || loading"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    @click="onClick"
  >
    <span v-if="loading" class="pdd-btn__spinner" aria-hidden="true"></span>
    <span class="pdd-btn__label"><slot>立即拼单</slot></span>
  </button>
</template>

<style scoped>
.pdd-btn{
  display:inline-flex; align-items:center; justify-content:center;
  border:0; border-radius:.02rem;
  height:.4rem; padding:0 .16rem;
  font-family:'PingFang SC',Helvetica,'Microsoft YaHei',Arial,sans-serif;
  font-size:.14rem; font-weight:700; line-height:1;
}
.pdd-btn-primary{
  background:var(--pdd-primary-color);
  color:var(--pdd-on-primary-color);
}
.pdd-btn-primary:active{
  background:var(--pdd-primary-active-color);
  color:var(--pdd-primary-active-text-color);
}
.pdd-btn-promo{
  background:var(--pdd-promo-gradient);
  color:var(--pdd-on-primary-color);
}
.pdd-btn-secondary{
  background:var(--pdd-fill-color);
  color:var(--color_grey_200);
}
.pdd-btn_loading{ pointer-events:none; }
.pdd-btn__spinner{
  width:.12rem; height:.12rem; margin-right:.04rem; border-radius:50%;
  border:2px solid var(--pdd-on-primary-color); border-top-color:transparent;
  animation:pdd-spin .8s linear infinite;
}
@keyframes pdd-spin{ to{ transform:rotate(360deg); } }
</style>
```

- **圆角只有 2px。** 不要给拼多多按钮加胶囊圆角——那会立刻变成淘宝。
- **官方只有 `:active` 没有 `:hover`**：拼多多官方 CSS 中 `:hover` 出现 0 次（唯一一条 `a:active,a:hover,a:visited{text-decoration:none;outline:0}` 是链接去装饰，不改色）。写移动端时不需要 hover 态。
- 按钮高度与 padding 官方未在 token 层暴露；官方 `.pdd-go-to-app` 实测 `height:.32rem; padding-right:.08rem`，`.4rem` / `0 .16rem` 仍为推荐值，**需人工复核**。

### 价格 Price（拼多多最高辨识度组件）

价格是拼多多全页唯一允许最大字号 + 700 字重 + 正红三重强调的元素。

| 状态 | 表现 |
|---|---|
| 整数部分 | `font-size: .17rem`（出现 6 次）、`font-weight: 700`、`color: #E02E24` |
| 小数部分 / 货币符号 | `font-size: .11rem`、`font-weight: 700`、`color: #E02E24`，基线对齐整数部分 |
| 划线原价 | `font-size: .12rem`、`color: #9C9C9C`、`text-decoration: line-through` |
| 已拼件数 | `font-size: .12rem`、`color: #9C9C9C`。如「已拼 10.2 万件」——这是拼多多特有的信任信号 |
| 价格浅底 | 背景 `#FDF0F0`（官方 CSS `background-color:#fdf0f0`），文字 `#E02E24`，圆角 `.02rem` |

```css
.pdd-price{ color:#E02E24; font-weight:700; font-family:'PingFang SC',Helvetica,Arial,sans-serif; }
.pdd-price__int{ font-size:.17rem; line-height:.21rem; }
.pdd-price__dec{ font-size:.11rem; line-height:.21rem; }
.pdd-price__origin{ font-size:.12rem; font-weight:400; color:#9C9C9C; text-decoration:line-through; }
.pdd-price__sold{ font-size:.12rem; font-weight:400; color:#9C9C9C; }
.pdd-price__tag{ background:#FDF0F0; color:#E02E24; border-radius:.02rem; padding:.02rem .04rem; font-size:.11rem; font-weight:700; }
```

**HTML 结构：**

```html
<div class="pdd-price" role="group" aria-label="拼单价 39.90 元">
  <span class="pdd-price__sym" aria-hidden="true">¥</span>
  <span class="pdd-price__int">39</span>
  <span class="pdd-price__dec">.90</span>
  <del class="pdd-price__origin" aria-label="原价 69.00 元">¥69.00</del>
</div>
<p class="pdd-price__sold" aria-label="已拼 10.2 万件">已拼 10.2 万件</p>
<span class="pdd-price__tag">拼单价</span>
<ul class="pdd-price-list" role="list" aria-label="规格价格">
  <li class="pdd-price-list__item" role="listitem">
    <span class="pdd-price__int">89</span><span class="pdd-price__dec">.00</span>
    <span class="pdd-price__sold">已拼 2.1 万件</span>
  </li>
  <li class="pdd-price-list__item" role="listitem">
    <span class="pdd-price__int">149</span><span class="pdd-price__dec">.00</span>
    <span class="pdd-price__sold">已拼 8621 件</span>
  </li>
</ul>
```

**React：**

```jsx
const priceCss = `
.pdd-price{
  display:inline-flex; align-items:baseline; gap:.02rem;
  color:var(--pdd-primary-color); font-weight:700;
  font-family:'PingFang SC',Helvetica,Arial,sans-serif;
}
.pdd-price__int{ font-size:.17rem; line-height:.21rem; }
.pdd-price__dec{ font-size:.11rem; line-height:.21rem; }
.pdd-price__sym{ font-size:.11rem; line-height:.21rem; }
.pdd-price__origin{
  margin-left:.04rem; font-size:.12rem; font-weight:400;
  color:var(--pdd-grey-weak-color); text-decoration:line-through;
}
.pdd-price__sold{
  margin-left:.04rem; font-size:.12rem; font-weight:400;
  color:var(--pdd-grey-weak-color);
}
.pdd-price__tag{
  margin-right:.04rem; padding:.02rem .04rem; border-radius:.02rem;
  background:var(--pdd-red-tint-color); color:var(--pdd-primary-color);
  font-size:.11rem; font-weight:700;
}
.pdd-price_loading{ opacity:.4; }
`;

export function PddPrice({
  int = '0', dec = '00', origin, sold, tag, loading = false, currency = '¥', ...rest
}) {
  return (
    <>
      <style>{priceCss}</style>
      <span
        className={loading ? 'pdd-price pdd-price_loading' : 'pdd-price'}
        role="group"
        aria-label={`拼单价 ${int}.${dec} 元`}
        aria-busy={loading || undefined}
        {...rest}
      >
        {tag && <span className="pdd-price__tag">{tag}</span>}
        <span className="pdd-price__sym" aria-hidden="true">{currency}</span>
        <span className="pdd-price__int">{int}</span>
        <span className="pdd-price__dec">.{dec}</span>
        {origin && (
          <del className="pdd-price__origin" aria-label={`原价 ${origin} 元`}>
            {currency}{origin}
          </del>
        )}
        {sold && <span className="pdd-price__sold">{sold}</span>}
      </span>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  int: { type: String, default: '0' },
  dec: { type: String, default: '00' },
  origin: { type: String, default: '' },
  sold: { type: String, default: '' },
  tag: { type: String, default: '' },
  currency: { type: String, default: '¥' },
  loading: { type: Boolean, default: false }
}), {})
</script>

<template>
  <span
    class="pdd-price"
    :class="{ 'pdd-price_loading': loading }"
    role="group"
    :aria-label="`拼单价 ${int}.${dec} 元`"
    :aria-busy="loading || undefined"
  >
    <span v-if="tag" class="pdd-price__tag">{{ tag }}</span>
    <span class="pdd-price__sym" aria-hidden="true">{{ currency }}</span>
    <span class="pdd-price__int">{{ int }}</span>
    <span class="pdd-price__dec">.{{ dec }}</span>
    <del v-if="origin" class="pdd-price__origin" :aria-label="`原价 ${origin} 元`">
      {{ currency }}{{ origin }}
    </del>
    <span v-if="sold" class="pdd-price__sold">{{ sold }}</span>
  </span>
</template>

<style scoped>
.pdd-price{
  display:inline-flex; align-items:baseline; gap:.02rem;
  color:var(--pdd-primary-color); font-weight:700;
  font-family:'PingFang SC',Helvetica,Arial,sans-serif;
}
.pdd-price__int{ font-size:.17rem; line-height:.21rem; }
.pdd-price__dec{ font-size:.11rem; line-height:.21rem; }
.pdd-price__sym{ font-size:.11rem; line-height:.21rem; }
.pdd-price__origin{
  margin-left:.04rem; font-size:.12rem; font-weight:400;
  color:var(--pdd-grey-weak-color); text-decoration:line-through;
}
.pdd-price__sold{
  margin-left:.04rem; font-size:.12rem; font-weight:400;
  color:var(--pdd-grey-weak-color);
}
.pdd-price__tag{
  margin-right:.04rem; padding:.02rem .04rem; border-radius:.02rem;
  background:var(--pdd-red-tint-color); color:var(--pdd-primary-color);
  font-size:.11rem; font-weight:700;
}
.pdd-price_loading{ opacity:.4; }
</style>
```

- 「已拼 N 件」是拼多多独有的价格旁注组件，用 `#9C9C9C` 弱化——它是社会证明，不是价格。
- 价格数字不用单独的数字字体，直接用 `PingFang SC` 的 700 字重。

### 商品卡片 Product Card

白底、2px 圆角、无阴影。拼多多卡片靠 1px 分割线而不是圆角或阴影来区分。

| 状态 | 表现 |
|---|---|
| default | 背景 `#FFFFFF`（或 `#FCFCFC` 做分区），圆角 `.02rem`（约 2px），无阴影；图片顶到卡片上边缘 |
| bordered（列表态） | 边框 `1px solid #E0E0E0`（官方 CSS 中 `#E0E0E0` 出现 3 次）。拼多多列表卡常用 1px 描边而非阴影来分隔 |
| hover | 官方未公开卡片 hover token。推荐保持无变化（移动端为主），**需人工复核** |
| 售罄 | 图片上叠 `rgba(0,0,0,.5)` 蒙层 + `#FFFFFF` 文字。蒙层色官方未声明，为推荐值，**需人工复核** |

```css
.pdd-card{
  background:#FFFFFF; border-radius:.02rem; box-shadow:none;
}
.pdd-card--bordered{ border:1px solid #E0E0E0; }
.pdd-card__img{ display:block; width:100%; border-radius:.02rem .02rem 0 0; }
.pdd-card__body{ padding:.08rem; }
.pdd-card__title{
  font-size:.14rem; line-height:.16rem; font-weight:500; color:#151516;
  display:-webkit-box; -webkit-line-clamp:2; overflow:hidden;
}
.pdd-card__tags{ display:flex; gap:.02rem; margin-top:.04rem; }
.pdd-card__sold{ font-size:.12rem; color:#9C9C9C; margin-top:.04rem; }
```

**HTML 结构：**

```html
<article class="pdd-card" aria-labelledby="pdd-card-title-1">
  <a class="pdd-card__link" href="/goods/88213" aria-label="查看商品详情">
    <img class="pdd-card__img" src="/img/88213.jpg"
         alt="云南高山冰糖橙 9 斤装 现摘包邮" width="180" height="180">
    <div class="pdd-card__body">
      <h3 class="pdd-card__title" id="pdd-card-title-1">
        云南高山冰糖橙 9 斤装 现摘包邮
      </h3>
      <div class="pdd-card__tags" role="list" aria-label="促销标签">
        <span class="pdd-tag pdd-tag--solid" role="listitem">百亿补贴</span>
        <span class="pdd-tag pdd-tag--tint" role="listitem">包邮</span>
      </div>
      <div class="pdd-price" aria-label="拼单价 19.90 元">
        <span class="pdd-price__sym" aria-hidden="true">¥</span>
        <span class="pdd-price__int">19</span>
        <span class="pdd-price__dec">.90</span>
      </div>
      <p class="pdd-card__sold">已拼 10.2 万件</p>
    </div>
  </a>
</article>
```

**React：**

```jsx
const cardCss = `
.pdd-card{
  background:var(--pdd-white-color); border-radius:.02rem;
  border:0; box-shadow:none; overflow:hidden;
}
.pdd-card--bordered{ border:1px solid var(--pdd-line-color); }
.pdd-card__img{ display:block; width:100%; border-radius:.02rem .02rem 0 0; }
.pdd-card__body{ padding:.08rem; }
.pdd-card__title{
  margin:0; font-size:.14rem; line-height:.16rem; font-weight:500;
  color:var(--color_grey_200);
  display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical;
  overflow:hidden;
}
.pdd-card__tags{ display:flex; gap:.02rem; margin-top:.04rem; }
.pdd-card__sold{
  margin:.04rem 0 0; font-size:.12rem; color:var(--pdd-grey-weak-color);
}
.pdd-card_disabled{ opacity:.5; pointer-events:none; }
`;

export function PddProductCard({
  title, img, priceInt, priceDec, sold = '', tags = [],
  href, bordered = false, disabled = false,
}) {
  const cls = [
    'pdd-card',
    bordered && 'pdd-card--bordered',
    disabled && 'pdd-card_disabled',
  ].filter(Boolean).join(' ');

  return (
    <>
      <style>{cardCss}</style>
      <article className={cls}>
        <a className="pdd-card__link" href={disabled ? undefined : href}
           aria-disabled={disabled || undefined} aria-label={`查看商品详情：${title}`}>
          <img className="pdd-card__img" src={img} alt={title} />
          <div className="pdd-card__body">
            <h3 className="pdd-card__title">{title}</h3>
            <div className="pdd-card__tags">
              {tags.map((t) => (
                <span key={t.label} className={`pdd-tag pdd-tag--${t.type || 'solid'}`}>
                  {t.label}
                </span>
              ))}
            </div>
            <div className="pdd-price" aria-label={`拼单价 ${priceInt}.${priceDec} 元`}>
              <span className="pdd-price__int">{priceInt}</span>
              <span className="pdd-price__dec">.{priceDec}</span>
            </div>
            <p className="pdd-card__sold">{sold}</p>
          </div>
        </a>
      </article>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  title: { type: String, default: '' },
  img: { type: String, default: '' },
  priceInt: { type: String, default: '0' },
  priceDec: { type: String, default: '00' },
  sold: { type: String, default: '' },
  tags: { type: Array, default: () => [] },
  href: { type: String, default: '' },
  bordered: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
</script>

<template>
  <article class="pdd-card"
           :class="{ 'pdd-card--bordered': bordered, 'pdd-card_disabled': disabled }">
    <a class="pdd-card__link" :href="disabled ? undefined : href"
       :aria-disabled="disabled || undefined"
       :aria-label="`查看商品详情：${title}`">
      <img class="pdd-card__img" :src="img" :alt="title">
      <div class="pdd-card__body">
        <h3 class="pdd-card__title">{{ title }}</h3>
        <div class="pdd-card__tags">
          <span v-for="t in tags" :key="t.label"
                class="pdd-tag" :class="`pdd-tag--${t.type || 'solid'}`">
            {{ t.label }}
          </span>
        </div>
        <div class="pdd-price" :aria-label="`拼单价 ${priceInt}.${priceDec} 元`">
          <span class="pdd-price__int">{{ priceInt }}</span>
          <span class="pdd-price__dec">.{{ priceDec }}</span>
        </div>
        <p class="pdd-card__sold">{{ sold }}</p>
      </div>
    </a>
  </article>
</template>

<style scoped>
.pdd-card{
  background:var(--pdd-white-color); border-radius:.02rem;
  border:0; box-shadow:none; overflow:hidden;
}
.pdd-card--bordered{ border:1px solid var(--pdd-line-color); }
.pdd-card__img{ display:block; width:100%; border-radius:.02rem .02rem 0 0; }
.pdd-card__body{ padding:.08rem; }
.pdd-card__title{
  margin:0; font-size:.14rem; line-height:.16rem; font-weight:500;
  color:var(--color_grey_200);
  display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical;
  overflow:hidden;
}
.pdd-card__tags{ display:flex; gap:.02rem; margin-top:.04rem; }
.pdd-card__sold{
  margin:.04rem 0 0; font-size:.12rem; color:var(--pdd-grey-weak-color);
}
.pdd-card_disabled{ opacity:.5; pointer-events:none; }
</style>
```

- 卡片内 padding 用 `.08rem`（官方 CSS 中 `padding:0 .08rem` 出现 3 次）。
- **不要给拼多多卡片加阴影。** 官方 CSS 中 `box-shadow` 只有 3 条声明，且都不是卡片阴影（一条是 `0 0 0 2px #fff` 描边式、两条是极淡的 `rgba(0,0,0,.05)` / `rgba(0,0,0,.1)`）。

### 搜索框 Search

拼多多搜索框是全站第一入口，白底 + 极小圆角 + 右侧正红「搜索」按钮。

| 状态 | 表现 |
|---|---|
| default | 背景 `#FFFFFF`（或 `#FCFCFC`），边框 `1px solid #E0E0E0`，圆角 `.02rem`，文字 `#151516`，占位符 `#9C9C9C` |
| focus | 官方未公开 focus 边框色。推荐 `border-color: #E02E24`，**需人工复核** |
| with 按钮 | 右侧正红按钮 `background:#E02E24; color:#FFFFFF; border-radius:.02rem; font-size:.14rem; font-weight:700` |
| disabled | 官方未公开。推荐背景 `#F4F4F4`、文字 `#9C9C9C`，**需人工复核** |

```css
.pdd-search{
  display:flex; align-items:center;
  background:#FFFFFF; border:1px solid #E0E0E0; border-radius:.02rem;
  height:.4rem; padding-left:.08rem; overflow:hidden;
}
.pdd-search__input{
  flex:1; border:0; outline:0; background:transparent;
  font-size:.14rem; line-height:.16rem; color:#151516;
}
.pdd-search__input::placeholder{ color:#9C9C9C; }
.pdd-search__btn{
  height:.32rem; padding:0 .12rem;
  background:#E02E24; color:#FFFFFF; border:0; border-radius:.02rem;
  font-size:.14rem; font-weight:700; line-height:1;
}
.pdd-search:focus-within{ border-color:#E02E24; }  /* 推断，需人工复核 */
```

**HTML 结构：**

```html
<form class="pdd-search" role="search" aria-label="站内搜索">
  <label class="pdd-search__label" for="pdd-search-input">搜索拼多多商品</label>
  <input class="pdd-search__input" id="pdd-search-input" type="search"
         name="q" placeholder="搜索你想要的商品"
         autocomplete="off" aria-describedby="pdd-search-hint">
  <button type="submit" class="pdd-search__btn" aria-label="搜索">搜索</button>
</form>
<p class="pdd-search__hint" id="pdd-search-hint">
  热门：纸巾 · 洗衣液 · 坚果
</p>
<ul class="pdd-search__sug" role="listbox" aria-label="搜索建议">
  <li class="pdd-search__sug-item" role="option" aria-selected="false">
    纸巾 整箱 24 包
  </li>
  <li class="pdd-search__sug-item" role="option" aria-selected="true">
    洗衣液 3kg 家庭装
  </li>
</ul>
<input class="pdd-search__input" type="text" value="已失效的收货地址"
       disabled aria-disabled="true" aria-label="收货地址（不可编辑）">
```

- 搜索框高度官方未公开 token，`.4rem` 为推荐值，**需人工复核**。
- 搜索按钮的圆角与输入框一致（都是 `.02rem`），不做胶囊——这是拼多多与淘宝最直观的差异。

### 促销标签 / 角标 Promo Tag & Badge

拼多多的促销标签是纯红实底 + 2px 圆角 + 700 字重，密度极高。

| 状态 | 表现 |
|---|---|
| 实底标签 | 背景 `#E02E24`，文字 `#FFFFFF`，圆角 `.02rem`，`padding: .02rem .04rem`，字号 `.11rem` / 字重 700 |
| 浅底标签 | 背景 `#FDF0F0`（官方 `background-color:#fdf0f0`），文字 `#E02E24`，圆角 `.02rem` |
| 渐变标签 | 背景 `linear-gradient(90deg,#EF4961 0,#FF634A)`，文字 `#FFFFFF`。用于「限时秒杀」「百亿补贴」这类重量级标签 |
| 金色标签 | 背景 `linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93)`，文字 `#683B03`。仅限省钱月卡/黑卡等付费身份 |
| 绿色标签 | 背景 `#25B513`，文字 `#FFFFFF`。用于「正品保障」「极速退款」这类保障类标签 |
| 数字角标 | 背景 `#E02E24`，文字 `#FFFFFF`，圆角 `.09rem` 或 `50%`（官方 CSS 中 `border-radius:.09rem` 出现 2 次、`50%` 出现 14 次），字号 `.1rem` / 字重 700 |

```css
.pdd-tag{ display:inline-flex; align-items:center; border-radius:.02rem; padding:.02rem .04rem; font-size:.11rem; font-weight:700; line-height:1; }
.pdd-tag--solid{ background:#E02E24; color:#FFFFFF; }
.pdd-tag--tint{ background:#FDF0F0; color:#E02E24; }
.pdd-tag--gradient{ background:linear-gradient(90deg,#EF4961 0,#FF634A); color:#FFFFFF; }
.pdd-tag--gold{ background:linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93); color:#683B03; }
.pdd-tag--green{ background:#25B513; color:#FFFFFF; }
.pdd-badge{ min-width:.16rem; height:.16rem; padding:0 .04rem; border-radius:.09rem; background:#E02E24; color:#FFFFFF; font-size:.1rem; font-weight:700; display:inline-flex; align-items:center; justify-content:center; }
```

**HTML 结构：**

```html
<div class="pdd-tag-row" role="list" aria-label="促销标签">
  <span class="pdd-tag pdd-tag--solid" role="listitem">百亿补贴</span>
  <span class="pdd-tag pdd-tag--tint" role="listitem">包邮</span>
  <span class="pdd-tag pdd-tag--gradient" role="listitem">限时秒杀</span>
  <span class="pdd-tag pdd-tag--green" role="listitem">正品保障</span>
</div>
<div class="pdd-tag-row pdd-tag-row--gold" role="list" aria-label="会员身份标签">
  <span class="pdd-tag pdd-tag--gold" role="listitem">省钱月卡</span>
</div>
<a class="pdd-cart-entry" href="/cart" aria-label="购物车，已加入 5 件商品">
  <span class="pdd-cart-entry__icon" aria-hidden="true"></span>
  <span class="pdd-badge" role="status" aria-label="购物车有 128 件商品">128</span>
</a>
<p class="pdd-tag-note">金色标签与红色标签不可同屏出现。</p>
```

- **角标是唯一允许圆角大于 2px 的促销元素**（`.09rem` 或 `50%`）——因为它要读成「圆点」而不是「方块」。
- 一屏内实底红标签可以出现多个——拼多多不遵循「一屏一个强调色」的克制原则。但**金色标签与红色标签绝不能同屏**。

### 限时秒杀倒计时 Countdown

拼多多标志性的紧迫感组件：正红底 + 白字数字块。

| 状态 | 表现 |
|---|---|
| 数字块 | 背景 `#E02E24`，文字 `#FFFFFF`，圆角 `.02rem`，`min-width: .16rem`，字号 `.12rem` / 字重 700，`line-height: 1` |
| 分隔冒号 | 文字 `#E02E24`，字号 `.12rem` / 字重 700 |
| 标题文字 | 文字 `#151516`，字号 `.14rem` / 字重 700 |
| 整条底色 | 推荐 `#FDF0F0`（官方红色极浅底）。官方未声明倒计时条底色，**需人工复核** |

```css
.pdd-countdown{ display:inline-flex; align-items:center; gap:.02rem; }
.pdd-countdown__digit{
  min-width:.16rem; height:.16rem; padding:0 .02rem;
  background:#E02E24; color:#FFFFFF; border-radius:.02rem;
  font-size:.12rem; font-weight:700; line-height:1;
  display:inline-flex; align-items:center; justify-content:center;
}
.pdd-countdown__sep{ color:#E02E24; font-size:.12rem; font-weight:700; }
.pdd-countdown__label{ color:#151516; font-size:.14rem; font-weight:700; }
```

**HTML 结构：**

```html
<section class="pdd-seckill" aria-labelledby="pdd-seckill-title">
  <h3 class="pdd-countdown__label" id="pdd-seckill-title">限时秒杀</h3>
  <div class="pdd-countdown" role="timer"
       aria-label="距离本场结束还有 2 小时 15 分 30 秒"
       aria-live="off">
    <span class="pdd-countdown__digit">02</span>
    <span class="pdd-countdown__sep" aria-hidden="true">:</span>
    <span class="pdd-countdown__digit">15</span>
    <span class="pdd-countdown__sep" aria-hidden="true">:</span>
    <span class="pdd-countdown__digit">30</span>
  </div>
  <a class="pdd-btn pdd-btn-primary" href="/seckill" role="button">
    立即抢购
  </a>
</section>
<p class="pdd-seckill__note">本场已有 3.2 万人参与</p>
```

- 倒计时数字块是拼多多最有效的紧迫感工具——正红实底 + 白字 + 700 字重。
- 数字块圆角保持 `.02rem`（2px），不要做成圆形。

### 金色身份卡 Identity Card（省钱月卡 / 黑卡）

拼多多唯一使用金色渐变的组件。它是付费身份，不是促销。

| 状态 | 表现 |
|---|---|
| 卡面 | 背景 `linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93)`（官方 CSS 原文），圆角 `.04rem` |
| 标题文字 | 文字 `#683B03`（官方 `color:#683b03`），字号 `.16rem` / 字重 700 |
| 副标题文字 | 文字 `#7E4500`（官方 `color:#7e4500`）或 `#572600`（官方 `color:#572600`），字号 `.12rem` |
| 浅色文字 | 文字 `#FCDFB2`（官方 `color:#fcdfb2`），用于卡面上的弱化文字 |
| 浅底变体 | 背景 `#FFE6C8`（官方 `background:#ffe6c8`），文字 `#683B03` |

```css
.pdd-identity-card{
  background:linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93);
  border-radius:.04rem; padding:.12rem;
}
.pdd-identity-card__title{ color:#683B03; font-size:.16rem; font-weight:700; line-height:.18rem; }
.pdd-identity-card__sub{ color:#7E4500; font-size:.12rem; line-height:.12rem; }
.pdd-identity-card__weak{ color:#FCDFB2; font-size:.11rem; }
.pdd-identity-card--light{ background:#FFE6C8; }
```

**HTML 结构：**

```html
<section class="pdd-identity-card" aria-labelledby="pdd-vip-title">
  <h3 class="pdd-identity-card__title" id="pdd-vip-title">省钱月卡</h3>
  <p class="pdd-identity-card__sub">每月最高省 120 元 · 12 张无门槛券</p>
  <p class="pdd-identity-card__weak">开通即享 4 大权益</p>
  <ul class="pdd-identity-card__list" role="list" aria-label="会员权益">
    <li class="pdd-identity-card__item" role="listitem">每日神券</li>
    <li class="pdd-identity-card__item" role="listitem">免单特权</li>
    <li class="pdd-identity-card__item" role="listitem">专属客服</li>
  </ul>
  <button type="button" class="pdd-btn pdd-btn-secondary" aria-label="立即开通">
    立即开通
  </button>
</section>
<section class="pdd-identity-card pdd-identity-card--light" aria-label="黑卡权益">
  <h3 class="pdd-identity-card__title">黑卡会员</h3>
  <p class="pdd-identity-card__sub">全年省 1000 元</p>
</section>
```

- **金色卡面上绝不出现 `#E02E24`。** 身份与促销是两套语言。
- 金色文字有四档深浅（`#683B03` / `#7E4500` / `#572600` / `#FCDFB2`），按信息层级选。

### 宿主环境规范

拼多多的官方 CSS 来自**移动端站点** `https://mobile.yangkeduo.com/`，其响应式主机制是 **rem 根字号动态设定**，媒体查询只做兜底。落到小程序与 H5 宿主时，rem 体系、导航栏与底部安全区会被宿主层重写——下面把「官方可核实」与「宿主约定、需人工复核」严格分开。

#### 拼多多小程序（宿主环境约定）

本块的数值属于小程序宿主层约定，拼多多官方 CSS 中不存在 rpx / 状态栏 / 胶囊相关声明，**需人工复核**；官方可核实的值在下一块。

| 项 | 值 | 说明 |
|---|---|---|
| 设计稿宽度 | `750rpx` | 小程序通用约定以 750rpx 为设计稿基准；拼多多官方 CSS 用的是 rem 根字号体系，未声明 rpx，**需人工复核** |
| rem → rpx 换算 | `需人工复核` | 官方 `.14rem` 主正文在 128px 根字号下约 17.9px；换算到 750rpx 设计稿需先确定根字号基准，官方未公开小程序侧基准，**需人工复核** |
| 自定义导航栏 | `需人工复核` | 拼多多小程序导航栏高度、状态栏叠加方式与右上角胶囊尺寸未在本 spec 的来源中记录；应通过 `wx.getWindowInfo()` / `wx.getMenuButtonBoundingClientRect()` 实测后写入 CSS 变量，不要硬编码 |
| 底部 tab 栏高度 | `.5rem` | 本文推荐值，官方 CSS 未声明 tab 栏高度，**需人工复核** |
| 底部安全区 | `env(safe-area-inset-bottom)` | 全面屏机型底部安全区用 `env(safe-area-inset-bottom)` 叠加；官方 CSS 未声明，属宿主约定，**需人工复核** |

```css
/* 宿主层：状态栏 + 导航栏 + 底部安全区合成（数值需人工复核） */
.pdd-page{
  --pdd-status-bar: 0px;   /* 由 wx.getWindowInfo().statusBarHeight 注入 */
  --pdd-nav-height: .44rem;/* 宿主约定，需人工复核 */
  padding-top: var(--pdd-status-bar);
  background: var(--pdd-white-color);
}
.pdd-navbar-custom{
  height: calc(var(--pdd-nav-height) + var(--pdd-status-bar));
  padding-top: var(--pdd-status-bar);
  background: var(--pdd-white-color);
  border-bottom: 1px solid var(--pdd-divider-color);
}
.pdd-tabbar{
  height: .5rem;                      /* 需人工复核 */
  padding-bottom: env(safe-area-inset-bottom, 0px);
  background: var(--pdd-white-color);
}
.pdd-safe-bottom{ padding-bottom: env(safe-area-inset-bottom, 0px); }
```

- 小程序端不要写死 px：先确定根字号基准，再把官方 `.14rem` / `.16rem` 等值整体映射过去，破坏 rem 体系会让拼多多「一屏信息量」的优势消失。
- 自定义导航栏必须同时容纳状态栏与右上角胶囊，用 `wx.getMenuButtonBoundingClientRect()` 实测，不要写死右边距。
- 底部固定元素（tabBar、底部操作条、Toast）一律叠加 `env(safe-area-inset-bottom)`。
- **官方 CSS 中 `:hover` 与 `:disabled` 出现 0 次**——移动端宿主不需要 hover 态，也不要凭空补一套禁用样式；无障碍语义（`aria-disabled`）可以写，视觉需人工复核。

#### 拼多多 H5 / 移动端 Web（官方可核实）

以下数值全部来自拼多多官方线上 CSS `index_645613707ea76085d1b9.css`，可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| rem 根字号 | `128px / 110.4px / 109.8666666667px` | **官方声明，已核实**：`html{font-size:128px}` / `110.4px` / `109.8666666667px` 按设备宽度动态设定，是官方响应式主机制 |
| 官方 @media 总数 | `20 条` | **官方声明，已核实**：本次实抓官方 CSS 中实际存在 20 条 `@media` 规则 |
| 唯一 PC 断点 | `min-width:768px` | **官方声明，已核实**：`@media only screen and (min-width:768px)` 是官方唯一的 PC 断点，此档出现 `.pdd-go-to-app-pc`（`#DA2E24` 底色） |
| max-width 档位 | `10 档` | **官方声明，已核实**：`max-width:320 / 345 / 360 / 375 / 393 / 400 / 412 / 414 / 480px` 共 10 档宽度上限（含 320px 与 345px 极窄屏兜底） |
| 机型查询 | `4 条` | **官方声明，已核实**：`device-width:320px+device-height:568px`、`360px+640px`、`393px+DPR 2.75`、`412px+732px+3.5dppx` |
| DPR 查询 | `4 档` | **官方声明，已核实**：`-webkit-min-device-pixel-ratio` / `min-resolution` 的 1.5 / 2 / 2.75 / 3 四档，用于切换图片资源 |
| :hover / :disabled | `0 次` | **官方实测，已核实**：官方 CSS 全文中 `:hover` 与 `:disabled` 各出现 0 次（唯一一条 `a:active,a:hover,a:visited{text-decoration:none;outline:0}` 只去装饰不改色） |
| 主字号 / 行高 | `.14rem / .16rem` | **官方声明，已核实**：`font-size:.14rem` 出现 11 次、`line-height:.16rem` 出现 6 次 |
| 最高频字号 | `.12rem` | **官方声明，已核实**：`font-size:.12rem` 出现 17 次，是全站最高频字号 |
| 主力行高 | `1` | **官方声明，已核实**：`line-height:1` 出现 13 次 |
| 按钮圆角 | `.02rem / .04rem` | **官方声明，已核实**：`.pdd-go-to-app{border-bottom-left-radius:.04rem;border-top-left-radius:.04rem}`；`.02rem` 出现 14 次 |

```css
/* 官方 20 条 @media 的骨架：10 档 max-width + 唯一 min-width:768px + 4 条机型 + 4 档 DPR */
.pdd-container{ width:100%; background:var(--pdd-white-color); }
@media only screen and (max-width:320px){ html{ font-size:109.8666666667px; } }
@media only screen and (max-width:345px){ .pdd-container{ padding:0 .04rem; } }
@media only screen and (max-width:360px){ .pdd-container{ padding:0 .06rem; } }
@media only screen and (max-width:375px){ .pdd-container{ padding:0 .08rem; } }
@media only screen and (max-width:393px){ .pdd-container{ padding:0 .08rem; } }
@media only screen and (max-width:400px){ .pdd-container{ padding:0 .08rem; } }
@media only screen and (max-width:412px){ .pdd-container{ padding:0 .08rem; } }
@media only screen and (max-width:414px){ .pdd-container{ padding:0 .08rem; } }
@media only screen and (max-width:480px){ .pdd-container{ padding:0 .08rem; } }
@media only screen and (min-width:768px){ .pdd-go-to-app-pc{ display:block; } }
@media only screen and (device-width:320px) and (device-height:568px){ html{ font-size:110.4px; } }
@media only screen and (device-width:360px) and (device-height:640px){ html{ font-size:110.4px; } }
@media only screen and (device-width:393px) and (-webkit-device-pixel-ratio:2.75){ html{ font-size:128px; } }
@media screen and (device-width:412px) and (device-height:732px) and (resolution:3.5dppx){ html{ font-size:128px; } }
@media (-webkit-min-device-pixel-ratio:2){ .pdd-img{ background-image:url('/img@2x.jpg'); } }
```

- 官方是 **rem 缩放为主、媒体查询为辅** 的双机制：根字号按设备宽度动态设定（128 / 110.4 / 109.8666666667px），20 条 `@media` 做兜底。
- **`min-width:768px` 是官方唯一的 PC 断点**，此档出现 `.pdd-go-to-app-pc` 悬浮按钮（`#DA2E24` 底色、`.03rem 0 0 .03rem` 圆角）——它是 PC 版按钮底色，**不是 hover 态**。
- 10 档 `max-width`（320 / 345 / 360 / 375 / 393 / 400 / 412 / 414 / 480px）覆盖极窄屏到折叠外屏；4 条机型查询与 4 档 DPR 查询（1.5 / 2 / 2.75 / 3）用于按机型微调与切换图片资源。
- **不要给拼多多写 `:hover` 或 `:disabled`**：官方 CSS 中这两个伪类出现 0 次，移动端无 hover 态、无禁用样式。
- 字号、间距、圆角一律用 rem 写，不要写死 px——写死会破坏官方的设备适配。

## 5. Layout Principles

拼多多的布局是 rem 驱动的全屏缩放体系。官方 CSS 中 `html{font-size:128px}` / `110.4px` / `109.8666666667px` 三档根字号说明系统按设备宽度动态重算所有尺寸——这意味着写拼多多风格界面时，**所有间距、圆角、字号都应该用 rem**，唯一的例外是那几个已经被换算成 px 的大屏适配值（`106.67px` / `104.8px` / `128px` / `96px`）。

首页的信息架构是「横向分类词条条 → 金刚区图标 → 限时秒杀条 → 入口卡片 → 商品流」五段式。分类词条横向可滚动，一屏可见 5~7 个（HTML 中共 24 个分类）。商品流是双列等高网格。官方未公开布局 token，以下间距为按官方 CSS 中 padding 声明量级归纳的推荐值，**需人工复核**。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| 2xs | `.02rem` | 标签内 padding、标签间距、圆角默认档位（官方 `border-radius:.02rem` 出现 14 次，`padding:0 .02rem` 出现 3 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| xs | `.04rem` | 卡片内小间距、圆角次档位（`border-radius:.04rem` 出现 5 次，`padding:0 .04rem` 出现 1 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| sm | `.06rem` | 中等内间距（`padding:0 .06rem` 出现 3 次，`border-radius:.06rem` 出现 3 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| md | `.08rem` | 卡片内 padding、列表项左右 padding（`padding:0 .08rem` 出现 3 次，`border-radius:.08rem` 出现 5 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| lg | `.10rem` | 卡片内纵向 padding（`padding:.1rem .1rem .1rem .18rem` 等出现） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| xl | `.12rem` | 区块内间距、按钮横向 padding（`padding:0 .12rem` 出现 1 次，`padding:.1rem .13rem .1rem .06rem` 出现 1 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| 2xl | `.16rem` | 大区块间距、圆角大档位（`border-radius:.16rem` 出现 1 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| section | `.49rem` | 区块级间距（官方 `padding:0 0 .49rem` 出现 1 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |

### 栅格与容器

- 商品流：双列等高网格，列间距 `.04rem`~`.06rem`，页面外边距 `.08rem`。**具体数值为推荐，官方未公开栅格 token，需人工复核**
- 分类词条条：横向可滚动，官方 HTML 中共 24 个分类词（推荐/食品/百货/医药/母婴/女装/鞋包/内衣/电器/车品/水果/男装/美妆/运动/家纺/家装/电脑/家具/手机/饰品/海淘/玩乐/特殊食品）。
- 金刚区：6~8 个入口图标（限时秒杀 / 充值中心 / 补贴多人团 / 多多果园 / 其他），图标约 `.44rem`，文字 `.11rem`。
- 底部 tab 栏：5 个 tab（首页 / 直播 / 分类 / 聊天 / 个人中心），高度约 `.5rem`，图标 `.24rem`，文字 `.11rem`。
- 搜索栏固定在首屏顶部，高度约 `.4rem`。
- 商品卡内信息固定四层：图 → 标题（.14rem）→ 标签 → 价格（.17rem/700 红）+ 已拼件数（.12rem 灰）。
- 所有尺寸用 rem，因为官方根字号是动态的。

### 留白哲学

- **留白是敌人。** 拼多多是三个品牌里留白最少的——留白意味着少展示一个商品。
- 卡片内 padding 控制在 `.08rem`，不要再大。
- 促销标签之间允许零间距甚至重叠（角标压在图片上）。
- 唯一允许留白的地方是金色身份卡——因为它要传达「尊享」而不是「便宜」。
- 页面底色 `#FFFFFF` 与卡片 `#FCFCFC` 的 1% 亮度差就是全部分隔手段，不要加边框也不要加阴影。

## 6. Depth & Elevation

拼多多几乎**没有深度系统**。官方 CSS 中 `box-shadow` 只有 3 条声明：`0 0 0 2px #fff`（描边式，用来在图片上做出白色描边效果）、`0 0 .05rem 0 rgba(0,0,0,.05)`、`0 0 4px 0 rgba(0,0,0,.1)`（两条极淡的小范围投影）。没有大范围投影，没有浮层层级 token。

层级完全靠 **1px 分割线**（`#E0E0E0` / `#EDEDED` / `#E8E8E8` 三档）与 **近白底色差**（`#FFFFFF` vs `#FCFCFC` vs `#F4F4F4`）来建立。这是拼多多与淘宝最根本的差异：淘宝用重阴影制造促销浮起感，拼多多用零阴影 + 高密度制造「量大」感。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat (0) | `none` | 默认——商品卡、标签、按钮、列表项。拼多多的默认态就是平的 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Hairline | `border: 1px solid #E0E0E0` | 列表卡描边、输入框边框。替代阴影的主要分隔手段 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Divider | `border-bottom: 1px solid #EDEDED` | 列表项分割（`#EDEDED` 出现 4 次，`#E8E8E8` 出现 2 次） | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Subtle (1) | `0 0 .05rem 0 rgba(0,0,0,.05)` | 极轻投影。官方 CSS 中的实际声明，原始使用场景未确认，**需人工复核** | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| Soft (2) | `0 0 4px 0 rgba(0,0,0,.1)` | 轻投影。官方 CSS 中的实际声明，原始使用场景未确认，**需人工复核** | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |
| White Ring | `0 0 0 2px #fff` | 图片上的白色描边环。官方 CSS 中的实际声明，用于让头像/图标在彩色底上分离 | [来源](https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css) |

### 深色模式实现

**拼多多官方 CSS（`index_645613707ea76085d1b9.css`）未声明任何深色 token**，本次实抓全文中不存在 `prefers-color-scheme` 媒体查询或深色变量。**因此下面整套深色值全部是推导值，非官方，需人工复核。** 浅色侧标注「官方」的值来自官方 CSS 实测，可直接引用；标注「推导」的深色列由浅色值按对比度需求反推，不得当作拼多多官方深色规范。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`）；正红与金色身份渐变在两版不换档

```css
/* 1. 浅色默认 —— 标注「官方」的值来自官方 CSS 实测 */
:root{
  --pdd-primary-color:#E02E24;            /* 官方，CSS 中出现 25 次 */
  --pdd-primary-active-color:#C51E14;     /* 官方 .pdd-go-to-app:active */
  --pdd-primary-active-text-color:#EDBBB8;/* 官方 .pdd-go-to-app:active */
  --pdd-red-mid-color:#DA2E24;            /* 官方 .pdd-go-to-app-pc 底色，非 hover */
  --pdd-red-tint-color:#FDF0F0;           /* 官方 background-color:#fdf0f0 */
  --pdd-promo-gradient:linear-gradient(90deg,#EF4961 0,#FF634A); /* 官方原文 */
  --pdd-gold-gradient:linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93); /* 官方原文 */
  --pdd-gold-text-color:#683B03;          /* 官方 */
  --pdd-gold-text-mid-color:#7E4500;      /* 官方 */
  --pdd-gold-tint-color:#FFE6C8;          /* 官方 */
  --pdd-green-color:#25B513;              /* 官方 CSS 实测 0 次，需人工复核 */
  --color_grey_200:#151516;               /* 官方 var(--color_grey_200,#151516) */
  --color_grey_450_2:#58595B;             /* 官方 var(--color_grey_450_2,#58595b) */
  --pdd-grey-weak-color:#9C9C9C;          /* 官方，出现 12 次 */
  --pdd-line-color:#E0E0E0;               /* 官方 */
  --pdd-divider-color:#EDEDED;            /* 官方 */
  --pdd-white-color:#FFFFFF;              /* 官方 */
  --pdd-offwhite-color:#FCFCFC;           /* 官方，出现 9 次 */
  --pdd-fill-color:#F4F4F4;               /* 官方 */
  --pdd-on-primary-color:#FFFFFF;         /* 推导：按钮文字色，官方未声明 token */
}

/* 2. 跟随系统深色 —— 全部为推导值，非官方，需人工复核 */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --pdd-primary-color:#E02E24;          /* 推导：品牌红不换档 */
    --pdd-primary-active-color:#C51E14;   /* 推导：沿用官方浅色值 */
    --pdd-primary-active-text-color:#EDBBB8;/* 推导：沿用官方浅色值 */
    --pdd-red-mid-color:#DA2E24;          /* 推导：沿用官方浅色值 */
    --pdd-red-tint-color:rgba(224,46,36,.16);  /* 推导：由 #FDF0F0 反推 */
    --pdd-gold-gradient:linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93); /* 推导：保持不变 */
    --pdd-gold-text-color:#683B03;        /* 推导：保持不变 */
    --pdd-gold-text-mid-color:#7E4500;    /* 推导：保持不变 */
    --pdd-gold-tint-color:#FFE6C8;        /* 推导：保持不变 */
    --pdd-green-color:#25B513;            /* 推导：保持不变 */
    --color_grey_200:#FCFCFC;             /* 推导：主文字反相为近白 */
    --color_grey_450_2:#9C9C9C;           /* 推导：次文字提亮 */
    --pdd-grey-weak-color:#666666;        /* 推导：弱化文字 */
    --pdd-line-color:#2A2A2C;             /* 推导：描边 */
    --pdd-divider-color:#2A2A2C;          /* 推导：分割线 */
    --pdd-white-color:#151516;            /* 推导：表面，复用官方近黑 */
    --pdd-offwhite-color:#1C1C1E;         /* 推导：分区表面 */
    --pdd-fill-color:#2A2A2C;             /* 推导：填充块 */
    --pdd-on-primary-color:#FFFFFF;       /* 推导：保持不变 */
  }
}

/* 3. 手动覆盖（优先级高于系统） */
:root[data-theme='light']{
  --color_grey_200:#151516;
  --color_grey_450_2:#58595B;
  --pdd-grey-weak-color:#9C9C9C;
  --pdd-line-color:#E0E0E0;
  --pdd-divider-color:#EDEDED;
  --pdd-white-color:#FFFFFF;
  --pdd-offwhite-color:#FCFCFC;
  --pdd-fill-color:#F4F4F4;
  --pdd-red-tint-color:#FDF0F0;
}
:root[data-theme='dark']{
  --color_grey_200:#FCFCFC;
  --color_grey_450_2:#9C9C9C;
  --pdd-grey-weak-color:#666666;
  --pdd-line-color:#2A2A2C;
  --pdd-divider-color:#2A2A2C;
  --pdd-white-color:#151516;
  --pdd-offwhite-color:#1C1C1E;
  --pdd-fill-color:#2A2A2C;
  --pdd-red-tint-color:rgba(224,46,36,.16);
}

/* 4. 组件只引用变量 */
body{ background:var(--pdd-white-color); color:var(--color_grey_200); }
.pdd-card{ background:var(--pdd-offwhite-color); }
.pdd-btn-primary{ background:var(--pdd-primary-color); color:var(--pdd-on-primary-color); }
.pdd-price{ color:var(--pdd-primary-color); }
```

- **深色整套为推导值，非官方，需人工复核。** 拼多多官方 CSS 中不存在 `prefers-color-scheme` 媒体查询或任何深色 token。
- **来自官方实测、浅深两版都可直接引用**：正红 `#E02E24`（CSS 25 次）、按压底色 `#C51E14`、按压文字 `#EDBBB8`、PC 悬浮按钮 `#DA2E24`、红色极浅底 `#FDF0F0`、促销渐变 `linear-gradient(90deg,#EF4961 0,#FF634A)`、金色身份渐变 `linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93)`、金色文字 `#683B03` / `#7E4500`、金色浅底 `#FFE6C8`。
- **仅浅色侧为官方值**：文字 `#151516` / `#58595B` / `#9C9C9C`、线条 `#E0E0E0` / `#EDEDED` / `#E8E8E8`、表面 `#FFFFFF` / `#FCFCFC`、填充 `#FAFAFA` / `#F8F8F8` / `#F4F4F4` / `#EDEDED`。
- **深色侧全部为推导**：`#151516` 表面（复用官方近黑）、`#1C1C1E` 分区、`#2A2A2C` 线条与填充、`#FCFCFC` 主文字（复用官方近白）、`#9C9C9C` 次文字、`#666666` 弱化文字、`rgba(224,46,36,.16)` 红色浅底。
- **品牌色不换档**：正红 `#E02E24`、按压 `#C51E14`、金色身份渐变在深浅两版完全一致——正红本身是高饱和色，在近黑底上对比度充足；金色卡面自带深色文字（`#683B03`），也不需要换档。
- **官方没有 hover 与 disabled 态**（`:hover` / `:disabled` 各出现 0 次），深色版同样不补——只跟随系统或 `data-theme` 切换，不引入额外状态。
- 组件 CSS 一律引用 `var(--pdd-*)` / `var(--color_grey_*)`，不出现字面 hex，这样切换主题不需要第二份样式表。
- 结构、间距、字号在两版完全一致；深色只改色值。`.02rem` 圆角、`.14rem/.16rem` 排版、`line-height:1` 在两版都不变。

## 7. Do's and Don'ts

### Do

- ✅ 正红 `#E02E24` 用在价格、按钮、倒计时、角标、已拼人数——一个红色承担全部促销语义。
- ✅ 按压态用官方值：`background:#C51E14` + `color:#EDBBB8`（`.pdd-go-to-app:active`）。**不要给移动端写 hover 态**——官方全文无 `:hover` 规则。
- ✅ 圆角默认写 `.02rem`（约 2px）。角标例外，用 `.09rem` 或 `50%`。
- ✅ 所有尺寸用 rem 写，因为官方根字号是动态的（`html{font-size:128px}` / `110.4px` / `109.87px`）。
- ✅ 字重用 700 作为主力，价格与标题必须 700。
- ✅ 行高用 `1` 或 `.14rem` / `.16rem` 这种与字号同量级的 rem 值，不要用 1.5。
- ✅ 主文字用 `#151516`（近黑，非纯黑），次级用 `#58595B` 或 `#444444`，弱化用 `#9C9C9C`。
- ✅ 用 `#FCFCFC` 做卡片底、`#FFFFFF` 做页面底，这 1% 的亮度差就是分区手段。
- ✅ 金色渐变 `linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93)` 只给付费身份卡用，文字配 `#683B03`。
- ✅ 绿色 `#25B513` 只用于保障类信息（正品保障、极速退款、可提现）。
- ✅ 「已拼 N 件」用 `#9C9C9C` 弱化放在价格旁——它是社会证明，不是价格。

### Don't

- ❌ 不要用 `#FC475D`（第三方 color5.com 的值）作为拼多多主色。官方主色是 `#E02E24`。
- ❌ 不要加胶囊圆角按钮。拼多多按钮圆角是 `.02rem`，胶囊化会立刻变成淘宝。
- ❌ 不要给拼多多按钮写 `:hover` 或 `:disabled`——官方 CSS 中这两个伪类出现 0 次（移动端无 hover 态，无禁用样式）。
- ❌ 不要把 `#DA2E24` 当 hover 色——它只出现在 `.pdd-go-to-app-pc` 的底色上，与 hover 无关。
- ❌ 不要给卡片加大范围阴影。官方只有 3 条 box-shadow 声明，全是小范围极淡投影。
- ❌ 不要用 px 写死字号与间距。官方是 rem 缩放体系，写死 px 会破坏设备适配。
- ❌ 不要用 `line-height: 1.5`。官方主力行高是 `1`（13 次），文字要挤。
- ❌ 不要把金色渐变用在促销场景。金色是付费身份语言，与正红混用会让身份卡失去尊享感。
- ❌ 不要用 `#000000` 做主文字。官方用 `#151516`。
- ❌ 不要在中文界面里用 Roboto / Inter。官方字体栈是 `PingFang SC, Helvetica, STHeiti STXihei, Microsoft YaHei, Microsoft JhengHei, Arial`。
- ❌ 不要单独引用 `pingfangsc-regular` 字体族——它是内嵌 @font-face 别名，脱离 fallback 链会静默回退。
- ❌ 不要遵循「一屏一个强调色」的克制原则。拼多多允许多个红标签同屏（但金色与红色不同屏）。
- ❌ 不要给商品卡加圆角 8px 或 12px。拼多多卡片圆角是 2px。
- ❌ 不要用第二个饱和色（紫/蓝/橙）参与主流程。拼多多只有正红 + 绿 + 金三色，且绿与金都有严格语义边界。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### 圆角是 .02rem（约 2px），不要胶囊

官方 `.pdd-go-to-app` 用 `.04rem`（左右两角），`.pdd-go-to-app-pc` 用 `.03rem 0 0 .03rem`，卡片 `.02rem`。

**✅ 正确：**

```css
.pdd-btn-primary{
  background:var(--pdd-primary-color);
  color:var(--pdd-on-primary-color);
  border:0; border-radius:.02rem;   /* 约 2px，官方频次最高档 */
  height:.4rem; font-size:.14rem; font-weight:700; line-height:1;
}
```

**❌ 错误：**

```css
.pdd-btn-primary{
  background:var(--pdd-primary-color);
  color:var(--pdd-on-primary-color);
  border:0; border-radius:9999px;   /* 胶囊化会立刻变成淘宝 */
  height:.4rem; font-size:.14rem; font-weight:700; line-height:1;
}
```

**为什么：** 官方 CSS 中 `border-radius:.02rem` 出现 14 次、`.04rem` 5 次、`.08rem` 5 次、`.09rem` 2 次、`50%` 14 次（`50%` 集中在圆形角标 / 头像）。按钮与卡片的 2px 直角是拼多多「低价货架」的识别特征——胶囊化后与淘宝 8px 圆角按钮几乎无法区分，品牌辨识度直接归零。

#### 只有 :active，没有 :hover 与 :disabled

官方 CSS 中 `:hover` 与 `:disabled` 各出现 **0 次**；唯一一条 `a:active,a:hover,a:visited{text-decoration:none;outline:0}` 只去装饰不改色。

**✅ 正确：**

```css
.pdd-btn-primary{ background:var(--pdd-primary-color); color:var(--pdd-on-primary-color); }
.pdd-btn-primary:active{
  background:var(--pdd-primary-active-color);      /* #C51E14 官方 */
  color:var(--pdd-primary-active-text-color);       /* #EDBBB8 官方 */
}
```

**❌ 错误：**

```css
.pdd-btn-primary{ background:var(--pdd-primary-color); color:var(--pdd-on-primary-color); }
.pdd-btn-primary:hover{ background:var(--pdd-red-mid-color); }  /* #DA2E24 不是 hover */
.pdd-btn-primary:disabled{ background:var(--pdd-red-light-color); opacity:.5; }  /* 官方无 disabled */
```

**为什么：** 拼多多是移动端为主的设计体系，触屏没有 hover 态，官方也因此从未声明禁用样式。`#DA2E24` 只出现在 `.pdd-go-to-app-pc{background-color:#da2e24}` 的 PC 版悬浮按钮底色上，与 hover 无关；`#FF6969`（`background-color:#ff6969!important`，1 次）未在任何按钮选择器上出现，语义未确认。补一套 hover / disabled 等于凭空发明一套官方没有的状态语言。

#### 按压态是官方实测的成对色值，不要只换底色

官方原文 `.pdd-go-to-app:active{color:#edbbb8;background-color:#c51e14}`——底色与文字色**同时**换档。

**✅ 正确：**

```css
.pdd-btn-primary:active{
  background:var(--pdd-primary-active-color);   /* #C51E14 */
  color:var(--pdd-primary-active-text-color);    /* #EDBBB8 */
}
```

**❌ 错误：**

```css
.pdd-btn-primary:active{
  background:var(--pdd-primary-active-color);   /* #C51E14 */
  color:#FFFFFF;                                 /* 文字保持纯白 */
}
.pdd-btn-primary:active{ transform:scale(.97); }
```

**为什么：** 官方按压态把文字从 `#FFFFFF` 降为 `#EDBBB8`（一种被红底染过的浅粉），让「按下」的信号同时作用在底色与文字上，视觉上比单纯加深底色更明确。漏掉文字换档会丢掉这一层信号；而 `transform:scale()` 是位移动效，拼多多全站没有这类声明。

#### 状态色官方缺失，不要编造成功绿 / 警示黄 / 信息蓝

本次实抓官方 CSS 全文，饱和色只有红系与金系；**没有任何成功绿 / 警示黄 / 信息蓝 / 错误红的状态色 token**。

**✅ 正确：**

```css
/* 官方无状态色体系：错误态直接复用正红 */
.pdd-form-error{
  color:var(--pdd-primary-color);     /* #E02E24 官方主色 */
  font-size:.12rem; line-height:1;
}
.pdd-tag--green{
  background:var(--pdd-green-color);   /* #25B513，官方 CSS 实测 0 次，需人工复核 */
  color:var(--pdd-on-primary-color);
}
```

**❌ 错误：**

```css
.pdd-form-success{ color:#4CAF50; }   /* 淘宝的值，拼多多官方不存在 */
.pdd-form-warning{ color:#FF9800; }   /* 编造 */
.pdd-form-info{ color:#2196F3; }      /* 编造 */
.pdd-form-error{ color:#F44336; }     /* 淘宝的值 */
```

**为什么：** 拼多多不做状态色体系——错误态直接复用正红 `#E02E24`，这也是为什么它能把「一个饱和色」贯彻到底。绿色 `#25B513` 在官方 CSS 中实测 0 次（此前记录的「HTML 中 16 次」本次未复抓），只能标为需人工复核；`#FFFF00`（`background:#ff0`，1 次）角色不明。引入一整套语义色会让拼多多的界面瞬间变成通用后台。

#### 金色只给付费身份，绝不与正红同屏

金色渐变 `linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93)` 是省钱月卡 / 黑卡的专属语言。

**✅ 正确：**

```css
.pdd-identity-card{
  background:var(--pdd-gold-gradient);
  border-radius:.04rem; padding:.12rem;
}
.pdd-identity-card__title{ color:var(--pdd-gold-text-color); font-size:.16rem; font-weight:700; }
.pdd-identity-card__sub{ color:var(--pdd-gold-text-mid-color); font-size:.12rem; }
```

**❌ 错误：**

```css
.pdd-identity-card{
  background:var(--pdd-gold-gradient);
  border-radius:.04rem; padding:.12rem;
}
.pdd-identity-card .pdd-tag--solid{ background:var(--pdd-primary-color); }  /* 金卡上出现正红 */
.pdd-promo-banner{ background:var(--pdd-gold-gradient); }                    /* 金色做促销 */
```

**为什么：** 金色在拼多多体系里编码的是「已付费的身份」，正红编码的是「便宜 / 促销」。两者同屏会互相污染语义：用户无法判断金色区块是权益还是优惠，身份卡的尊享感也会被促销噪声冲掉。金色卡面内部只用四档金色文字（`#683B03` / `#7E4500` / `#572600` / `#FCDFB2`）与浅底 `#FFE6C8`。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| Small Phone | < 345px | 极窄屏兜底（320px 基准） | **官方声明，已核实**：`@media only screen and (max-width:320px)`、`@media only screen and (max-width:345px)` |
| Phone | 360px ~ 414px | 主力移动端区间，rem 等比缩放 | **官方声明，已核实**：`max-width:360px/375px/393px/400px/412px/414px` 共 6 档 |
| Large Phone / 折叠外屏 | < 480px | 大屏手机兜底 | **官方声明，已核实**：`@media only screen and (max-width:480px)` |
| Tablet / PC | ≥ 768px | **官方唯一的 PC 断点**，进入 PC 适配布局（`.pdd-go-to-app-pc` 悬浮按钮在此档出现） | **官方声明，已核实**：`@media only screen and (min-width:768px)` |
| 设备特定 | device-width 320×568 / 360×640 / 393 / 412×732 | 按具体机型微调 | **官方声明，已核实**：4 条 `device-width`/`device-height` 组合查询 |
| 像素密度 | min-resolution 1.5 / 2 / 2.75 / 3 | 按 DPR 切换图片资源 | **官方声明，已核实**：4 条 `-webkit-min-device-pixel-ratio` / `min-resolution` 查询 |
| rem 缩放机制 | 按设备宽度动态设定根字号 | html{font-size:128px}（大屏）/ 110.4px（中屏）/ 109.8666666667px（小屏） | 官方实际的响应式主机制，与上述断点并存。来源：https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css |

### 触控目标

- 移动端最小触控目标 44×44px（rem 体系下约 `.44rem`，但官方未公开，**需人工复核**）。
- 底部 tab 栏 5 个 tab，每个热区为 50×(视口宽/5)，高度约 `.5rem`。
- 分类词条横向滚动，单个词热区高度不小于 `.32rem`。
- 商品卡整体可点，热区为整张卡（不要只让价格可点）。

### 折叠策略

- 官方采用 rem 缩放为主、媒体查询为辅的双机制：根字号按设备宽度动态设定，同时用 10 档 `max-width` + 1 档 `min-width:768px` + 4 条机型查询做兜底。
- 分类词条条始终横向可滚动，不折行（官方 HTML 中 24 个分类词）。
- 商品流始终双列，不随宽度变单列（这是 rem 缩放的直接结果）。
- `≥ 768px` 是官方唯一的 PC 断点，此档出现 `.pdd-go-to-app-pc` 悬浮按钮（`#DA2E24` 底色）。

### 移动端字号

字号全部用 rem 写，根字号由 `html{font-size:...}` 动态设定（官方三档：128px / 110.4px / 109.8666666667px）。不要在任何位置写死 px 字号。最小字号档位是 `.08rem`，但实际使用应不低于 `.1rem`。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary: #E02E24;   /* 官方主色 / 价格 / 按钮 / 倒计时 */
--primary-active: #C51E14;   /* 官方 active 底色（已核实） */
--primary-active-text: #EDBBB8;   /* 官方 active 文字色（已核实） */
--primary-mid: #DA2E24;   /* PC 版悬浮按钮底色（官方，非 hover） */
--primary-light: #FF6969;   /* 正红浅阶（语义未确认，需人工复核） */
--primary-tint: #FDF0F0;   /* 正红极浅底 */
--promo-gradient: linear-gradient(90deg,#EF4961 0,#FF634A);   /* 大促渐变 */
--success: #25B513;   /* 成功 / 保障 / 可提现 */
--gold-gradient: linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93);   /* 付费身份卡面 */
--gold-text: #683B03;   /* 金色卡面深色文字 */
--text-1: #151516;   /* 主文字（近黑，非纯黑） */
--text-2: #58595B;   /* 次级文字 */
--text-2b: #444444;   /* 次级文字（HTML 层最常用） */
--text-3: #9C9C9C;   /* 弱化 / 已拼件数 / 划线价 */
--border: #E0E0E0;   /* 描边 */
--divider: #EDEDED;   /* 分割线 */
--surface: #FFFFFF;   /* 页面 / 卡片表面 */
--surface-off: #FCFCFC;   /* 近白分区底 */
--fill: #F4F4F4;   /* 填充块 */
--radius: .02rem;   /* 默认圆角（约 2px） */
```

### 速查字阶

- 字体：`PingFang SC, Helvetica, STHeiti STXihei, Microsoft YaHei, Microsoft JhengHei, Arial, sans-serif`
- 内嵌字体别名：`pingfangsc-regular`（@font-face，勿单独引用）
- **所有字号与间距用 rem**；根字号由 `html{font-size:128px/110.4px/109.87px}` 动态设定
- 辅助文字：`.12rem` / 400 / `.12rem`（最高频，17 次）
- 次级正文：`.13rem` / 400 / `.14rem`
- 主正文：`.14rem` / 500 / `.16rem`
- 区块标题：`.16rem` / 600 / `.18rem`
- 大标题 / 价格整数：`.17rem` / 700 / `.21rem`
- 角标：`.10rem` / 700；极小角标：`.08rem`
- 字重四档：400（9 次）/ 500（8 次）/ 600（5 次）/ 700（15 次，**主力**）
- 行高主力：`1`（13 次）；次要 `1.2`（2 次）

### 组件一行式

```css
/* 主按钮 */
background:#E02E24; color:#FFFFFF; border:0; border-radius:.02rem; height:.4rem; padding:0 .16rem; font-size:.14rem; font-weight:700; line-height:1;
/* 大促渐变按钮 */
background:linear-gradient(90deg,#EF4961 0,#FF634A); color:#FFFFFF; border:0; border-radius:.02rem; font-size:.14rem; font-weight:700;
/* 次级按钮 */
background:#F4F4F4; color:#151516; border:0; border-radius:.02rem; font-size:.14rem; font-weight:500;
/* 价格（整数 + 小数） */
color:#E02E24; font-weight:700;  /* 整数 .17rem/.21rem，小数 .11rem/.21rem */
/* 已拼件数 */
font-size:.12rem; font-weight:400; color:#9C9C9C;
/* 划线原价 */
font-size:.12rem; font-weight:400; color:#9C9C9C; text-decoration:line-through;
/* 商品卡片 */
background:#FFFFFF; border-radius:.02rem; box-shadow:none;  /* 分隔靠 #FCFCFC 底色差或 1px #E0E0E0 描边 */
/* 促销标签（实底） */
background:#E02E24; color:#FFFFFF; border-radius:.02rem; padding:.02rem .04rem; font-size:.11rem; font-weight:700; line-height:1;
/* 促销标签（浅底） */
background:#FDF0F0; color:#E02E24; border-radius:.02rem; padding:.02rem .04rem; font-size:.11rem; font-weight:700;
/* 数字角标 */
min-width:.16rem; height:.16rem; border-radius:.09rem; background:#E02E24; color:#FFFFFF; font-size:.1rem; font-weight:700;
/* 倒计时数字块 */
min-width:.16rem; height:.16rem; background:#E02E24; color:#FFFFFF; border-radius:.02rem; font-size:.12rem; font-weight:700; line-height:1;
/* 搜索框 */
background:#FFFFFF; border:1px solid #E0E0E0; border-radius:.02rem; height:.4rem;  /* 右侧按钮 #E02E24 圆角 .02rem */
/* 金色身份卡 */
background:linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93); border-radius:.04rem; padding:.12rem; color:#683B03;
/* 分割线 */
border-bottom:1px solid #EDEDED;
/* 页面画布 */
background:#FFFFFF; color:#151516; font-family:'PingFang SC',Helvetica,'Microsoft YaHei',Arial,sans-serif; font-size:.14rem; line-height:.16rem;
```

### 可直接复制的 Prompt

1. 做一个拼多多风格的双列商品流页面：页面底 `#FFFFFF`，卡片 `#FCFCFC`、圆角 `.02rem`（约 2px）、**无阴影无描边**，列间距 `.04rem`、外边距 `.08rem`；卡片图片顶到上边缘只裁上方两角，卡片内 padding `.08rem`；标题 `.14rem/500/.16rem` `#151516` 最多两行；促销标签实底 `#E02E24` 白字 圆角 `.02rem` `padding:.02rem .04rem` `.11rem/700`；价格整数 `.17rem/700` `#E02E24`、小数 `.11rem/700` 同色、划线价 `.12rem` `#9C9C9C` `line-through`；「已拼 10.2 万件」`.12rem` `#9C9C9C`。所有尺寸用 rem，不要写 px。
2. 做一个拼多多风格的限时秒杀楼层：楼层标题 `.16rem/700/.18rem` `#151516`；右侧倒计时由正红数字块组成——每个数字块 `min-width:.16rem; height:.16rem; background:#E02E24; color:#FFFFFF; border-radius:.02rem; font-size:.12rem; font-weight:700; line-height:1`（数字块圆角保持 2px，不要做成圆形），块间分隔冒号 `#E02E24` `.12rem/700`；整条底色 `#FDF0F0`；下方四张秒杀商品卡 `#FFFFFF` 圆角 `.02rem`，卡内价格 `.17rem/700` `#E02E24`，进度条底 `#F4F4F4`、填充 `#E02E24`。所有尺寸写 rem，不要写 px——官方根字号是动态的。
3. 做一个拼多多风格的首页首屏：顶部搜索栏 `#FFFFFF`、`1px solid #E0E0E0`、圆角 `.02rem`、高 `.4rem`，右侧搜索按钮 `background:#E02E24; color:#FFFFFF; border-radius:.02rem; font-size:.14rem; font-weight:700`；下方横向可滚动的分类词条条（推荐 / 食品 / 百货 / 医药 / 母婴 / 女装 / 鞋包 / 内衣 / 电器 / 车品…），每词 `.14rem` `#151516`，激活词 `#E02E24`；再下方金刚区 6 个入口图标（限时秒杀 / 充值中心 / 补贴多人团 / 多多果园 / 其他），图标 `.44rem`、文字 `.11rem` `#58595B`；底部 tab 栏 5 个（首页 / 直播 / 分类 / 聊天 / 个人中心）高 `.5rem`，图标 `.24rem`、文字 `.11rem`，激活项 `#E02E24`。
4. 做一个拼多多风格的省钱月卡身份页：整页底色 `#FCFCFC`；身份卡背景 `linear-gradient(135deg,#E9C68C,#F8E2BD 50%,#EACA93)`、圆角 `.04rem`、padding `.12rem`；卡面标题 `.16rem/700/.18rem` `#683B03`，副标题 `.12rem` `#7E4500`，弱化文字 `.11rem` `#FCDFB2`（金色文字有四档深浅，按信息层级选）；卡面下方权益列表 `#FFFFFF` 圆角 `.02rem`，每项 `.14rem/500` `#151516` 配 `.12rem` `#9C9C9C` 说明；底部开通按钮 `background:linear-gradient(90deg,#EF4961 0,#FF634A); color:#FFFFFF; border-radius:.02rem; height:.4rem; font-size:.14rem; font-weight:700`。**整页不出现 `#E02E24`**——金色身份与正红促销严格隔离，这是拼多多唯一允许大留白的频道，因为它要传达「尊享」而不是「便宜」。
5. 做一个拼多多风格的拼团详情页：顶部商品图占满宽度；下方标题 `.16rem/700/.18rem` `#151516`；价格行：整数 `.17rem/700` `#E02E24`、小数 `.11rem/700` `#E02E24`、划线原价 `.12rem` `#9C9C9C` `line-through`、「已拼 10.2 万件」`.12rem` `#9C9C9C`；保障标签行用绿色 `#25B513` 实底白字（正品保障 / 极速退款）圆角 `.02rem` `.11rem/700`；底部固定操作栏 `#FFFFFF` 上边线 `1px solid #EDEDED`，左侧两个图标按钮（客服 / 收藏）`.11rem` `#58595B`，右侧「单独购买」次级按钮 `background:#F4F4F4; color:#151516; border-radius:.02rem` 与「发起拼团」主按钮 `background:#E02E24; color:#FFFFFF; border-radius:.02rem`，两者高 `.4rem`、字号 `.14rem`、字重 700。

### 需人工复核项

- **按钮 pressed —— 已核实（2026-11 复核实抓）**：官方 `index_645613707ea76085d1b9.css` 中 `.pdd-go-to-app{position:fixed;top:0;right:0;width:.9rem;height:.32rem;line-height:.32rem;padding-right:.08rem;margin-top:.12rem;font-size:.13rem;text-align:right;color:#fff;background-color:#e02e24;border-bottom-left-radius:.04rem;border-top-left-radius:.04rem;z-index:10001}` 配 `.pdd-go-to-app:active{color:#edbbb8;background-color:#c51e14}`。**因此 `#C51E14` 是官方 active 底色、`#EDBBB8` 是官方 active 文字色，已核实**。来源：https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css
- **按钮 hover —— 官方不存在，已更正**：官方 CSS 中 `:hover` 出现 **0 次**（唯一相关声明是 `a:active,a:hover,a:visited{text-decoration:none;outline:0}`，只去装饰不改色）。**更正**：本文原把 `#DA2E24` 当 hover 态是错误的——`#DA2E24` 只出现在 `.pdd-go-to-app-pc{...background-color:#da2e24;border-radius:.03rem 0 0 .03rem}`（PC 版悬浮按钮底色），与 hover 无关。`preview.light.primary_hover` 已改为与 primary 同值 `#E02E24`（移动端无 hover）。来源：https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css
- **按钮 disabled —— 官方不存在**：官方 CSS 中无任何 `:disabled` 规则。`#FF6969`（`background-color:#ff6969!important`，1 次）未在任何按钮选择器上出现，语义未确认，**需人工复核**。
- **字重与行高的配对**：官方 CSS 中 `font-size` / `font-weight` / `line-height` 是独立声明，**未发现成对字阶 token 表**。本文的「.14rem 配 .16rem」等配对是按出现频次归纳，**需人工复核**。已核实的唯一成对声明：`.pdd-go-to-app{font-size:.13rem;line-height:.32rem;height:.32rem}`。
- **`.08rem` / `.10rem` 档位的字重与行高**：官方 CSS 中未找到配对声明，本文写 `需人工复核`。
- **`#333333` 的角色**：官方 CSS 中 `color:#333` 出现 2 次，本文归为「深灰/禁用」，**语义为推断，需人工复核**。
- **`#FFFF00` 的角色**：官方 CSS 中 `background:#ff0` 出现 1 次，纯黄在拼多多体系里无明确归属，**需人工复核**。
- **状态色（成功/警示/错误/信息）—— 官方 CSS 中完全不存在**：本次实抓 `index_645613707ea76085d1b9.css` 全文，饱和色只有红系（`#E02E24`×25、`#DA2E24`、`#C51E14`、`#FF6969`、`#EF4961`/`#FF634A` 渐变、`#FDF0F0`、`#EDBBB8`）与金系（`#EACA93`/`#F8E2BD`/`#E9C68C`/`#FCDFB2`/`#FFE6C8`/`#FFD095`/`#683B03`/`#7E4500`/`#572600`）。**绿色 `#25B513` 在官方 CSS 中实测 0 次**（此前记录为「HTML 中 16 次」，本次未抓 HTML）；**没有任何成功绿/警示黄/信息蓝/错误红的状态色 token**。拼多多不做状态色体系——错误态直接复用正红。**需人工复核是否有 App 端独立状态色**。
- **圆角档位的语义**：`.02rem`（14 次）/ `.04rem`（5 次）/ `.08rem`（5 次）/ `50%`（14 次）/ `.09rem`（2 次）是官方实际声明频次。已核实：`.pdd-go-to-app` 用 `.04rem`（左右两角）、`.pdd-go-to-app-pc` 用 `.03rem 0 0 .03rem`。**「哪个用于卡片、哪个用于角标」仍是本文的归纳，需人工复核**。
- **间距刻度**：`layout.spacing` 的 rem 值中，`.02rem` / `.04rem` / `.06rem` / `.08rem` / `.10rem` / `.12rem` / `.16rem` / `.49rem` 均有官方 CSS 中的实际声明支撑（来源列已填），但**「哪个档位用于哪个场景」是本文的归纳**，**需人工复核**。
- **栅格列数与组件尺寸**：双列网格、列间距 `.04rem`、外边距 `.08rem`、搜索框高 `.4rem`、tab 栏高 `.5rem`、图标 `.44rem` / `.24rem` 均为推荐值，**官方未公开，需人工复核**。
- **响应式断点 —— 已核实，官方存在媒体查询**：本次实抓官方 CSS 中实际存在 20 条 `@media` 规则：`@media only screen and (max-width:320px/345px/360px/375px/393px/400px/412px/414px/480px)`（10 档宽度上限）、`@media only screen and (min-width:768px)`（**唯一的 PC 断点**）、`@media only screen and (device-width:320px)and (device-height:568px)`、`@media only screen and (device-width:360px)and (device-height:640px)`、`@media only screen and (device-width:393px)and (-webkit-device-pixel-ratio:2.75)`、`@media screen and (device-width:412px)and (device-height:732px)and (resolution:3.5dppx)`，以及 4 档像素密度查询（1.5 / 2 / 2.75 / 3）。**更正**：本文原「官方 CSS 中未发现任何断点 token 或媒体查询断点」的结论**不成立**，已更正为上述实测断点表。来源：https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css
- **触控目标尺寸**：44×44px 下限为行业通用基准，官方未公开，**需人工复核**。官方唯一可参考的实测尺寸是 `.pdd-go-to-app{height:.32rem}`（约 32px）。
- **输入框 focus / disabled 态**：官方未公开。`border-color:#E02E24` focus 与 `#F4F4F4` disabled 底为推荐值，**需人工复核**。
- **卡片 hover 态**：官方 CSS 中 `:hover` 出现 0 次，官方无卡片 hover token。本文推荐「保持无变化」，**需人工复核**。
- **蒙层色 —— 官方 CSS 中不存在**：本次实抓全文，`mask` / `overlay` / `modal` 相关选择器**均为 0 处**。`rgba(0,0,0,.5)` 售罄蒙层为推荐值，官方未声明，**需人工复核**。
- **倒计时条底色**：`#FDF0F0` 为推荐值（官方红色极浅底），官方未声明倒计时条底色，**需人工复核**。
- **阴影的使用场景**：官方 CSS 中 3 条 `box-shadow` 声明（`0 0 0 2px #fff` / `0 0 .05rem 0 rgba(0,0,0,.05)` / `0 0 4px 0 rgba(0,0,0,.1)`）的**原始使用场景未确认**，本文在 `depth.levels` 中按「描边环 / 极轻 / 轻」归类，**需人工复核**。
- **深色模式**：`palette.dark.pairs` 的深色列与 `preview.dark` 的 17 个键**全部为推导值，非官方，需人工复核**。官方 CSS 中不存在 dark 媒体查询或深色 token。
- **preview 色板**：`preview.light` 中 `primary` (`#E02E24`)、`primary_active` (`#C51E14`)、`text` (`#151516`)、`text2` (`#58595B`)、`text3` (`#9C9C9C`)、`line` (`#E0E0E0`)、`bg` (`#FFFFFF`)、`surface` (`#FCFCFC`)、`fill` (`#F4F4F4`)、`fill_hover` (`#EDEDED`)、`fill_active` (`#E0E0E0`)、`primary_tint` (`#FDF0F0`)、`input_bg` (`#FFFFFF`) 均取自官方 CSS；`primary_hover` 已改为与 primary 同值（官方无 hover）；`on_primary` / `elev1` / `elev2` 及全部 dark 键为推导值，**需人工复核**。
- **此前研究前提已被推翻**：`_research/tokens-a.json` 中「拼多多主色 `#FC475D` 来自第三方 color5.com、非官方」的结论**不成立**。拼多多官方 CSS `https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css`（`pddpic.com` 为拼多多官方静态资源域，由 `https://mobile.yangkeduo.com/` 直接引用）中 `#E02E24` 出现 25 次，是真正的官方主色。`#FC475D` 未在官方 CSS 中出现。建议同步修正 `_research/tokens-a.json`。
- **拼多多开放平台**：`https://open.pinduoduo.com/` 实抓后仅返回 1610 字节的壳页面（JS 渲染），HTML 中只有 `#000000` 一个 hex，无可提取 token。本次改用官方移动端站点 CSS 作为官方来源。
- **2026-11 复核抓取失败/未执行记录**：`https://www.pinduoduo.com` 未抓取（本次未执行）；`https://open.pinduoduo.com` 全部文档页未抓取（本次未执行）；`https://mobile.yangkeduo.com` HTML 未重新抓取（本次只抓 CSS）。本次官方值全部来自 HTTP 200 的 `index_645613707ea76085d1b9.css`。

### 来源

- https://mobile.yangkeduo.com/
- https://static.pddpic.com/assets/css/index_645613707ea76085d1b9.css
- https://open.pinduoduo.com/
