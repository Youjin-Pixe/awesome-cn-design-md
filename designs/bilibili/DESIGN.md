# 哔哩哔哩 DESIGN.md

> 青蓝主色配粉橙点缀的活泼二次元视频社区

> 目录：`designs/bilibili/` · 分类：内容与社区

## 1. Visual Theme & Atmosphere

哔哩哔哩的界面气质是「高密度内容 + 低攻击性外壳」。整屏被 16:10 的视频封面铺满，页面底色退到 #F1F2F3 与 #F6F7F8 两档浅灰，让封面自己成为视觉主体；文字只用 #18191C 一档深色做标题、#61666D 做次级、#9499A0 做 UP 主与日期，三档灰阶就把信息流分完了。这种「颜色让位给内容」的克制，和它二次元的活泼并不矛盾——活泼全部交给点缀色，而不是交给结构。

色彩策略是双品牌色并行：青蓝 #00AEEC 承担链接、搜索与登录类主操作，粉 #FF6699 承担关注、投币、点赞等「参与型」动作；两者各带 11 级色阶（Pi0~Pi10、Lb0~Lb10），hover/active/disabled 一律从色阶取值。第三类颜色（橙 #FF661A 推荐标签、红 #F85A54 消息数字、黄 #FFB027 支付）严格限定为状态语义，禁止上按钮。

形态语言偏「小圆角 + 平铺」。圆角只有 4 / 6 / 8 / 10 / 12px 五档：缩略图与频道胶囊用 6px，按钮与浮层用 8px，面板用 12px，标签用 4px。视频卡片本身不加边框也不加阴影，只靠封面 6px 圆角和底部 rgba(0,0,0,.8) 渐变上的白色统计数字区分层级；只有浮层才允许出现 0 0 30px rgba(0,0,0,.1) 这种大范围软阴影。

层级机制靠「色阶差 + 阴影宽度」而不是靠描边。背景从 #FFFFFF 到 #F6F7F8 到 #F1F2F3 逐级下沉，线条从 #F1F2F3 到 #E3E5E7 到 #C9CCD0 逐级加重，浮层则整体抬到 #FFFFFF 并挂阴影。字重只用到 400 与 500 两档，标题最大 500，几乎不出现 700——这是它和大多数中文内容站最不一样的地方。

**关键词：** 双品牌色 / 封面优先 / 小圆角 / 平铺无框 / 弹幕感 / 参与型交互 / 浅灰底 / 色阶驱动

**情绪：** 活泼 / 年轻 / 热闹 / 轻快 / 亲近

**信息密度：** 高密度：桌面 1440×900 视口下一屏可见 10~14 个视频卡片（4~5 列栅格，卡片间距 20px），每张卡片 2 行标题 + 1 行 UP 主与统计，单卡片约 5 个信息单元。

**设计哲学：**

- 封面是主角，界面是背景：结构色永远比内容色低一个饱和度档。
- 只允许两个品牌色出现在可交互元素上，其余颜色一律是状态语义。
- hover 变亮、active 变深、disabled 变淡，三态全部从既有色阶取值，不新造颜色。
- 卡片不加边框不加阴影，浮层才允许阴影——用阴影的出现与否区分「内容」与「操作」。
- 字重封顶 500，靠字号与灰阶建立层级，不靠粗体。
- 圆角只走 4/6/8/10/12px 五档，同类元素必须落在同一档上。

**Key Characteristics:**

- 主色青蓝 #00AEEC（--brand_blue / Lb5），hover #40C5F1，active #008AC5，disabled #80DAF6。
- 第二品牌色粉 #FF6699（--brand_pink / Pi5），hover #FF8CB0，active #E84B85，disabled #FFB3CA。
- 页面三级背景：#FFFFFF（bg1）→ #F6F7F8（bg2）→ #F1F2F3（bg3），卡片骨架用 #F1F2F3。
- 文字三级：#18191C 标题 / #61666D 次级 / #9499A0 元信息，禁用 #C9CCD0。
- 线条三级：#F1F2F3 弱 / #E3E5E7 常规 / #C9CCD0 强。
- 缩略图与频道胶囊圆角 6px，按钮与浮层 8px，大面板 12px，标签 4px。
- 组件高度走 16 / 24 / 32 / 40 / 48px 五档（--v_height_xs~xl）。
- 视频封面固定 16:10（--cover-radio: 56.25%），底部叠 38px 高黑色渐变承载白色统计。
- 标题 15px/22px 字重 500，两行截断；副信息 13px/17px。
- 浮层阴影 0 0 30px rgba(0,0,0,.1)，按钮级阴影 0 2px 4px rgba(0,0,0,.08)。

## 2. Color Palette & Roles

本章色值全部来自哔哩哔哩官网首页线上样式表（b-style v5 主题，s1.hdslb.com 静态资源，2026-11 实抓）中 :root 定义的自定义属性，逐条按变量名对应；深色值取自同一文件中的深色主题块。旧版品牌粉 #FB7299 则来自哔哩哔哩小程序官方文档中 navigationBarBackgroundColor 与 tabBar.selectedColor 的默认值。第三方站点 sokosumi.com 的实测归档与官方 CSS 存在冲突（其阴影、字阶、间距与官方 token 不一致），本文未采信。

### 品牌与功能色

双品牌色并行：青蓝负责导航与主操作，粉负责参与型动作（关注 / 投币 / 点赞 / 大会员）。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand_blue | `#00AEEC` | 主色：链接、搜索选中、登录/确认类主操作（--brand_blue = Lb5） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_blue_hover | `#40C5F1` | 主色 hover（--v_brand_blue_hover = Lb4） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_blue_active | `#008AC5` | 主色按压态（--v_brand_blue_active = Lb6） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_blue_disabled | `#80DAF6` | 主色禁用态（--v_brand_blue_disabled = Lb3） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_pink | `#FF6699` | 第二品牌色：关注、投币、点赞、大会员（--brand_pink = Pi5） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_pink_hover | `#FF8CB0` | 粉 hover（--v_brand_pink_hover = Pi4） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_pink_active | `#E84B85` | 粉按压态（--v_brand_pink_active = Pi6） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text_link | `#00699D` | 正文内链接色（--text_link = Lb7） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_pink_legacy | `#FB7299` | 旧版品牌粉：官方小程序文档中导航栏背景与 tabBar 选中色默认值 | [来源](https://miniapp.bilibili.com/miniprogram-docs/reference/configuration/app) |

### 状态色

状态色只用于状态表达，不允许出现在按钮主色位。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| success_green | `#2AC864` | 成功态（--success_green = Gr5） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| success_green_thin | `#E4F8EA` | 成功态浅底（--v_success_green_thin = Gr1） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| stress_red | `#F85A54` | 消息数字角标 / 警示（--stress_red = Re5） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| stress_red_thin | `#FEECEA` | 警示浅底（--v_stress_red_thin = Re1） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| operate_orange | `#FF661A` | 运营强调（推荐标签、1万点赞类）（--operate_orange = Or5） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| operate_orange_thin | `#FFF0E3` | 运营强调浅底（--v_operate_orange_thin） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| pay_yellow | `#FFB027` | 支付 / 充值（--pay_yellow = Ye5） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| pay_yellow_thin | `#FFF6E4` | 支付浅底（--v_pay_yellow_thin） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

### 背景与表面

三级下沉背景 + 一级浮层。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| bg1 | `#FFFFFF` | 页面与浮层底（--bg1 = Wh0） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| bg2 | `#F6F7F8` | 次级表面：频道胶囊、搜索框（--bg2 = Ga0） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| bg3 | `#F1F2F3` | 页面骨架 / 封面占位（--bg3 = Ga1） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| graph_bg_thick | `#E3E5E7` | 加重填充 / 搜索框实底（--graph_bg_thick = Ga2） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| bg1_float | `#FFFFFF` | 浮层表面（--bg1_float） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

### 文字与线条

文字四级、线条三级，全部落在 Ga 色阶上。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| text1 | `#18191C` | 标题与正文主色（--text1 = Ga10） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text2 | `#61666D` | 次级文字与图标（--text2 = Ga7） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text3 | `#9499A0` | UP 主名、日期、统计（--text3 = Ga5） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text4 | `#C9CCD0` | 禁用文字（--text4 = Ga3） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| line_light | `#F1F2F3` | 弱分割线（--line_light） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| line_regular | `#E3E5E7` | 常规边框（--line_regular = Ga2） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| line_bold | `#C9CCD0` | 强边框 / 选中描边（--line_bold = Ga3） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

### 深色模式（Dark Mode）

深色值取自同一份官方 CSS 中的深色主题 :root 块（b-style 提供完整 light/dark 双套色阶），非推导。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| bg1 | `#FFFFFF` | `#17181A` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| bg2 | `#F6F7F8` | `#101011` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| bg3 | `#F1F2F3` | `#0A0B0C` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text1 | `#18191C` | `#E7E9EB` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text2 | `#61666D` | `#A2A7AE` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text3 | `#9499A0` | `#757A81` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text4 | `#C9CCD0` | `#46494D` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| line_regular | `#E3E5E7` | `#2F3134` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_blue | `#00AEEC` | `#0087BD` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_pink | `#FF6699` | `#D44E7D` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| success_green | `#2AC864` | `#1FA251` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| stress_red | `#F85A54` | `#D1403E` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| operate_orange | `#FF661A` | `#E1540D` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| pay_yellow | `#FFB027` | `#DB8700` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, BlinkMacSystemFont, Helvetica Neue, Helvetica, Arial, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif;
```

官方首页 CSS 的全局 font-family 声明为 -apple-system, BlinkMacSystemFont, Helvetica Neue, Helvetica, Arial, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif（带 !important）。同一文件另有一处中文优先栈 PingFang SC, HarmonyOS_Regular, Helvetica Neue, Microsoft YaHei, sans-serif，并在 @font-face 中自托管 HarmonyOS_Regular / HarmonyOS_Medium 的分区间 woff2。HarmonyOS 字体文件为站内自托管资源，外部项目无法直接引用，故本文以全局系统栈为准。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| v_fs_1 | 24px | 500 | 1.25 | 页面级大标题（--v_fs_1，配套 --v_lh_sm） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| v_fs_2 | 18px | 500 | 1.25 | 区块标题（--v_fs_2） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| title-lg | 16px | 500 | 24px | ≥2200px 视口下的视频卡片标题（--title-font-size / --title-line-height） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| title-md | 15px | 500 | 22px | 默认视频卡片标题，两行截断（--title-font-size / --title-line-height） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| v_fs_3 | 16px | 400 | 1.5 | 强调正文（--v_fs_3，配套 --v_lh_md） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| v_fs_4 | 14px | 400 | 20px | 常规正文与按钮文字（--v_fs_4，实测 line-height 20px） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| subtitle | 13px | 400 | 17px | UP 主名、播放量、弹幕数（--subtitle-font-size / --subtitle-line-height） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| v_fs_5 | 13px | 400 | 18px | 次级说明文字（--v_fs_5，实测 line-height 18px） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| v_fs_6 | 12px | 400 | 17px | 辅助说明、页脚（--v_fs_6，实测 line-height 17px） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

### 排版原则

- 字重只用 400 与 500 两档：官方 CSS 中 font-weight:500 出现 99 次、400 出现 75 次，600 仅 13 次且集中在活动页。
- 标题不靠加粗靠字号：卡片标题 15px/500 与正文 14px/400 的区分度来自字号与灰阶。
- 行高优先用绝对像素（20 / 18 / 17 / 22px），全局倍率 --v_lh_sm 1.25、--v_lh_md 1.5、--v_lh_lg 1.75、--v_lh_xl 2 只用于长文。
- 卡片标题固定两行截断（height = line-height × 2），保证栅格行高对齐。
- 元信息（UP 主、日期、播放量）统一 13px + #9499A0，不与正文混用字号。
- 中文优先 PingFang SC，Windows 回落 Microsoft YaHei，不引入自定义中文字体文件。

## 4. Component Stylings

### 按钮 Button

两套主色按钮：蓝色用于登录/确认类主操作，粉色用于关注/投币/点赞等参与型动作；尺寸走 --v_height_md 32px。

| 状态 | 表现 |
|---|---|
| default（蓝） | background #00AEEC，文字 #FFFFFF，圆角 8px，高度 32px |
| hover（蓝） | background #40C5F1（--v_brand_blue_hover） |
| active（蓝） | background #008AC5（--v_brand_blue_active） |
| disabled（蓝） | background #80DAF6（--v_brand_blue_disabled），cursor: not-allowed |
| default（粉） | background #FF6699，文字 #FFFFFF |
| hover（粉） | background #FF8CB0 |
| active（粉） | background #E84B85 |
| disabled（粉） | background #FFB3CA |

```css
.bl-btn{height:32px;padding:0 16px;border:0;border-radius:8px;font-size:14px;font-weight:500;line-height:20px;display:inline-flex;align-items:center;gap:6px;cursor:pointer;transition:background-color .3s}
.bl-btn--blue{background:#00AEEC;color:#FFFFFF}
.bl-btn--blue:hover{background:#40C5F1}
.bl-btn--blue:active{background:#008AC5}
.bl-btn--blue:disabled{background:#80DAF6;cursor:not-allowed}
.bl-btn--pink{background:#FF6699;color:#FFFFFF}
.bl-btn--pink:hover{background:#FF8CB0}
.bl-btn--pink:active{background:#E84B85}
.bl-btn--pink:disabled{background:#FFB3CA;cursor:not-allowed}
.bl-btn--ghost{background:#F6F7F8;color:#61666D;border:1px solid #F1F2F3}
.bl-btn--ghost:hover{background:#E3E5E7}
```

- 按钮圆角固定 8px（--v_radius_md），不随尺寸变化。
- 过渡时长 300ms，仅过渡 background-color。
- 图标与文字间距 6px。

### 视频卡片 Video Card

首页信息流的基础单元：16:10 封面 + 两行标题 + 一行元信息，无边框无阴影。

| 状态 | 表现 |
|---|---|
| default | 封面圆角 6px，骨架底色 #F1F2F3；标题 #18191C 15px/22px 500；元信息 #9499A0 13px/17px |
| hover | 标题色过渡到 #00AEEC（transition: color .2s linear），封面遮罩淡出 |
| loading | 封面区填充 #F1F2F3（--graph_bg_regular）占位 |

```css
.bili-video-card__image{position:relative;border-radius:6px;overflow:hidden}
.bili-video-card__image--wrap{padding-top:56.25%;border-radius:inherit;background-color:#F1F2F3}
.bili-video-card__stats{position:absolute;left:0;right:0;bottom:0;height:38px;padding:16px 8px 6px;background-image:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.8));color:#FFFFFF;font-size:13px;display:flex;align-items:center;justify-content:space-between}
.bili-video-card__title{margin-bottom:3px;color:#18191C;font-size:15px;font-weight:500;line-height:22px;height:44px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;transition:color .2s linear}
.bili-video-card__title:hover{color:#00AEEC}
.bili-video-card__info--bottom{margin-top:4px;color:#9499A0;font-size:13px;line-height:17px;display:flex;align-items:center}
```

- 封面比例由 --cover-radio: 56.25% 锁定，禁止写死高度。
- 统计数字必须叠在黑色渐变上，保证白字对比度。
- 卡片之间间距 20px，不加边框、不加阴影。

### 搜索框 Search

顶部导航搜索框：实底灰 + 聚焦时反白并加主色描边。

| 状态 | 表现 |
|---|---|
| default | background #E3E5E7（--graph_bg_thick），border 2px solid transparent，圆角 6px，高度 32px |
| focus | background #FFFFFF，border-color #00AEEC，outline: none |
| disabled | background #F6F7F8，文字 #C9CCD0 |

```css
.bl-search{height:32px;padding:0 8px;border:2px solid transparent;border-radius:6px;background:#E3E5E7;color:#18191C;font-size:14px;transition:background-color .3s,border-color .3s}
.bl-search::placeholder{color:#9499A0}
.bl-search:focus{outline:none;background:#FFFFFF;border-color:#00AEEC}
.bl-search:disabled{background:#F6F7F8;color:#C9CCD0}
```

- 聚焦态用 2px 透明边框预留位，避免布局抖动。
- 圆角 6px（--v_radius），与缩略图同档。

### 频道胶囊 Channel Chip

首页顶部分区入口，1px 弱描边 + 次级表面底。

| 状态 | 表现 |
|---|---|
| default | height 30px，padding 0 12px，background #F6F7F8，border 1px solid #F1F2F3，圆角 6px，文字 #61666D 14px |
| hover | background #E3E5E7，文字 #18191C |
| active | 官方未公开选中态样式，需人工复核 |

```css
.bl-channel{height:30px;line-height:30px;padding:0 12px;border:1px solid #F1F2F3;border-radius:6px;background:#F6F7F8;color:#61666D;font-size:14px;transition:background-color .3s,color .3s}
.bl-channel:hover{background:#E3E5E7;color:#18191C}
```

- 胶囊高度 30px，与按钮 32px 刻意错开一级。
- 过渡 300ms，同时过渡背景与文字色。

### 标签与角标 Tag / Badge

标签走 4px 小圆角，角标走半圆胶囊。

| 状态 | 表现 |
|---|---|
| solid | background #FF6699，文字 #FFFFFF，圆角 4px，字号 12px |
| subtle（运营） | background #FFF0E3，文字 #FF661A |
| outline | border 1px solid #FF6699，文字 #FF6699 |

```css
.bl-tag{display:inline-flex;align-items:center;height:18px;padding:0 4px;border-radius:4px;font-size:12px}
.bl-tag--solid{background:#FF6699;color:#FFFFFF}
.bl-tag--subtle{background:#FFF0E3;color:#FF661A}
.bl-tag--outline{border:1px solid #FF6699;color:#FF6699}
.bl-count{min-width:16px;height:16px;padding:0 4px;border-radius:8px;background:#F85A54;color:#FFFFFF;font-size:11px;line-height:16px;text-align:center}
```

- 标签高度 18px，字号 12px，是全站最小的可读单元。
- 数字角标底色固定 #F85A54，不随主题变化。

### 浮层面板 Popover

唯一允许使用阴影的层级：白底 + 12px 圆角 + 大范围软阴影。

| 状态 | 表现 |
|---|---|
| default | background #FFFFFF，圆角 12px，box-shadow 0 0 30px rgba(0,0,0,.1) |
| small | 宽 142px，padding 12px 0 |
| large | 宽 328px，padding 24px |

```css
.bl-popover{background:#FFFFFF;border-radius:12px;box-shadow:0 0 30px rgba(0,0,0,.1);padding:12px 0}
.bl-popover--lg{width:328px;padding:24px}
```

- 浮层圆角 12px（--v_radius_xl），比按钮与卡片更大。
- 不使用描边，仅用阴影区分层级。

## 5. Layout Principles

首页是「自适应列数的封面栅格」。官方 CSS 用 1100 / 1140 / 1300 / 1367 / 1400 / 1560 / 1701 / 2060 / 2200px 九档媒体查询驱动列数与卡片尺寸，栅格列数在 2~5 列之间切换，卡片间距固定 20px，页面最大宽度 1759px。封面宽度由列宽决定，高度由 56.25% 的 padding-top 比例锁定，因此整列行高天然对齐。

垂直节奏由「卡片内部固定高度 + 固定间距」构成：标题区固定两行 44px，元信息行 17px，卡片信息区上下间距 8px（--info-margin-top），卡片之间 20px。这意味着无论标题长短，栅格行高都不会跳动。浮层与面板内部则使用 12px / 24px 两档 padding。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| xxs | `4px` | 标签内边距、卡片信息行间距（--info-margin-top 最小档） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| xs | `8px` | 卡片信息区上间距、搜索框内边距、封面统计左右内边距 | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| sm | `12px` | 小浮层内边距、按钮图标与文字间距、卡片信息区上间距（大屏档） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| md | `16px` | 标题右侧留白（小屏档）、通用区块内边距 | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| lg | `20px` | 卡片栅格间距（gap: 20px） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| xl | `24px` | 大浮层内边距、标题右侧留白（大屏档）、页头左右内边距 | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| height-md | `32px` | 按钮与搜索框标准高度（--v_height_md） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| height-xl | `48px` | 大号控件与输入区高度（--v_height_xl） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

### 栅格与容器

- 页面最大宽度 1759px，主体内容区在 1440px 档位内收敛。
- 视频卡片栅格列数 2~5 列，由 min-width 1100 / 1367 / 1701 / 2200px 媒体查询切换。
- 卡片间距固定 20px（gap: 20px），不随列数变化。
- 封面宽高比固定 16:10（padding-top: 56.25%），高度由列宽推导。
- 标题区固定两行（height = 22px × 2 = 44px），保证行高对齐。
- 顶部导航为通栏布局，频道胶囊横向排列并可滚动。
- 浮层宽度取 142px（小）/ 328px（大）两档，不做任意宽度。

### 留白哲学

- 页面底色 #F1F2F3 本身即为留白：卡片之间不靠边框分隔，靠 20px 灰底间隙。
- 卡片内部只在标题与元信息之间留 4px，信息区与封面之间留 8px，不做额外呼吸。
- 浮层内边距 12px / 24px 两档，小面板用小值，大面板用大值。
- 不使用大段空白制造节奏，密度优先于呼吸感。
- 留白全部落在 4 / 8 / 12 / 16 / 20 / 24px 刻度上，禁止出现 13px、18px 这类零散值。

## 6. Depth & Elevation

哔哩哔哩的深度体系是「内容平面化、操作浮起化」。视频卡片、频道胶囊、搜索框全部在同一平面上，靠背景灰阶差（#FFFFFF / #F6F7F8 / #F1F2F3 / #E3E5E7）与 1px 描边区分，不使用任何阴影。只有当元素脱离内容流（浮层、下拉、提示）时才挂上阴影，且阴影以「大范围、低透明度、零偏移」为特征：0 0 30px rgba(0,0,0,.1)。

按钮级的小阴影（0 2px 4px rgba(0,0,0,.08)）只用于悬浮按钮与 tooltip。页面滚动后固定导航的阴影同样是 0 2px 4px rgba(0,0,0,.08)。整套体系里不存在硬边投影，也不存在带 y 偏移的大阴影。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| 平面（内容） | `none` | 视频卡片、频道胶囊、列表项——零阴影零边框 | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| 描边（分隔） | `border: 1px solid #E3E5E7` | 卡片与面板的常规边界（--line_regular） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| 浮起（小） | `0 2px 4px rgba(0,0,0,.08)` | 悬浮按钮、tooltip、吸顶导航 | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| 浮起（中） | `0 2px 8px rgba(0,0,0,.08)` | 下拉菜单、轻量浮层 | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| 浮起（大） | `0 0 30px rgba(0,0,0,.1)` | 页头下拉、popover、卡片浮层（实测最高频） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| 浮起（超大） | `0 8px 40px rgba(0,0,0,.1)` | 大面板与模态框 | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

## 7. Do's and Don'ts

### Do

- ✅ 主操作用 #00AEEC，参与型动作用 #FF6699，一个页面内两者各只出现一次主视觉。
- ✅ hover 取色阶更亮一级（蓝 #40C5F1 / 粉 #FF8CB0），active 取更暗一级（蓝 #008AC5 / 粉 #E84B85）。
- ✅ disabled 用同色阶的浅档（蓝 #80DAF6 / 粉 #FFB3CA），不要用灰色。
- ✅ 视频卡片不加边框、不加阴影，靠 20px 灰底间隙分隔。
- ✅ 封面统计文字必须叠在 linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,.8)) 上。
- ✅ 圆角严格走 4 / 6 / 8 / 10 / 12px 五档：缩略图与胶囊 6px，按钮与浮层 8px，大面板 12px。
- ✅ 组件高度走 16 / 24 / 32 / 40 / 48px 五档（--v_height_xs~xl）。
- ✅ 标题字重封顶 500，用字号与灰阶建立层级。
- ✅ 深色模式直接使用 b-style 的深色色阶（bg #17181A、text #E7E9EB、brand_blue #0087BD），不要自行反相。

### Don't

- ❌ 不要在按钮上使用第三种强调色（橙、红、黄只能做状态与角标）。
- ❌ 不要给视频卡片加 box-shadow 或 1px 描边。
- ❌ 不要把标题加粗到 700。
- ❌ 不要用 #FB7299 作为主色——它是旧版品牌粉，线上首页 CSS 中已不出现（实测 0 次）。
- ❌ 不要在浅色背景上直接放白色统计文字而不加黑色渐变。
- ❌ 不要让卡片标题超过两行，必须 -webkit-line-clamp: 2。
- ❌ 不要使用 5px、7px、15px 这类不在刻度上的圆角与间距。
- ❌ 不要在浮层上同时使用描边和阴影，浮层只靠阴影。
- ❌ 不要用灰色做 disabled 按钮底，官方用的是同色阶浅档。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| Mobile | < 1100px | 单列或双列卡片流，顶部导航折叠为图标 + 搜索框 | 官方 CSS 以 @media(max-width:1099.9px) 为桌面下界，共 41 处 |
| Laptop | 1100px ~ 1366px | 4 列视频卡片栅格，频道胶囊横向滚动 | @media(min-width:1100px) 48 处、@media(min-width:1140px) 18 处 |
| Desktop | 1367px ~ 2199px | 5 列栅格，卡片标题 15px/22px，元信息 13px/17px | @media(min-width:1367px) 38 处、@media(min-width:1701px) 41 处 |
| Wide | ≥ 2200px | 卡片标题升至 16px/24px，元信息 14px/19px，--info-margin-bottom 升至 12px | @media(min-width:2200px) 44 处 |
| 移动端 App | 需人工复核 | 需人工复核 | 官方未公开 App 端断点与栅格 token；小程序端仅公开导航栏/tabBar 默认色，见 https://miniapp.bilibili.com/miniprogram-docs/reference/configuration/app |

### 触控目标

- 官方首页 CSS 未定义移动端触控尺寸；小程序端仅公开 tabBar 图标建议尺寸 81px × 81px（文件 ≤ 40kb）。
- Web 端可点击元素最小高度以 --v_height_sm 24px 为下限，主按钮建议不低于 32px。
- 频道胶囊高度 30px、左右内边距 12px，点击热区靠内边距扩展。
- 图标类按钮建议不小于 24px × 24px。
- 所有触控目标建议不小于 44px × 44px（推荐值，官方未公开，需人工复核）。

### 折叠策略

- 顶部导航在窄屏下收起为 logo + 搜索 + 头像三段，频道胶囊改为横向滚动。
- 视频卡片栅格按视口宽度从 5 列逐级降到 2 列，间距保持 20px 不变。
- 卡片标题始终两行截断，不因窄屏改为一行。
- 浮层在窄屏下改为底部抽屉形态（官方未公开该规则，需人工复核）。

### 移动端字号

官方 CSS 中卡片标题与元信息字号随视口升档：< 2200px 时标题 15px/22px、元信息 13px/17px；≥ 2200px 时标题 16px/24px、元信息 14px/19px。其余字阶（--v_fs_1~6）未绑定媒体查询。

## 9. Agent Prompt Guide

### 速查色值表

```css
--brand-blue: #00AEEC;   /* 主色 / 链接 / 选中 */
--brand-blue-hover: #40C5F1;   /* 主色 hover */
--brand-blue-active: #008AC5;   /* 主色按压 */
--brand-blue-disabled: #80DAF6;   /* 主色禁用 */
--brand-pink: #FF6699;   /* 参与型动作主色 */
--brand-pink-hover: #FF8CB0;   /* 粉 hover */
--brand-pink-active: #E84B85;   /* 粉按压 */
--text-1: #18191C;   /* 主文字 */
--text-2: #61666D;   /* 次级文字 */
--text-3: #9499A0;   /* 元信息 */
--bg-1: #FFFFFF;   /* 页面 / 浮层底 */
--bg-2: #F6F7F8;   /* 次级表面 */
--bg-3: #F1F2F3;   /* 骨架 / 占位 */
--line-regular: #E3E5E7;   /* 常规边框 */
--line-bold: #C9CCD0;   /* 强边框 / 禁用文字 */
--stress-red: #F85A54;   /* 角标 / 警示 */
--success: #2AC864;   /* 成功态 */
```

### 速查字阶

- v_fs_1 — 24px / 500 / 1.25，页面大标题
- v_fs_2 — 18px / 500 / 1.25，区块标题
- title-lg — 16px / 500 / 24px，≥2200px 卡片标题
- title-md — 15px / 500 / 22px，默认卡片标题（两行）
- v_fs_3 — 16px / 400 / 1.5，强调正文
- v_fs_4 — 14px / 400 / 20px，常规正文与按钮
- subtitle — 13px / 400 / 17px，UP 主与统计
- v_fs_5 — 13px / 400 / 18px，次级说明
- v_fs_6 — 12px / 400 / 17px，辅助说明与页脚

### 组件一行式

```css
/* 主按钮（蓝） */
height:32px;padding:0 16px;border:0;border-radius:8px;background:#00AEEC;color:#FFFFFF;font-size:14px;font-weight:500;line-height:20px;
/* 参与按钮（粉） */
height:32px;padding:0 16px;border:0;border-radius:8px;background:#FF6699;color:#FFFFFF;font-size:14px;font-weight:500;
/* 次级按钮 */
height:32px;padding:0 16px;border:1px solid #F1F2F3;border-radius:8px;background:#F6F7F8;color:#61666D;font-size:14px;
/* 搜索框 */
height:32px;padding:0 8px;border:2px solid transparent;border-radius:6px;background:#E3E5E7;color:#18191C;font-size:14px;
/* 视频封面 */
padding-top:56.25%;border-radius:6px;overflow:hidden;background:#F1F2F3;
/* 封面统计条 */
position:absolute;left:0;right:0;bottom:0;height:38px;padding:16px 8px 6px;background-image:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.8));color:#FFFFFF;font-size:13px;
/* 卡片标题 */
color:#18191C;font-size:15px;font-weight:500;line-height:22px;height:44px;-webkit-line-clamp:2;display:-webkit-box;-webkit-box-orient:vertical;overflow:hidden;
/* 频道胶囊 */
height:30px;padding:0 12px;border:1px solid #F1F2F3;border-radius:6px;background:#F6F7F8;color:#61666D;font-size:14px;
/* 浮层面板 */
background:#FFFFFF;border-radius:12px;box-shadow:0 0 30px rgba(0,0,0,.1);padding:24px;
/* 数字角标 */
min-width:16px;height:16px;padding:0 4px;border-radius:8px;background:#F85A54;color:#FFFFFF;font-size:11px;line-height:16px;
```

### 可直接复制的 Prompt

1. 做一个 B 站风格首页信息流：页面底色 #F1F2F3，卡片栅格 gap 20px。卡片由 16:10 封面（padding-top:56.25%，圆角 6px，占位 #F1F2F3）加标题与元信息组成，标题 #18191C、15px/22px、字重 500、两行截断，元信息 #9499A0、13px/17px。封面底部叠 38px 黑色渐变承载白色统计。卡片不加边框与阴影。
2. 实现两套主色按钮：主操作按钮背景 #00AEEC、文字 #FFFFFF、高 32px、圆角 8px、14px/500，hover #40C5F1、active #008AC5、disabled #80DAF6；参与型按钮背景 #FF6699，hover #FF8CB0、active #E84B85、disabled #FFB3CA。过渡 background-color .3s。
3. 做一个 B 站风格顶部搜索栏：搜索框高度 32px、圆角 6px、默认底色 #E3E5E7、2px transparent 边框、字号 14px、占位符 #9499A0；聚焦时底色变 #FFFFFF、边框变 #00AEEC、outline none。右侧放一个 #FF6699 的投稿按钮（宽 90px、高 32px、圆角 8px）。导航整体高度 64px，左右内边距 24px。
4. 实现 B 站风格浮层与下拉：浮层底色 #FFFFFF、圆角 12px、阴影 0 0 30px rgba(0,0,0,.1)、内边距 12px 0（小）或 24px（大，宽 328px）。浮层内列表项 hover 底色 #F1F2F3，文字 #18191C 14px，分割线 1px #E3E5E7。浮层不加描边，只用阴影区分层级。
5. 做一套 B 站风格深色主题：页面底色 #17181A、次级表面 #101011、骨架 #0A0B0C、主文字 #E7E9EB、次级文字 #A2A7AE、元信息 #757A81、常规边框 #2F3134、强边框 #46494D；主色 #0087BD、第二品牌色 #D44E7D、成功 #1FA251、警示 #D1403E。字阶与圆角（6/8/12px）沿用浅色版，不要自行反相颜色。

### 需人工复核项

- 主色口径冲突：本文 primary 取 #00AEEC（官方首页 CSS 的 --brand_blue = Lb5）；而哔哩哔哩小程序官方文档中 navigationBarBackgroundColor 与 tabBar.selectedColor 的默认值仍是 #FB7299（https://miniapp.bilibili.com/miniprogram-docs/reference/configuration/app）。两者并存，#00AEEC 是当前 Web 端主色，#FB7299 是旧版品牌粉/小程序默认值。落地前需人工确认目标端口径。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css 与 https://miniapp.bilibili.com/miniprogram-docs/reference/configuration/app
- 第三方来源 sokosumi.com 对 bilibili.com 的实测归档（标注 AI 生成）给出的阴影（0 1px 3px / 0 2px 8px / 0 3px 8px）、字阶（56/36/28/20/18/16/14/12px）与间距（4/8/16/24/32px）与官方首页 CSS 实测值不一致，本文未采信，第三方来源，非官方，需人工复核。来源：https://www.sokosumi.com/tools/design-md/analysis/bilibili
- 字阶 --v_fs_1 / --v_fs_2 / --v_fs_3 / --v_fs_6 在官方 CSS 中只定义了字号，未绑定字重；本文字重 400/500 为按全站 font-weight 出现频率（500 共 99 次、400 共 75 次）与卡片标题实测 font-weight:500 推定，需人工复核。行高 1.25 / 1.5 取自 --v_lh_sm / --v_lh_md，17px / 18px / 20px 取自同文件实测 line-height 声明。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- 深色模式的 hover / active 值（primary_hover #2C9CC8、primary_active #006996）官方 CSS 未提供深色语义别名，为按 b-style 深色色阶 Lb6 / Lb4 推导，非官方，需人工复核。深色基础色（bg1 #17181A、text1 #E7E9EB、brand_blue #0087BD 等）为官方 CSS 深色块实测值。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- preview.metrics 中的 nav_h（48px）、tab_h（50px）、tab_fs（10px）、h1（24px）为预览页占位值，官方首页 CSS 未公开导航栏与标签栏高度 token，需人工复核。
- 官网 https://www.bilibili.com/ 抓取返回验证码页面（标题为「验证码_哔哩哔哩」），未能从 HTML 中取得内联样式或 stylesheet 链接；本文色值改为从其引用的静态资源 s1.hdslb.com 首页 CSS 中提取。来源：https://www.bilibili.com/
- GitHub bilibili 组织下未发现公开的设计 token 或组件库仓库（flv.js、ijkplayer、GPT-SoVITS 等均为播放器/算法项目），B 站开放平台 https://openhome.bilibili.com 亦未公开设计规范文档。来源：https://api.github.com/orgs/bilibili/repos?per_page=100&sort=updated 与 https://openhome.bilibili.com/doc/4/
- 圆角 --v_radius_lg（10px）在官方 CSS 中已定义但本文未指定具体用途场景，需人工复核其对应组件。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- 响应式断点仅覆盖桌面 Web（1100 / 1140 / 1300 / 1367 / 1400 / 1560 / 1701 / 2060 / 2200px）；移动端 App 的断点、栅格与触控尺寸官方未公开，需人工复核。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- 字体 HarmonyOS_Regular / HarmonyOS_Medium 为站内自托管 woff2（分 Unicode 区间），外部项目无法直接引用；本文字体栈取官方全局 font-family 声明，HarmonyOS 未纳入，需人工复核目标项目是否需要引入。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- 官方首页 CSS 中未出现 #FB7299（实测出现 0 次），说明线上 Web 首页已不再使用该值；但第三方文章与小程序文档仍以其为品牌粉，第三方来源，非官方，需人工复核。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css

### 来源

- https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- https://www.bilibili.com/
- https://miniapp.bilibili.com/miniprogram-docs/reference/configuration/app
- https://miniapp.bilibili.com/miniprogram-docs/framework/ability/darkmode
- https://openhome.bilibili.com/doc/4/
- https://api.github.com/orgs/bilibili/repos?per_page=100&sort=updated
- https://www.sokosumi.com/tools/design-md/analysis/bilibili
