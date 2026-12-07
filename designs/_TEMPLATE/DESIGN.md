# 模板 DESIGN.md

> 这是一份模板：复制 designs/_TEMPLATE/ 为 designs/<拼音全小写>/，把所有方括号内容替换为真实值

> 目录：`designs/_TEMPLATE/` · 分类：社交与通讯

## 1. Visual Theme & Atmosphere

本文件是 awesome-cn-design-md 的品牌模板。它展示了九章结构应有的完整度，但所有数值都是占位示例，**不是任何真实品牌的规范**。新增品牌时，复制本目录并逐项替换。

第一段应该描述视觉气质：这个品牌给用户的第一印象是什么，它刻意回避了什么。第二段描述表面与背景的层级关系——层级是靠色阶、阴影还是圆角表达的。第三段描述文字与中性色的策略，是离散灰阶还是 alpha 分级。

第四段（可选）留给这个品牌独有的机制：礼物系统、瀑布流、直播 PK、电商大促等在视觉上留下的痕迹。这一段往往是最能区分两个品牌的地方，不要省略。

每一段都要能回答「编码 agent 读完后能做出什么」。写「克制」没用，写「整屏只有一个饱和色，只出现在主按钮、当前 tab、未读计数三类位置」才有用。

**关键词：** 关键词 1 / 关键词 2 / 关键词 3 / 关键词 4 / 关键词 5 / 关键词 6

**情绪：** 情绪 1 / 情绪 2 / 情绪 3 / 情绪 4

**信息密度：** 用一句话说明信息密度，并给出具体数字。例：中高——单屏可容纳 8–10 个 56px 单元格，行内 16px 留白。

**设计哲学：**

- 写 5–6 条设计哲学，每条一句完整的话，必须可执行而非口号。
- 例：界面是容器不是主角——用户来读内容，不是来看设计。
- 例：一个饱和色原则——强调色只表示「可点的主操作」与「当前态」，其余全部交给灰阶。
- 例：层级靠色阶与线条，不靠阴影。
- 例：状态用 alpha 表达——pressed 叠加 rgba(0,0,0,0.1)，disabled 文字降到 rgba(0,0,0,0.15)。
- 例：控件尺寸成体系——按钮 48/40/32px，单元格 56px，导航栏 56px，标签栏 60px。

**Key Characteristics:**

- 写 7–10 条，每条带具体色值或尺寸。
- 例：品牌色 #07C160，按压态 #06AE56。
- 例：三级背景 #EDEDED 页面 / #F7F7F7 分组 / #FFFFFF 卡片。
- 例：正文 17px / 行高 1.4，辅助 14px，标签栏文字 10px。
- 例：按钮 border-radius: 8px，对话框 12px。
- 例：分割线 rgba(0,0,0,0.1)，实现为 1px + scaleY(0.5) 发丝线。
- 例：单元格默认高 56px，上下 padding 各 16px。
- 例：深色模式并非纯黑——#111 / #1E1E1E / #191919。

## 2. Color Palette & Roles

这里说明色值从哪来、怎么核实的。例：全部色值取自官方开源组件库 X 的 path/to/variables.less（MIT），或采样自官网生产环境 CSS。**不要写「参考了某某博客」——只写官方来源。**

### 品牌与功能色

分组说明：这里放主色及其 hover / active / tint / deep 档位，以及链接色。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Primary / 主色 | `#1677FF` | 主操作按钮、当前 tab、强调链接 | — |
| Primary Hover | `#4096FF` | hover 档 | — |
| Primary Active | `#0958D9` | 按压态 | — |
| Primary Tint | `#E7F1FF` | 浅底、选中背景 | — |
| Link | `#1677FF` | 正文链接 | — |

### 状态色

成功 / 警示 / 错误 / 信息四档。危险态若复用品牌色，必须在这里写明。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Success | `#00B578` | 成功状态 | — |
| Warning | `#FF8F1F` | 警示状态 | — |
| Danger | `#FF3141` | 错误、删除 | — |
| Info | `#1677FF` | 信息状态 | — |

### 背景与表面

页面底色 / 卡片 / 次级表面 / 填充四档。写清哪个是页面级、哪个是卡片级。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Canvas 页面底色 | `#F5F5F5` | 页面级底色 | — |
| Surface 卡片 | `#FFFFFF` | 卡片、单元格、弹窗 | — |
| Surface Secondary | `#FAFAFA` | 次级表面、信息背景 | — |
| Fill | `rgba(0,0,0,0.05)` | hover / 禁用底 / 次按钮底 | — |

### 文字与线条

写清是离散灰阶还是 alpha 分级，标题用纯黑还是软黑。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Title 标题 | `#333333` | 标题文字 | — |
| Paragraph 正文 | `#666666` | 正文 | — |
| Description 说明 | `#999999` | 辅助说明 | — |
| Disabled 占位 | `#CCCCCC` | 禁用、占位符 | — |
| Separator 分割线 | `#EEEEEE` | 发丝边框 | — |

### 深色模式（Dark Mode）

说明深色模式是独立声明的一套变量、还是反色推导。**若官方未公开深色值，写「官方未公开深色模式 token，本表为推导值，需人工复核」并附尝试过的来源 URL。**

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 页面底色 | `#F5F5F5` | `#111111` | — |
| 卡片 | `#FFFFFF` | `#191919` | — |
| 标题文字 | `#333333` | `rgba(255,255,255,0.85)` | — |
| 正文文字 | `#666666` | `rgba(255,255,255,0.55)` | — |
| 分割线 | `#EEEEEE` | `rgba(255,255,255,0.08)` | — |
| 品牌主色 | `#1677FF` | `#1677FF` | — |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
```

字体族说明，100–200 字：是否跟随系统字体、是否有品牌字体文件、有哪些 fallback、生成界面时不要写什么字体。例：官方未发布 font-family token，跟随系统字体；不要写 Inter / Roboto 之类的品牌字体。若有数字专用字体族（如 RED Number），必须说明它必须写在字体栈里，不能单独引用。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| Display | 56px | 700 | 64px | 首屏大标题（若该品牌没有这么大的字号，删掉这行） | — |
| H1 | 32px | 600 | 40px | 页面主标题 | — |
| H2 | 24px | 600 | 32px | 区块标题 | — |
| H3 | 20px | 600 | 28px | 卡片标题 | — |
| Title | 18px | 500 | 26px | 强标签 | — |
| Body Large | 16px | 400 | 24px | 大正文 | — |
| Body | 14px | 400 | 20px | 标准正文 | — |
| Label | 13px | 500 | 20px | 次级标签 | — |
| Caption | 12px | 400 | 18px | 说明文字 | — |
| Micro | 10px | 400 | 14px | 角标 / 最小档 | — |

### 排版原则

- 写 5–6 条排版原则，每条带具体数值。
- 例：只有 400 / 500 / 600 三个字重，没有细体。
- 例：字距为 0，组件级可手工调到 -0.3px 至 -0.64px。
- 例：标题用软黑 rgba(0,0,0,0.80)，正文和标题从不用纯 #000。
- 例：正文字号不缩到 14px 以下。
- 例：层级靠字重与 alpha 拉开，不靠字号——最大字号不超过 24px。

## 4. Component Stylings

### 按钮 Button

一句话说明尺寸体系与圆角。例：固定高度 + 固定圆角的块级元素，尺寸由 48 / 40 / 32px 三档控制。

| 状态 | 表现 |
|---|---|
| default | 背景主色，文字白色，字重 500，圆角与高度的具体数值 |
| hover | 表现。若官方未公开，写「官方未公开，需人工复核」 |
| active | 表现 |
| disabled | 表现 |
| loading | 表现 |

```css
.btn-primary{
  height: 48px; padding: 0 24px;
  font-size: 17px; font-weight: 500;
  color: #fff; background: #1677FF;
  border-radius: 8px; border: 0;
}
```

- 补充要点，每条带数值。例：最小宽度 184px、最大宽度 280px，居中显示。
- 例：圆角固定 8px，不做胶囊形。
- 例：小号按钮 32px 高 + 14px 文字。

### 卡片 Card

一句话说明卡片与画布的关系。

| 状态 | 表现 |
|---|---|
| default | 背景、圆角、是否有阴影 |
| hover | 表现（PC 端） |
| active | 表现 |

```css
.card{
  background: #fff; border-radius: 8px;
  box-shadow: none;
}
```

- 例：卡片内 padding 12px，图片紧贴卡片顶部。
- 例：分隔来自画布色，不是 elevation。

### 输入框 Input

| 状态 | 表现 |
|---|---|
| default | 背景、边框、圆角、高度、字号 |
| focus | 表现 |
| error | 表现 |
| disabled | 表现 |

```css
.input{
  height: 40px; padding: 0 12px;
  font-size: 16px; color: #333;
  background: #fff;
  border: 1px solid #EEEEEE; border-radius: 6px;
}
```

- 例：占位符用 disabled 色。
- 例：聚焦时描边换成主色。

### 导航 NavBar / TabBar

| 状态 | 表现 |
|---|---|
| default | 高度、背景、字号 |
| active / on | 选中态的表现——是背景色、下划线还是胶囊 |

```css
.navbar{ height: 48px; background: #fff; border-bottom: 1px solid #EEEEEE; }
.tabbar{ display:flex; height: 50px; background:#fff; border-top:1px solid #EEEEEE; }
.tabbar__item--on{ color: #1677FF; }
```

- 例：标签栏文字 10px，图标 24px。
- 例：选中态用主色，不用下划线。

### 标签与角标 Tag / Badge

| 状态 | 表现 |
|---|---|
| default | padding、字号、背景、文字色 |
| active / hot | 表现 |

```css
.tag{ padding: 4px 12px; border-radius: 999px; font-size: 12px; background: rgba(0,0,0,.05); color: #666; }
.tag--hot{ background: #1677FF; color: #fff; }
.badge{ min-width: 16px; height: 16px; border-radius: 999px; background:#FF3141; color:#fff; font-size:10px; }
```

- 例：角标最小 16×16，胶囊形。

### 该品牌最具辨识度的组件

至少写 1 个。例：微信的关注按钮三态、小红书的瀑布流卡片、抖音的礼物面板、电商的 SKU 选择器。

| 状态 | 表现 |
|---|---|
| state 1 | 表现 |
| state 2 | 表现 |
| state 3 | 表现 |

```css
.signature{ /* 完整 CSS */ }
```

- 写清这个组件为什么是这个品牌的标志。

## 5. Layout Principles

第一段写布局原则：单列还是多列、边距体系、页面安全边距、列表项高度。例：单列满宽布局，页面左右安全边距 16px，单元格内左右 padding 也是 16px。

第二段写栅格与容器：瀑布流列数、详情页双栏宽度、控制台侧栏宽度。若官方未公开栅格，写「官方未公开栅格系统，以下结构来自页面形态观察，不是 token 声明」。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| xs | `4px` | 图标与文字间、标签内间距 | — |
| sm | `8px` | 行内元素间距 | — |
| md | `12px` | 卡片内 padding | — |
| lg | `16px` | 基准间距单位 | — |
| xl | `20px` | 区块间距 | — |
| 2xl | `24px` | 大区块间距 | — |
| 3xl | `32px` | 页面级间距 | — |

### 栅格与容器

- 写 5–7 条，每条带具体数值。
- 例：单列满宽布局；列表项 flex 两端对齐——左 hd / 中 bd（flex:1）/ 右 ft。
- 例：页面安全边距 16px，单元格内左右 padding 也是 16px。
- 例：对话框固定 320px 宽，视口 ≥352px 时居中。
- 例：PC 发现页五列瀑布流，列间距始终 10px。

### 留白哲学

- 写 4–5 条。
- 例：列表页克制——单元格上下各 16px，靠发丝线区分行。
- 例：分组之间才留白（8/10/24/32px），留白 = 「这里是另一组内容」。
- 例：不使用大块装饰性留白——空白全部是功能性的。

## 6. Depth & Elevation

第一段写这个品牌有没有 elevation 系统，层级靠什么表达。例：全部组件都不带 box-shadow，层级完全靠灰底 + 白卡的色阶差与 1px 发丝线完成。

第二段写阴影的使用边界：哪些组件有阴影、哪些绝对没有。例：唯一的阴影出现在 Android 皮肤的对话框上，不要把它推广到卡片。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat (0) | `none` | 默认——卡片、标签、按钮 | — |
| Hairline | `1px border + scaleY(0.5)` | 列表分隔 | — |
| Fill | `色阶 #F5F5F5 → #FFFFFF` | 页面 / 卡片的层级分离 | — |
| Subtle (1) | `0 4px 12px rgba(0,0,0,0.08)` | 卡片 hover | — |
| Modal (2) | `0 8px 32px rgba(0,0,0,0.12)` | 居中弹窗 | — |
| Scrim | `rgba(0,0,0,0.5)` | 弹层蒙层 | — |

## 7. Do's and Don'ts

### Do

- ✅ 写至少 8 条，每条具体到数值或色值。
- ✅ 例：正文用 17px，辅助说明用 14px，标签栏文字用 10px——不要引入 12px 或 28px 以上的字号。
- ✅ 例：文字层级用 alpha——标题 rgba(0,0,0,0.9)、描述 0.55、提示 0.3、分割线 0.1。
- ✅ 例：按钮圆角 8px、对话框 12px——不要做胶囊按钮。
- ✅ 例：主色只用在主操作按钮、当前 tab、强调链接这三类位置。
- ✅ 例：层级用色阶表达，不加阴影。
- ✅ 例：按压态用背景色变化或叠加遮罩，不用位移或缩放。
- ✅ 例：深色模式用 #111 / #1E1E1E / #191919 三级背景，不要用纯黑 #000。
- ✅ 例：搜索框光标色设为品牌色。

### Don't

- ❌ 写至少 8 条，每条具体到数值或色值。
- ❌ 例：不要给卡片、按钮、列表加 box-shadow。
- ❌ 例：不要引入第二个饱和主色。
- ❌ 例：不要用渐变背景、彩色底卡片、大圆角（>16px）。
- ❌ 例：不要用 600/700 字重或 300 以下细体。
- ❌ 例：不要把分割线写成实色 #E5E5E5——必须用 rgba + scaleY(0.5)。
- ❌ 例：不要在标题文字上用纯黑 #000000。
- ❌ 例：不要用位移/缩放做按压反馈。
- ❌ 例：不要写 font-family: Inter / Roboto 之类——该品牌跟随系统字体。
- ❌ 例：不要伪造品牌字标或 logotype——需要 logo 时输出带 LOGO 字样的灰块占位。
- ❌ 例：不要用库存商务摄影、3D 等距插画、抽象网络图——那是 SaaS 营销的特征。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| Mobile | < 500px | 2 列 | App 式密度 |
| Tablet | 500–690px | 3 列 | padding 放宽 |
| Small Desktop | 690–960px | 4 列 | 标准阅读宽度 |
| Desktop | ≥ 960px | 5 列 | 完整布局 |

### 触控目标

- 写 3–5 条，每条带具体数值。
- 例：主按钮高 48px，中号 40px，小号 32px。
- 例：单元格默认高 56px，天然满足 44px 触控下限。
- 例：图标按钮渲染 24px 图标，外包 44×44px 热区。
- 例：移动端最小触控目标 44×44px。

### 折叠策略

- 写 3–4 条。
- 例：发现页 5 → 4 → 3 → 2 列；列间距全程保持 10px。
- 例：详情页 PC 双栏在移动端塌成单列堆叠。
- 例：控制台侧栏约 768px 以下塌成汉堡抽屉。

### 移动端字号

说明是否随断点缩放字号。例：正文字号不缩到 14px 以下；小说明文字保持 12px。若该品牌不缩放字号，写明这正是它「像原生 App」的关键。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary: #1677FF;   /* 主色 / 主按钮 */
--primary-hover: #4096FF;   /* hover 档 */
--primary-active: #0958D9;   /* 按压态 */
--primary-tint: #E7F1FF;   /* 浅底 / 选中背景 */
--success: #00B578;   /* 成功 */
--warning: #FF8F1F;   /* 警示 */
--danger: #FF3141;   /* 错误 / 删除 */
--bg: #F5F5F5;   /* 页面底色 */
--surface: #FFFFFF;   /* 卡片 / 弹窗 */
--surface-2: #FAFAFA;   /* 次级表面 */
--title: #333333;   /* 标题文字 */
--paragraph: #666666;   /* 正文 */
--description: #999999;   /* 辅助说明 */
--disabled: #CCCCCC;   /* 禁用 / 占位符 */
--separator: #EEEEEE;   /* 发丝边框 */
--fill: rgba(0,0,0,0.05);   /* hover / 禁用底 */
```

### 速查字阶

- 字体：`-apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif`
- Display：56px / 700 / 64px
- H1：32px / 600 / 40px
- H2：24px / 600 / 32px
- Body Large：16px / 400 / 24px
- Body：14px / 400 / 20px
- Caption：12px / 400 / 18px
- Micro：10px / 400 / 14px

### 组件一行式

```css
/* 主按钮 */
height:48px; padding:0 24px; background:#1677FF; color:#fff; font-size:17px; font-weight:500; border-radius:8px; border:0;
/* 次按钮 */
height:48px; padding:0 24px; background:rgba(0,0,0,.05); color:#333; font-size:17px; font-weight:500; border-radius:8px; border:0;
/* 禁用按钮 */
background:rgba(0,0,0,.05); color:#CCCCCC; cursor:not-allowed;
/* 卡片 */
background:#fff; border-radius:8px; box-shadow:none;
/* 列表项 */
display:flex; align-items:center; min-height:56px; padding:16px; background:#fff; font-size:17px; color:#333; border-bottom:1px solid #EEEEEE;
/* 发丝分割线 */
height:1px; background:#EEEEEE; transform:scaleY(.5); transform-origin:0 100%;
/* 输入框 */
height:40px; padding:0 12px; background:#fff; border:1px solid #EEEEEE; border-radius:6px; font-size:16px; color:#333;
/* 导航栏 */
height:48px; background:#fff; border-bottom:1px solid #EEEEEE;
/* 标签栏选中项 */
color:#1677FF; font-size:10px; line-height:1.4;
```

### 可直接复制的 Prompt

1. 写 5 条可直接复制的 prompt，每条 80–200 字，描述一个具体页面，含具体 hex 与尺寸。
2. 例：做一个 X 风格的设置页：页面底色 #EDEDED，分组卡片 #FFFFFF、圆角 8px、上下 1px 发丝线 rgba(0,0,0,0.1)；每个列表项高 56px、左右 padding 16px、标题 17px rgba(0,0,0,0.9)、右侧值 14px rgba(0,0,0,0.55)；底部一个 48px 高的主按钮，背景 #07C160、圆角 8px、白色 17px 文字。全页不出现任何阴影和第二个饱和色。
3. 例：做一个 X 风格的列表页：……
4. 例：做一个 X 风格的搜索页：……
5. 例：做一个 X 风格的确认对话框：……
6. 例：把上面的任何页面切到深色模式：……结构、间距、字号与浅色版完全一致。

### 需人工复核项

- 这里是模板——所有数值都是占位示例。复制本目录后，把这一行替换为该品牌真实的不确定项清单，或写「无」。
- 格式：`[什么值] —— [为什么不确定] —— [来源 URL 或尝试过的来源]`。
- 例：按钮的 hover / pressed / disabled 色值 —— 采样中未观察到填充态按钮的 hover 表现 —— https://example.com

### 来源

- https://example.com/official-token-file
- https://example.com/official-design-spec
