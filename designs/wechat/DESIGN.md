# 微信 DESIGN.md

> 绿意、克制、工具化的国民 IM：白底、细线、8px 圆角、17px 正文

> 目录：`designs/wechat/` · 分类：社交与通讯

## 1. Visual Theme & Atmosphere

微信的界面是「减法」的产物。它不追求视觉冲击力，而是让 17px 的正文、16px 的行内留白和 1px 的发丝分割线共同构成一个几乎零装饰的信息容器。整屏只有一个饱和色——微信绿 `#07C160`，它只出现在「主操作按钮」「当前 tab」「未读计数」这三类位置。

表面层级极浅：页面底色 `#EDEDED`（`--weui-BG-0`）、卡片/单元格 `#FFFFFF`（`--weui-BG-2`）、分组背景 `#F7F7F7`（`--weui-BG-1`）。层级差来自「灰底 + 白卡」的色阶，而不是阴影——WeUI 全部组件里几乎没有 box-shadow，只有 Android 皮肤下的对话框带 `0 6px 30px 0 rgba(0,0,0,0.1)`。

文字不用纯黑。标题是 `rgba(0,0,0,0.9)`，正文/描述是 `rgba(0,0,0,0.55)`，时间戳与占位符是 `rgba(0,0,0,0.3)`，分割线是 `rgba(0,0,0,0.1)`。这是一套「透明度即语义」的体系：同一个黑墨通过 alpha 分级，让信息主次一眼可读。

**关键词：** 克制 / 工具化 / 白底 / 细线分隔 / 单一强调色 / 17px 正文 / 8px 圆角

**情绪：** 安静 / 可信 / 无侵入 / 高信息密度但不拥挤

**信息密度：** 中高。单屏可容纳 8–10 个 56px 单元格，行内 16px 留白，信息以列表为主、无大图。

**设计哲学：**

- 界面是容器不是主角：用户来读消息和联系人，不是来看设计。
- 一个饱和色原则：绿色只表示「可点的主操作」与「当前态」，其余全部交给灰阶。
- 层级靠色阶与线条，不靠阴影：白色卡片压在 `#EDEDED` 上就完成了分层。
- 状态用 alpha 表达：pressed = 叠加 `rgba(0,0,0,0.1)`，hovered = 叠加 `rgba(0,0,0,0.02)`，disabled = 文字降到 `rgba(0,0,0,0.15)`。
- 控件尺寸成体系：按钮 48px / 40px / 32px，单元格 56px，导航栏 56px，标签栏 60px。

**Key Characteristics:**

- 品牌绿 `#07C160`（`--weui-BRAND`），按压态为 `#06AE56`（`--weui-TEXTGREEN`）
- 三级背景：`#EDEDED` 页面 / `#F7F7F7` 分组 / `#FFFFFF` 卡片
- 正文 17px / 行高 1.4，辅助 14px，标签栏文字 10px
- 按钮 `border-radius: 8px`，对话框 `12px`，表单组 `8px`
- 分割线 `rgba(0,0,0,0.1)`，实现为 1px `scaleY(0.5)` 发丝线
- 单元格默认高 56px，上下 padding 各 16px
- 深色模式并非纯黑：`--weui-BG-0: #111` / `--weui-BG-1: #1E1E1E` / `--weui-BG-2: #191919`

## 2. Color Palette & Roles

全部色值取自腾讯 WeUI 官方仓库 `src/style/base/theme/vars/light.less` 与 `dark.less`（MIT 许可），是微信官方设计语言的可核实实现。

### 品牌与功能色

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Brand / 主色 | `#07C160` | 主操作按钮、当前 tab、链接强调、搜索光标色 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Brand Hover | `#38CD7F` | `--weui-BRAND-120`，品牌色的提亮档，用于深色主题的 hover | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| Brand Active | `#06AE56` | `--weui-TEXTGREEN`，主按钮按压态、文本型绿色 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Brand Deep | `#059A4C` | `--weui-BRAND-80`，深色主题下的按压/强调 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Brand Tint | `#B4ECCE` | `--weui-BRAND-170`，绿色提示背景、浅绿底色 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Link | `#576B95` | `--weui-LINK`，正文链接、对话框按钮文字（微信蓝灰，不是纯蓝） | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |

### 状态色

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Red / 警告 | `#FA5151` | `--weui-RED`，错误、删除、warn 按钮、警示提示 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Orange | `#FA9D3B` | `--weui-ORANGE`，橙色标签、提醒 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Yellow | `#FFC300` | `--weui-YELLOW`，收藏/星标、警示强调 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Green | `#91D300` | `--weui-GREEN`，与品牌绿区分的草绿，用于成功状态色 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| LightGreen | `#95EC69` | `--weui-LIGHTGREEN`，聊天气泡绿（自己发送的消息） | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Blue | `#10AEFF` | `--weui-BLUE`，信息标签、链接色备选 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Indigo | `#1485EE` | `--weui-INDIGO`，深蓝强调 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Purple | `#6467F0` | `--weui-PURPLE`，紫标签 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| OrangeRed | `#FF6146` | `--weui-ORANGERED`，强警示 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |

### 背景与表面

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| BG-0 页面底色 | `#EDEDED` | `--weui-BG-0`，页面级底色、搜索栏底色 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| BG-1 分组底色 | `#F7F7F7` | `--weui-BG-1`，分组容器、反色表单背景 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| BG-2 卡片/单元格 | `#FFFFFF` | `--weui-BG-2`，单元格、面板、对话框、导航栏表面 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| BG-3 | `#F7F7F7` | `--weui-BG-3`，次级表面 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| BG-4 | `#4C4C4C` | `--weui-BG-4`，深色实心表面（Toast 类） | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| BG-COLOR-ACTIVE | `#ECECEC` | 单元格/导航项按压态背景 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/variable/color.less) |
| Material NavBar | `rgba(237,237,237,0.94)` | `--weui-MATERIAL-NAVIGATIONBAR`，毛玻璃导航栏 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Material Toolbar | `rgba(246,246,246,0.82)` | `--weui-MATERIAL-TOOLBAR`，工具栏材质 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |

### 文字与线条（alpha 分级）

微信不定义离散灰阶，而是同一黑墨的四档 alpha。这是它信息层级清晰的核心机制。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| FG-0 标题 | `rgba(0,0,0,0.9)` | 主标题、单元格标题、正文强调 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| FG-1 描述 | `rgba(0,0,0,0.55)` | 正文描述、对话框正文、未选中 tab | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| FG-2 提示 | `rgba(0,0,0,0.3)` | 时间戳、表单缺省值、占位符、搜索图标 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| FG-3 细线 | `rgba(0,0,0,0.1)` | 分割线、描边输入框边框 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| FG-4 禁用文字 | `rgba(0,0,0,0.15)` | 禁用按钮文字 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| FG-5 禁用底/次按钮 | `rgba(0,0,0,0.05)` | default 按钮底色、禁用按钮底色 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| SEPARATOR-0 | `rgba(0,0,0,0.1)` | `--weui-SEPARATOR-0`，常规分割线 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| SEPARATOR-1 | `rgba(0,0,0,0.15)` | `--weui-SEPARATOR-1`，强分割线 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| OVERLAY 蒙层 | `rgba(0,0,0,0.5)` | `--weui-OVERLAY`，弹层蒙层 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Active Mask | `rgba(0,0,0,0.15)` | `@weuiActiveMaskBlack`，按钮按压遮罩（另 `--weui-BTN-ACTIVE-MASK: rgba(0,0,0,0.2)`） | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/variable/color.less) |

### 深色模式（Dark Mode）

WeUI 的深色主题是独立声明的一套变量，不是简单反色：背景从 `#EDEDED/#FFFFFF` 切到 `#111/#191919`，文字墨色从黑切到白，品牌绿与红色保持不变，蓝色系在深色下换档。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 页面底色 | `#EDEDED` | `#111111` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 分组底色 | `#F7F7F7` | `#1E1E1E` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 卡片/单元格 | `#FFFFFF` | `#191919` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 次级表面 | `#F7F7F7` | `#202020` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 标题文字 | `rgba(0,0,0,0.9)` | `rgba(255,255,255,0.8)` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 描述文字 | `rgba(0,0,0,0.55)` | `rgba(255,255,255,0.5)` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 提示文字 | `rgba(0,0,0,0.3)` | `rgba(255,255,255,0.3)` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 分割线 | `rgba(0,0,0,0.1)` | `rgba(255,255,255,0.05)` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 按压遮罩 | `rgba(0,0,0,0.1)` | `rgba(255,255,255,0.1)` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 蒙层 | `rgba(0,0,0,0.5)` | `rgba(0,0,0,0.8)` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| 链接 | `#576B95` | `#7D90A9` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| Orange | `#FA9D3B` | `#C87D2F` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| Yellow | `#FFC300` | `#CC9C00` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |
| Green | `#91D300` | `#74A800` | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less) |

## 3. Typography Rules

### 字体族

```css
font-family: system-ui, -apple-system, "Helvetica Neue", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
```

WeUI 声明的是 `@weuiFontEN: system-ui, -apple-system, "Helvetica Neue"` + `@weuiFontCN: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei"`，即**跟随系统字体**，不引入品牌字体文件。拉丁字符走系统西文，中文走苹方/冬青黑体/微软雅黑。生成界面时不要写 `font-family: Inter` 之类——微信没有品牌字体的概念。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| Dialog Title (Android) | 22px | 500 | 1.4 | Android 皮肤对话框标题 | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-tips/weui-dialog.less) |
| H1 (article) | 22px | 500 | 1.4 | 文章页大标题（居中） | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-page/weui-article.less) |
| H2 (article) | 20px | 500 | 1.4 | 文章页二级标题 | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-page/weui-article.less) |
| Body / Cell Title | 17px | 400 | 1.4 | 全局正文与单元格标题基准字号；按钮文字、导航项、对话框标题与正文、搜索框输入 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-cell.less) |
| Panel Header | 15px | 500 | 1.4 | 面板标题（`weui-panel__hd`） | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-panel/weui-panel.less) |
| Cell Tips / Mini Btn | 14px | 400 | 1.4 | 单元格辅助说明文字、小号按钮文字（`@weuiBtnMiniFontSize`） | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-cell.less) |
| Article Body | 17px | 400 | 1.6 | 长文正文（`weui-article`，行高放宽到 1.6） | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-page/weui-article.less) |
| Tabbar Label | 10px | 400 | 1.4 | 底部标签栏文字 | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-tab/weui-tabbar.less) |

### 排版原则

- **17px 是微信的正文基准**（`@weuiCellFontSize: 17px`）。按钮、导航项、对话框、搜索框全部对齐 17px，层级靠字重与 alpha 而不是靠字号拉开。
- **只有 400 与 500 两个字重。** 标题/按钮/面板头用 500，正文用 400。WeUI 全库不出现 600/700，也不出现 300 以下的细体。
- **行高 1.4 为默认**，长文场景（article）放宽到 1.6。单元格高度由 56px − 上下各 16px padding 决定，行高为 `(56 − 32) / 17 ≈ 1.41`。
- **字号阶梯极窄：** 22 / 20 / 17 / 15 / 14 / 10。没有 12px，也没有 28px 以上的展示型大字——微信刻意不制造视觉冲击。
- **按钮文字居中、允许两行截断**（`.ellipsisLn(2)`），不强制单行。

## 4. Component Stylings

### 按钮 Button

WeUI 按钮是固定高度 + 固定圆角的块级元素。尺寸由 `--weui-BTN-HEIGHT` 系列变量控制：48 / 40 / 32。

| 状态 | 表现 |
|---|---|
| default（primary） | 背景 `--weui-BRAND` `#07C160`，文字 `#FFFFFF`，字重 500，17px |
| hover | 桌面端无独立 hover 色；Web 端 hover 一般保持 default 视觉，按压才变色 |
| active | 叠加 `--weui-BTN-ACTIVE-MASK: rgba(0,0,0,0.2)` 遮罩（等效约 `#06AE56`）；primary 另有 `--weui-TEXTGREEN` 语义 |
| disabled | 背景 `--weui-FG-5` `rgba(0,0,0,0.05)`，文字 `--weui-FG-4` `rgba(0,0,0,0.15)`，不叠加按压遮罩 |
| loading | 按钮内嵌 loading 图标，按压遮罩不生效 |

```css
.weui-btn{
  min-width: 184px; max-width: 280px;
  height: 48px; padding: 12px 24px;
  font-size: 17px; font-weight: 500; line-height: 1.41;
  border-radius: 8px; color:#fff; background:var(--weui-BRAND);
}
.weui-btn:active::before{ background: rgba(0,0,0,.2); }
.weui-btn_disabled{ background: rgba(0,0,0,.05); color: rgba(0,0,0,.15); }
```

- 主按钮（primary）背景 `--weui-BRAND`；次按钮（default）背景 `--weui-FG-5` + 文字 `--weui-FG-0`；警示按钮（warn）背景 `--weui-RED-100` `#FA5151`。
- 最小宽度 184px、最大宽度 280px，居中显示；需要通栏时加 `.weui-btn_block`（`width: auto`）。
- 圆角固定 8px（`@weuiBtnBorderRadius: 8px`），不做胶囊形。
- 小号按钮 `@weuiBtnMiniHeight: 32px` + `14px` 文字；中号 40px。
- 单元格内按钮（`.weui-btn_cell`）高度 56px，与 cell 同高。

### 单元格 Cell（列表项）

微信最核心的列表组件。默认高 56px，左侧图标/标题、右侧值/箭头。

| 状态 | 表现 |
|---|---|
| default | 背景 `--weui-BG-2` `#FFFFFF`，上下各 1px 发丝线（`rgba(0,0,0,0.1)`） |
| active | 背景 `--weui-BG-COLOR-ACTIVE` `#ECECEC`（点击态，`setTapColor`） |
| disabled / readonly | 不响应点击态，文字降到 `--weui-FG-2` |

```css
.weui-cell{
  padding: 16px;            /* @weuiCellGapV / @weuiCellGapH */
  min-height: 56px;         /* @weuiCellHeight */
  background: var(--weui-BG-2);
  font-size: 17px;
}
.weui-cell:active{ background:#ECECEC; }
.weui-cells{ margin-top: 8px; }  /* @weuiCellsMarginTop */
```

- 单元格之间用 `::before` 伪元素画 1px 发丝线，`transform: scaleY(0.5)` 实现真 0.5px。
- 反色表单（`.weui-cells__group_form-primary`）外层 `margin-top: 32px`、整组 `border-radius: 8px`。
- 表单分组标题（`.weui-cells__title`）`margin: 24px 0 8px`，左右 padding 32px。
- 提示文字（`.weui-cells__tips`）`margin-top: 8px`，颜色 `--weui-FG-2`；警告态 `.weui-cells__tips_warn` 用 `--weui-RED`。

### 面板 Panel

带标题的分组容器，用于「我」页、设置页的分组。

| 状态 | 表现 |
|---|---|
| default | 背景 `--weui-BG-2` `#FFFFFF`，上下发丝线，`margin-top: 10px` |
| first-child | `margin-top: 0` |

```css
.weui-panel{ background: var(--weui-BG-2); margin-top:10px; }
.weui-panel__hd{ padding:16px 16px 13px; font-size:15px; font-weight:500; color:var(--weui-FG-0); }
.weui-panel__hd::after{ left:15px; }  /* 分割线左侧缩进 */
```

- 面板头底部分割线左侧缩进 15px，与正文内容对齐。
- 面板内的 `.weui-cells` 不再画底部线（避免与面板底线重复）。

### 对话框 Dialog

居中模态框。宽 320px（视口 ≥352px 时），圆角 12px，按钮通栏并排。

| 状态 | 表现 |
|---|---|
| default 按钮 | 文字 `--weui-FG-HALF` `rgba(0,0,0,0.9)` |
| primary 按钮 | 文字 `--weui-LINK` `#576B95` |
| warn 按钮 | 文字 `--weui-RED` `#FA5151` |
| disabled 按钮 | 文字 `--weui-FG-2` `rgba(0,0,0,0.3)` |
| active 按钮 | 背景 `--weui-BG-COLOR-ACTIVE` `#ECECEC` |

```css
.weui-dialog{ width:320px; border-radius:12px; background:var(--weui-BG-2); }
.weui-dialog__hd{ padding:32px 24px 16px; }
.weui-dialog__title{ font-size:17px; font-weight:500; line-height:1.4; }
.weui-dialog__bd{ padding:0 24px; margin-bottom:32px; font-size:17px; color:var(--weui-FG-1); }
.weui-dialog__btn{ flex:1; padding:20px 8px; font-size:17px; font-weight:500; }
```

- 头部 padding `32px 24px 16px`，正文左右 padding 24px、底部 margin 32px。
- 底部按钮区高约 64px，按钮间用左侧发丝线分隔。
- Android 皮肤（`.weui-skin_android`）改为左对齐 + 标题 22px + 底部按钮右对齐，并带 `box-shadow: 0 6px 30px 0 rgba(0,0,0,0.1)` —— 这是 WeUI 中几乎唯一的阴影。
- 纵向排布变体（`.weui-dialog_btn-wrap`）把按钮改为上下堆叠。

### 搜索栏 SearchBar

顶部搜索框。输入框高 36px、圆角 6px，栏体上下 padding 10px。

| 状态 | 表现 |
|---|---|
| default（未聚焦） | 栏体背景 `--weui-BG-0` `#EDEDED`，输入框背景 `--weui-BG-2` `#FFFFFF`，居中显示占位文字 `--weui-FG-2` |
| focusing | 栏体左 padding 变为 16px，占位隐藏，出现「取消」按钮（`--weui-LINK`），输入光标色为品牌绿 |
| outlined | 栏体背景改 `--weui-BG-2`，输入框改为描边（`--weui-FG-3`），右侧出现搜索按钮 15px |
| homepage | 栏体 padding `12px 20px`，输入框圆角 8px，内 padding 12px 16px |

```css
.weui-search-bar{ padding:10px 12px; background:var(--weui-BG-0); }
.weui-search-bar__form{ border-radius:6px; background:var(--weui-BG-2); }
.weui-search-bar__input{ font-size:17px; caret-color:#07C160; }
.weui-search-bar_homepage .weui-search-bar__form{ border-radius:8px; }
```

- 输入框高 36px（`@weuiSearchInputHeight`），上下 padding 各 6px。
- 光标色是品牌绿（`caret-color: @weuiColorPrimary`）——这是微信的一个细节特征。
- 取消按钮 17px、颜色 `--weui-LINK`；outlined 变体里为 15px。

### 导航栏 NavBar / 标签栏 TabBar

顶部分段导航高 56px，底部标签栏高 60px。

| 状态 | 表现 |
|---|---|
| navbar item default | 文字 17px，背景 `--weui-BG-2` |
| navbar item active | 背景 `--weui-BG-COLOR-ACTIVE` `#ECECEC` |
| navbar item on | 背景保持 `--weui-BG-COLOR-ACTIVE`（微信分段导航用背景色表示选中，不加下划线） |
| tabbar item default | 图标 24px + 文字 10px，颜色 `--weui-FG-1` |
| tabbar item on | 图标与文字统一变品牌绿 `--weui-BRAND` `#07C160` |

```css
.weui-navbar{ height:56px; background:var(--weui-BG-2); }
.weui-navbar__item{ padding:16px 0; font-size:17px; }
.weui-tabbar{ height:60px; background:var(--weui-BG-1); }
.weui-tabbar__item{ padding:8px 0; }
.weui-tabbar__label{ font-size:10px; line-height:1.4; }
.weui-bar__item_on .weui-tabbar__label{ color:#07C160; }
```

- 标签栏项上下 padding 8px，并叠加 `env(safe-area-inset-bottom)` 适配全面屏。
- 标签栏文字 10px、图标 24px，图标与文字间距 2px。
- 标签栏顶部有 1px 发丝线，背景是 `--weui-BG-1` `#F7F7F7`（不是纯白）。

### 表单控件 Form Controls

| 状态 | 表现 |
|---|---|
| input default | 透明背景、无边框，文字 17px，占位符 `--weui-FG-2` |
| input warn | 文字变 `--weui-RED` `#FA5151`（`.weui-cell_warn`） |
| switch on | 轨道高 32px，开启色为品牌绿 |
| vcode button | 圆角 6px，背景 `--weui-FG-5`，文字 16px，禁用态文字 `--weui-FG-4` |

```css
.weui-input{ font-size:17px; color:var(--weui-FG-0); }
.weui-cell_warn .weui-input{ color:#FA5151; }
.weui-vcode-btn{ border-radius:6px; font-size:16px; padding:0 12px; background:var(--weui-FG-5); }
```

- 输入框不带边框，依赖单元格的上下发丝线成组。
- 开关高 32px（`@weuiSwitchHeight`）。
- 上传器缩略图 96px、间距 8px、边框 1px。

## 5. Layout Principles

微信的布局是「列表优先」：单列、满宽、每项 56px。页面左右安全边距统一为 16px，单元格内左右 padding 也是 16px（`--weui-cellPaddingLR`），因此内容区左边缘到屏幕边缘正好 16px。

分组之间用 8px–32px 的纵向间距区分层级：普通面板 `margin-top: 10px`，表单组 `margin-top: 24px`，反色表单组 `margin-top: 32px`。文章页则完全不同——`padding: 48px 24px`，段落间距 24px，章节间距 48px/32px/24px 三级递减。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| xs | `4px` | 图标与文字间、标签内间距 | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-searchbar/weui-searchbar.less) |
| sm | `6px` | 搜索框内上下 padding | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-searchbar/weui-searchbar.less) |
| md | `8px` | 单元格组间距（`@weuiCellsMarginTop`）、上传器间距 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-cell.less) |
| lg | `12px` | 搜索栏左右 padding、开关 cell padding | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-searchbar/weui-searchbar.less) |
| xl | `16px` | 单元格上下左右 padding、页面安全边距、面板头 padding | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-cell.less) |
| 2xl | `24px` | 对话框左右 padding、表单组上间距、按钮左右 padding | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-dialog.less) |
| 3xl | `32px` | 对话框头部上 padding、反色表单组上间距、底部按钮区上下 padding | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-dialog.less) |
| 4xl | `48px` | 文章页上下 padding、章节间距 | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-page/weui-article.less) |

### 栅格与容器

- 单列满宽布局，无多列栅格。列表项 `flex` 两端对齐：左侧 `.weui-cell__hd`，中间 `.weui-cell__bd`（`flex:1`），右侧 `.weui-cell__ft`。
- 页面安全边距 16px；表单组标题额外缩进到 32px（与单元格内容对齐）。
- 对话框固定 320px 宽（视口 ≥352px 时居中），小于 352px 时左右各留 16px 贴边。
- 按钮 `min-width: 184px / max-width: 280px`，需要通栏时用 `.weui-btn_block`。
- 文章页 `padding: 48px 24px`，与列表页的 16px 边距明显不同——长文阅读需要更大的呼吸空间。

### 留白哲学

- 列表页克制：单元格上下各 16px，不额外加间距，靠发丝线区分行。
- 分组之间才留白（8/10/24/32px），留白 = 「这里是另一组内容」。
- 面板标题下 padding 13px（比 16px 略小），让标题与首行内容视觉上更紧。
- 长文页放开：段落 `margin-bottom: 24px`，`section` 间距 48 / 32 / 24px 逐级递减。
- 不使用大块装饰性留白——微信的空白全部是功能性的。

## 6. Depth & Elevation

WeUI 几乎没有阴影体系。全部组件（按钮、单元格、面板、标签栏、导航栏）都不带 `box-shadow`，层级完全靠「灰底 `#EDEDED` + 白卡 `#FFFFFF`」的色阶差与 1px 发丝线完成。

唯一的阴影出现在 Android 皮肤的对话框上：`0 6px 30px 0 rgba(0,0,0,0.1)`。这是一个明确的历史分支设计（iOS 皮肤用无阴影 + 蒙层），生成界面时不要把它推广到卡片。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat（0） | `none` | 默认。按钮、单元格、面板、标签栏、导航栏全部无阴影 | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-cell/weui-cells__group.less) |
| Hairline（0.5px） | `1px border + transform: scaleY(0.5)，色 rgba(0,0,0,0.1)` | 列表分隔、面板上下边、导航栏底边、对话框按钮分隔 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Fill（背景色阶） | `#EDEDED → #F7F7F7 → #FFFFFF 三级` | 页面 / 分组 / 卡片 的层级分离 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Scrim（蒙层） | `rgba(0,0,0,0.5)` | 弹层、ActionSheet、Toast 的背景蒙层 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |
| Dialog（Android 皮肤） | `0 6px 30px 0 rgba(0,0,0,0.1)` | 仅 `.weui-skin_android` 下的对话框 | [来源](https://github.com/Tencent/weui/blob/master/src/style/widget/weui-tips/weui-dialog.less) |
| Material（毛玻璃） | `背景 rgba(237,237,237,0.94) + backdrop blur` | 导航栏、工具栏、附件栏的半透明材质 | [来源](https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less) |

## 7. Do's and Don'ts

### Do

- ✅ 正文用 17px，辅助说明用 14px，标签栏文字用 10px——不要引入 12px 或 28px 以上的字号。
- ✅ 文字层级用 alpha：标题 `rgba(0,0,0,0.9)`、描述 `0.55`、提示 `0.3`、分割线 `0.1`。
- ✅ 按钮圆角 8px、对话框 12px、表单组 8px。不要做胶囊按钮。
- ✅ 主色只用 `#07C160`，且只用在主操作按钮、当前 tab、强调链接这三类位置。
- ✅ 层级用 `#EDEDED` 页面底 + `#FFFFFF` 卡片表达，不加阴影。
- ✅ 单元格高 56px、上下 padding 各 16px；页面左右安全边距 16px。
- ✅ 按压态用背景色变化（`#ECECEC`）或叠加 `rgba(0,0,0,0.2)` 遮罩，不用位移或缩放。
- ✅ 链接色用微信蓝灰 `#576B95`，不要用 `#0000FF` 或 Material 蓝。
- ✅ 深色模式用 `#111` / `#1E1E1E` / `#191919` 三级背景，不要用纯黑 `#000`。
- ✅ 搜索框光标色设为品牌绿 `#07C160`。

### Don't

- ❌ 不要给卡片、按钮、列表加 box-shadow。WeUI 除 Android 对话框外全库无阴影。
- ❌ 不要引入第二个饱和主色（紫色、青色、渐变色块）。微信只有一个绿。
- ❌ 不要用渐变背景、彩色底卡片、大圆角（>16px）——那不是微信，是别的产品。
- ❌ 不要用 600/700 字重或 300 以下细体。WeUI 只有 400 和 500。
- ❌ 不要把分割线写成实色 `#E5E5E5` 之类。必须用 `rgba(0,0,0,0.1)` + `scaleY(0.5)` 的发丝线。
- ❌ 不要在标题文字上用纯黑 `#000000`。微信标题是 `rgba(0,0,0,0.9)`。
- ❌ 不要做胶囊形（`border-radius: 9999px`）按钮。微信按钮固定 8px。
- ❌ 不要用位移/缩放做按压反馈。微信的按压反馈是纯颜色变化。
- ❌ 不要写 `font-family: Inter` / `Roboto` 之类。微信跟随系统字体。
- ❌ 不要在移动端把按钮高度压到 48px 以下作为主操作。微信主按钮是 48px。
- ❌ 不要把 dialog 宽度做成百分比。微信固定 320px（视口 ≥352px 时）。
- ❌ 不要在列表项里塞大图。微信列表以文字 + 32–48px 图标为主。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 小屏手机 | < 352px | 对话框左右各贴 16px 边 | 按钮、单元格尺寸不变 |
| 标准手机 | ≥ 352px | 对话框固定 320px 居中；列表满宽 | 微信主要形态 |
| 平板 / 桌面 Web | ≥ 768px | 列表仍满宽或由外层容器限宽 | WeUI 未定义桌面栅格；桌面适配由业务层决定 |

### 触控目标

- 主按钮高 48px（`--weui-BTN-HEIGHT`），中号 40px，小号 32px。
- 单元格默认高 56px，天然满足 44px 触控下限。
- 导航栏高 56px，标签栏高 60px（不含安全区）。
- 搜索框高 36px，清除按钮的点击热区被放大到 44px（`::after` 伪元素外扩）。
- 标签栏项 `flex: 1` 均分整宽，padding 8px 上下，并叠加 `env(safe-area-inset-bottom)`。

### 折叠策略

- WeUI 是移动优先的库，没有内置响应式栅格。桌面端通常由外层容器 `max-width` 限宽（常见 375px–480px）模拟手机视口。
- 对话框在 <352px 时由固定 320px 退化为 `left:16px; right:16px` 贴边。
- 导航栏/标签栏项均分，不折叠不滚动。
- 搜索栏在聚焦态会展开并显示「取消」按钮，等价于把占位态折叠掉。

### 移动端字号

微信不随断点缩放字号。17px 正文在所有断点保持不变——这是它「像原生 App」的关键：Web 版和手机版是同一套字号。若桌面端需要更大字号，属于业务层定制，不属于 WeUI 规范。

## 9. Agent Prompt Guide

### 速查色值表

```css
--weui-BRAND: #07C160;   /* 主色 / 主按钮 / 当前 tab */
--weui-TEXTGREEN: #06AE56;   /* 主按钮按压态 */
--weui-LINK: #576B95;   /* 链接 / 对话框按钮文字 */
--weui-RED: #FA5151;   /* 错误 / 删除 / warn 按钮 */
--weui-BG-0: #EDEDED;   /* 页面底色 */
--weui-BG-1: #F7F7F7;   /* 分组底色 / 标签栏背景 */
--weui-BG-2: #FFFFFF;   /* 卡片 / 单元格 / 对话框 */
--weui-BG-COLOR-ACTIVE: #ECECEC;   /* 按压态背景 */
--weui-FG-0: rgba(0,0,0,0.9);   /* 标题文字 */
--weui-FG-1: rgba(0,0,0,0.55);   /* 描述文字 */
--weui-FG-2: rgba(0,0,0,0.3);   /* 提示 / 占位符 */
--weui-SEPARATOR-0: rgba(0,0,0,0.1);   /* 发丝分割线 */
--weui-FG-5: rgba(0,0,0,0.05);   /* 次按钮底 / 禁用底 */
```

### 速查字阶

- 字体：`system-ui, -apple-system, "Helvetica Neue", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif`（跟随系统，无品牌字体）
- 正文 / 单元格标题：17px / 400 / 1.4
- 按钮 / 导航项 / 对话框标题：17px / 500 / 1.4
- 面板标题：15px / 500 / 1.4
- 单元格辅助文字 / 小按钮：14px / 400 / 1.4
- 文章标题：22px(H1) / 20px(H2) / 17px(H3) / 500 / 1.4
- 标签栏文字：10px / 400 / 1.4
- 字重只用 400 与 500

### 组件一行式

```css
/* 主按钮 */
height:48px; padding:12px 24px; font-size:17px; font-weight:500; color:#fff; background:#07C160; border-radius:8px; border:0;
/* 次按钮 */
height:48px; padding:12px 24px; font-size:17px; font-weight:500; color:rgba(0,0,0,.9); background:rgba(0,0,0,.05); border-radius:8px; border:0;
/* 禁用按钮 */
background:rgba(0,0,0,.05); color:rgba(0,0,0,.15); cursor:not-allowed;
/* 列表单元格 */
display:flex; align-items:center; min-height:56px; padding:16px; background:#fff; font-size:17px; color:rgba(0,0,0,.9); border-bottom:1px solid rgba(0,0,0,.1);
/* 发丝分割线 */
height:1px; background:rgba(0,0,0,.1); transform:scaleY(.5); transform-origin:0 100%;
/* 对话框 */
width:320px; border-radius:12px; background:#fff; overflow:hidden;
/* 搜索框 */
height:36px; border-radius:6px; background:#fff; font-size:17px; border:0; caret-color:#07C160;
/* 标签栏 */
display:flex; height:60px; background:#F7F7F7; border-top:1px solid rgba(0,0,0,.1);
/* 标签栏选中项 */
color:#07C160; font-size:10px; line-height:1.4;
```

### 可直接复制的 Prompt

1. 做一个微信风格的设置页：页面底色 `#EDEDED`，分组卡片 `#FFFFFF`、圆角 8px、上下 1px 发丝线 `rgba(0,0,0,0.1)`；每个列表项高 56px、左右 padding 16px、标题 17px `rgba(0,0,0,0.9)`、右侧值 14px `rgba(0,0,0,0.55)`、右箭头 `rgba(0,0,0,0.3)`；底部一个 48px 高的主按钮，背景 `#07C160`、圆角 8px、白色 17px 文字。全页不出现任何阴影和第二个饱和色。
2. 做一个微信风格的聊天列表：每行高 56px+，左侧 48px 圆角 4px 头像（占位色 `#B4ECCE`），中间昵称 17px `rgba(0,0,0,0.9)` + 消息预览 14px `rgba(0,0,0,0.55)`，右侧时间 12px→改用 14px `rgba(0,0,0,0.3)` + 品牌绿 `#07C160` 的未读数字角标；行间 1px 发丝线；顶部导航栏高 56px、标题居中 17px/500。
3. 做一个微信风格的搜索页：顶部搜索栏 padding 10px 12px、底色 `#EDEDED`，输入框高 36px、圆角 6px、底色 `#FFFFFF`、占位符 `rgba(0,0,0,0.3)` 17px、光标色 `#07C160`；聚焦后右侧出现「取消」文字按钮，颜色 `#576B95`、17px；下方历史记录用 14px `rgba(0,0,0,0.55)` 的标签列表，标签底色 `rgba(0,0,0,0.05)`、圆角 4px。
4. 做一个微信风格的支付确认对话框：宽 320px、圆角 12px、底色 `#FFFFFF`；头部 padding 32px 24px 16px，标题 17px/500 居中；正文 17px `rgba(0,0,0,0.55)` 居中，底部 margin 32px；底部两个通栏按钮，中间 1px 竖线分隔，「取消」文字 `rgba(0,0,0,0.9)`、「确认支付」文字 `#576B95`，按钮高约 64px、上下 padding 20px；背景蒙层 `rgba(0,0,0,0.5)`，不给对话框加阴影。
5. 把上面的任何页面切到深色模式：页面底色 `#111`、分组 `#1E1E1E`、卡片 `#191919`，标题 `rgba(255,255,255,0.8)`、描述 `rgba(255,255,255,0.5)`、提示 `rgba(255,255,255,0.3)`、分割线 `rgba(255,255,255,0.05)`、按压遮罩 `rgba(255,255,255,0.1)`、蒙层 `rgba(0,0,0,0.8)`；品牌绿 `#07C160`、红色 `#FA5151` 保持不变；链接色改为 `#7D90A9`。结构、间距、字号与浅色版完全一致。

### 来源

- https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/light.less
- https://github.com/Tencent/weui/blob/master/src/style/base/theme/vars/dark.less
- https://github.com/Tencent/weui/blob/master/src/style/base/variable/color.less
- https://github.com/Tencent/weui/blob/master/src/style/base/variable/global.less
- https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-cell.less
- https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-button.less
- https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-dialog.less
- https://github.com/Tencent/weui/blob/master/src/style/base/variable/weui-tab.less
- https://github.com/Tencent/weui/blob/master/src/style/widget/weui-button/weui-btn_global.less
- https://github.com/Tencent/weui/blob/master/src/style/widget/weui-cell/weui-cells__group.less
- https://github.com/Tencent/weui/blob/master/src/style/widget/weui-tab/weui-tabbar.less
- https://github.com/Tencent/weui/blob/master/src/style/widget/weui-tab/weui-navbar.less
- https://github.com/Tencent/weui/blob/master/src/style/widget/weui-tips/weui-dialog.less
- https://github.com/Tencent/weui/blob/master/src/style/widget/weui-searchbar/weui-searchbar.less
- https://github.com/Tencent/weui/blob/master/src/style/widget/weui-panel/weui-panel.less
- https://github.com/Tencent/weui/blob/master/src/style/widget/weui-page/weui-article.less
