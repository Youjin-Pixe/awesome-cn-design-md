# 腾讯 TDesign 移动端 DESIGN.md

> 圆润、年轻、移动优先：10px 起步字阶 + 6px 默认圆角 + 8px 间距基准

> 目录：`designs/tdesign-mobile/` · 分类：工具与效率

## 1. Visual Theme & Atmosphere

TDesign 移动端是腾讯把同一套设计语言落到手机屏上的实现：品牌色仍是腾讯蓝 `#0052D9`（`--td-brand-color-7`），但色阶的用法与桌面版不同——移动端把「可操作色」直接绑定在 `--td-brand-color`（第 7 档），而桌面版还额外提供 `--td-brand-color-hover`（第 6 档 `#366EF4`）作为鼠标悬停档。移动端没有 hover 概念，取而代之的是 `--td-brand-color-active`（第 8 档 `#003CAB`）、`--td-brand-color-focus`（第 1 档 `#F2F3FF`）与 `--td-brand-color-light-active`（第 2 档 `#D9E1FF`）三个触屏状态档。

与本仓库已收录的 `qq`（用的是 `style/web/theme/` 下的桌面 token）相比，移动端目录 `style/mobile/` 的差异是结构性的，不是同一份文件的复制：① 圆角档位不同——移动端 `--td-radius-small` 是 3px、**没有** `--td-radius-medium`，桌面端是 2px / 3px / 6px 三档；② 间距体系完全不同——移动端只有 `--td-spacer` 8px 到 `--td-spacer-6` 80px 共 7 档，桌面端是 `--td-size-1` 2px 到 `--td-size-16` 72px 共 16 档的 2px 起步密集刻度；③ 字号体系移动端多出 `body-extraSmall` 与 `mark-extraSmall` 两级 10px/16px，用于标签栏与角标；④ 移动端独有 `--td-shadow-4`（`0 2px 8px 0 rgba(0,0,0,6%)`），桌面端没有这一档。

移动端的层级机制是「灰底 + 白容器 + 发丝线」，辅以四档投影。页面底色 `--td-bg-color-page` 是 `--td-gray-color-1` `#F3F3F3`，容器 `--td-bg-color-container` 是纯白，次级容器 `#F3F3F3`，组件底 `--td-bg-color-component` `#E8E8E8`，分割线 `--td-border-level-1-color` `#E8E8E8`，边框 `--td-border-level-2-color` `#DDDDDD`。文字不使用灰阶 hex，而是黑墨四档 alpha：`rgba(0,0,0,90%)` / `60%` / `40%` / `26%`，与桌面端一致，但移动端把「反色文字」`--td-text-color-anti` 绑定到 `--td-font-white-1`（带 alpha），桌面端则写死 `#fff`。

形态语言是「圆润 + 大触控区」。按钮四档高度 28 / 32 / 40 / 48px，默认圆角 6px（`--td-radius-default`），图标圆角 4px；对话框宽 311px、圆角 12px（`--td-radius-extraLarge`）；导航栏 48px、胶囊按钮 88×32px 圆角 16px；标签栏项 48px 高；开关 45×28px 全胶囊。字阶用绝对像素行高（14px 配 22px、16px 配 24px），字重只有 400 与 600 两档，标题与 mark 级一律 600。动效走 `--td-anim-duration-base` 0.2s 与 `cubic-bezier(0.38, 0, 0.24, 1)` 的缓动。

**关键词：** 移动优先 / 圆润 / 年轻 / 腾讯蓝 #0052D9 / 10px 起步字阶 / 6px 默认圆角 / 8px 间距基准 / 触屏状态档

**情绪：** 轻快 / 亲和 / 清晰 / 可触控

**信息密度：** 中等。单屏可容纳 6–8 个 56px 左右的单元格（cell 上下 padding 各 16px），列表项之间靠 1px 分割线区分，页边距 16px。

**设计哲学：**

- 触屏优先：状态档位按「按下 / 聚焦 / 禁用 / 浅选中」设计，不为鼠标 hover 留档。
- 圆润但不糖果：默认圆角 6px，只有标签、开关、胶囊按钮才用 999px。
- 间距以 8px 为基准单位（`--td-spacer`），再向上取 12 / 16 / 24 / 32 / 48 / 80。
- 文字层级靠 alpha 而非灰阶：90% / 60% / 40% / 26% 四档覆盖主次、占位、禁用。
- 控件尺寸成体系：按钮 28/32/40/48，开关 39×24 / 45×28 / 52×32，导航栏 48。
- 深色不是反色：背景落到 `--td-gray-color-14` `#181818`、容器 `#242424`，品牌色升到第 8 档 `#4582E6`。

**Key Characteristics:**

- 品牌色 `#0052D9`（`--td-brand-color-7`），按下态 `#003CAB`（`--td-brand-color-8`），聚焦底 `#F2F3FF`（`--td-brand-color-1`），禁用 `#B5C7FF`（`--td-brand-color-3`）。
- 功能色：错误 `#D54941`（error-6）、告警 `#E37318`（warning-5）、成功 `#2BA471`（success-5），各自带 10 档色阶。
- 文字四档 alpha：`rgba(0,0,0,90%)` / `60%` / `40%` / `26%`。
- 背景：页面 `#F3F3F3`、容器 `#FFFFFF`、组件 `#E8E8E8`、组件按下 `#A6A6A6`。
- 分割线 `#E8E8E8`（`--td-border-level-1-color`），边框 `#DDDDDD`（`--td-border-level-2-color`）。
- 圆角五档：3 / 6 / 9 / 12px + 999px（另有 50% 圆形）。
- 间距七档：8 / 12 / 16 / 24 / 32 / 48 / 80px。
- 字阶 20 级，10px 起步；标题与 mark 级字重 600，正文与 link 级 400。
- 投影四档：`--td-shadow-1` 到 `--td-shadow-4`，另有四向内投影用于弹窗描边。
- 导航栏 48px、对话框 311px 宽、搜索框 40px 高、Toast 最大宽 185px。

## 2. Color Palette & Roles

全部色值取自腾讯 TDesign 官方仓库 `Tencent/tdesign-common` 的 **移动端** 目录 `style/mobile/theme/_light.less` 与 `_dark.less`（另核对 `style/mobile/_variables.less` 的 Less 变量默认值），与本仓库已收录的 `qq` 所用的 `style/web/theme/` 桌面 token 是两套独立文件。

### 品牌色阶（brand-color-1 ~ 10）

移动端把第 7 档直接作为 `--td-brand-color`，第 8 档作为按下态，第 1/2 档作为浅选中与聚焦底。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand-color-1 / focus · light | `#F2F3FF` | `--td-brand-color-focus` 与 `--td-brand-color-light`，浅选中底色 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-2 / light-active | `#D9E1FF` | `--td-brand-color-light-active`，浅色选中态按下 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-3 / disabled | `#B5C7FF` | `--td-brand-color-disabled`，主按钮禁用底 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-4 | `#8EABFF` | 色阶中间档，图表与渐变用 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-5 | `#618DFF` | 色阶中间档 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-6 | `#366EF4` | 色阶中间档（桌面端把它当 hover，移动端不定义 hover 档） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-7 / brand | `#0052D9` | `--td-brand-color`，主色：主按钮、当前 tab、链接、光标色 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-8 / active | `#003CAB` | `--td-brand-color-active`，主按钮按下态 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-9 | `#002A7C` | 深色阶，用于深色主题的辅助档 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| brand-color-10 | `#001A57` | 色阶最深档 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |

### 功能色（error / warning / success）

三组各 10 档；`--td-error-color` / `--td-warning-color` / `--td-success-color` 分别绑定第 6 / 5 / 5 档。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| error-color-1 / light | `#FFF0ED` | `--td-error-color-light`，错误浅底（Tag light、按钮 light） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| error-color-3 / disabled | `#FFB9B0` | `--td-error-color-disabled`，危险按钮禁用底 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| error-color-5 | `#F6685D` | 错误色浅档 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| error-color-6 / error | `#D54941` | `--td-error-color`，错误主色：危险按钮、必填星号、校验失败 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| error-color-7 / active | `#AD352F` | `--td-error-color-active`，危险按钮按下态 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| warning-color-1 / light | `#FFF1E9` | `--td-warning-color-light`，警告浅底 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| warning-color-5 / warning | `#E37318` | `--td-warning-color`，警告主色 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| warning-color-6 / active | `#BE5A00` | `--td-warning-color-active`，警告按下态 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| success-color-1 / light | `#E3F9E9` | `--td-success-color-light`，成功浅底 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| success-color-5 / success | `#2BA471` | `--td-success-color`，成功主色 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| success-color-6 / active | `#008858` | `--td-success-color-active`，成功按下态 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |

### 灰阶与背景表面（gray-color-1 ~ 14）

移动端的背景语义全部落在灰阶上：page=gray-1、container=白、secondarycontainer=gray-1、component=gray-3。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| gray-color-1 | `#F3F3F3` | `--td-bg-color-page` 与 `--td-bg-color-secondarycontainer`，页面底与次级容器 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| gray-color-2 | `#EEEEEE` | `--td-bg-color-component-disabled`，组件禁用底 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| gray-color-3 | `#E8E8E8` | `--td-bg-color-component` / `--td-component-stroke` / `--td-border-level-1-color`，组件底与分割线 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| gray-color-4 | `#DDDDDD` | `--td-bg-color-secondarycomponent` / `--td-component-border` / `--td-border-level-2-color`，边框 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| gray-color-6 | `#A6A6A6` | `--td-bg-color-component-active`，组件按下态（浅色） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| gray-color-11 | `#393939` | 深色主题的 `--td-bg-color-component` 与 `--td-border-level-1-color` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| gray-color-12 | `#2C2C2C` | 深色主题的次级容器与容器按下态 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| gray-color-13 | `#242424` | 深色主题的 `--td-bg-color-container` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| gray-color-14 | `#181818` | 深色主题的 `--td-bg-color-page` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| container 白 | `#FFFFFF` | `--td-bg-color-container`（浅色为 `--td-font-white-1`）与 `--td-bg-color-specialcomponent` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |

### 文字与遮罩（alpha 分级）

移动端文字不用灰阶 hex，而是黑墨四档 + 白墨四档 alpha，深浅两套主题共用同一组变量名。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| font-gray-1 / text-primary | `rgba(0,0,0,90%)` | 主要文字、单元格标题、导航栏标题 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| font-gray-2 / text-secondary | `rgba(0,0,0,60%)` | 次要文字、cell 描述、对话框正文 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| font-gray-3 / placeholder | `rgba(0,0,0,40%)` | 占位符、cell 备注、右箭头图标 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| font-gray-4 / disabled | `rgba(0,0,0,26%)` | 禁用文字 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| font-white-1 / anti | `rgba(255,255,255,100%)` | 反色文字（主按钮文字、Toast 文字） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| font-white-2 | `rgba(255,255,255,55%)` | ghost 按钮 hover 文字、深色次要文字 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| mask-active | `rgba(0,0,0,60%)` | 弹层蒙层、Toast 背景（深色主题为 40%） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| mask-disabled | `rgba(255,255,255,60%)` | 禁用遮罩（深色主题为 `rgba(0,0,0,60%)`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| text-watermark | `rgba(0,0,0,10%)` | 水印文字（深色为 `rgba(255,255,255,10%)`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |

### 深色模式（Dark Mode）

移动端深色主题是官方独立声明的一整套变量（`style/mobile/theme/_dark.less`），不是反色：灰阶色板本身不变，但语义重新映射——page 落到 gray-14、container 落到 gray-13、component 落到 gray-11；品牌可操作色从第 7 档换到第 8 档 `#4582E6`，按下态换到第 9 档 `#699EF5`；文字墨色从黑切到白，alpha 从 90/60/40/26 变成 90/55/35/22。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 品牌可操作色 | `#0052D9` | `#4582E6` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 品牌按下态 | `#003CAB` | `#699EF5` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 品牌浅选中底 | `#F2F3FF` | `#1B2F51` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 品牌禁用 | `#B5C7FF` | `#143975` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 页面底色 | `#F3F3F3` | `#181818` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 容器底色 | `#FFFFFF` | `#242424` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 组件底色 | `#E8E8E8` | `#393939` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 分割线 | `#E8E8E8` | `#393939` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 边框 | `#DDDDDD` | `#5E5E5E` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 主要文字 | `rgba(0,0,0,90%)` | `rgba(255,255,255,90%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 次要文字 | `rgba(0,0,0,60%)` | `rgba(255,255,255,55%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 占位符 | `rgba(0,0,0,40%)` | `rgba(255,255,255,35%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 错误色 | `#D54941` | `#C64751` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 警告色 | `#E37318` | `#CF6E2D` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 成功色 | `#2BA471` | `#059465` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |
| 弹层蒙层 | `rgba(0,0,0,60%)` | `rgba(0,0,0,40%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less) |

## 3. Typography Rules

### 字体族

```css
font-family: PingFang SC, Microsoft YaHei, Arial Regular, system-ui, sans-serif;
```

移动端官方只声明两套字体族：`--td-font-family: PingFang SC, Microsoft YaHei, Arial Regular`（常规）与 `--td-font-family-medium: PingFang SC, Microsoft YaHei, Arial Medium`（中号字重）。它不引入任何品牌字体文件，中文走苹方/微软雅黑，西文走 Arial。生成界面时不要写 `font-family: Inter`。移动端把字号与行高拆成两组独立 token（`--td-font-size-*` 与 `--td-line-height-*`），再用 `--td-font-*` 组合成 `字重 字号 / 行高 字体族` 的 shorthand，这是它与桌面端写法一致但档位不同的关键。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| display-large | 64px | 600 | 72px | 超大展示数字（`--td-font-display-large`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| display-medium | 48px | 600 | 56px | 展示标题（`--td-font-display-medium`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| headline-large | 36px | 600 | 44px | 大标题（`--td-font-headline-large`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| headline-medium | 28px | 600 | 36px | 中标题（`--td-font-headline-medium`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| headline-small | 24px | 600 | 32px | 小标题（`--td-font-headline-small`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| title-extraLarge | 20px | 600 | 28px | 超大标题（`--td-font-title-extraLarge`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| title-large | 18px | 600 | 26px | 导航栏标题、对话框标题（`--td-font-title-large`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| title-medium | 16px | 600 | 24px | 区块标题（`--td-font-title-medium`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| title-small | 14px | 600 | 22px | 小标题（`--td-font-title-small`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| body-large | 16px | 400 | 24px | 单元格标题、输入框文字、搜索框文字、对话框正文（`--td-font-body-large`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| body-medium | 14px | 400 | 22px | cell 描述与备注、Tab 文字（`--td-font-body-medium`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| body-small | 12px | 400 | 20px | 辅助说明、中号 Tag 文字（`--td-font-body-small`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| body-extraSmall | 10px | 400 | 16px | 标签栏文字、小号 Tag 文字（`--td-font-body-extraSmall`，移动端独有） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| mark-large | 16px | 600 | 24px | 按钮文字（`@button-medium-font` / `@button-large-font`，移动端独有档） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| mark-medium | 14px | 600 | 22px | 小号与超小号按钮文字（`@button-small-font` / `@button-extra-small-font`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| mark-extraSmall | 10px | 600 | 16px | 角标与强调小字（`--td-font-mark-extraSmall`，移动端独有） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |
| link-large | 16px | 400 | 24px | 大号链接文字（`--td-font-link-large`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less) |

### 排版原则

- **移动端字阶从 10px 起步**（`--td-font-size-body-extraSmall`），这是它与桌面端最直观的差异：桌面端最小字号是 12px。
- **只有 400 与 600 两个字重。** title / headline / display / mark 级全部 600，body / link 级全部 400，不出现 500 或 700。
- **行高用绝对像素。** 10px 配 16px、12px 配 20px、14px 配 22px、16px 配 24px、18px 配 26px、20px 配 28px、24px 配 32px、28px 配 36px、36px 配 44px、48px 配 56px、64px 配 72px。
- **按钮文字用 mark 级（600 字重）而不是 body 级**，中号/大号按钮 16px/24px，小号/超小号 14px/22px。
- **移动端保留旧版别名**：`--td-font-size` 10px、`--td-font-size-xs` 到 `--td-font-size-xxl`（36px）映射到新 token，组件样式里仍可见到。
- **正文主力是 16px（body-large）**：cell 标题、输入框、搜索框、对话框正文都取这一档，14px 只做描述与备注。

## 4. Component Stylings

### 按钮 Button

四档高度 + 固定 6px 圆角 + 2px 边框宽度。移动端按钮的默认主题是 `default`（灰底），主操作才用 `primary`。

| 状态 | 表现 |
|---|---|
| primary default | 背景 `--td-brand-color` `#0052D9`、边框同色，文字 `--td-font-white-1` `rgba(255,255,255,100%)`，字重 600 |
| primary active（按下） | 背景与边框切到 `--td-brand-color-active` `#003CAB`（`@button-primary-active-bg-color`） |
| primary disabled | 背景与边框切到 `--td-brand-color-disabled` `#B5C7FF`，文字仍是 `--td-font-white-1`；深色主题下文字改为 `--td-font-white-4` |
| default default | 背景 `--td-bg-color-component` `#E8E8E8`，边框同色，文字 `--td-text-color-primary` `rgba(0,0,0,90%)` |
| default active（按下） | 背景与边框切到 `--td-bg-color-component-active` `#A6A6A6` |
| default disabled | 背景 `--td-bg-color-component-disabled` `#EEEEEE`，文字 `--td-text-color-disabled` `rgba(0,0,0,26%)` |
| light | 背景 `--td-brand-color-light` `#F2F3FF`、文字 `--td-brand-color`；按下切到 `--td-brand-color-light-active` `#D9E1FF` |
| danger | 背景 `--td-error-color` `#D54941`；按下切到 `--td-error-color-7` `#AD352F`；禁用底 `--td-error-color-3` `#FFB9B0` |
| ghost | 透明背景 + `#fff` 边框 + `#fff` 文字；hover 文字 `--td-font-white-2` `rgba(255,255,255,55%)`，禁用文字 `--td-font-white-4` |
| hover | 官方移动端 token 未定义 hover 档（`--td-brand-color-hover` 只存在于 `style/web/theme/`），需人工复核 |

```css
.t-button{
  height: 40px;                     /* @button-medium-height */
  padding: 0 16px;                   /* @button-medium-padding-horizontal */
  border: 2px solid transparent;     /* @button-border-width */
  border-radius: 6px;                /* @button-border-radius = --td-radius-default */
  font: 600 16px/24px var(--td-font-family); /* @button-medium-font = mark-large */
}
.t-button--primary{ background: var(--td-brand-color); border-color: var(--td-brand-color); color: var(--td-font-white-1); }
.t-button--primary:active{ background: var(--td-brand-color-active); border-color: var(--td-brand-color-active); }
.t-button--primary.t-button--disabled{ background: var(--td-brand-color-disabled); border-color: var(--td-brand-color-disabled); }
.t-button--default{ background: var(--td-bg-color-component); border-color: var(--td-bg-color-component); color: var(--td-text-color-primary); }
.t-button--default:active{ background: var(--td-bg-color-component-active); border-color: var(--td-bg-color-component-active); }
```

**HTML 结构：**

```html
<div class="t-button__group" role="group" aria-label="订单操作">
  <button type="button" class="t-button t-button--primary t-button--medium" aria-label="立即购买">
    <span class="t-button__content">立即购买</span>
  </button>
  <button type="button" class="t-button t-button--default t-button--medium" aria-label="加入购物车">
    <span class="t-button__content">加入购物车</span>
  </button>
  <button type="button" class="t-button t-button--light t-button--medium" aria-label="稍后再看">
    <span class="t-button__content">稍后再看</span>
  </button>
  <button type="button" class="t-button t-button--danger t-button--medium" aria-label="取消订单">
    <span class="t-button__content">取消订单</span>
  </button>
  <button type="button" class="t-button t-button--primary t-button--medium t-button--disabled"
          disabled aria-disabled="true">
    <span class="t-button__content">余额不足</span>
  </button>
  <button type="button" class="t-button t-button--primary t-button--medium t-button--loading"
          aria-busy="true" aria-live="polite">
    <span class="t-button__icon" aria-hidden="true"></span>
    <span class="t-button__content">正在提交</span>
  </button>
</div>
<button type="button" class="t-button t-button--primary t-button--large t-button--block" aria-label="确认收货">
  <span class="t-button__content">确认收货</span>
</button>
```

**React（官方包）：**

```jsx
import { Button } from 'tdesign-mobile-react';
import 'tdesign-mobile-react/es/style/index.css';

// 主题定制：只覆盖 --td-* 变量，不改组件类名与 DOM 层级
const themeCss = `
:root{
  --td-brand-color: #0052D9;         /* brand-color-7 */
  --td-brand-color-active: #003CAB;  /* brand-color-8，按下态 */
  --td-brand-color-disabled: #B5C7FF;/* brand-color-3 */
  --td-radius-default: 6px;
  --td-spacer: 8px;
}
`;

export default function OrderActions({ submitting, soldOut }) {
  return (
    <>
      <style>{themeCss}</style>
      <Button theme="primary" size="medium" block loading={submitting}>
        立即购买
      </Button>
      <Button theme="default" size="medium" disabled={soldOut}>
        加入购物车
      </Button>
      <Button theme="light" size="medium">
        稍后再看
      </Button>
      <Button theme="danger" size="medium">
        取消订单
      </Button>
      <Button theme="ghost" size="large" block>
        查看物流
      </Button>
    </>
  );
}
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Button } from 'tdesign-mobile-vue';
import 'tdesign-mobile-vue/es/style/index.css';

const loading = ref(false);
const disabled = ref(false);

function onBuy() {
  loading.value = true;
  setTimeout(() => { loading.value = false; }, 800);
}
</script>

<template>
  <!-- 移动端无 hover 档：只有 active / focus / disabled / light-active -->
  <Button theme="primary" size="medium" block :loading="loading" @click="onBuy">
    立即购买
  </Button>
  <Button theme="default" size="medium" :disabled="disabled">
    加入购物车
  </Button>
  <Button theme="light" size="medium">稍后再看</Button>
  <Button theme="danger" size="medium">取消订单</Button>
</template>

<style>
/* 主题定制：覆盖 --td-* 变量即可，数值取自本 spec 的 palette */
:root{
  --td-brand-color: #0052D9;
  --td-brand-color-active: #003CAB;
  --td-brand-color-light: #F2F3FF;
  --td-brand-color-light-active: #D9E1FF;
  --td-bg-color-component: #E8E8E8;
  --td-bg-color-component-active: #A6A6A6;
  --td-radius-default: 6px;
  --td-spacer-2: 16px;
}
</style>
```

- 四档高度：extra-small 28px / small 32px / medium 40px / large 48px。
- 四档横向内边距：8px / 12px / 16px / 20px。
- 四档图标尺寸：18px / 18px / 20px / 24px；图标与文字间距 `--td-spacer` 8px，图标圆角 4px。
- 按钮文字字重是 600（mark 级），不是 400。
- 按钮边框宽度是 2px（`@button-border-width`），与桌面端 1px 不同。

### 单元格 Cell（列表项）

移动端最核心的列表组件。高度由内容撑开（`@cell-height: auto`），靠上下各 16px 的 padding 保证触控区。

| 状态 | 表现 |
|---|---|
| default | 背景 `--td-bg-color-container` `#FFFFFF`，底部 1px `--td-component-stroke` `#E8E8E8` |
| hover / 按下 | 背景切到 `--td-bg-color-secondarycontainer` `#F3F3F3`（`@cell-hover-color`） |
| required | 必填星号用 `--td-error-color-6` `#D54941`，字号 `--td-font-body-medium` 14px |

```css
.t-cell{
  padding: 16px;                     /* @cell-vertical-padding / @cell-horizontal-padding */
  background: var(--td-bg-color-container);
  border-bottom: 1px solid var(--td-component-stroke);
}
.t-cell__title{ font: var(--td-font-body-large); color: var(--td-text-color-primary); }   /* 16px/24px 400 */
.t-cell__description{ font: var(--td-font-body-medium); color: var(--td-text-color-secondary); } /* 14px/22px */
.t-cell__note{ font: var(--td-font-body-medium); color: var(--td-text-color-placeholder); }
.t-cell__left-icon{ width:24px; height:24px; color: var(--td-brand-color); }
.t-cell__right-icon{ width:24px; height:24px; color: var(--td-text-color-placeholder); }
```

**HTML 结构：**

```html
<div class="t-cell-group" role="list" aria-label="收货信息">
  <div class="t-cell-group__title">收货信息</div>
  <div class="t-cell t-cell--bordered" role="listitem">
    <div class="t-cell__left-icon" aria-hidden="true"></div>
    <div class="t-cell__content">
      <div class="t-cell__title">收货人</div>
      <div class="t-cell__description">请填写常用联系人姓名</div>
    </div>
    <div class="t-cell__note">张小明</div>
    <div class="t-cell__right-icon" aria-hidden="true"></div>
  </div>
  <div class="t-cell t-cell--bordered" role="listitem">
    <div class="t-cell__content">
      <div class="t-cell__title">手机号码<span class="t-cell__required" aria-hidden="true">*</span></div>
    </div>
    <div class="t-cell__note">138 0013 8000</div>
    <div class="t-cell__right-icon" aria-hidden="true"></div>
  </div>
  <a class="t-cell t-cell--bordered" href="/address/list" role="listitem">
    <div class="t-cell__content">
      <div class="t-cell__title">收货地址</div>
      <div class="t-cell__description">浙江省杭州市余杭区文一西路 969 号</div>
    </div>
    <div class="t-cell__right-icon" aria-hidden="true"></div>
  </a>
</div>
```

**React（官方包）：**

```jsx
import { Cell, CellGroup } from 'tdesign-mobile-react';
import 'tdesign-mobile-react/es/style/index.css';

export default function AddressBlock({ address, onEdit }) {
  return (
    <CellGroup title="收货信息" bordered={false}>
      <Cell title="收货人" description="请填写常用联系人姓名" note="张小明" arrow />
      <Cell title="手机号码" note="138 0013 8000" arrow />
      <Cell
        title="收货地址"
        description="浙江省杭州市余杭区文一西路 969 号"
        arrow
        onClick={onEdit}
      />
      <Cell title="设为默认地址" description="下单时优先使用该地址">
        {/* cell 高度是 auto，靠上下各 16px padding 撑出触控区 */}
        <span slot="right-icon" aria-hidden="true">已开启</span>
      </Cell>
    </CellGroup>
  );
}
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Cell, CellGroup } from 'tdesign-mobile-vue';
import 'tdesign-mobile-vue/es/style/index.css';

const list = ref([
  { title: '收货人', note: '张小明', desc: '请填写常用联系人姓名' },
  { title: '手机号码', note: '138 0013 8000', desc: '' },
  { title: '收货地址', note: '', desc: '浙江省杭州市余杭区文一西路 969 号' },
]);
function onClick(item) {
  console.log('打开', item.title);
}
</script>

<template>
  <CellGroup title="收货信息" :bordered="false">
    <Cell
      v-for="item in list"
      :key="item.title"
      :title="item.title"
      :description="item.desc || undefined"
      :note="item.note || undefined"
      arrow
      @click="onClick(item)"
    />
  </CellGroup>
</template>

<style>
:root{
  --td-bg-color-container: #FFFFFF;          /* cell 底 */
  --td-bg-color-page: #F3F3F3;              /* 页面底 gray-color-1 */
  --td-component-stroke: #E8E8E8;           /* 1px 分割线 */
  --td-text-color-primary: rgba(0,0,0,90%);
  --td-text-color-secondary: rgba(0,0,0,60%);
  --td-text-color-placeholder: rgba(0,0,0,40%);
  --td-spacer-2: 16px;                      /* cell 上下左右 padding */
}
</style>
```

- 左右图标统一 24px；左侧图标用品牌色，右侧箭头用占位符色。
- cell 图片尺寸 48×48px。
- 分割线左侧缩进等于横向 padding 16px，右侧缩进 0（`@cell-border-left-space` / `@cell-border-right-space`）。
- 分组标题（cell group title）字号 14px、行高 45px、左 padding 16px、背景 `--td-bg-color-secondarycontainer`、文字 `--td-text-color-placeholder`。

### 导航栏 NavBar

顶部导航固定 48px 高，标题用 title-large（18px/26px/600），右侧预留 95px 给小程序胶囊按钮。

| 状态 | 表现 |
|---|---|
| default | 背景 `--td-bg-color-container`，标题文字 `--td-text-color-primary`，返回箭头 24px |
| capsule | 胶囊按钮 88×32px、圆角 16px、边框 `--td-component-stroke` `#E8E8E8` |
| padding-top | `@navbar-padding-top` 默认 0，组件初始化时会读取系统胶囊位置覆盖 |

```css
.t-navbar{
  height: 48px;                      /* @navbar-height */
  background: var(--td-bg-color-container);
  color: var(--td-text-color-primary);
}
.t-navbar__title{ font: var(--td-font-title-large); }   /* 600 18px/26px */
.t-navbar__left-arrow{ width:24px; height:24px; }       /* @navbar-left-arrow-size */
.t-navbar__capsule{ width:88px; height:32px; border-radius:16px; border:1px solid var(--td-component-stroke); }
```

**HTML 结构：**

```html
<header class="t-navbar t-navbar--fixed" role="banner">
  <div class="t-navbar__left">
    <button type="button" class="t-navbar__left-arrow" aria-label="返回上一页">
      <span class="t-navbar__left-arrow-icon" aria-hidden="true"></span>
    </button>
  </div>
  <h1 class="t-navbar__title">订单详情</h1>
  <div class="t-navbar__right" aria-label="更多操作">
    <div class="t-navbar__capsule" role="group" aria-label="小程序胶囊按钮">
      <button type="button" class="t-navbar__capsule-btn" aria-label="关闭页面">
        <span class="t-navbar__capsule-icon" aria-hidden="true"></span>
      </button>
      <span class="t-navbar__capsule-split" aria-hidden="true"></span>
      <button type="button" class="t-navbar__capsule-btn" aria-label="更多选项">
        <span class="t-navbar__capsule-icon" aria-hidden="true"></span>
      </button>
    </div>
  </div>
</header>
```

- 导航栏高度 48px（桌面端 TDesign 没有这一档，是移动端专有 token）。
- 右上角默认预留 95px 宽度（`@navbar-right`），组件会自动读取真实胶囊宽度覆盖。
- 标题字重 600，字号 18px，行高 26px。

### 对话框 Dialog

居中模态框，固定宽 311px、圆角 12px、正文区最大高 456px。

| 状态 | 表现 |
|---|---|
| default | 标题 `--td-font-title-large`（600 18px/26px）+ `--td-text-color-primary`；正文 `--td-font-body-large`（16px/24px）+ `--td-text-color-secondary` |
| close icon | 关闭图标 22px，颜色 `--td-text-color-placeholder` |
| overlay | 蒙层 `--td-mask-active` `rgba(0,0,0,60%)`（深色主题 40%） |

```css
.t-dialog{
  width: 311px;                      /* @dialog-width */
  border-radius: 12px;                /* @dialog-border-radius = --td-radius-extraLarge */
  background: var(--td-bg-color-container);
}
.t-dialog__title{ font: var(--td-font-title-large); font-weight:600; color: var(--td-text-color-primary); }
.t-dialog__content{ font: var(--td-font-body-large); color: var(--td-text-color-secondary); max-height: 456px; }
.t-dialog__close{ width:22px; height:22px; color: var(--td-text-color-placeholder); }
```

**HTML 结构：**

```html
<div class="t-overlay" aria-hidden="true"></div>
<div class="t-dialog" role="dialog" aria-modal="true"
     aria-labelledby="td-dialog-title" aria-describedby="td-dialog-body">
  <button type="button" class="t-dialog__close" aria-label="关闭对话框">
    <span class="t-dialog__close-icon" aria-hidden="true"></span>
  </button>
  <h2 class="t-dialog__title" id="td-dialog-title">确认删除该收货地址？</h2>
  <div class="t-dialog__content" id="td-dialog-body">
    <p class="t-dialog__body">删除后该地址将不再出现在结算页，此操作不可撤销。</p>
  </div>
  <div class="t-dialog__footer" role="group" aria-label="对话框操作">
    <button type="button" class="t-button t-button--default t-button--medium">
      <span class="t-button__content">取消</span>
    </button>
    <button type="button" class="t-button t-button--primary t-button--medium">
      <span class="t-button__content">确认删除</span>
    </button>
  </div>
</div>
```

**React（官方包）：**

```jsx
import { useState } from 'react';
import { Dialog, Button } from 'tdesign-mobile-react';
import 'tdesign-mobile-react/es/style/index.css';

export default function DeleteConfirm({ visible, onClose, onConfirm }) {
  return (
    <Dialog
      visible={visible}
      title="确认删除该收货地址？"
      content="删除后该地址将不再出现在结算页，此操作不可撤销。"
      confirmBtn={{ content: '确认删除', theme: 'primary' }}
      cancelBtn={{ content: '取消', theme: 'default' }}
      closeOnOverlayClick={false}
      onClose={onClose}
      onConfirm={onConfirm}
    />
  );
}

// 主题定制：对话框宽 311px、圆角 12px 来自官方 token
const themeCss = `
:root{
  --td-radius-extraLarge: 12px;   /* dialog 圆角 */
  --td-bg-color-container: #FFFFFF;
  --td-text-color-primary: rgba(0,0,0,90%);
  --td-text-color-secondary: rgba(0,0,0,60%);
  --td-mask-active: rgba(0,0,0,60%);
  --td-shadow-3: 0 6px 30px 5px rgba(0,0,0,5%), 0 16px 24px 2px rgba(0,0,0,4%), 0 8px 10px -5px rgba(0,0,0,8%);
}
`;
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Dialog, Button } from 'tdesign-mobile-vue';
import 'tdesign-mobile-vue/es/style/index.css';

const visible = ref(false);
const confirmBtn = { content: '确认删除', theme: 'primary' };
const cancelBtn = { content: '取消', theme: 'default' };

function onConfirm() {
  visible.value = false;
}
function onClose() {
  visible.value = false;
}
</script>

<template>
  <Button theme="danger" size="medium" @click="visible = true">删除地址</Button>

  <Dialog
    v-model:visible="visible"
    title="确认删除该收货地址？"
    content="删除后该地址将不再出现在结算页，此操作不可撤销。"
    :confirm-btn="confirmBtn"
    :cancel-btn="cancelBtn"
    :close-on-overlay-click="false"
    @confirm="onConfirm"
    @close="onClose"
  />
</template>

<style>
/* 官方：宽 311px、正文区最大高 456px、标题 600 18px/26px */
.t-dialog{ width: 311px; border-radius: var(--td-radius-extraLarge); }
.t-dialog__title{ font: var(--td-font-title-large); font-weight: 600; }
.t-dialog__content{ max-height: 456px; }
</style>
```

- 宽度固定 311px，不做百分比。
- 正文区最大高度 456px（`@dialog-body-max-height`），超出滚动。
- 标题字重显式写 600（`@dialog-title-font-weight`）。
- 弹窗类组件带四向内投影描边 `--td-shadow-inset-*`（`inset 0 .5px 0 #dcdcdc`）。

### 搜索框 Search

搜索栏高 40px、内 padding 8px 12px，方形态圆角 6px，圆形态圆角为高度的一半（20px）。

| 状态 | 表现 |
|---|---|
| default | 栏背景 `--td-bg-color-secondarycontainer` `#F3F3F3`，文字 `--td-text-color-primary` 16px/24px，占位符 `--td-text-color-placeholder` |
| focus | 光标色 `--td-brand-color`（`@search-cursor-color`），结果高亮也用品牌色 |
| action | 右侧「取消」文字按钮用 `--td-brand-color` |
| clear | 清除图标 24px，颜色 `--td-text-color-placeholder` |

```css
.t-search{ padding: 8px 12px; background: var(--td-bg-color-secondarycontainer); }
.t-search__input{
  height: 40px;                      /* @search-height */
  font: var(--td-font-body-large);   /* 16px/24px */
  color: var(--td-text-color-primary);
  caret-color: var(--td-brand-color);
}
.t-search--square{ border-radius: 6px; }   /* @search-square-radius */
.t-search--round{ border-radius: 20px; }    /* calc(@search-height / 2) */
.t-search__icon{ width:24px; height:24px; color: var(--td-text-color-placeholder); }
```

**HTML 结构：**

```html
<form class="t-search t-search--square" role="search" aria-label="站内搜索">
  <div class="t-search__input-container">
    <span class="t-search__icon" aria-hidden="true"></span>
    <input class="t-search__input" type="search" inputmode="search"
           placeholder="搜索商品、订单或帮助"
           aria-label="搜索关键词" autocomplete="off">
    <button type="button" class="t-search__clear" aria-label="清除搜索内容">
      <span class="t-search__clear-icon" aria-hidden="true"></span>
    </button>
  </div>
  <button type="button" class="t-search__action">取消</button>
</form>
<div class="t-search-result" role="listbox" aria-label="搜索结果">
  <div class="t-cell t-cell--bordered" role="option" aria-selected="false">
    <div class="t-cell__content">
      <div class="t-cell__title">降噪蓝牙耳机</div>
    </div>
    <div class="t-cell__note">有货</div>
  </div>
</div>
```

**React（官方包）：**

```jsx
import { useState } from 'react';
import { Search } from 'tdesign-mobile-react';
import 'tdesign-mobile-react/es/style/index.css';

export default function ProductSearch() {
  const [value, setValue] = useState('');
  return (
    <Search
      value={value}
      shape="square"
      placeholder="搜索商品、订单或帮助"
      clearable
      onChange={setValue}
      onClear={() => setValue('')}
      onActionClick={() => setValue('')}
    />
  );
}

// 光标色与结果高亮都用品牌色（@search-cursor-color）
const themeCss = `
:root{
  --td-brand-color: #0052D9;
  --td-bg-color-secondarycontainer: #F3F3F3;  /* 搜索栏底 */
  --td-text-color-placeholder: rgba(0,0,0,40%);
  --td-radius-default: 6px;                    /* square 形态 */
  --td-spacer: 8px;                            /* 栏内纵向 padding */
  --td-spacer-1: 12px;                         /* 栏内横向 padding */
}
`;
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Search } from 'tdesign-mobile-vue';
import 'tdesign-mobile-vue/es/style/index.css';

const value = ref('');
function onSearch(v) {
  console.log('搜索', v);
}
function onClear() {
  value.value = '';
}
</script>

<template>
  <Search
    v-model="value"
    shape="square"
    placeholder="搜索商品、订单或帮助"
    clearable
    @search="onSearch"
    @clear="onClear"
  />
</template>

<style>
/* 官方：栏高 40px，round 形态圆角 = 高度的一半 20px */
.t-search{ padding: 8px 12px; background: var(--td-bg-color-secondarycontainer); }
.t-search__input{ height: 40px; caret-color: var(--td-brand-color); }
.t-search--round{ border-radius: 20px; }
</style>
```

- 搜索图标与清除图标都是 24px。
- 光标色与结果高亮色都是品牌色 `#0052D9`。
- 圆形态圆角是 20px（高度 40px 的一半），不是 999px 写死。

### 开关 Switch

三档尺寸的胶囊开关，圆点带 `--td-shadow-1` 投影。

| 状态 | 表现 |
|---|---|
| checked | 轨道 `--td-brand-color` `#0052D9` |
| unchecked | 轨道 `--td-bg-color-secondarycontainer-active` `#DDDDDD` |
| checked disabled | 轨道 `--td-brand-color-disabled` `#B5C7FF` |
| unchecked disabled | 轨道 `--td-bg-color-component-disabled` `#EEEEEE`，圆点 `--td-font-white-1` |
| loading | loading 图标色 `--td-brand-color`（深色主题下为 `--td-font-white-1`） |

```css
.t-switch{ width:45px; height:28px; border-radius:14px; }        /* @switch-width/height/radius */
.t-switch--large{ width:52px; height:32px; border-radius:16px; }
.t-switch--small{ width:39px; height:24px; border-radius:12px; }
.t-switch__dot{ width:22px; height:22px; margin:0 3px; box-shadow: var(--td-shadow-1); }
.t-switch--checked{ background: var(--td-brand-color); }
.t-switch__label{ font-size:14px; }                                   /* 16px large / 12px small */
```

**HTML 结构：**

```html
<div class="t-cell t-cell--bordered" role="listitem">
  <div class="t-cell__content">
    <div class="t-cell__title">消息通知</div>
    <div class="t-cell__description">订单状态变化时推送到手机</div>
  </div>
  <button type="button" class="t-switch t-switch--checked" role="switch"
          aria-checked="true" aria-label="消息通知">
    <span class="t-switch__dot" aria-hidden="true">
      <span class="t-switch__label">开</span>
    </span>
  </button>
</div>
<div class="t-cell t-cell--bordered" role="listitem">
  <div class="t-cell__content">
    <div class="t-cell__title">免密支付</div>
  </div>
  <button type="button" class="t-switch" role="switch"
          aria-checked="false" aria-label="免密支付">
    <span class="t-switch__dot" aria-hidden="true"></span>
  </button>
</div>
<div class="t-cell t-cell--bordered" role="listitem">
  <div class="t-cell__content">
    <div class="t-cell__title">自动续费</div>
  </div>
  <button type="button" class="t-switch t-switch--checked t-switch--disabled"
          role="switch" aria-checked="true" aria-disabled="true" disabled
          aria-label="自动续费（已锁定）">
    <span class="t-switch__dot" aria-hidden="true"></span>
  </button>
</div>
```

- 三档：small 39×24（圆点 18px）、默认 45×28（圆点 22px）、large 52×32（圆点 26px）。
- 圆点水平外边距 3px（plain 态 5px）。
- 圆点投影复用 `--td-shadow-1`。
- 开关内文字 14px（large 16px、small 12px）。

### 标签 Tag 与 Toast

Tag 四档内边距与三档圆角形态；Toast 最大宽 185px、背景直接用蒙层色。

| 状态 | 表现 |
|---|---|
| tag primary | 实心态背景 `--td-brand-color`；浅色态背景 `--td-brand-color-light` `#F2F3FF` |
| tag disabled | 文字 `--td-text-color-disabled`、背景 `--td-bg-color-component-disabled` `#EEEEEE`、边框 `--td-component-border` |
| tag checked disabled | 背景与边框都落到 `--td-brand-color-disabled` `#B5C7FF` |
| toast | 背景 `--td-mask-active` `rgba(0,0,0,60%)`、文字 `--td-text-color-anti`、圆角 6px |

```css
.t-tag{ padding: 1px 7px; font: var(--td-font-body-small); border-radius: 3px; } /* medium */
.t-tag--small{ padding: 1px 5px; font: var(--td-font-body-extraSmall); }
.t-tag--large{ padding: 2px 7px; font: var(--td-font-body-medium); }
.t-tag--extra-large{ padding: 8px 15px; font: var(--td-font-body-medium); }
.t-tag--round{ border-radius: 999px; }
.t-toast{ max-width: 185px; border-radius: 6px; background: var(--td-mask-active); color: var(--td-text-color-anti); }
```

**HTML 结构：**

```html
<div class="t-tag-group" role="group" aria-label="商品标签">
  <span class="t-tag t-tag--primary t-tag--medium">官方自营</span>
  <span class="t-tag t-tag--light t-tag--medium">限时折扣</span>
  <span class="t-tag t-tag--warning t-tag--medium">仅剩 3 件</span>
  <span class="t-tag t-tag--danger t-tag--medium">已下架</span>
  <span class="t-tag t-tag--round t-tag--small">新人专享</span>
  <span class="t-tag t-tag--disabled t-tag--medium" aria-disabled="true">暂不可用</span>
</div>
<div class="t-toast t-toast--text" role="status" aria-live="polite">
  <span class="t-toast__icon" aria-hidden="true"></span>
  <span class="t-toast__text">已加入购物车</span>
</div>
```

- Tag 方形态圆角是 `--td-radius-small` 3px，圆形态 999px，mark 态也是 999px。
- Tag 图标尺寸：small 12px / medium 14px / large 16px / extra-large 16px。
- Toast 横向图标 24px、纵向图标 32px。
- Toast 背景不是独立色，直接复用弹层蒙层 `rgba(0,0,0,60%)`。

### 宿主环境规范

TDesign 移动端不是「一份 CSS」，而是 `Tencent/tdesign-common` 里 `style/mobile/` 目录下的一整套 Less 变量 → CSS 变量（`--td-*`）体系。宿主定制只有一条正路：**在 `:root` 上覆盖 `--td-*` 变量**；深浅两套主题分别由 `style/mobile/theme/_light.less` 与 `style/mobile/theme/_dark.less` 声明，同名变量在两套文件里取值不同，所以业务代码只引用变量名、不写字面 hex。

#### `--td-*` 变量体系与主题切换（官方可核实）

以下机制与数值全部来自 `Tencent/tdesign-common` 的 `style/mobile/` 目录，可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| 变量命名 | `--td-*` | 品牌 `--td-brand-color*`、背景 `--td-bg-color-*`、文字 `--td-text-color-*`、间距 `--td-spacer*`、圆角 `--td-radius-*`、投影 `--td-shadow-*`、字阶 `--td-font-*` |
| 浅色主题文件 | `style/mobile/theme/_light.less` | 声明全部 `--td-*` 浅色值；`--td-bg-color-page` = `--td-gray-color-1` `#F3F3F3` |
| 深色主题文件 | `style/mobile/theme/_dark.less` | 独立声明一整套深色值，不是反相；page 落到 `#181818`、container 落到 `#242424`、component 落到 `#393939` |
| 品牌色绑定 | `brand-color-7 = #0052D9` | 移动端把「可操作色」直接绑在第 7 档；深色主题换成第 8 档 `#4582E6` |
| 触屏状态档 | `active / focus / disabled / light-active` | 移动端**没有 hover 档**：`--td-brand-color-hover` 只存在于桌面端 `style/web/theme/` |
| 主题切换 | `切换 _light.less / _dark.less 两套变量` | 官方做法是引入对应主题文件或覆盖同名变量；不改动组件类名与 DOM 层级 |

```css
/* 宿主定制：只覆盖 --td-* 变量，组件类名与 DOM 层级保持官方原样 */
:root{
  --td-brand-color: #0052D9;              /* brand-color-7 */
  --td-brand-color-active: #003CAB;      /* brand-color-8，按下态 */
  --td-brand-color-focus: #F2F3FF;       /* brand-color-1，聚焦底 */
  --td-brand-color-light-active: #D9E1FF;/* brand-color-2，浅选中按下 */
  --td-brand-color-disabled: #B5C7FF;    /* brand-color-3 */
  --td-bg-color-page: #F3F3F3;           /* gray-color-1 */
  --td-bg-color-container: #FFFFFF;
  --td-bg-color-component: #E8E8E8;      /* gray-color-3 */
  --td-component-stroke: #E8E8E8;        /* 1px 分割线 */
  --td-component-border: #DDDDDD;        /* gray-color-4 */
  --td-text-color-primary: rgba(0,0,0,90%);
  --td-text-color-secondary: rgba(0,0,0,60%);
  --td-text-color-placeholder: rgba(0,0,0,40%);
  --td-text-color-disabled: rgba(0,0,0,26%);
}

/* 深色：整份 _dark.less 的同名变量重新取值 */
[data-theme='dark']{
  --td-brand-color: #4582E6;
  --td-brand-color-active: #699EF5;
  --td-bg-color-page: #181818;
  --td-bg-color-container: #242424;
  --td-bg-color-component: #393939;
  --td-component-stroke: #393939;
  --td-component-border: #5E5E5E;
  --td-text-color-primary: rgba(255,255,255,90%);
  --td-text-color-secondary: rgba(255,255,255,55%);
  --td-text-color-placeholder: rgba(255,255,255,35%);
}
```

- 定制主题 = 覆盖 `--td-*` 变量，**不要改组件类名、不要改 DOM 层级、不要改源码**。
- `--td-brand-color-hover` 在移动端不存在；需要悬停反馈的写法属于桌面端 TDesign，落到移动端应改用 `--td-brand-color-active`。
- 文字色一律用 alpha 变量（`--td-text-color-*`），不要写灰阶 hex —— 深浅两套主题靠同名变量换档。
- `--td-bg-color-page` 移动端是 gray-1 `#F3F3F3`，桌面端是 gray-2 `#EEEEEE`，不要混用。

#### 移动端 token 与桌面端的结构差异（官方可核实）

移动端目录 `style/mobile/` 与桌面端 `style/web/` 是两套独立文件，档位数量与取值都不同。

| 项 | 值 | 说明 |
|---|---|---|
| 间距档位 | `7 档：8 / 12 / 16 / 24 / 32 / 48 / 80px` | `--td-spacer` 8px 起步到 `--td-spacer-6` 80px；桌面端是 `--td-size-1` 2px 到 `--td-size-16` 72px 共 16 档 |
| 圆角档位 | `3 / 6 / 9 / 12px + 999px` | `--td-radius-small` 移动端是 **3px**（桌面端 2px）；移动端**没有** `--td-radius-medium` 这一档 |
| 移动端独有投影 | `--td-shadow-4: 0 2px 8px 0 rgba(0,0,0,6%)` | 桌面端 token 中不存在这一档 |
| 字号独有档 | `body-extraSmall 10px/16px、mark-extraSmall 10px/16px` | 移动端独有，用于标签栏文字与角标；桌面端最小字号是 12px |
| 页面底色 | `--td-bg-color-page = gray-1 #F3F3F3` | 桌面端 `style/web/theme/` 用的是 gray-2 `#EEEEEE` |
| 状态档 | `active / focus / disabled / light-active` | 触屏四档；hover 相关 token（`--td-brand-color-hover`、`--td-bg-color-container-hover`）只在桌面端文件里 |

```css
/* 移动端只认这 7 档间距，写 2px / 6px / 28px 属于桌面端刻度 */
:root{
  --td-spacer:   8px;
  --td-spacer-1: 12px;
  --td-spacer-2: 16px;   /* cell padding、页面安全边距 */
  --td-spacer-3: 24px;
  --td-spacer-4: 32px;
  --td-spacer-5: 48px;
  --td-spacer-6: 80px;

  --td-radius-small:      3px;   /* Tag 方形态；没有 --td-radius-medium */
  --td-radius-default:    6px;   /* 按钮、输入框 */
  --td-radius-large:      9px;
  --td-radius-extraLarge: 12px;  /* 对话框 */

  --td-shadow-4: 0 2px 8px 0 rgba(0,0,0,6%);  /* 移动端独有 */
}
```

- 引用 `--td-radius-medium` 会拿不到值 —— 移动端 token 里没有这一档。
- 移动端 10px 起步字阶是刻意设计（标签栏文字），不要为了「对齐桌面」把最小字号抬到 12px。
- 深浅主题只换色值，间距 / 圆角 / 字号在两版完全一致。

## 5. Layout Principles

移动端的布局单位是 8px：`--td-spacer` 是 8px，向上依次是 `--td-spacer-1` 12px、`--td-spacer-2` 16px、`--td-spacer-3` 24px、`--td-spacer-4` 32px、`--td-spacer-5` 48px、`--td-spacer-6` 80px。这与桌面端 TDesign 的 2px 起步 16 档（`--td-size-1` 到 `--td-size-16`）完全不同——移动端刻意把刻度收粗，避免在手机上出现 2px、6px、28px 这类难以对齐的档位。

组件内边距以 16px 为主力：cell 上下左右 padding 都是 16px，搜索栏 padding 是 8px 12px，按钮横向 padding 16px（中号）。页面左右安全边距与 cell 横向 padding 对齐，取 16px；分组标题（cell group title）左 padding 也是 16px，保证与单元格文字左对齐。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| td-spacer | `8px` | 基准间距单位；按钮图标与文字间距（`@button-icon-spacer`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_spacer.less) |
| td-spacer-1 | `12px` | 间距-小-x：搜索栏左右内边距、小号按钮横向内边距 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_spacer.less) |
| td-spacer-2 | `16px` | 间距-小：cell 上下左右 padding、中号按钮横向内边距、页面安全边距 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_spacer.less) |
| td-spacer-3 | `24px` | 间距-中：区块之间的纵向间距 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_spacer.less) |
| td-spacer-4 | `32px` | 间距-大：大区块分隔 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_spacer.less) |
| td-spacer-5 | `48px` | 间距-大-x：页面级留白 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_spacer.less) |
| td-spacer-6 | `80px` | 间距-大-xx：空状态、底部安全区外的最大留白 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_spacer.less) |
| cell-vertical-padding | `16px` | 单元格上下内边距（`@cell-vertical-padding`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/cell/_var.less) |
| search-padding | `8px 12px` | 搜索栏内边距（`@search-padding`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/search/_var.less) |
| input-vertical-padding | `16px` | 输入框垂直内边距（`@input-vertical-padding`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/input/_var.less) |

### 栅格与容器

- 单列满宽布局，无多列栅格。列表项左右结构：左侧图标/图片（24px 图标或 48×48 图片）、中间标题+描述（`flex:1`）、右侧备注+箭头（24px）。
- 页面左右安全边距 16px，与 cell 横向 padding 一致；分割线左侧缩进 16px、右侧缩进 0。
- 对话框固定宽 311px 居中；Toast 最大宽 185px。
- 导航栏高 48px，右侧预留 95px 给胶囊按钮（88×32px）。
- Tab 项高 48px（纵向 Tab 高 54px、宽 104px），Tab 标签形态（theme=tag）项高 32px。
- 安全区：`.t-safe-area-top` / `.t-safe-area-bottom` 用 `env(safe-area-inset-*)` 补齐刘海与底部横条。

### 留白哲学

- 列表页克制：cell 上下各 16px，不额外加间距，靠 1px 分割线区分行。
- 分组之间才留白（24px / 32px），留白 = 「这里是另一组内容」。
- cell 分组标题行高 45px、左 padding 16px，视觉上比正文更松一档。
- 空状态与大区块用 48px / 80px 这两档最大间距。
- 不使用装饰性留白——移动端屏幕小，所有空白都承担触控区与分组功能。

## 6. Depth & Elevation

移动端有完整的四档投影体系，比桌面端多一档 `--td-shadow-4`。`--td-shadow-1` 用于基础/下层（表格、开关圆点），`--td-shadow-2` 用于中层（下拉菜单、气泡确认框、选择器），`--td-shadow-3` 用于上层（全局提示、消息通知、圆形标签栏），`--td-shadow-4`（`0 2px 8px 0 rgba(0,0,0,6%)`）是移动端独有的轻量档。

弹窗类组件（气泡确认框、全局提示、消息通知）额外带四向内投影描边：`--td-shadow-inset-top: inset 0 .5px 0 #dcdcdc`（浅色）/ `inset 0 .5px 0 #5e5e5e`（深色）。这半像素的内描边是 TDesign 弹窗的辨识特征，不是普通 border。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat（0） | `none` | cell、导航栏、搜索栏、标签栏默认无阴影 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/cell/_var.less) |
| Hairline（1px） | `1px solid var(--td-component-stroke) #E8E8E8` | cell 底边、导航栏底边、胶囊按钮边框 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| Fill（背景色阶） | `#F3F3F3 页面 → #FFFFFF 容器 → #E8E8E8 组件 → #A6A6A6 组件按下` | 页面 / 容器 / 组件 的层级分离 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| Shadow-1（基础/下层） | `0 1px 10px rgba(0,0,0,5%), 0 4px 5px rgba(0,0,0,8%), 0 2px 4px -1px rgba(0,0,0,12%)` | 表格 hover、开关圆点 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| Shadow-2（中层） | `0 3px 14px 2px rgba(0,0,0,5%), 0 8px 10px 1px rgba(0,0,0,6%), 0 5px 5px -3px rgba(0,0,0,10%)` | 下拉菜单、气泡确认框、选择器 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| Shadow-3（上层） | `0 6px 30px 5px rgba(0,0,0,5%), 0 16px 24px 2px rgba(0,0,0,4%), 0 8px 10px -5px rgba(0,0,0,8%)` | 全局提示、消息通知、圆形标签栏（`@tab-bar-round-shadow`） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| Shadow-4（移动端独有） | `0 2px 8px 0 rgba(0,0,0,6%)` | 轻量浮起，桌面端 token 中不存在 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| Inset（内描边） | `inset 0 .5px 0 #dcdcdc（浅）/ inset 0 .5px 0 #5e5e5e（深）` | 气泡确认框、全局提示、消息通知的内描边 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |
| Scrim（蒙层） | `rgba(0,0,0,60%)（深色主题 40%）` | 弹层蒙层、Toast 背景 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less) |

### 深色模式实现

TDesign 移动端的深色是**官方独立声明的一整套变量**（`style/mobile/theme/_dark.less`），不是把浅色值反相：灰阶色板本身不变，但语义重新映射——page 落到 gray-14 `#181818`、container 落到 gray-13 `#242424`、component 落到 gray-11 `#393939`；品牌可操作色从第 7 档 `#0052D9` 换到第 8 档 `#4582E6`，按下态换到第 9 档 `#699EF5`；文字墨色从黑切到白，alpha 从 90/60/40/26 变成 90/55/35/22。

**切换策略：** 引入官方 `_dark.less` 对应的 `--td-*` 变量值 + `prefers-color-scheme` + 手动覆盖（`:root[data-theme='light'|'dark']`）

```css
/* 1. 浅色默认（style/mobile/theme/_light.less） */
:root{
  --td-brand-color: #0052D9;            --td-brand-color-active: #003CAB;
  --td-brand-color-light: #F2F3FF;     --td-brand-color-disabled: #B5C7FF;
  --td-bg-color-page: #F3F3F3;         --td-bg-color-container: #FFFFFF;
  --td-bg-color-component: #E8E8E8;    --td-component-stroke: #E8E8E8;
  --td-component-border: #DDDDDD;      --td-mask-active: rgba(0,0,0,60%);
  --td-text-color-primary: rgba(0,0,0,90%);     --td-text-color-secondary: rgba(0,0,0,60%);
  --td-text-color-placeholder: rgba(0,0,0,40%);  --td-text-color-disabled: rgba(0,0,0,26%);
}

/* 2. 跟随系统深色（style/mobile/theme/_dark.less） */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --td-brand-color: #4582E6;          --td-brand-color-active: #699EF5;
    --td-brand-color-light: #1B2F51;   --td-brand-color-disabled: #143975;
    --td-bg-color-page: #181818;       --td-bg-color-container: #242424;
    --td-bg-color-component: #393939;  --td-component-stroke: #393939;
    --td-component-border: #5E5E5E;    --td-mask-active: rgba(0,0,0,40%);
    --td-text-color-primary: rgba(255,255,255,90%);   --td-text-color-secondary: rgba(255,255,255,55%);
    --td-text-color-placeholder: rgba(255,255,255,35%);--td-text-color-disabled: rgba(255,255,255,22%);
  }
}

/* 3. 手动覆盖（优先级高于系统） */
:root[data-theme='dark']{
  --td-brand-color: #4582E6;          --td-brand-color-active: #699EF5;
  --td-brand-color-light: #1B2F51;   --td-brand-color-disabled: #143975;
  --td-bg-color-page: #181818;       --td-bg-color-container: #242424;
  --td-bg-color-component: #393939;  --td-component-stroke: #393939;
  --td-component-border: #5E5E5E;    --td-mask-active: rgba(0,0,0,40%);
  --td-text-color-primary: rgba(255,255,255,90%);   --td-text-color-secondary: rgba(255,255,255,55%);
  --td-text-color-placeholder: rgba(255,255,255,35%);--td-text-color-disabled: rgba(255,255,255,22%);
}
:root[data-theme='light']{ color-scheme: light; }

/* 4. 组件只引用变量，切换主题不需要第二份样式表 */
body{ background: var(--td-bg-color-page); color: var(--td-text-color-primary); }
.t-cell{ background: var(--td-bg-color-container); }
.t-button--primary{ background: var(--td-brand-color); color: var(--td-font-white-1); }
.t-dialog{ background: var(--td-bg-color-container); }
```

- 深色不是纯黑：页面 `#181818` / 容器 `#242424` / 次级容器 `#2C2C2C` / 组件 `#393939`，四级都在近黑区间内。
- 品牌色**升档**而不是压暗：从第 7 档 `#0052D9` 换到第 8 档 `#4582E6`，按下态换到第 9 档 `#699EF5`。
- 文字 alpha 整体换档：90/60/40/26 → 90/55/35/22，仍是白墨四档，不用灰阶 hex。
- 功能色同步换档：错误 `#D54941` → `#C64751`、警告 `#E37318` → `#CF6E2D`、成功 `#2BA471` → `#059465`。
- 弹层蒙层从 `rgba(0,0,0,60%)` 降到 `rgba(0,0,0,40%)`；弹窗内描边从 `inset 0 .5px 0 #dcdcdc` 换成 `inset 0 .5px 0 #5e5e5e`。
- 结构、间距（8/12/16/24/32/48/80）、字号（10px 起步）在两版完全一致；深色只改色值。

## 7. Do's and Don'ts

### Do

- ✅ 页面底色用 `#F3F3F3`、容器用 `#FFFFFF`、组件底用 `#E8E8E8`，不要把页面直接铺白。
- ✅ 主色只用 `#0052D9`，按下态用 `#003CAB`，浅选中底用 `#F2F3FF`。
- ✅ 文字用 alpha：主要 `rgba(0,0,0,90%)`、次要 `60%`、占位 `40%`、禁用 `26%`，不要写灰阶 hex。
- ✅ 按钮默认圆角 6px（`--td-radius-default`），对话框 12px，Tag 方形态 3px；只有 Tag/开关/胶囊才用 999px。
- ✅ 间距从 8px 基准取档：8 / 12 / 16 / 24 / 32 / 48 / 80px，不要出现 2px、6px、28px 这类桌面端档位。
- ✅ 字号从 10px 起步（`body-extraSmall` 10px/16px），标签栏文字用这一档；正文主力是 16px/24px。
- ✅ 字重只用 400 与 600：title / headline / display / mark 级 600，body / link 级 400。
- ✅ cell 上下左右 padding 统一 16px，分割线左侧缩进 16px、右侧缩进 0。
- ✅ 导航栏高 48px、对话框宽 311px、搜索框高 40px、Toast 最大宽 185px——这四个尺寸是移动端的硬约束。
- ✅ 深色模式用 `#181818` 页面 / `#242424` 容器 / `#393939` 组件，品牌色换成第 8 档 `#4582E6`。
- ✅ 输入框与搜索框的光标色都设为品牌色 `#0052D9`。

### Don't

- ❌ 不要复制桌面端 TDesign 的 16 档间距（2px 起步），移动端只有 7 档 8px 起步的 spacer。
- ❌ 不要用 `--td-radius-small: 2px`——那是 `style/web/theme/` 的值，移动端是 3px。
- ❌ 不要引用 `--td-radius-medium`——移动端 token 里没有这一档。
- ❌ 不要给移动端组件写 hover 态：`--td-brand-color-hover` 只存在于桌面 token，移动端只有 active / focus / disabled / light-active。
- ❌ 不要用 500 或 700 字重，也不要用 300 以下细体。
- ❌ 不要把分割线写成 `#E5E5E5` 之类自造灰阶，必须用 `--td-component-stroke` `#E8E8E8`。
- ❌ 不要给 cell 加固定高度——`@cell-height` 官方值是 `auto`，高度由 padding + 内容撑开。
- ❌ 不要把对话框宽度写成百分比，移动端固定 311px。
- ❌ 不要在移动端使用 `--td-shadow-4` 之外的桌面端阴影，也不要把 `shadow-1` 用到弹窗上（弹窗用 shadow-3）。
- ❌ 不要忽略安全区：顶部与底部必须叠加 `env(safe-area-inset-top)` / `env(safe-area-inset-bottom)`。
- ❌ 不要把深色主题写成纯黑 `#000000`——移动端深色页面底是 `#181818`。
- ❌ 不要在移动端把按钮高度压到 40px 以下作为主操作（大号按钮是 48px）。

### 正反例对比

下面 4 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### 主题定制覆盖 `--td-*` 变量，不改组件源码

TDesign 移动端的主题入口是 CSS 变量，不是 Less 源码。

**✅ 正确：**

```css
/* 宿主定制：只覆盖变量 */
:root{
  --td-brand-color: #0052D9;
  --td-brand-color-active: #003CAB;
  --td-radius-default: 6px;
}
.t-button{ border-radius: var(--td-radius-default); }
```

**❌ 错误：**

```css
/* 改源码 / 改类名 */
.t-button{ border-radius: 6px !important; }
.my-own-button{ background: #0052D9; }
.t-button--primary{ padding: 0 20px; }
```

**为什么：** 覆盖 `--td-*` 会让按钮、单元格、搜索框、开关等全部组件一起换档，且深色主题只需在 `[data-theme='dark']` 里重设同名变量。改类名或加 `!important` 会脱离官方样式表，升级 tdesign-mobile-vue 版本时全部失效。

#### 移动端不写 hover 态，只有 active / focus / disabled / light-active

`--td-brand-color-hover` 只存在于桌面端 `style/web/theme/`。

**✅ 正确：**

```css
.t-button--primary:active{ background: var(--td-brand-color-active); }  /* #003CAB */
.t-button--light:active{ background: var(--td-brand-color-light-active); } /* #D9E1FF */
.t-cell:active{ background: var(--td-bg-color-secondarycontainer); }      /* #F3F3F3 */
```

**❌ 错误：**

```css
.t-button--primary:hover{ background: var(--td-brand-color-hover); }
.t-cell:hover{ background: #F5F5F5; }
.t-button:hover{ transform: translateY(-1px); }
```

**为什么：** 移动端 token 里没有 hover 档，`var(--td-brand-color-hover)` 取不到值，会回退成透明或继承色，视觉上就是「悬停时按钮消失」。触屏的按压反馈必须走 `--td-brand-color-active` / `--td-brand-color-light-active`，位移缩放也不是 TDesign 的语言。

#### 类名与 DOM 层级照官方，不自造包裹层

`.t-button__content` / `.t-cell__content` / `.t-dialog__content` 是官方 BEM 结构。

**✅ 正确：**

```css
<button class="t-button t-button--primary t-button--medium">
  <span class="t-button__content">立即购买</span>
</button>
```

**❌ 错误：**

```css
<div class="btn-wrap">
  <button class="t-button primary big">
    立即购买
  </button>
</div>
```

**为什么：** `t-button--primary` / `t-button--medium` 是官方修饰类，`t-button__content` 承载文字与 loading 图标的对齐。自造包裹层会破坏官方内边距与图标间距（`@button-icon-spacer` 8px），也让 `--td-*` 变量的继承链断掉。

#### 深色用官方 `_dark.less` 的值，不用反相滤镜

官方深色是独立声明的一整套变量。

**✅ 正确：**

```css
[data-theme='dark']{
  --td-bg-color-page: #181818;
  --td-bg-color-container: #242424;
  --td-bg-color-component: #393939;
  --td-brand-color: #4582E6;
  --td-text-color-primary: rgba(255,255,255,90%);
}
```

**❌ 错误：**

```css
[data-theme='dark']{
  filter: invert(1) hue-rotate(180deg);
}
[data-theme='dark'] .t-button--primary{ background: #000000; }
```

**为什么：** 反相滤镜会把品牌色 `#0052D9` 变成橙褐色，也会把 alpha 文字层级全部打乱。官方深色是语义重映射：灰阶色板不变，page → gray-14 `#181818`、container → gray-13 `#242424`、component → gray-11 `#393939`，品牌色升到第 8 档 `#4582E6`。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 手机（主要形态） | 需人工复核 | 单列满宽，页边距 16px，对话框 311px 居中 | 官方 `style/mobile/` 未声明断点 token；TDesign 移动端本身是移动优先、无内置栅格断点 |
| 大屏手机 / 折叠屏 | 需人工复核 | 仍为单列满宽，列表项左右 padding 保持 16px | 官方未公开断点数值，需人工复核 |
| 平板 / WebView | 需人工复核 | 建议外层容器限宽模拟手机视口，组件尺寸不变 | 官方未公开断点数值，需人工复核 |

### 触控目标

- 按钮四档高度 28 / 32 / 40 / 48px，主操作取 40px 或 48px。
- cell 上下 padding 各 16px，标题行高 24px，最小触控高度约 56px。
- 导航栏高 48px，胶囊按钮 88×32px，返回箭头 24px。
- Tab 项高 48px，Tab 标签形态项高 32px。
- 搜索框高 40px，图标 24px；开关默认 45×28px。

### 折叠策略

- 移动端无响应式栅格，折叠策略由业务层决定；组件本身不随宽度变化。
- 对话框固定 311px，不随视口缩放。
- Tab 项均分整宽，不折叠不滚动（纵向 Tab 固定宽 104px）。
- 长列表靠 cell 的 `auto` 高度与分割线区分，不做卡片化折叠。

### 移动端字号

移动端字号不随断点缩放：10 / 12 / 14 / 16 / 18 / 20 / 24 / 28 / 36 / 48 / 64px 是固定档位，行高用绝对像素配套。若在平板上需要更大字号，属于业务层定制，不属于 `style/mobile/` 规范。

## 9. Agent Prompt Guide

### 速查色值表

```css
--td-brand-color: #0052D9;   /* 主色（brand-color-7） */
--td-brand-color-active: #003CAB;   /* 按下态（brand-color-8） */
--td-brand-color-light: #F2F3FF;   /* 浅选中 / 聚焦底（brand-color-1） */
--td-brand-color-disabled: #B5C7FF;   /* 主按钮禁用（brand-color-3） */
--td-error-color: #D54941;   /* 错误（error-color-6） */
--td-warning-color: #E37318;   /* 警告（warning-color-5） */
--td-success-color: #2BA471;   /* 成功（success-color-5） */
--td-bg-color-page: #F3F3F3;   /* 页面底色（gray-color-1） */
--td-bg-color-container: #FFFFFF;   /* 容器 / 卡片 / 单元格 */
--td-bg-color-component: #E8E8E8;   /* 组件底 / 分割线（gray-color-3） */
--td-component-border: #DDDDDD;   /* 组件边框（gray-color-4） */
--td-text-color-primary: rgba(0,0,0,90%);   /* 主要文字 */
--td-text-color-secondary: rgba(0,0,0,60%);   /* 次要文字 */
--td-text-color-placeholder: rgba(0,0,0,40%);   /* 占位符 / 备注 */
--td-text-color-disabled: rgba(0,0,0,26%);   /* 禁用文字 */
--td-mask-active: rgba(0,0,0,60%);   /* 弹层蒙层 / Toast 底 */
```

### 速查字阶

- 字体：`PingFang SC, Microsoft YaHei, Arial Regular`（无品牌字体）
- 标签栏 / 角标：10px / 400 / 16px（`--td-font-body-extraSmall`）
- 辅助说明 / 中号 Tag：12px / 400 / 20px（`--td-font-body-small`）
- cell 描述 / Tab 文字：14px / 400 / 22px（`--td-font-body-medium`）
- cell 标题 / 输入框 / 搜索框 / 对话框正文：16px / 400 / 24px（`--td-font-body-large`）
- 按钮文字：16px / 600 / 24px（`--td-font-mark-large`）
- 导航栏标题 / 对话框标题：18px / 600 / 26px（`--td-font-title-large`）
- 字重只用 400 与 600

### 组件一行式

```css
/* 主按钮 */
height:40px; padding:0 16px; border:2px solid #0052D9; border-radius:6px; background:#0052D9; color:rgba(255,255,255,100%); font:600 16px/24px 'PingFang SC', 'Microsoft YaHei', Arial;
/* 主按钮按下 */
background:#003CAB; border-color:#003CAB;
/* 次按钮 */
height:40px; padding:0 16px; border:2px solid #E8E8E8; border-radius:6px; background:#E8E8E8; color:rgba(0,0,0,90%); font:600 16px/24px 'PingFang SC', 'Microsoft YaHei', Arial;
/* 禁用按钮 */
background:#B5C7FF; border-color:#B5C7FF; color:rgba(255,255,255,100%); cursor:not-allowed;
/* 列表单元格 */
display:flex; align-items:center; padding:16px; background:#FFFFFF; border-bottom:1px solid #E8E8E8; font:400 16px/24px 'PingFang SC', 'Microsoft YaHei', Arial; color:rgba(0,0,0,90%);
/* 导航栏 */
height:48px; background:#FFFFFF; color:rgba(0,0,0,90%); font:600 18px/26px 'PingFang SC', 'Microsoft YaHei', Arial;
/* 对话框 */
width:311px; border-radius:12px; background:#FFFFFF; box-shadow:0 6px 30px 5px rgba(0,0,0,5%), 0 16px 24px 2px rgba(0,0,0,4%), 0 8px 10px -5px rgba(0,0,0,8%);
/* 搜索框 */
height:40px; border-radius:6px; background:#F3F3F3; font:400 16px/24px 'PingFang SC', 'Microsoft YaHei', Arial; border:0; caret-color:#0052D9;
/* 标签（圆形） */
padding:1px 7px; border-radius:999px; background:#F2F3FF; color:#0052D9; font:400 12px/20px 'PingFang SC', 'Microsoft YaHei', Arial;
/* 开关 */
width:45px; height:28px; border-radius:14px; background:#DDDDDD;
```

### 可直接复制的 Prompt

1. 做一个 TDesign 移动端风格的设置页：页面底色 `#F3F3F3`，分组卡片 `#FFFFFF`、圆角 12px、上下 1px 分割线 `#E8E8E8`；每个 cell 上下左右 padding 各 16px，标题 16px/24px `rgba(0,0,0,90%)`、描述 14px/22px `rgba(0,0,0,60%)`、右侧备注 14px `rgba(0,0,0,40%)` + 24px 箭头；分组标题行高 45px、左 padding 16px、背景 `#F3F3F3`、文字 `rgba(0,0,0,40%)`；底部一个 48px 高主按钮，背景 `#0052D9`、圆角 6px、白色 16px/600 文字。
2. 做一个 TDesign 移动端风格的商品列表：每行左 48×48px 图片、中间标题 16px/24px `rgba(0,0,0,90%)` + 副标题 14px/22px `rgba(0,0,0,60%)`、右侧价格 16px/600 `#D54941`；行间 1px `#E8E8E8` 分割线且左侧缩进 16px；顶部导航栏高 48px、标题居中 18px/600、左侧 24px 返回箭头、右侧胶囊按钮 88×32px 圆角 16px 边框 `#E8E8E8`；页面左右边距 16px。
3. 做一个 TDesign 移动端风格的搜索页：搜索栏 padding 8px 12px、底色 `#F3F3F3`，输入框高 40px、圆角 6px、文字 16px/24px、占位符 `rgba(0,0,0,40%)`、光标色 `#0052D9`、左侧 24px 搜索图标 `rgba(0,0,0,40%)`；聚焦后右侧出现「取消」文字按钮，颜色 `#0052D9`；下方历史记录用 12px/20px 的圆形标签，padding 1px 7px、圆角 999px、背景 `#E8E8E8`、文字 `rgba(0,0,0,90%)`。
4. 做一个 TDesign 移动端风格的确认对话框：宽 311px、圆角 12px、底色 `#FFFFFF`、投影 `0 6px 30px 5px rgba(0,0,0,5%), 0 16px 24px 2px rgba(0,0,0,4%), 0 8px 10px -5px rgba(0,0,0,8%)`；标题 18px/600 `rgba(0,0,0,90%)`、正文 16px/24px `rgba(0,0,0,60%)` 且最大高 456px、右上角 22px 关闭图标 `rgba(0,0,0,40%)`；底部两个按钮高 40px、圆角 6px，主按钮 `#0052D9` 白字，次按钮 `#E8E8E8` 深字；背景蒙层 `rgba(0,0,0,60%)`。
5. 把上面的任何页面切到 TDesign 移动端深色模式：页面底色 `#181818`、容器 `#242424`、次级容器 `#2C2C2C`、组件底 `#393939`、分割线 `#393939`、边框 `#5E5E5E`；文字换成 `rgba(255,255,255,90%)` / `55%` / `35%` / `22%`；品牌色从 `#0052D9` 换成第 8 档 `#4582E6`，按下态换成第 9 档 `#699EF5`，浅选中底换成 `#1B2F51`；错误色 `#C64751`、警告色 `#CF6E2D`、成功色 `#059465`；蒙层改为 `rgba(0,0,0,40%)`。结构、间距、字号与浅色版完全一致。

### 需人工复核项

- 响应式断点：`style/mobile/` 下未找到任何断点 token（已尝试 `https://api.github.com/repos/Tencent/tdesign-common/git/trees/develop?recursive=1` 列出全部 `style/mobile/` 文件，HTTP 200，其中只有 `_global.less` / `_variables.less` / `theme/*` / `components/*`，无 breakpoint 文件）。因此 `responsive.breakpoints` 三条均写「需人工复核」。
- 移动端 hover 态：`style/mobile/theme/_light.less` 与 `_dark.less` 中不存在 `--td-brand-color-hover` / `--td-bg-color-container-hover`（这些只存在于 `style/web/theme/_light.less`）。按钮组件的 `hover` 状态行写「官方未公开，需人工复核」。
- preview 的 `primary_hover`：浅色填 `#366EF4`（`--td-brand-color-6`）、深色填 `#699EF5`（`--td-brand-color-9`），均为**推导/替代值**，非官方 hover 定义，仅用于让预览页的 hover 按钮可区分。来源 URL：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less
- preview 的 `tab_h` 填 50px：官方 `style/mobile/components/tab-bar/_var.less` 只声明了背景、边框与圆形态阴影，未声明标签栏高度（HTTP 200 已核对全文）。50px 为推荐值，需人工复核。
- preview 的 `inp_h` 填 40px：官方只声明 `@search-height: 40px`（search/_var.less）与 `@input-vertical-padding: 16px`（input/_var.less），未声明通用输入框高度。40px 取自搜索框，需人工复核。
- preview 的 `r_card` 填 12px：官方未声明卡片组件圆角（`style/mobile/components/` 下无 card 目录）。取 `--td-radius-extraLarge` 12px 作为容器圆角，需人工复核。
- preview 的 `fill_hover` / `fill_active`：浅色填 `#DDDDDD`（`--td-bg-color-secondarycomponent`）与 `#A6A6A6`（`--td-bg-color-component-active`），深色填 `#4B4B4B`（`--td-bg-color-secondarycomponent`）与 `#5E5E5E`（`--td-bg-color-secondarycomponent-active`）。这些是官方 token，但组件层未把它们定义为「fill hover」语义，属于语义映射，需人工复核。
- 尝试过但 404 的 URL：`https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/_light.less`（HTTP 404）与 `https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/_dark.less`（HTTP 404）。正确路径是 `style/mobile/theme/_light.less` 与 `style/mobile/theme/_dark.less`（HTTP 200）。
- 「63 个唯一 hex」这一任务背景值未复现：本次实测 `style/mobile/theme/_light.less` + `_dark.less` + `_variables.less` + `theme/_components.less` 的唯一 hex 并集为 100 个（浅色文件单独 56 个）。数值差异可能来自统计口径不同，需人工复核。
- 动效 token（`--td-anim-duration-base` 0.2s / `moderate` 0.24s / `slow` 0.28s 与三条 cubic-bezier）取自 `style/mobile/_variables.less` 的 Less 变量默认值（HTTP 200），`theme/` 目录下未见对应 CSS 变量声明，需人工复核是否为主题级 token。

### 来源

- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/_variables.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/_global.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_light.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_dark.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_font.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_radius.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_spacer.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/theme/_components.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/button/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/cell/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/navbar/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/tab-bar/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/input/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/dialog/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/search/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/tag/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/switch/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/tabs/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/toast/_var.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/mobile/components/overlay/_var.less
- https://api.github.com/repos/Tencent/tdesign-common/git/trees/develop?recursive=1
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_radius.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less
