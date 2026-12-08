# 字节 Arco Design DESIGN.md

> B 端中后台的秩序感：#165DFF 蓝、2px 圆角、14px 正文、三级灰阶容器

> 目录：`designs/arco-design/` · 分类：工具与效率

## 1. Visual Theme & Atmosphere

Arco Design 是字节跳动面向企业级中后台的设计系统，它的第一原则是「秩序感」。整屏由一套 10 级灰阶（`#F7F8FA` 到 `#1D2129`）承担全部层级，蓝色 `#165DFF` 只表示「可交互的主操作」。与飞书那种带品牌温度的协作界面不同，Arco 刻意不制造情绪：没有渐变、没有大圆角、没有装饰插画，界面是为高密度表格与表单服务的工具容器。

形态语言极度收敛。按钮、输入框、标签的圆角统一是 `2px`（`--border-radius-small`），卡片边框是 `1px`；只有弹出层和表格用 `4px`（`--border-radius-medium`），大容器才用 `8px`（`--border-radius-large`）。圆角每升一级都对应一层容器深度，这套「2 / 4 / 8」的固定台阶是 Arco 区别于钉钉（更圆润、更大圆角）和飞书（更轻、更多留白）的辨识点。

色彩体系是「色板即语义」。主色 arcoblue、成功 green、警示 orange、危险 red 各自生成 1–10 十档，档位含义被写死：6 = 常规、5 = hover、7 = 点击、4 = 特殊场景、3 = 一般禁用、2 = 文字禁用、1 = 白底悬浮。生成界面时不要自己调色，直接引用档位。深色模式不是反色，而是另一套完整的灰阶（`#17171A` → `#F6F6F6`）与重新生成的色板。

主题定制能力是 Arco 的核心卖点。全部色值、圆角、字号都以 CSS 变量挂在 `body` 上（`--primary-6`、`--gray-3`、`--border-radius-small`…），业务方可以在运行时替换整套 token 而不改组件代码。所以写 Arco 风格界面时，必须用变量而不是硬编码色值——这是它与 Ant Design（同样支持 token 但默认观感更重）在工程层面的最大差异。

**关键词：** B 端中后台 / 理性 / 秩序感 / 蓝色主导 / 2px 圆角 / token 变量驱动 / 三级容器灰阶

**情绪：** 克制 / 专业 / 清晰 / 可预期

**信息密度：** 高。默认 32px 控件高度、14px 正文，表格单元格上下 padding 9px，一屏可容纳 12–15 行数据行或 8–10 个表单项。

**设计哲学：**

- 层级靠灰阶不靠阴影：容器从 `#FFFFFF` 到 `#F7F8FA` 再到 `#F2F3F5`，靠色差完成分层。
- 一个强调色原则：全屏只有 arcoblue `#165DFF` 是饱和的交互色，其余颜色全部承担状态语义。
- 圆角是刻度不是风格：2px 控件、4px 弹层、8px 大容器，不允许出现 12px 以上。
- 尺寸成体系：控件高度 24 / 28 / 32 / 36px 四档，全部是 4px 的整数倍。
- 状态用色阶表达：hover 用 5 档、active 用 7 档、disabled 用 3 档，不用透明度遮罩。
- 一切可替换：色值、圆角、字号必须走 CSS 变量，保证主题可整体切换。

**Key Characteristics:**

- 主色 arcoblue-6 `#165DFF`（`--arcoblue-6`），hover `#4080FF`（5 档），active `#0E42D2`（7 档）
- 十级灰阶：`#F7F8FA` / `#F2F3F5` / `#E5E6EB` / `#C9CDD4` / `#A9AEB8` / `#86909C` / `#6B7785` / `#4E5969` / `#272E3B` / `#1D2129`
- 正文 14px（`@font-size-body-3`），辅助 12px（`@font-size-body-1`），标题 16 / 20 / 24px
- 圆角三档：small 2px、medium 4px、large 8px、circle 50%
- 控件高度四档：mini 24px、small 28px、default 32px、large 36px
- 行高基准 `@line-height-base: 1.5715`（14px 正文对应 22px）
- 深色模式容器：`#17171A` 整体背景 / `#232324` 一级容器 / `#2A2A2B` 二级 / `#313132` 三级 / `#373739` 弹层
- 阴影三级：shadow1 `0 0 5px rgba(0,0,0,0.1)`、shadow2 `0 0 10px`、shadow3 `0 0 20px`
- 动效时长五档 0.1 / 0.2 / 0.3 / 0.4 / 0.5s，标准缓动 `cubic-bezier(0.34, 0.69, 0.1, 1)`

## 2. Color Palette & Roles

色值取自官方仓库 `arco-design/arco-design-vue` 的 `components/style/color/colors.less`（色板种子值）、`theme/global.less`（语义 token 与深色配对），以及官方发布的 `@arco-design/web-vue@2.59.0` 产物 `dist/arco.css`（色板 1–10 档的最终 RGB 值）。种子色在 less 里只写了 6 档，其余档位由 `@arco-design/color` 的 `generate()` 运行时算出，因此 1–5、7–10 档的 hex 以官方编译产物为准。

### 品牌与功能色（主色 arcoblue）

档位语义由官方 token 文档 `pages/token/tokens.ts` 定义：6 常规、5 hover、7 click、4 特殊场景、3 一般禁用、2 文字禁用、1 白底悬浮。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| arcoblue-6 主色 | `#165DFF` | `--arcoblue-6` / `--primary-6`，主按钮、链接、选中态、选中边框 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| arcoblue-5 hover | `#4080FF` | `--primary-5`，主按钮 hover 背景 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| arcoblue-7 active | `#0E42D2` | `--primary-7`，主按钮点击态 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| arcoblue-4 特殊场景 | `#6AA1FF` | `--primary-4`，深色背景上的强调、深色模式次级 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| arcoblue-3 一般禁用 | `#94BFFF` | `--primary-3`，禁用按钮背景、focus 环 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| arcoblue-2 文字禁用 | `#BEDAFF` | `--primary-2`，禁用文字、浅底描边 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| arcoblue-1 白底悬浮 | `#E8F3FF` | `--primary-1`，选中行底色、浅蓝标签底 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| blue-6 信息蓝 | `#3491FA` | `--blue-6`，信息态、非品牌蓝的独立强调 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |

### 状态色（success / warning / danger）

状态色的 6 档种子值直接写在 colors.less 中，其余档位同样由 generate() 生成。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| success-6 成功 | `#00B42A` | `--green-6` / `--success-6`，成功提示、通过态 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| warning-6 警示 | `#FF7D00` | `--orange-6` / `--warning-6`，警告提示 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| danger-6 危险 | `#F53F3F` | `--red-6` / `--danger-6`，错误提示、删除按钮 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| orangered-6 | `#F77234` | `--orangered-6`，强警示档（介于 red 与 orange） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| gold-6 | `#F7BA1E` | `--gold-6`，等级/徽章类金色 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| success-1 浅底 | `#E8FFEA` | `--green-1`，成功态浅色背景（secondary 按钮底） | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| warning-1 浅底 | `#FFF7E8` | `--orange-1`，警示态浅色背景 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| danger-1 浅底 | `#FFECE8` | `--red-1`，错误态浅色背景、输入框错误底色 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |

### 中性灰阶 gray-1 ~ gray-10

Arco 的层级机制全部由这十档承担：填充色、边框色、文字色都是它的别名（neutral-1..10）。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| gray-1 | `#F7F8FA` | `--color-neutral-1` / `--color-fill-1`，最浅填充、斑马纹、hover 行底 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| gray-2 | `#F2F3F5` | `--color-neutral-2` / `--color-fill-2`，常规填充、表头底色、输入框底色 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| gray-3 | `#E5E6EB` | `--color-neutral-3` / `--color-border`，默认边框、分割线 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| gray-4 | `#C9CDD4` | `--color-neutral-4`，深边框、置灰文字（text-4） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| gray-5 | `#A9AEB8` | `--color-neutral-5`，排序图标默认色、禁用边框 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| gray-6 | `#86909C` | `--color-neutral-6` / `--color-text-3`，次要信息、占位符 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| gray-8 | `#4E5969` | `--color-neutral-8` / `--color-text-2`，正文次强调 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |
| gray-10 | `#1D2129` | `--color-neutral-10` / `--color-text-1`，标题与正文主色 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less) |

### 背景、填充与语义别名

语义层不直接给色值，而是引用 neutral 灰阶；这一层的价值在于深色模式下整体换映射。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| color-bg-1 整体背景 | `#FFFFFF` | `--color-bg-1`，页面整体背景（浅色模式五级容器全为 #FFF） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| color-bg-2 一级容器 | `#FFFFFF` | `--color-bg-2`，卡片、表格 body 背景 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| color-fill-2 常规填充 | `#F2F3F5` | `--color-fill-2`，输入框底色、secondary 按钮底色 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| color-secondary 次按钮底 | `#F2F3F5` | `--color-secondary`，secondary 按钮默认背景（hover `#E5E6EB`、active `#C9CDD4`） | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| color-border 边框 | `#E5E6EB` | `--color-border` = `--gray-3`，卡片、表格、分割线 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| color-text-1 标题 | `#1D2129` | `--color-text-1` = `--color-neutral-10` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| color-text-4 置灰 | `#C9CDD4` | `--color-text-4` = `--color-neutral-4`，禁用文字 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| mask-color-bg 蒙层 | `rgba(29,33,41,0.6)` | 弹层蒙层，`rgba(@gray-10, 60%)` | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |

### 深色模式（Dark Mode）

Arco 的深色模式是完整独立的一套变量（`body[arco-theme='dark']`）：灰阶从「浅→深」整体反转为「深→浅」，品牌色与状态色的 1–10 档也由 `color-palette-dark()` 重新生成，而不是简单反色。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 整体背景 bg-1 | `#FFFFFF` | `#17171A` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 一级容器 bg-2 | `#FFFFFF` | `#232324` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 二级容器 bg-3 | `#FFFFFF` | `#2A2A2B` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 三级容器 bg-4 | `#FFFFFF` | `#313132` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 弹层 bg-5 | `#FFFFFF` | `#373739` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 标题文字 text-1 | `#1D2129` | `rgba(255,255,255,0.9)` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 次强调 text-2 | `#4E5969` | `rgba(255,255,255,0.7)` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 次要信息 text-3 | `#86909C` | `rgba(255,255,255,0.5)` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 置灰信息 text-4 | `#C9CDD4` | `rgba(255,255,255,0.3)` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 填充 fill-2 | `#F2F3F5` | `rgba(255,255,255,0.08)` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 边框 border | `#E5E6EB` | `#333335` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 主色 arcoblue-6 | `#165DFF` | `#3C7EFF` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 危险 red-6 | `#F53F3F` | `#F76965` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 成功 green-6 | `#00B42A` | `#27C346` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 警示 orange-6 | `#FF7D00` | `#FF9626` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| 灰阶 gray-1 | `#F7F8FA` | `#17171A` | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |

## 3. Typography Rules

### 字体族

```css
font-family: Inter, -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "noto sans", "Microsoft YaHei", "Helvetica Neue", Helvetica, Arial, sans-serif;
```

数字专用字体族：

```css
font-family: Consolas, Menlo;
```

官方 `theme/index.less` 声明 `@font-family: Inter, "-apple-system", BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "noto sans", "Microsoft YaHei", "Helvetica Neue", Helvetica, Arial, sans-serif`，西文首选 Inter（字节自研的界面字体），中文回落到苹方 / 冬青黑体 / 思源 / 微软雅黑。代码块用 `@code-family: Consolas, Menlo`。Inter 未加载时页面不会崩，但会退化成系统西文字体，视觉密度略变。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| font-size-display-3 | 56px | 需人工复核 | 需人工复核 | 运营标题-大（数据大屏） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-display-2 | 48px | 需人工复核 | 需人工复核 | 运营标题-中 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-display-1 | 36px | 需人工复核 | 需人工复核 | 运营标题-小 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-title-3 | 24px | 需人工复核 | 需人工复核 | 标题-大（页面主标题） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-title-2 | 20px | 需人工复核 | 需人工复核 | 标题-中（卡片/弹窗标题） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-title-1 | 16px | 500 | 1.5715 | 标题-小（卡片标题、Modal 头部） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-body-3 | 14px | 400 | 1.5715 | 全局正文基准、按钮文字、输入框、表格单元格 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-body-2 | 13px | 400 | 1.5715 | 正文-常规-小（密集表格） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-body-1 | 12px | 400 | 1.5715 | 辅助文案 / 次要文案 / mini 按钮 / 输入框字数提示 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| font-size-caption | 12px | 400 | 1.5715 | 水印文本 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| Tag 文字 | 12px | 500 | 1.5715 | 标签文字（`@tag-text-font-weight: 500`） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/button/style/token.less) |
| Table 表头 | 14px | 500 | 1.5715 | 表格 header 文字（`@table-font-weight-header-text: 500`） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/table/style/token.less) |

### 排版原则

- **14px 是 Arco 的正文基准**（`@font-size-body: 14px`，写在 body 上）。按钮、输入框、表格单元格全部对齐 14px，层级靠字重与灰阶拉开。
- **行高统一 `@line-height-base: 1.5715`**，14px 文本实际行高 22px。这是 Arco 表格行高稳定的原因，不要改成 1.5 或 1.6。
- **字重以 400 为默认**：按钮、输入框、表格 body 都是 400，只有卡片标题、表格表头、标签用 500。
- **字号阶梯是「标题 / 正文 / 展示」三段式**：display（36/48/56）、title（16/20/24）、body（12/13/14）。中后台页面几乎只用 title-1 与 body-3。
- **表格可以降一档**：需要更高密度时把单元格字号从 14px 换成 13px（body-2），行高不变。
- **不要用 700 以上字重做界面文字**：官方 token 虽定义了 100–900 全档，但组件实现里只出现 400 与 500。

## 4. Component Stylings

### 按钮 Button

四档高度（24/28/32/36px）+ 五种类型（primary / secondary / outline / dashed / text），圆角统一 2px。

| 状态 | 表现 |
|---|---|
| primary default | 背景 `rgb(var(--primary-6))` 即 `#165DFF`，文字 `#FFFFFF`，边框 transparent，字重 400 |
| primary hover | 背景 `rgb(var(--primary-5))` 即 `#4080FF`，文字 `#FFFFFF` |
| primary active | 背景 `rgb(var(--primary-7))` 即 `#0E42D2`；`:active` 时 transition 被置为 none，点击立即变色 |
| primary focus-visible | `box-shadow: 0 0 0 0.25em rgb(var(--primary-3))`，即外扩 0.25em 的 `#94BFFF` 光环 |
| primary disabled | 背景 `var(--color-primary-light-3)` 即 `#94BFFF`，文字仍为 `#FFFFFF`，cursor: not-allowed |
| secondary default | 背景 `var(--color-secondary)` `#F2F3F5`，文字 `var(--color-text-2)` `#4E5969` |
| secondary hover / active | hover 背景 `#E5E6EB`（neutral-3），active 背景 `#C9CDD4`（neutral-4） |
| outline | 背景透明，边框与文字均为 `rgb(var(--primary-6))` `#165DFF`；hover 全部换 5 档、active 换 7 档 |
| text | 背景透明、文字 `#165DFF`；hover 背景 `var(--color-fill-2)` `#F2F3F5`，active 背景 `var(--color-fill-3)` `#E5E6EB` |
| loading | 叠加一层 `#fff` 的 `::before` 遮罩，opacity 0.4，圆角继承按钮 |

```css
.arco-btn{
  display:inline-flex; align-items:center; justify-content:center;
  height:32px; padding:0 15px;
  font-size:14px; font-weight:400; line-height:1.5715;
  border-radius:var(--border-radius-small); /* 2px */
  transition:all 0.1s cubic-bezier(0,0,1,1);
}
.arco-btn-primary{ color:#fff; background:rgb(var(--primary-6)); border:1px solid transparent; }
.arco-btn-primary:hover{ background:rgb(var(--primary-5)); }
.arco-btn-primary:active{ background:rgb(var(--primary-7)); transition:none; }
.arco-btn-primary:focus-visible{ box-shadow:0 0 0 .25em rgb(var(--primary-3)); }
.arco-btn-size-mini{ height:24px; padding:0 11px; font-size:12px; }
.arco-btn-size-large{ height:36px; padding:0 19px; }
```

**HTML 结构：**

```html
<div class="arco-btn-group" role="group" aria-label="订单操作">
  <button type="button" class="arco-btn arco-btn-primary arco-btn-size-medium">
    新建订单
  </button>
  <button type="button" class="arco-btn arco-btn-secondary arco-btn-size-medium">
    导出数据
  </button>
  <button type="button" class="arco-btn arco-btn-outline arco-btn-size-medium">
    查看详情
  </button>
  <button type="button" class="arco-btn arco-btn-text arco-btn-size-medium">
    稍后处理
  </button>
</div>
<div class="arco-btn-group" role="group" aria-label="尺寸档位">
  <button type="button" class="arco-btn arco-btn-secondary arco-btn-size-mini">24px</button>
  <button type="button" class="arco-btn arco-btn-secondary arco-btn-size-small">28px</button>
  <button type="button" class="arco-btn arco-btn-secondary arco-btn-size-medium">32px</button>
  <button type="button" class="arco-btn arco-btn-secondary arco-btn-size-large">36px</button>
</div>
<button type="button" class="arco-btn arco-btn-primary arco-btn-size-medium arco-btn-status-danger">
  删除订单
</button>
<button type="button" class="arco-btn arco-btn-primary arco-btn-size-medium arco-btn-loading"
        aria-busy="true" aria-live="polite">
  <span class="arco-btn-icon"><span class="arco-icon arco-icon-loading arco-icon-spin" aria-hidden="true"></span></span>
  正在提交
</button>
<button type="button" class="arco-btn arco-btn-primary arco-btn-size-medium arco-btn-disabled"
        disabled aria-disabled="true">
  权限不足
</button>
<a href="/order/detail" class="arco-btn arco-btn-link arco-btn-size-medium" role="button">
  打开订单详情
</a>
```

**React（官方包）：**

```jsx
import { Button, Space } from '@arco-design/web-react';
import '@arco-design/web-react/dist/css/arco.css';

// 主题定制：覆盖 Arco 的 CSS 变量（值取自本 spec 色板），不改组件源码
const themeCss = `
:root{
  --arcoblue-6: 22,93,255;   /* #165DFF 主色 */
  --arcoblue-5: 64,128,255;  /* #4080FF hover */
  --arcoblue-7: 14,66,210;   /* #0E42D2 active */
  --arcoblue-1: 232,243,255; /* #E8F3FF 浅底 */
  --border-radius-small: 2px;
}
`;

export default function OrderActions({ submitting, onCreate, onExport, onCancel }) {
  return (
    <>
      <style>{themeCss}</style>
      <Space size={12} role="group" aria-label="订单操作">
        <Button
          type="primary"
          size="medium"
          loading={submitting}
          loadingFixedWidth
          onClick={onCreate}
        >
          新建订单
        </Button>
        <Button type="secondary" size="medium" onClick={onExport}>
          导出数据
        </Button>
        <Button type="outline" size="medium">查看详情</Button>
        <Button type="text" size="medium" onClick={onCancel}>稍后处理</Button>
        <Button type="primary" status="danger" size="medium">删除订单</Button>
        <Button type="secondary" size="medium" disabled>权限不足</Button>
        <Button type="primary" size="mini">24px 档</Button>
        <Button type="primary" size="large" long>通栏提交</Button>
      </Space>
    </>
  );
}
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Button, Space } from '@arco-design/web-vue';
import '@arco-design/web-vue/dist/arco.css';

const submitting = ref(false);

function createOrder() {
  submitting.value = true;
  setTimeout(() => { submitting.value = false; }, 1500);
}
</script>

<template>
  <!-- 主题定制：覆盖 Arco 的 CSS 变量（值取自本 spec 色板），不改组件源码 -->
  <Space :size="12" role="group" aria-label="订单操作">
    <a-button
      type="primary"
      size="medium"
      :loading="submitting"
      :loading-fixed-width="true"
      @click="createOrder"
    >
      新建订单
    </a-button>
    <a-button type="secondary" size="medium">导出数据</a-button>
    <a-button type="outline" size="medium">查看详情</a-button>
    <a-button type="text" size="medium">稍后处理</a-button>
    <a-button type="primary" status="danger" size="medium">删除订单</a-button>
    <a-button type="secondary" size="medium" disabled>权限不足</a-button>
    <a-button type="primary" size="mini">24px 档</a-button>
    <a-button type="primary" size="large" long>通栏提交</a-button>
  </Space>
</template>

<style>
:root{
  --arcoblue-6: 22,93,255;   /* #165DFF 主色 */
  --arcoblue-5: 64,128,255;  /* #4080FF hover */
  --arcoblue-7: 14,66,210;   /* #0E42D2 active */
  --arcoblue-1: 232,243,255; /* #E8F3FF 浅底 */
  --border-radius-small: 2px;
}
</style>
```

- 高度四档：mini 24px / small 28px / medium(default) 32px / large 36px，对应 `@size-6` ~ `@size-9`。
- 水平 padding：mini 11px、small 15px、default 15px、large 19px。
- 图标与文字间距：mini 4px、small 6px、default 8px、large 8px。
- 圆角固定 `var(--border-radius-small)` = 2px；`shape-round` 变体用 `calc(height * 0.5)`，即 32px 按钮为 16px。
- 两个汉字的按钮文字会加 `letter-spacing: 0.3em` 并右移 `-0.3em` 视觉居中（`.arco-btn-two-chinese-chars`）。
- 按钮组（`.arco-btn-group`）内相邻按钮去圆角，primary/secondary 之间用 1px `hover` 色分隔。

### 输入框 Input

默认无边框、灰底；聚焦时底色变白并出现主色边框。

| 状态 | 表现 |
|---|---|
| default | 背景 `var(--color-fill-2)` `#F2F3F5`，边框 transparent，文字 `var(--color-text-1)` `#1D2129` |
| hover | 背景 `var(--color-fill-3)` `#E5E6EB` |
| focus | 背景 `var(--color-bg-2)` `#FFFFFF`，边框 `rgb(var(--primary-6))` `#165DFF`，外发光 `var(--color-primary-light-2)` `#BEDAFF` |
| disabled | 背景保持 `#F2F3F5`，文字 `var(--color-text-4)` `#C9CDD4` |
| error | 背景 `var(--color-danger-light-1)` `#FFECE8`，聚焦边框 `rgb(var(--danger-6))` `#F53F3F` |
| placeholder | 文字色 `var(--color-text-3)` `#86909C` |

```css
.arco-input{
  height:32px; padding:0 12px;
  font-size:14px; line-height:1.5715;
  color:var(--color-text-1);
  background:var(--color-fill-2);      /* #F2F3F5 */
  border:1px solid transparent;
  border-radius:var(--border-radius-small); /* 2px */
}
.arco-input:hover{ background:var(--color-fill-3); }
.arco-input:focus{ background:var(--color-bg-2); border-color:rgb(var(--primary-6)); box-shadow:0 0 0 2px var(--color-primary-light-2); }
.arco-input::placeholder{ color:var(--color-text-3); }
```

**HTML 结构：**

```html
<label class="arco-form-item-label" for="order-no">订单编号</label>
<span class="arco-input-wrapper">
  <span class="arco-input-prefix">
    <span class="arco-icon arco-icon-plus" aria-hidden="true"></span>
  </span>
  <input id="order-no" type="text" class="arco-input arco-input-size-medium"
         placeholder="搜索订单号" maxlength="32" autocomplete="off">
  <span class="arco-input-suffix">
    <span class="arco-input-word-limit">0/32</span>
  </span>
</span>
<span class="arco-input-wrapper arco-input-focus">
  <input type="text" class="arco-input arco-input-size-medium" value="SO-20261120-0042"
         aria-label="客户名称" readonly>
</span>
<span class="arco-input-wrapper arco-input-error">
  <input type="text" class="arco-input arco-input-size-medium" value="abc"
         aria-invalid="true" aria-describedby="order-no-msg">
</span>
<span id="order-no-msg" class="arco-form-item-message" role="alert">
  订单编号只能包含数字与连字符
</span>
<span class="arco-input-wrapper arco-input-disabled">
  <input type="text" class="arco-input arco-input-size-medium" value="已归档订单"
         disabled aria-disabled="true">
</span>
```

**React（官方包）：**

```jsx
import { useState } from 'react';
import { Input, Form } from '@arco-design/web-react';
import '@arco-design/web-react/dist/css/arco.css';

export default function OrderFilter() {
  const [orderNo, setOrderNo] = useState('');

  return (
    <Form layout="inline">
      <Form.Item label="订单编号" field="orderNo">
        <Input
          allowClear
          maxLength={32}
          showWordLimit
          placeholder="搜索订单号"
          value={orderNo}
          onChange={setOrderNo}
          prefix={<span className="arco-icon arco-icon-plus" aria-hidden="true" />}
        />
      </Form.Item>
      <Form.Item label="归档订单" disabled>
        <Input value="已归档订单" disabled />
      </Form.Item>
    </Form>
  );
}

// 主题定制：把输入框底色与边框写回 Arco 变量，而不是改 .arco-input 源码
// :root{ --color-fill-2: #F2F3F5; --color-fill-3: #E5E6EB; --color-border: #E5E6EB; }
// 深色：body[arco-theme='dark']{ --color-fill-2: rgba(255,255,255,0.08); }
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Input, Form } from '@arco-design/web-vue';
import '@arco-design/web-vue/dist/arco.css';

const orderNo = ref('');
</script>

<template>
  <a-form layout="inline">
    <a-form-item label="订单编号" field="orderNo">
      <a-input
        v-model="orderNo"
        allow-clear
        :max-length="32"
        show-word-limit
        placeholder="搜索订单号"
      >
        <template #prefix>
          <span class="arco-icon arco-icon-plus" aria-hidden="true"></span>
        </template>
      </a-input>
    </a-form-item>
    <a-form-item label="归档订单" disabled>
      <a-input model-value="已归档订单" disabled />
    </a-form-item>
  </a-form>
</template>

<style>
/* 主题定制：覆盖 Arco 变量，不改 .arco-input 源码 */
:root{
  --color-fill-2: #F2F3F5;   /* 输入框默认底色 */
  --color-fill-3: #E5E6EB;   /* hover 底色 */
  --color-border: #E5E6EB;   /* 边框 / 分割线 */
}
body[arco-theme='dark']{
  --color-fill-2: rgba(255,255,255,0.08);
  --color-fill-3: rgba(255,255,255,0.12);
  --color-border: #333335;
}
</style>
```

- 高度与按钮同档：mini 24px / small 28px / default 32px / large 36px。
- 水平 padding `@input-padding-horizontal: @spacing-6` = 12px。
- mini 档字号降到 12px，其余三档都是 14px。
- 圆角 2px；前后缀 addon 之间用 1px `var(--color-neutral-3)` 分隔。
- 字数提示、清除图标、眼睛图标尺寸：default/small/large 为 14px，mini 为 12px。

### 卡片 Card

默认无边框无圆角（纯色块）；加 `bordered` 才出现 1px 边框 + 2px 圆角。

| 状态 | 表现 |
|---|---|
| default（无边框） | 背景 `var(--color-bg-2)` `#FFFFFF`，`border-radius: var(--border-radius-none)` = 0 |
| bordered | `border: 1px solid var(--color-neutral-3)` `#E5E6EB`，`border-radius: var(--border-radius-small)` 2px |
| hoverable hover | `box-shadow: 0 4px 10px rgb(var(--gray-2))`，即 `#F2F3F5` 色阴影，transition 0.2s 线性 |
| hoverable hover（dark） | `box-shadow: 0 4px 10px rgba(var(--gray-1), 40%)` |
| loading | body 内容居中并隐藏溢出，等待骨架 |

```css
.arco-card{ background:var(--color-bg-2); border-radius:0; transition:box-shadow .2s cubic-bezier(0,0,1,1); }
.arco-card-bordered{ border:1px solid var(--color-neutral-3); border-radius:var(--border-radius-small); }
.arco-card-header{ height:46px; padding:10px 16px; border-bottom:1px solid var(--color-neutral-3); }
.arco-card-header-title{ font-size:16px; font-weight:500; color:var(--color-text-1); }
.arco-card-body{ padding:16px; font-size:14px; color:var(--color-text-2); }
.arco-card-hoverable:hover{ box-shadow:0 4px 10px rgb(var(--gray-2)); }
```

**HTML 结构：**

```html
<div class="arco-card arco-card-size-medium arco-card-bordered arco-card-hoverable">
  <div class="arco-card-header">
    <div class="arco-card-header-title">订单列表</div>
    <div class="arco-card-header-extra">
      <a href="/order/all" class="arco-btn arco-btn-text arco-btn-size-mini" role="button">全部订单</a>
    </div>
  </div>
  <div class="arco-card-body">
    <p>今日新增订单 128 笔，待发货 37 笔，已完成 91 笔。</p>
    <p>数据每 5 分钟同步一次，统计口径以支付成功时间为准。</p>
  </div>
  <div class="arco-card-actions">
    <div class="arco-card-actions-right">
      <span class="arco-card-actions-item">
        <button type="button" class="arco-btn arco-btn-secondary arco-btn-size-small">导出数据</button>
      </span>
      <span class="arco-card-actions-item">
        <button type="button" class="arco-btn arco-btn-primary arco-btn-size-small">新建订单</button>
      </span>
    </div>
  </div>
</div>
<div class="arco-card arco-card-size-small" role="region" aria-label="数据概览">
  <div class="arco-card-body">
    <span class="arco-card-meta-description">本月成交额</span>
    <span class="arco-card-meta-title">¥ 1,284,300</span>
  </div>
</div>
```

**React（官方包）：**

```jsx
import { Card, Button, Space } from '@arco-design/web-react';
import '@arco-design/web-react/dist/css/arco.css';

export default function OrderCard({ stats }) {
  return (
    <Card
      title="订单列表"
      bordered
      hoverable
      size="medium"
      extra={
        <a href="/order/all" className="arco-btn arco-btn-text arco-btn-size-mini" role="button">
          全部订单
        </a>
      }
      actions={[
        <Button key="export" type="secondary" size="small">导出数据</Button>,
        <Button key="create" type="primary" size="small">新建订单</Button>,
      ]}
    >
      <p>今日新增订单 {stats.created} 笔，待发货 {stats.pending} 笔。</p>
      <p>数据每 5 分钟同步一次，统计口径以支付成功时间为准。</p>
    </Card>
  );
}

// 主题定制：卡片层级靠填充色与 1px 边框，hover 阴影走官方 token
// :root{ --color-bg-2: #FFFFFF; --color-neutral-3: #E5E6EB; --border-radius-small: 2px; }
// body[arco-theme='dark']{ --color-bg-2: #232324; --color-neutral-3: #333335; }
```

**Vue 3（官方包）：**

```vue
<script setup>
import { Card, Button } from '@arco-design/web-vue';
import '@arco-design/web-vue/dist/arco.css';

defineProps({
  created: { type: Number, default: 128 },
  pending: { type: Number, default: 37 },
});
</script>

<template>
  <a-card title="订单列表" bordered hoverable size="medium">
    <template #extra>
      <a href="/order/all" class="arco-btn arco-btn-text arco-btn-size-mini" role="button">全部订单</a>
    </template>
    <p>今日新增订单 {{ created }} 笔，待发货 {{ pending }} 笔。</p>
    <p>数据每 5 分钟同步一次，统计口径以支付成功时间为准。</p>
    <template #actions>
      <a-button type="secondary" size="small">导出数据</a-button>
      <a-button type="primary" size="small">新建订单</a-button>
    </template>
  </a-card>
</template>

<style>
/* 主题定制：只覆盖 Arco 变量，不给卡片加自定义阴影 */
:root{
  --color-bg-2: #FFFFFF;
  --color-neutral-3: #E5E6EB;
  --border-radius-small: 2px;
}
body[arco-theme='dark']{
  --color-bg-2: #232324;
  --color-neutral-3: #333335;
}
</style>
```

- 默认尺寸 header 高 46px，title 16px / 500，extra 14px 且为主色 `#165DFF`。
- 默认尺寸 body padding 16px（`@spacing-7`），small 尺寸 body padding 12px。
- 小尺寸（`size-small`）header 高 40px（`@size-10`），title 仍是 16px。
- footer 与 action 区域上间距 20px（`@spacing-8`），action 项之间 12px。
- 卡片标题下边框 1px `var(--color-neutral-3)`。

### 表格 Table

中后台的核心组件。表头灰底 + 500 字重，body 白底 + 400 字重，圆角 4px。

| 状态 | 表现 |
|---|---|
| header cell | 背景 `var(--color-neutral-2)` `#F2F3F5`，文字 `rgb(var(--gray-10))` `#1D2129`，字重 500 |
| body cell | 背景 `var(--color-bg-2)` `#FFFFFF`，文字 `#1D2129`，下边框 1px `#E5E6EB` |
| row hover | 背景 `var(--color-fill-1)` `#F7F8FA` |
| row checked / active | 背景 `var(--color-fill-1)` `#F7F8FA`（深色模式下为 `var(--color-neutral-2)`） |
| stripe 斑马纹 | 偶数行背景 `var(--color-fill-1)` `#F7F8FA` |
| sorted header | 背景 `var(--color-neutral-3)` `#E5E6EB`；排序图标激活态为 `rgb(var(--primary-6))` `#165DFF` |
| expand content | 展开行背景 `var(--color-fill-1)` `#F7F8FA` |
| fixed column 阴影 | 左侧 `inset 6px 0 8px -3px rgba(0,0,0,0.15)`，右侧 `inset -6px 0 8px -3px rgba(0,0,0,0.15)` |

```css
.arco-table-th{ padding:9px 16px; font-size:14px; font-weight:500; color:rgb(var(--gray-10)); background:var(--color-neutral-2); }
.arco-table-td{ padding:9px 16px; font-size:14px; color:rgb(var(--gray-10)); background:var(--color-bg-2); border-bottom:1px solid var(--color-neutral-3); }
.arco-table-container{ border-radius:var(--border-radius-medium); /* 4px */ }
.arco-table-hover .arco-table-tr:hover .arco-table-td{ background:var(--color-fill-1); }
.arco-table-stripe .arco-table-tr:nth-child(even) .arco-table-td{ background:var(--color-fill-1); }
```

**HTML 结构：**

```html
<div class="arco-table arco-table-container arco-table-size-medium arco-table-hover arco-table-stripe">
  <div class="arco-table-content">
    <table class="arco-table-element" cellpadding="0" cellspacing="0">
      <thead>
        <tr class="arco-table-tr">
          <th class="arco-table-th" scope="col">
            <span class="arco-table-cell arco-table-cell-with-sorter">
              <span class="arco-table-th-title">订单编号</span>
              <span class="arco-table-sorter" aria-hidden="true">
                <div class="arco-table-sorter-icon"><span class="arco-icon arco-icon-caret-up"></span></div>
                <div class="arco-table-sorter-icon"><span class="arco-icon arco-icon-caret-down"></span></div>
              </span>
            </span>
          </th>
          <th class="arco-table-th" scope="col">
            <span class="arco-table-cell"><span class="arco-table-th-title">客户名称</span></span>
          </th>
          <th class="arco-table-th arco-table-th-align-right" scope="col">
            <span class="arco-table-cell arco-table-cell-align-right">
              <span class="arco-table-th-title">订单金额</span>
            </span>
          </th>
          <th class="arco-table-th" scope="col">
            <span class="arco-table-cell"><span class="arco-table-th-title">状态</span></span>
          </th>
        </tr>
      </thead>
      <tbody>
        <tr class="arco-table-tr arco-table-tr-checked" aria-selected="true">
          <td class="arco-table-td"><span class="arco-table-cell"><span class="arco-table-td-content">SO-20261120-0041</span></span></td>
          <td class="arco-table-td"><span class="arco-table-cell"><span class="arco-table-td-content">深圳前海优选供应链</span></span></td>
          <td class="arco-table-td"><span class="arco-table-cell arco-table-cell-align-right"><span class="arco-table-td-content">¥ 3,060.00</span></span></td>
          <td class="arco-table-td"><span class="arco-table-cell"><span class="arco-table-td-content">已完成</span></span></td>
        </tr>
      </tbody>
    </table>
  </div>
</div>
<div class="arco-table-pagination" role="navigation" aria-label="订单分页">共 128 条，每页 20 条</div>
```

- 单元格 padding：large/default 上下 9px、middle 7px、small 5px、mini 2px；左右统一 16px。
- mini 档字号降到 12px，其余三档都是 14px（表头与 body 同字号，只靠字重区分）。
- 表格圆角 `var(--border-radius-medium)` = 4px；筛选弹层圆角同为 4px。
- 选择列、展开列、拖拽列固定宽 40px；body 最小宽 40px。
- 排序图标宽 14px 高 8px，字号 12px；筛选图标区宽 24px、字号 16px。
- 分页器在表格下方，右对齐，上间距 12px（`@table-spacing-pagination-margin`）。

### 标签 Tag

12px / 500 的小徽章，四档高度，默认圆角 2px；彩色标签采用「浅底 + 同色文字」。

| 状态 | 表现 |
|---|---|
| default | 背景 `var(--color-fill-2)` `#F2F3F5`，文字 `var(--color-text-1)` `#1D2129`，边框 transparent |
| default hover | 背景 `var(--color-fill-3)` `#E5E6EB` |
| arcoblue | 背景 `rgb(var(--arcoblue-1))` `#E8F3FF`，文字 `rgb(var(--arcoblue-6))` `#165DFF`；hover 背景升到 2 档 `#BEDAFF` |
| green | 背景 `#E8FFEA`，文字 `#00B42A`；hover 背景 2 档 `#AFF0B5` |
| red | 背景 `#FFECE8`，文字 `#F53F3F`；hover 背景 2 档 `#FDCDC5` |
| gray | 背景 `rgb(var(--gray-2))` `#F2F3F5`，文字 `rgb(var(--gray-6))` `#86909C` |
| bordered | 边框取对应色板的 6 档（如 arcoblue 为 `#165DFF`），背景不变 |

```css
.arco-tag{
  display:inline-flex; align-items:center;
  height:24px; padding:0 8px;
  font-size:12px; font-weight:500;
  border-radius:var(--border-radius-small); /* 2px */
}
.arco-tag-size-small{ height:20px; }
.arco-tag-size-medium{ height:28px; font-size:14px; }
.arco-tag-size-large{ height:32px; font-size:14px; }
.arco-tag-arcoblue{ background:rgb(var(--arcoblue-1)); color:rgb(var(--arcoblue-6)); }
```

**HTML 结构：**

```html
<div class="arco-tag arco-tag-size-medium arco-tag-gray" role="status">全部</div>
<div class="arco-tag arco-tag-size-medium arco-tag-arcoblue" role="status">进行中</div>
<div class="arco-tag arco-tag-size-medium arco-tag-green" role="status">已完成</div>
<div class="arco-tag arco-tag-size-medium arco-tag-orange" role="status">待审核</div>
<div class="arco-tag arco-tag-size-medium arco-tag-red" role="status">已取消</div>
<div class="arco-tag arco-tag-size-medium arco-tag-gold" role="status">会员专享</div>
<div class="arco-tag arco-tag-size-medium arco-tag-arcoblue arco-tag-bordered" role="status">已选中</div>
<span class="arco-tag arco-tag-size-small arco-tag-arcoblue">
  <span class="arco-tag-icon"><span class="arco-icon arco-icon-check" aria-hidden="true"></span></span>
  <span class="arco-tag-text">已实名认证</span>
</span>
<span class="arco-tag arco-tag-size-large arco-tag-red">
  <span class="arco-tag-text">库存告急</span>
  <span class="arco-tag-close-btn" role="button" tabindex="-1" aria-label="移除库存告急标签">
    <span class="arco-icon arco-icon-close" aria-hidden="true"></span>
  </span>
</span>
```

- 四档高度：small 20px、default 24px、medium 28px、large 32px。
- 字号：small/default 12px，medium/large 14px；字重统一 500。
- 水平 padding 8px，上下 padding 0；图标右间距 4px。
- custom（自定义色）标签文字为 `var(--color-white)`，图标 hover 底为 `rgba(255,255,255,0.2)`。

### 模态框 Modal

默认宽 520px、圆角 4px，标题居中 16px。

| 状态 | 表现 |
|---|---|
| default | 宽 520px，`border-radius: var(--border-radius-medium)` 4px，背景 `var(--color-bg-2)` |
| header | 高 48px（`@size-12`），标题 16px / 400，居中，文字 `var(--color-text-1)` |
| content | 上下 padding 24px（`@spacing-9`），左右 20px（`@spacing-8`），字号 14px |
| footer | 上下 padding 16px（`@spacing-7`），按钮左间距 12px（`@spacing-6`） |
| simple 变体 | 宽 400px，左右 padding 32px，上 padding 24px、下 padding 32px，内容上间距 24px，footer 上间距 32px |
| close icon | 右距 16px，字号 12px |

```css
.arco-modal{ width:520px; border-radius:var(--border-radius-medium); /* 4px */ background:var(--color-bg-2); }
.arco-modal-header{ height:48px; padding:0 20px; text-align:center; font-size:16px; color:var(--color-text-1); }
.arco-modal-body{ padding:24px 20px; font-size:14px; }
.arco-modal-footer{ padding:16px 20px; }
.arco-modal-footer .arco-btn + .arco-btn{ margin-left:12px; }
```

**HTML 结构：**

```html
<div class="arco-modal-container" role="dialog" aria-modal="true" aria-labelledby="arco-modal-title">
  <div class="arco-modal-mask"></div>
  <div class="arco-modal-wrapper">
    <div class="arco-modal">
      <div class="arco-modal-header">
        <div class="arco-modal-title arco-modal-title-align-center" id="arco-modal-title">新建订单</div>
        <div class="arco-modal-close-btn" tabindex="-1" role="button" aria-label="Close">
          <span class="arco-icon-hover arco-icon-hover-size-mini">
            <span class="arco-icon arco-icon-close" aria-hidden="true"></span>
          </span>
        </div>
      </div>
      <div class="arco-modal-body">
        <p>请填写客户名称与收货地址，提交后订单将进入「待发货」状态。</p>
        <span class="arco-input-wrapper">
          <input type="text" class="arco-input arco-input-size-medium" placeholder="客户名称" aria-label="客户名称">
        </span>
      </div>
      <div class="arco-modal-footer">
        <button type="button" class="arco-btn arco-btn-secondary arco-btn-size-medium">取消</button>
        <button type="button" class="arco-btn arco-btn-primary arco-btn-size-medium">确认创建</button>
      </div>
    </div>
  </div>
</div>
```

- 默认顶部外边距 `@modal-margin-top: 100px`。
- 边框色 `var(--color-neutral-3)` `#E5E6EB`（bordered 变体）。
- simple 变体用于「确认 / 取消」类短文案，宽度收到 400px。

### 宿主环境规范

Arco Design 是官方开源组件库（`@arco-design/web-react` / `@arco-design/web-vue`），宿主环境这一章要讲的是**主题定制机制**而不是小程序约束：色值、圆角、字号全部以 CSS 变量挂在 `body` 上，业务方在运行时替换整套 token 而不改组件源码。核心变量体系是双层的——色板层 `--arcoblue-1..10`（RGB 三元组，需配合 `rgb(var(--arcoblue-6))` 使用）与语义层 `--primary-6` / `--color-fill-2` / `--color-text-1`（已解析成可直接用的值）。浅色与深色由 `body[arco-theme='dark']` 切换，色板 1–5 / 7–10 档由 `@arco-design/color` 的 `generate()` 在构建期计算，less 源文件里只写 6 档种子。**官方不支持断点**：`theme/breakpoint.less` 与 `components/grid/style/token.less` 均 HTTP 404（见本 spec 的 verify 记录），响应式由业务侧栅格在 JS 层声明。

#### 主题定制：a-config-provider 与 CSS 变量体系

以下变量名与取值全部来自官方 `theme/global.less`、`color/css-variables.less` 与官方产物 `@arco-design/web-vue@2.59.0/dist/arco.css`，可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| 组件名前缀 | `A（默认）/ arco` | `@arco-design/web-vue` 的 `_utils/global-config.js` 声明 `COMPONENT_PREFIX = 'A'`、`CLASS_PREFIX = 'arco'`；`ConfigProvider` 的 `prefixCls` prop 默认 `arco`，可用 `classPrefix` 全局改类名前缀 |
| 主色种子 | `@arcoblue-6: #165dff` | less 里只写 6 档种子；`--arcoblue-6: 22,93,255` 即 `#165DFF`，语义别名 `--primary-6: var(--arcoblue-6)` |
| 色板生成 | `generate()（构建期）` | `@arco-design/color` 的 `generate()` 运行时算出 1–5、7–10 档；light 值如 `--arcoblue-5: 64,128,255`（`#4080FF`）、`--arcoblue-7: 14,66,210`（`#0E42D2`） |
| 深色切换 | `body[arco-theme='dark']` | 由 `color/palette.js` 与 `color/palette-dark.js` 两套色板驱动；`ConfigProvider` 挂 `theme` 时改写 `body` 的 `arco-theme` 属性 |
| 圆角 token | `none 0 / small 2px / medium 4px / large 8px / circle 50%` | `--border-radius-*`，控件用 small、弹层与表格用 medium、大容器用 large |
| 语义层映射 | `--color-fill-2 / --color-text-1 / --color-border` | 语义层不直接给色值而是引用 neutral 灰阶，深色模式下整体换映射（`#F2F3F5` → `rgba(255,255,255,0.08)`） |
| 响应式断点 | `官方不支持` | `theme/breakpoint.less`（HTTP 404）、`components/grid/style/token.less`（HTTP 404）均未找到；`a-grid` 由业务方传 `span` / `xs` / `sm` prop 自行声明断点 |
| 样式入口 | `dist/css/arco.css` | React 包 `@arco-design/web-react/dist/css/arco.css`；Vue 包 `@arco-design/web-vue/dist/arco.css`，两者都已含 `:root` 与 `body[arco-theme='dark']` 两个变量块 |

```css
/* 运行时主题定制：只覆盖 token，不改组件源码 */
:root{
  --arcoblue-6: 22,93,255;    /* #165DFF 主色 */
  --arcoblue-5: 64,128,255;   /* #4080FF hover */
  --arcoblue-7: 14,66,210;    /* #0E42D2 active */
  --arcoblue-1: 232,243,255;  /* #E8F3FF 浅底 */
  --border-radius-small: 2px;
  --border-radius-medium: 4px;
}
/* 语义层跟随色板联动，无需重复声明 */

/* 深色：官方 body[arco-theme='dark'] 已声明整套 dark 值 */
body[arco-theme='dark']{
  --color-bg-1: #17171A;
  --color-bg-2: #232324;
  --color-border: #333335;
}

/* 组件侧只引用变量 */
.arco-btn-primary{ background: rgb(var(--primary-6)); color: #FFFFFF; }
```

- 色板层是 RGB 三元组（`22,93,255`）不是 hex，用的时候必须写 `rgb(var(--arcoblue-6))`；语义层（`--color-fill-2`）已是解析好的值，直接 `var()` 引用。
- 定制主题的正规做法是覆盖 `:root` 下的 token 变量，而不是去改 `.arco-btn-primary { background: ... }` 这类组件样式——后者会被组件的 `:hover` / `:active` 状态规则覆盖。
- 深色不要自己写反色：`palette-dark.js` 已经把 1–10 档整体重算（`--arcoblue-6: 60,126,255` 即 `#3C7EFF`），只切 `body` 的 `arco-theme` 属性即可。
- `a-config-provider` 负责 `prefixCls` / `size` / `locale` / `rtl` 等运行时配置，不负责色值——色值一律走 CSS 变量。
- Arco 没有集中断点变量，任何 `@media` 断点都要业务侧自己声明，属**需人工复核**范畴。

#### 官方包接入与按需引入

两个官方包的入口与样式路径已在 npm 元数据中核实；`@arco-design/web-react@2.66.19` 的 `main` 为 `./lib/index.js`、`module` 为 `./es/index.js`。

| 项 | 值 | 说明 |
|---|---|---|
| React 包 | `@arco-design/web-react` | npm latest `2.66.19`；`es/index.d.ts` 中 `Button` / `Input` / `Card` / `Tag` / `Modal` / `Table` / `ConfigProvider` 均已导出 |
| Vue 3 包 | `@arco-design/web-vue` | npm latest `2.59.0`；组件以 `A` 前缀注册（`app.component(componentPrefix + _Button.name, _Button)`），模板里写 `<a-button>` / `<a-input>` |
| React 样式 | `@arco-design/web-react/dist/css/arco.css` | 已验证可下载（675,982 字节），含完整 `:root` 与 `body[arco-theme='dark']` 变量块 |
| Vue 样式 | `@arco-design/web-vue/dist/arco.css` | 已验证可下载（472,791 字节），与 React 版共用同一套 token 命名 |
| 图标 | `arco-icon-* / IconSearch 等` | React 侧从 `@arco-design/web-react/icon` 导出 `IconSearch` / `IconClose` / `IconPlus` / `IconCaretUp` / `IconCaretDown` / `IconLoading`，渲染为 `<svg class="arco-icon arco-icon-close">` |
| 类名不可改 | `arco-* 前缀` | `getPrefixCls('btn')` 决定 `arco-btn`；组件内部通过类名选择器互相定位状态，替换类名等于破坏组件 |

```css
/* 接入示例：样式必须先于业务样式引入，业务侧只覆盖变量 */
@import '@arco-design/web-react/dist/css/arco.css';

/* 业务主题：覆盖 token，不动组件类名 */
:root{
  --arcoblue-6: 22,93,255;
  --color-fill-2: #F2F3F5;
  --color-border: #E5E6EB;
}
```

- 样式表要在业务样式之前引入，否则自定义 token 会被官方默认值覆盖。
- 按需引入时每个组件有独立 `style/css.js`（如 `es/Button/style/css.js`），可配合 `babel-plugin-import` 使用。
- 换主题色只需改 `--arcoblue-6` 等色板变量，`--primary-*`、`--link-*` 这些别名会自动跟随。

## 5. Layout Principles

Arco 的间距是一套 22 级的刻度（`@spacing-1` 2px 到 `@spacing-22` 120px），但界面里实际只用其中 6 档：4 / 8 / 12 / 16 / 20 / 24px。控件内的紧凑间距（图标与文字、表单项内）用 4px 和 8px，容器内 padding 用 12px 与 16px，区块之间用 20px 与 24px。

容器尺寸与间距是同一套 4px 栅格：`@size-N = (4 * N)px`。控件高度 24 / 28 / 32 / 36px 正好是 size-6 ~ size-9；卡片 header 高 46px、Modal header 高 48px（size-12）。表格这类高密度组件会把纵向 padding 收到 9px / 7px / 5px / 2px 四档，这是 Arco 密度高于同类中后台库的来源。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| spacing-2 | `4px` | 图标与文字间距、mini 按钮图标间距、Tag 图标右间距、textarea 上下 padding | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| spacing-4 | `8px` | 默认按钮图标间距、表格排序图标左间距、输入框清除图标右间距 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| spacing-6 | `12px` | 输入框水平 padding、small 卡片 body 上下 padding、Modal footer 按钮间距、表格分页上间距 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| spacing-7 | `16px` | 卡片 header/body 水平与上下 padding、表格单元格水平 padding、Modal footer 上下 padding | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| spacing-8 | `20px` | 卡片 footer / action 上间距、Modal 左右 padding | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| spacing-9 | `24px` | Modal 内容上下 padding、simple Modal 上 padding 与内容上间距 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| spacing-10 | `32px` | simple Modal 左右与下 padding、footer 上间距 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| table cell 纵向 | `9px` | 表格 default/large 单元格上下 padding（middle 7px、small 5px、mini 2px） | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/table/style/token.less) |

### 栅格与容器

- 尺寸栅格 `@size-N = (4 * N)px`，N 从 1（4px）到 50（200px）。控件高度直接引用 size-6 ~ size-9。
- 组件高度四档统一：24 / 28 / 32 / 36px，按钮、输入框、选择器、日期选择器共用同一套。
- 卡片默认 header 高 46px、small 40px；Modal header 固定 48px。
- 表格固定列宽 40px（选择列 / 展开列 / 拖拽列），body 最小宽 40px。
- Modal 宽 520px（simple 400px），顶部外边距 100px。
- z-index 阶梯：affix 999、popup 1000、drawer/modal 1001、message/notification 1003。

### 留白哲学

- 控件内部只留 4px / 8px：图标与文字、清除按钮都贴得很紧，这是 Arco 高密度的来源。
- 容器 padding 统一 16px（卡片、表格单元格、Modal 侧边）；小尺寸卡片降到 12px。
- 表格纵向 padding 收到 9px，靠 1px `#E5E6EB` 分割线而不是空白区分行。
- 留白只在区块之间出现（20px / 24px / 32px），并且逐级递增对应层级提升。
- 不使用装饰性留白：Arco 界面里的空白全部承担分组功能。

## 6. Depth & Elevation

Arco 的默认层级是「零阴影 + 色阶」。浅色模式下五级容器背景（bg-1 ~ bg-5）全部是 `#FFFFFF`，因此深度必须靠边框（1px `#E5E6EB`）和填充色（`#F7F8FA` / `#F2F3F5`）表达。只有 hover 卡片、弹出层这类需要「浮起」的元素才使用阴影。

阴影是三级固定刻度，全部以 `rgba(0,0,0,0.1)` 为基色，模糊半径 5 / 10 / 20px 对应 shadow1 / shadow2 / shadow3，并各带 8 个方向变体（center / up / down / left / right / 四个角）。弹层默认用 `@popup-box-shadow-base = @shadow1-down`（`0 2px 5px rgba(0,0,0,0.1)`）。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat（0） | `none` | 按钮、输入框、表格、标签、默认卡片——全部无阴影 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| Hairline（1px） | `1px solid var(--color-neutral-3) = #E5E6EB` | bordered 卡片、表格边框、卡片标题下边、Modal 边框 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| Fill（色阶） | `#FFFFFF 容器 / #F7F8FA fill-1 / #F2F3F5 fill-2 / #E5E6EB fill-3` | 表头底色、斑马纹、hover 行、输入框底色、次按钮底色 | [来源](https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css) |
| shadow1（弹层） | `0 2px 5px rgba(0,0,0,0.1)（`@popup-box-shadow-base`）` | 下拉、Tooltip、Popover 等一级浮层 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| shadow2 | `0 0 10px rgba(0,0,0,0.1)` | 二级浮层、Drawer | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| shadow3 | `0 0 20px rgba(0,0,0,0.1)` | Modal 等最高层级浮层 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |
| Card hover | `0 4px 10px rgb(var(--gray-2))（浅色）/ 0 4px 10px rgba(var(--gray-1),40%)（深色）` | hoverable 卡片与 grid 卡片悬停态 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/card/style/token.less) |
| Mask（蒙层） | `rgba(29,33,41,0.6)；深色模式 rgba(23,23,26,0.6)` | Modal / Drawer 背景蒙层 | [来源](https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less) |

### 深色模式实现

Arco 的深色模式是**官方完整声明的一整套变量**，由 `color/palette-dark.js` 与 `color/css-variables.less` 的 dark 块驱动，不是把浅色值反相：灰阶从 `#F7F8FA → #1D2129` 整体反转为 `#17171A → #F6F6F6`，主色从 `#165DFF` 换档到 `#3C7EFF`，危险 / 成功 / 警示同步换档（`#F76965` / `#27C346` / `#FF9626`），文字改走 alpha 分级（0.9 / 0.7 / 0.5 / 0.3），填充色改成白墨 alpha（0.04 / 0.08 / 0.12 / 0.16）。切换开关是 `body` 上的 `arco-theme` 属性。

**切换策略：** prefers-color-scheme 跟随系统 + 手动覆盖（写 body[arco-theme='light'|'dark']，优先级高于系统）

```css
/* 1. 浅色默认（官方 :root 值） */
:root{
  --arcoblue-6: 22,93,255;                        /* #165DFF */
  --color-bg-1: #FFFFFF; --color-bg-2: #FFFFFF;
  --color-bg-3: #FFFFFF; --color-bg-4: #FFFFFF; --color-bg-5: #FFFFFF;
  --color-text-1: #1D2129; --color-text-2: #4E5969;
  --color-text-3: #86909C; --color-text-4: #C9CDD4;
  --color-fill-1: #F7F8FA; --color-fill-2: #F2F3F5; --color-fill-3: #E5E6EB;
  --color-border: #E5E6EB; --color-mask-bg: rgba(29,33,41,0.6);
}

/* 2. 跟随系统深色（官方 palette-dark.js 值） */
@media (prefers-color-scheme: dark){
  body:not([arco-theme='light']){
    --arcoblue-6: 60,126,255;                      /* #3C7EFF */
    --color-bg-1: #17171A; --color-bg-2: #232324; --color-bg-3: #2A2A2B;
    --color-bg-4: #313132; --color-bg-5: #373739;
    --color-text-1: rgba(255,255,255,0.9); --color-text-2: rgba(255,255,255,0.7);
    --color-text-3: rgba(255,255,255,0.5); --color-text-4: rgba(255,255,255,0.3);
    --color-fill-1: rgba(255,255,255,0.04); --color-fill-2: rgba(255,255,255,0.08);
    --color-fill-3: rgba(255,255,255,0.12);
    --color-border: #333335; --color-mask-bg: rgba(23,23,26,0.6);
  }
}

/* 3. 手动覆盖（优先级高于系统） */
body[arco-theme='light']{ --arcoblue-6: 22,93,255; --color-bg-1: #FFFFFF; --color-text-1: #1D2129; --color-fill-2: #F2F3F5; --color-border: #E5E6EB; }
body[arco-theme='dark']{ --arcoblue-6: 60,126,255; --color-bg-1: #17171A; --color-bg-2: #232324; --color-text-1: rgba(255,255,255,0.9); --color-fill-2: rgba(255,255,255,0.08); --color-border: #333335; }

/* 4. 组件只引用变量，不出现字面 hex */
body{ background: var(--color-bg-1); color: var(--color-text-1); }
.arco-card{ background: var(--color-bg-2); border: 1px solid var(--color-border); }
.arco-btn-primary{ background: rgb(var(--primary-6)); color: #FFFFFF; }
.arco-table-th{ background: var(--color-fill-2); color: var(--color-text-1); }
```

- 深色不是纯黑：官方五级容器是 `#17171A` / `#232324` / `#2A2A2B` / `#313132` / `#373739`，全在近黑区间内靠色差分层，不要写成 `#000000`。
- 品牌色与状态色**换档不反色**：`--arcoblue-6` 从 `#165DFF` 变成 `#3C7EFF`，危险 `#F53F3F → #F76965`、成功 `#00B42A → #27C346`、警示 `#FF7D00 → #FF9626`，都是官方 `palette-dark.js` 的 dark 档值。
- 文字改走 alpha 分级：`rgba(255,255,255,0.9 / 0.7 / 0.5 / 0.3)` 对应浅色的 `#1D2129` / `#4E5969` / `#86909C` / `#C9CDD4`。
- 填充色从实色改成白墨 alpha：浅色 `#F7F8FA / #F2F3F5 / #E5E6EB` 对应深色 `rgba(255,255,255,0.04 / 0.08 / 0.12)`，边框从 `#E5E6EB` 换到 `#333335`。
- 色板 1–10 档整体重算而非逐档取反：深色 `--arcoblue-1: 0,13,77`、`--arcoblue-10: 234,244,255`，语义正好与浅色相反（浅色 1 档最浅，深色 1 档最深）。
- 蒙层从 `rgba(29,33,41,0.6)` 换成 `rgba(23,23,26,0.6)`，基色跟随深色灰阶。
- 结构、间距、字号、圆角在两版完全一致，深色只改色值；组件 CSS 一律引用 `var(--*)`，不出现字面 hex。

## 7. Do's and Don'ts

### Do

- ✅ 主色只用 `#165DFF`（`--arcoblue-6`），且只用在主按钮、链接、选中态、focus 边框这几类位置。
- ✅ 圆角严格走三档：控件 2px、弹层与表格 4px、大容器 8px，不出现 12px 以上。
- ✅ 控件高度走 24 / 28 / 32 / 36px 四档，按钮、输入框、选择器保持一致。
- ✅ 正文用 14px、行高 1.5715；标题用 16 / 20 / 24px，字重 500。
- ✅ hover 用色板 5 档、active 用 7 档、disabled 用 3 档，不要用透明度遮罩。
- ✅ 容器层级用 `#FFFFFF` / `#F7F8FA` / `#F2F3F5` 的填充色差表达，默认不加阴影。
- ✅ 所有色值通过 CSS 变量引用（`rgb(var(--primary-6))`、`var(--color-fill-2)`），保证主题可切换。
- ✅ 表格默认 14px / 500 表头 + 9px 上下 padding；需要更密时降到 13px 字号或 small 档 padding。
- ✅ focus-visible 用 `box-shadow: 0 0 0 0.25em rgb(var(--primary-3))` 的外扩光环，不用 outline。
- ✅ 深色模式整体换用 dark 灰阶（`#17171A` / `#232324` / `#2A2A2B` / `#313132` / `#373739`），品牌色换成 dark 档 `#3C7EFF`。

### Don't

- ❌ 不要引入第二个饱和品牌色（紫、青、粉）。Arco 只有 arcoblue 是交互色，其余全是状态色。
- ❌ 不要给按钮、输入框、表格加 box-shadow。Arco 只有浮层和 hover 卡片有阴影。
- ❌ 不要用 12px 以上圆角或胶囊形（`border-radius: 999px`）按钮——那是移动端设计系统的语言。
- ❌ 不要自己算 hover / active 色值。直接用 5 档 `#4080FF` 和 7 档 `#0E42D2`。
- ❌ 不要用 700 / 800 字重做界面文字。组件实现里只出现 400 与 500。
- ❌ 不要把正文改成 16px。Arco 的 body 基准是 14px，16px 是 title-1。
- ❌ 不要用 `rgba(0,0,0,0.1)` 遮罩做按压态。Arco 的按压态是背景换成色板 7 档。
- ❌ 不要在浅色模式用纯黑 `#000000` 作文字。标题是 `#1D2129`（gray-10）。
- ❌ 不要把行高改成 1.5 / 1.6。1.5715 是 Arco 表格行高稳定的基础。
- ❌ 不要用渐变背景、彩色底卡片、装饰插画。Arco 是零装饰的。
- ❌ 不要在深色模式把背景设成纯黑 `#000000`。官方深色底是 `#17171A`。
- ❌ 不要给表格行加圆角或阴影。表格圆角只作用在 container 上。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。核心原则：主题定制走 CSS 变量覆盖、不改组件类名与 DOM 层级、深色模式切 `body[arco-theme]`、不把组件库 token 与 App 品牌 token 混用。

#### 主题定制覆盖 CSS 变量，不改组件源码

Arco 的所有色值都是挂在 `body` 上的 CSS 变量，官方文档与 `css-variables.less` 明确以变量为定制入口。

**✅ 正确：**

```css
/* 覆盖 token：所有状态（hover/active/disabled）自动跟随 */
:root{
  --arcoblue-6: 22,93,255;   /* #165DFF */
  --arcoblue-5: 64,128,255;  /* #4080FF hover */
  --arcoblue-7: 14,66,210;   /* #0E42D2 active */
  --arcoblue-3: 148,191,255; /* #94BFFF 禁用 */
}
.arco-btn-primary{ background: rgb(var(--primary-6)); }
```

**❌ 错误：**

```css
/* 直接改组件样式：只改到默认态，hover/active 仍是官方色 */
.arco-btn-primary{ background: #165DFF; }
.arco-btn-primary:hover{ background: #165DFF; }
.arco-btn-primary:active{ background: #165DFF; }
.arco-btn-primary:focus-visible{ box-shadow: none; }
```

**为什么：** Arco 的状态色是色板档位映射（6 常规 / 5 hover / 7 active / 3 禁用）。硬编码 hex 只覆盖了 default 态，`:hover` 与 `:active` 仍走 `rgb(var(--primary-5))` / `rgb(var(--primary-7))`，结果是一个按钮上同时出现两套品牌色；focus 光环 `0 0 0 0.25em rgb(var(--primary-3))` 也被一并抹掉。

#### 类名与 DOM 层级不能改

组件内部靠类名互相定位状态：`arco-input-wrapper` 下的 `arco-input-suffix` / `arco-input-clear-btn`、`arco-table-th` 内的 `arco-table-cell-with-sorter`。

**✅ 正确：**

```css
/* 保持官方层级：wrapper > input + prefix/suffix */
<span class="arco-input-wrapper">
  <span class="arco-input-prefix">…</span>
  <input class="arco-input arco-input-size-medium" placeholder="搜索订单号">
  <span class="arco-input-suffix"><span class="arco-input-word-limit">0/32</span></span>
</span>
/* 样式只在外层加，不动内部结构 */
.arco-input-wrapper{ width: 320px; }
```

**❌ 错误：**

```css
/* 改层级与类名：suffix 被当成兄弟节点，focus 态与字数提示全部失效 */
<div class="my-input">
  <input class="arco-input" placeholder="搜索订单号">
  <div class="my-input__count">0/32</div>
</div>
.my-input .arco-input{ border: 1px solid #E5E6EB; border-radius: 4px; }
```

**为什么：** Arco 的 focus 态靠 `.arco-input-wrapper-focus` / `.arco-input-wrapper-error` 挂在 wrapper 上，字数提示与清除按钮靠 `arco-input-suffix` 的 flex 布局定位。把 input 提到外层或换掉 wrapper 类名后，focus 白底 + `#165DFF` 边框 + `#BEDAFF` 外发光这套官方状态链整条断掉，组件也失去 `aria-invalid` 的注入位置。

#### 深色模式切 body[arco-theme]，不要自己反色

官方 `palette-dark.js` 与 `css-variables.less` 的 dark 块已经声明整套深色值，灰阶从「浅→深」整体反转为「深→浅」。

**✅ 正确：**

```css
/* 用官方选择器切主题，值全部由官方 dark 块提供 */
:root[data-theme='dark'] body{ }
body[arco-theme='dark']{
  --color-bg-1: #17171A;
  --color-bg-2: #232324;
  --color-bg-3: #2A2A2B;
  --color-bg-4: #313132;
  --color-bg-5: #373739;
  --color-border: #333335;
  --color-text-1: rgba(255,255,255,0.9);
  --color-fill-2: rgba(255,255,255,0.08);
  --arcoblue-6: 60,126,255;  /* #3C7EFF */
}
```

**❌ 错误：**

```css
/* 手工反色：拿浅色灰阶当深色底，品牌色不换档，层级与对比全错 */
body.dark{ background: #1D2129; color: #FFFFFF; }
body.dark .arco-btn-primary{ background: #165DFF; }
body.dark .arco-card{ background: #4E5969; border-color: #86909C; }
body.dark .arco-table-td{ color: #FFFFFF; border-bottom-color: #86909C; }
```

**为什么：** Arco 的深色不是浅色反相：容器是 `#17171A` / `#232324` / `#2A2A2B` / `#313132` / `#373739` 五级近黑，主色换成 `#3C7EFF`、危险 `#F76965`、成功 `#27C346`、警示 `#FF9626`，文字走 alpha 分级（0.9 / 0.7 / 0.5 / 0.3）。自己反色会得到纯黑底 + 浅色档品牌色，饱和色在黑底上刺眼，表格斑马纹 `#F7F8FA` 也没有对应换档。

#### 组件库 token 与 App 品牌 token 分层，不要混用

Arco 的 token 是组件库的内部契约（`--primary-6`、`--color-fill-2`），App 自己的品牌 token 应单独命名并单向映射到 Arco。

**✅ 正确：**

```css
/* App 品牌 token 单独一层，显式映射到 Arco token */
:root{
  --brand-primary: #165DFF;
  --brand-primary-hover: #4080FF;
  --brand-surface: #FFFFFF;
  --brand-line: #E5E6EB;
  /* 单向映射：Arco 组件吃 Arco token */
  --arcoblue-6: 22,93,255;
  --color-bg-2: var(--brand-surface);
  --color-border: var(--brand-line);
}
```

**❌ 错误：**

```css
/* 把 Arco token 当品牌 token 直接改写，并塞进组件样式 */
:root{
  --primary-6: 245,63,63;    /* 换成危险红 #F53F3F，全屏交互色跟着变 */
  --color-text-1: #1D2129;
}
.arco-btn-primary{ background: rgb(var(--primary-6)); }
.arco-tag-arcoblue{ background: rgb(var(--primary-6)); }
.arco-modal-header{ background: rgb(var(--primary-6)); }
```

**为什么：** `--primary-6` 在 Arco 内部是 `--arcoblue-6` 的别名，被按钮、链接、选中态、focus 边框、排序图标激活态等十几处共用。把它改成红色等于让全屏所有「可交互」语义同时变成危险色——这正是 Arco「一个强调色原则」要禁止的。正确做法是 App 品牌 token 与组件库 token 分两层，只做单向映射。

#### 按压与禁用用色板档位，不用透明度遮罩

Arco 的状态是色阶表达：hover 用 5 档、active 用 7 档、disabled 用 3 档。

**✅ 正确：**

```css
.arco-btn-primary{ background: rgb(var(--primary-6)); }          /* #165DFF */
.arco-btn-primary:hover{ background: rgb(var(--primary-5)); }    /* #4080FF */
.arco-btn-primary:active{ background: rgb(var(--primary-7)); transition: none; }
.arco-btn-primary:disabled{ background: var(--color-primary-light-3); } /* #94BFFF */
.arco-btn-primary:focus-visible{ box-shadow: 0 0 0 0.25em rgb(var(--primary-3)); }
```

**❌ 错误：**

```css
.arco-btn-primary{ background: #165DFF; }
.arco-btn-primary:hover{ background: rgba(29,33,41,0.6); }  /* 蒙层当 hover */
.arco-btn-primary:active{ transform: translateY(1px) scale(0.98); }
.arco-btn-primary:disabled{ background: rgba(29,33,41,0.6); }
.arco-btn-primary:focus-visible{ outline: 2px solid #165DFF; }
```

**为什么：** 透明度遮罩是 Vant / WeUI 的语言，Arco 不用：disabled 是换成 3 档 `#94BFFF`（文字仍为 `#FFFFFF`），不是整体降透明度；active 是 7 档 `#0E42D2` 并把 transition 置 none 做即时变色，不是位移缩放；focus 是外扩光环而不是 outline。混用两套语言会让同一屏出现两种按压反馈。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开 | 需人工复核 | 需人工复核 | 官方仓库 `packages/web-vue/components/style/theme/` 下未找到 breakpoint / media 变量文件；尝试 `theme/breakpoint.less`（HTTP 404）、`components/grid/style/token.less`（HTTP 404）。Arco 的响应式由业务侧栅格（`a-grid` / `a-row`）在 JS 层声明，仓库内无集中断点变量。 |
| 未公开 | 需人工复核 | 需人工复核 | 同上；`arco-vue-docs` 文档站亦未声明断点 token。 |
| 未公开 | 需人工复核 | 需人工复核 | 同上。生成界面时建议按 1440 / 1200 / 992 / 768 自行设定，但需人工复核。 |

### 触控目标

- 控件最小档为 24px（mini），不满足 44px 触控下限——Arco 是桌面优先的中后台系统，移动端需业务侧放大。
- 默认档 32px 高度适合鼠标操作；触屏场景应升到 large 36px 并配合 16px padding。
- 表格选择列 / 展开列 / 拖拽列固定 40px，接近但未达 44px 触控标准。
- 按钮默认水平 padding 15px、mini 11px，触屏场景需业务侧加宽。
- 官方未提供任何触控目标尺寸 token，需人工复核。

### 折叠策略

- Arco 不内置响应式栅格；`a-grid` 由业务方传 `span` / `xs` / `sm` 等 prop 自行声明断点。
- 表格在窄屏下靠横向滚动 + 固定列（sticky）应对，固定列两侧会出现 `inset 6px 0 8px -3px rgba(0,0,0,0.15)` 的阴影提示。
- Modal 固定 520px（simple 400px），窄屏折叠策略官方未声明，需人工复核。
- 菜单在窄屏下由业务侧切为 Drawer；官方仅提供 `--color-menu-dark-bg: #232324` 与 `--color-menu-light-bg: #ffffff` 两个背景 token。

### 移动端字号

官方未定义随断点变化的字号 token：`@font-size-body: 14px` 写死在 body 上，所有断点一致。密集场景下业务侧可把表格字号降到 `@font-size-body-2`（13px），这属于官方提供的档位而非响应式行为。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary-6: #165DFF;   /* 主色 arcoblue-6 / 主按钮 / 链接 / 选中 */
--primary-5: #4080FF;   /* hover */
--primary-7: #0E42D2;   /* active */
--primary-3: #94BFFF;   /* 禁用背景 / focus 环 */
--primary-1: #E8F3FF;   /* 选中行浅底 / 蓝色标签底 */
--success-6: #00B42A;   /* 成功态 */
--warning-6: #FF7D00;   /* 警示态 */
--danger-6: #F53F3F;   /* 错误态 / 删除 */
--color-text-1: #1D2129;   /* 标题与正文主色（gray-10） */
--color-text-2: #4E5969;   /* 正文次强调（gray-8） */
--color-text-3: #86909C;   /* 次要信息 / 占位符（gray-6） */
--color-text-4: #C9CDD4;   /* 置灰 / 禁用文字（gray-4） */
--color-fill-1: #F7F8FA;   /* hover 行 / 斑马纹 */
--color-fill-2: #F2F3F5;   /* 输入框底 / 次按钮底 / 表头底 */
--color-border: #E5E6EB;   /* 边框与分割线（gray-3） */
--color-bg-2: #FFFFFF;   /* 卡片 / 表格 / Modal 背景 */
```

### 速查字阶

- 字体：`Inter, -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "noto sans", "Microsoft YaHei", sans-serif`
- 正文 / 按钮 / 输入框 / 表格单元格：14px / 400 / 1.5715
- 辅助文案 / mini 按钮 / 字数提示：12px / 400 / 1.5715
- 密集表格正文：13px / 400 / 1.5715
- 标题-小（卡片标题 / Modal 头）：16px / 500 / 1.5715
- 标题-中：20px / 500；标题-大：24px / 500
- 表格表头：14px / 500 / 1.5715
- 标签 Tag：12px / 500（medium/large 档为 14px）

### 组件一行式

```css
/* 主按钮 */
height:32px; padding:0 15px; font-size:14px; font-weight:400; color:#fff; background:#165DFF; border:1px solid transparent; border-radius:2px;
/* 主按钮 hover */
background:#4080FF;
/* 主按钮 active */
background:#0E42D2; transition:none;
/* 次按钮 */
height:32px; padding:0 15px; font-size:14px; color:#4E5969; background:#F2F3F5; border:1px solid transparent; border-radius:2px;
/* 描边按钮 */
height:32px; padding:0 15px; font-size:14px; color:#165DFF; background:transparent; border:1px solid #165DFF; border-radius:2px;
/* 禁用按钮 */
background:#94BFFF; color:#fff; cursor:not-allowed;
/* 输入框 */
height:32px; padding:0 12px; font-size:14px; color:#1D2129; background:#F2F3F5; border:1px solid transparent; border-radius:2px;
/* 输入框 focus */
background:#FFFFFF; border-color:#165DFF; box-shadow:0 0 0 2px #BEDAFF;
/* 卡片 */
background:#FFFFFF; border:1px solid #E5E6EB; border-radius:2px; padding:16px;
/* 表格表头 */
padding:9px 16px; font-size:14px; font-weight:500; color:#1D2129; background:#F2F3F5;
/* 表格单元格 */
padding:9px 16px; font-size:14px; color:#1D2129; background:#FFFFFF; border-bottom:1px solid #E5E6EB;
/* 标签 */
display:inline-flex; align-items:center; height:24px; padding:0 8px; font-size:12px; font-weight:500; background:#E8F3FF; color:#165DFF; border-radius:2px;
/* 弹层阴影 */
box-shadow:0 2px 5px rgba(0,0,0,0.1);
/* 蒙层 */
background:rgba(29,33,41,0.6);
```

### 可直接复制的 Prompt

1. 做一个 Arco Design 风格的中后台列表页：页面背景 `#FFFFFF`，顶部筛选区用 32px 高的输入框（背景 `#F2F3F5`、圆角 2px、14px 文字 `#1D2129`、占位符 `#86909C`）横向排列、间距 12px；右侧主按钮 32px 高、背景 `#165DFF`、文字 `#FFFFFF`、圆角 2px；下方表格 container 圆角 4px，表头背景 `#F2F3F5`、文字 `#1D2129` 14px/500、单元格 padding 9px 16px、行下边框 1px `#E5E6EB`、hover 行背景 `#F7F8FA`。全页无阴影。
2. 做一个 Arco Design 风格的表单弹窗：Modal 宽 520px、圆角 4px、背景 `#FFFFFF`，header 高 48px、标题 16px 居中、关闭图标右距 16px 字号 12px；body padding 24px 20px；表单项标签 14px `#1D2129`，输入框 32px 高、背景 `#F2F3F5`、聚焦时背景 `#FFFFFF` 边框 `#165DFF` 外发光 `#BEDAFF`；footer padding 16px 20px，次按钮背景 `#F2F3F5` 文字 `#4E5969`、主按钮背景 `#165DFF`，两按钮间距 12px。
3. 做一个 Arco Design 风格的数据卡片组：每张卡片背景 `#FFFFFF`、1px 边框 `#E5E6EB`、圆角 2px；header 高 46px、padding 10px 16px、标题 16px/500 `#1D2129`、extra 文字 `#165DFF` 14px、标题下 1px `#E5E6EB` 分割线；body padding 16px、正文 14px `#4E5969`、行高 1.5715；卡片之间间距 16px；hover 时出现 `0 4px 10px #F2F3F5` 阴影，transition 0.2s。
4. 做一个 Arco Design 风格的状态标签与按钮组合：标签高 24px、padding 0 8px、12px/500、圆角 2px，成功态背景 `#E8FFEA` 文字 `#00B42A`，警示态背景 `#FFF7E8` 文字 `#FF7D00`，危险态背景 `#FFECE8` 文字 `#F53F3F`，蓝色态背景 `#E8F3FF` 文字 `#165DFF`；旁边配一个 text 类型按钮，文字 `#165DFF`、hover 背景 `#F2F3F5`、active 背景 `#E5E6EB`。
5. 把上面的任何页面切到 Arco 深色模式（`body[arco-theme='dark']`）：整体背景 `#17171A`、一级容器 `#232324`、二级 `#2A2A2B`、三级 `#313132`、弹层 `#373739`；标题文字 `rgba(255,255,255,0.9)`、次强调 `rgba(255,255,255,0.7)`、次要 `rgba(255,255,255,0.5)`、置灰 `rgba(255,255,255,0.3)`；填充色改为 `rgba(255,255,255,0.04/0.08/0.12/0.16)`；边框 `#333335`；主色换成 `#3C7EFF`、危险 `#F76965`、成功 `#27C346`、警示 `#FF9626`；蒙层 `rgba(23,23,26,0.6)`。结构、尺寸、圆角与浅色版完全一致。

### 需人工复核项

- 响应式断点：官方仓库 `packages/web-vue/components/style/theme/` 下未找到断点变量文件。尝试 `https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/breakpoint.less`（HTTP 404）、`https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/grid/style/token.less`（HTTP 404）。responsive.breakpoints 三条均写「需人工复核」。
- 触控目标尺寸：官方未声明任何触控相关 token。24px mini 控件、40px 表格固定列宽均低于 44px 下限，属推断结论，需人工复核。
- 字重与字阶的对应关系：`global.less` 只给出 `@font-weight-100 ~ @font-weight-900` 的数值和字号 token，没有声明「哪个字号配哪个字重」。typography.scale 中 display-1/2/3 与 title-2/3 的 weight 写「需人工复核」；title-1、body、tag、table header 的 500/400 来自组件 token（`@card-font-weight-title`、`@tag-text-font-weight`、`@table-font-weight-header-text`、`@btn-font-weight`），有来源。
- 行高：官方只有全局 `@line-height-base: 1.5715`，未为各字号单独声明行高。scale 中所有 lh 均填 1.5715，属按全局基准推断，display 级大字号实际行高需人工复核。
- 色板 1–5 / 7–10 档的 hex：`colors.less` 中只有 6 档种子值（`@arcoblue-6: #165dff` 等），其余档位由 `@arco-design/color` 的 `generate()` 在构建期计算。文档中的 `#4080FF`、`#0E42D2`、`#94BFFF`、`#BEDAFF`、`#E8F3FF`、`#E8FFEA`、`#FFF7E8`、`#FFECE8` 取自官方发布产物 `https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css` 的 `body{ --arcoblue-5: 64,128,255 }` 等 RGB 三元组换算，属官方编译值但非 less 源文件直写，需人工复核版本一致性。
- 深色模式色值：`#3C7EFF`、`#F76965`、`#27C346`、`#FF9626` 由 `dist/arco.css` 中 `body[arco-theme='dark']` 的 RGB 三元组换算；`#17171A` / `#232324` / `#2A2A2B` / `#313132` / `#373739` / `#333335` 与文字 alpha 档位直接写在 `theme/global.less` 的 `@dark-*` 变量中，有直接来源。
- shadow1-center 的方向：官方 token 文档 `pages/token/tokens.ts` 中 shadow1-center 的 value 写为 `0 -2px 5px rgba(0,0,0,0.1)`，与 `theme/global.less` 的 `@shadow1-center: 0 0 5px rgba(0,0,0,0.1)` 不一致（文档把 up 的值写到了 center）。本文档一律以 `global.less` 源码为准，shadow1-center 记为 `0 0 5px rgba(0,0,0,0.1)`，需人工复核。
- spacing 刻度：官方定义了 22 级 `@spacing-1` ~ `@spacing-22`，但组件实现里只出现 2/4/6/8/10/12/16/20/24/32/36/40/48px 等档位。layout.spacing 表格只列出了组件中实际引用的档位，未列出的档位（56px 以上）用途未声明。
- preview.light 的 fill_hover / fill_active / primary_tint / input_bg：为贴合官方 `--color-fill-2 / -3 / -4` 与 `--color-primary-light-1` 语义而填的等效值（`#E5E6EB` / `#C9CDD4` / `#E8F3FF` / `#F2F3F5`），属推导映射而非官方独立 token，需人工复核。
- preview.dark 的 primary_tint（`rgba(60,126,255,0.2)`）：官方深色 `--color-primary-light-1` 写作 `rgba(var(--primary-6), 0.2)`，即以 6 档为基色的 20% 透明度。预览里按 `#3C7EFF` 展开成等效 rgba，属推导值，需人工复核。
- preview 两版的 elev1 / elev2：`elev1` 填 none（官方默认零阴影），`elev2` 填 `0 2px 5px rgba(0,0,0,0.1)`（官方 `@popup-box-shadow-base`）与深色版 `0 2px 5px rgba(0,0,0,0.4)`。深色版阴影的 0.4 alpha 官方未声明，属推导值，需人工复核。

### 来源

- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/global.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/colors.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/css-variables.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/palette.js
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/color/palette-dark.js
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/index.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/component.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/theme/css-variables.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/index.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/style/animation/index.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/button/style/token.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/button/style/index.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/input/style/token.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/card/style/token.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/card/style/index.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/table/style/token.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/table/style/index.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/tag/style/token.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/web-vue/components/modal/style/token.less
- https://raw.githubusercontent.com/arco-design/arco-design-vue/main/packages/arco-vue-docs/pages/token/tokens.ts
- https://unpkg.com/@arco-design/web-vue@2.59.0/dist/arco.css
- https://api.github.com/repos/arco-design/arco-design-vue/git/trees/main?recursive=1
