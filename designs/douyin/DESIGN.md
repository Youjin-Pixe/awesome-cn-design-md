# 抖音 DESIGN.md

> 暗色优先的沉浸式短视频：近黑画布、单一品红强调、文字只用白色 alpha 分级

> 目录：`designs/douyin/` · 分类：内容与社区

## 1. Visual Theme & Atmosphere

抖音是**暗色优先**的产品，而且暗色不是「主题选项」而是产品本体。视频是内容，所以界面外壳必须让路：近黑画布 `#161823`、面板 `#252632`，文字几乎从不使用实色，而是**白色加固定 alpha**——正文 `rgba(255,255,255,.75)`、三级文字 `rgba(255,255,255,.34)`。

对着这层暗色，只有一个颜色：**`#fe2c55`**，抖音红，在官网 token 中声明为 `--color-primary`。它的 hover 档是 `#d21b46`。品牌青 `#00f3e9` 在官网实测中只渲染了一次，属于「观察到的强调色」而非正式角色——生成界面时不要把它当成第二主色。

抖音的 token 集暴露了产品真正在卖什么：除了常规的背景与文字族，还有 `gift-*`（19 个属性）与 `pk-*`（18 个属性）两族——虚拟礼物与直播 PK，这两个西方社交产品里没有的机制，在设计系统里各自拥有独立的 token 家族。`-ucenter` 后缀标记了一套独立的用户中心层，带有自己的浅色值。

层级不靠阴影。官网 424 个自定义属性里**没有任何 shadow / elevation token**，层与层之间靠背景色阶（`#161823` → `#252632` → `#33343f`）分离。字号也不靠大小拉开层级——16px 承载了页面 63% 的文字，层级来自 alpha 与包围关系。

**关键词：** 暗色优先 / 全屏沉浸 / 单一品红强调 / 白色 alpha 分级 / 12px 圆角 / 无阴影 / 直播礼物语汇

**情绪：** 沉浸 / 高对比 / 克制的外壳 / 内容即主角

**信息密度：** 低。视频铺满全屏，界面元素只占右侧一列竖排图标 + 底部两行文字，装饰性信息被压到最少。

**设计哲学：**

- 外壳是画框：暗色、低对比、永不与视频争夺注意力。
- 透明度就是层级：一种白墨，用不同 alpha 表达主次，这样在任何亮度的视频帧上都能读。
- 给变现机制命名：礼物与 PK 值得拥有独立的 token 家族，而不是复用通用色。
- 层级靠背景色阶，不靠阴影： `#161823` 画布 / `#252632` 面板 / `#33343f` 浮起层。
- 字号不做戏剧性跳跃：16px 是绝对主力，最大只到 24px。

**Key Characteristics:**

- 抖音红 `#fe2c55`（`--color-primary`），hover `#d21b46`（`--color-primary-hover`）
- 三级暗色表面：`#161823` 画布 / `#252632` 面板 / `#33343f` 浮起
- 文字只用白色 alpha：`.9` 名称 / `.75` 正文 / `.6` 次要 / `.34` 三级
- 圆角 12px 为主（实测 81 处），另有 4px / 16px / 72px 胶囊
- 零阴影 token；零动效 token（官网 424 个属性中均未出现）
- 字阶极窄：24 / 16 / 14 / 13 / 12 / 10px
- 独立浅色层 `-ucenter`：画布 `#f9f9fa`、文字 `rgba(22,24,35,.75)`

## 2. Color Palette & Roles

色值来自对 `douyin.com` 生产环境首页的 `getComputedStyle` 实测（424 个自定义属性，2026-09-22 采集），每个值都附带抖音自己的 token 名。注意：抖音开放平台 `open.douyin.com` 是**另一套**配色（`#1c5cfb` / `#1ff17f` / `#692cea`），那是开发者门户的颜色，不是产品 token，不要混用。

### 品牌色

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Douyin Red / 主色 | `#FE2C55` | `--color-primary` / `--color-primary-default-ucenter`，解析为 `rgba(255,44,85,1)`；主操作、关注按钮、关键强调 | [来源](https://www.douyin.com/) |
| Brand Hover | `#D21B46` | `--color-primary-hover` / `--color-primary-hover-ucenter`，解析为 `rgba(210,27,70,1)` | [来源](https://www.douyin.com/) |
| Accent Cyan | `#00F3E9` | 实测仅渲染 1 次。记录为「观察到的强调色」，非正式角色；品牌标识的青侧偏移色 | [来源](https://www.douyin.com/) |
| Logo Cyan（品牌标识） | `#25F4EE` | 抖音/TikTok 音符标识的青侧色值，第三方色板广泛引用；抖音官网未声明为 UI token | [来源](https://colorarchive.org/brands/douyin/) |
| On Brand | `#FFFFFF` | 登录按钮文字色，实测于控件 | [来源](https://www.douyin.com/) |

### 暗色表面（默认）

`#252632` 是页面上出现次数最多的填充色（实测 47 次），被直播、礼物、消息多个场景复用。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Canvas 画布 | `#161823` | `--color-bg-b0`；同时是 `gift-color-bg-2` | [来源](https://www.douyin.com/) |
| Surface 面板 | `#252632` | `--color-bg-base-b1`；同时是 `pk-color-bg-0` / `gift-color-bg-4` / `im-shareList-bg-start` | [来源](https://www.douyin.com/) |
| Surface Raised 浮起 | `#33343F` | `--color-bg-toast-ucenter`；Toast / 浮层 | [来源](https://www.douyin.com/) |
| Surface Hover | `#2E2F3B` | `--audience-color-hover-bg-0`；直播间 hover 背景 | [来源](https://www.douyin.com/) |
| Surface Secondary | `#292B35` | `--color-bg-rs` / `--comment-bg` / `gift-color-bg-3`；评论区背景 | [来源](https://www.douyin.com/) |
| Surface Deep | `#20212C` | `--small-bg-color`；小型控件背景 | [来源](https://www.douyin.com/) |

### 文字（白色 alpha 分级，不是灰阶）

抖音不使用离散的灰阶，而是同一白墨的固定 alpha。这让它在任意亮度的视频帧上都可读。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Text Name | `rgba(255,255,255,0.9)` | `--name-list-text-0`；昵称、名称 | [来源](https://www.douyin.com/) |
| Text Close | `rgba(255,255,255,0.8)` | `--color-text-close`；关闭按钮 | [来源](https://www.douyin.com/) |
| Text Body | `rgba(255,255,255,0.75)` | `--color-text-t2` / `--color-text-1`；正文主力 | [来源](https://www.douyin.com/) |
| Text Secondary | `rgba(255,255,255,0.6)` | `--color-const-text-white60`；次要文字 | [来源](https://www.douyin.com/) |
| Text Tertiary | `rgba(255,255,255,0.34)` | `--color-text-t4` / `-t5` / `pk-color-text-1`；三级文字、元数据 | [来源](https://www.douyin.com/) |
| Foreground 近白 | `#F9F9F9` | 实际渲染的近白，实测出现 795 次 | [来源](https://www.douyin.com/) |
| Text Secondary (ucenter) | `#F2F2F4` | `--color-secondary-default-ucenter`；用户中心层的次要文字 | [来源](https://www.douyin.com/) |

### 浅色层（用户中心 `-ucenter`）

用户中心是独立的一套浅色层，与主产品的暗色层并存。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Light Canvas | `#F9F9FA` | `--color-bg-b1-ucenter`；用户中心画布 | [来源](https://www.douyin.com/) |
| Ucenter Text Body | `rgba(22,24,35,0.75)` | `--color-text-t2-ucenter`；浅表面上的深色墨 | [来源](https://www.douyin.com/) |
| Secondary Hover | `rgba(242,242,244,0.12)` | `--color-secondary-hover`；次级按钮 hover 叠加 | [来源](https://www.douyin.com/) |

### 礼物与 PK 专属族

`gift-*`（19 个属性）与 `pk-*`（18 个属性）是抖音 token 集里最具产品辨识度的部分。它们复用主背景族，但拥有独立命名，说明礼物与 PK 在设计上被当作一等公民。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| gift-color-bg-2 | `#161823` | 礼物面板画布，与主画布同值 | [来源](https://www.douyin.com/) |
| gift-color-bg-3 | `#292B35` | 礼物面板次级背景 | [来源](https://www.douyin.com/) |
| gift-color-bg-4 | `#252632` | 礼物面板主背景 | [来源](https://www.douyin.com/) |
| pk-color-bg-0 | `#252632` | PK 面板背景 | [来源](https://www.douyin.com/) |
| pk-color-text-1 | `rgba(255,255,255,0.34)` | PK 三级文字 | [来源](https://www.douyin.com/) |

### 深色模式（Dark Mode）

抖音的「深色模式」就是默认模式。这里给出的是**用户中心浅色层 `-ucenter`** 与主暗色层的对照，用于在需要浅色表面时正确切换——注意浅色层有自己独立的 token 后缀，不是把暗色值反相。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 画布 | `#F9F9FA` | `#161823` | [来源](https://www.douyin.com/) |
| 面板 | `#FFFFFF` | `#252632` | [来源](https://www.douyin.com/) |
| 浮起层 | `#F2F2F4` | `#33343F` | [来源](https://www.douyin.com/) |
| 正文文字 | `rgba(22,24,35,0.75)` | `rgba(255,255,255,0.75)` | [来源](https://www.douyin.com/) |
| 三级文字 | `rgba(22,24,35,0.34)` | `rgba(255,255,255,0.34)` | [来源](https://www.douyin.com/) |
| 品牌主色 | `#FE2C55` | `#FE2C55` | [来源](https://www.douyin.com/) |
| 品牌 hover | `#D21B46` | `#D21B46` | [来源](https://www.douyin.com/) |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, "PingFang SC", "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei", Arial, sans-serif;
```

抖音官网 424 个自定义属性中**没有 font-family token**——它不把系统字体提升为品牌字体，正文字族计算结果是 `-apple-system`。抖音开放平台的直播小玩法视觉规范进一步要求：文本字体与系统字体保持一致，**只能使用苹方中黑体（PingFang_Medium）与苹方常规体（PingFang_Regular）**。生成界面时不要写 Inter / Roboto / Noto Sans 之类的品牌字体。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| Lead | 24px | 500 | 1.3 | 区块引导标题（实测 14 处） | [来源](https://www.douyin.com/) |
| Base | 16px | 400 | 1.5 | 绝对主力阅读字号——实测 1266 处，占页面文字 63% | [来源](https://www.douyin.com/) |
| Base Strong | 16px | 500 | 1.5 | 名称、强调标签 | [来源](https://www.douyin.com/) |
| Secondary | 14px | 400 | 1.5 | 次要文字与控件标签（实测 490 处） | [来源](https://www.douyin.com/) |
| Dense | 13px | 400 | 1.45 | 密集元数据（实测 138 处） | [来源](https://www.douyin.com/) |
| Caption | 12px | 400 | 1.4 | 说明文字与计数（实测 58 处） | [来源](https://www.douyin.com/) |
| Micro | 10px | 400 | 1.3 | 最小档（实测 11 处），角标、极小提示 | [来源](https://www.douyin.com/) |
| Sign-in Label | 15px | 500 | 1.4 | 登录按钮文字（实测于控件） | [来源](https://www.douyin.com/) |

### 排版原则

- **16px 承载 63% 的页面文字。** 层级不靠字号拉开，靠 alpha 与包围关系——这是抖音与多数产品的关键差异。
- **字阶极窄：** 24 / 16 / 14 / 13 / 12 / 10。没有 32px、48px 的展示型大字；视频本身才是视觉主体。
- **字重只有 400 与 500。** 登录按钮实测为 15px / 500。
- **文字用白色 alpha，不转成不透明灰。** alpha 是让它在任意亮度视频帧上可读的关键，转成实色灰就破坏了这层机制。
- **文字常带描边或投影阴影以压在视频上**——抖音的正文必须能承受不可预测的背景亮度。

## 4. Component Stylings

### 按钮 Button

抖音官网未登录态只暴露一个控件：登录按钮。其余控件在登录墙之后，未被采集到，因此这里只声明 token 层可核实的部分，**不为未观察到的组件状态编造值**。

| 状态 | 表现 |
|---|---|
| default（primary） | 背景 `#fe2c55`，文字 `#ffffff`，圆角 12px，高 38px，文字 15px / 500 |
| hover | token 声明为 `--color-primary-hover` `#d21b46`；**实测该控件 hover 时不变化**（token 存在但未渲染） |
| active | 未观察到。token 层无 pressed 变量 |
| disabled | 未观察到。token 层无 disabled 变量 |
| secondary hover | `--color-secondary-hover` = `rgba(242,242,244,.12)`，token 存在但未观察到渲染 |

```css
/* 一级按钮（登录） */
.btn-primary{
  height: 38px;
  background: #fe2c55;
  color: #ffffff;
  font-size: 15px; font-weight: 500;
  border-radius: 12px; border: 0;
}
```

- **登录按钮实测：`#fe2c55` 填充 / 12px 圆角 / 38px 高 / 15px / 500，且 hover、press、focus 均无变化。**
- token 层声明了 `--color-primary-hover: #d21b46` 与 `--color-secondary-hover: rgba(242,242,244,.12)`，交互契约在 token 集里存在，但本次采集未找到渲染它们的控件，因此不声明组件状态。
- 抖音开放平台的直播小玩法视觉规范另有按钮尺寸体系：一级按钮 44pt（推荐操作，同页仅一次）；一级/二级按钮各有 44 / 36 / 28 / 24pt 四档，用于列表推荐操作与页面强化操作。这套属于**开放平台规范**，不是主产品 token。
- 不要为未观察到的状态（active / disabled / loading）编造色值。

### 圆角体系 Radius

抖音公开了圆角 token，并且实测渲染分布明确。

| 状态 | 表现 |
|---|---|
| small | `--radius-small_1-ucenter` 4px |
| large_1 | `--radius-large_1-ucenter` 12px —— 实测 81 处，占绝对主导 |
| large_2 | `--radius-large_2-ucenter` 16px |
| pill | 72px —— 实测 5 处 |
| asymmetric | `12px 0 0 12px` 与 `0 12px 12px 0` 各 1 处，是一个分割控件的两半 |

```css
:root{
  --radius-sm: 4px;
  --radius-md: 12px;   /* 默认 */
  --radius-lg: 16px;
  --radius-pill: 72px;
}
```

- **12px 是默认圆角。** 生成界面时卡片、按钮、输入框都从 12px 起步。
- 72px 胶囊只用于少数胶囊控件，不要滥用。

### 视频卡片 / 面板

暗色面板压在更暗的画布上，是抖音唯一的分层手段。

| 状态 | 表现 |
|---|---|
| default | `#252632` 面板 + 12px 圆角，无阴影 |
| hover（观众侧） | `#2E2F3B`（`--audience-color-hover-bg-0`） |
| comment | `#292B35`（`--comment-bg`） |
| small control | `#20212C`（`--small-bg-color`） |
| toast / raised | `#33343F`（`--color-bg-toast-ucenter`） |

```css
.dy-card{
  background: #252632;
  border-radius: 12px;
  box-shadow: none;      /* 抖音无 elevation token */
}
.dy-card:hover{ background:#2E2F3B; }
```

- 层级只靠背景色阶：`#161823` → `#252632` → `#33343F`，每级只差一档。
- **不写 box-shadow。** 官网 424 个属性里没有任何 shadow token。
- 评论区用 `--comment-bg: #292B35`，比主面板略暗。

### 文字叠加层（视频上的文字）

这是抖音最关键的组件形态：文字直接压在不可预测亮度的视频帧上。

| 状态 | 表现 |
|---|---|
| 昵称 | 16px / 500 / `rgba(255,255,255,.9)` |
| 正文描述 | 16px / 400 / `rgba(255,255,255,.75)` |
| 次要信息 | 14px / 400 / `rgba(255,255,255,.6)` |
| 元数据 | 12px / 400 / `rgba(255,255,255,.34)` |

```css
.dy-overlay-text{
  color: rgba(255,255,255,.75);
  font-size: 16px; line-height: 1.5;
  text-shadow: 0 1px 2px rgba(0,0,0,.4);  /* 用于保证在亮视频帧上可读 */
}
```

- 抖音的文字 token 全是白色 + 固定 alpha，这本身就是为了压在任何视频上。
- 实测页面**没有**声明 text-shadow token；上例的 text-shadow 是为生成界面提供的防御性默认值，不属于抖音官方 token，需人工复核。
- 右侧竖排操作列（点赞/评论/收藏/分享）的图标与计数同样使用白色 alpha。

### 礼物与 PK 面板

`gift-*`（19 属性）与 `pk-*`（18 属性）是抖音 token 集里最具辨识度的部分。它们复用主背景族但独立命名。

| 状态 | 表现 |
|---|---|
| gift 画布 | `gift-color-bg-2` `#161823` |
| gift 主背景 | `gift-color-bg-4` `#252632` |
| gift 次级 | `gift-color-bg-3` `#292B35` |
| pk 背景 | `pk-color-bg-0` `#252632` |
| pk 三级文字 | `pk-color-text-1` `rgba(255,255,255,.34)` |

```css
.dy-gift-panel{ background:#252632; border-radius:12px; }
.dy-gift-panel__row{ background:#292B35; }
.dy-pk-panel{ background:#252632; }
.dy-pk-panel__meta{ color:rgba(255,255,255,.34); }
```

- 礼物与 PK 面板**没有任何独立的新颜色**——它们复用主背景族。这说明抖音的设计语言极度收敛：变现机制拿到的不是新色，而是新命名。
- 生成礼物/PK 界面时，用 `#252632` 面板 + `#292B35` 行 + `#fe2c55` 强调，不要发明金色、紫色等新色。

### 图标规范（开放平台）

抖音开放平台对图标尺寸有明确规范，属于官方文档可核实部分。

| 状态 | 表现 |
|---|---|
| 底 tab / 大面积 | 96×96px 画布（3x），375 画布上显示 32×32px |
| 常规 | 24×24px（3x 输出 72×72px） |
| 小 | 16×16px |

```css
/* 375 画布上的显示尺寸 */
.icon-lg{ width:32px; height:32px; }
.icon-md{ width:24px; height:24px; }
.icon-sm{ width:16px; height:16px; }
```

- icon 在 96px 尺寸上建立组件，输出三倍图为 96×96 与 72×72 两种 PNG。
- 头像尺寸依业务权重分三档：重点突出 / 次重点 / 只展示露出，仅可从规范给出的尺寸中选择。
- 按钮尺寸固定，不可出现异化按钮，以保持全局认知统一。

## 5. Layout Principles

抖音的布局原则是「画框」：暗色画布 `#161823` 上放略浅的面板 `#252632`，只差一档色阶就完成了分层。不需要阴影，不需要边框。

视频流是全屏沉浸的：视频铺满视口，界面元素退到右侧竖排操作列与底部两行文字。PC Web 版是产品的次要视图，主要形态是移动 App。

布局的具体间距值**未在官网 token 中声明**（424 个属性里没有 spacing 族）。下面给出的间距刻度是基于 16px 基准字号的推荐值，需人工复核。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| xs | `4px` | 图标与计数之间、标签内间距（推荐值，需人工复核） | — |
| sm | `8px` | 行内元素间距（推荐值，需人工复核） | — |
| md | `12px` | 卡片内 padding、列表项间距（推荐值，需人工复核） | — |
| lg | `16px` | 基准间距单位、面板内 padding（推荐值，需人工复核） | — |
| xl | `20px` | 区块间距（推荐值，需人工复核） | — |
| 2xl | `24px` | 大区块间距（推荐值，需人工复核） | — |
| 3xl | `32px` | 页面级间距（推荐值，需人工复核） | — |

### 栅格与容器

- 移动端：单列全屏视频流，右侧竖排操作列（点赞/评论/收藏/分享/头像），底部左对齐两行文字（昵称 + 描述）。
- PC Web：1440×900 视口下的登录页与内容页，主体居中。
- 礼物/PK 面板：横向排列的礼物网格，礼物单元等宽。
- 评论区：底部抽屉式，背景 `--comment-bg: #292B35`。
- **抖音未公开声明任何栅格系统**——上述结构来自页面形态观察，不是 token 声明。

### 留白哲学

- 界面元素只占视频的边缘：右侧一列、底部两行，中间全部留给视频。
- 面板之间靠色阶差区分，不靠大留白。
- 礼物与 PK 面板密度较高——它们是功能面板，不是内容画框。
- 不使用装饰性留白。抖音的空白属于视频内容。

## 6. Depth & Elevation

**抖音没有 elevation 系统。** 官网 424 个自定义属性中没有任何 shadow 或 elevation token。层级完全靠背景色阶分离：`#161823` 画布 → `#252632` 面板 → `#33343F` 浮起层。

同样地，424 个属性中**没有任何 transition / duration token**，动效系统未被公开声明。生成界面时不要发明一套缓动曲线并称之为抖音规范。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Level 0 · 画布 | `#161823` | 页面底色、视频背后的底层 | [来源](https://www.douyin.com/) |
| Level 1 · 面板 | `#252632` | 卡片、面板、礼物/PK 面板、消息列表 | [来源](https://www.douyin.com/) |
| Level 2 · 次级 | `#292B35` | 评论区背景、礼物面板内的行 | [来源](https://www.douyin.com/) |
| Level 3 · 小控件 | `#20212C` | 小型控件背景（`--small-bg-color`） | [来源](https://www.douyin.com/) |
| Level 4 · 浮起 | `#33343F` | Toast、浮层（`--color-bg-toast-ucenter`） | [来源](https://www.douyin.com/) |
| Hover | `#2E2F3B` | 观众侧 hover 背景（`--audience-color-hover-bg-0`） | [来源](https://www.douyin.com/) |
| Shadow | `不存在` | 抖音无 shadow token，生成界面时一律不写 box-shadow | [来源](https://www.douyin.com/) |

## 7. Do's and Don'ts

### Do

- ✅ 暗色优先：画布 `#161823`，面板 `#252632`，浮起层 `#33343F`。
- ✅ 文字层级用白色 alpha 表达：`.9` 昵称 / `.75` 正文 / `.6` 次要 / `.34` 三级。
- ✅ `#fe2c55` 只留给主操作。不要引入第二个饱和色。
- ✅ 圆角默认 12px；4px 用于小控件，16px 用于大面板，72px 胶囊 sparingly。
- ✅ 层级用背景色阶，不加阴影。
- ✅ 16px 作为正文主力字号；最大字号不超过 24px。
- ✅ 礼物与 PK 界面复用主背景族 + `#fe2c55` 强调，不发明新色。
- ✅ 文字压在视频上时保持白色 alpha，必要时加一层轻投影保证可读。
- ✅ 字体跟随系统（`-apple-system` + PingFang SC），只用 400 / 500 两个字重。
- ✅ 需要浅色表面时切到 `-ucenter` 层的独立值（`#f9f9fa` 画布 + `rgba(22,24,35,.75)` 文字），不要把暗色值反相。

### Don't

- ❌ 不要用 `open.douyin.com` 的配色（`#1c5cfb` / `#1ff17f` / `#692cea`）——那是开发者门户的颜色，不是产品 token。
- ❌ 不要把白色 alpha 文字 token 换算成不透明灰。alpha 正是它能压在任意视频上的原因。
- ❌ 不要为组件编造 hover / pressed / disabled 状态。token 里声明了 hover，但实测没有任何控件渲染它。
- ❌ 不要加 box-shadow。抖音没有 elevation token。
- ❌ 不要把 `#25F4EE` 当成 UI 主色——它是标识的青侧色，官网实测的强调色是 `#00F3E9` 且只出现 1 次。
- ❌ 不要用金色、紫色、渐变去表现礼物与 PK。它们在抖音里复用主背景族。
- ❌ 不要用 32px / 48px 的展示型大字。抖音最大 24px。
- ❌ 不要写 `font-family: Inter` / `Roboto` / `Noto Sans`。抖音跟随系统字体。
- ❌ 不要在暗色画布上用纯黑 `#000000`。抖音的画布是 `#161823`（带蓝紫倾向的近黑）。
- ❌ 不要把圆角做成 8px 或 24px。抖音的默认是 12px，档位只有 4 / 12 / 16 / 72。
- ❌ 不要在视频区域叠加带底色的色块。抖音的界面元素无底板，靠白色 alpha 直接压在视频上。
- ❌ 不要给礼物面板发明金色描边——抖音的礼物面板就是 `#252632` + 12px 圆角。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 移动 App | 375px 基准画布 | 全屏视频流 + 右侧竖排操作列 + 底部两行文字 | 抖音主要形态；图标按 375 画布定义显示尺寸 |
| 平板 | 未公开声明 | 需人工复核 | 抖音未公开断点 |
| PC Web | 1440px（实测视口） | 登录页与内容页，主体居中 | 产品的次要视图；仅在此视口完成 token 采集 |

### 触控目标

- 图标显示尺寸：32×32px（底 tab / 大面积）、24×24px（常规）、16×16px（小）——均来自开放平台规范，3x 输出。
- 开放平台按钮尺寸档：44 / 36 / 28 / 24pt。一级按钮 44pt 为推荐操作，同页只能出现一次。
- 主产品侧的具体触控目标尺寸**未公开声明**，需人工复核。

### 折叠策略

- 抖音是移动优先产品，PC Web 版是次要视图，未观察到响应式列数折叠。
- 视频流在移动端是全屏单列；PC 端的适配策略未在 token 中声明，需人工复核。
- 评论区在移动端是底部抽屉；PC 端形态未公开声明。

### 移动端字号

抖音不随断点缩放字号——16px 在所有视口保持不变。PC Web 版与移动 App 使用同一套字阶。

## 9. Agent Prompt Guide

### 速查色值表

```css
--color-primary: #FE2C55;   /* 抖音红 / 唯一主色 */
--color-primary-hover: #D21B46;   /* 主色 hover 档 */
--color-bg-b0: #161823;   /* 画布 / 页面底色 */
--color-bg-base-b1: #252632;   /* 面板 / 卡片 */
--color-bg-toast-ucenter: #33343F;   /* Toast / 浮起层 */
--comment-bg: #292B35;   /* 评论区背景 */
--small-bg-color: #20212C;   /* 小控件背景 */
--audience-color-hover-bg-0: #2E2F3B;   /* hover 背景 */
--name-list-text-0: rgba(255,255,255,.9);   /* 昵称 / 名称 */
--color-text-t2: rgba(255,255,255,.75);   /* 正文 */
--color-const-text-white60: rgba(255,255,255,.6);   /* 次要文字 */
--color-text-t4: rgba(255,255,255,.34);   /* 三级 / 元数据 */
--color-bg-b1-ucenter: #F9F9FA;   /* 用户中心浅色画布 */
--color-text-t2-ucenter: rgba(22,24,35,.75);   /* 浅表面上的深色墨 */
```

### 速查字阶

- 字体：`-apple-system, "PingFang SC", "Helvetica Neue", "Hiragino Sans GB", "Microsoft YaHei", Arial, sans-serif`（跟随系统，官网无 font-family token）
- Lead：24px / 500 / 1.3 —— 区块引导标题
- Base：16px / 400 / 1.5 —— 绝对主力（63% 的文字）
- Secondary：14px / 400 / 1.5 —— 次要文字与控件标签
- Dense：13px / 400 / 1.45 —— 密集元数据
- Caption：12px / 400 / 1.4 —— 说明与计数
- Micro：10px / 400 / 1.3 —— 角标
- 字重只有 400 与 500；最大字号 24px

### 组件一行式

```css
/* 一级按钮 */
height:38px; padding:0 20px; background:#FE2C55; color:#fff; font-size:15px; font-weight:500; border-radius:12px; border:0;
/* 面板卡片 */
background:#252632; border-radius:12px; box-shadow:none;
/* 评论区容器 */
background:#292B35; border-radius:12px;
/* 浮起层 / Toast */
background:#33343F; border-radius:12px; color:rgba(255,255,255,.75);
/* 视频上叠加的正文 */
color:rgba(255,255,255,.75); font-size:16px; line-height:1.5;
/* 视频上叠加的昵称 */
color:rgba(255,255,255,.9); font-size:16px; font-weight:500;
/* 元数据 */
color:rgba(255,255,255,.34); font-size:12px;
/* 页面画布 */
background:#161823; color:rgba(255,255,255,.75);
/* 礼物面板 */
background:#252632; border-radius:12px;  /* 行背景 #292B35 */
```

### 可直接复制的 Prompt

1. 做一个抖音风格的视频流页面：画布 `#161823`，视频区域铺满视口（用 `#20212C` 占位）；右侧竖排操作列，图标 24×24px 白色 `rgba(255,255,255,.9)`，下方计数 12px `rgba(255,255,255,.34)`；底部左对齐两行文字——昵称 16px/500 `rgba(255,255,255,.9)`、描述 16px/400 `rgba(255,255,255,.75)`；一个「关注」按钮 `#FE2C55` 背景、12px 圆角、白色文字。全页不出现 box-shadow，不出现第二个饱和色。
2. 做一个抖音风格的直播间礼物面板：`#252632` 面板、12px 圆角、无阴影；面板内礼物单元行背景 `#292B35`、圆角 12px、图标 32×32px、礼物名 14px `rgba(255,255,255,.75)`、价格 12px `rgba(255,255,255,.34)`；底部「赠送」按钮 `#FE2C55`、高 38px、圆角 12px、白色 15px/500 文字。不要发明金色或紫色。
3. 做一个抖音风格的评论区：底部抽屉，背景 `--comment-bg` `#292B35`，顶部圆角 16px；每条评论的用户名 14px/500 `rgba(255,255,255,.9)`、内容 14px/400 `rgba(255,255,255,.75)`、时间与点赞数 12px `rgba(255,255,255,.34)`；输入框背景 `#20212C`、圆角 12px、占位符 `rgba(255,255,255,.34)`。
4. 做一个抖音风格的 PK 对战条：背景 `pk-color-bg-0` `#252632`、圆角 12px；左右两侧进度条用 `#FE2C55`（己方）与 `rgba(255,255,255,.34)`（对方），下方比分数字 24px/500 `rgba(255,255,255,.9)`，元数据 12px `rgba(255,255,255,.34)`；不加阴影、不加渐变。
5. 把上面的页面切到用户中心浅色层（`-ucenter`）：画布 `#F9F9FA`、面板 `#FFFFFF`、浮起层 `#F2F2F4`；正文文字 `rgba(22,24,35,.75)`、三级文字 `rgba(22,24,35,.34)`；品牌红 `#FE2C55` 与 hover `#D21B46` 保持不变。结构、圆角、字号与暗色版完全一致。

### 需人工复核项

- 间距刻度（4/8/12/16/20/24/32px）：抖音官网 424 个自定义属性中**无 spacing 族**，本表为基于 16px 基准字号的推荐值，**需人工复核**。
- 视频上叠加文字的 `text-shadow`：官网未声明 text-shadow token，示例中的 `0 1px 2px rgba(0,0,0,.4)` 是防御性默认值，**需人工复核**。
- 按钮的 active / disabled / loading 状态：token 层无对应变量，实测也未观察到，**需人工复核**（登录按钮实测 hover/press/focus 均无变化）。
- 断点与折叠策略：抖音未公开声明，仅在 1440×900 桌面视口完成采集，**需人工复核**。
- `#25F4EE`（标识青侧色）来自第三方色板 [ColorArchive](https://colorarchive.org/brands/douyin/)，抖音官网未声明为 UI token；官网实测的强调色是 `#00F3E9`（渲染 1 次）。
- 图标与按钮尺寸档（32/24/16px；44/36/28/24pt）来自抖音开放平台直播小玩法视觉规范，属于**开放平台规范**，不等同于主产品 token。
- 动效系统 —— **部分已核实**。douyin.com 的 424 个自定义属性中无 transition / duration token，主产品未公开动效 token。但抖音开放平台 swiper 组件文档**明文给出 easing-function 合法值枚举**：`default`（默认缓动）/ `linear`（线性）/ `easeInCubic`（缓入）/ `easeOutCubic`（缓出）/ `easeInOutCubic`（缓入缓出），自基础库 2.45.0 起支持。这属于**开放平台组件规范**，不等同于主产品动效 token；本文档不声明主产品的缓动曲线。来源 https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/develop/component/view-container/swiper
- Semi Design —— **已核实：抖音官方设计系统，本文档原先遗漏**。Semi Design 由抖音前端团队与 MED 产品设计团队设计、开发并维护，官方自述「支撑近千计平台产品，服务内外部 10 万+ 用户」，并提供 DSM 主题编辑器，**含抖音品牌场景的官方示例主题**。这是抖音设计语言最权威的官方来源，但本仓库未采集其 token 值；若需补全抖音的完整设计 token，应从 Semi Design 的抖音主题入手。来源 https://semi.design/zh-CN/start/introduction

### 来源

- https://www.douyin.com/
- https://developer.open-douyin.com/docs/resource/zh-CN/interaction/design/design/vision
- https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/operation/platform-capabilities/search-config/open-ruyi-ui-spec
- https://oh-my-design.kr/design-systems/douyin
- https://colorarchive.org/brands/douyin/
- https://semi.design/zh-CN/start/introduction
- https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/develop/component/view-container/swiper
