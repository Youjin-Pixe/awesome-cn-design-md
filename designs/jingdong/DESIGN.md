# 京东 DESIGN.md

> 京东红主导，价格与履约信息高对比的货架式界面

> 目录：`designs/jingdong/` · 分类：电商与本地生活

## 1. Visual Theme & Atmosphere

京东是典型的货架式电商界面：信息密度极高，商品图、价格、促销标签、履约时效、评价数全部塞进一个卡片里。为了让用户在噪声中仍能读到关键信息，它把颜色预算几乎全给了价格与促销——京东红 #FA2C19 既是品牌色也是价格色、必填标记色、危险色，四个语义压在一个值上，靠尺寸和位置而非色相区分用途。

色彩策略以「红 + 白 + 三级灰」为骨架。标题 #1A1A1A、副标题 #666666、次内容 #808080、禁用 #CCCCCC，四级灰阶之间跨度均匀，适合高密度排版。辅助色 help #F5F5F5 承担所有填充块与搜索框底色。状态色里只有 success #26BF26、warning #FF9E0D、info #496AF2 三个独立色，danger 直接复用 #FA2C19。

形态语言是「圆润胶囊 + 锐利容器」的混合。按钮圆角 25px（接近胶囊）、搜索框圆角 16px、弹层 20px，极具亲和力；但单元格圆角只有 6px、数字输入框 4px，商品卡片与价格区基本是直角，保证货架的整齐感。字阶只暴露 10/12/14/16/18 五级，加上价格专用的大号 24px 与中号 16px。

层级机制靠「阴影 + 渐变」双引擎。单元格与导航栏共用极淡的 0px 1px 7px rgba(237,238,241,1)，菜单栏用 0 2px 12px rgba(89,89,89,0.12) 制造明确浮起，搜索框只有 0 0 8px rgba(0,0,0,0.04) 的微阴影。按钮与通知条则用 135deg 渐变（#FA2C19 → #FA6419）制造体积感，这是京东最显著的视觉签名。

深色模式有官方 token：背景 #131313、二级容器 #1B1B1B、三级 #141414、四级容器 #323233、五级 #646566，深色下的主色被替换为 #F2270C（dark-color2），比浅色的 #FA2C19 更饱和更亮，保证在黑底上不塌陷。整体策略是「黑底 + 提亮红 + 白字」，阴影在深色下基本失效，改用 #323233 容器色区分层级。

**关键词：** 京东红 / 货架式密度 / 渐变按钮 / 胶囊圆角 / 价格视觉 / 淡阴影分层 / 履约信息 / 高对比

**情绪：** 高效 / 促销 / 可信 / 密集 / 利落

**信息密度：** 极高：商品列表卡片高度约 120~140px，一屏可容纳 4~5 个商品卡片；首页首屏通常包含 1 个 32px 搜索栏 + 1 个 48px 导航栏 + 1 组金刚区宫格（4~5 列）+ 2~3 张促销横幅 + 1~2 个商品卡片。

**设计哲学：**

- 红色是货币的颜色：#FA2C19 同时承担品牌、价格、必填、危险四重语义，任何新增的红色元素都必须先确认属于这四类之一。
- 价格永远是视觉第一落点：大号价格整数 24px、小数 18px、货币符号 18px（medium 档 16/14/14），字号是普通正文的 1.7 倍。
- 按钮即胶囊：默认圆角 25px，高度 38px（small 28px / mini 24px / large 48px），圆润形态与直角货架形成张力。
- 渐变制造体积：主操作与通知条一律 linear-gradient(135deg, #FA2C19 0%, #FA6419 100%)，纯色按钮只留给次要与禁用。
- 阴影要淡到几乎看不见：单元格与导航栏阴影的 alpha 只有 0.04~0.06，只做「纸张边缘」而非浮起。
- 信息靠字号和灰阶分主次，不靠边框：单元格之间只用 1px solid #F5F6F7 分割线，颜色比辅助色还淡。

**Key Characteristics:**

- 主色 #FA2C19（--nut-primary-color），渐变终点 #FA6419（--nut-primary-color-end），深色下主色换为 #F2270C。
- 四级灰阶：标题 #1A1A1A / 副标题 #666666 / 次内容 #808080 / 禁用 #CCCCCC；另有 #909CA4 用于分组标题与分割线文字。
- 五级字阶 10/12/14/16/18px，基础字号 14px（font-size-base），全局行高 1.5。
- 价格三档：大号整数 24px / 小数 18px / 符号 18px；中号 16/14/14；小号 12/10/10。
- 按钮圆角 25px，默认高度 38px、small 28px、mini 24px、large 48px，默认内边距 0 18px。
- 单元格圆角 6px、内边距 13px 16px、行高 20px；大号单元格内边距 15px 16px。
- 搜索框输入区高 32px、圆角 16px、背景 #F7F7F7、阴影 0 0 8px rgba(0,0,0,0.04)、左侧内边距 13px。
- 导航栏高 44px、内边距 0 16px、阴影 0px 1px 7px rgba(237,238,241,1)；标签栏高 50px、文字 10px。
- 菜单栏行高 48px、阴影 0 2px 12px rgba(89,89,89,0.12)，是全站唯一明显浮起的元素。

## 2. Color Palette & Roles

全部色值取自京东官方开源组件库 NutUI（jd-opensource/nutui，v4 分支）的 src/packages/styles/variables.scss，该文件为官方默认主题（京东 APP 10.0 主题），同时包含深色模式 token（$dark-background 系列与 $dark-color2）。组件级数值来自同文件中的 button / cell / searchbar / navbar / tabbar / menu / popup / toast 等变量块。未引入任何第三方色板站数据。

### 品牌与功能色

主色与渐变终点构成京东最核心的视觉签名，四个语义（品牌/价格/必填/危险）共用 #FA2C19。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| primary | `#FA2C19` | 品牌主色 / 主按钮 / 价格 / 选中态 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| primary-end | `#FA6419` | 主色渐变终点（135deg 方向） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| required | `#FA2C19` | 表单必填星号与错误提示（与主色同值） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| info | `#496AF2` | 信息态按钮与通知条渐变端色 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| success | `#26BF26` | 成功态按钮渐变起始色 / 履约达成 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| warning | `#FF9E0D` | 警告态按钮渐变起始色 / 库存紧张 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

### 文字与线条

四级灰阶 + 一档 #909CA4 专门给分组标题与分割线文字。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| title | `#1A1A1A` | 标题与主要文字（比纯黑更柔和） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| title-2 | `#666666` | 副标题 / 单元格默认文字色 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| text | `#808080` | 次要内容文字 / 说明文案 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| disable | `#CCCCCC` | 禁用文字 / 单元格描述 / 未选图标 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| cell-group-title | `#909CA4` | 分组标题 / 分割线文字 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| cell-after-border | `#F5F6F7` | 单元格底部分割线（比 help 更淡） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| black | `#000000` | 纯黑文字 / 搜索栏右侧外部图标 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| white | `#FFFFFF` | 容器背景 / 实底上文字 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

### 背景与表面

只有三级：容器白、辅助灰、搜索框专用灰。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| help | `#F5F5F5` | 辅助填充背景 / 标签底 / 数字输入框底 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| searchbar-input | `#F7F7F7` | 搜索框输入区背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| uploader | `#F7F8FA` | 上传区域背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| key-active | `#EBEDF0` | 数字键盘按键按压背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| numberkeyboard | `#F2F3F5` | 数字键盘面板背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| tabbar-border | `#EEEEEE` | 标签栏上下边框 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

### 深色模式

官方在 variables.scss 中以 $dark-* 系列暴露完整深色 token，共 7 级背景 + 4 级文字。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| dark-background | `#131313` | 深色模式页面背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-background-2 | `#1B1B1B` | 深色模式二级背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-background-3 | `#141414` | 深色模式三级背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-background-4 | `#323233` | 深色模式容器（卡片）背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-background-5 | `#646566` | 深色模式高亮块 / 次级控件 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-background-6 | `#380E08` | 深色模式主色浅底（红底深色） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-background-7 | `#707070` | 深色模式弱化元素 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-color-2 | `#F2270C` | 深色模式主色（比浅色更饱和） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-color-3 | `rgba(232,230,227,0.8)` | 深色模式次级文字 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| dark-calendar-choose | `rgba(227,227,227,0.2)` | 深色模式日历选中底色 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

### 状态与交互专用色

这些色只在特定组件中出现，不要挪作通用语义色。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| danger | `#FA2C19` | 危险态按钮（与主色同值） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| toast-bg | `rgba(0,0,0,0.8)` | Toast 内层背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| overlay | `rgba(0,0,0,0.7)` | 弹层遮罩背景 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| switch-close | `#EBEBEB` | Switch 关闭态轨道色 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| sku-buy | `#FFC30D` | SKU「立即购买」按钮渐变中段色 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| address-del | `#E1251B` | 地址列表删除按钮色 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| address-set | `#F5A623` | 地址列表设为默认按钮色 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

### 深色模式（Dark Mode）

NutUI 官方在 variables.scss 中提供完整的 $dark-background / $dark-color 系列 token，深色不是推导而是官方定义值。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| primary | `#FA2C19` | `#F2270C` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| page-background | `#FFFFFF` | `#131313` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| container | `#FFFFFF` | `#323233` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| secondary-background | `#F5F5F5` | `#1B1B1B` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| title-text | `#1A1A1A` | `#FFFFFF` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| subtitle-text | `#666666` | `rgba(232,230,227,0.8)` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| secondary-text | `#808080` | `#707070` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| primary-tint | `#FFF1EF` | `#380E08` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| elevated-block | `#F7F7F7` | `#646566` | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

## 3. Typography Rules

### 字体族

```css
font-family: PingFang SC, Microsoft YaHei, Helvetica, Hiragino Sans GB, SimSun, sans-serif;
```

官方字体栈（$font-family / --nut-font-family）以 PingFang SC 打头，iOS 与 HarmonyOS 直接命中苹方；Android 走 Microsoft YaHei（第三方 ROM 通常映射到思源黑体），最后兜底 SimSun 与 sans-serif。栈中不含 Web Font，无需处理加载与 FOUT。官方未提供数字专用字体栈，但价格组件（Price）通过 $price-big-size 24px / $price-decimal-big-size 18px / $price-symbol-big-size 18px 的三段字号实现「整数大、小数小、符号小」的视觉层级，金额建议同时开启 font-variant-numeric: tabular-nums。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| font-size-0 | 10px | 需人工复核 | initial | 标签栏文字（tabbar-item-text-font-size 明确为 font-size-0，行高 initial）、价格小号符号与小数 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| font-size-1 | 12px | 需人工复核 | 需人工复核 | font-size-small：辅助说明、单元格标题描述、价格小号整数 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| font-size-2 | 14px | 需人工复核 | 需人工复核 | font-size-base：常规正文、单元格标题、按钮默认字号、导航栏标题 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| font-size-3 | 16px | 需人工复核 | 需人工复核 | font-size-large：大号单元格标题、侧边导航项、Picker 标题、价格中号整数 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| font-size-4 | 18px | 需人工复核 | 需人工复核 | 标题 / 地址栏标题 / 日历标题 / 价格大号符号与小数 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| line-height-base | 14px | 需人工复核 | 1.5 | 全局基础行高，作用于所有未单独指定行高的文本 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| cell-title | 14px | 需人工复核 | 20px | 单元格标题（cell-title-font + cell-line-height 明确配对） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| cell-large-title | 16px | 需人工复核 | 需人工复核 | 大号单元格标题，配 cell-large-padding 15px 16px | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| price-big | 24px | 需人工复核 | 需人工复核 | 大号价格整数部分，配符号 18px / 小数 18px | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| price-medium | 16px | 需人工复核 | 需人工复核 | 中号价格整数部分，配符号 14px / 小数 14px | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| button-small | 12px | 需人工复核 | 26px | small 按钮文字，配 button-small-height 28px / line-height 26px | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| button-default | 14px | 需人工复核 | 36px | 默认按钮文字，配 button-default-height 38px / line-height 36px | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| button-large | 14px | 需人工复核 | 46px | large 按钮文字，配 button-large-height 48px / line-height 46px | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| numberkeyboard-key | 28px | 需人工复核 | 1.5 | 数字键盘按键数字（全站最大字号），配 key-height 48px / border-radius 8px | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| sku-spec-title | 13px | bold | 需人工复核 | SKU 规格分组标题（官方明确 font-weight: bold） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

### 排版原则

- 正文基准 14px（font-size-base），行高 1.5；任何长文本都回到这一级，不要因为「想更清楚」而升到 16px。
- 价格是唯一的字号特权：大号 24px、中号 16px、小号 12px 三档，整数部分永远比符号和小数大 4~6px。
- 按钮字号跟着尺寸走而不是跟着语义走：mini/small 用 12px，default/large 都用 14px，large 靠高度（48px）而非字号体现层级。
- 字重克制到极致：官方只暴露 $font-weight-bold = 400（即「bold」实际是常规粗细），层级完全靠字号与灰阶，个别组件（SKU 标题、地址标签）才用真正的 bold。
- 单元格标题固定 14px / 20px 行高，这是全站唯一被官方成对定义的字号-行高组合，列表类页面一律对齐它。
- 禁用文字统一 #CCCCCC，不用字号缩小表达弱化。

## 4. Component Stylings

### 按钮 Button

胶囊 25px 圆角 + 135deg 渐变，是京东最显著的视觉签名。

| 状态 | 表现 |
|---|---|
| default（次要） | background #FFFFFF，border 1px solid rgba(204,204,204,1)，color rgba(102,102,102,1)，height 38px，line-height 36px，padding 0 18px，font-size 14px，border-radius 25px |
| primary | background linear-gradient(135deg, #FA2C19 0%, #FA2C19 100%)（官方默认两端同色），border 1px solid #FA2C19，color #FFFFFF |
| info | background linear-gradient(315deg, rgba(73,143,242,1) 0%, rgba(73,101,242,1) 100%)，border 1px solid rgba(73,106,242,1)，color #FFFFFF |
| success | background linear-gradient(135deg, #26BF26 0%, #27C530 45%, #28CF3F 83%, #29D446 100%)，border 1px solid rgba(38,191,38,1) |
| warning | background linear-gradient(135deg, #FF9E0D 0%, #FFA70D 45%, #FFB60D 83%, #FFBE0D 100%)，border 1px solid rgba(255,158,13,1) |
| danger | background rgba(250,44,25,1)（纯色，非渐变），border 1px solid rgba(250,44,25,1)，color #FFFFFF |
| plain | background #FFFFFF，文字与边框取对应语义色，用于次级促销入口 |
| hover | 官方未公开 hover 态，需人工复核 |
| active | 官方未公开独立 active 背景色，需人工复核 |
| disabled | opacity 0.68（button-disabled-opacity 官方值），不是常见的 0.4 |
| size-mini | height 24px，padding 0 12px，font-size 12px，line-height 1.2 |
| size-small | height 28px，padding 0 12px，font-size 12px，line-height 26px |
| size-default | height 38px，padding 0 18px，font-size 14px，line-height 36px |
| size-large | height 48px，font-size 14px，line-height 46px |
| size-block | width 100%，height 48px，line-height 46px |

```css
.nut-button {
  box-sizing: border-box;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  height: 38px;            /* $button-default-height */
  padding: 0 18px;          /* $button-default-padding */
  font-size: 14px;          /* $button-default-font-size = font-size-2 */
  line-height: 36px;        /* $button-default-line-height */
  border-width: 1px;        /* $button-border-width */
  border-style: solid;
  border-radius: 25px;      /* $button-border-radius */
  cursor: pointer;
  /* 次要按钮 */
  background: #FFFFFF;
  border-color: rgba(204, 204, 204, 1);
  color: rgba(102, 102, 102, 1);
}
.nut-button--primary {
  background: linear-gradient(135deg, #FA2C19 0%, #FA2C19 100%);
  border-color: #FA2C19;
  color: #FFFFFF;
}
.nut-button--info {
  background: linear-gradient(315deg, rgba(73,143,242,1) 0%, rgba(73,101,242,1) 100%);
  border-color: rgba(73, 106, 242, 1);
  color: #FFFFFF;
}
.nut-button--success {
  background: linear-gradient(135deg, rgba(38,191,38,1) 0%, rgba(39,197,48,1) 45%, rgba(40,207,63,1) 83%, rgba(41,212,70,1) 100%);
  border-color: rgba(38, 191, 38, 1);
  color: #FFFFFF;
}
.nut-button--warning {
  background: linear-gradient(135deg, rgba(255,158,13,1) 0%, rgba(255,167,13,1) 45%, rgba(255,182,13,1) 83%, rgba(255,190,13,1) 100%);
  border-color: rgba(255, 158, 13, 1);
  color: #FFFFFF;
}
.nut-button--danger {
  background: rgba(250, 44, 25, 1);
  border-color: rgba(250, 44, 25, 1);
  color: #FFFFFF;
}
.nut-button--plain { background: #FFFFFF; }
.nut-button--disabled { opacity: 0.68; cursor: not-allowed; }
.nut-button--mini  { height: 24px; padding: 0 12px; font-size: 12px; line-height: 1.2; }
.nut-button--small { height: 28px; padding: 0 12px; font-size: 12px; line-height: 26px; }
.nut-button--large { height: 48px; font-size: 14px; line-height: 46px; }
.nut-button--block { display: block; width: 100%; height: 48px; line-height: 46px; }
```

**HTML 结构：**

```html
<div class="nut-button-area" role="group" aria-label="商品购买操作">
  <button type="button" class="nut-button nut-button--primary nut-button--large">
    立即购买
  </button>
  <button type="button" class="nut-button nut-button--plain nut-button--large">
    加入购物车
  </button>
  <button type="button" class="nut-button">查看全部</button>
  <button type="button" class="nut-button nut-button--small">领券</button>
  <button type="button" class="nut-button nut-button--mini">收藏</button>
  <button type="button" class="nut-button nut-button--danger">删除订单</button>
  <button type="button" class="nut-button nut-button--primary nut-button--disabled"
          disabled aria-disabled="true">
    已售罄
  </button>
  <button type="button" class="nut-button nut-button--primary nut-button--loading"
          aria-busy="true" aria-live="polite">
    <span class="nut-loading" aria-hidden="true"></span>
    <span class="nut-button__label">正在提交订单</span>
  </button>
</div>
```

**React：**

```jsx
const btnCss = `
.nut-button{
  box-sizing:border-box; display:inline-flex;
  align-items:center; justify-content:center;
  height:var(--nut-button-default-height, 38px);
  padding:var(--nut-button-default-padding, 0 18px);
  font-size:var(--nut-font-size-2);
  line-height:var(--nut-button-default-line-height, 36px);
  border:var(--nut-button-border-width, 1px) solid var(--nut-disable-color);
  border-radius:var(--nut-button-border-radius, 25px);
  background:var(--nut-white);
  color:var(--nut-title-color2);
  cursor:pointer;
}
.nut-button--primary{
  background:linear-gradient(135deg, var(--nut-primary-color) 0%, var(--nut-primary-color-end) 100%);
  border-color:var(--nut-primary-color);
  color:var(--nut-white);
}
.nut-button--danger{
  background:var(--nut-danger-color);
  border-color:var(--nut-danger-color);
  color:var(--nut-white);
}
.nut-button--mini{ height:var(--nut-button-mini-height, 24px); padding:0 12px; }
.nut-button--small{ height:var(--nut-button-small-height, 28px); padding:0 12px; }
.nut-button--large{ height:var(--nut-button-large-height, 48px); }
.nut-button--block{ display:block; width:100%; }
.nut-button--disabled{ opacity:var(--nut-button-disabled-opacity, .68); cursor:not-allowed; }
.nut-button--loading{ pointer-events:none; }
.nut-loading{ display:inline-block; width:1em; height:1em; margin-right:4px; }
`;

export function NutButton({
  type = 'default', size = 'default', block = false,
  loading = false, disabled = false, children, onClick, ...rest
}) {
  const cls = [
    'nut-button', `nut-button--${type}`,
    size !== 'default' && `nut-button--${size}`,
    block && 'nut-button--block',
    loading && 'nut-button--loading',
    disabled && 'nut-button--disabled',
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
        {loading && <span className="nut-loading" aria-hidden="true" />}
        <span className="nut-button__label">{children}</span>
      </button>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  type: { type: String, default: 'default' },
  size: { type: String, default: 'default' },
  block: { type: Boolean, default: false },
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
    class="nut-button"
    :class="[
      `nut-button--${type}`,
      size !== 'default' && `nut-button--${size}`,
      block && 'nut-button--block',
      loading && 'nut-button--loading',
      disabled && 'nut-button--disabled'
    ]"
    :disabled="disabled || loading"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    @click="onClick"
  >
    <span v-if="loading" class="nut-loading" aria-hidden="true"></span>
    <span class="nut-button__label"><slot>立即购买</slot></span>
  </button>
</template>

<style scoped>
.nut-button{
  box-sizing:border-box; display:inline-flex;
  align-items:center; justify-content:center;
  height:var(--nut-button-default-height, 38px);
  padding:var(--nut-button-default-padding, 0 18px);
  font-size:var(--nut-font-size-2);
  line-height:var(--nut-button-default-line-height, 36px);
  border:var(--nut-button-border-width, 1px) solid var(--nut-disable-color);
  border-radius:var(--nut-button-border-radius, 25px);
  background:var(--nut-white);
  color:var(--nut-title-color2);
  cursor:pointer;
}
.nut-button--primary{
  background:linear-gradient(135deg, var(--nut-primary-color) 0%, var(--nut-primary-color-end) 100%);
  border-color:var(--nut-primary-color);
  color:var(--nut-white);
}
.nut-button--danger{
  background:var(--nut-danger-color);
  border-color:var(--nut-danger-color);
  color:var(--nut-white);
}
.nut-button--mini{ height:var(--nut-button-mini-height, 24px); padding:0 12px; }
.nut-button--small{ height:var(--nut-button-small-height, 28px); padding:0 12px; }
.nut-button--large{ height:var(--nut-button-large-height, 48px); }
.nut-button--block{ display:block; width:100%; }
.nut-button--disabled{ opacity:var(--nut-button-disabled-opacity, .68); cursor:not-allowed; }
.nut-button--loading{ pointer-events:none; }
.nut-loading{ display:inline-block; width:1em; height:1em; margin-right:4px; }
</style>
```

- disabled 不透明度是 0.68 而不是常见的 0.4，这是京东与其他设计系统最容易被忽略的差异。
- 主按钮渐变默认两端同为 #FA2C19；需要更有体积感时改用 linear-gradient(135deg, #FA2C19 0%, #FA6419 100%)（$primary-color-end）。
- danger 是唯一用纯色而非渐变的语义按钮。
- 次要按钮边框 rgba(204,204,204,1) 与禁用文字色 #CCCCCC 同值，注意不要把它误当禁用态。
- border-width 固定 1px，高度与 line-height 差 2px 正是为 1px 上下边框留的。

### 单元格 Cell

货架式界面的基础容器：6px 圆角、13px 16px 内边距、20px 行高、淡阴影。

| 状态 | 表现 |
|---|---|
| default | background #FFFFFF，border-radius 6px，padding 13px 16px，标题 14px / line-height 20px 色 #1A1A1A（或 $title-color2 #666666），描述 12px 色 #CCCCCC，box-shadow 0px 1px 7px 0px rgba(237,238,241,1) |
| large | padding 15px 16px，标题 16px（cell-large-title-font = font-size-large），描述 14px |
| divider | 底部 1px solid #F5F6F7（cell-after-border-bottom），right 偏移 16px，视觉上比 help #F5F5F5 更淡 |
| arrow | 右侧箭头距内容 16px（cell-after-right），颜色取 $title-color2 #666666 |
| disabled | 官方未公开 cell 的 disabled 透明度，需人工复核；可参考 button 的 0.68 |
| hover / active | 官方未公开，需人工复核 |

```css
.nut-cell {
  position: relative;
  display: flex;
  align-items: center;
  padding: 13px 16px;              /* $cell-padding */
  background: #FFFFFF;              /* $cell-background */
  border-radius: 6px;               /* $cell-border-radius */
  color: #666666;                   /* $cell-color = $title-color2 */
  box-shadow: 0px 1px 7px 0px rgba(237, 238, 241, 1); /* $cell-box-shadow */
}
.nut-cell::after {
  content: '';
  position: absolute;
  left: 16px; right: 16px; bottom: 0;
  border-bottom: 1px solid #F5F6F7;  /* $cell-after-border-bottom */
}
.nut-cell__title { font-size: 14px; line-height: 20px; color: #1A1A1A; }
.nut-cell__desc  { font-size: 12px; color: #CCCCCC; }
.nut-cell--large { padding: 15px 16px; }
.nut-cell--large .nut-cell__title { font-size: 16px; }
.nut-cell--large .nut-cell__desc  { font-size: 14px; }
.nut-cell__icon { margin: 0 4px 0 0; }
```

**HTML 结构：**

```html
<section class="nut-cell-group" aria-label="收货信息">
  <div class="nut-cell-group__title">收货信息</div>
  <div class="nut-cell" role="listitem">
    <div class="nut-cell__icon" aria-hidden="true"></div>
    <div class="nut-cell__main">
      <div class="nut-cell__title">张小明　138****0000</div>
      <div class="nut-cell__desc">北京市朝阳区酒仙桥路 4 号，京东大厦 6 层</div>
    </div>
    <div class="nut-cell__extra" aria-hidden="true">›</div>
  </div>
  <div class="nut-cell nut-cell--large" role="listitem">
    <div class="nut-cell__main">
      <div class="nut-cell__title">配送方式</div>
      <div class="nut-cell__desc">京东物流，预计明天 12:00 前送达</div>
    </div>
    <div class="nut-cell__extra">修改</div>
  </div>
  <div class="nut-cell nut-cell--disabled" role="listitem" aria-disabled="true">
    <div class="nut-cell__main">
      <div class="nut-cell__title">发票抬头</div>
      <div class="nut-cell__desc">下单后不可修改</div>
    </div>
  </div>
</section>
```

**React：**

```jsx
const cellCss = `
.nut-cell{
  position:relative; display:flex; align-items:center;
  padding:var(--nut-cell-padding, 13px 16px);
  background:var(--nut-white);
  border-radius:var(--nut-cell-border-radius, 6px);
  color:var(--nut-title-color2);
  box-shadow:var(--nut-cell-box-shadow, none);
}
.nut-cell::after{
  content:''; position:absolute; left:16px; right:16px; bottom:0;
  border-bottom:var(--nut-cell-after-border-bottom, 1px solid var(--nut-cell-after-border-color));
}
.nut-cell__main{ flex:auto; min-width:0; }
.nut-cell__title{
  font-size:var(--nut-font-size-2);
  line-height:var(--nut-cell-line-height, 20px);
  color:var(--nut-title-color);
}
.nut-cell__desc{
  font-size:var(--nut-font-size-1);
  color:var(--nut-disable-color);
}
.nut-cell__extra{
  flex:none; margin-left:16px; color:var(--nut-title-color2);
}
.nut-cell--large{ padding:var(--nut-cell-large-padding, 15px 16px); }
.nut-cell--large .nut-cell__title{ font-size:var(--nut-font-size-3); }
.nut-cell--disabled{ cursor:not-allowed; }
.nut-cell--disabled .nut-cell__main{ opacity:var(--nut-button-disabled-opacity, .68); }
.nut-cell--loading .nut-cell__main{ opacity:var(--nut-button-disabled-opacity, .68); }
`;

export function NutCell({
  title, desc = '', extra = '', large = false,
  loading = false, disabled = false, onClick
}) {
  const cls = [
    'nut-cell',
    large && 'nut-cell--large',
    loading && 'nut-cell--loading',
    disabled && 'nut-cell--disabled',
  ].filter(Boolean).join(' ');

  return (
    <>
      <style>{cellCss}</style>
      <div
        className={cls}
        role="listitem"
        aria-busy={loading || undefined}
        aria-disabled={disabled || undefined}
        onClick={disabled || loading ? undefined : onClick}
      >
        <div className="nut-cell__main">
          <div className="nut-cell__title">{title}</div>
          {desc && <div className="nut-cell__desc">{desc}</div>}
        </div>
        {extra && <div className="nut-cell__extra">{extra}</div>}
      </div>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  title: { type: String, default: '' },
  desc: { type: String, default: '' },
  extra: { type: String, default: '' },
  large: { type: Boolean, default: false },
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
  <div
    class="nut-cell"
    :class="{
      'nut-cell--large': large,
      'nut-cell--loading': loading,
      'nut-cell--disabled': disabled
    }"
    role="listitem"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    @click="onClick"
  >
    <div class="nut-cell__main">
      <div class="nut-cell__title">{{ title }}</div>
      <div v-if="desc" class="nut-cell__desc">{{ desc }}</div>
    </div>
    <div v-if="extra" class="nut-cell__extra">{{ extra }}</div>
  </div>
</template>

<style scoped>
.nut-cell{
  position:relative; display:flex; align-items:center;
  padding:var(--nut-cell-padding, 13px 16px);
  background:var(--nut-white);
  border-radius:var(--nut-cell-border-radius, 6px);
  color:var(--nut-title-color2);
  box-shadow:var(--nut-cell-box-shadow, none);
}
.nut-cell::after{
  content:''; position:absolute; left:16px; right:16px; bottom:0;
  border-bottom:var(--nut-cell-after-border-bottom, 1px solid var(--nut-cell-after-border-color));
}
.nut-cell__main{ flex:auto; min-width:0; }
.nut-cell__title{
  font-size:var(--nut-font-size-2);
  line-height:var(--nut-cell-line-height, 20px);
  color:var(--nut-title-color);
}
.nut-cell__desc{
  font-size:var(--nut-font-size-1);
  color:var(--nut-disable-color);
}
.nut-cell__extra{
  flex:none; margin-left:16px; color:var(--nut-title-color2);
}
.nut-cell--large{ padding:var(--nut-cell-large-padding, 15px 16px); }
.nut-cell--large .nut-cell__title{ font-size:var(--nut-font-size-3); }
.nut-cell--disabled{ cursor:not-allowed; }
.nut-cell--disabled .nut-cell__main{ opacity:var(--nut-button-disabled-opacity, .68); }
.nut-cell--loading .nut-cell__main{ opacity:var(--nut-button-disabled-opacity, .68); }
</style>
```

- 描述文字色用 #CCCCCC（$cell-desc-color = $disable-color），不是 #808080，这是京东列表的典型观感。
- 单元格默认文字色是 #666666 而非 #1A1A1A，标题色需业务侧显式指定 $title-color。
- 左侧图标右外边距 0 4px 0 0，图标默认 20×20px。
- 阴影 rgba(237,238,241,1) 是不透明的极浅蓝灰，在白底上只产生「纸张边缘」效果。
- CellGroup 标题 padding 0 10px、色 #909CA4、font-size 14px、line-height 20px。

### 搜索栏 SearchBar

京东首页的固定头部：32px 高胶囊输入框 + 极淡阴影。

| 状态 | 表现 |
|---|---|
| default | 外层 background #FFFFFF，padding 9px 16px，width 100%；输入区 height 32px，background #F7F7F7，border-radius 16px，padding 0 0 0 13px，box-shadow 0 0 8px 0 rgba(0,0,0,0.04) |
| placeholder | color inherit（官方未指定 placeholder 色，需由业务侧设定，推荐 #808080），font-size 14px |
| focus | 官方未公开 focus 态样式，需人工复核 |
| right-out | 输入框外右侧图标色 #000000（searchbar-right-out-color = $black） |
| disabled | 官方未公开，需人工复核 |

```css
.nut-searchbar {
  display: flex;
  align-items: center;
  width: 100%;
  padding: 9px 16px;               /* $searchbar-padding */
  background: #FFFFFF;              /* $searchbar-background */
}
.nut-searchbar__input {
  flex: 1;
  height: 32px;                     /* $searchbar-input-height */
  padding: 0 0 0 13px;              /* $searchbar-input-padding */
  background: #F7F7F7;              /* $searchbar-input-background */
  border-radius: 16px;              /* $searchbar-input-border-radius */
  box-shadow: 0 0 8px 0 rgba(0, 0, 0, 0.04); /* $searchbar-input-box-shadow */
  font-size: 14px;
}
.nut-searchbar__right-out { color: #000000; }
```

**HTML 结构：**

```html
<form class="nut-searchbar" role="search" onsubmit="return false">
  <label class="nut-searchbar__label" for="jd-search">搜索商品</label>
  <input id="jd-search" class="nut-searchbar__input" type="search"
         placeholder="搜索商品、品牌、店铺"
         aria-describedby="jd-search-hint" autocomplete="off">
  <span class="nut-searchbar__right-out" role="button" aria-label="拍照搜索"></span>
  <span id="jd-search-hint" class="nut-searchbar__hint">支持商品名、品牌、店铺与条码</span>
</form>
```

- 输入区圆角 16px 正好是高度 32px 的一半，构成完整胶囊。
- 左侧内边距 13px 比常规 12px 多 1px，是为了与右侧图标视觉平衡。
- 阴影 0 0 8px rgba(0,0,0,0.04) 是全站最淡的阴影，仅用于让 #F7F7F7 在白底上略微浮起。
- 搜索栏整体高度 = 9px + 32px + 9px = 50px，与标签栏高度一致。

### 导航栏 NavBar

44px 固定高，标题区限宽 100px，阴影与单元格一致。

| 状态 | 表现 |
|---|---|
| default | height 44px，padding 0 16px，background #FFFFFF，box-shadow 0px 1px 7px 0px rgba(237,238,241,1)，图标与文字色 #666666（navbar-color = $title-color2） |
| title | font-size 14px（navbar-title-font = font-size-2），font-weight 0（官方原值，浏览器回退为 normal），color #666666，width 100px，图标左外边距 13px |
| transparent | 由业务侧覆盖 --nut-navbar-background 为 transparent，官方未提供专门状态，需人工复核 |
| hover / active | 官方未公开，需人工复核 |

```css
.nut-navbar {
  display: flex;
  align-items: center;
  height: 44px;                     /* $navbar-height */
  padding: 0 16px;                  /* $navbar-padding */
  background: #FFFFFF;              /* $navbar-background */
  box-shadow: 0px 1px 7px 0px rgba(237, 238, 241, 1); /* $navbar-box-shadow */
  color: #666666;                   /* $navbar-color */
}
.nut-navbar__title {
  width: 100px;                      /* $navbar-title-width */
  font-size: 14px;                   /* $navbar-title-font */
  font-weight: 0;                    /* $navbar-title-font-weight（官方原值） */
  color: #666666;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.nut-navbar__title-icon { margin: 0 0 0 13px; }
```

**HTML 结构：**

```html
<header class="nut-navbar" role="banner">
  <div class="nut-navbar__left">
    <a class="nut-navbar__back" href="/category" aria-label="返回分类页">‹</a>
  </div>
  <h1 class="nut-navbar__title">商品详情</h1>
  <div class="nut-navbar__right">
    <button type="button" class="nut-navbar__action" aria-label="分享商品">分享</button>
    <button type="button" class="nut-navbar__action" aria-label="更多操作">···</button>
  </div>
</header>
```

- 标题宽度被硬性限制为 100px，超长必须截断，这是京东导航栏与其他系统最大的差异。
- font-weight 官方值为 0（无效值，浏览器回退为 normal），不要误以为标题加粗。
- 导航栏图标与文字用 #666666 而非 #1A1A1A，与单元格默认色保持一致。
- 阴影与 Cell 完全相同，保证导航栏与列表在同一视觉平面上。

### 标签栏 TabBar

50px 高，10px 文字，激活态与未激活态官方都指向主色。

| 状态 | 表现 |
|---|---|
| default | height 50px，border-top 1px solid #EEEEEE，border-bottom 1px solid #EEEEEE，box-shadow none，文字 font-size 10px、line-height initial |
| active | color #FA2C19（$tabbar-active-color = $primary-color） |
| unactive | color #FA2C19（$tabbar-unactive-color 官方同样等于 $primary-color），实际实现需业务侧覆盖为 #808080 或 #666666 |
| word-margin | 图标与文字间距 margin-top auto，文字贴底对齐 |

```css
.nut-tabbar {
  display: flex;
  height: 50px;                     /* $tabbar-height */
  background: #FFFFFF;
  border-top: 1px solid #EEEEEE;   /* $tabbar-border-top */
  border-bottom: 1px solid #EEEEEE;/* $tabbar-border-bottom */
  box-shadow: none;                 /* $tabbar-box-shadow */
}
.nut-tabbar-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #FA2C19;                   /* $tabbar-active-color */
  font-size: 10px;                  /* $tabbar-item-text-font-size */
  line-height: initial;
}
.nut-tabbar-item__word { margin-top: auto; }
.nut-tabbar-item--unactive { color: #808080; } /* 需业务侧覆盖，官方默认仍是主色 */
```

**HTML 结构：**

```html
<nav class="nut-tabbar" aria-label="主导航">
  <a class="nut-tabbar-item nut-tabbar-item--active" href="/home" aria-current="page">
    <span class="nut-tabbar-item__icon" aria-hidden="true"></span>
    <span class="nut-tabbar-item__word">首页</span>
  </a>
  <a class="nut-tabbar-item nut-tabbar-item--unactive" href="/category">
    <span class="nut-tabbar-item__icon" aria-hidden="true"></span>
    <span class="nut-tabbar-item__word">分类</span>
  </a>
  <a class="nut-tabbar-item nut-tabbar-item--unactive" href="/cart">
    <span class="nut-tabbar-item__icon" aria-hidden="true"></span>
    <span class="nut-tabbar-item__word">购物车</span>
  </a>
  <a class="nut-tabbar-item nut-tabbar-item--unactive" href="/mine">
    <span class="nut-tabbar-item__icon" aria-hidden="true"></span>
    <span class="nut-tabbar-item__word">我的</span>
  </a>
</nav>
```

- 官方 $tabbar-unactive-color 也等于 $primary-color，这是一个明显的默认值疏漏，实现时必须覆盖为 #808080。
- 标签栏没有阴影，只有上下 1px #EEEEEE 边框，与导航栏的淡阴影形成区分。
- 文字 10px 是全站最小字号，配 24px 图标时图标与文字比约 2.4:1。
- 文字用 margin-top auto 贴底，而不是居中，这保证了不同图标高度下文字基线一致。

### 价格 Price

京东最重要的信息单元：三段字号，整数最大。

| 状态 | 表现 |
|---|---|
| big | 整数 24px、小数 18px、货币符号 18px；颜色取 $primary-color #FA2C19 |
| medium | 整数 16px、小数 14px、货币符号 14px |
| small | 整数 12px、小数 10px、货币符号 10px |
| color | 官方未在 Price 变量块中定义颜色 token，实践上继承 $primary-color #FA2C19；需人工复核 |
| line-through（划线价） | 官方未公开，需人工复核；SKU 规格禁用态用 line-through（$sku-item-disable-line）可作为参考 |

```css
.nut-price { color: #FA2C19; font-variant-numeric: tabular-nums; }
.nut-price--big .nut-price__symbol  { font-size: 18px; }
.nut-price--big .nut-price__integer { font-size: 24px; }
.nut-price--big .nut-price__decimal { font-size: 18px; }
.nut-price--medium .nut-price__symbol  { font-size: 14px; }
.nut-price--medium .nut-price__integer { font-size: 16px; }
.nut-price--medium .nut-price__decimal { font-size: 14px; }
.nut-price--small .nut-price__symbol  { font-size: 10px; }
.nut-price--small .nut-price__integer { font-size: 12px; }
.nut-price--small .nut-price__decimal { font-size: 10px; }
```

**HTML 结构：**

```html
<div class="nut-price-group" aria-label="商品价格">
  <div class="nut-price nut-price--big" role="text"
       aria-label="当前价 1299 元 00 分">
    <span class="nut-price__symbol" aria-hidden="true">¥</span>
    <span class="nut-price__integer" aria-hidden="true">1299</span>
    <span class="nut-price__decimal" aria-hidden="true">.00</span>
  </div>
  <div class="nut-price nut-price--medium" role="text" aria-label="划线价 1599 元">
    <span class="nut-price__symbol" aria-hidden="true">¥</span>
    <span class="nut-price__integer" aria-hidden="true">1599</span>
    <span class="nut-price__decimal" aria-hidden="true">.00</span>
  </div>
  <div class="nut-price nut-price--small nut-price--line-through" role="text"
       aria-label="到手价 1199 元">
    <span class="nut-price__symbol" aria-hidden="true">¥</span>
    <span class="nut-price__integer" aria-hidden="true">1199</span>
    <span class="nut-price__decimal" aria-hidden="true">.00</span>
  </div>
  <span class="nut-price-tag">满 199 减 30</span>
</div>
```

**React：**

```jsx
const priceCss = `
.nut-price{
  color:var(--nut-primary-color);
  font-variant-numeric:tabular-nums;
  white-space:nowrap;
}
.nut-price__symbol{ font-size:var(--nut-price-symbol-small-size, 10px); }
.nut-price__integer{ font-size:var(--nut-price-small-size, 12px); }
.nut-price__decimal{ font-size:var(--nut-price-decimal-small-size, 10px); }
.nut-price--medium .nut-price__symbol{ font-size:var(--nut-price-symbol-medium-size, 14px); }
.nut-price--medium .nut-price__integer{ font-size:var(--nut-price-medium-size, 16px); }
.nut-price--medium .nut-price__decimal{ font-size:var(--nut-price-decimal-medium-size, 14px); }
.nut-price--big .nut-price__symbol{ font-size:var(--nut-price-symbol-big-size, 18px); }
.nut-price--big .nut-price__integer{ font-size:var(--nut-price-big-size, 24px); }
.nut-price--big .nut-price__decimal{ font-size:var(--nut-price-decimal-big-size, 18px); }
.nut-price--disabled{ color:var(--nut-disable-color); cursor:not-allowed; }
.nut-price--loading{ color:var(--nut-disable-color); }
`;

export function NutPrice({
  integer = '0', decimal = '00', symbol = '¥', size = 'medium',
  loading = false, disabled = false
}) {
  const cls = [
    'nut-price', `nut-price--${size}`,
    loading && 'nut-price--loading',
    disabled && 'nut-price--disabled',
  ].filter(Boolean).join(' ');
  const label = `${integer}.${decimal} 元`;

  return (
    <>
      <style>{priceCss}</style>
      <div
        className={cls}
        role="text"
        aria-label={`价格 ${label}`}
        aria-busy={loading || undefined}
        aria-disabled={disabled || undefined}
      >
        <span className="nut-price__symbol" aria-hidden="true">{symbol}</span>
        <span className="nut-price__integer" aria-hidden="true">{integer}</span>
        {decimal && <span className="nut-price__decimal" aria-hidden="true">.{decimal}</span>}
      </div>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
import { computed } from 'vue'
const props = withDefaults(defineProps({
  integer: { type: String, default: '0' },
  decimal: { type: String, default: '00' },
  symbol: { type: String, default: '¥' },
  size: { type: String, default: 'medium' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const label = computed(() => `${props.integer}.${props.decimal} 元`)
</script>

<template>
  <div
    class="nut-price"
    :class="[
      `nut-price--${size}`,
      loading && 'nut-price--loading',
      disabled && 'nut-price--disabled'
    ]"
    role="text"
    :aria-label="`价格 ${label}`"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
  >
    <span class="nut-price__symbol" aria-hidden="true">{{ symbol }}</span>
    <span class="nut-price__integer" aria-hidden="true">{{ integer }}</span>
    <span v-if="decimal" class="nut-price__decimal" aria-hidden="true">.{{ decimal }}</span>
  </div>
</template>

<style scoped>
.nut-price{
  color:var(--nut-primary-color);
  font-variant-numeric:tabular-nums;
  white-space:nowrap;
}
.nut-price__symbol{ font-size:var(--nut-price-symbol-small-size, 10px); }
.nut-price__integer{ font-size:var(--nut-price-small-size, 12px); }
.nut-price__decimal{ font-size:var(--nut-price-decimal-small-size, 10px); }
.nut-price--medium .nut-price__symbol{ font-size:var(--nut-price-symbol-medium-size, 14px); }
.nut-price--medium .nut-price__integer{ font-size:var(--nut-price-medium-size, 16px); }
.nut-price--medium .nut-price__decimal{ font-size:var(--nut-price-decimal-medium-size, 14px); }
.nut-price--big .nut-price__symbol{ font-size:var(--nut-price-symbol-big-size, 18px); }
.nut-price--big .nut-price__integer{ font-size:var(--nut-price-big-size, 24px); }
.nut-price--big .nut-price__decimal{ font-size:var(--nut-price-decimal-big-size, 18px); }
.nut-price--disabled{ color:var(--nut-disable-color); cursor:not-allowed; }
.nut-price--loading{ color:var(--nut-disable-color); }
</style>
```

- 三档价格通过整数/小数/符号的字号差实现层级，不要用颜色差或加粗来区分主次。
- 24px 是除数字键盘（28px）外全站最大字号，价格因此天然成为视觉第一落点。
- 划线价建议用 #808080 + line-through，字号对齐 small 档（12px/10px）。
- 列表里多价格并排时务必加 tabular-nums，避免数字宽度跳动。

### 弹层 Popup 与 Toast

20px 圆角弹层 + 12px 圆角黑色半透明 Toast。

| 状态 | 表现 |
|---|---|
| popup | border-radius 20px，关闭图标 margin 16px，遮罩 background rgba(0,0,0,0.7) |
| toast | 内层 background rgba(0,0,0,0.8)，border-radius 12px，padding 24px 30px，标题 16px、正文 14px，文字色 #FFFFFF |
| toast-cover | 带遮罩的 Toast 遮罩色 rgba(0,0,0,0)（完全透明） |
| notify | height 44px，padding 12px 0，font-size 14px，文字 #FFFFFF，背景 linear-gradient(135deg, #FA2C19 0%, #FA6419 100%) |

```css
.nut-popup {
  border-radius: 20px;                /* $popup-border-radius */
  background: #FFFFFF;
}
.nut-popup__close { margin: 16px; }  /* $popup-close-icon-margin */
.nut-overlay { background: rgba(0, 0, 0, 0.7); } /* $overlay-bg-color */
.nut-toast__inner {
  padding: 24px 30px;                /* $toast-inner-padding */
  background: rgba(0, 0, 0, 0.8);    /* $toast-inner-bg-color */
  border-radius: 12px;               /* $toast-inner-border-radius */
  color: #FFFFFF;                    /* $toast-font-color */
}
.nut-toast__title { font-size: 16px; }
.nut-toast__text  { font-size: 14px; }
.nut-notify {
  height: 44px;
  padding: 12px 0;
  font-size: 14px;
  color: #FFFFFF;
  background: linear-gradient(135deg, #FA2C19 0%, #FA6419 100%);
}
```

**HTML 结构：**

```html
<div class="nut-overlay" aria-hidden="true"></div>
<div class="nut-popup" role="dialog" aria-modal="true" aria-labelledby="sku-title">
  <button type="button" class="nut-popup__close" aria-label="关闭弹层">×</button>
  <h2 id="sku-title" class="nut-popup__title">选择规格</h2>
  <div class="nut-popup__body">
    <div class="nut-price nut-price--medium" role="text" aria-label="当前价 1299 元">
      <span class="nut-price__symbol" aria-hidden="true">¥</span>
      <span class="nut-price__integer" aria-hidden="true">1299</span>
    </div>
    <ul class="nut-sku-list">
      <li class="nut-sku-item nut-sku-item--active" aria-selected="true">256GB 深空黑</li>
      <li class="nut-sku-item nut-sku-item--disabled" aria-disabled="true">512GB 银色</li>
    </ul>
  </div>
  <button type="button" class="nut-button nut-button--primary nut-button--block">
    确定
  </button>
</div>
<div class="nut-toast" role="status" aria-live="polite">
  <div class="nut-toast__inner">
    <div class="nut-toast__title">加入购物车成功</div>
    <div class="nut-toast__text">共 2 件商品，合计 2598.00 元</div>
  </div>
</div>
<div class="nut-notify" role="alert">京东物流：您的包裹已到达北京朝阳分拣中心</div>
```

- Popup 圆角 20px 是全站最大圆角，用于把浮层与下层货架明确区分。
- Toast 遮罩默认完全透明（rgba(0,0,0,0)），需要模态时由业务侧覆盖。
- Notify 是唯一使用 $primary-color-end 的官方渐变条，与主按钮渐变呼应。
- Popup 关闭图标外边距 16px，与导航栏内边距 16px 对齐。

### 宿主环境规范

NutUI 的设计值以 CSS px 声明（`$button-default-height: 38px`、`$navbar-height: 44px` 等）。落到京东小程序宿主时，尺寸体系会被 750rpx 设计稿与安全区重写一遍——下面区分「NutUI 官方可核实」与「小程序宿主约定、需人工复核」两类数值。

#### 京东小程序（宿主环境约定）

本块数值属于小程序宿主层约定，NutUI 官方 variables.scss 未声明，**需人工复核**；官方可核实的值在下一块。

| 项 | 值 | 说明 |
|---|---|---|
| 设计稿宽度 | `750rpx` | 小程序通用约定以 750rpx 为设计稿基准；NutUI 官方仓库未声明此值，**需人工复核** |
| rpx 换算 | `1rpx = 屏宽 / 750` | 在 375px 宽设备上 2rpx = 1px，因此 14px 正文对应 28rpx、44px 导航栏对应 88rpx。宿主约定，**需人工复核** |
| 自定义导航栏高度 | `44px + 状态栏高度` | 44px 为官方 `$navbar-height`（可核实）；状态栏高度须由宿主 API 实测后写入 CSS 变量，具体 API 名与数值**需人工复核** |
| 小程序胶囊按钮区域 | `需人工复核` | 京东小程序右上角胶囊的宽高与左右边距未在本 spec 的来源中记录，**需人工复核**；实现上应实测后避让，不要硬编码 |
| tabBar 高度 | `50px` | 官方 `$tabbar-height: 50px` 可核实；若改用宿主原生 tabBar，其高度是否同为 50px **需人工复核** |
| 底部安全区 | `env(safe-area-inset-bottom)` | 全面屏机型底部安全区叠加；NutUI variables.scss 未声明该叠加，属宿主约定，**需人工复核** |
| 顶部安全区 | `env(safe-area-inset-top)` | 与状态栏高度同源，宿主约定，**需人工复核** |

```css
/* 宿主层：状态栏 + 自定义导航栏 + 底部安全区 */
.page{
  --status-bar-height: 0px;   /* 由宿主 API 实测注入 */
  padding-top: var(--status-bar-height);
  background: var(--nut-white);
}
.nut-navbar-host{
  height: calc(44px + var(--status-bar-height));
  padding-top: var(--status-bar-height);
  background: var(--nut-white);
  box-shadow: var(--nut-navbar-box-shadow, none);
}
/* 右侧为胶囊留位：宽度须实测，不要写死 */
.nut-navbar-host .nut-navbar__right{
  padding-right: var(--capsule-width, 0px);
}
.nut-safe-bottom{ padding-bottom: env(safe-area-inset-bottom, 0px); }
.nut-tabbar-host{
  height: calc(50px + env(safe-area-inset-bottom, 0px));
  padding-bottom: env(safe-area-inset-bottom, 0px);
  background: var(--nut-white);
  border-top: 1px solid var(--nut-tabbar-border-color);
}
```

- 小程序端不要直接照抄官方 px 值：先按 750rpx 设计稿换算，14px 正文 → 28rpx，44px 导航栏 → 88rpx，50px 标签栏 → 100rpx。
- 自定义导航栏必须同时容纳状态栏与右上角胶囊；胶囊尺寸须实测，不要写死右边距。
- 底部固定元素（标签栏、底部购买栏、Toast）一律叠加 `env(safe-area-inset-bottom)`。
- 搜索栏整体高度 50px（9+32+9）与标签栏 50px 一致，是首页骨架的基准值。

#### NutUI 官方组件尺寸（可核实）

以下数值全部来自 NutUI 官方 src/packages/styles/variables.scss，可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| 按钮高度四档 | `24 / 28 / 38 / 48px` | `$button-mini-height` / `$button-small-height` / `$button-default-height` / `$button-large-height`；圆角 25px，border-width 1px |
| 按钮内边距 / 字号 | `0 18px / 14px` | 默认档；mini 与 small 为 0 12px / 12px；large 仍为 14px，靠 48px 高度体现层级 |
| 按钮禁用不透明度 | `opacity 0.68` | `$button-disabled-opacity`，不是常见的 0.4 |
| 搜索框输入区 | `32px 高 / 16px 圆角` | 背景 #F7F7F7、左内边距 13px、阴影 0 0 8px 0 rgba(0,0,0,0.04)；外层 padding 9px 16px |
| 导航栏 | `44px` | `$navbar-height`，内边距 0 16px，标题宽 100px、字号 14px、font-weight 官方值 0 |
| 标签栏 | `50px / 文字 10px` | `$tabbar-height` 与 `$tabbar-item-text-font-size`；上下边框 1px #EEEEEE，box-shadow none |
| 单元格 | `13px 16px 内边距 / 6px 圆角` | 标题 14px / 行高 20px，描述 12px 色 #CCCCCC，阴影 0px 1px 7px 0px rgba(237,238,241,1) |
| 价格三档 | `24 / 16 / 12px` | 整数部分字号；大号符号与小数 18px、中号 14px、小号 10px |
| 弹层与 Toast | `20px / 12px 圆角` | Popup 圆角 20px、遮罩 rgba(0,0,0,0.7)；Toast 内层 rgba(0,0,0,0.8)、内边距 24px 30px |
| 桌面适配 | `未定义` | NutUI 未暴露任何断点 token；桌面端由外层容器限宽模拟手机视口 |

```css
.app{ max-width: 480px; margin: 0 auto; background: var(--nut-white); }
@media (min-width: 768px){
  .app{ max-width: 480px; }
  .app-outer{ background: var(--nut-help-color); }
}
```

- Web 与小程序共用同一套字号语义：基础正文 14px、行高 1.5，所有断点不缩放。
- 官方未定义断点；桌面端只用外层限宽模拟手机视口，不引入栅格系统。

#### --nut-* 变量体系落地

NutUI 以 `$xxx: var(--nut-xxx, 默认值)` 的形式暴露全部主题变量，业务侧只需覆盖 `--nut-*` 即可换肤；深色 token 由 `$dark-*` 系列提供。

| 项 | 值 | 说明 |
|---|---|---|
| 变量来源 | `src/packages/styles/variables.scss` | 官方默认主题（京东 APP 10.0），含完整 `$dark-background` / `$dark-color` 系列 |
| 深色主色 | `$dark-color2 #F2270C` | 浅色主色 #FA2C19 的深色对应值，比浅色更饱和更亮 |
| 深色背景 | `7 级 $dark-background` | #131313 / #1B1B1B / #141414 / #323233 / #646566 / #380E08 / #707070 |
| 官方疏漏 | `$tabbar-unactive-color` | 官方值等于 `$primary-color`，与激活色相同，实现时必须手动覆盖为 #808080 或 #666666 |
| 官方疏漏 | `$font-weight-bold = 400` | 名为 bold 实为常规粗细；全局不存在 600/700 字重 token |

```css
:root{
  /* 业务侧只需保证这组变量存在，值由官方主题提供 */
  --nut-primary-color:#FA2C19;
  --nut-primary-color-end:#FA6419;
  --nut-title-color:#1A1A1A;
  --nut-title-color2:#666666;
  --nut-text-color:#808080;
  --nut-disable-color:#CCCCCC;
  --nut-help-color:#F5F5F5;
  --nut-white:#FFFFFF;
  --nut-searchbar-input-background:#F7F7F7;
  --nut-cell-after-border-color:#F5F6F7;
  --nut-tabbar-border-color:#EEEEEE;
  --nut-button-disabled-opacity:.68;
}
.nut-cell{ background:var(--nut-white); color:var(--nut-title-color2); }
.nut-cell__desc{ color:var(--nut-disable-color); }
.nut-price{ color:var(--nut-primary-color); }
.nut-button--primary{
  background:linear-gradient(135deg, var(--nut-primary-color) 0%, var(--nut-primary-color-end) 100%);
}
```

- 组件 CSS 一律写 `var(--nut-*)`，禁止出现字面 hex——换肤与深色模式都靠覆盖变量实现。
- 官方允许 `var(--nut-xxx, 默认值)` 的回退写法，业务侧不覆盖时自动落到官方默认值。
- 深色模式不要沿用浅色阴影 rgba(237,238,241,1)：该值在黑底上会形成亮边，改用 #323233 容器色分层。

## 5. Layout Principles

京东的布局是「顶部固定导航 + 中部滚动货架 + 底部固定标签栏」的经典三段式。搜索栏 50px（9+32+9）、导航栏 44px、标签栏 50px，这三个高度是全站的骨架。内容区没有统一的左右安全边距 token，单元格用 16px，搜索栏与导航栏也用 16px，因此可以把 16px 视为页面级安全边距。

货架区的信息密度来自「卡片内再分层」：一个商品卡片里同时有 120px 商品图、14px 标题（两行截断）、24px 价格、12px 促销标签、12px 履约时效、12px 评价数，这些元素靠 8px 的 space-gap 串起来，而不是靠大留白。整屏的呼吸感由 16px 的分组间距和 10px 的列表项外边距提供。

所有间距都落在 4 / 6 / 8 / 10 / 12 / 13 / 15 / 16 / 24 这一组数值上，其中 8px（space-gap）、10px（list-item-margin）、13px/15px（cell padding 纵向）、16px（页面边距）、24px（menu-item-content-padding 横向）是官方明确给出的。4/6/12/24 为工程推荐值。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| space-gap | `8px` | 通用元素间距（Space 组件 gap） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| cell-padding | `13px 16px` | 单元格内边距（纵向 13px / 横向 16px） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| cell-large-padding | `15px 16px` | 大号单元格内边距 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| searchbar-padding | `9px 16px` | 搜索栏上下 9px / 左右 16px | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| grid-item-content-padding | `16px 8px` | 宫格项内容内边距（上下 16px / 左右 8px） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| navbar-padding | `0 16px` | 导航栏左右内边距 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| list-item-margin | `0 0 10px 0` | List 组件相邻列表项的下外边距 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| divider-margin | `16px 0` | Divider 组件上下外边距 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| menu-item-content-padding | `12px 24px` | 菜单项内容内边距 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| xs | `4px` | 单元格图标右外边距、趋势箭头前间距（推荐值 / 官方局部值） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| sm | `6px` | 数字输入框左右外边距（inputnumber-input-margin 0 6px） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| lg | `24px` | 大区块之间、菜单项横向内边距（推荐值 / 官方局部值） | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

### 栅格与容器

- 页面级左右安全边距统一 16px（cell / navbar / searchbar 三处一致）。
- 顶部固定区高度 = 搜索栏 50px 或导航栏 44px；底部标签栏 50px；两者之间的滚动区高度 = 视口高 - 94px ~ 100px。
- 商品列表卡片间距 10px（list-item-margin），卡片内部元素间距 8px（space-gap）。
- 首页宫格用 4 列或 5 列等分，项内容内边距 16px 8px，图标与文字间距 8px（grid-item-text-margin）。
- 菜单栏行高 48px、标题高 46px、选项内容最大高度 214px，是筛选类页面的固定尺寸。
- SKU 规格项高度 30px、内边距 0 18px、右外边距 12px、字号 11px，用于商品详情页的规格选择。
- 弹层在移动端宽度为 100% 视口，圆角 20px；Toast 内边距 24px 30px 居中。

### 留白哲学

- 留白服务于分组而非呼吸：卡片之间 10px、卡片内元素 8px，两级差距极小，密度是刻意的。
- 页面边距 16px 是全站唯一的大留白，不要在卡片内部再套 16px 内边距。
- 价格区上下各留 4px，让 24px 的价格数字不与相邻 12px 标签挤在一起。
- 促销标签之间用 8px 间距，一行最多排 3 个标签，超出换行。
- 空状态（Empty）内边距 32px 0、插图 170px，是全站留白最大的组件。

## 6. Depth & Elevation

京东的深度系统由「四档淡阴影 + 两级容器色」构成，阴影刻意做到几乎不可见。Cell 与 NavBar 共用 0px 1px 7px 0px rgba(237,238,241,1)，这是一条不透明的极浅蓝灰，在白底上只产生纸张边缘；MenuBar 用 0 2px 12px rgba(89,89,89,0.12)，是唯一明显浮起的元素；SearchBar 输入区用 0 0 8px 0 rgba(0,0,0,0.04)，几乎只是让 #F7F7F7 从白底上分离出来；TabBar 则完全不用阴影，只靠 1px #EEEEEE 边框。

按钮与通知条走的是另一条路：用 linear-gradient(135deg, #FA2C19 0%, #FA6419 100%) 制造体积感，配合 25px 胶囊圆角形成「可按压的实体」。深色模式下阴影基本失效，层级改由 #131313 页面背景、#1B1B1B 二级背景、#323233 容器背景、#646566 高亮块这四级容器色承担。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| L0 页面底 | `background:#FFFFFF（深色 #131313）` | 页面与容器基础底色 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| L1 辅助填充 | `background:#F5F5F5（$help-color；深色 #1B1B1B）` | 标签底、数字输入框底、次级内容块 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| L2 搜索框底 | `background:#F7F7F7 + box-shadow:0 0 8px 0 rgba(0,0,0,0.04)` | 搜索输入区，让灰块从白底轻微分离 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| L3 单元格/导航栏 | `box-shadow:0px 1px 7px 0px rgba(237,238,241,1)` | Cell 与 NavBar 共用的纸张边缘阴影 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| L4 菜单栏 | `box-shadow:0 2px 12px rgba(89,89,89,0.12)` | 筛选菜单栏展开时浮起，z-index 2001 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| L5 分割线 | `border-bottom:1px solid #F5F6F7（cell）或 1px solid #EEEEEE（tabbar）` | 同层元素之间的内部分隔 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| L6 浮层遮罩 | `background:rgba(0,0,0,0.7)；Toast 内层 rgba(0,0,0,0.8) + border-radius 12px` | Popup 遮罩与 Toast 提示 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |
| L7 深色容器 | `background:#323233（$dark-background-4）；高亮块 #646566（$dark-background-5）` | 深色模式下替代阴影承担层级 | [来源](https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss) |

### 深色模式实现

京东的深色 token 是 NutUI 官方在 variables.scss 中**一手声明**的 `$dark-*` 系列，不是推导值：7 级背景 #131313 / #1B1B1B / #141414 / #323233 / #646566 / #380E08 / #707070，深色主色换成更饱和的 `$dark-color2` #F2270C，次级文字为 rgba(232,230,227,0.8)。深色下浅色阴影 rgba(237,238,241,1) 会变成亮边，必须改用容器色分层。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`）

```css
/* 1. 浅色默认（variables.scss 官方值） */
:root{
  --nut-primary-color:#FA2C19;  --nut-primary-color-end:#FA6419;
  --nut-title-color:#1A1A1A;    --nut-title-color2:#666666;
  --nut-text-color:#808080;     --nut-disable-color:#CCCCCC;
  --nut-help-color:#F5F5F5;     --nut-white:#FFFFFF;
  --nut-searchbar-input-background:#F7F7F7;
  --nut-cell-after-border-color:#F5F6F7;
  --nut-tabbar-border-color:#EEEEEE;
  --nut-cell-box-shadow:0px 1px 7px 0px rgba(237,238,241,1);
}

/* 2. 跟随系统深色（$dark-* 官方值） */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --nut-primary-color:#F2270C;  --nut-primary-color-end:#F2270C;
    --nut-title-color:#FFFFFF;    --nut-title-color2:rgba(232,230,227,0.8);
    --nut-text-color:#707070;    --nut-disable-color:#646566;
    --nut-help-color:#1B1B1B;     --nut-white:#323233;
    --nut-searchbar-input-background:#1B1B1B;
    --nut-cell-after-border-color:#646566;
    --nut-tabbar-border-color:#323233;
    --nut-cell-box-shadow:none;
  }
}

/* 3. 手动覆盖（优先级高于系统） */
:root[data-theme='dark']{
  --nut-primary-color:#F2270C;  --nut-primary-color-end:#F2270C;
  --nut-title-color:#FFFFFF;    --nut-title-color2:rgba(232,230,227,0.8);
  --nut-text-color:#707070;    --nut-disable-color:#646566;
  --nut-help-color:#1B1B1B;     --nut-white:#323233;
  --nut-searchbar-input-background:#1B1B1B;
  --nut-cell-after-border-color:#646566;
  --nut-tabbar-border-color:#323233;
  --nut-cell-box-shadow:none;
}

/* 4. 组件只引用变量 */
body{ background:#131313; color:var(--nut-title-color); }
.nut-cell{ background:var(--nut-white); color:var(--nut-title-color2); }
.nut-cell__title{ color:var(--nut-title-color); }
.nut-cell__desc{ color:var(--nut-disable-color); }
.nut-price{ color:var(--nut-primary-color); }
.nut-button--primary{
  background:linear-gradient(135deg, var(--nut-primary-color) 0%, var(--nut-primary-color-end) 100%);
}
```

- 7 级深色背景全部是官方一手值：页面 #131313（$dark-background）、二级 #1B1B1B（-2）、三级 #141414（-3）、容器 #323233（-4）、高亮块 #646566（-5）、主色浅底 #380E08（-6）、弱化元素 #707070（-7）。
- 深色主色是 `$dark-color2` #F2270C，比浅色 #FA2C19 更饱和更亮，保证在黑底上不塌陷；价格与主按钮都用它。
- 标题文字翻成 #FFFFFF，次级文字是 `rgba(232,230,227,0.8)`（`$dark-color3`），弱化元素 #707070。
- 深色下必须把 `0px 1px 7px 0px rgba(237,238,241,1)` 这条不透明浅蓝灰阴影关掉，否则会在黑底上形成亮边；层级改由 #323233 容器色与 #646566 高亮块承担。
- 本文档把 `$dark-background-4` #323233 映射为容器背景、`$dark-background-5` #646566 映射为禁用/高亮，这是本文档的映射决定，官方未声明该语义对应关系，**需人工复核**。
- 官方未提供深色阴影 token，`--nut-cell-box-shadow` 在深色下写为 none，属工程判断，**需人工复核**。
- 组件 CSS 一律引用 `var(--nut-*)`，不出现字面 hex；结构、间距、字号在两版完全一致，深色只改色值。

## 7. Do's and Don'ts

### Do

- ✅ 主操作按钮用 linear-gradient(135deg, #FA2C19 0%, #FA6419 100%)、border-radius 25px、height 48px（large）或 38px（default）、color #FFFFFF、font-size 14px。
- ✅ 价格用 #FA2C19，商品详情页用大号 24px 整数 / 18px 小数 / 18px 符号；列表用中号 16px / 14px / 14px。
- ✅ 单元格用 6px 圆角、13px 16px 内边距、标题 14px / 20px 行高、描述 12px 色 #CCCCCC、阴影 0px 1px 7px rgba(237,238,241,1)。
- ✅ 搜索框输入区 height 32px、border-radius 16px、background #F7F7F7、box-shadow 0 0 8px rgba(0,0,0,0.04)、左内边距 13px。
- ✅ 禁用态统一 opacity 0.68（button-disabled-opacity 官方值），不要用常见的 0.4。
- ✅ 状态色原值使用：success #26BF26、warning #FF9E0D、info #496AF2、danger #FA2C19，并保留各自的官方渐变。
- ✅ 深色模式用官方 token：页面 #131313、二级 #1B1B1B、容器 #323233、高亮块 #646566、主色 #F2270C、次级文字 rgba(232,230,227,0.8)。
- ✅ 弹层圆角 20px、遮罩 rgba(0,0,0,0.7)；Toast 内层 rgba(0,0,0,0.8)、圆角 12px、内边距 24px 30px。
- ✅ 页面级左右安全边距统一 16px，卡片间距 10px，卡片内元素间距 8px。
- ✅ 标签栏高度 50px、文字 10px、未激活文字色覆盖为 #808080（官方默认仍是主色，必须手动覆盖）。

### Don't

- ❌ 不要给价格用主色以外的红色：danger #FA2C19 与 primary 同值已是极限，新增红色会破坏「红=价格/促销」的认知。
- ❌ 不要把按钮圆角改成 4px 或 8px：官方 $button-border-radius 是 25px 的胶囊，这是京东最核心的形态识别。
- ❌ 不要用 0.4 作为禁用不透明度：官方是 0.68，用 0.4 会让禁用态在白底上过度淡出。
- ❌ 不要给 TabBar 加阴影：官方 $tabbar-box-shadow 明确是 none，只有上下 1px #EEEEEE 边框。
- ❌ 不要让导航栏标题超过 100px 宽：官方 $navbar-title-width 硬性限制，超出必须 ellipsis 截断。
- ❌ 不要把单元格描述文字设成 #808080：官方 $cell-desc-color 指向 $disable-color #CCCCCC。
- ❌ 不要给标题加 font-weight bold：官方只暴露 $font-weight-bold = 400，加粗层级请用字号（16px/18px）表达。
- ❌ 不要在深色模式下沿用浅色阴影 rgba(237,238,241,1)：该值在深色底上会形成亮边，必须改用 #323233 容器色分层。
- ❌ 不要把 info 用作主操作色：#496AF2 只用于信息态按钮与通知条渐变端色。
- ❌ 不要在移动端给 Button / Cell 定义 hover 态：NutUI 官方未公开任何 hover 样式，实现时应只处理 active 与 disabled。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### 价格用三档字号（24 / 16 / 12px），不用加粗或换色分主次

官方 Price 变量块只定义字号：整数始终比符号与小数大 4~6px。

**✅ 正确：**

```css
.nut-price{ color:var(--nut-primary-color); font-variant-numeric:tabular-nums; }
.nut-price--big .nut-price__symbol{ font-size:var(--nut-price-symbol-big-size, 18px); }
.nut-price--big .nut-price__integer{ font-size:var(--nut-price-big-size, 24px); }
.nut-price--big .nut-price__decimal{ font-size:var(--nut-price-decimal-big-size, 18px); }
.nut-price--medium .nut-price__integer{ font-size:var(--nut-price-medium-size, 16px); }
.nut-price--small .nut-price__integer{ font-size:var(--nut-price-small-size, 12px); }
```

**❌ 错误：**

```css
.nut-price__integer{ font-size:24px; font-weight:700; color:#E1251B; }
.nut-price__symbol{ font-size:24px; font-weight:700; }
.nut-price__decimal{ font-size:24px; }
```

**为什么：** 价格层级在京东里完全由「整数大、符号与小数小」的字号差实现：符号与小数同大，整数比它们大 6px（大号档）。把符号也放大到 24px 会让 ¥ 与数字等重，价格读起来失去落点；额外引入 700 字重还会与官方 `$font-weight-bold = 400` 冲突。

#### 按钮渐变用官方 linear-gradient，不要自造色值

官方主按钮默认两端同为 #FA2C19；需要体积感时用 `$primary-color-end` #FA6419。

**✅ 正确：**

```css
.nut-button--primary{
  background:linear-gradient(135deg,
    var(--nut-primary-color) 0%, var(--nut-primary-color-end) 100%);
  border-color:var(--nut-primary-color);
  color:var(--nut-white);
}
.nut-notify{
  background:linear-gradient(135deg,
    var(--nut-primary-color) 0%, var(--nut-primary-color-end) 100%);
}
```

**❌ 错误：**

```css
.nut-button--primary{
  background:linear-gradient(135deg, #FF4D4F 0%, #FF7A45 100%);
  border-color:#FF4D4F;
  color:#FFFFFF;
}
```

**为什么：** 渐变是京东最显著的视觉签名，起点与终点必须是官方 token：#FA2C19 与 #FA6419。换成 Ant Design 系的 #FF4D4F / #FF7A45 会让品牌红与价格红（同一个 #FA2C19 承担四重语义）脱钩，用户对「红 = 京东 / 价格」的认知随之失效。

#### 字重用官方 400，不要臆造 600 / 700

`$font-weight-bold: var(--nut-font-weight-bold, 400)` —— 名为 bold 实为常规粗细，全局不存在 600/700 token。

**✅ 正确：**

```css
.nut-cell__title{
  font-size:var(--nut-font-size-2);      /* 14px */
  line-height:var(--nut-cell-line-height, 20px);
  font-weight:var(--nut-font-weight-bold, 400);
  color:var(--nut-title-color);
}
.nut-cell--large .nut-cell__title{ font-size:var(--nut-font-size-3); }  /* 16px */
```

**❌ 错误：**

```css
.nut-cell__title{ font-size:14px; font-weight:700; }
.nut-cell--large .nut-cell__title{ font-size:16px; font-weight:600; }
```

**为什么：** 官方刻意把层级交给字号（14 / 16 / 18px）与灰阶（#1A1A1A / #666666 / #808080）表达，全局只有一个字重 token 且值为 400。臆造 600/700 会让整屏出现官方体系里不存在的第三种强调手段，高密度货架会立刻显得杂乱。

#### 导航栏标题 font-weight 如实写 0（浏览器回退 normal）

`$navbar-title-font-weight: var(--nut-navbar-title-font-weight, 0)` —— 官方原值就是 0，属于 CSS 无效值。

**✅ 正确：**

```css
.nut-navbar__title{
  width:var(--nut-navbar-title-width, 100px);
  font-size:var(--nut-font-size-2);
  font-weight:var(--nut-navbar-title-font-weight, 0);   /* 官方原值 */
  color:var(--nut-title-color2);
  overflow:hidden; text-overflow:ellipsis; white-space:nowrap;
}
```

**❌ 错误：**

```css
.nut-navbar__title{
  width:100px;
  font-size:14px;
  font-weight:600;
  color:#1A1A1A;
}
```

**为什么：** font-weight:0 是无效值，浏览器回退为 normal，标题因此与导航栏其它文字同粗细——这是官方 variables.scss 的实际写法，应如实记录而不是「修正」为 400 或 600。改成 600 会让标题突然加粗，与导航栏图标、文字（#666666）的克制基调不一致；标题层级请用宽度限制（100px 截断）而非字重表达。

#### tabBar 未选中色必须手动覆盖，官方默认等于主色

`$tabbar-active-color` 与 `$tabbar-unactive-color` 官方都等于 `$primary-color`（#FA2C19），这是官方疏漏。

**✅ 正确：**

```css
.nut-tabbar{
  height:var(--nut-tabbar-height, 50px);
  background:var(--nut-white);
  border-top:1px solid var(--nut-tabbar-border-color);
  border-bottom:1px solid var(--nut-tabbar-border-color);
  box-shadow:none;
}
.nut-tabbar-item{ font-size:var(--nut-font-size-0); color:var(--nut-text-color); }
.nut-tabbar-item--active{ color:var(--nut-primary-color); }
```

**❌ 错误：**

```css
.nut-tabbar-item{ font-size:10px; color:#FA2C19; }
.nut-tabbar-item--active{ color:#FA2C19; font-weight:700; }
```

**为什么：** 如果照抄官方默认值，四个 tab 会全部是 #FA2C19，用户无法分辨当前页。实现时必须把未选中色覆盖为 #808080（`$text-color`）或 #666666，激活态保留 #FA2C19；标签栏本身也不加阴影，只有上下 1px #EEEEEE 边框。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开 | 需人工复核 | 需人工复核 | NutUI 官方 variables.scss 未暴露任何断点 token；来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss |
| Mobile（推导） | < 500px | 单列货架，左右安全边距 16px，顶部 50px 搜索栏 + 44px 导航栏，底部 50px 标签栏 | 推导值，非官方，需人工复核 |
| Tablet（推导） | 500px ~ 1024px | 商品列表转双列网格，导航栏保留，标签栏可隐藏 | 推导值，非官方，需人工复核 |
| Desktop（推导） | > 1024px | 三列商品网格 + 左侧分类栏（参考京东 PC 站），内容区 max-width 1200px | 推导值，非官方，需人工复核 |

### 触控目标

- 默认按钮高 38px、large 按钮高 48px，均满足 40px 以上触控高度；mini（24px）与 small（28px）仅用于次级操作。
- 单元格高约 46px（13px + 20px 行高 + 13px），large 单元格约 50px，整行可点。
- 标签栏高 50px，每个 tab 宽度 = 视口宽 / tab 数（4 tab 时 90px 左右），热区充足。
- 数字键盘按键高 48px、圆角 8px、字号 28px，是全站触控最友好的组件。
- SKU 规格项高 30px 偏小，官方值如此，密集规格场景建议外扩 4px 热区。

### 折叠策略

- 窄屏（<360px）下搜索栏内边距从 9px 16px 收窄到 9px 12px，避免输入区被挤压。
- 导航栏标题超过 100px 时优先截断标题，不压缩返回与右侧操作图标。
- 商品卡片在窄屏下把促销标签从一行 3 个降到 2 个，价格始终保持第一行。
- 菜单栏展开内容最大高度 214px（menu-item-content-max-height），超出部分滚动。

### 移动端字号

移动端字号：官方字阶 10/12/14/16/18px 全部原值使用，不做视口缩放。基础正文 14px、行高 1.5；单元格标题固定 14px / 20px；价格三档 24/16/12px。最小字号 10px 仅用于标签栏文字与价格小号小数，SKU 规格项 11px。

## 9. Agent Prompt Guide

### 速查色值表

```css
--nut-primary-color: #FA2C19;   /* 品牌主色 / 价格 / 主按钮 */
--nut-primary-color-end: #FA6419;   /* 主色渐变终点 */
--nut-help-color: #F5F5F5;   /* 辅助填充背景 */
--nut-title-color: #1A1A1A;   /* 标题与主要文字 */
--nut-title-color2: #666666;   /* 副标题 / 单元格默认文字 */
--nut-text-color: #808080;   /* 次要内容文字 */
--nut-disable-color: #CCCCCC;   /* 禁用文字 / 单元格描述 */
--nut-required-color: #FA2C19;   /* 必填标记与错误提示 */
--nut-info-color: #496AF2;   /* 信息状态 */
--nut-success-color: #26BF26;   /* 成功状态 */
--nut-warning-color: #FF9E0D;   /* 警告状态 */
--nut-danger-color: #FA2C19;   /* 危险状态 */
--nut-white: #FFFFFF;   /* 容器背景 */
--nut-black: #000000;   /* 纯黑文字 */
--nut-dark-background: #131313;   /* 深色模式页面背景 */
--nut-dark-background-4: #323233;   /* 深色模式容器背景 */
--nut-dark-color2: #F2270C;   /* 深色模式主色 */
--nut-searchbar-input-background: #F7F7F7;   /* 搜索框输入区背景 */
--nut-cell-after-border-bottom: 1px solid #F5F6F7;   /* 单元格分割线 */
--nut-overlay-bg-color: rgba(0,0,0,0.7);   /* 弹层遮罩 */
```

### 速查字阶

- font-size-0 = 10px · 标签栏文字 / 价格小号符号与小数
- font-size-1 = 12px · font-size-small：辅助说明 / 单元格描述 / mini-small 按钮
- font-size-2 = 14px · font-size-base：常规正文 / 单元格标题 / 导航栏标题 / 默认按钮
- font-size-3 = 16px · font-size-large：大号单元格标题 / 侧边导航 / 价格中号整数
- font-size-4 = 18px · 标题 / 价格大号符号与小数
- line-height-base = 1.5 · 全局基础行高
- cell-title = 14px / 20px · 单元格标题（唯一成对定义的字号-行高）
- price-big = 24px 整数 / 18px 小数 / 18px 符号
- price-medium = 16px 整数 / 14px 小数 / 14px 符号
- numberkeyboard-key = 28px / 48px 高 / 8px 圆角 · 全站最大字号

### 组件一行式

```css
/* 主按钮 */
background:linear-gradient(135deg,#FA2C19 0%,#FA6419 100%);color:#FFFFFF;border:1px solid #FA2C19;border-radius:25px;height:48px;padding:0 18px;font-size:14px;line-height:46px;
/* 次要按钮 */
background:#FFFFFF;color:rgba(102,102,102,1);border:1px solid rgba(204,204,204,1);border-radius:25px;height:38px;padding:0 18px;font-size:14px;line-height:36px;
/* 禁用态 */
opacity:.68;cursor:not-allowed;
/* 单元格 */
display:flex;align-items:center;padding:13px 16px;background:#FFFFFF;border-radius:6px;box-shadow:0px 1px 7px 0px rgba(237,238,241,1);color:#666666;
/* 单元格标题/描述 */
title{font-size:14px;line-height:20px;color:#1A1A1A} desc{font-size:12px;color:#CCCCCC}
/* 搜索框 */
padding:9px 16px;background:#FFFFFF; input{height:32px;padding:0 0 0 13px;background:#F7F7F7;border-radius:16px;box-shadow:0 0 8px 0 rgba(0,0,0,0.04);font-size:14px}
/* 导航栏 */
display:flex;align-items:center;height:44px;padding:0 16px;background:#FFFFFF;box-shadow:0px 1px 7px 0px rgba(237,238,241,1);color:#666666; title{width:100px;font-size:14px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
/* 价格（大号） */
color:#FA2C19;font-variant-numeric:tabular-nums; symbol{font-size:18px} integer{font-size:24px} decimal{font-size:18px}
/* 标签栏 */
display:flex;height:50px;background:#FFFFFF;border-top:1px solid #EEEEEE; item{flex:1;font-size:10px;color:#808080} item.on{color:#FA2C19}
/* 弹层 */
border-radius:20px;background:#FFFFFF; overlay{background:rgba(0,0,0,0.7)}
/* Toast */
padding:24px 30px;background:rgba(0,0,0,0.8);border-radius:12px;color:#FFFFFF; title{font-size:16px} text{font-size:14px}
/* 菜单栏 */
line-height:48px;font-size:14px;color:#1A1A1A;box-shadow:0 2px 12px rgba(89,89,89,0.12); active{color:#FA2C19;font-weight:500}
```

### 可直接复制的 Prompt

1. 为京东风格做一个商品列表页：页面底色 #FFFFFF，左右安全边距 16px。顶部搜索栏 padding 9px 16px、背景 #FFFFFF，输入区 height 32px、border-radius 16px、background #F7F7F7、box-shadow 0 0 8px 0 rgba(0,0,0,0.04)、左内边距 13px。商品卡片间距 10px，卡片内元素间距 8px，商品图 100×100px 圆角 0，标题 14px 色 #1A1A1A 两行截断，价格 #FA2C19 整数 24px / 小数 18px / 符号 18px 并加 font-variant-numeric: tabular-nums，促销标签 12px 底色 #F5F5F5。
2. 为京东风格做一个商品详情页底部购买栏：高度 54px，背景 #FFFFFF，上边框 1px solid #F5F6F7。左侧两个图标按钮（客服 #666666、购物车 #666666），右侧「加入购物车」按钮 background linear-gradient(135deg, #FFBA0D 0%, #FFC30D 69%, #FFCF0D 100%)、height 40px、border-radius 25px、font-size 15px、color #FFFFFF；「立即购买」按钮 background linear-gradient(135deg, #FA2C19 0%, #FA6419 100%)、height 40px、border-radius 25px、color #FFFFFF。按钮间距 8px。
3. 为京东风格做一个订单确认页的地址与商品单元格：单元格 background #FFFFFF、border-radius 6px、padding 13px 16px、box-shadow 0px 1px 7px 0px rgba(237,238,241,1)，相邻单元格间距 10px。收货人 16px 色 #1A1A1A，地址 12px 色 #CCCCCC，右侧箭头距内容 16px 色 #666666。底部主按钮 linear-gradient(135deg, #FA2C19 0%, #FA6419 100%)、height 48px、border-radius 25px、font-size 14px、color #FFFFFF，左右各留 16px。
4. 为京东风格做一套筛选菜单栏：菜单栏 line-height 48px、font-size 14px、文字色 #1A1A1A、box-shadow 0 2px 12px rgba(89,89,89,0.12)、下边框 1px solid #EAF0FB；激活项文字色 #FA2C19、font-weight 500；禁用项色 #969799。展开内容区 padding 12px 24px、max-height 214px 超出滚动，选项文字 14px 色 #666666，选项上下内边距各 12px。展开态 z-index 2001。
5. 为京东风格做深色模式适配：把 CSS 变量切换为官方深色 token——页面背景 #131313、二级背景 #1B1B1B、容器背景 #323233、高亮块 #646566、主色 #F2270C、主色浅底 #380E08、标题文字 #FFFFFF、次级文字 rgba(232,230,227,0.8)、弱化元素 #707070。深色下不要沿用浅色阴影 rgba(237,238,241,1)，改用 #323233 容器色区分层级；价格与主按钮仍用 #F2270C，价格字号保持 24/18/18。

### 需人工复核项

- 字重（font-weight）—— **已核实：官方只暴露一个字重 token**。variables.scss 全文仅有 `$font-weight-bold: var(--nut-font-weight-bold, 400)`（值 400 与 bold 语义不符，疑官方疏漏），另有 `$calendar-title-font-weight: 500`、`$calendar-day-font-weight: 500`、`$menu-active-item-font-weight: 500`、`$elevator-list-item-code-font-weight: 500`、`$sku-spec-title-font-weight: bold`、`$address-region-tab-active-item-font-weight: bold`。**不存在 600/700 的全局字重 token**。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- 行高（line-height）大部分标记为「需人工复核」：官方仅给出 $line-height-base 1.5、$cell-line-height 20px、按钮系列 line-height（36px/26px/46px/1.2）、$collapse-item-line-height 24px、$collapse-wrapper-content-line-height 1.5、$cascader-line-height 22px，其余字号未配对行高。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- `$tabbar-unactive-color` 官方值等于 `$primary-color`（#FA2C19），与 `$tabbar-active-color` 完全相同 —— **已核实为官方疏漏**。原文：`$tabbar-active-color: var(--nut-tabbar-active-color, $primary-color)` 与 `$tabbar-unactive-color: var(--nut-tabbar-unactive-color, $primary-color)`。本文档 dos 中要求实现时覆盖为 #808080，此为工程建议，非官方值。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- `$navbar-title-font-weight` 官方值为 0（CSS 无效值，浏览器回退为 normal）—— **已核实**。原文：`$navbar-title-font-weight: var(--nut-navbar-title-font-weight, 0)`。本文档如实记录，不改为 400 或 bold。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- Price 组件的价格颜色：官方 variables.scss 的 price 变量块只定义了字号（$price-big-size 等），未定义颜色 token；本文档采用 $primary-color #FA2C19 作为价格色，属工程实践归纳，需人工复核。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- 按钮 hover / active 态标记为「官方未公开」：variables.scss 与组件样式中未定义 hover 或 active 背景色变化，仅有 $button-disabled-opacity 0.68。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- Cell 的 disabled / hover / active 态标记为「官方未公开」：variables.scss 的 cell 变量块未定义任何状态色或透明度。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- SearchBar 的 placeholder 色与 focus 态标记为「官方未公开」：$searchbar-input-bar-placeholder-color 与 $searchbar-input-bar-color 官方值均为 inherit，未指定具体色值。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- 断点（breakpoints）全部为推导值，非官方：NutUI variables.scss 未暴露任何断点 token，Mobile/Tablet/Desktop 三条均为工程推荐值。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- spacing 中的 xs 4px / sm 6px / lg 24px 为官方局部值或推荐值：4px 来自 $cell-default-icon-margin 0 4px 0 0 与 $trendarrow-before-icon-margin 4px，6px 来自 $inputnumber-input-margin 0 6px，24px 来自 $menu-item-content-padding 12px 24px，均非全局 spacing token。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- preview.light 的 primary_tint #FFF1EF 为按主色 #FA2C19 向白偏移的推导浅底，官方深色对应值为 $dark-background-6 #380E08 但浅色侧无对应 token；需人工复核。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- preview.light 的 primary_hover #FB4A36 与 primary_active #D92615、fill_hover #EEEEEE、fill_active #EBEDF0 为推导值：官方未定义 hover/active 层级色；fill_active 取自官方 $numberkeyboard-key-active-background-color #EBEDF0。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- preview.dark 的 primary_hover #F4442C 与 primary_active #D9220A 为按深色主色 #F2270C 偏移的推导值，非官方。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- preview.dark 的 line #323233、fill #1B1B1B、fill_hover #323233、fill_active #646566 取自官方 $dark-background-4 / $dark-background-2 / $dark-background-5，但「这些值在预览页中充当 line / fill 语义」是本文档的映射决定，非官方定义。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- preview.dark 的 elev1 / elev2 写为 none：官方深色 token 中未提供深色阴影值，深色模式下阴影在黑底上基本不可见，此为工程判断，需人工复核。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- preview.metrics 中的 btn_h 38px、btn_pad 0 18px、btn_fw 400、inp_h 40px、tab_h 50px、tab_fs 10px、nav_h 44px 为预览页渲染用值：38px/0 18px/50px/10px/44px 为官方值，btn_fw 400 对应官方 $font-weight-bold，inp_h 40px 为预览页放大值（官方搜索框输入区高 32px）。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- 数字专用字体栈（typography.digits）留空：官方 $font-family 未提供金额专用 font-family，Price 组件仅通过三段字号区分层级，需人工复核是否需要 tabular-nums 之外的方案。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- SKU「立即购买」按钮渐变取自官方 $sku-opetate-bg-buy（#FFBA0D → #FFC30D → #FFCF0D），本文档在 prompt 中引用；该渐变与 warning 按钮渐变（#FF9E0D → #FFBE0D）色相接近但起点不同，实现时注意区分。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- 动效 token —— **已核实：官方有全局动效 token，本文档原先遗漏**。variables.scss 明确 \-duration: var(--nut-animation-duration, 0.25s) 与 \-timing-fun: var(--nut-animation-timing-fun, cubic-bezier(0.55, 0.085, 0.68, 0.53))。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
- 动效 token —— **已核实：官方有全局动效 token，本文档原先遗漏**。variables.scss 明确 `$animation-duration: var(--nut-animation-duration, 0.25s)` 与 `$animation-timing-fun: var(--nut-animation-timing-fun, cubic-bezier(0.55, 0.085, 0.68, 0.53))`。来源 https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss

### 来源

- https://raw.githubusercontent.com/jd-opensource/nutui/v4/src/packages/styles/variables.scss
