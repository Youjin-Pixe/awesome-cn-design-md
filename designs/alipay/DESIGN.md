# 支付宝 DESIGN.md

> 克制可信的金融蓝，靠线与灰阶分层而非阴影

> 目录：`designs/alipay/` · 分类：金融与支付

## 1. Visual Theme & Atmosphere

支付宝以金融级可信度为第一目标。界面底色是纯白 #FFFFFF，所有容器靠 #EEEEEE 的 1px 细线与 #F5F5F5 的填充块分层，几乎不使用投影。唯一的高饱和色是 #1677FF，只出现在主按钮、选中态、链接与关键数字上。文字三级灰阶 #333333 / #666666 / #999999 严格分工，最弱一级 #CCCCCC 只给占位符与禁用态，不参与任何信息表达。

色彩策略上，状态色与品牌色完全解耦：成功 #00B578、警告 #FF8F1F、危险 #FF3141 各自独立，不从主色推导。品牌延伸色只有 yellow #FF9F18 与 orange #FF6430 两个暖色，用于营销与权益标签，与蓝色主色形成冷暖对冲但从不同屏出现。wathet #E7F1FF 是主色的浅底，只做选中背景与浅色徽标底色，不做文字色。

形态语言极其收敛。圆角只有三档：radius-s 4px、radius-m 8px、radius-l 12px；按钮默认走 4px，胶囊形态走 1000px，卡片走 8px。字阶从 9px 到 18px 逐级 1px 递增，共 10 级，正文主力是 17px（font-size-9），标题上限 18px，全局没有任何 20px 以上的字号——这是它显得克制、理性的直接原因。

层级机制是「线 + 填充 + 透明度」三件套，而不是阴影。列表行按压时背景变为 #EEEEEE（--adm-color-border），按钮按压时叠加一层 8% 透明度的 #000000 遮罩（::before，opacity 0.08），禁用态统一降为 0.4 不透明度。导航栏高 45px、标题 18px、左右操作区 15px，靠字号而非颜色区分主次。

深色模式同样成体系：官方 theme-dark.less 把主色提亮为 #3086FF、wathet 反转成深蓝 #0D2543、背景换成 #1A1A1A、填充块压到 #0A0A0A，文字翻成 #E6E6E6 / #B3B3B3 / #808080。深色下不是简单反色，而是整体降低对比度并把主色推向更亮的一档，保证在 OLED 上不刺眼。

**关键词：** 金融蓝 / 无阴影 / 细线分层 / 十级字阶 / 圆角三档 / 状态色解耦 / 克制 / 可信赖

**情绪：** 可信 / 理性 / 克制 / 稳重 / 清晰

**信息密度：** 中等偏高：单屏可容纳 8~10 个列表行（每行内容区上下各 12px padding、正文 17px、行高 1.5，约 50px/行），首屏常见 1 个导航栏 + 1 张 12px 外边距卡片 + 6~8 个列表项。

**设计哲学：**

- 颜色只承载语义：#1677FF 只给「可点击的关键动作」，#FF3141 只给「需要用户警觉的破坏性或错误信息」，其余一律灰阶。
- 层级用线不用影：1px #EEEEEE 的分割线足以区分两个容器，投影留给第三方运营位，不进设计系统。
- 字号上限 18px：金融场景里大字号会显得不专业，任何「需要更大」的诉求都用加粗、换色或留白解决。
- 状态色不派生：成功 #00B578、警告 #FF8F1F、危险 #FF3141 必须原值使用，不做 10% 透明度变体充数。
- 禁用即降透明度：disabled 一律 opacity 0.4，不另设灰色背景，避免与 #F5F5F5 填充块语义混淆。
- 深色是重映射不是反色：每一条 token 在 theme-dark.less 里都有对应值，实现时优先读 CSS 变量而不是写死 hex。

**Key Characteristics:**

- 主色 #1677FF（--adm-color-primary），深色模式提亮为 #3086FF。
- 中性灰阶五级：#333333 正文 / #666666 次级 / #999999 弱化 / #CCCCCC 占位与禁用 / #EEEEEE 边框。
- 三级圆角：radius-s 4px、radius-m 8px、radius-l 12px；按钮默认 4px，胶囊 1000px。
- 十级字阶 9px→18px 逐 1px 递增，正文主力 17px，按钮文字也是 17px（--adm-font-size-9）。
- 按钮 padding 7px 12px、line-height 1.4、border-width 1px，实测高度约 40px。
- 列表项左右 padding 12px、内容区上下 padding 12px、行高 1.5，按压背景 #EEEEEE。
- 导航栏高度 45px，标题 18px，左右操作区 15px，返回箭头图标 24px。
- 标签 padding 2px 4px、font-size 11px、line-height 1、border-radius 2px、1px 描边。
- 无阴影系统：官方 theme-default.less 未暴露任何 box-shadow token，全局靠边框与填充块分层。

## 2. Color Palette & Roles

全部色值取自 Ant Design Mobile 官方仓库的 src/global/theme-default.less（MIT 协议，蚂蚁体系同源 token），深色值取自同目录的 src/global/theme-dark.less。组件级色值（如按钮按压遮罩、列表按压背景、标签描边）来自同仓库对应组件的 .less 源码。未引入任何第三方色板站数据。

### 品牌与强调色

蓝色系是唯一的品牌语言，暖色只出现在营销与权益场景。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| primary | `#1677FF` | 品牌主色 / 主操作按钮 / 选中态 / 链接 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| wathet | `#E7F1FF` | 主色浅底，选中背景与浅色徽标底 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| yellow | `#FF9F18` | 辅助强调-黄，营销与权益标签 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| orange | `#FF6430` | 辅助强调-橙，促销与活动入口 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |

### 状态色

四个状态色彼此独立，均为官方原值，不做透明度派生。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| success | `#00B578` | 成功 / 支付完成 / 正向收益 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| warning | `#FF8F1F` | 警告 / 待处理 / 风险提示 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| danger | `#FF3141` | 错误 / 失败 / 破坏性操作 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| highlight | `#FF3141` | 高亮强调，官方定义为 var(--adm-color-danger) 的别名 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |

### 文字与线条

五级灰阶覆盖从正文到禁用，线条统一用 #EEEEEE。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| text | `#333333` | 正文主文字 / 标题 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| text-secondary | `#666666` | 次级文字 / 说明 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| weak | `#999999` | 弱化文字 / 列表项标题与描述 / 分组标题 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| light | `#CCCCCC` | 占位符 / 禁用文字 / 右侧箭头图标 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| border | `#EEEEEE` | 边框 / 分割线 / 列表按压背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| text-dark-solid | `#000000` | 深色实底文字 / 按钮按压遮罩底色 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |

### 背景与表面

只有两级背景：容器白与填充灰，没有中间层。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| background | `#FFFFFF` | 页面与列表容器背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| box | `#F5F5F5` | 填充块背景 / 内容填充（--adm-color-fill-content） | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| text-light-solid | `#FFFFFF` | 深色/彩色实底上的文字色，用于主按钮文字 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| white | `#FFFFFF` | 兼容别名，已废弃，等价于 text-light-solid | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |

### 深色模式（Dark Mode）

官方提供完整深色 token（src/global/theme-dark.less），以下为原值映射，实现时直接读 CSS 变量。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| primary | `#1677FF` | `#3086FF` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| success | `#00B578` | `#34B368` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| warning | `#FF8F1F` | `#FFA930` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| danger | `#FF3141` | `#FF4A58` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| yellow | `#FF9F18` | `#FFA930` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| orange | `#FF6430` | `#E65A2B` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| wathet | `#E7F1FF` | `#0D2543` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| text | `#333333` | `#E6E6E6` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| text-secondary | `#666666` | `#B3B3B3` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| weak | `#999999` | `#808080` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| light | `#CCCCCC` | `#4D4D4D` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| border | `#EEEEEE` | `#2B2B2B` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| box | `#F5F5F5` | `#0A0A0A` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |
| background | `#FFFFFF` | `#1A1A1A` | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less) |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, Segoe UI, Arial, Roboto, 'PingFang SC', 'miui', 'Hiragino Sans GB', 'Microsoft Yahei', sans-serif;
```

官方字体栈（--adm-font-family）以系统 UI 字体打头：iOS 走 -apple-system / PingFang SC，Android 走 Roboto / miui，Windows 走 Microsoft Yahei，最后兜底 sans-serif。栈中不含任何需要加载的 Web Font，因此不存在 FOUT 问题。中文渲染完全依赖系统字体，跨端字形差异由系统保证，设计稿无需额外标注字族。官方未提供数字专用字体栈，金额建议沿用同一字体栈并开启 font-variant-numeric: tabular-nums。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| font-size-1 | 9px | 需人工复核 | 需人工复核 | 极小辅助文字，仅限非关键角标 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| font-size-2 | 10px | 需人工复核 | 需人工复核 | 极小标签 / 底部标签栏文字 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| font-size-3 | 11px | normal | 1 | Tag 组件文字（tag.less 明确 font-weight: normal / line-height: 1） | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/tag/tag.less) |
| font-size-4 | 12px | 需人工复核 | 需人工复核 | 辅助说明 / 元数据 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| font-size-5 | 13px | 需人工复核 | 需人工复核 | font-size-main，列表项标题与描述的默认字号 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| font-size-6 | 14px | 需人工复核 | 需人工复核 | 常规正文 / 卡片说明 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| font-size-7 | 15px | 需人工复核 | 需人工复核 | 强调正文 / 导航栏左右操作区 / small 按钮 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/nav-bar/nav-bar.less) |
| font-size-8 | 16px | 需人工复核 | 需人工复核 | 大正文 / 输入框备选字号 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| font-size-9 | 17px | 需人工复核 | 1.4 | 正文主力字号：按钮文字（line-height 1.4）、输入框文字、列表项主文字 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/button/button.less) |
| font-size-10 | 18px | 需人工复核 | 需人工复核 | 全局最大字号：导航栏标题、large 按钮 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/nav-bar/nav-bar.less) |

### 排版原则

- 字号上限 18px：任何「需要更醒目」的诉求改用加粗、换色（#1677FF 或 #FF3141）或留白，不突破 18px。
- 正文主力 17px（font-size-9）：按钮、输入框、列表主文字全部对齐这一级，保证一屏内文字层级不超过 3 种字号。
- 列表项内部只用两级：主文字 17px + 标题/描述 13px（font-size-main），描述色 #999999。
- 行高由组件决定而非全局 token：按钮 1.4、输入框 1.5、列表项 1.5、标签 1。
- 禁用与占位一律用 #CCCCCC（--adm-color-light），不用字号缩小来表达弱化。
- 金额与数字建议加 font-variant-numeric: tabular-nums，避免列表里数字宽度跳动。

## 4. Component Stylings

### 按钮 Button

默认 4px 圆角、17px 文字、7px 12px 内边距；按压用 8% 黑色遮罩而非换色。

| 状态 | 表现 |
|---|---|
| default | background #1677FF，color #FFFFFF，border 1px solid #1677FF，border-radius 4px，padding 7px 12px，font-size 17px，line-height 1.4 |
| hover | 官方未公开桌面端 hover 态（移动端组件无 hover），需人工复核 |
| active | 不换背景色，叠加一层 ::before 伪元素：background-color #000000、opacity 0.08、覆盖整个按钮含 1px 边框；transition: opacity ease 0.15s |
| disabled | 整块 opacity 0.4，cursor not-allowed，且 :active::before 被 display:none 关闭，无按压反馈 |
| loading | 在文字前插入 adm-loading，loading-wrapper 高度 1.4em、内部 loading 元素 opacity 0.6，vertical-align bottom |
| shape-rounded | border-radius 1000px（胶囊），其余尺寸不变 |
| size-mini | 上下 padding 3px，font-size 13px（--adm-font-size-main）；rounded 形态左右 padding 9px |
| size-small | 上下 padding 3px，font-size 15px（--adm-font-size-7） |
| size-large | 上下 padding 11px，font-size 18px（--adm-font-size-10） |

```css
.adm-button {
  --color: var(--adm-color-text-light-solid);
  --text-color: var(--adm-color-text);
  --background-color: var(--adm-color-background);
  --border-radius: var(--adm-button-border-radius, 4px);
  --border-width: var(--adm-button-border-width, 1px);
  --border-color: var(--adm-color-border);
  box-sizing: border-box;
  display: inline-block;
  padding: 7px 12px;
  margin: 0;
  font-size: var(--adm-font-size-9); /* 17px */
  line-height: 1.4;
  text-align: center;
  border: var(--border-width) solid var(--border-color);
  border-radius: var(--border-radius);
  cursor: pointer;
  transition: opacity ease 0.15s;
  user-select: none;
}
.adm-button-primary { --color: var(--adm-color-primary); }
.adm-button:not(.adm-button-default) {
  --text-color: var(--adm-color-text-light-solid);
  --background-color: var(--color);
  --border-color: var(--color);
}
.adm-button::before {
  position: absolute; top: 0; left: 0;
  width: 100%; height: 100%;
  background-color: var(--adm-color-text-dark-solid); /* #000000 */
  border: var(--border-width) solid var(--adm-color-text-dark-solid);
  border-radius: var(--border-radius);
  opacity: 0; content: ' ';
  box-sizing: content-box;
}
.adm-button:active::before { opacity: 0.08; }
.adm-button-disabled { cursor: not-allowed; opacity: 0.4; }
.adm-button-disabled:active::before { display: none; }
.adm-button-block { display: block; width: 100%; }
.adm-button-shape-rounded { --border-radius: 1000px; }
```

- fill-none 形态：background transparent 且 border-width 0，只留文字色（主按钮为 #1677FF）。
- fill-outline 形态：文字取 --color，背景 transparent，边框取 --color；default 类型下边框取 --adm-color-text（#333333）。
- 语义变体只换 --color：primary #1677FF、success #00B578、warning #FF8F1F、danger #FF3141。
- 默认（default）按钮背景为 --adm-color-background（#FFFFFF），边框 --adm-color-border（#EEEEEE），文字 --adm-color-text（#333333）。
- 组件位置需 relative，否则 ::before 按压遮罩无法定位。

### 列表 List / ListItem

支付宝最核心的容器：白底 + 1px #EEEEEE 细线，按压背景变 #EEEEEE。

| 状态 | 表现 |
|---|---|
| default | background #FFFFFF，border-top/bottom 1px solid #EEEEEE，list-item-content 顶部 1px solid #EEEEEE 内部分割线 |
| active | 仅 a 标签的列表项生效：background-color 变为 --adm-color-border（#EEEEEE），并在底部补一条 1px solid #EEEEEE 的 ::after 防止线被背景吞掉 |
| disabled | cursor not-allowed，content 下所有子元素 opacity 0.4 且 pointer-events none |
| card | 外边距 12px，body 圆角 8px，header 左内边距归零，用于脱离通栏的卡片式列表 |

```css
.adm-list {
  --header-font-size: var(--adm-font-size-7);   /* 15px */
  --prefix-padding-right: 12px;
  --active-background-color: var(--adm-color-border); /* #EEEEEE */
  --border-inner: solid 1px var(--adm-color-border);
  --border-top: solid 1px var(--adm-color-border);
  --border-bottom: solid 1px var(--adm-color-border);
  --padding-left: 12px;
  --padding-right: 12px;
  --font-size: var(--adm-font-size-9);              /* 17px */
  --extra-max-width: 70%;
}
.adm-list-header {
  color: var(--adm-color-weak); /* #999999 */
  font-size: 15px;
  padding: 8px 12px;
}
.adm-list-body {
  background-color: var(--adm-color-background); /* #FFFFFF */
  overflow: hidden;
  font-size: 17px;
}
.adm-list-card { margin: 12px; }
.adm-list-card .adm-list-body { border-radius: 8px; }
.adm-list-item { display: block; padding-left: 12px; background-color: #FFFFFF; line-height: 1.5; }
.adm-list-item-content { display: flex; align-items: center; border-top: solid 1px #EEEEEE; padding-right: 12px; }
.adm-list-item-content-main { flex: auto; padding: 12px 0; }
.adm-list-item-content-prefix { flex: none; padding-right: 12px; }
.adm-list-item-content-extra { flex: none; padding-left: 12px; font-size: 15px; color: #999999; max-width: 70%; }
.adm-list-item-content-arrow { flex: none; margin-left: 4px; color: #CCCCCC; font-size: 19px; }
.adm-list-item-title, .adm-list-item-description { color: #999999; font-size: 13px; }
```

- 列表项主文字 17px、标题与描述 13px（--adm-font-size-main），描述色统一 #999999。
- 右侧 extra 最大宽度 70%，超出由业务侧截断，避免挤压主文字。
- 箭头图标 19px、色 #CCCCCC，与主文字间距 4px。
- 分组标题（header）用 #999999 + 15px + 上下 8px 内边距，是全站唯一的「弱标题」样式。
- 相邻列表项之间不重复画线：body-inner 用 margin-top -1px 合并首条上边框。

### 输入框 Input

无边框无背景的裸输入，靠父容器提供视觉边界；字号 17px。

| 状态 | 表现 |
|---|---|
| default | background transparent，border 0，outline none，color #333333，font-size 17px，line-height 1.5，min-height 1.5em |
| placeholder | color #CCCCCC（--adm-color-light），font-family inherit |
| disabled | 容器 opacity 0.4 + cursor not-allowed；input 元素自身 :disabled 保持 opacity 1 以免叠加变淡 |
| readonly | cursor default 且 pointer-events none，不响应点击 |
| focus | 官方未定义 focus ring（outline: none），需由业务侧自备，官方未公开，需人工复核 |
| clear | 清除按钮 margin-left 8px、padding 4px、color #CCCCCC，按压时变为 #999999，图标字号 15px |

```css
.adm-input {
  --font-size: var(--adm-font-size-9);        /* 17px */
  --color: var(--adm-color-text);            /* #333333 */
  --placeholder-color: var(--adm-color-light); /* #CCCCCC */
  --background-color: transparent;
  display: flex;
  align-items: center;
  width: 100%;
  max-height: 100%;
  min-height: 24px;
  background-color: var(--background-color);
}
.adm-input-element {
  flex: auto;
  box-sizing: border-box;
  width: 100%;
  padding: 0; margin: 0;
  color: var(--color);
  font-size: var(--font-size);
  line-height: 1.5;
  background: transparent;
  border: 0;
  outline: none;
  appearance: none;
  min-height: 1.5em;
}
.adm-input-element::placeholder { color: var(--placeholder-color); font-family: inherit; }
.adm-input-disabled { opacity: 0.4; cursor: not-allowed; }
.adm-input-clear { flex: none; margin-left: 8px; padding: 4px; color: #CCCCCC; cursor: pointer; }
.adm-input-clear:active { color: var(--adm-color-weak); /* #999999 */ }
```

- 组件自身没有任何边框与背景，视觉边界必须由外层容器（#EEEEEE 1px 线或 #F5F5F5 填充块）提供。
- 17px 字号刚好避免 iOS Safari 输入时自动缩放页面，不要降到 16px 以下。
- 原生控件外观全部关闭：-webkit-search-cancel-button、::-ms-clear、::-ms-reveal 均 display none。
- type=date / time / datetime-local 与 search 额外设 min-height 1.5em 与 -webkit-appearance none。

### 标签 Tag

最小信息单元：11px 文字、2px 圆角、1px 描边，行高 1 贴紧文字。

| 状态 | 表现 |
|---|---|
| default | padding 2px 4px，font-size 11px（--adm-font-size-3），line-height 1，font-weight normal，border 1px solid --border-color，border-radius 2px，white-space nowrap |
| round | border-radius 100px，其余不变 |
| color | 背景取 --background-color、文字取 --text-color、边框取 --border-color，三个变量由业务侧注入，官方未内置色板 |

```css
.adm-tag {
  --border-radius: var(--adm-tag-border-radius, 2px);
  padding: 2px 4px;
  font-size: var(--adm-font-size-3); /* 11px */
  line-height: 1;
  font-weight: normal;
  background: var(--background-color);
  color: var(--text-color);
  display: inline-block;
  white-space: nowrap;
  border-radius: var(--border-radius);
  border: 1px solid var(--border-color);
  box-sizing: border-box;
}
.adm-tag-round { border-radius: 100px; }
```

- 组件不自带颜色，必须由调用方提供 --background-color / --text-color / --border-color 三元组。
- 推荐组合：主色浅底 #E7F1FF + 文字 #1677FF；成功 #00B578；警告 #FF8F1F；危险 #FF3141。
- 11px 是全站最小可读字号，不要再往下压。
- box-sizing: border-box，1px 边框已计入 2px 4px 的内边距盒。

### 导航栏 NavBar

固定 45px 高，标题 18px 居中，左右操作区 15px，靠字号而非颜色区分主次。

| 状态 | 表现 |
|---|---|
| default | height 45px，padding 0 12px，border-bottom none（默认不画线），display flex，align-items center，white-space nowrap |
| back | 返回区 margin-right 16px、padding 6px 0，箭头图标 font-size 24px 且 margin-right 4px |
| title-overflow | 标题区 overflow hidden + text-overflow ellipsis + white-space nowrap，padding 0 12px |
| border | 需要分割线时由外部覆盖 --border-bottom，官方默认 none |

```css
.adm-nav-bar {
  --height: 45px;
  --border-bottom: none;
  display: flex;
  align-items: center;
  height: var(--height);
  border-bottom: var(--border-bottom);
  padding: 0 12px;
  white-space: nowrap;
}
.adm-nav-bar-left, .adm-nav-bar-right { flex: 1; }
.adm-nav-bar-left { font-size: var(--adm-font-size-7); /* 15px */ display: flex; justify-content: flex-start; align-items: center; }
.adm-nav-bar-right { text-align: right; }
.adm-nav-bar-title {
  flex: auto;
  text-align: center;
  font-size: var(--adm-font-size-10); /* 18px */
  padding: 0 12px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.adm-nav-bar-back { display: flex; align-items: center; margin-right: 16px; padding: 6px 0; cursor: pointer; }
.adm-nav-bar-back-arrow { font-size: 24px; margin-right: 4px; }
```

- 左右区 flex:1 等分，标题区 flex:auto 居中，保证标题视觉居中而不是被左右内容挤偏。
- 默认不画底边线；需要与下方内容分隔时传 --border-bottom: solid 1px #EEEEEE。
- 返回箭头 24px 是全局最大的图标尺寸，与 18px 标题形成明确层级。
- 导航栏不带阴影，与「无阴影系统」一致。

### 卡片容器 Card（List card 形态）

脱离通栏的列表形态：12px 外边距 + 8px 圆角，是支付宝首页最常见的容器。

| 状态 | 表现 |
|---|---|
| default | margin 12px，body border-radius 8px，background #FFFFFF，上下 1px solid #EEEEEE |
| header | header 左内边距归零（padding-left 0），避免与卡片左边缘产生双层缩进 |
| active | 行按压时整行背景变为 #EEEEEE（同 ListItem） |

```css
.adm-list-card {
  margin: 12px;
}
.adm-list-card .adm-list-body {
  border-radius: 8px;
  background-color: #FFFFFF;
  border-top: solid 1px #EEEEEE;
  border-bottom: solid 1px #EEEEEE;
  overflow: hidden;
}
.adm-list-card .adm-list-header { padding-left: 0; }
```

- 卡片之间只靠 12px 空白分隔，不加阴影也不加外描边。
- 页面底色为 #FFFFFF 时卡片无对比，此时应把页面底色改为 #F5F5F5（--adm-color-box）以拉开层级。
- 圆角固定 8px（radius-m），不要用 12px，12px 只留给弹层与浮层。
- 卡片内首条列表项的上边框由 body-inner 的 margin-top -1px 抵消。

## 5. Layout Principles

支付宝的布局是「单列 + 通栏列表」为主。页面底色 #FFFFFF，列表通栏铺满；需要分组时改用 12px 外边距的卡片形态，靠 8px 圆角与 12px 空白而不是阴影拉开层级。内容区左右安全边距统一 12px（--padding-left / --padding-right），列表项内容区上下各 12px，形成约 50px 的标准行高。

栅格方面没有官方断点与列数 token，实践上移动端一律单列；首页宫格（金刚区）常见 4 列或 5 列图标网格，图标区与文字区之间留 8px 以内的间隔。桌面/平板形态 Ant Design Mobile 未定义，建议保持单列居中并把最大宽度限制在 480px 以内。

所有间距都落在 4 / 8 / 12 / 16 / 24 这一组数值上：4px 用于图标与文字、8px 用于紧凑元素间、12px 用于标准容器内边距与卡片外边距、16px 用于分组之间、24px 用于大区块之间。超过 24px 的空白只出现在页面级的空状态与结算区。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| xs | `4px` | 图标与文字之间、箭头与文字之间（推荐值） | — |
| sm | `8px` | 列表分组标题上下内边距、紧凑元素间距（推荐值） | — |
| md | `12px` | 官方列表项左右内边距与内容区上下内边距、卡片外边距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/list/list.less) |
| lg | `16px` | 分组之间、导航返回区右外边距（官方 nav-bar back margin-right 16px） | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/nav-bar/nav-bar.less) |
| xl | `24px` | 大区块之间、结算区上方留白（推荐值） | — |
| nav-padding | `0 12px` | 导航栏左右内边距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/nav-bar/nav-bar.less) |
| prefix-gap | `12px` | 列表项左侧图标（prefix）与主文字的间距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/list/list.less) |
| extra-gap | `12px` | 列表项右侧 extra 与主文字的间距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/list/list.less) |

### 栅格与容器

- 移动端默认单列通栏，页面左右安全边距 12px，内容区可用宽度 = 视口宽度 - 24px。
- 列表行标准高度约 50px（内容区 12px + 12px padding + 17px 文字 × 1.5 行高 ≈ 50px），一屏 8~10 行为宜。
- 卡片形态统一 12px 外边距，相邻卡片之间的垂直间距即 24px（12+12），不要另设间距。
- 首页宫格用 4 列或 5 列等分网格，图标建议 40~48px，图标与文字间距不超过 8px。
- 底部操作区固定在视口底部，主按钮高度约 40px（7px+7px padding + 17px×1.4 + 2px 边框），左右各留 12px。
- 平板与桌面端官方未定义，建议单列居中、max-width 480px、两侧填充 #F5F5F5。
- 弹层宽度在移动端为 100% 视口，圆角 12px（radius-l）只用于顶部圆角。

### 留白哲学

- 空白优先用于分组而不是装饰：同一个 #FFFFFF 页面上，组与组之间用 12px 或 24px 空白断开，而不是加分割线。
- 卡片内部不再加额外内边距，列表项的 12px 就是唯一内边距，避免双层缩进。
- 标题与正文之间只留 4~8px，让标题与它所属的内容成为一组。
- 页面顶部到第一个内容块的空白不超过 12px，避免首屏信息量下降。
- 空状态与结算区可以给到 24px 以上留白，这是全站唯一允许大留白的地方。

## 6. Depth & Elevation

支付宝没有阴影系统。官方 theme-default.less 与各组件 less 源码中均未暴露任何 box-shadow token，层级完全靠「1px #EEEEEE 细线 + #F5F5F5 填充块 + 透明度」三种手段实现。这一取舍与金融场景的克制气质一致：投影会带来「浮起」的暗示，而资金类界面更需要「平铺、可核对」的观感。

因此实现时的优先级是：先加 1px #EEEEEE 边框 → 不够再换 #F5F5F5 填充块 → 还不够就用 12px 空白分组。真正需要「浮起」语义的只有弹层与浮层，此时才引入 8% 黑色按压遮罩同款思路的半透明遮罩（弹层背景），并把圆角提到 12px（radius-l）。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| L0 页面底 | `background:#FFFFFF` | 页面与列表容器的基础底色 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| L1 填充块 | `background:#F5F5F5（--adm-color-box / --adm-color-fill-content）` | 在白底上需要区分的内容块：输入区、图示底、次级卡片 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| L2 描边 | `border:1px solid #EEEEEE（--adm-color-border）` | 列表上下边框、列表项内部分割线、卡片边界 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/list/list.less) |
| L3 按压态 | `background:#EEEEEE（列表项）或 ::before background:#000000 + opacity:0.08（按钮）` | 交互反馈，不改变布局高度 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/button/button.less) |
| L4 选中态 | `background:#E7F1FF（--adm-color-wathet）` | 选中背景、浅色徽标底、主色浅底区块 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less) |
| L5 禁用态 | `opacity:0.4（整块或子元素）` | 按钮、输入框、列表项的禁用表现 | [来源](https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/button/button.less) |
| L6 阴影 | `官方未定义任何 box-shadow，需人工复核` | 官方无阴影层级；弹层遮罩官方亦未在主题中给出 token | — |

## 7. Do's and Don'ts

### Do

- ✅ 主操作按钮一律 #1677FF 底 + #FFFFFF 字，padding 7px 12px，font-size 17px，line-height 1.4，border-radius 4px。
- ✅ 正文用 #333333，次级说明用 #666666，弱化信息用 #999999，占位符与禁用文字用 #CCCCCC，四级不得混用。
- ✅ 所有分割线与容器边框统一 1px solid #EEEEEE，不要出现 0.5px 或 2px。
- ✅ 列表项左右内边距 12px、内容区上下内边距 12px、行高 1.5，保证约 50px 的标准行高。
- ✅ 卡片用 12px 外边距 + 8px 圆角（radius-m），弹层用 12px 圆角（radius-l），按钮默认 4px（radius-s）。
- ✅ 按压反馈优先用 ::before 8% 黑色遮罩或 #EEEEEE 背景，不改变元素尺寸与边框宽度。
- ✅ 禁用态统一 opacity 0.4，并且关闭按压反馈（:active::before display none）。
- ✅ 状态色原值使用：成功 #00B578、警告 #FF8F1F、危险 #FF3141，不做透明度变体。
- ✅ 深色模式直接切换 CSS 变量到 theme-dark.less 的值（主色 #3086FF、背景 #1A1A1A、填充 #0A0A0A、文字 #E6E6E6），不要写死 hex。
- ✅ 金额数字加 font-variant-numeric: tabular-nums，字号不超过 18px。

### Don't

- ❌ 不要给任何容器加 box-shadow：官方主题与组件源码中不存在阴影 token，投影会破坏无阴影语言。
- ❌ 不要使用 18px 以上的字号：官方字阶上限为 --adm-font-size-10 = 18px。
- ❌ 不要用 #1677FF 做正文文字色以外的装饰背景（除 wathet #E7F1FF 外），大面积蓝会稀释主操作的可点击暗示。
- ❌ 不要给次要按钮用彩色底：次要按钮应为 #FFFFFF 底 + #EEEEEE 边框 + #333333 文字。
- ❌ 不要在列表项里再套一层 12px 内边距的容器，会产生 24px 的双层缩进。
- ❌ 不要用 #F5F5F5 作为分割线颜色：它只用于填充块背景，线条一律 #EEEEEE。
- ❌ 不要给输入框自加 border 或 background：官方 Input 组件是透明无边框的，视觉边界由父容器提供。
- ❌ 不要把禁用态写成灰色背景：官方 disabled 只降 opacity 到 0.4，加灰底会与 #F5F5F5 填充块语义冲突。
- ❌ 不要用 16px 以下的输入框字号：官方为 17px，降到 16px 以下会触发 iOS Safari 输入时页面缩放。
- ❌ 不要在移动端用 hover 态设计交互：Ant Design Mobile 是移动端组件库，官方未定义任何 hover 样式。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开 | 需人工复核 | 需人工复核 | Ant Design Mobile 官方仓库未暴露任何断点 token；来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less |
| Mobile（推导） | < 500px | 单列通栏列表，左右安全边距 12px，卡片 12px 外边距 | 推导值，非官方，需人工复核 |
| Tablet（推导） | 500px ~ 1024px | 单列居中，max-width 480px，两侧填充 #F5F5F5 | 推导值，非官方，需人工复核 |
| Desktop（推导） | > 1024px | 单列居中，max-width 480px，或改用 Ant Design 桌面端规范 | 推导值，非官方，需人工复核 |

### 触控目标

- 主按钮实测高度约 40px（padding 7px + 7px + 17px × 1.4 行高 + 2px 边框），已满足 40px 最小触控高度。
- 列表项整行可点，行高约 50px，按压时整行背景变为 #EEEEEE。
- 导航栏返回区 padding 6px 0、箭头 24px，触控热区建议扩展到 44×44px。
- 输入框清除按钮 padding 4px、图标 15px，实际热区偏小，建议外层再扩 8px。
- 标签（Tag）padding 仅 2px 4px，不可作为独立可点击热区，只能作为信息标记。

### 折叠策略

- 宽屏下不展开多列：列表始终单列，靠 max-width 480px 限制阅读宽度，避免行宽过长。
- 卡片在窄屏（<360px）下 12px 外边距保持不变，不缩到 8px，以维持与页面边距的节奏一致。
- 导航栏左右区在标题过长时优先截断标题（ellipsis），不压缩返回按钮。
- 底部操作区在软键盘弹出时固定在键盘上方，主按钮高度不变。

### 移动端字号

移动端字号：官方字阶 9/10/11/12/13/14/15/16/17/18px 全部在移动端原值使用，不做视口缩放。正文主力 17px（--adm-font-size-9），输入框同为 17px 以避免 iOS 自动缩放；最小字号 9px 仅用于非关键角标，标签组件最小 11px。

## 9. Agent Prompt Guide

### 速查色值表

```css
--adm-color-primary: #1677FF;   /* 品牌主色 / 主操作 */
--adm-color-success: #00B578;   /* 成功状态 */
--adm-color-warning: #FF8F1F;   /* 警告状态 */
--adm-color-danger: #FF3141;   /* 错误 / 危险状态 */
--adm-color-yellow: #FF9F18;   /* 营销强调黄 */
--adm-color-orange: #FF6430;   /* 促销强调橙 */
--adm-color-wathet: #E7F1FF;   /* 主色浅底 / 选中背景 */
--adm-color-text: #333333;   /* 正文主文字 */
--adm-color-text-secondary: #666666;   /* 次级文字 */
--adm-color-weak: #999999;   /* 弱化文字 */
--adm-color-light: #CCCCCC;   /* 占位符 / 禁用文字 */
--adm-color-border: #EEEEEE;   /* 边框 / 分割线 */
--adm-color-background: #FFFFFF;   /* 页面与容器背景 */
--adm-color-box: #F5F5F5;   /* 填充块背景 */
--adm-color-text-light-solid: #FFFFFF;   /* 彩色实底上的文字 */
--adm-color-text-dark-solid: #000000;   /* 深色实底 / 按压遮罩底色 */
--adm-radius-s: 4px;   /* 按钮默认圆角 */
--adm-radius-m: 8px;   /* 卡片圆角 */
--adm-radius-l: 12px;   /* 弹层圆角 */
```

### 速查字阶

- font-size-1 = 9px · 极小角标
- font-size-2 = 10px · 底部标签栏文字
- font-size-3 = 11px · Tag 文字（line-height 1）
- font-size-4 = 12px · 辅助说明
- font-size-5 = 13px · font-size-main，列表项标题/描述
- font-size-6 = 14px · 常规正文
- font-size-7 = 15px · 导航栏左右操作区 / small 按钮
- font-size-8 = 16px · 大正文
- font-size-9 = 17px · 正文主力 / 按钮文字 / 输入框（line-height 1.4）
- font-size-10 = 18px · 全局上限 / 导航栏标题 / large 按钮

### 组件一行式

```css
/* 主按钮 */
background:#1677FF;color:#FFFFFF;border:1px solid #1677FF;border-radius:4px;padding:7px 12px;font-size:17px;line-height:1.4;
/* 次要按钮 */
background:#FFFFFF;color:#333333;border:1px solid #EEEEEE;border-radius:4px;padding:7px 12px;font-size:17px;line-height:1.4;
/* 文字按钮（fill-none） */
background:transparent;color:#1677FF;border:0;border-radius:4px;padding:7px 12px;font-size:17px;line-height:1.4;
/* 按压遮罩 */
position:relative; ::before{content:' ';position:absolute;inset:0;background:#000000;opacity:0;border-radius:inherit;} :active::before{opacity:.08}
/* 禁用态 */
opacity:.4;cursor:not-allowed;pointer-events:none;
/* 列表项 */
display:flex;align-items:center;padding:12px;background:#FFFFFF;border-top:1px solid #EEEEEE;font-size:17px;line-height:1.5;color:#333333;
/* 列表项描述 */
font-size:13px;color:#999999;line-height:1.5;
/* 卡片容器 */
margin:12px;background:#FFFFFF;border:1px solid #EEEEEE;border-radius:8px;overflow:hidden;
/* 输入框 */
width:100%;min-height:24px;padding:0;border:0;outline:none;background:transparent;color:#333333;font-size:17px;line-height:1.5; ::placeholder{color:#CCCCCC}
/* 标签 */
display:inline-block;padding:2px 4px;font-size:11px;line-height:1;font-weight:normal;border:1px solid #1677FF;border-radius:2px;background:#E7F1FF;color:#1677FF;white-space:nowrap;
/* 导航栏 */
display:flex;align-items:center;height:45px;padding:0 12px;background:#FFFFFF; ::title{font-size:18px;text-align:center;flex:auto;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
/* 分组标题 */
padding:8px 12px;font-size:15px;color:#999999;
```

### 可直接复制的 Prompt

1. 为支付宝风格做一个资金明细列表页：页面底色 #FFFFFF，顶部导航栏高度 45px、左右内边距 12px、标题 18px 居中。列表通栏铺满，每项左右内边距 12px、内容区上下各 12px，主文字 17px 色 #333333，描述文字 13px 色 #999999，右侧金额 15px 色 #999999、最大宽度 70%，箭头图标 19px 色 #CCCCCC。项与项之间 1px solid #EEEEEE 分割线，按压时整行背景变为 #EEEEEE。全页不使用任何 box-shadow。
2. 为支付宝风格做一个确认支付页：页面底色 #F5F5F5，内容卡片 margin 12px、圆角 8px、背景 #FFFFFF、边框 1px solid #EEEEEE。卡片内标题 18px 色 #333333，金额 18px 加粗并加 font-variant-numeric: tabular-nums，说明文字 13px 色 #999999。底部主按钮 background #1677FF、color #FFFFFF、border-radius 4px、padding 7px 12px、font-size 17px、line-height 1.4，实测高度约 40px，左右各留 12px。
3. 为支付宝风格做一个收益状态标签组：使用 Tag 规格，padding 2px 4px、font-size 11px、line-height 1、border 1px、border-radius 2px。成功态 background #00B578、color #FFFFFF；警告态 background #FF8F1F、color #FFFFFF；危险态 background #FF3141、color #FFFFFF；中性态 background #E7F1FF、color #1677FF、border-color #1677FF。标签之间留 8px 间距，不可作为独立触控热区。
4. 为支付宝风格做一个表单输入区：外层容器 background #F5F5F5、border-radius 8px、padding 12px 提供视觉边界；内部 input 无边框无背景，color #333333、font-size 17px、line-height 1.5、min-height 24px，placeholder 色 #CCCCCC。左侧标签文字 15px 色 #666666，与输入框间距 12px。禁用态整块 opacity 0.4 且 cursor not-allowed。字号务必保持 17px 以避免 iOS Safari 输入时页面缩放。
5. 为支付宝风格做深色模式适配：把 CSS 变量整体切换为官方深色值——主色 #3086FF、成功 #34B368、警告 #FFA930、危险 #FF4A58、主色浅底 #0D2543、正文 #E6E6E6、次级 #B3B3B3、弱化 #808080、占位 #4D4D4D、边框 #2B2B2B、容器背景 #1A1A1A、填充块 #0A0A0A。结构、间距、字号、圆角与浅色版完全一致，只替换颜色变量，不写死 hex，也不要在深色模式下额外加阴影。

### 需人工复核项

- 字重（font-weight）全部标记为「需人工复核」：Ant Design Mobile 官方 theme-default.less 未定义任何 font-weight token，仅 tag.less 中明确 font-weight: normal。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less
- 行高（line-height）—— **部分已核实**：button.less 明确 line-height:1.4（全文），input.less 明确 line-height:1.5 与 min-height:1.5em，list.less 1.5，tag.less 1。其余层级官方未定义全局 line-height token，仍标需人工复核。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/button/button.less 与 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/input/input.less
- 间距刻度 xs 4px / sm 8px / xl 24px 为推荐值，非官方 token：官方未暴露全局 spacing token，仅组件内部出现 4px（arrow margin-left）、8px（list-header padding）、12px（list padding）、16px（nav-bar back margin-right）。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/list/list.less
- 阴影层级 L6 标记为「需人工复核」：官方主题与全部已查阅组件 less 源码中均未出现任何 box-shadow token，本文档据此判定支付宝无阴影系统。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less
- 断点（breakpoints）全部为推导值，非官方：Ant Design Mobile 官方仓库未暴露任何断点 token，Mobile/Tablet/Desktop 三条均为工程推荐值。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less
- preview.light 的 primary_hover #2D85FF 与 primary_active #146BE5 为按主色 #1677FF 向白/向黑各偏移 10% 的推导值，官方未公开 hover/active 背景色（移动端组件库无 hover 态）。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/button/button.less
- preview.dark 的 primary_hover #4592FF 与 primary_active #2B79E5 为按深色主色 #3086FF 偏移 10% 的推导值，非官方。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less
- preview.light / preview.dark 的 fill_hover、fill_active 为推导值：分别取官方 --adm-color-border #EEEEEE 与 --adm-color-wathet #E7F1FF（深色为 #2B2B2B 与 #4D4D4D），官方未定义「填充块 hover/active」这一层级。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less
- preview.metrics 中的 btn_h 40px、inp_h 40px、tab_h 50px、tab_fs 10px、btn_fw normal 为预览页渲染用值：40px 由官方按钮 padding 7px + 17px×1.4 + 2px 边框推算；输入框官方仅给出 min-height 24px，40px 为预览页放大值；底部标签栏高度与字号官方未在已查阅文件中定义。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/button/button.less
- 按钮 hover 态 —— **已核实：官方确认不存在**。button.less 全文只定义 :focus{outline:none}、:active::before{opacity:0.08} 与 -disabled，无任何 :hover 规则。这是 Ant Design Mobile 作为移动端组件库的有意设计（触屏无 hover 态）。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/button/button.less
- 输入框 focus ring —— **已核实：官方确认不存在**。input.less 的 .adm-input-element 明确 border:0; outline:none; appearance:none，全文无 :focus 规则、无替代焦点样式。焦点可视化需由业务侧自备。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/input/input.less
- Tag 组件的配色（background / text / border 三元组）为推荐组合，非官方内置：tag.less 只读取外部注入的 CSS 变量，未内置任何色板。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/tag/tag.less
- 数字专用字体栈（typography.digits）留空：官方未提供金额/数字专用 font-family，需人工复核是否使用 tabular-nums 之外的方案。来源 https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less

### 来源

- https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-default.less
- https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/global/theme-dark.less
- https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/button/button.less
- https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/list/list.less
- https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/input/input.less
- https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/tag/tag.less
- https://raw.githubusercontent.com/ant-design/ant-design-mobile/master/src/components/nav-bar/nav-bar.less
