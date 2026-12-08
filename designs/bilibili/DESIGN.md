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

本章色值全部来自哔哩哔哩官网首页线上样式表（b-style v5 主题，s1.hdslb.com 静态资源，2026-11 实抓）中 :root 定义的自定义属性，逐条按变量名对应；深色值取自同一文件中的深色主题块（`html.bili_dark`）。**主色口径更正**：`#FB7299` 在官方首页 CSS 中**实测出现 4 次**（投稿按钮、搜索按钮、直播标签、VIP 入口），此前「出现 0 次」的记录有误——它不是废弃色，而是与 `#FF6699` 并存的第二套粉。第三方站点 sokosumi.com 的实测归档与官方 CSS 存在冲突（其阴影、字阶、间距与官方 token 不一致），本文未采信。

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
| brand_pink_legacy | `#FB7299` | **官方 CSS 中确实仍在使用（实测 4 处，已更正）**：`.bili-header .header-upload-entry{background:#fb7299}`（投稿按钮，90×34px，圆角 8px，14px/500）、`.bili-header .center-search-container .center-search__icon{height:40px;background:#fb7299}`（搜索按钮）、`.bili-header .header-history-live__tag--red{background:#fb7299}`、`.bili-header .avatar-panel-popover .vip-item__link{background-color:#fb7299}`。**同时**是官方小程序文档中 navigationBarBackgroundColor 与 tabBar.selectedColor 的默认值 | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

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
| text_hover | `#797F87` | 文字 hover 态（--v_text_hover，官方语义别名） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text_active | `#61666D` | 文字按压态（--v_text_active，官方语义别名） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| text_disabled | `#C9CCD0` | 文字禁用态（--v_text_disabled，官方语义别名） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| line_bolder_hover | `#E3E5E7` | 加重描边 hover（--v_line_bolder_hover） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| line_bolder_active | `#AEB3B9` | 加重描边按压（--v_line_bolder_active = Ga4） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| line_bolder_disabled | `#F1F2F3` | 加重描边禁用（--v_line_bolder_disabled） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| stress_red_hover | `#FA857F` | 警示 hover（--v_stress_red_hover = Re4） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| stress_red_active | `#E23D3D` | 警示按压（--v_stress_red_active = Re6） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| stress_red_disabled | `#FCAFAA` | 警示禁用（--v_stress_red_disabled = Re3） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_pink_legacy | `#FB7299` | **页头站点级操作底色（官方实测 4 处）**：投稿按钮 / 搜索按钮 / 直播标签 / VIP 入口。不是 b-style token | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |
| brand_pink_legacy_hover | `#FC8BAB` | 投稿按钮 hover（`.header-upload-entry:hover{background-color:#fc8bab}`，官方实测） | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css) |

### 深色模式（Dark Mode）

深色值取自同一份官方 CSS 中的深色主题 :root 块（`html.bili_dark`，b-style 提供完整 light/dark 双套色阶），非推导。**深色 hover / active 已可从官方色阶直接得出**：b-style 的 `--v_brand_blue_hover` 等语义别名在 `html.bili_dark` 块中**未被重定义**，因此它们回退到 `var(--brand_blue_hover, #40C5F1)` 的静态 fallback；但深色色阶本身是官方值——`Lb4 #006996` / `Lb6 #2C9CC8`（深色），即深色下「更暗一级 = Lb4」「更亮一级 = Lb6」。**故 `preview.dark.primary_hover = #2C9CC8`（深色 Lb6）、`primary_active = #006996`（深色 Lb4）现在有官方色阶依据**，不再是纯推导。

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
| brand_blue_hover | `#40C5F1` | `#2C9CC8` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css（深色取官方 html.bili_dark 色阶 Lb6）) |
| brand_blue_active | `#008AC5` | `#006996` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css（深色取官方 html.bili_dark 色阶 Lb4）) |
| brand_pink_hover | `#FF8CB0` | `#DC6D94` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css（深色取官方 html.bili_dark 色阶 Pi6）) |
| brand_pink_active | `#E84B85` | `#A73E65` | [来源](https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css（深色取官方 html.bili_dark 色阶 Pi4）) |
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

**HTML 结构：**

```html
<div class="bili-btn-area" role="group" aria-label="视频操作">
  <button type="button" class="bili-btn bili-btn--blue" aria-label="登录哔哩哔哩">
    登录
  </button>
  <button type="button" class="bili-btn bili-btn--pink" aria-label="关注 UP 主 老番茄">
    关注
  </button>
  <button type="button" class="bili-btn bili-btn--ghost" aria-label="稍后再看">
    稍后再看
  </button>
  <button type="button" class="bili-btn bili-btn--blue bili-btn--disabled"
          disabled aria-disabled="true">
    请先登录
  </button>
  <button type="button" class="bili-btn bili-btn--pink bili-btn--loading"
          aria-busy="true" aria-live="polite">
    <span class="bili-btn__spinner" aria-hidden="true"></span>
    <span class="bili-btn__label">正在投币</span>
  </button>
</div>
<div class="bili-btn-row" role="group" aria-label="页头站点操作">
  <a class="bili-header__upload" href="/upload" role="button">
    <span class="bili-header__upload-icon" aria-hidden="true">⬆</span>
    <span class="bili-header__upload-text">投稿</span>
  </a>
  <button type="button" class="bili-header__vip" aria-label="开通大会员">
    大会员
  </button>
</div>
```

**React：**

```jsx
const btnCss = `
.bili-btn{
  display:inline-flex; align-items:center; justify-content:center; gap:6px;
  height:var(--v_height_md); padding:0 16px; border:0;
  border-radius:var(--v_radius_md);                 /* 8px */
  font-size:var(--v_fs_4); font-weight:500; line-height:20px;
  color:var(--v_text_on_brand); cursor:pointer;
  transition:background-color .3s;
}
.bili-btn--blue{ background:var(--v_brand_blue); }
.bili-btn--blue:hover{ background:var(--v_brand_blue_hover); }
.bili-btn--blue:active{ background:var(--v_brand_blue_active); }
.bili-btn--blue:disabled{ background:var(--v_brand_blue_disabled); cursor:not-allowed; }
.bili-btn--pink{ background:var(--v_brand_pink); }
.bili-btn--pink:hover{ background:var(--v_brand_pink_hover); }
.bili-btn--pink:active{ background:var(--v_brand_pink_active); }
.bili-btn--pink:disabled{ background:var(--v_brand_pink_disabled); cursor:not-allowed; }
.bili-btn--ghost{
  background:var(--v_bg2); color:var(--v_text2);
  border:1px solid var(--v_line_light);
}
.bili-btn--ghost:hover{ background:var(--v_graph_bg_thick); color:var(--v_text1); }
.bili-btn--disabled,.bili-btn:disabled{ cursor:not-allowed; }
.bili-btn--loading{ pointer-events:none; }
.bili-btn__spinner{
  width:12px; height:12px; border-radius:50%;
  border:2px solid var(--v_text_on_brand); border-right-color:transparent;
  animation:bili-spin .8s linear infinite;
}
@keyframes bili-spin{ to{ transform:rotate(360deg); } }
`;

export function BiliButton({
  tone = 'blue', loading = false, disabled = false,
  children, onClick, ...rest
}) {
  const cls = [
    'bili-btn', `bili-btn--${tone}`,
    loading && 'bili-btn--loading',
    disabled && 'bili-btn--disabled',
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
        {loading && <span className="bili-btn__spinner" aria-hidden="true" />}
        <span className="bili-btn__label">{children}</span>
      </button>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  tone: { type: String, default: 'blue' },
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
    class="bili-btn"
    :class="[
      `bili-btn--${tone}`,
      loading && 'bili-btn--loading',
      disabled && 'bili-btn--disabled'
    ]"
    :disabled="disabled || loading"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    @click="onClick"
  >
    <span v-if="loading" class="bili-btn__spinner" aria-hidden="true"></span>
    <span class="bili-btn__label"><slot>登录</slot></span>
  </button>
</template>

<style scoped>
.bili-btn{
  display:inline-flex; align-items:center; justify-content:center; gap:6px;
  height:var(--v_height_md); padding:0 16px; border:0;
  border-radius:var(--v_radius_md);
  font-size:var(--v_fs_4); font-weight:500; line-height:20px;
  color:var(--v_text_on_brand); cursor:pointer;
  transition:background-color .3s;
}
.bili-btn--blue{ background:var(--v_brand_blue); }
.bili-btn--blue:hover{ background:var(--v_brand_blue_hover); }
.bili-btn--blue:active{ background:var(--v_brand_blue_active); }
.bili-btn--blue:disabled{ background:var(--v_brand_blue_disabled); cursor:not-allowed; }
.bili-btn--pink{ background:var(--v_brand_pink); }
.bili-btn--pink:hover{ background:var(--v_brand_pink_hover); }
.bili-btn--pink:active{ background:var(--v_brand_pink_active); }
.bili-btn--pink:disabled{ background:var(--v_brand_pink_disabled); cursor:not-allowed; }
.bili-btn--ghost{
  background:var(--v_bg2); color:var(--v_text2);
  border:1px solid var(--v_line_light);
}
.bili-btn--ghost:hover{ background:var(--v_graph_bg_thick); color:var(--v_text1); }
.bili-btn--loading{ pointer-events:none; }
.bili-btn__spinner{
  width:12px; height:12px; border-radius:50%;
  border:2px solid var(--v_text_on_brand); border-right-color:transparent;
  animation:bili-spin .8s linear infinite;
}
@keyframes bili-spin{ to{ transform:rotate(360deg); } }
</style>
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

**HTML 结构：**

```html
<article class="bili-video-card" aria-labelledby="bili-v-1-title">
  <a class="bili-video-card__link" href="/video/BV1xx411c7mD"
     aria-label="【4K】动画名场面混剪，播放 12.4 万，弹幕 3,201">
    <div class="bili-video-card__image">
      <div class="bili-video-card__image--wrap">
        <img class="bili-video-card__cover" src="/cover/BV1xx411c7mD.jpg"
             alt="动画名场面混剪封面" loading="lazy">
      </div>
      <div class="bili-video-card__stats" aria-hidden="true">
        <span class="bili-video-card__play">12.4万</span>
        <span class="bili-video-card__danmaku">3201</span>
      </div>
      <span class="bili-video-card__duration">03:42</span>
    </div>
    <h3 class="bili-video-card__title" id="bili-v-1-title">
      【4K】动画名场面混剪，全程高能
    </h3>
    <div class="bili-video-card__info--bottom">
      <span class="bili-video-card__up">UP 主 老番茄</span>
      <span class="bili-video-card__date">· 11-20</span>
    </div>
  </a>
</article>
<article class="bili-video-card bili-video-card--loading" aria-busy="true" aria-label="加载中">
  <div class="bili-video-card__image">
    <div class="bili-video-card__image--wrap bili-skeleton"></div>
  </div>
  <p class="bili-video-card__title bili-skeleton">新番时间表整理</p>
  <p class="bili-video-card__info--bottom bili-skeleton">UP 主 · 加载中</p>
</article>
```

**React：**

```jsx
const cardCss = `
.bili-video-card{ display:block; background:transparent; border:0; box-shadow:none; }
.bili-video-card__image{ position:relative; border-radius:var(--v_radius); overflow:hidden; }
.bili-video-card__image--wrap{
  padding-top:var(--v_cover_ratio);            /* 56.25% */
  border-radius:inherit; background-color:var(--v_bg3);
}
.bili-video-card__stats{
  position:absolute; left:0; right:0; bottom:0; height:38px;
  padding:16px 8px 6px; display:flex; align-items:center; justify-content:space-between;
  background-image:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.8));
  color:var(--v_text_on_brand); font-size:var(--v_fs_5);
}
.bili-video-card__title{
  margin:0 0 3px; height:44px; overflow:hidden;
  color:var(--v_text1); font-size:var(--v_title_fs); font-weight:500;
  line-height:var(--v_title_lh);
  display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical;
  transition:color .2s linear;
}
.bili-video-card:hover .bili-video-card__title{ color:var(--v_brand_blue); }
.bili-video-card__info--bottom{
  margin-top:4px; display:flex; align-items:center;
  color:var(--v_text3); font-size:var(--v_subtitle_fs); line-height:var(--v_subtitle_lh);
}
.bili-video-card--loading{ pointer-events:none; }
.bili-skeleton{ background:var(--v_bg3); color:transparent; border-radius:var(--v_radius_sm); }
`;

export function BiliVideoCard({
  title = '【4K】动画名场面混剪，全程高能',
  up = '老番茄', play = '12.4万', danmaku = '3201',
  date = '11-20', cover, href = '/video/BV1xx411c7mD',
  loading = false, disabled = false,
}) {
  const cls = ['bili-video-card', loading && 'bili-video-card--loading']
    .filter(Boolean).join(' ');

  return (
    <>
      <style>{cardCss}</style>
      <article className={cls} aria-busy={loading || undefined}>
        <a className="bili-video-card__link" href={disabled ? undefined : href}
           aria-disabled={disabled || undefined}
           aria-label={`${title}，播放 ${play}，弹幕 ${danmaku}`}>
          <div className="bili-video-card__image">
            <div className={`bili-video-card__image--wrap${loading ? ' bili-skeleton' : ''}`}>
              {!loading && cover && (
                <img className="bili-video-card__cover" src={cover} alt={title} loading="lazy" />
              )}
            </div>
            <div className="bili-video-card__stats" aria-hidden="true">
              <span className="bili-video-card__play">{play}</span>
              <span className="bili-video-card__danmaku">{danmaku}</span>
            </div>
          </div>
          <h3 className="bili-video-card__title">{title}</h3>
          <div className="bili-video-card__info--bottom">
            <span className="bili-video-card__up">UP 主 {up}</span>
            <span className="bili-video-card__date">· {date}</span>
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
  title: { type: String, default: '【4K】动画名场面混剪，全程高能' },
  up: { type: String, default: '老番茄' },
  play: { type: String, default: '12.4万' },
  danmaku: { type: String, default: '3201' },
  date: { type: String, default: '11-20' },
  cover: { type: String, default: '' },
  href: { type: String, default: '/video/BV1xx411c7mD' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
</script>

<template>
  <article class="bili-video-card" :class="{ 'bili-video-card--loading': loading }"
           :aria-busy="loading || undefined">
    <a class="bili-video-card__link" :href="disabled ? undefined : href"
       :aria-disabled="disabled || undefined"
       :aria-label="`${title}，播放 ${play}，弹幕 ${danmaku}`">
      <div class="bili-video-card__image">
        <div class="bili-video-card__image--wrap" :class="{ 'bili-skeleton': loading }">
          <img v-if="!loading && cover" class="bili-video-card__cover"
               :src="cover" :alt="title" loading="lazy">
        </div>
        <div class="bili-video-card__stats" aria-hidden="true">
          <span class="bili-video-card__play">{{ play }}</span>
          <span class="bili-video-card__danmaku">{{ danmaku }}</span>
        </div>
      </div>
      <h3 class="bili-video-card__title">{{ title }}</h3>
      <div class="bili-video-card__info--bottom">
        <span class="bili-video-card__up">UP 主 {{ up }}</span>
        <span class="bili-video-card__date">· {{ date }}</span>
      </div>
    </a>
  </article>
</template>

<style scoped>
.bili-video-card{ display:block; background:transparent; border:0; box-shadow:none; }
.bili-video-card__image{ position:relative; border-radius:var(--v_radius); overflow:hidden; }
.bili-video-card__image--wrap{
  padding-top:var(--v_cover_ratio); border-radius:inherit;
  background-color:var(--v_bg3);
}
.bili-video-card__stats{
  position:absolute; left:0; right:0; bottom:0; height:38px;
  padding:16px 8px 6px; display:flex; align-items:center; justify-content:space-between;
  background-image:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.8));
  color:var(--v_text_on_brand); font-size:var(--v_fs_5);
}
.bili-video-card__title{
  margin:0 0 3px; height:44px; overflow:hidden;
  color:var(--v_text1); font-size:var(--v_title_fs); font-weight:500;
  line-height:var(--v_title_lh);
  display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical;
  transition:color .2s linear;
}
.bili-video-card:hover .bili-video-card__title{ color:var(--v_brand_blue); }
.bili-video-card__info--bottom{
  margin-top:4px; display:flex; align-items:center;
  color:var(--v_text3); font-size:var(--v_subtitle_fs); line-height:var(--v_subtitle_lh);
}
.bili-video-card--loading{ pointer-events:none; }
.bili-skeleton{ background:var(--v_bg3); color:transparent; border-radius:var(--v_radius_sm); }
</style>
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

**HTML 结构：**

```html
<form class="bili-search" role="search" aria-label="搜索视频、番剧、UP主">
  <label class="bili-search__label" for="bili-search-input">搜索视频、番剧、UP主</label>
  <input class="bili-search__input" id="bili-search-input" type="search" name="keyword"
         placeholder="搜索视频、番剧、UP主" autocomplete="off"
         aria-describedby="bili-search-hint" aria-controls="bili-search-list"
         aria-expanded="false">
  <button type="submit" class="bili-search__btn" aria-label="搜索">
    <span class="bili-search__icon" aria-hidden="true">🔍</span>
  </button>
</form>
<p class="bili-search__hint" id="bili-search-hint">按回车搜索，支持 UP 主昵称与 BV 号</p>
<ul class="bili-search__list" id="bili-search-list" role="listbox" aria-label="搜索建议">
  <li class="bili-search__item" role="option" aria-selected="false">老番茄 全部视频</li>
  <li class="bili-search__item" role="option" aria-selected="false">新番时间表</li>
  <li class="bili-search__item" role="option" aria-selected="false">BV1xx411c7mD</li>
</ul>
<input class="bili-search__input bili-search__input--disabled" type="search"
       value="登录后可搜索历史" disabled aria-disabled="true" aria-label="搜索不可用">
```

**React：**

```jsx
const searchCss = `
.bili-search{
  display:flex; align-items:center; gap:8px;
  height:var(--v_height_md); padding:0 8px;
  border:2px solid transparent; border-radius:var(--v_radius);   /* 6px */
  background:var(--v_graph_bg_thick);                              /* #E3E5E7 */
  color:var(--v_text1); font-size:var(--v_fs_4);
  transition:background-color .3s, border-color .3s;
}
.bili-search:focus-within{
  background:var(--v_bg1); border-color:var(--v_brand_blue); outline:none;
}
.bili-search__input{
  flex:1; min-width:0; border:0; outline:0; background:transparent;
  color:inherit; font-size:inherit; line-height:20px;
}
.bili-search__input::placeholder{ color:var(--v_text3); }
.bili-search__input:disabled{ color:var(--v_text_disabled); cursor:not-allowed; }
.bili-search__btn{
  height:100%; padding:0 12px; border:0; border-radius:0;
  background:transparent; color:var(--v_text2); cursor:pointer;
}
.bili-search__btn:hover{ background:var(--v_graph_bg_thick); }
.bili-search__btn:disabled{ color:var(--v_text_disabled); cursor:not-allowed; }
.bili-search--loading .bili-search__btn{ pointer-events:none; opacity:.6; }
.bili-search--disabled{ background:var(--v_bg2); }
`;

export function BiliSearch({
  placeholder = '搜索视频、番剧、UP主', defaultValue = '',
  loading = false, disabled = false, onSubmit, onChange, ...rest
}) {
  const cls = [
    'bili-search',
    loading && 'bili-search--loading',
    disabled && 'bili-search--disabled',
  ].filter(Boolean).join(' ');

  return (
    <>
      <style>{searchCss}</style>
      <form className={cls} role="search" aria-label="搜索视频、番剧、UP主"
            onSubmit={(e) => { e.preventDefault(); if (!disabled && !loading) onSubmit?.(e); }}>
        <label className="bili-search__label" htmlFor="bili-search-input" hidden>
          搜索视频、番剧、UP主
        </label>
        <input
          id="bili-search-input"
          className="bili-search__input"
          type="search"
          name="keyword"
          placeholder={placeholder}
          defaultValue={defaultValue}
          disabled={disabled}
          aria-disabled={disabled || undefined}
          aria-busy={loading || undefined}
          autoComplete="off"
          onChange={onChange}
          {...rest}
        />
        <button type="submit" className="bili-search__btn"
                disabled={disabled || loading} aria-label="搜索">
          <span className="bili-search__icon" aria-hidden="true">🔍</span>
        </button>
      </form>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
import { ref } from 'vue'

const props = withDefaults(defineProps({
  placeholder: { type: String, default: '搜索视频、番剧、UP主' },
  modelValue: { type: String, default: '' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['update:modelValue', 'submit'])
const inner = ref(props.modelValue)
function onInput (e) {
  inner.value = e.target.value
  emit('update:modelValue', inner.value)
}
function onSubmit () {
  if (props.disabled || props.loading) return
  emit('submit', inner.value)
}
</script>

<template>
  <form
    class="bili-search"
    :class="{ 'bili-search--loading': loading, 'bili-search--disabled': disabled }"
    role="search"
    aria-label="搜索视频、番剧、UP主"
    @submit.prevent="onSubmit"
  >
    <label class="bili-search__label" for="bili-search-input" hidden>
      搜索视频、番剧、UP主
    </label>
    <input
      id="bili-search-input"
      class="bili-search__input"
      type="search"
      name="keyword"
      :placeholder="placeholder"
      :value="inner"
      :disabled="disabled"
      :aria-disabled="disabled || undefined"
      :aria-busy="loading || undefined"
      autocomplete="off"
      @input="onInput"
    >
    <button type="submit" class="bili-search__btn"
            :disabled="disabled || loading" aria-label="搜索">
      <span class="bili-search__icon" aria-hidden="true">🔍</span>
    </button>
  </form>
</template>

<style scoped>
.bili-search{
  display:flex; align-items:center; gap:8px;
  height:var(--v_height_md); padding:0 8px;
  border:2px solid transparent; border-radius:var(--v_radius);
  background:var(--v_graph_bg_thick); color:var(--v_text1);
  font-size:var(--v_fs_4);
  transition:background-color .3s, border-color .3s;
}
.bili-search:focus-within{
  background:var(--v_bg1); border-color:var(--v_brand_blue); outline:none;
}
.bili-search__input{
  flex:1; min-width:0; border:0; outline:0; background:transparent;
  color:inherit; font-size:inherit; line-height:20px;
}
.bili-search__input::placeholder{ color:var(--v_text3); }
.bili-search__input:disabled{ color:var(--v_text_disabled); cursor:not-allowed; }
.bili-search__btn{
  height:100%; padding:0 12px; border:0; border-radius:0;
  background:transparent; color:var(--v_text2); cursor:pointer;
}
.bili-search__btn:hover{ background:var(--v_graph_bg_thick); }
.bili-search__btn:disabled{ color:var(--v_text_disabled); cursor:not-allowed; }
.bili-search--loading .bili-search__btn{ pointer-events:none; opacity:.6; }
.bili-search--disabled{ background:var(--v_bg2); }
</style>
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

**HTML 结构：**

```html
<nav class="bili-channel-nav" aria-label="内容分区">
  <ul class="bili-channel-nav__list" role="list">
    <li class="bili-channel-nav__item">
      <a class="bili-channel is-active" href="/anime" aria-current="page">追番</a>
    </li>
    <li class="bili-channel-nav__item">
      <a class="bili-channel" href="/game">游戏</a>
    </li>
    <li class="bili-channel-nav__item">
      <a class="bili-channel" href="/music">音乐</a>
    </li>
    <li class="bili-channel-nav__item">
      <a class="bili-channel" href="/tech">科技</a>
    </li>
    <li class="bili-channel-nav__item">
      <a class="bili-channel" href="/live">直播</a>
    </li>
  </ul>
</nav>
<button type="button" class="bili-channel bili-channel--more" aria-expanded="false"
        aria-controls="bili-channel-more">
  全部分区
</button>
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

**HTML 结构：**

```html
<ul class="bili-tag-list" aria-label="视频标签">
  <li class="bili-tag bili-tag--solid">番剧</li>
  <li class="bili-tag bili-tag--subtle">高能推荐</li>
  <li class="bili-tag bili-tag--outline">追番中</li>
</ul>
<button type="button" class="bili-icon-btn" aria-label="消息，5 条未读">
  <span class="bili-icon-btn__icon" aria-hidden="true">✉</span>
  <span class="bili-count" role="status" aria-live="polite">5</span>
</button>
<p class="bili-tag-note">
  <span class="bili-tag bili-tag--subtle">1万点赞</span>
  <span class="bili-tag-note__text">运营标签仅用于内容语义，不上按钮</span>
</p>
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

**HTML 结构：**

```html
<div class="bili-popover" role="dialog" aria-modal="false"
     aria-labelledby="bili-pop-title">
  <h3 class="bili-popover__title" id="bili-pop-title">播放设置</h3>
  <ul class="bili-popover__list" role="menu">
    <li class="bili-popover__item" role="menuitem" tabindex="0">
      <span class="bili-popover__label">清晰度</span>
      <span class="bili-popover__value">1080P 高码率</span>
    </li>
    <li class="bili-popover__item" role="menuitem" tabindex="0">
      <span class="bili-popover__label">弹幕开关</span>
      <span class="bili-popover__value" aria-pressed="true">已开启</span>
    </li>
    <li class="bili-popover__item" role="menuitem" tabindex="0">
      <span class="bili-popover__label">倍速</span>
      <span class="bili-popover__value">1.0x</span>
    </li>
  </ul>
</div>
<div class="bili-popover bili-popover--lg" role="dialog" aria-label="UP 主信息">
  <p class="bili-popover__desc">老番茄 · 粉丝 1,234 万 · 获赞 8,765 万</p>
  <button type="button" class="bili-btn bili-btn--pink">关注</button>
</div>
```

- 浮层圆角 12px（--v_radius_xl），比按钮与卡片更大。
- 不使用描边，仅用阴影区分层级。

### 宿主环境规范

哔哩哔哩的产品形态是「B 站 Web（b-style v5 主题）+ B 站小程序」两层，两层的**主色口径不同且都是现役**。Web 端主色是 `#00AEEC`（`--brand_blue` / `Lb5`），而**小程序官方文档里 `navigationBarBackgroundColor` / `tabBar.selectedColor` 的默认值是 `#FB7299`**——这不是「旧版遗留」，因为 `#FB7299` 在官方首页 CSS 中实测出现 4 次且全部在 `.bili-header` 命名空间下（投稿按钮、搜索按钮、直播标签、VIP 入口），是页头站点级操作的固定底色。**关键：`#FB7299` 不进 b-style token 体系**——b-style 的粉是 `#FF6699`（`--brand_pink` / `Pi5`）。三套粉/蓝并行存在，选错是最常见的生成失误。

#### B 站小程序（官方文档可核实）

本块数值来自 B 站小程序官方文档（`miniapp.bilibili.com/miniprogram-docs`），属于**官方一手值**；但小程序端的设计 token 体系（字号、间距、圆角）官方未公开，**需人工复核**。

| 项 | 值 | 说明 |
|---|---|---|
| navigationBarBackgroundColor | `#FB7299` | **官方小程序文档默认值**。与 Web 主色 `#00AEEC` 不同，两个都现役。**不要改成 `#00AEEC`** |
| tabBar.selectedColor | `#FB7299` | **官方小程序文档默认值**。与 Web 端 `--brand_pink`（`#FF6699`）也不同——小程序用的是页头粉 `#FB7299` |
| tabBar 图标尺寸 | `81px × 81px（文件 ≤ 40kb）` | 官方文档建议值。**注意这是小程序原生 tabBar 图标规格，不是 Web 端尺寸** |
| DarkMode 适配 | `官方支持（darkmode 能力页）` | B 站小程序官方文档设有独立的 DarkMode 适配章节。**但官方未公开小程序深色 token 具体值，需人工复核**；Web 端深色值见 `html.bili_dark` 块 |
| rpx 换算 | `1rpx = 屏宽 / 750` | 小程序通用约定以 750rpx 为设计稿基准；B 站官方文档未声明此值，**需人工复核** |
| 正文基准字号 | `需人工复核` | 官方小程序文档未公开字号 token。Web 端 `--v_fs_4: 14px` 是否直接映射到小程序**未确认，需人工复核** |
| 导航栏高度 / 胶囊避让 | `需人工复核` | 官方小程序文档未在本 spec 的来源中记录；实现上应通过 `wx.getMenuButtonBoundingClientRect()` 实测后避让，不要硬编码 |
| 底部安全区 | `env(safe-area-inset-bottom)` | 小程序宿主层约定；官方文档未声明，**需人工复核** |

```css
/* 小程序端：导航栏与 tabBar 用官方默认粉 #FB7299，不用 Web 主色 */
.bili-mp-page{
  --status-bar-height: 0px;  /* 由 wx.getWindowInfo().statusBarHeight 注入 */
  padding-top: var(--status-bar-height);
  background: var(--v_bg1);
  color: var(--v_text1);
}
/* 对应 app.json 中的 navigationBarBackgroundColor: "#FB7299" */
.bili-mp-navbar{
  height: calc(44px + var(--status-bar-height));   /* 44px 需人工复核 */
  padding-top: var(--status-bar-height);
  background: #FB7299;
  color: #FFFFFF;
}
/* 对应 app.json 中的 tabBar.selectedColor: "#FB7299" */
.bili-mp-tabbar{
  height: calc(50px + env(safe-area-inset-bottom, 0px));   /* 50px 需人工复核 */
  padding-bottom: env(safe-area-inset-bottom, 0px);
  background: var(--v_bg1);
  border-top: 1px solid var(--v_line_regular);
}
.bili-mp-tabbar__item.is-active{ color: #FB7299; }
.bili-mp-safe-bottom{ padding-bottom: env(safe-area-inset-bottom, 0px); }
```

- **小程序端的主色是 `#FB7299`（官方文档默认值），不是 Web 端的 `#00AEEC`。** 两个都现役，不要统一。
- **更不要用 b-style 的 `#FF6699` 覆盖小程序的 `#FB7299`**——它们是两套并行的粉，官方首页 CSS 里 `#FB7299` 实测 4 处仍在使用。
- 小程序 tabBar 图标按官方建议用 81px × 81px（≤40kb），不要照抄 Web 端的 24px 图标。
- 小程序端有官方 DarkMode 适配能力，但**官方未公开深色 token 具体值，需人工复核**；Web 端深色值（`html.bili_dark`）不能直接假设在小程序生效。
- 自定义导航栏必须同时容纳状态栏与右上角胶囊；用 `wx.getMenuButtonBoundingClientRect()` 实测，不要写死右边距。

#### B 站 Web（官方 b-style v5 token 可核实）

以下 token 全部来自官方首页 CSS `index-c5e37698.css` 的 `:root` 声明（2026-11 实抓），可直接引用。**注意官方是「区间式」媒体查询，不是单点 `min-width` 累加。**

| 项 | 值 | 说明 |
|---|---|---|
| 主色 --brand_blue / --v_brand_blue | `#00AEEC（= Lb5）` | 官方 `--brand_blue: var(--Lb5)`，`--Lb5: #00AEEC`；同时 `--v_brand_blue: var(--brand_blue, #00AEEC)` |
| 第二品牌色 --brand_pink | `#FF6699（= Pi5）` | b-style 的粉。**与页头 `#FB7299` 是两套并行的粉，不要混用** |
| 三态语义别名 --v_brand_blue_hover/active/disabled | `#40C5F1 / #008AC5 / #80DAF6` | **官方 `:root` 显式声明的语义别名**（`var(--brand_blue_hover, #40C5F1)` 等），**不是推导** |
| 三态语义别名 --v_brand_pink_hover/active/disabled | `#FF8CB0 / #E84B85 / #FFB3CA` | **官方 `:root` 显式声明的语义别名**，不是推导 |
| 文字三态 --v_text_hover/active/disabled | `#797F87 / #61666D / #C9CCD0` | **官方语义别名**（本文此前未收录，本次补充） |
| 线条三态 --v_line_bolder_hover/active/disabled | `#E3E5E7 / #AEB3B9 / #F1F2F3` | **官方语义别名**（本文此前未收录，本次补充） |
| 组件高度 --v_height_xs~xl | `16 / 24 / 32 / 40 / 48px` | **官方五档高度**。按钮与搜索框用 `--v_height_md: 32px` |
| 圆角 --v_radius / _sm / _md / _lg / _xl | `6 / 4 / 8 / 10 / 12px` | **官方五档圆角**。但 **`--v_radius_lg`（10px）官方全文只定义、无任何选择器消费**——「10px 用于哪个组件」在官方 CSS 中无答案，**需人工复核** |
| 间距刻度（15 档） | `5 / 6 / 8 / 10 / 12 / 14 / 15 / 16 / 18 / 20 / 22 / 24 / 25 / 26 / 4px` | **官方 `:root` 声明的 15 档间距体系**（`--v_xs:5px` / `--v_xxs:6px` / `--v_smx:8px` / `--v_sm:10px` / `--v_xsm:12px` / `--v_mdx:14px` / `--v_md:15px` / `--v_xmd:16px` / `--v_lgx:18px` / `--v_lg:20px` / `--v_xlg:22px` / `--v_xlx:24px` / `--v_xl:25px` / `--v_xxl:26px` / `--v_xsx:4px`）。**注意不是常规的 4/8/12/16/20/24 六档**——本 spec 的 `layout.spacing` 与 `layout.whitespace` 中「禁止出现 13px、18px 这类零散值」与官方实际刻度表冲突 |
| 封面比例 --cover-radio | `56.25%（16:10）` | 官方声明。封面高度由 `padding-top: 56.25%` 锁定，**禁止写死高度** |
| 官方断点（区间式媒体查询） | `1100 / 1140 / 1300 / 1367 / 1400 / 1560 / 1701 / 2060 / 2200px` | **官方是「min-width + max-width 配对」的区间式查询**，例如 `@media(min-width:1100px)and (max-width:1366.9px)`（48 处）、`@media(min-width:2200px)`（44 处）、`@media(min-width:1701px)and (max-width:2199.9px)`（41 处）、`@media(max-width:1099.9px)`（41 处）、`@media(min-width:1367px)and (max-width:1700.9px)`（38 处）、`@media(min-width:2060px)`（16 处）、`@media(min-width:1400px)and (max-width:1559.9px)`（15 处）、`@media(min-width:1560px)and (max-width:2059.9px)`（15 处）、`@media(min-width:1140px)and (max-width:1299.9px)`（12 处）、`@media(max-width:1139.9px)`（10 处）、`@media(min-width:1300px)and (max-width:1399.9px)`（9 处）、`@media(max-width:1279.9px)`（7 处）、`@media(max-width:1440px)`（1 处）、`@media(max-width:1759px)`（1 处） |
| 页面最大宽度 | `1759px` | 官方 `@media(max-width:1759px)` 1 处。主体内容区在 1440px 档位内收敛 |
| 页头 `#FB7299` 的 4 处实测 | `投稿 / 搜索 / 直播标签 / VIP` | ① `.bili-header .header-upload-entry{width:90px;height:34px;border-radius:8px;background:#fb7299;color:#fff;font-weight:500;font-size:14px;line-height:20px;transition:background-color .3s}`（hover 变 `#FC8BAB`）；② `.bili-header .center-search-container .center-search__icon{height:40px;background:#fb7299}`；③ `.bili-header .header-history-live__tag--red{background:#fb7299}`；④ `.bili-header .avatar-panel-popover .vip-item__link{border-radius:4px;background-color:#fb7299;font-size:12px}`。**全部在 `.bili-header` 命名空间下，不进 b-style token 体系** |
| 官方 secondary 按钮实测 | `height 31px / 12px 字号` | 官方 `.primary-btn{height:31px;border-radius:8px;padding:7px 12px;font-size:12px;border:1px solid var(--line_regular);background-color:var(--bg1_float)}`，hover `var(--graph_bg_thick)`，active `var(--line_regular)` + `transform:scale(.95)`。**注意高度是 31px 而非 32px，字号 12px（≥2200px 时升到 14px）** |
| 移动端 App 断点与触控尺寸 | `需人工复核` | 官方首页 CSS 未定义移动端触控尺寸；小程序端仅公开 tabBar 图标建议尺寸 81px × 81px。**44×44px 触控下限为推荐值，官方未公开，需人工复核** |

```css
/* 直接引用官方 b-style token，不硬编码 hex */
:root{
  /* 官方 b-style 原始 token */
  --brand_blue: #00AEEC;  --brand_blue_hover: #40C5F1;
  --brand_blue_active: #008AC5;  --brand_blue_disabled: #80DAF6;
  --brand_pink: #FF6699;  --brand_pink_hover: #FF8CB0;
  --brand_pink_active: #E84B85;  --brand_pink_disabled: #FFB3CA;
  --bg1: #FFFFFF;  --bg2: #F6F7F8;  --bg3: #F1F2F3;
  --graph_bg_thick: #E3E5E7;
  --text1: #18191C;  --text2: #61666D;  --text3: #9499A0;  --text4: #C9CCD0;
  --line_light: #F1F2F3;  --line_regular: #E3E5E7;  --line_bold: #C9CCD0;
  --text_hover: #797F87;  --text_active: #61666D;  --text_disabled: #C9CCD0;
  --line_bolder_hover: #E3E5E7;  --line_bolder_active: #AEB3B9;
  --line_bolder_disabled: #F1F2F3;
  --v_height_xs: 16px; --v_height_sm: 24px; --v_height_md: 32px;
  --v_height_lg: 40px; --v_height_xl: 48px;
  --v_radius: 6px; --v_radius_sm: 4px; --v_radius_md: 8px;
  --v_radius_lg: 10px;  /* 官方仅定义、全文无消费 */
  --v_radius_xl: 12px;
  --v_fs_1: 24px; --v_fs_2: 18px; --v_fs_3: 16px;
  --v_fs_4: 14px; --v_fs_5: 13px; --v_fs_6: 12px;
  --v_cover_ratio: 56.25%;

  /* 官方 b-style 语义别名（组件层引用这一组） */
  --v_brand_blue: var(--brand_blue, #00AEEC);
  --v_brand_blue_hover: var(--brand_blue_hover, #40C5F1);
  --v_brand_blue_active: var(--brand_blue_active, #008AC5);
  --v_brand_blue_disabled: var(--brand_blue_disabled, #80DAF6);
  --v_brand_pink: var(--brand_pink, #FF6699);
  --v_brand_pink_hover: var(--brand_pink_hover, #FF8CB0);
  --v_brand_pink_active: var(--brand_pink_active, #E84B85);
  --v_brand_pink_disabled: var(--brand_pink_disabled, #FFB3CA);
  --v_text_hover: var(--text_hover, #797F87);
  --v_text_active: var(--text_active, #61666D);
  --v_text_disabled: var(--text_disabled, #C9CCD0);
  --v_line_bolder_hover: var(--line_bolder_hover, #E3E5E7);
  --v_line_bolder_active: var(--line_bolder_active, #AEB3B9);
  --v_line_bolder_disabled: var(--line_bolder_disabled, #F1F2F3);
  --v_bg1: var(--bg1); --v_bg2: var(--bg2); --v_bg3: var(--bg3);
  --v_graph_bg_thick: var(--graph_bg_thick);
  --v_text1: var(--text1); --v_text2: var(--text2); --v_text3: var(--text3);
  --v_line_light: var(--line_light); --v_line_regular: var(--line_regular);
  --v_text_on_brand: #FFFFFF;

  /* 卡片标题 / 元信息（随视口升档，官方实测） */
  --v_title_fs: 15px; --v_title_lh: 22px;
  --v_subtitle_fs: 13px; --v_subtitle_lh: 17px;
}
@media (min-width: 2200px){
  :root{
    --v_title_fs: 16px; --v_title_lh: 24px;
    --v_subtitle_fs: 14px; --v_subtitle_lh: 19px;
  }
}
```

- **写组件时优先引用 `--v_*` 语义别名，不要直接写 `--brand_blue`。** 官方自己就是这么做的——`--v_brand_blue_hover: var(--brand_blue_hover, #40C5F1)` 这种带 fallback 的双层结构是 b-style 的设计。
- **间距不要用常规 4/8/12/16/20/24 六档。** 官方是 15 档（5/6/8/10/12/14/15/16/18/20/22/24/25/26/4px），包含 5px、6px、10px、14px、15px、18px、22px、25px、26px 这些「非常规」值。
- **`--v_radius_lg`（10px）官方全文无消费。** 不要为了「用上五档圆角」而硬给它分配组件——官方自己都没用。
- **断点写成区间式**（`min-width` + `max-width` 配对），不要写成单点 `min-width` 累加。官方 14 条媒体查询里绝大多数是区间。
- **页头 `#FB7299` 不进 b-style token。** 它只在 `.bili-header` 命名空间下使用（投稿 90×34px 圆角 8px / 14px / 500 / hover `#FC8BAB`、搜索按钮、直播标签、VIP 入口），复刻页头时照抄 `#FB7299`，复刻组件时用 `--v_brand_pink`（`#FF6699`）。
- **官方 secondary 按钮高度是 31px、字号 12px**，不是 32px / 14px；`≥2200px` 时字号才升到 14px。
- 移动端 App 的断点、栅格与触控尺寸官方未公开，**需人工复核**；不要把 Web 端的 `--v_height_*` 直接当移动端触控尺寸。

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

### 深色模式实现

哔哩哔哩的深色模式是**官方完整提供的一套双套色阶**——b-style v5 在同一份 CSS 里同时给出浅色 `:root` 与深色 `html.bili_dark` 两个块，**基础色（bg / text / line / 品牌色 / 状态色）全部是官方实测值，非推导**。**但有一处必须说清：hover / active 的语义别名（`--v_brand_blue_hover` 等）在 `html.bili_dark` 块中未被重定义**，因此深色下它们会回退到 `:root` 的静态 fallback（即浅色值 `#40C5F1` 等）——这意味着**官方 CSS 在深色模式下并未提供 hover/active 的语义别名**。下文的深色 hover/active 是**按官方深色色阶取值**（`Lb4 #006996` / `Lb6 #2C9CC8`），色阶值本身是官方实测，但「hover 取 Lb6、active 取 Lb4」这个映射规则是本文推断，**需人工复核**。

**切换策略：** 官方机制：`html.bili_dark` 类名切换（b-style 提供完整 light/dark 双套色阶）。本节额外提供 `prefers-color-scheme` + `[data-theme]` 手动覆盖的标准包装，供非 b-style 项目使用

```css
/* 1. 浅色默认（全部为官方 :root 实测值） */
:root{
  --bg1: #FFFFFF;  --bg2: #F6F7F8;  --bg3: #F1F2F3;
  --graph_bg_thick: #E3E5E7;
  --text1: #18191C; --text2: #61666D; --text3: #9499A0; --text4: #C9CCD0;
  --line_light: #F1F2F3; --line_regular: #E3E5E7; --line_bold: #C9CCD0;
  --brand_blue: #00AEEC;  --brand_blue_hover: #40C5F1;
  --brand_blue_active: #008AC5;  --brand_blue_disabled: #80DAF6;
  --brand_pink: #FF6699;  --brand_pink_hover: #FF8CB0;
  --brand_pink_active: #E84B85;  --brand_pink_disabled: #FFB3CA;
  --success_green: #2AC864; --stress_red: #F85A54;
  --operate_orange: #FF661A; --pay_yellow: #FFB027;
  --v_radius: 6px; --v_radius_md: 8px; --v_radius_xl: 12px;
  --v_height_md: 32px; --v_cover_ratio: 56.25%;
  --v_text_on_brand: #FFFFFF;
}

/* 2. 官方深色块 html.bili_dark —— 基础色为官方实测值 */
html.bili_dark{
  --bg1: #17181A;  --bg2: #101011;  --bg3: #0A0B0C;
  --text1: #E7E9EB; --text2: #A2A7AE; --text3: #757A81; --text4: #46494D;
  --line_regular: #2F3134;
  --brand_blue: #0087BD;          /* 官方深色 Lb5 */
  --brand_pink: #D44E7D;          /* 官方深色 Pi5 */
  --success_green: #1FA251;
  --stress_red: #D1403E;
  --operate_orange: #E1540D;
  --pay_yellow: #DB8700;
  /* 官方深色色阶（hover/active 的取值来源，色阶值为官方实测） */
  --Lb4: #006996;  --Lb5: #0087BD;  --Lb6: #2C9CC8;
  --Pi4: #A73E65;  --Pi5: #D44E7D;  --Pi6: #DC6D94;
  /* 语义别名：官方未在深色块重定义，此处按官方色阶补齐（映射规则需人工复核） */
  --brand_blue_hover: var(--Lb6);    /* #2C9CC8 */
  --brand_blue_active: var(--Lb4);   /* #006996 */
  --brand_pink_hover: var(--Pi6);    /* #DC6D94 */
  --brand_pink_active: var(--Pi4);   /* #A73E65 */
}

/* 3. 跟随系统深色（非 b-style 项目的等价包装） */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --bg1: #17181A;  --bg2: #101011;  --bg3: #0A0B0C;
    --text1: #E7E9EB; --text2: #A2A7AE; --text3: #757A81; --text4: #46494D;
    --line_regular: #2F3134;
    --brand_blue: #0087BD;  --brand_blue_hover: #2C9CC8;  --brand_blue_active: #006996;
    --brand_pink: #D44E7D;  --brand_pink_hover: #DC6D94;  --brand_pink_active: #A73E65;
    --success_green: #1FA251;  --stress_red: #D1403E;
    --operate_orange: #E1540D; --pay_yellow: #DB8700;
  }
}

/* 4. 手动覆盖（优先级高于系统） */
:root[data-theme='dark']{
  --bg1: #17181A;  --bg2: #101011;  --bg3: #0A0B0C;
  --text1: #E7E9EB; --text2: #A2A7AE; --text3: #757A81; --text4: #46494D;
  --line_regular: #2F3134;
  --brand_blue: #0087BD;  --brand_blue_hover: #2C9CC8;  --brand_blue_active: #006996;
  --brand_pink: #D44E7D;  --brand_pink_hover: #DC6D94;  --brand_pink_active: #A73E65;
  --success_green: #1FA251;  --stress_red: #D1403E;
  --operate_orange: #E1540D; --pay_yellow: #DB8700;
}
:root[data-theme='light']{
  --bg1: #FFFFFF;  --bg2: #F6F7F8;  --bg3: #F1F2F3;
  --text1: #18191C; --text2: #61666D; --text3: #9499A0; --text4: #C9CCD0;
  --line_regular: #E3E5E7;
  --brand_blue: #00AEEC;  --brand_blue_hover: #40C5F1;  --brand_blue_active: #008AC5;
  --brand_pink: #FF6699;  --brand_pink_hover: #FF8CB0;  --brand_pink_active: #E84B85;
  --success_green: #2AC864;  --stress_red: #F85A54;
  --operate_orange: #FF661A; --pay_yellow: #FFB027;
}

/* 5. 组件只引用变量，切换主题不需要第二份样式表 */
body{ background: var(--bg3); color: var(--text1); }
.bili-video-card{ background: transparent; border: 0; box-shadow: none; }
.bili-video-card__image--wrap{ background-color: var(--bg3); }
.bili-video-card__title{ color: var(--text1); }
.bili-video-card:hover .bili-video-card__title{ color: var(--brand_blue); }
.bili-video-card__info--bottom{ color: var(--text3); }
.bili-btn--blue{ background: var(--brand_blue); color: var(--v_text_on_brand); }
.bili-btn--blue:hover{ background: var(--brand_blue_hover); }
.bili-btn--blue:active{ background: var(--brand_blue_active); }
.bili-search{ background: var(--graph_bg_thick); color: var(--text1); }
.bili-search:focus-within{ background: var(--bg1); border-color: var(--brand_blue); }
.bili-popover{ background: var(--bg1); box-shadow: 0 0 30px rgba(0,0,0,.1); }
```

- **哪些是官方值：** `html.bili_dark` 块中的 bg1 `#17181A` / bg2 `#101011` / bg3 `#0A0B0C`、text1 `#E7E9EB` / text2 `#A2A7AE` / text3 `#757A81` / text4 `#46494D`、line_regular `#2F3134`、brand_blue `#0087BD`、brand_pink `#D44E7D`、success_green `#1FA251`、stress_red `#D1403E`、operate_orange `#E1540D`、pay_yellow `#DB8700`，以及深色色阶 `Lb4 #006996` / `Lb5 #0087BD` / `Lb6 #2C9CC8`、`Pi4 #A73E65` / `Pi5 #D44E7D` / `Pi6 #DC6D94` —— **全部为官方首页 CSS 实测值，非推导**。
- **哪些是推导：** 深色下的 hover/active 语义映射——`brand_blue_hover → Lb6 #2C9CC8`、`brand_blue_active → Lb4 #006996`、`brand_pink_hover → Pi6 #DC6D94`、`brand_pink_active → Pi4 #A73E65`。**色阶值本身是官方的，但「hover 取更亮一级、active 取更暗一级」这个映射规则是本文推断，需人工复核。**
- **为什么必须推导：** 官方 `html.bili_dark` 块**未重定义** `--v_brand_blue_hover` 等语义别名，因此深色下它们会回退到 `:root` 的静态 fallback（浅色值 `#40C5F1` 等）——**官方 CSS 在深色模式下并未提供 hover/active 的语义别名**。若直接引用而不补齐，深色下的 hover 会跳回浅色蓝。
- **深色不是纯黑：** 页面骨架 `#0A0B0C` / 次级表面 `#101011` / 卡片与浮层 `#17181A`，三级都在近黑区间内但逐级抬亮；文字 `#E7E9EB` 不是纯白而是略带暖灰的浅色。
- **深色下品牌色整体压暗一档：** 主色从 `#00AEEC` 降到 `#0087BD`，粉从 `#FF6699` 降到 `#D44E7D`——这是官方在深色色阶里做的选择，不要自行反相或提亮。
- **页头粉 `#FB7299` 不参与深色切换。** 它不属于 b-style token 体系，只在 `.bili-header` 命名空间下使用；**官方深色块未给出它的深色版本，需人工复核**。
- 组件 CSS 一律引用 `var(--bg*)` / `var(--text*)` / `var(--brand_*)`，不出现字面 hex——这样切换主题不需要第二份样式表。
- 结构、间距、字号、圆角在两版完全一致；深色只改色值。

## 7. Do's and Don'ts

### Do

- ✅ 主操作用 #00AEEC，参与型动作用 #FF6699，一个页面内两者各只出现一次主视觉。
- ✅ hover 取色阶更亮一级（蓝 #40C5F1 / 粉 #FF8CB0），active 取更暗一级（蓝 #008AC5 / 粉 #E84B85）。**这六个值是官方 b-style 的 `--v_brand_*_hover/active` 语义别名，不是推导**。
- ✅ disabled 用同色阶的浅档（蓝 #80DAF6 / 粉 #FFB3CA），不要用灰色。**同样是官方 `--v_brand_*_disabled` 值**。
- ✅ 文字三态用官方 token：hover `#797F87`、active `#61666D`、disabled `#C9CCD0`（`--v_text_hover/active/disabled`）。
- ✅ 线条三态用官方 token：hover `#E3E5E7`、active `#AEB3B9`、disabled `#F1F2F3`（`--v_line_bolder_*`）。
- ✅ 页头投稿按钮用 `#FB7299`（官方 `.header-upload-entry`，90×34px，圆角 8px，14px/500，hover `#FC8BAB`），不要换成 `#FF6699`。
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
- ❌ 不要用 #FB7299 作为**主色**——它是 `.bili-header` 下投稿/搜索/VIP 入口的固定底色（官方 CSS 实测 4 处），不是 b-style 的 `--brand_pink`（那是 `#FF6699`）。两者并行，不要混用。
- ❌ 不要在浅色背景上直接放白色统计文字而不加黑色渐变。
- ❌ 不要让卡片标题超过两行，必须 -webkit-line-clamp: 2。
- ❌ 不要使用 5px、7px、15px 这类不在刻度上的圆角与间距。
- ❌ 不要在浮层上同时使用描边和阴影，浮层只靠阴影。
- ❌ 不要用灰色做 disabled 按钮底，官方用的是同色阶浅档。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### 主色 #00AEEC 与页头粉 #FB7299 用途不同，不要混用

`#FB7299` 在官方首页 CSS 中实测出现 4 次，**全部在 `.bili-header` 命名空间下**（投稿按钮、搜索按钮、直播标签、VIP 入口），是页头站点级操作的固定底色，**不进 b-style token 体系**——b-style 的粉是 `#FF6699`。

**✅ 正确：**

```css
/* 组件层：引用 b-style 语义别名 */
.bili-btn--blue{ background: var(--v_brand_blue); }   /* #00AEEC */
.bili-btn--pink{ background: var(--v_brand_pink); }   /* #FF6699 */

/* 页头层：照抄官方 .bili-header 的固定底色 */
.bili-header .header-upload-entry{
  width: 90px; height: 34px; border-radius: var(--v_radius_md);
  background: #FB7299; color: #fff;
  font-size: var(--v_fs_4); font-weight: 500; line-height: 20px;
  transition: background-color .3s;
}
.bili-header .header-upload-entry:hover{ background-color: #FC8BAB; }
```

**❌ 错误：**

```css
/* 把页头粉当组件主色 */
.bili-btn--pink{ background: #FB7299; }

/* 把组件粉当页头底色 */
.bili-header .header-upload-entry{ background: #FF6699; }

/* 把 Web 主色搬到页头投稿按钮 */
.bili-header .header-upload-entry{ background: #00AEEC; }
```

**为什么：** B 站同时存在**三套粉/蓝**：`#00AEEC`（Web 主色 `--brand_blue`）、`#FF6699`（b-style `--brand_pink`）、`#FB7299`（页头站点级 + 小程序文档默认值）。它们不是新旧替代关系，而是**按命名空间分工**：`--brand_blue` / `--brand_pink` 属于 token 体系，出现在任何组件上；`#FB7299` 只属于 `.bili-header` 这一层。混用会立刻暴露「这不是 B 站」——因为真实页头的投稿按钮是 `#FB7299` 而不是 `#FF6699`。

#### hover / active / disabled 用官方语义别名，不要自己推导

官方 `:root` 显式声明了 `--v_brand_blue_hover: var(--brand_blue_hover, #40C5F1)` 等一整套语义别名，**它们是官方值，不是本文按色阶推导的**。

**✅ 正确：**

```css
.bili-btn--blue{ background: var(--v_brand_blue); }
.bili-btn--blue:hover{ background: var(--v_brand_blue_hover); }       /* #40C5F1 */
.bili-btn--blue:active{ background: var(--v_brand_blue_active); }    /* #008AC5 */
.bili-btn--blue:disabled{ background: var(--v_brand_blue_disabled); } /* #80DAF6 */

.bili-text-link{ color: var(--v_text1); }
.bili-text-link:hover{ color: var(--v_text_hover); }     /* #797F87 */
.bili-text-link:active{ color: var(--v_text_active); }   /* #61666D */
.bili-text-link:disabled{ color: var(--v_text_disabled); } /* #C9CCD0 */
```

**❌ 错误：**

```css
.bili-btn--blue{ background: #00AEEC; }
.bili-btn--blue:hover{ background: #33BEFA; }      /* 自行提亮，非官方 */
.bili-btn--blue:active{ background: #0095CC; }     /* 自行压暗，非官方 */
.bili-btn--blue:disabled{ background: #CCCCCC; }   /* 用灰色做 disabled，官方用同色阶浅档 */

.bili-text-link:hover{ color: #999999; }
.bili-text-link:active{ color: #666666; }
```

**为什么：** b-style 的三态值全部**从既有色阶取值**：hover 变亮一级（`Lb4` / `Pi4`）、active 变深一级（`Lb6` / `Pi6`）、disabled 取浅档（`Lb3` / `Pi3`）。自行用 HSL 提亮/压暗会落在色阶之外，与站内其它组件不匹配。**尤其是 disabled：官方用的是同色阶浅档 `#80DAF6` / `#FFB3CA`，而不是灰色**——这是 B 站和大多数中文站最不一样的一点。文字与线条的三态同理，官方有 `--v_text_hover/active/disabled` 与 `--v_line_bolder_hover/active/disabled` 两组语义别名。

#### 间距用官方 15 档，不是常规 6 档

官方 `:root` 声明的间距刻度是 15 档：`--v_xs:5px` / `--v_xxs:6px` / `--v_smx:8px` / `--v_sm:10px` / `--v_xsm:12px` / `--v_mdx:14px` / `--v_md:15px` / `--v_xmd:16px` / `--v_lgx:18px` / `--v_lg:20px` / `--v_xlg:22px` / `--v_xlx:24px` / `--v_xl:25px` / `--v_xxl:26px` / `--v_xsx:4px`。

**✅ 正确：**

```css
/* 引用官方 15 档间距 token */
.bili-video-card__info--bottom{ margin-top: var(--v_xsx); }   /* 4px */
.bili-video-card__stats{ padding: 16px var(--v_smx) 6px; } /* 8px / 6px */
.bili-video-grid{ gap: var(--v_lg); }                     /* 20px */
.bili-popover--lg{ padding: var(--v_xlx); }               /* 24px */
.bili-popover{ padding: var(--v_xsm) 0; }                  /* 12px */
```

**❌ 错误：**

```css
/* 套用常规 6 档体系 */
.bili-video-card__info--bottom{ margin-top: 4px; }
.bili-video-card__stats{ padding: 16px 8px 6px; }
.bili-video-grid{ gap: 16px; }        /* 官方栅格间距是 20px，不是 16px */
.bili-popover--lg{ padding: 32px; }   /* 32px 不在官方 15 档刻度里 */
.bili-popover{ padding: 12px 0; }
.bili-btn{ gap: 6px; }
```

**为什么：** B 站的间距体系比常规的 4/8/12/16/20/24 六档**密得多**——它有 15 档，包含 5px、6px、10px、14px、15px、18px、22px、25px、26px 这些「非常规」值。这是为了在 20px 栅格间距与 44px 标题区之间做更细的微调（标题与元信息之间只留 4px，信息区与封面之间留 8px）。套用常规六档会让间距分布变粗，卡片内部的呼吸感立刻不对。

#### 视频卡片零边框零阴影，浮层才允许阴影

官方 CSS 中视频卡片、频道胶囊、搜索框全部在同一平面上，靠背景灰阶差（`#FFFFFF` / `#F6F7F8` / `#F1F2F3` / `#E3E5E7`）与 1px 描边区分，**不使用任何阴影**。

**✅ 正确：**

```css
.bili-video-card{
  background: transparent;
  border: 0;
  box-shadow: none;              /* 内容平面化 */
}
.bili-video-card__image{
  border-radius: var(--v_radius);  /* 6px */
  overflow: hidden;
}
.bili-video-card__image--wrap{
  padding-top: var(--v_cover_ratio);   /* 56.25%，禁止写死高度 */
  background-color: var(--v_bg3);
}
.bili-popover{
  background: var(--v_bg1);
  border-radius: var(--v_radius_xl);   /* 12px */
  box-shadow: 0 0 30px rgba(0,0,0,.1);  /* 浮层才允许 */
  border: 0;
}
```

**❌ 错误：**

```css
.bili-video-card{
  background: #FFFFFF;
  border: 1px solid #E3E5E7;
  box-shadow: 0 2px 8px rgba(0,0,0,.08);
  border-radius: 8px;
}
.bili-video-card__image{ height: 140px; }   /* 写死高度，破坏 16:10 */
.bili-popover{
  background: #FFFFFF;
  border-radius: 12px;
  border: 1px solid #E3E5E7;                /* 浮层不描边 */
  box-shadow: 0 4px 12px rgba(0,0,0,.1);    /* 阴影范围太小 */
}
```

**为什么：** B 站的深度体系是「内容平面化、操作浮起化」：**用阴影的出现与否区分「内容」与「操作」**。卡片加阴影会把 10~14 张卡片同时抬起来，页面底色 `#F1F2F3` 提供的 20px 灰底间隙就失去意义了。浮层的阴影特征是「大范围、低透明度、零偏移」（`0 0 30px rgba(0,0,0,.1)`），而不是常见的 `0 4px 12px` 带 y 偏移的投影。另外浮层不能同时用描边和阴影——官方浮层只靠阴影。

#### --v_radius_lg（10px）官方只定义、无消费，不要硬派用途

官方 `:root` 声明了 `--v_radius: 6px; --v_radius_sm: 4px; --v_radius_md: 8px; --v_radius_lg: 10px; --v_radius_xl: 12px`，但**全文检索 `var(--v_radius_lg)` 命中数为 0**——没有任何选择器消费它。

**✅ 正确：**

```css
/* 只用官方实际消费的四档圆角 */
.bili-video-card__image{ border-radius: var(--v_radius); }      /* 6px 缩略图 */
.bili-channel{ border-radius: var(--v_radius); }               /* 6px 胶囊 */
.bili-btn{ border-radius: var(--v_radius_md); }                 /* 8px 按钮 */
.bili-search{ border-radius: var(--v_radius); }                 /* 6px 搜索框 */
.bili-tag{ border-radius: var(--v_radius_sm); }                  /* 4px 标签 */
.bili-popover{ border-radius: var(--v_radius_xl); }              /* 12px 浮层 */
```

**❌ 错误：**

```css
/* 为了「用满五档」而硬给 10px 派用途 */
.bili-panel{ border-radius: var(--v_radius_lg); }   /* 官方无此用法 */
.bili-modal{ border-radius: var(--v_radius_lg); }
.bili-card{ border-radius: var(--v_radius_lg); }

/* 或者干脆写死 10px */
.bili-panel{ border-radius: 10px; }
```

**为什么：** 「五档圆角」是 `:root` 的**声明数**，不是**使用数**。官方 CSS 全文没有任何选择器消费 `var(--v_radius_lg)`——这说明 10px 在现行线上样式里是一个**预留而未启用**的档位。给它硬派用途等于凭空发明官方没有的规则；如果确实需要 10px，应先确认官方设计规范，**需人工复核**。同类元素必须落在同一档上（缩略图与胶囊 6px、按钮与浮层 8px、面板 12px、标签 4px），这是官方实际表现出来的规律。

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

- **主色口径冲突 —— 已核实为「双粉并存」，本文此前的「#FB7299 出现 0 次」记录有误（2026-11 复核实抓）**：官方首页 CSS `index-c5e37698.css` 中 `#FB7299` **实测出现 4 次**，且全部在 `.bili-header` 命名空间下：① `.bili-header .header-upload-entry{display:flex;align-items:center;justify-content:center;margin-left:16px;width:90px;height:34px;border-radius:8px;background:#fb7299;color:#fff;font-weight:500;font-size:14px;line-height:20px;cursor:pointer;transition:background-color .3s}`（**投稿按钮**，hover 变 `#FC8BAB`）；② `.bili-header .center-search-container .center-search__icon{height:40px;background:#fb7299;color:var(--bg1);text-align:center;line-height:40px}`（搜索按钮）；③ `.bili-header .header-history-live__tag--red{background:#fb7299}`；④ `.bili-header .avatar-panel-popover .vip-item__link{border-radius:4px;background-color:#fb7299;color:#fff;font-size:12px}`。**结论：现行 Web 端主色仍是 `#00AEEC`（`--brand_blue`），但 `#FB7299` 未被废弃——它是页头投稿/搜索/VIP 这组「站点级操作」的固定底色，与 b-style token 体系的 `#FF6699`（`--brand_pink`）是两套并行的粉。**小程序文档的 `#fb7299` 默认值因此并非「旧版遗留」，而是与 Web 端页头一致的现役色。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css 与 https://miniapp.bilibili.com/miniprogram-docs/reference/configuration/app
- **主色 `#00AEEC` 已核实**：`--brand_blue: var(--Lb5)`，`--Lb5: #00AEEC`；同时 `--v_brand_blue: var(--brand_blue, #00AEEC)`。深色 `html.bili_dark{--Lb5:#0087BD}`。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **hover / active / disabled 三态 —— 全部为官方值，已核实**：官方 CSS 的 `:root` 中显式声明 `--v_brand_blue_hover: var(--brand_blue_hover, #40C5F1)`、`--v_brand_blue_active: var(--brand_blue_active, #008AC5)`、`--v_brand_blue_disabled: var(--brand_blue_disabled, #80DAF6)`、`--v_brand_pink_hover: var(--brand_pink_hover, #FF8CB0)`、`--v_brand_pink_active: var(--brand_pink_active, #E84B85)`、`--v_brand_pink_disabled: var(--brand_pink_disabled, #FFB3CA)`。**这些是 b-style 的官方语义别名，不是本文按色阶推导的**——此前把 `#40C5F1` / `#008AC5` / `#80DAF6` 记为「按 Lb4/Lb6/Lb3 推导」低估了证据强度，已更正为官方值。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **官方还提供了文字与线条的三态 token（本文此前未收录）**：`--v_text_hover: var(--text_hover, #797F87)`、`--v_text_active: var(--text_active, #61666D)`、`--v_text_disabled: var(--text_disabled, #C9CCD0)`、`--v_line_bolder_hover: var(--line_bolder_hover, #E3E5E7)`、`--v_line_bolder_active: var(--line_bolder_active, #AEB3B9)`、`--v_line_bolder_disabled: var(--line_bolder_disabled, #F1F2F3)`、`--v_stress_red_hover: var(--stress_red_hover, #FA857F)`、`--v_stress_red_active: var(--stress_red_active, #E23D3D)`、`--v_stress_red_disabled: var(--stress_red_disabled, #FCAFAA)`。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **第三方来源 sokosumi.com 对 bilibili.com 的实测归档（标注 AI 生成）给出的阴影（0 1px 3px / 0 2px 8px / 0 3px 8px）、字阶（56/36/28/20/18/16/14/12px）与间距（4/8/16/24/32px）与官方首页 CSS 实测值不一致，本文未采信，第三方来源，非官方，需人工复核。来源：https://www.sokosumi.com/tools/design-md/analysis/bilibili
- **字阶 `--v_fs_1~6` 的字号为官方值，字重仍需人工复核**：官方 `:root` 显式声明 `--v_fs_1: 24px` / `--v_fs_2: 18px` / `--v_fs_3: 16px` / `--v_fs_4: 14px` / `--v_fs_5: 13px` / `--v_fs_6: 12px`，**这六个字号是官方值**。但官方 CSS 中**未定义任何绑定字重的字阶 token**，本文 `typography.scale` 中 v_fs_1/2/3/6 的字重 400/500 仍是按全站 font-weight 频次（`500`×100、`400`×75、`600`×13、`900`×2、`800`×1）与卡片标题实测 `font-weight:500` 推定，**需人工复核**。行高倍率 `--v_lh_xs: 1` / `--v_lh_sm: 1.25` / `--v_lh_md: 1.5` / `--v_lh_lg: 1.75` / `--v_lh_xl: 2` 为官方值。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **深色 hover / active —— 已找到官方色阶依据（2026-11 复核）**：`html.bili_dark` 块中 b-style 的 `--v_brand_blue_hover` 等语义别名**未被重定义**，因此深色下它们会回退到 `:root` 的静态 fallback（`#40C5F1` 等浅色值）——**这意味着官方 CSS 在深色模式下并未提供 hover/active 的语义别名**。但官方深色色阶本身是实测值：`html.bili_dark{--Lb4:#006996; --Lb5:#0087BD; --Lb6:#2C9CC8; --Pi4:#A73E65; --Pi5:#D44E7D; --Pi6:#DC6D94}`。**因此 `preview.dark.primary_hover = #2C9CC8`（深色 Lb6）与 `primary_active = #006996`（深色 Lb4）现在有官方色阶值支撑，属于「按官方色阶取值」而非「自行计算」；但「hover 取 Lb6、active 取 Lb4」这个映射规则仍是本文的推断，需人工复核。**来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **`--v_radius_lg`（10px）—— 已核实为「仅定义、未使用」**：本次对官方 CSS 全文检索，`--v_radius_lg` 只出现在 `:root` 的定义块中（`--v_radius: 6px; --v_radius_sm: 4px; --v_radius_md: 8px; --v_radius_lg: 10px; --v_radius_xl: 12px`），**全文没有任何选择器消费 `var(--v_radius_lg)`**。因此「10px 圆角用于哪个组件」在官方 CSS 中无答案，本文未指定用途是正确处理，**仍需人工复核**。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **组件高度与间距刻度 —— 已核实为官方值**：`--v_height_xs: 16px` / `--v_height_sm: 24px` / `--v_height_md: 32px` / `--v_height_lg: 40px` / `--v_height_xl: 48px`（五档高度）与 `--v_xsx: 4px` / `--v_xxs: 6px` / `--v_smx: 8px` / `--v_sm: 10px` / `--v_xsm: 12px` / `--v_mdx: 14px` / `--v_md: 15px` / `--v_xmd: 16px` / `--v_lgx: 18px` / `--v_lg: 20px` / `--v_xlg: 22px` / `--v_xlx: 24px` / `--v_xl: 25px` / `--v_xxl: 26px` / `--v_xs: 5px`（**15 档间距刻度**）均为官方 `:root` 声明。**注意：官方间距刻度不是本文写的 4/8/12/16/20/24 六档，而是包含 5 / 6 / 10 / 14 / 15 / 18 / 22 / 25 / 26px 的 15 档体系**——本文 `layout.spacing` 的「禁止出现 13px、18px 这类零散值」与官方实际刻度表冲突，**需人工复核是否改写为官方 15 档**。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **官方按钮组件实测值（本文此前未收录）**：`.primary-btn{display:flex;justify-content:center;align-items:center;height:31px;border-radius:8px;padding:7px 12px;font-size:12px;color:var(--text1);border:1px solid var(--line_regular);background-color:var(--bg1_float);margin-left:8px;transform-origin:center;transition:.2s;cursor:pointer}` 配 `.primary-btn:hover{background-color:var(--graph_bg_thick)}`（`#E3E5E7`）与 `.primary-btn:active{background-color:var(--line_regular);transform:scale(.95) translateZ(0)}`（`#E3E5E7` + 缩放 0.95）。**注意官方 secondary 按钮高度是 31px 而非 32px，字号 12px（≥2200px 时升到 14px）**。`.center-search__bar .nav-search-btn:hover{background-color:var(--graph_bg_thick)}`；`.header-upload-entry:hover{background-color:#fc8bab}`。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **preview.metrics 的 nav_h / tab_h / tab_fs / h1 仍为占位值**：`nav_h`（48px）、`tab_h`（50px）、`tab_fs`（10px）、`h1`（24px）为预览页占位值，官方首页 CSS 未公开导航栏与标签栏高度 token，**需人工复核**。官方可参考的实测高度是 `.primary-btn{height:31px}`、`.center-search__icon{height:40px}`、`.header-upload-entry{height:34px}`。
- **官网 https://www.bilibili.com/ 抓取返回验证码页面（标题为「验证码_哔哩哔哩」），未能从 HTML 中取得内联样式或 stylesheet 链接；本文色值改为从其引用的静态资源 s1.hdslb.com 首页 CSS 中提取。来源：https://www.bilibili.com/
- **GitHub bilibili 组织下未发现公开的设计 token 或组件库仓库（flv.js、ijkplayer、GPT-SoVITS 等均为播放器/算法项目），B 站开放平台 https://openhome.bilibili.com 亦未公开设计规范文档。来源：https://api.github.com/orgs/bilibili/repos?per_page=100&sort=updated 与 https://openhome.bilibili.com/doc/4/
- **响应式断点 —— 桌面 Web 段已核实为官方值**：官方 CSS 全文媒体查询实测为 `@media(min-width:1100px)and (max-width:1366.9px)`（48 处）、`@media(min-width:2200px)`（44 处）、`@media(min-width:1701px)and (max-width:2199.9px)`（41 处）、`@media(max-width:1099.9px)`（41 处）、`@media(min-width:1367px)and (max-width:1700.9px)`（38 处）、`@media(min-width:2060px)`（16 处）、`@media(min-width:1400px)and (max-width:1559.9px)`（15 处）、`@media(min-width:1560px)and (max-width:2059.9px)`（15 处）、`@media(min-width:1140px)and (max-width:1299.9px)`（12 处）、`@media(max-width:1139.9px)`（10 处）、`@media(min-width:1300px)and (max-width:1399.9px)`（9 处）、`@media(max-width:1279.9px)`（7 处）、`@media(max-width:1440px)`（1 处）、`@media(max-width:1759px)`（1 处）。**注意官方是「区间式」媒体查询（`min-width` + `max-width` 配对），不是本文写的单点 `min-width` 累加——本文 `responsive.breakpoints` 的 notes 里「@media(min-width:1100px) 48 处」等表述不准确，实际是 `1100px~1366.9px` 区间，需人工复核是否改写。移动端 App 的断点、栅格与触控尺寸官方未公开，需人工复核。**来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **字体 HarmonyOS_Regular / HarmonyOS_Medium 为站内自托管 woff2（分 Unicode 区间，HarmonyOS_Medium 共 50+ 个切片文件）**，外部项目无法直接引用；本文字体栈取官方全局 font-family 声明，HarmonyOS 未纳入，需人工复核目标项目是否需要引入。**已核实**：官方 `html,body` 的 font-family 是 `PingFang SC,HarmonyOS_Regular,Helvetica Neue,Microsoft YaHei,sans-serif!important`（**中文优先栈，HarmonyOS_Regular 在第二位**），仅在 `@media(max-resolution:1dppx),(-webkit-max-device-pixel-ratio:1)` 时回退到 `-apple-system,BlinkMacSystemFont,Helvetica Neue,Helvetica,Arial,PingFang SC,Hiragino Sans GB,Microsoft YaHei,sans-serif!important`。**本文 `typography.stack` 用的是 1dppx 回退栈，而官方默认栈是 HarmonyOS 优先——需人工复核是否改用官方默认栈。**来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **`#FB7299` 口径 —— 已更正**：官方首页 CSS 中 `#FB7299` 实测出现 **4 次**（此前记录为 0 次，有误）。它不是「旧版已废弃」的品牌粉，而是 `.bili-header` 下投稿按钮、搜索按钮、直播标签、VIP 入口的现役底色；同时也是官方小程序文档的默认值。**但它不进入 b-style token 体系**——b-style 的粉是 `#FF6699`（`--brand_pink` / `Pi5`）。两套粉并行存在，本文保留 `brand_pink_legacy` 条目并已注明其实测选择器。来源：https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- **2026-11 复核抓取失败/未执行记录**：`https://www.bilibili.com` 未重新抓取（此前返回验证码页，本次未重试）；`https://m.bilibili.com` 未抓取（本次未执行）；`https://api.bilibili.com` 的 web 端 CSS 资源未抓取（本次未执行）；`https://openhome.bilibili.com/doc/4/` 全部文档页未抓取（本次未执行）；B 站官方设计团队公开文章未检索（本次未执行）。本次官方值全部来自 HTTP 200 的 `index-c5e37698.css` 与小程序文档页。

### 来源

- https://s1.hdslb.com/bfs/static/shanks/laputa-home/assets/index-c5e37698.css
- https://www.bilibili.com/
- https://miniapp.bilibili.com/miniprogram-docs/reference/configuration/app
- https://miniapp.bilibili.com/miniprogram-docs/framework/ability/darkmode
- https://openhome.bilibili.com/doc/4/
- https://api.github.com/orgs/bilibili/repos?per_page=100&sort=updated
- https://www.sokosumi.com/tools/design-md/analysis/bilibili
