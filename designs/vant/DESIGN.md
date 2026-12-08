# 有赞 Vant DESIGN.md

> 移动电商的促销密度：#EE0A24 红、4px 圆角、14px 正文、88px 商品图

> 目录：`designs/vant/` · 分类：电商与本地生活

## 1. Visual Theme & Atmosphere

Vant 是有赞面向移动电商的组件库，它的第一原则是「把成交路径做短」。整屏只有红 `#EE0A24` 一个品牌色承担促销与危险双重语义，蓝色 `#1989FA` 才是默认的 `--van-primary-color`（按钮、链接、导航图标）；这个「红是营销、蓝是操作」的分工，是 Vant 与淘宝（红色贯穿全局导航）最直接的区别。组件库视角意味着它不给单一 App 定调，而是给出一整套可拼装的电商积木。

形态语言偏圆润但克制。按钮圆角 4px（`--van-radius-md`），卡片缩略图 8px（`--van-radius-lg`），弹层与对话框 16px，标签 2px；圆角越大越接近「浮层」。与拼多多那种用超大圆角 + 强渐变制造促销冲击的做法不同，Vant 把促销感交给颜色与文案密度（渐变 `--van-gradient-red`、橙色价格、划线原价），形态本身保持中性，这样商家换主题色后观感不会跑偏。

信息密度按「一屏一决策」设计。列表单元格上下 padding 只有 10px、行高 24px，商品卡缩略图 88px、价格区字号分层（整数位 16px、小数位 12px），一个 750px 宽的屏幕上能同时放下 4–5 个商品卡或 8–10 个单元格。这种密度是为「逛」和「比价」服务的，不是为阅读服务的。

Vant 的深色模式是独立声明的 `.van-theme-dark` 变量组，不是反色：背景 `#000`、一级容器 `#1C1C1E`、三级容器 `#37363B`，文字 `#F5F5F5`。但灰阶与品牌色在深色下不换档——这意味着深色模式主要解决「夜间不刺眼」，而不是一套完整的品牌重塑。

**关键词：** 移动电商 / 促销密度 / 红蓝分工 / 4px 圆角 / 组件库视角 / 88px 缩略图 / 价格字号分层

**情绪：** 热闹 / 直接 / 可促成交易 / 紧凑

**信息密度：** 高。单元格 10px 上下 padding + 24px 行高，商品卡缩略图 88px，一屏（750px 宽）可容纳 8–10 个单元格或 4–5 张商品卡。

**设计哲学：**

- 红是营销、蓝是操作：`--van-red` 用于价格/促销/危险，`--van-blue` 才是默认 primary。
- 促销感靠颜色与文案，不靠形态：圆角与阴影保持中性，商家换主题色不会跑偏。
- 触控优先：默认按钮高 44px、大按钮 50px、对话框按钮 48px，全部满足 44px 下限。
- 分割线用 hairline：`transform: scaleY(0.5)` 把 1px 缩成 0.5px，颜色 `#EBEDF0`。
- 价格是独立排版单元：整数位、小数位、划线原价各有专属字号与字体。
- 按压反馈用透明度：`:active` 叠加 `rgba(0,0,0,0.1)` 遮罩，禁用态整体 `opacity: 0.5`。

**Key Characteristics:**

- 品牌红 `--van-red: #EE0A24`，促销渐变 `--van-gradient-red: linear-gradient(to right, #FF6034, #EE0A24)`
- 默认主色 `--van-primary-color: var(--van-blue)` = `#1989FA`（注意：不是红色）
- 八级灰阶：`#F7F8FA` / `#F2F3F5` / `#EBEDF0` / `#DCDEE0` / `#C8C9CC` / `#969799` / `#646566` / `#323233`
- 字号四档：xs 10px、sm 12px、md 14px（正文）、lg 16px；行高 14 / 18 / 20 / 22px 一一对应
- 圆角四档：sm 2px、md 4px（按钮）、lg 8px（商品图）、max 999px（胶囊）
- 间距六档：4 / 8 / 12 / 16 / 24 / 32px（`--van-padding-base` ~ `-xl`）
- 按钮四档高度：mini 24px、small 32px、normal/default 44px、large 50px
- 导航栏 46px、标签栏 50px、对话框 320px 宽 / 16px 圆角 / 按钮高 48px
- 动效：`--van-duration-base: 0.3s`、`--van-duration-fast: 0.2s`、`ease-out` / `ease-in`

## 2. Color Palette & Roles

全部色值取自官方仓库 `youzan/vant` 的 `packages/vant/src/style/css-variables.less`（`:root` 与 `.van-theme-dark` 两个变量块），以及组件级 `index.less` 中的 `--van-*` 组件变量。Vant 的色板是扁平命名的（gray-1 ~ gray-8 + 5 个功能色），没有色阶生成机制，因此每个值都能在源文件里直接核对。

### 品牌与功能色

关键点：`--van-primary-color` 指向的是蓝色，不是红色。红色在 Vant 里是 `--van-danger-color`，承担危险与促销双重角色。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| van-red 品牌红 | `#EE0A24` | `--van-red` / `--van-danger-color`，危险按钮、必填星号、价格与促销主色 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-blue 主色 | `#1989FA` | `--van-blue` / `--van-primary-color`，主按钮、链接、导航栏图标与文字 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-green 成功 | `#07C160` | `--van-green` / `--van-success-color`，成功按钮与标签 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-orange 警示 | `#FF976A` | `--van-orange` / `--van-warning-color`，警告按钮与标签 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-orange-dark | `#ED6A0C` | `--van-orange-dark`，橙色按下/加深档 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-orange-light | `#FFFBE8` | `--van-orange-light`，橙色浅底（提示条背景） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gradient-red | `linear-gradient(to right, #FF6034, #EE0A24)` | `--van-gradient-red`，促销按钮/横幅渐变 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gradient-orange | `linear-gradient(to right, #FFD01E, #FF8917)` | `--van-gradient-orange`，活动横幅渐变 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |

### 灰阶与文字

八级灰阶直接充当文字色、边框色、背景色三套语义，没有额外别名层（`--van-text-color` = `--van-gray-8` 等）。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| gray-1 页面背景 | `#F7F8FA` | `--van-gray-1` / `--van-background`，页面整体背景、商品卡背景 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gray-2 按压态 | `#F2F3F5` | `--van-gray-2` / `--van-active-color`，单元格点击态背景 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gray-3 边框 | `#EBEDF0` | `--van-gray-3` / `--van-border-color`，hairline 分割线、默认边框 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gray-4 按钮边框 | `#DCDEE0` | `--van-gray-4` / `--van-button-default-border-color`，默认按钮描边 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gray-5 次要文字 | `#C8C9CC` | `--van-gray-5` / `--van-text-color-3`，禁用文字、弹层关闭图标 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gray-6 辅助文字 | `#969799` | `--van-gray-6` / `--van-text-color-2`，label、value、描述文字、右箭头 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gray-7 对话框正文 | `#646566` | `--van-gray-7`，带标题对话框的正文色、字数统计 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| gray-8 主文字 | `#323233` | `--van-gray-8` / `--van-text-color`，标题、单元格文字、按钮文字 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |

### 背景、表面与交互态

Vant 的表面层只有两级：页面 `#F7F8FA` 与容器 `#FFFFFF`；交互态不新增颜色，全部用透明度。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| background 页面 | `#F7F8FA` | `--van-background`，页面底色、商品卡背景 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| background-2 容器 | `#FFFFFF` | `--van-background-2` / `-3`，单元格、按钮、导航栏、弹层、对话框表面 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| active-color 按压 | `#F2F3F5` | `--van-active-color`，单元格点击态背景 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| active-opacity | `0.6` | `--van-active-opacity`，haptics-feedback 类按压时的整体透明度 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/base.less) |
| disabled-opacity | `0.5` | `--van-disabled-opacity` / `--van-button-disabled-opacity`，禁用按钮整体透明度 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| button press mask | `rgba(0,0,0,0.1)` | 按钮 `:active` 时 `::before` 遮罩（黑色 10% 不透明度） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/button/index.less) |
| van-black | `#000000` | `--van-black`，按钮按压遮罩基色、深色模式背景 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-white | `#FFFFFF` | `--van-white`，主色按钮文字、标签文字、深色模式下的浅色参照 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |

### 组件级派生色（卡片 / 标签 / 表单）

以下色值来自各组件 `index.less` 的 `--van-*` 组件变量，是语义层而非色板层。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| card 标题色 | `#323233` | `--van-card-text-color` = `--van-text-color`，商品卡标题与价格 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/card/index.less) |
| card 描述色 | `#969799` | `--van-card-desc-color` = `--van-text-color-2`，商品描述、划线原价、数量 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/card/index.less) |
| tag 默认色 | `#969799` | `--van-tag-default-color` = `--van-gray-6`，default 标签背景 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/tag/index.less) |
| tag 危险色 | `#EE0A24` | `--van-tag-danger-color` = `--van-danger-color`，danger 标签背景 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/tag/index.less) |
| tag 文字色 | `#FFFFFF` | `--van-tag-text-color` = `--van-white`，实心标签文字 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/tag/index.less) |
| field 必填星号 | `#EE0A24` | `--van-field-required-mark-color` = `--van-red` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/field/index.less) |
| cell 必填色 | `#EE0A24` | `--van-cell-required-color` = `--van-danger-color` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/cell/index.less) |
| field 字数统计 | `#646566` | `--van-field-word-limit-color` = `--van-gray-7` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/field/index.less) |

### 深色模式（Dark Mode）

Vant 的深色模式是 `.van-theme-dark` 变量块，只覆盖文字、边框、激活态与三级背景；灰阶（`--van-gray-*`）与品牌色（红/蓝/绿/橙）不换档。官方仅声明了下面这几项，其余深色值由这些变量间接推导。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 主文字 text-color | `#323233` | `#F5F5F5` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| 辅助文字 text-color-2 | `#969799` | `#707070` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| 次要文字 text-color-3 | `#C8C9CC` | `#4D4D4D` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| 边框 border-color | `#EBEDF0` | `#3A3A3C` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| 激活态 active-color | `#F2F3F5` | `#3A3A3C` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| 页面背景 background | `#F7F8FA` | `#000000` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| 一级容器 background-2 | `#FFFFFF` | `#1C1C1E` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| 三级容器 background-3 | `#FFFFFF` | `#37363B` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| plain 按钮底 | `#FFFFFF` | `transparent` | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/button/index.less) |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Segoe UI, Arial, Roboto, "PingFang SC", "miui", "Hiragino Sans GB", "Microsoft Yahei", sans-serif;
```

数字专用字体族：

```css
font-family: avenir-heavy, "PingFang SC", helvetica neue, arial, sans-serif;
```

官方 `--van-base-font` 以 `-apple-system` 起头，iOS 上取苹方 SF 体系，Android 上落到 Roboto / MIUI 字体，Windows 回落到微软雅黑——纯系统字体栈，不加载任何品牌字体文件。价格是唯一的例外：`--van-price-font: avenir-heavy, 'PingFang SC', helvetica neue, arial, sans-serif`，优先用 Avenir Heavy 做价格数字，取不到时回落苹方。生成界面时正文不要写 `font-family: PingFang SC` 开头，官方栈是系统优先。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| van-font-size-lg | 16px | 需人工复核 | 22px | 大号文字：default 按钮、导航栏标题、对话框标题、Cell large 标题、商品卡价格整数位 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-font-size-md | 14px | 需人工复核 | 20px | 全局正文基准：单元格文字、normal 按钮、输入框、导航左右文字、对话框正文 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-font-size-sm | 12px | 需人工复核 | 18px | 辅助文字：Cell label、small 按钮、标签、商品卡标题、划线原价以外的小字 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-font-size-xs | 10px | 需人工复核 | 14px | 极小文字：mini 按钮、划线原价 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-cell 标题 | 14px | 需人工复核 | 24px | Cell 标题（`--van-cell-line-height: 24px` 独立于全局行高档） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/cell/index.less) |
| van-cell label | 12px | 需人工复核 | 18px | Cell 说明文字（`--van-cell-label-line-height`） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/cell/index.less) |
| van-cell large 标题 | 16px | 需人工复核 | 24px | Cell large 变体标题（`--van-cell-large-title-font-size`） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/cell/index.less) |
| van-nav-bar 标题 | 16px | 600 | 22px | 导航栏标题（`--van-font-bold: 600`） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/nav-bar/index.less) |
| van-card 标题 | 12px | 600 | 16px | 商品卡标题（`--van-card-title-line-height: 16px`，最多两行 32px） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/card/index.less) |
| van-card 价格整数位 | 16px | 600 | 20px | 商品卡价格整数部分（`--van-card-price-integer-font-size`，字体 `--van-price-font`） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/card/index.less) |
| van-card 划线原价 | 10px | 需人工复核 | 20px | 划线原价（`--van-card-origin-price-font-size: var(--van-font-size-xs)`） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/card/index.less) |
| van-dialog 标题 | 16px | 600 | 24px | 对话框标题（`--van-dialog-header-line-height: 24px`） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/dialog/index.less) |
| van-dialog 正文 | 14px | 需人工复核 | 20px | 对话框正文（`--van-dialog-message-font-size` / `--van-line-height-md`） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/dialog/index.less) |
| van-tag 文字 | 12px | 需人工复核 | 16px | 标签文字（large 档为 14px） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/tag/index.less) |

### 排版原则

- **14px 是 Vant 的正文基准**（`--van-font-size-md`）。按钮 normal 档、单元格、输入框、对话框正文全部对齐 14px。
- **字号与行高一一绑定**：xs 10/14、sm 12/18、md 14/20、lg 16/22，不要跨档混搭。
- **字重只有一个粗体档 `--van-font-bold: 600`**，用于导航栏标题、商品卡标题与价格、对话框标题。其余文字不声明字重，走浏览器默认 400。
- **Cell 的行高是独立值 24px**，比全局 md 档的 20px 高 4px，这是单元格触达高度稳定的来源。
- **价格是独立排版单元**：整数位 16px + 小数位 12px + 划线原价 10px，字体走 `--van-price-font`（Avenir Heavy 优先）。
- **不引入品牌字体**：正文完全跟随系统，价格是唯一例外。

## 4. Component Stylings

### 按钮 Button

四档高度（24/32/44/50px）+ 五种类型（default / primary / success / danger / warning）+ plain / round / square 变体。

| 状态 | 表现 |
|---|---|
| default（默认） | 高 44px，背景 `--van-background-2` `#FFFFFF`，边框 1px `--van-gray-4` `#DCDEE0`，文字 `--van-text-color` `#323233`，字号 16px |
| primary | 背景 `--van-primary-color` `#1989FA`，边框同色，文字 `#FFFFFF` |
| danger | 背景 `--van-danger-color` `#EE0A24`，边框同色，文字 `#FFFFFF` |
| success / warning | success 背景 `#07C160`、warning 背景 `#FF976A`，文字均为 `#FFFFFF` |
| plain 变体 | 背景 `--van-white`（深色模式下为 transparent），文字改为对应类型的主色 |
| active（按压） | `::before` 遮罩（黑色、继承圆角）opacity 由 0 变 0.1；`:active` 时生效 |
| disabled | 整体 `opacity: 0.5`，cursor: not-allowed，`:active` 遮罩被 `display: none` 禁用 |
| loading | cursor: default，遮罩同样被禁用；loading 图标 20px，颜色 inherit |
| round / square | round 圆角 `--van-radius-max` 999px；square 圆角 0 |

```css
.van-button{
  height:var(--van-button-default-height); /* 44px */
  font-size:var(--van-button-default-font-size); /* 16px */
  line-height:1.2;
  border-radius:var(--van-button-radius); /* 4px */
  transition:opacity var(--van-duration-fast);
}
.van-button::before{ background:var(--van-black); opacity:0; border-radius:inherit; }
.van-button:active::before{ opacity:.1; }
.van-button--primary{ color:#fff; background:#1989FA; border:1px solid #1989FA; }
.van-button--danger{ color:#fff; background:#EE0A24; border:1px solid #EE0A24; }
.van-button--disabled{ opacity:.5; cursor:not-allowed; }
.van-button--large{ width:100%; height:50px; }
.van-button--small{ height:32px; padding:0 8px; font-size:12px; }
.van-button--mini{ height:24px; padding:0 4px; font-size:10px; }
```

**HTML 结构：**

```html
<div role="group" aria-label="购买操作">
  <button type="button" class="van-button van-button--primary van-button--normal">
    <div class="van-button__content"><span class="van-button__text">立即购买</span></div>
  </button>
  <button type="button" class="van-button van-button--danger van-button--normal">
    <div class="van-button__content"><span class="van-button__text">加入购物车</span></div>
  </button>
  <button type="button" class="van-button van-button--default van-button--normal">
    <div class="van-button__content"><span class="van-button__text">查看详情</span></div>
  </button>
  <button type="button" class="van-button van-button--primary van-button--plain van-button--round">
    <div class="van-button__content"><span class="van-button__text">领券购买</span></div>
  </button>
</div>
<button type="button" class="van-button van-button--danger van-button--large van-button--block">
  <div class="van-button__content"><span class="van-button__text">去结算（3 件）</span></div>
</button>
<button type="button" class="van-button van-button--primary van-button--loading van-button--normal"
        aria-busy="true" aria-live="polite">
  <div class="van-button__content">
    <span class="van-button__loading">
      <span class="van-loading van-loading--circular" aria-hidden="true">
        <span class="van-loading__spinner van-loading__spinner--circular"></span>
      </span>
    </span>
    <span class="van-button__text">正在提交</span>
  </div>
</button>
<button type="button" class="van-button van-button--primary van-button--disabled van-button--normal"
        disabled aria-disabled="true">
  <div class="van-button__content"><span class="van-button__text">库存不足</span></div>
</button>
<button type="button" class="van-button van-button--primary van-button--small">32px 档</button>
<button type="button" class="van-button van-button--primary van-button--mini">24px 档</button>
```

**React（社区包 vant-react，非官方）：**

```jsx
// 注意：Vant 官方只发布 Vue 包（npm `vant` 的 keywords 为 ui/vue/vue3/mobile）。
// React 侧只有社区包 `vant-react`（npm 0.3.1，仓库 mxdi9i7/vant-react），
// 它的类名前缀是 `vant-button` 而不是 `van-button`，样式入口是 `vant-react/dist/index.css`。
import { Button } from 'vant-react';
import 'vant-react/dist/index.css';

// 主题定制：直接覆盖 Vant 的 CSS 变量（值取自本 spec 色板）
const themeCss = `
:root{
  --van-blue: #1989FA;           /* --van-primary-color 的实际取值 */
  --van-red: #EE0A24;            /* 危险 / 促销 */
  --van-radius-md: 4px;
}
`;

export default function BuyActions({ submitting, onBuy, onCart }) {
  return (
    <>
      <style>{themeCss}</style>
      <Button type="primary" size="normal" loading={submitting} onClick={onBuy}>
        立即购买
      </Button>
      <Button type="danger" size="normal" onClick={onCart}>
        加入购物车
      </Button>
      <Button type="default" size="normal">查看详情</Button>
      <Button type="danger" size="large" block>
        去结算（3 件）
      </Button>
      <Button type="primary" size="small" round plain>
        领券购买
      </Button>
    </>
  );
}
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Button } from 'vant';
import 'vant/lib/index.css';

const submitting = ref(false);

function submitOrder() {
  submitting.value = true;
  setTimeout(() => { submitting.value = false; }, 1500);
}
</script>

<template>
  <!-- 主题定制：覆盖 Vant 的 CSS 变量（值取自本 spec 色板），不改组件源码 -->
  <van-button type="primary" size="normal" :loading="submitting" @click="submitOrder">
    立即购买
  </van-button>
  <van-button type="danger" size="normal">加入购物车</van-button>
  <van-button type="default" size="normal">查看详情</van-button>
  <van-button type="primary" plain round size="normal">领券购买</van-button>
  <van-button type="danger" size="large" block>去结算（3 件）</van-button>
  <van-button type="primary" size="small">32px 档</van-button>
  <van-button type="primary" size="mini">24px 档</van-button>
  <van-button type="primary" size="normal" disabled>库存不足</van-button>
</template>

<style>
:root{
  --van-blue: #1989FA;   /* --van-primary-color 的实际取值，不是红色 */
  --van-red: #EE0A24;    /* --van-danger-color，危险与促销 */
  --van-green: #07C160;
  --van-orange: #FF976A;
  --van-radius-md: 4px;
  --van-button-default-height: 44px;
}
</style>
```

- 高度四档：mini 24px、small 32px、normal/default 44px、large 50px（large 通栏）。
- 水平 padding：mini `0 4px`、small `0 8px`、normal `0 15px`、default 无。
- 字号：mini 10px、small 12px、normal 14px、default 16px。
- 圆角 `--van-radius-md` 4px；round 变体 999px；square 变体 0。
- 图标与文字间距 `--van-padding-base` 4px；图标尺寸 `1.2em`。
- hairline 变体把边框宽度置 0，用 `::after` 画 0.5px 边框，圆角为 `calc(4px * 2)`。

### 单元格 Cell（列表项）

Vant 最核心的列表组件。上下 padding 10px、行高 24px，左右 padding 16px。

| 状态 | 表现 |
|---|---|
| default | 背景 `--van-background-2` `#FFFFFF`，文字 `--van-text-color` `#323233`，14px / 行高 24px，底部 hairline 0.5px `#EBEDF0`（左右各缩进 16px） |
| clickable active | 背景 `--van-cell-active-color` `#F2F3F5` |
| required | 左侧 `--van-padding-xs` 8px 处出现红色 `#EE0A24` 星号，字号同 cell 字号 |
| large 变体 | 上下 padding 12px，标题 16px，label 14px |
| borderless | `::after` 分割线 `display: none` |
| value | 右对齐文字 `--van-text-color-2` `#969799`，字号 inherit |
| label | 上间距 4px，颜色 `#969799`，12px / 行高 18px |
| right icon | 左间距 4px，颜色 `--van-gray-6` `#969799`，尺寸 16px |

```css
.van-cell{
  display:flex; width:100%;
  padding:10px 16px;
  color:var(--van-cell-text-color);       /* #323233 */
  font-size:14px; line-height:24px;
  background:var(--van-cell-background); /* #FFFFFF */
}
.van-cell::after{ /* hairline 0.5px */
  border-bottom:1px solid var(--van-cell-border-color); /* #EBEDF0 */
  transform:scaleY(.5);
}
.van-cell--clickable:active{ background-color:var(--van-cell-active-color); /* #F2F3F5 */ }
.van-cell__label{ margin-top:4px; color:#969799; font-size:12px; line-height:18px; }
```

**HTML 结构：**

```html
<div class="van-cell-group van-hairline--top" role="group" aria-label="订单信息">
  <div class="van-cell van-cell--clickable" role="button" tabindex="0">
    <div class="van-cell__title">收货人</div>
    <div class="van-cell__value"><span>张三丰</span></div>
    <i class="van-icon van-icon-arrow van-cell__right-icon" aria-hidden="true"></i>
  </div>
  <div class="van-cell van-cell--clickable" role="button" tabindex="0">
    <div class="van-cell__title">收货地址</div>
    <div class="van-cell__value"><span>杭州市余杭区文一西路 969 号</span></div>
    <i class="van-icon van-icon-arrow van-cell__right-icon" aria-hidden="true"></i>
  </div>
  <div class="van-cell van-cell--required">
    <div class="van-cell__title">手机号码</div>
    <div class="van-cell__value"><span>138 0000 0000</span></div>
  </div>
  <div class="van-cell van-cell--clickable van-cell--center" role="button" tabindex="0">
    <i class="van-icon van-icon-cart-o van-cell__left-icon" aria-hidden="true"></i>
    <div class="van-cell__title">
      <span>配送方式</span>
      <div class="van-cell__label">预计明天 14:00 前送达</div>
    </div>
    <div class="van-cell__value"><span>顺丰速运</span></div>
    <i class="van-icon van-icon-arrow van-cell__right-icon" aria-hidden="true"></i>
  </div>
  <div class="van-cell van-cell--borderless van-cell--large">
    <div class="van-cell__title">订单备注</div>
    <div class="van-cell__value"><span>无需发票</span></div>
  </div>
</div>
```

**React（社区包 vant-react，非官方）：**

```jsx
// Vant 官方仅提供 Vue 包；React 侧社区包 `vant-react` 的 Cell
// props 为 url / title / content / description / round（与官方 van-cell 差异较大）。
import { Cell } from 'vant-react';
import 'vant-react/dist/index.css';

export default function OrderInfo({ address, phone }) {
  return (
    <>
      <Cell title="收货人" content="张三丰" url="/order/address" />
      <Cell title="收货地址" content={address} description="可修改配送地址" />
      <Cell title="手机号码" content={phone} />
      <Cell title="配送方式" content="顺丰速运" round />
    </>
  );
}

// 主题定制：官方 Cell 的变量在 Vue 包里，React 社区包用自己的 .vant-cell__* 类名。
// :root{ --van-cell-text-color: #323233; --van-cell-border-color: #EBEDF0; }
// :root{ --van-cell-active-color: #F2F3F5; }
// 深色（仅官方 Vue 包支持）：.van-theme-dark{ --van-text-color: #F5F5F5; }
```

**Vue 3（官方包）：**

```vue
<script setup>
import { CellGroup, Cell } from 'vant';
import 'vant/lib/index.css';

defineProps({
  address: { type: String, default: '杭州市余杭区文一西路 969 号' },
  phone: { type: String, default: '138 0000 0000' },
});
</script>

<template>
  <van-cell-group>
    <van-cell title="收货人" value="张三丰" is-link to="/order/address" />
    <van-cell title="收货地址" :value="address" is-link />
    <van-cell title="手机号码" :value="phone" required />
    <van-cell title="配送方式" value="顺丰速运" label="预计明天 14:00 前送达" is-link center />
    <van-cell title="订单备注" value="无需发票" :border="false" size="large" />
  </van-cell-group>
</template>

<style>
/* 主题定制：覆盖官方 --van-* 变量，不改 .van-cell 源码 */
:root{
  --van-cell-text-color: #323233;
  --van-cell-value-color: #969799;
  --van-cell-label-color: #969799;
  --van-cell-border-color: #EBEDF0;
  --van-cell-active-color: #F2F3F5;
  --van-cell-vertical-padding: 10px;
  --van-cell-horizontal-padding: 16px;
  --van-cell-line-height: 24px;
}
</style>
```

- 左右图标尺寸 16px，左图标右间距 4px，右图标左间距 4px。
- hairline 分割线左右各缩进 16px，与 cell padding 对齐；最后一个 cell 不画线。
- large 变体把上下 padding 从 10px 提到 12px，标题字号升到 16px。
- `--van-cell-large-value-font-size: inherit`，large 变体的 value 不放大。

### 商品卡 Card

电商场景的专用容器。88px 缩略图 + 标题/描述/价格三段式，背景与页面同色。

| 状态 | 表现 |
|---|---|
| default | 背景 `--van-card-background` `--van-background` `#F7F8FA`，padding `8px 16px`，字号 12px |
| 非首张卡 | `margin-top: 8px` |
| thumb 缩略图 | 88px × 88px，右间距 8px，图片圆角 `--van-radius-lg` 8px |
| title 标题 | 字重 600、12px、行高 16px、最多两行（`max-height: 32px`） |
| desc 描述 | 颜色 `#969799`、行高 20px、单行（`max-height: 20px`） |
| price 价格 | 颜色 `--van-text-color` `#323233`、字重 600；整数位 16px + 字体 `--van-price-font`，小数位 12px |
| origin-price 划线原价 | 颜色 `#969799`、10px、`text-decoration: line-through`、左间距 5px |
| tag 角标 | 绝对定位在缩略图左上角（top 2px、left 0） |

```css
.van-card{ padding:8px 16px; font-size:12px; color:#323233; background:#F7F8FA; }
.van-card:not(:first-child){ margin-top:8px; }
.van-card__thumb{ width:88px; height:88px; margin-right:8px; }
.van-card__thumb img{ border-radius:8px; }
.van-card__title{ max-height:32px; font-weight:600; line-height:16px; }
.van-card__desc{ max-height:20px; color:#969799; line-height:20px; }
.van-card__price{ font-weight:600; font-size:12px; }
.van-card__price-integer{ font-size:16px; font-family:var(--van-price-font); }
.van-card__origin-price{ margin-left:5px; color:#969799; font-size:10px; text-decoration:line-through; }
```

**HTML 结构：**

```html
<div class="van-card">
  <div class="van-card__header">
    <a class="van-card__thumb" href="/product/10086">
      <img class="van-image__img" src="/static/goods-10086.jpg" alt="有机牛奶 250ml 整箱装">
      <div class="van-card__tag">
        <span class="van-tag van-tag--danger van-tag--mark">热销</span>
      </div>
    </a>
    <div class="van-card__content">
      <div>
        <div class="van-card__title van-multi-ellipsis--l2">有机纯牛奶 250ml×12 盒 整箱装 冷链直达</div>
        <div class="van-card__desc van-ellipsis">牧场直供 · 顺丰冷链 · 破损包赔</div>
      </div>
      <div class="van-card__bottom">
        <div class="van-card__price">
          <span class="van-card__price-currency">¥</span>
          <span class="van-card__price-integer">59</span>.<span class="van-card__price-decimal">90</span>
        </div>
        <div class="van-card__origin-price">¥ 79.00</div>
        <div class="van-card__num">x2</div>
      </div>
    </div>
  </div>
  <div class="van-card__footer">
    <button type="button" class="van-button van-button--default van-button--small">加入购物车</button>
    <button type="button" class="van-button van-button--danger van-button--small">立即购买</button>
  </div>
</div>
```

**React（社区包 vant-react，非官方）：**

```jsx
// Vant 官方没有 React 版 Card；社区包 `vant-react` 也不含 Card 组件，
// 这里用官方类名（van-card / van-card__*）手写等价 DOM，样式仍走官方变量。
// 官方 Vue 包请用下一段 <van-card>。
import 'vant/lib/index.css';

export default function GoodsCard({ goods }) {
  return (
    <div className="van-card">
      <div className="van-card__header">
        <a className="van-card__thumb" href={`/product/${goods.id}`}>
          <img className="van-image__img" src={goods.thumb} alt={goods.title} />
        </a>
        <div className="van-card__content">
          <div>
            <div className="van-card__title van-multi-ellipsis--l2">{goods.title}</div>
            <div className="van-card__desc van-ellipsis">{goods.desc}</div>
          </div>
          <div className="van-card__bottom">
            <div className="van-card__price">
              <span className="van-card__price-currency">¥</span>
              <span className="van-card__price-integer">{goods.priceInt}</span>
              <span className="van-card__price-decimal">.{goods.priceDec}</span>
            </div>
            <div className="van-card__origin-price">¥ {goods.originPrice}</div>
            <div className="van-card__num">x{goods.num}</div>
          </div>
        </div>
      </div>
    </div>
  );
}

// 主题定制：:root{ --van-card-background: #F7F8FA; --van-card-text-color: #323233; }
//          :root{ --van-card-desc-color: #969799; --van-card-thumb-size: 88px; }
```

**Vue 3（官方包）：**

```vue
<script setup>
import { Card, Button, Tag } from 'vant';
import 'vant/lib/index.css';

const goods = {
  id: 10086,
  title: '有机纯牛奶 250ml×12 盒 整箱装 冷链直达',
  desc: '牧场直供 · 顺丰冷链 · 破损包赔',
  thumb: '/static/goods-10086.jpg',
  price: '59.90',
  originPrice: '79.00',
  num: 2,
};
</script>

<template>
  <van-card
    tag="热销"
    :num="goods.num"
    :price="goods.price"
    :desc="goods.desc"
    :title="goods.title"
    :thumb="goods.thumb"
    :origin-price="goods.originPrice"
    currency="¥"
  >
    <template #tags>
      <van-tag type="danger" plain>限时</van-tag>
    </template>
    <template #footer>
      <van-button size="small">加入购物车</van-button>
      <van-button size="small" type="danger">立即购买</van-button>
    </template>
  </van-card>
</template>

<style>
/* 主题定制：覆盖官方 --van-card-* 变量，不改 .van-card 源码 */
:root{
  --van-card-background: #F7F8FA;      /* 卡片与页面同色，靠色差分组 */
  --van-card-text-color: #323233;
  --van-card-desc-color: #969799;
  --van-card-thumb-size: 88px;
  --van-card-title-line-height: 16px;
  --van-card-price-integer-font-size: 16px;
}
</style>
```

- content 区 `min-height: 88px`，与缩略图等高，保证价格行底部对齐。
- 标题最多两行（16px × 2 = 32px），描述最多一行（20px）。
- 价格整数位与小数位用不同字号（16px / 12px），且都走 `--van-price-font`。
- footer 区右对齐，按钮之间左间距 5px。
- 卡片背景是页面色 `#F7F8FA` 而不是白色——它靠与列表的色差而非边框区分。

### 标签 Tag

促销标记。默认 2px 圆角、行高 16px；large 档升到 4px 圆角与 14px 字号。

| 状态 | 表现 |
|---|---|
| default | 背景 `--van-tag-default-color` `#969799`，文字 `#FFFFFF`，12px / 行高 16px，padding `0 4px`，圆角 2px |
| danger | 背景 `#EE0A24`，文字 `#FFFFFF` |
| primary | 背景 `#1989FA`，文字 `#FFFFFF` |
| success / warning | 背景分别为 `#07C160` / `#FF976A`，文字 `#FFFFFF` |
| plain 变体 | 背景 `--van-background-2`（深色模式 transparent），文字取对应类型色，用 1px `currentColor` 伪元素描边 |
| medium | padding 改为 `2px 6px`，其余不变 |
| large | padding `4px 8px`、字号 14px、圆角 `--van-radius-md` 4px |
| round | 圆角 `--van-radius-max` 999px |
| mark | 圆角 `0 999px 999px 0`，并在右侧补 2px 宽的空内容 |

```css
.van-tag{
  display:inline-flex; align-items:center;
  padding:0 4px;
  font-size:12px; line-height:16px;
  color:#fff; border-radius:2px;
}
.van-tag--danger{ background:#EE0A24; }
.van-tag--default{ background:#969799; }
.van-tag--plain{ background:var(--van-background-2); border-color:currentColor; }
.van-tag--large{ padding:4px 8px; font-size:14px; border-radius:4px; }
.van-tag--round{ border-radius:999px; }
```

**HTML 结构：**

```html
<div role="group" aria-label="促销标签">
  <span class="van-tag van-tag--danger">限时</span>
  <span class="van-tag van-tag--primary">新品</span>
  <span class="van-tag van-tag--success">包邮</span>
  <span class="van-tag van-tag--warning">满减</span>
  <span class="van-tag van-tag--default">已售罄</span>
</div>
<span class="van-tag van-tag--danger van-tag--plain">会员价</span>
<span class="van-tag van-tag--primary van-tag--medium">满 199 减 20</span>
<span class="van-tag van-tag--danger van-tag--large">跨店满减</span>
<span class="van-tag van-tag--danger van-tag--round">直播间专享</span>
<span class="van-tag van-tag--danger van-tag--mark">热销</span>
<span class="van-tag van-tag--primary van-tag--medium">
  <span>已选规格</span>
  <i class="van-icon van-icon-cross van-tag__close" role="button" tabindex="0" aria-label="移除已选规格"></i>
</span>
```

- 默认档 padding `0 4px`、medium 档 `2px 6px`、large 档 `4px 8px`。
- plain 变体用 `::before` 伪元素画 1px `currentColor` 边框，圆角继承。
- 关闭图标左间距 2px。
- mark 变体用于商品角标，右下角贴圆、左上角贴直。

### 对话框 Dialog

居中模态。宽 320px、圆角 16px、按钮高 48px；窄屏（≤321px）退化为 90% 宽。

| 状态 | 表现 |
|---|---|
| default | 宽 320px、圆角 16px、背景 `--van-background-2` `#FFFFFF`、字号 16px，`top: 45%` |
| header 标题 | 字重 600、行高 24px、上 padding 26px、居中、文字 `#323233` |
| message 正文 | padding `26px 24px`、14px / 行高 20px、最大高 60vh、居中、`white-space: pre-wrap` |
| 有标题时的正文 | 上 padding 改为 8px，文字色改为 `--van-gray-7` `#646566` |
| confirm 按钮 | 高 48px、`flex: 1`、文字色 `--van-primary-color` `#1989FA` |
| cancel 按钮 | 高 48px、`flex: 1`、无边框无圆角、文字色继承 |
| round-button 变体 | footer padding `8px 24px 16px`，按钮高降到 36px，confirm 文字 `#FFFFFF`、按钮组两端圆角 999px |
| small screen（≤321px） | 宽度由 320px 改为 90% |
| enter / leave | enter-from `translate3d(0,-50%,0) scale(0.7)` + opacity 0；leave-active `scale(0.9)` + opacity 0；transition 0.3s |

```css
.van-dialog{ top:45%; width:320px; font-size:16px; background:#fff; border-radius:16px; transition:.3s; }
.van-dialog__header{ padding-top:26px; font-weight:600; line-height:24px; text-align:center; }
.van-dialog__message{ max-height:60vh; padding:26px 24px; font-size:14px; line-height:20px; text-align:center; }
.van-dialog__message--has-title{ padding-top:8px; color:#646566; }
.van-dialog__confirm,.van-dialog__cancel{ flex:1; height:48px; border:0; border-radius:0; }
.van-dialog__confirm{ color:#1989FA; }
@media (max-width:321px){ .van-dialog{ width:90%; } }
```

**HTML 结构：**

```html
<div class="van-overlay" aria-hidden="true"></div>
<div class="van-popup van-popup--center van-dialog" role="dialog" aria-modal="true"
     aria-labelledby="van-dialog-title" tabindex="0">
  <div class="van-dialog__header" id="van-dialog-title">确认提交订单</div>
  <div class="van-dialog__content">
    <div class="van-dialog__message van-dialog__message--has-title">
      共 3 件商品，合计 ¥ 128.80。提交后订单将进入「待发货」状态，是否继续？
    </div>
  </div>
  <div class="van-dialog__footer van-hairline--top">
    <button type="button" class="van-button van-dialog__cancel">
      <div class="van-button__content"><span class="van-button__text">再看看</span></div>
    </button>
    <button type="button" class="van-button van-dialog__confirm">
      <div class="van-button__content"><span class="van-button__text">确认提交</span></div>
    </button>
  </div>
</div>
```

- 无标题时 message 的上下 padding 都是 26px；有标题时上 padding 降到 8px。
- isolated header（无正文）padding 为 `24px 0`。
- round-button 变体把按钮变成胶囊组，footer 高度自适应。
- 动效属性是 `transform, opacity`，避免文字模糊时加 `backface-visibility: hidden`。

### 导航栏 NavBar / 标签栏 TabBar

导航栏 46px、标题 16px/600；标签栏 50px。两者都挂在 `--van-background-2` 上。

| 状态 | 表现 |
|---|---|
| nav-bar default | 高 46px、背景 `--van-background-2` `#FFFFFF`、行高 22px、标题居中 |
| nav-bar 标题 | 16px / 字重 600、文字 `--van-text-color` `#323233`、最大宽 60% |
| nav-bar 左右文字/图标 | 左右 padding 16px、14px、颜色 `--van-primary-color` `#1989FA`；箭头图标 16px、右间距 4px |
| nav-bar disabled | 左右区域 `opacity: 0.5`、cursor: not-allowed |
| tabbar default | 高 50px、`box-sizing: content-box`、宽 100%、背景 `--van-background-2` `#FFFFFF`、`z-index: 1` |
| nav-bar fixed / safe-area | `position: fixed; top: 0`，可叠加 `env(safe-area-inset-top)` |

```css
.van-nav-bar{ line-height:22px; text-align:center; background:#fff; user-select:none; }
.van-nav-bar__content{ display:flex; align-items:center; height:46px; }
.van-nav-bar__title{ max-width:60%; margin:0 auto; font-weight:600; font-size:16px; color:#323233; }
.van-nav-bar__left,.van-nav-bar__right{ position:absolute; top:0; bottom:0; display:flex; align-items:center; padding:0 16px; font-size:14px; }
.van-nav-bar__text{ color:#1989FA; }
.van-tabbar{ display:flex; width:100%; height:50px; background:#fff; }
```

**HTML 结构：**

```html
<div class="van-nav-bar" role="navigation" aria-label="商品详情">
  <div class="van-nav-bar__content">
    <div class="van-nav-bar__left">
      <i class="van-icon van-icon-arrow-left van-nav-bar__arrow" role="button" tabindex="0" aria-label="返回"></i>
      <span class="van-nav-bar__text">返回</span>
    </div>
    <div class="van-nav-bar__title van-ellipsis">商品详情</div>
    <div class="van-nav-bar__right">
      <span class="van-nav-bar__text">分享</span>
    </div>
  </div>
</div>
<div class="van-tabbar van-tabbar--fixed" role="tablist" aria-label="主导航">
  <div class="van-tabbar-item van-tabbar-item--active" role="tab" aria-selected="true" tabindex="0">
    <div class="van-tabbar-item__icon"><i class="van-icon van-icon-home-o" aria-hidden="true"></i></div>
    <div class="van-tabbar-item__text">首页</div>
  </div>
  <div class="van-tabbar-item" role="tab" aria-selected="false" tabindex="0">
    <div class="van-tabbar-item__icon"><i class="van-icon van-icon-apps-o" aria-hidden="true"></i></div>
    <div class="van-tabbar-item__text">分类</div>
  </div>
  <div class="van-tabbar-item" role="tab" aria-selected="false" tabindex="0">
    <div class="van-tabbar-item__icon"><i class="van-icon van-icon-cart-o" aria-hidden="true"></i></div>
    <div class="van-tabbar-item__text">购物车</div>
  </div>
  <div class="van-tabbar-item" role="tab" aria-selected="false" tabindex="0">
    <div class="van-tabbar-item__icon"><i class="van-icon van-icon-user-o" aria-hidden="true"></i></div>
    <div class="van-tabbar-item__text">我的</div>
  </div>
</div>
```

- 导航栏标题最大宽 60%，超出走省略。
- 导航栏左右区是绝对定位（top/bottom 0），垂直居中。
- 标签栏用 `box-sizing: content-box`，方便外层叠加安全区 padding。
- 导航栏 z-index 1；fixed 变体贴顶。

### 表单 Field / 输入框

Field 复用 Cell 的行高与 padding，输入控件本身无边框、透明背景。

| 状态 | 表现 |
|---|---|
| input default | 背景 transparent、border 0、文字 `--van-text-color` `#323233`、行高 inherit、宽度 100% |
| placeholder | 文字色 `--van-text-color-3` `#C8C9CC` |
| disabled | 文字色 `#C8C9CC`、cursor: not-allowed、`opacity: 1`（并加 `-webkit-text-fill-color` 兼容 iOS Safari） |
| error | 文字与 placeholder 均为 `--van-danger-color` `#EE0A24`；错误信息 12px、同色 |
| readonly | cursor: default |
| label | 固定宽 `6.2em`、右间距 12px、文字 `#323233`；`--top` 变体改为 100% 宽 + 下间距 4px |
| required 星号 | label 前 2px 间距的红色 `#EE0A24` 星号 |
| clear / right icon | 18px、`padding: 0 8px`、右外边距 -8px；clear 色 `#C8C9CC`、right icon 色 `#969799` |
| word-limit | 上间距 4px、右对齐、12px / 行高 16px、颜色 `#646566` |

```css
.van-field{ flex-wrap:wrap; }
.van-field__label{ width:6.2em; margin-right:12px; color:#323233; }
.van-field__control{ width:100%; padding:0; color:#323233; background:transparent; border:0; line-height:inherit; }
.van-field__control::placeholder{ color:#C8C9CC; }
.van-field__control:disabled{ color:#C8C9CC; cursor:not-allowed; -webkit-text-fill-color:#C8C9CC; }
.van-field__control--error{ color:#EE0A24; }
.van-field__error-message{ color:#EE0A24; font-size:12px; }
.van-field__clear,.van-field__right-icon{ font-size:18px; padding:0 8px; margin-right:-8px; }
```

**HTML 结构：**

```html
<div class="van-cell-group">
  <div class="van-cell van-field van-field--disabled">
    <div class="van-cell__title van-field__label van-field__label--required">
      <label for="van-field-name">收货人</label>
    </div>
    <div class="van-cell__value van-field__value">
      <div class="van-field__body">
        <input id="van-field-name" type="text" class="van-field__control"
               placeholder="请填写收货人姓名" maxlength="20">
        <i class="van-icon van-icon-clear van-field__clear" aria-hidden="true"></i>
      </div>
    </div>
  </div>
  <div class="van-cell van-field">
    <div class="van-cell__title van-field__label">
      <label for="van-field-phone">手机号码</label>
    </div>
    <div class="van-cell__value van-field__value">
      <div class="van-field__body">
        <input id="van-field-phone" type="tel" class="van-field__control van-field__control--error"
               value="1380000" aria-invalid="true" aria-describedby="van-field-phone-msg">
      </div>
    </div>
    <div class="van-field__error-message" id="van-field-phone-msg" role="alert">
      手机号码应为 11 位数字
    </div>
  </div>
  <div class="van-cell van-field">
    <div class="van-cell__title van-field__label">
      <label for="van-field-note">订单备注</label>
    </div>
    <div class="van-cell__value van-field__value">
      <div class="van-field__body">
        <input id="van-field-note" type="text" class="van-field__control"
               placeholder="选填，可填写配送要求" maxlength="50">
      </div>
      <div class="van-field__word-limit">0/50</div>
    </div>
  </div>
</div>
```

- label 默认宽 `6.2em`（随字号缩放），可切 `center` / `right` / `top` 对齐。
- textarea 最小高度 60px（`--van-field-text-area-min-height`）。
- 清除与右侧图标 18px，用负 margin 抵消 padding，让点击热区外扩 8px。
- 字数统计与错误信息都是 12px，但颜色不同（`#646566` vs `#EE0A24`）。

### 宿主环境规范

Vant 是官方开源的 Vue 3 移动端组件库（npm `vant` latest `4.10.2`，keywords 为 ui / vue / vue3 / mobile），宿主环境这一章讲的是**主题定制机制**：全部 token 以 `--van-*` CSS 变量声明在 `:root` 上，运行时通过 `ConfigProvider` 的 `themeVars` 覆盖，键名做 camelCase → kebab-case 转换后加上 `--van-` 前缀。**最关键的一条：`--van-primary-color` 的实际取值是 `--van-blue: #1989FA`，红色 `#EE0A24` 承担的是危险 / 促销语义**。深色由 `.van-theme-dark` 类切换，但官方只覆盖文字、边框、激活态与三级背景，红蓝绿橙与灰阶不换档。断点只有一条 `@media (max-width: 321px)`（对话框宽 320px → 90%），全库零 `:hover`，只有 `:active` 遮罩与 Cell 的 `#F2F3F5`。

#### 主题定制：ConfigProvider 与 --van-* 变量体系

以下变量名与取值全部来自官方 `packages/vant/src/style/css-variables.less` 与各组件 `index.less`，以及官方产物 `vant@4.10.2/lib/index.css`，可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| ConfigProvider | `themeVars / themeVarsDark / themeVarsLight / themeVarsScope` | `mapThemeVarsToCSSVars()` 把 `primaryColor` 之类的 camelCase 键转成 `--van-primary-color`（`insertDash` + `kebabCase`）；`themeVarsScope: 'local'` 写在包裹元素上，`'global'` 同步到 `document.documentElement` |
| 深色开关 | `documentElement.classList.add('van-theme-' + theme)` | `ConfigProvider` 的 `theme` prop（'light' | 'dark'）在 `documentElement` 上加 `van-theme-light` / `van-theme-dark` 类 |
| 默认主色 | `--van-primary-color: var(--van-blue)` | 官方源码里 primary 指向蓝色 `#1989FA`，**不是红色**；红色是 `--van-red: #EE0A24` = `--van-danger-color` |
| 促销 / 危险红 | `--van-red: #EE0A24` | `--van-danger-color`、`--van-tag-danger-color`、`--van-field-required-mark-color`、`--van-cell-required-color` 都指向它 |
| 促销渐变 | `--van-gradient-red: linear-gradient(to right, #FF6034, #EE0A24)` | 按钮传 `color` 时用 `background` 而非 `background-color`，因此渐变可用；含 gradient 时边框被置 0 |
| 灰阶八级 | `gray-1 #F7F8FA … gray-8 #323233` | 扁平命名无色阶生成机制；`--van-text-color` = gray-8、`--van-text-color-2` = gray-6、`--van-text-color-3` = gray-5、`--van-border-color` = gray-3、`--van-active-color` = gray-2 |
| 唯一断点 | `@media (max-width: 321px)` | 官方只声明这一条（`dialog/index.less`），把 `--van-dialog-small-screen-width`（90%）应用到对话框；另有 Calendar 的 `max-width: 350px` 字号微调 |
| hover | `全库无 :hover` | 官方 `lib/index.css` 中 `:hover` 出现 0 次；按压反馈只有按钮 `::before` 黑色 10% 遮罩与 Cell 的 `--van-active-color` #F2F3F5 |
| 样式入口 | `vant/lib/index.css` | 已验证可下载（199,570 字节），含 `:root,:host` 与 `.van-theme-dark` 两类变量块 |

```css
/* 运行时主题定制：ConfigProvider 的 themeVars 会被写成 --van-* 变量 */
:root{
  --van-blue: #1989FA;        /* --van-primary-color 的实际取值 */
  --van-red: #EE0A24;         /* 危险 / 促销 / 必填星号 */
  --van-green: #07C160;
  --van-orange: #FF976A;
  --van-radius-md: 4px;       /* 按钮圆角 */
  --van-radius-lg: 8px;       /* 商品图圆角 */
  --van-button-default-height: 44px;
  --van-disabled-opacity: 0.5;
}

/* 深色：官方 .van-theme-dark 只覆盖这 8 项 */
.van-theme-dark{
  --van-text-color: #F5F5F5;
  --van-text-color-2: #707070;
  --van-text-color-3: #4D4D4D;
  --van-border-color: #3A3A3C;
  --van-active-color: #3A3A3C;
  --van-background: #000000;
  --van-background-2: #1C1C1E;
  --van-background-3: #37363B;
}
```

- `--van-primary-color` 官方就是 `--van-blue`（`#1989FA`）。把红色当主色覆盖到 primary 上，会让导航栏文字、链接、主按钮、对话框确认按钮同时变成危险色。
- `ConfigProvider` 的 `themeVars` 键名是 camelCase：`primaryColor` → `--van-primary-color`，`buttonDefaultHeight` → `--van-button-default-height`（`insertDash` 负责在字母与数字之间补连字符，如 `gray1` → `gray-1`）。
- 深色模式官方 `.van-theme-dark` 只覆盖 8 个变量（文字三档 + 边框 + 激活态 + 背景三档），红蓝绿橙与 `--van-gray-1..8` 不换档——这是官方原值，不要自己补。
- Vant 没有 hover：所有按压态要么是按钮 `::before` 黑色遮罩 opacity 0→0.1，要么是 Cell 背景切到 `--van-active-color`（`#F2F3F5`）。
- 全库零 `box-shadow`，层级只靠「页面 `#F7F8FA` + 容器 `#FFFFFF`」色差、1px `#DCDEE0` 边框与 0.5px hairline（`transform: scaleY(0.5)`）。

#### 官方包接入与类名前缀

Vant 官方只发布 Vue 包；React 侧只有社区包 `vant-react`（npm `0.3.1`，仓库 `mxdi9i7/vant-react`），它的类名前缀是 `vant-*` 而非 `van-*`，且不含 Card / Dialog 等组件，属**需人工复核**的第三方实现。

| 项 | 值 | 说明 |
|---|---|---|
| Vue 3 包 | `vant` | npm latest `4.10.2`（`main` lib/vant.cjs.js、`module` es/index.mjs）；`keywords` 为 ui / vue / vue3 / mobile / frontend / component |
| Vue 样式 | `vant/lib/index.css` | 已验证可下载；`:root,:host` 声明全部 `--van-*` 变量 |
| 组件标签 | `<van-button> / <van-cell> / <van-card>` | `createNamespace('button')` 生成 `van-button` 与 `van-button--primary` / `van-button__content` 这套 BEM 类名 |
| 图标 | `van-icon van-icon-*` | 官方内置字体图标：`van-icon-arrow`、`van-icon-arrow-left`、`van-icon-clear`、`van-icon-cross`、`van-icon-cart-o`、`van-icon-home-o` 等 |
| React 侧 | `vant-react（社区，非官方）` | npm `0.3.1`，`main` dist/index.js、`module` dist/index.modern.js、`peerDependencies` 为 `react ^16.0.0`；导出 Button / Cell / Field / Tag / Navbar / Popup / Search 等，**不含 Card / Dialog / Tabbar**，类名为 `vant-button` 等 |
| 类名不可改 | `van-* 前缀` | `bem()` 由 `createNamespace` 统一生成，组件的按压遮罩、hairline、plain 描边都挂在这些类名上 |

```css
/* 接入：样式先引入，业务侧只覆盖变量 */
@import 'vant/lib/index.css';

/* 业务主题（等价于 ConfigProvider themeVars={{ primaryColor: '#1989FA' }}） */
:root{
  --van-primary-color: #1989FA;
  --van-danger-color: #EE0A24;
  --van-radius-md: 4px;
}

/* 按需引入时每个组件有独立样式入口 */
/* import 'vant/es/button/style'; */
```

- Vant 官方仓库（`vant-ui/vant`）下没有任何 React 包，`packages/` 只有 vant / vant-cli / vant-icons / vant-use 等 Vue 相关目录。
- 如果必须用 React，官方类名仍可复用：手写 `van-card` / `van-card__thumb` 这套 DOM + 引入 `vant/lib/index.css` 即可拿到官方样式，组件逻辑（价格拆分、角标）自己实现。
- 定制主题永远走 `--van-*` 变量覆盖，不要改 `.van-button--primary { background: ... }` 这类组件样式。

## 5. Layout Principles

Vant 的间距是 6 级固定刻度：4 / 8 / 12 / 16 / 24 / 32px（`--van-padding-base` / `-xs` / `-sm` / `-md` / `-lg` / `-xl`）。列表单元格左右 16px、上下 10px；商品卡 padding `8px 16px`、卡间距 8px；对话框左右 24px。这个刻度比 Arco 的 22 级简单得多，因为它只需要服务移动端的单一视口宽度。

组件高度按「触控下限」设计：默认按钮 44px、大按钮 50px、对话框按钮 48px、导航栏 46px、标签栏 50px。商品卡缩略图固定 88px，content 区 `min-height: 88px` 保证价格行底部对齐。价格区是独立排版单元：整数位 16px、小数位 12px、划线原价 10px。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| van-padding-base | `4px` | 图标与文字间距、Cell label 上间距、mini 按钮 padding、Tag 默认 padding | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-padding-xs | `8px` | Cell 必填星号左距、small 按钮 padding、商品卡缩略图右间距、卡间距、Tag large padding | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-padding-sm | `12px` | Cell large 上下 padding、Field label 右间距、clear 图标 padding | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-padding-md | `16px` | Cell 左右 padding、导航栏左右 padding、商品卡左右 padding、hairline 缩进 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-padding-lg | `24px` | 对话框 message 左右 padding、isolated header padding | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| van-padding-xl | `32px` | 大区块留白（官方声明的最后一档） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| cell 纵向 | `10px` | Cell 上下 padding（large 变体为 12px） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/cell/index.less) |
| dialog message 纵向 | `26px` | 对话框正文上下 padding（有标题时上 padding 降为 8px） | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/dialog/index.less) |

### 栅格与容器

- 单列满宽布局，页面左右安全边距统一 16px（与 Cell padding 对齐）。
- Cell 行高 24px + 上下各 10px padding → 单行单元格最小高 44px，天然满足触控下限。
- 商品卡缩略图固定 88px × 88px，右间距 8px；content 区 `min-height: 88px`。
- 对话框固定 320px 宽、top 45%；窄屏（≤321px）退化为 90% 宽。
- 弹层圆角 16px（`--van-popup-round-radius`），居中弹层最大宽 `calc(100vw - 32px)`。
- 导航栏标题最大宽 60%，标签栏 `box-sizing: content-box` 以便叠加安全区。

### 留白哲学

- 列表页极紧：Cell 上下各 10px，靠 0.5px hairline 分隔而不是空白。
- 商品卡之间只留 8px，卡片背景与页面同色（`#F7F8FA`），靠色差与间距共同分组。
- hairline 分割线左右各缩进 16px，与内容左边缘对齐；最后一个 cell 不画线。
- 对话框正文上下 26px 是全库最大的纵向留白，用于把「决策」与「背景」分开。
- 留白永远服务于点击热区与阅读分组，不做装饰性大块空白。

## 6. Depth & Elevation

Vant 是零阴影体系。全部组件（按钮、单元格、商品卡、标签、导航栏、标签栏、对话框）都不声明 `box-shadow`；层级完全靠「页面 `#F7F8FA` + 容器 `#FFFFFF`」的色差、1px 边框（`#DCDEE0`）与 0.5px hairline 完成。弹层靠 `--van-popup-transition: transform 0.3s` 的位移动效与背景色差建立层级。

唯一的「深度」手法是 hairline：`transform: scaleY(0.5)` 把 1px 边框缩成真 0.5px，用于 Cell 底边、按钮 hairline 变体、Tag plain 描边。这是移动端高分屏的常规做法，生成界面时应保留而不是换成实色 1px。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat（0） | `none` | 按钮、Cell、商品卡、标签、导航栏、标签栏、对话框——全库无 box-shadow | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| Hairline（0.5px） | `1px border + transform: scaleY(0.5)，色 var(--van-border-color) #EBEDF0` | Cell 底边（左右缩进 16px）、按钮 hairline 变体、Tag plain 描边 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/mixins/hairline.less) |
| Fill（色阶） | `页面 #F7F8FA → 容器 #FFFFFF → 按压 #F2F3F5` | 页面 / 卡片 / Cell 的三级分离与点击反馈 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |
| Border（1px） | `1px solid var(--van-gray-4) #DCDEE0` | 默认按钮描边 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/button/index.less) |
| Press mask（按压遮罩） | `::before 黑色遮罩 opacity 0 → 0.1，圆角 inherit` | 按钮按压态；`--van-active-opacity: 0.6` 用于 haptics-feedback 类 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/button/index.less) |
| Popup（弹层） | `背景 var(--van-background-2) + transition: transform 0.3s + 圆角 16px` | 底部/居中/侧边弹层，靠位移与圆角建立层级，无阴影 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/popup/index.less) |
| Opacity（禁用） | `opacity: var(--van-disabled-opacity) 0.5` | 禁用按钮、禁用导航栏左右区 | [来源](https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less) |

### 深色模式实现

Vant 的深色模式是**官方独立声明的 `.van-theme-dark` 变量块**，由 `ConfigProvider` 的 `theme` prop 在 `documentElement` 上加 `van-theme-dark` 类触发。**必须注意它的覆盖范围有限**：官方只覆盖文字三档（`#F5F5F5` / `#707070` / `#4D4D4D`）、边框与激活态（`#3A3A3C`）、三级背景（`#000000` / `#1C1C1E` / `#37363B`）共 8 个变量；**红 `#EE0A24`、蓝 `#1989FA`、绿 `#07C160`、橙 `#FF976A` 四个品牌色与 `--van-gray-1..8` 八级灰阶在深色下不换档**。所以深色模式在 Vant 里的定位是「夜间不刺眼」，不是一套完整的品牌重塑；下面 CSS 里深色块只写官方声明的 8 项，其余变量沿用 `:root` 的浅色值。

**切换策略：** prefers-color-scheme 跟随系统 + 手动覆盖（html[data-theme='light'|'dark'] 加 van-theme-dark 类，优先级高于系统）

```css
/* 1. 浅色默认（官方 :root,:host 值） */
:root{
  --van-text-color: #323233; --van-text-color-2: #969799; --van-text-color-3: #C8C9CC;
  --van-border-color: #EBEDF0; --van-active-color: #F2F3F5;
  --van-background: #F7F8FA; --van-background-2: #FFFFFF; --van-background-3: #FFFFFF;
  /* 品牌色与灰阶：深浅两版一致，官方深色不换档 */
  --van-blue: #1989FA; --van-red: #EE0A24;
  --van-green: #07C160; --van-orange: #FF976A;
  --van-radius-md: 4px;
}

/* 2. 跟随系统深色：只覆盖官方 .van-theme-dark 声明的 8 项 */
@media (prefers-color-scheme: dark){
  html:not([data-theme='light']){
    --van-text-color: #F5F5F5; --van-text-color-2: #707070; --van-text-color-3: #4D4D4D;
    --van-border-color: #3A3A3C; --van-active-color: #3A3A3C;
    --van-background: #000000; --van-background-2: #1C1C1E; --van-background-3: #37363B;
  }
}

/* 3. 手动覆盖（优先级高于系统） */
html[data-theme='light']{
  --van-text-color: #323233; --van-text-color-2: #969799; --van-text-color-3: #C8C9CC;
  --van-border-color: #EBEDF0; --van-active-color: #F2F3F5;
  --van-background: #F7F8FA; --van-background-2: #FFFFFF; --van-background-3: #FFFFFF;
}
html[data-theme='dark']{
  --van-text-color: #F5F5F5; --van-text-color-2: #707070; --van-text-color-3: #4D4D4D;
  --van-border-color: #3A3A3C; --van-active-color: #3A3A3C;
  --van-background: #000000; --van-background-2: #1C1C1E; --van-background-3: #37363B;
}

/* 4. 组件只引用变量 */
body{ background: var(--van-background); color: var(--van-text-color); }
.van-cell{ background: var(--van-background-2); }
.van-cell::after{ border-bottom-color: var(--van-border-color); }
.van-nav-bar, .van-tabbar{ background: var(--van-background-2); }
.van-dialog{ background: var(--van-background-2); }
```

- **覆盖范围有限是官方原值，不是遗漏**：`.van-theme-dark` 官方只声明 8 个变量——文字 `#F5F5F5` / `#707070` / `#4D4D4D`、边框与激活态 `#3A3A3C`、背景 `#000000` / `#1C1C1E` / `#37363B`。
- **红蓝绿橙与灰阶不换档**：`--van-red` `#EE0A24`、`--van-blue` `#1989FA`、`--van-green` `#07C160`、`--van-orange` `#FF976A` 与 `--van-gray-1..8` 在深浅两版完全一致，官方刻意不重算。
- 深色不是纯黑反色：页面是 `#000000`，一级容器 `#1C1C1E`，三级容器 `#37363B`，靠色差而非阴影分层（全库零 `box-shadow`）。
- 辅助文字在深色下比浅色更暗（`#969799 → #707070`、`#C8C9CC → #4D4D4D`），这是官方原值而非常规提亮，实际可读性**需人工复核**。
- 另有两个组件级深色覆盖：`--van-button-plain-background: transparent`（plain 按钮去掉白底）与 `--van-number-keyboard-background` 系列（键盘用 gray-8 / gray-7 / gray-6）。
- `ConfigProvider` 的 `themeVarsDark` / `themeVarsLight` 可在不改 CSS 的前提下分别给两版追加变量；`themeVarsScope: 'global'` 会同步到 `documentElement`。
- 结构、间距、字号、圆角在两版完全一致，深色只改色值；组件 CSS 一律引用 `var(--van-*)`，不出现字面 hex。

## 7. Do's and Don'ts

### Do

- ✅ 默认主色用蓝色 `#1989FA`（`--van-primary-color`），红色 `#EE0A24` 只用于促销、价格、危险与必填星号。
- ✅ 正文用 14px / 行高 20px；标题与价格整数位用 16px；辅助文字用 12px / 行高 18px。
- ✅ 按钮默认 44px 高、大按钮 50px，Cell 行高 24px + 上下各 10px padding。
- ✅ 分割线用 `1px` + `transform: scaleY(0.5)` 的 hairline，颜色 `#EBEDF0`，左右各缩进 16px。
- ✅ 圆角走四档：标签 2px、按钮 4px、商品图 8px、弹层与对话框 16px、胶囊 999px。
- ✅ 按压反馈用黑色 10% 遮罩（按钮）或背景换成 `#F2F3F5`（Cell），不用位移缩放。
- ✅ 禁用态统一用 `opacity: 0.5`，不要自己调灰度色值。
- ✅ 价格按整数位 16px / 小数位 12px / 划线原价 10px 三档排版，字体走 `--van-price-font`。
- ✅ 商品卡缩略图固定 88px，content 区 `min-height: 88px` 保证价格行底部对齐。
- ✅ 深色模式加 `.van-theme-dark` 类：背景 `#000`、容器 `#1C1C1E`、三级 `#37363B`、文字 `#F5F5F5`。

### Don't

- ❌ 不要把红色当成默认主色。Vant 的 `--van-primary-color` 是蓝色 `#1989FA`。
- ❌ 不要给任何组件加 box-shadow。Vant 全库零阴影。
- ❌ 不要把分割线写成实色 1px。必须用 hairline（`scaleY(0.5)`）+ `#EBEDF0`。
- ❌ 不要用 12px 以上圆角做按钮。按钮是 4px，胶囊用 999px。
- ❌ 不要用 600 以上的字重。Vant 只有一个粗体档 `--van-font-bold: 600`。
- ❌ 不要把正文改成 16px。16px 是 default 按钮、导航栏标题与价格整数位。
- ❌ 不要自己造 hover 色。Vant 没有 hover，只有 `:active` 遮罩与 Cell 的 `#F2F3F5`。
- ❌ 不要在深色模式把灰阶整体反色。官方只覆盖文字、边框、激活态与三级背景，品牌色不换档。
- ❌ 不要给 Cell 加圆角或卡片阴影。Cell 靠 hairline 分隔，背景 `#FFFFFF`。
- ❌ 不要把商品卡背景设成白色。官方 `--van-card-background` 是页面色 `#F7F8FA`。
- ❌ 不要用位移/缩放做按钮按压反馈。官方是黑色 10% 遮罩。
- ❌ 不要在正文写 `font-family: PingFang SC` 开头。官方栈是 `-apple-system` 优先。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。重点：主题定制走 `--van-*` 变量覆盖、类名与 DOM 层级不能改、深色只能按官方 `.van-theme-dark` 的范围切换、不要把组件库 token 与 App 品牌 token 混用、`--van-primary-color` 是蓝色不是红色。

#### 主题定制覆盖 --van-* 变量，不改组件源码

Vant 官方把全部 token 声明在 `:root` 上，`ConfigProvider` 的 `themeVars` 本质也是写这些变量。

**✅ 正确：**

```css
/* 覆盖变量：所有类型与状态自动跟随 */
:root{
  --van-blue: #1989FA;          /* --van-primary-color 的实际取值 */
  --van-red: #EE0A24;           /* 危险 / 促销 */
  --van-green: #07C160;
  --van-orange: #FF976A;
  --van-radius-md: 4px;
  --van-button-default-height: 44px;
}
.van-button--primary{ background: var(--van-primary-color); }
```

**❌ 错误：**

```css
/* 直接改组件样式：plain / disabled / loading 三个变体全错 */
.van-button--primary{ background: #1989FA; border-color: #1989FA; }
.van-button--danger{ background: #EE0A24; border-color: #EE0A24; }
.van-button--plain{ background: #FFFFFF; color: #1989FA; }
.van-button--disabled{ opacity: 0.4; }
```

**为什么：** Vant 的 plain 变体靠 `background: var(--van-button-plain-background)` + `currentColor` 描边，disabled 靠 `opacity: var(--van-disabled-opacity)`（0.5），按压靠 `::before` 黑色遮罩。硬编码组件样式会让 plain 在深色下仍是白底（官方深色是 `transparent`），也会把禁用态从 0.5 改成别的透明度，破坏全库一致性。

#### 类名与 DOM 层级不能改

Vant 的 hairline、按压遮罩、plain 描边全部挂在固定类名与固定层级上。

**✅ 正确：**

```css
/* 保持官方层级：button > __content > __text */
<button class="van-button van-button--danger van-button--normal">
  <div class="van-button__content">
    <span class="van-button__text">立即购买</span>
  </div>
</button>
/* 样式只在外层加 */
.van-button--danger{ width: 100%; }
```

**❌ 错误：**

```css
/* 拆掉 __content 层级：按压遮罩与图标间距失效 */
<button class="van-button van-button--danger">立即购买</button>
.van-button{ padding: 12px 24px; background: #EE0A24; color: #FFFFFF; }
.van-button::before{ display: none; }
```

**为什么：** `van-button__content` 负责 flex 居中与 `--van-padding-base`（4px）的图标文字间距，按压遮罩 `::before` 的圆角是 `inherit` 并铺满整个按钮。去掉 `__content` 后图标与文字会贴在一起，自己写的 padding 又会盖掉官方按档位（normal `0 15px` / small `0 8px` / mini `0 4px`）的间距；把 `::before` 干掉等于删掉 Vant 唯一的按压反馈。

#### 深色只按官方 .van-theme-dark 的范围切换

官方 `.van-theme-dark` 只覆盖 8 个变量：文字三档、边框、激活态、背景三档。红蓝绿橙与 `--van-gray-1..8` 不换档。

**✅ 正确：**

```css
/* 只覆盖官方声明的那 8 项，其余保持浅色值 */
.van-theme-dark{
  --van-text-color: #F5F5F5;
  --van-text-color-2: #707070;
  --van-text-color-3: #4D4D4D;
  --van-border-color: #3A3A3C;
  --van-active-color: #3A3A3C;
  --van-background: #000000;
  --van-background-2: #1C1C1E;
  --van-background-3: #37363B;
}
/* 品牌色与灰阶沿用 :root 值，不动 */
```

**❌ 错误：**

```css
/* 自行反色：把浅色灰阶与状态色搬进深色块，官方没有这组值 */
.van-theme-dark{
  --van-gray-1: #323233;
  --van-gray-8: #F7F8FA;
  --van-red: #FF6034;          /* 促销渐变起点当品牌红 */
  --van-blue: #FF976A;         /* 警示橙当主色 */
  --van-background: #1C1C1E;
  --van-background-2: #37363B;
  --van-border-color: #646566;
}
```

**为什么：** Vant 的深色模式定位是「夜间不刺眼」，不是一套完整的品牌重塑：官方刻意让红 `#EE0A24`、蓝 `#1989FA`、绿 `#07C160`、橙 `#FF976A` 与八级灰阶保持原值，只把文字、边框、激活态与三级背景换掉。自行反色会得到官方没有的色值，且灰阶翻转后 `--van-text-color-3`（`#4D4D4D`）等官方特意调暗的档位会被覆盖，深色下可读性无法保证。

#### --van-primary-color 是蓝色，不要当红色用

官方源码 `--van-primary-color: var(--van-blue)`；红色是 `--van-danger-color`。

**✅ 正确：**

```css
/* 主色走蓝，红色只给促销 / 价格 / 危险 / 必填星号 */
:root{
  --van-primary-color: #1989FA;   /* = --van-blue */
  --van-danger-color: #EE0A24;    /* = --van-red */
}
.van-nav-bar__text{ color: var(--van-primary-color); }
.van-dialog__confirm{ color: var(--van-primary-color); }
.van-button--danger{ background: var(--van-danger-color); }
.van-field__label--required::before{ color: var(--van-red); }
```

**❌ 错误：**

```css
/* 把红色当主色：导航、链接、对话框确认按钮全变危险色 */
:root{ --van-primary-color: #EE0A24; }
.van-nav-bar__text{ color: var(--van-primary-color); }
.van-dialog__confirm{ color: var(--van-primary-color); }
.van-button--primary{ background: var(--van-primary-color); }
.van-field__label--required::before{ color: var(--van-primary-color); }
```

**为什么：** Vant 的红蓝分工是刻意的：`--van-primary-color` 承担「可操作」（导航栏左右文字、链接、主按钮、对话框确认按钮），`--van-red` 承担「促销与危险」（价格、限时标签、删除按钮、必填星号）。把 primary 改成红色后，「取消 / 确认」这类中性操作会与「删除 / 立即购买」在颜色上无法区分，用户失去判断依据。

#### 组件库 token 与 App 品牌 token 分层，不要混用

`--van-*` 是组件库的内部契约（被 Button / Cell / NavBar / Dialog / Tag 共用），App 自己的品牌 token 应单独命名并单向映射。

**✅ 正确：**

```css
/* App 品牌 token 单独一层，单向映射到 Vant token */
:root{
  --app-brand: #EE0A24;
  --app-action: #1989FA;
  --app-surface: #FFFFFF;
  --app-page: #F7F8FA;
  /* 单向映射：组件吃组件库 token */
  --van-danger-color: var(--app-brand);
  --van-primary-color: var(--app-action);
  --van-background-2: var(--app-surface);
  --van-background: var(--app-page);
}
```

**❌ 错误：**

```css
/* 直接改写组件库 token，并塞进组件样式 */
:root{
  --van-red: #FF6034;        /* 促销渐变起点取代品牌红 */
  --van-blue: #FF976A;       /* 警示橙取代主色蓝 */
  --van-radius-md: 16px;     /* 弹层圆角当按钮圆角 */
  --van-font-size-md: 16px;  /* 破坏 14/20 的字号行高绑定 */
}
.van-button{ border-radius: 16px; font-size: 16px; }
.van-cell{ font-size: 16px; }
```

**为什么：** `--van-red` 在官方内部同时是 `--van-danger-color`、`--van-tag-danger-color`、`--van-field-required-mark-color`、`--van-cell-required-color`；`--van-blue` 同时是 primary、链接色、导航文字色。直接改写等于让促销、危险、必填星号、导航同时变色。而 `--van-font-size-md`（14px）与行高档是一一绑定的（md 14/20、sm 12/18、xs 10/14、lg 16/22），单独改字号会让 Cell 的 24px 行高与 10px 纵向 padding 关系失配。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| Small Screen | ≤ 321px | 对话框宽度由 320px 退化为 90% | 官方唯一声明的媒体查询：`@media (max-width: 321px) { width: var(--van-dialog-small-screen-width) }`（= 90%） |
| 标准手机 | > 321px | 对话框固定 320px；列表满宽；页面左右安全边距 16px | Vant 的主要形态；`packages/vant/src/style/css-variables.less` 中无其它断点变量 |
| 平板 / 桌面 Web | 需人工复核 | 需人工复核 | 官方未声明。Vant 是移动优先库，桌面适配由业务侧用外层 max-width 限宽（常见 375px–480px）实现；来源 `https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less` 无相关变量 |

### 触控目标

- 默认按钮高 44px，large 通栏按钮 50px，均满足 44px 触控下限。
- Cell 最小高 44px（24px 行高 + 上下各 10px padding）。
- 对话框按钮高 48px；round-button 变体降为 36px（低于 44px，需注意）。
- Field 清除/右侧图标 18px，但用 `padding: 0 8px` + `margin-right: -8px` 把点击热区外扩到 34px。
- 标签栏高 50px，导航栏高 46px，两者都可叠加 `env(safe-area-inset-top/bottom)`。

### 折叠策略

- Vant 无响应式栅格。唯一的断点行为是对话框在 ≤321px 时宽度变为 90%。
- Cell 与商品卡永远单列满宽，不折叠不换列。
- 导航栏标题最大宽 60%，超出走省略；左右区绝对定位不参与流式布局。
- 弹层在窄屏下靠 `max-width: calc(100vw - 32px)` 与圆角 16px 自适应。

### 移动端字号

Vant 不随断点缩放字号。14px 正文在所有断点保持不变——这是它「像原生 App」的关键。唯一随屏宽变化的是对话框宽度（320px → 90%）。

## 9. Agent Prompt Guide

### 速查色值表

```css
--van-red: #EE0A24;   /* 品牌红 / 危险 / 促销 / 必填星号 */
--van-blue: #1989FA;   /* 默认主色 / 主按钮 / 导航图标 */
--van-green: #07C160;   /* 成功态 */
--van-orange: #FF976A;   /* 警示态 */
--van-text-color: #323233;   /* 主文字（gray-8） */
--van-text-color-2: #969799;   /* 辅助文字（gray-6） */
--van-text-color-3: #C8C9CC;   /* 禁用文字 / 占位符（gray-5） */
--van-background: #F7F8FA;   /* 页面背景 / 商品卡背景（gray-1） */
--van-background-2: #FFFFFF;   /* Cell / 按钮 / 弹层 / 对话框表面 */
--van-border-color: #EBEDF0;   /* hairline 分割线（gray-3） */
--van-button-default-border-color: #DCDEE0;   /* 默认按钮描边（gray-4） */
--van-active-color: #F2F3F5;   /* Cell 点击态背景（gray-2） */
--van-gradient-red: linear-gradient(to right, #FF6034, #EE0A24);   /* 促销渐变 */
--van-disabled-opacity: 0.5;   /* 禁用态整体透明度 */
--van-radius-md: 4px;   /* 按钮圆角 */
--van-radius-lg: 8px;   /* 商品图圆角 */
```

### 速查字阶

- 字体：`-apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Segoe UI, Arial, Roboto, "PingFang SC", "miui", "Hiragino Sans GB", "Microsoft Yahei", sans-serif`
- 正文 / Cell / normal 按钮 / 输入框 / 对话框正文：14px / 行高 20px
- default 按钮 / 导航栏标题 / 价格整数位：16px / 行高 22px
- 辅助 / Cell label / small 按钮 / 标签：12px / 行高 18px
- mini 按钮 / 划线原价：10px / 行高 14px
- Cell 行高单独是 24px（比全局 md 档高 4px）
- 粗体只有一个档：`--van-font-bold: 600`（导航标题、商品卡标题与价格、对话框标题）
- 价格字体：`avenir-heavy, "PingFang SC", helvetica neue, arial, sans-serif`

### 组件一行式

```css
/* 主按钮 */
height:44px; padding:0 15px; font-size:16px; line-height:1.2; color:#fff; background:#1989FA; border:1px solid #1989FA; border-radius:4px;
/* 危险/促销按钮 */
height:44px; padding:0 15px; font-size:16px; color:#fff; background:#EE0A24; border:1px solid #EE0A24; border-radius:4px;
/* 默认按钮 */
height:44px; font-size:16px; color:#323233; background:#fff; border:1px solid #DCDEE0; border-radius:4px;
/* 大按钮（通栏） */
width:100%; height:50px; font-size:16px; color:#fff; background:#EE0A24; border-radius:4px;
/* 禁用按钮 */
opacity:.5; cursor:not-allowed;
/* 列表单元格 */
display:flex; width:100%; padding:10px 16px; font-size:14px; line-height:24px; color:#323233; background:#fff; border-bottom:1px solid #EBEDF0;
/* hairline 分割线 */
border-bottom:1px solid #EBEDF0; transform:scaleY(.5);
/* 商品卡 */
display:flex; padding:8px 16px; font-size:12px; color:#323233; background:#F7F8FA;
/* 商品缩略图 */
width:88px; height:88px; margin-right:8px; border-radius:8px;
/* 价格整数位 */
font-size:16px; font-weight:600; font-family:avenir-heavy,'PingFang SC',helvetica neue,arial,sans-serif;
/* 标签 */
display:inline-flex; align-items:center; padding:0 4px; font-size:12px; line-height:16px; color:#fff; background:#EE0A24; border-radius:2px;
/* 对话框 */
width:320px; font-size:16px; color:#323233; background:#fff; border-radius:16px;
/* 导航栏 */
display:flex; align-items:center; height:46px; background:#fff;
/* 标签栏 */
display:flex; width:100%; height:50px; background:#fff;
```

### 可直接复制的 Prompt

1. 做一个 Vant 风格的商品列表页：页面背景 `#F7F8FA`，顶部导航栏高 46px、背景 `#FFFFFF`、标题 16px/600 `#323233` 居中、左侧返回箭头 16px 颜色 `#1989FA`；下方每个商品卡 padding `8px 16px`、背景同为 `#F7F8FA`、卡间距 8px；左侧 88px 缩略图圆角 8px、右间距 8px；右侧标题 12px/600 行高 16px 最多两行、描述 `#969799` 行高 20px 单行、底部价格整数位 16px/600 字体 avenir-heavy、小数位 12px、划线原价 10px `#969799`。
2. 做一个 Vant 风格的订单确认页：背景 `#F7F8FA`，每个 Cell 高至少 44px（上下 padding 10px、行高 24px）、左右 padding 16px、背景 `#FFFFFF`、标题 14px `#323233`、右侧值 `#969799` 右对齐、底部 0.5px hairline `#EBEDF0` 左右各缩进 16px；点击态背景 `#F2F3F5`；必填项左侧 8px 处加红色 `#EE0A24` 星号；底部固定一个通栏大按钮高 50px、背景 `#EE0A24`、文字 `#FFFFFF` 16px、圆角 4px。
3. 做一个 Vant 风格的促销标签与按钮组：标签 12px/行高 16px、padding `0 4px`、圆角 2px，danger 背景 `#EE0A24`、primary 背景 `#1989FA`、default 背景 `#969799`、success 背景 `#07C160`、warning 背景 `#FF976A`，文字统一 `#FFFFFF`；plain 变体背景 `#FFFFFF`、文字取对应色、1px currentColor 描边；旁边配一个 small 按钮高 32px、padding `0 8px`、12px、圆角 4px、背景 `#EE0A24`；整组用 4px 间距。
4. 做一个 Vant 风格的确认对话框：宽 320px、圆角 16px、背景 `#FFFFFF`、top 45%；标题 16px/600 行高 24px 居中、上 padding 26px；正文 14px 行高 20px、颜色 `#646566`、上 padding 8px、左右 padding 24px、最大高 60vh 居中；底部两个通栏按钮各高 48px、flex 1、无圆角无边框，「取消」文字 `#323233`、「确认」文字 `#1989FA`；背景蒙层用 `rgba(0,0,0,0.5)`，不给对话框加阴影；窄屏 ≤321px 时宽度改为 90%。
5. 把上面的任何页面切到 Vant 深色模式（加 `.van-theme-dark` 类）：页面背景 `#000`、Cell 与导航栏等一级容器 `#1C1C1E`、三级容器 `#37363B`、主文字 `#F5F5F5`、辅助文字 `#707070`、禁用文字 `#4D4D4D`、hairline 与边框 `#3A3A3C`、Cell 点击态 `#3A3A3C`、plain 按钮背景 transparent。品牌色（红 `#EE0A24`、蓝 `#1989FA`、绿 `#07C160`、橙 `#FF976A`）与灰阶变量不换档，结构、间距、字号与浅色版完全一致。

### 需人工复核项

- 字重：官方 `css-variables.less` 只声明了一个字重变量 `--van-font-bold: 600`，没有为各字号声明对应字重。typography.scale 中除「导航栏标题 600」「商品卡标题 600」「商品卡价格 600」「对话框标题 600」（均来自组件 `index.less` 的 `font-weight: var(--van-font-bold)`）外，其余 weight 写「需人工复核」，实际走浏览器默认 400。
- 阴影：Vant 全库无 `box-shadow` 声明。depth.levels 与 preview 的 elev1 / elev2 均写 `none`。这是对源码的全量检索结论（`css-variables.less`、`base.less`、`button`、`cell`、`card`、`tag`、`dialog`、`popup`、`nav-bar`、`tabbar`、`field` 的 `index.less` 均无 box-shadow），但未逐一遍历全部 80+ 组件，需人工复核。
- 断点：官方仅在 `packages/vant/src/dialog/index.less` 声明一条 `@media (max-width: 321px)`。responsive.breakpoints 的「平板 / 桌面 Web」写「需人工复核」；来源 `https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less` 无任何断点变量。
- 圆角档位：`--van-radius-sm/md/lg/max` 在 `css-variables.less` 中声明为 2 / 4 / 8 / 999px；`--van-tag-radius: 2px`、`--van-dialog-radius: 16px`、`--van-popup-round-radius: 16px` 来自各组件 `index.less`。16px 圆角未出现在全局 radius 变量中，属组件级单独声明，需人工复核是否应视为第五档。
- preview.light 的 fill_hover / fill_active / primary_tint / input_bg：Vant 无 hover 态，fill_hover 与 fill_active 均填 `#F2F3F5`（= `--van-active-color`）；primary_tint 填 `#E8F3FF` 为按主色 `#1989FA` 推导的浅底（官方无此 token）；input_bg 填 `#FFFFFF`（Vant 输入控件本身 transparent，容器为 `--van-background-2`）。以上均为推导映射，需人工复核。
- preview.dark 的 primary_tint（`rgba(25,137,250,0.2)`）与 primary_hover / primary_active：官方 `.van-theme-dark` 只覆盖文字、边框、激活态与三级背景，未声明品牌色的 hover / active 档。预览中 primary_hover `#1989FA`、primary_active `#1989FA`（沿用主色，因 Vant 无 hover 且按压走遮罩）、primary_tint 为推导值，需人工复核。
- preview.dark 的 fill_hover / fill_active：填 `rgba(255,255,255,0.08)` / `rgba(255,255,255,0.12)`，官方深色只声明 `--van-active-color: #3A3A3C`，未声明 fill 系列；属推导值，需人工复核。
- preview.dark 的 elev1 / elev2：均为 `none`（与浅色一致，符合官方零阴影）；若需在预览里表现浮层，官方未提供阴影 token，需人工复核。
- preview.light 的 on_primary：`#FFFFFF`（= `--van-white`），有来源。preview.dark 的 on_primary 同样 `#FFFFFF`，官方深色未重声明 `--van-white`，沿用浅色值。
- spacing 中的 `32px`（`--van-padding-xl`）与 `24px`（`--van-padding-lg`）：两个变量在 `css-variables.less` 中声明，但已抓取的组件 less 里只出现 `--van-padding-lg`（对话框），未检索到 `--van-padding-xl` 的实际引用点；其「用途」描述为推断，需人工复核。
- deep dark 值 `--van-text-color-2: #707070` / `--van-text-color-3: #4D4D4D`：官方深色下辅助文字比浅色的 `#969799` / `#C8C9CC` 更暗，这是官方原值（非常规反色），已在 dark.pairs 中如实记录；实际可读性需人工复核。

### 来源

- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/css-variables.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/base.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/animation.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/style/mixins/hairline.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/button/index.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/cell/index.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/card/index.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/tag/index.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/dialog/index.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/popup/index.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/nav-bar/index.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/tabbar/index.less
- https://raw.githubusercontent.com/youzan/vant/main/packages/vant/src/field/index.less
- https://api.github.com/repos/youzan/vant/git/trees/main?recursive=1
