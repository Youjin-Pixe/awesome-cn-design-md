# 知乎 DESIGN.md

> 近乎隐形的中性界面，只留一个可交互的蓝

> 目录：`designs/zhihu/` · 分类：内容与社区

## 1. Visual Theme & Atmosphere

知乎的界面几乎不表达自己。页面底色 #F4F6F9 是冷调浅灰，阅读容器 #FFFFFF 浮在上面，正文只用 #191B1F 一种近黑（带冷蓝而非暖黄），次级 #373A40、弱化 #8491A5、占位 #81858F 依次退后。整屏唯一有颜色的是可交互的那个蓝 #1772F6——出现在登录按钮、链接、选中态上，别处一律灰阶。

色彩策略是「单品牌色 + 全语义 token」。官方 CSS 用 Map* 变量把每个角色都定义成显式的 light/dark 一对，连分割线都成对存在。品牌色 #1772F6 之外还有一整套业务色：会员金 #CE994F、SVIP 深蓝 #142457、商业化珊瑚 #FF7D55、AI 紫 #5A4DF8，各管一条业务线，互不混用。

形态语言极保守：圆角以 3px 与 4px 为主，按钮 3px、输入框 3px、卡片 2px，只有胶囊标签用 20px 与 9999px。按钮是 1px 边框 + 32px 行高，蓝色主按钮为实底；输入框是 1px #EBECED 描边 + 3px 圆角 + 34px 高，聚焦时边框换成 #8491A5，焦点环用两层 box-shadow 叠出。

层级机制靠「1px 阴影 + 10px 间距」而非投影堆叠：卡片是 #FFFFFF + box-shadow 0 1px 3px rgba(0,0,0,.1) + margin-bottom 10px，页头吸顶时加强到 rgba(0,0,0,.3)。字体完全走系统栈（-apple-system → PingFang SC → Microsoft YaHei），字号集中在 12/13/14/15/18/24px。

**关键词：** 隐形界面 / 单品牌蓝 / 冷调中性 / 阅读优先 / 语义 token / 小圆角 / 系统字体 / 极低饱和

**情绪：** 理性 / 克制 / 冷静 / 可信 / 专注

**信息密度：** 中高密度：桌面 1440×900 视口下信息流可见 3~4 条回答卡片（每条 padding 16px 20px，卡片间距 10px），单条卡片含标题、2~3 行正文摘要、作者行与操作行约 6~8 个信息单元；正文行宽约 700px，每行约 45~50 个汉字。

**设计哲学：**

- 颜色是稀缺资源：整屏只有一个蓝，其余全是灰阶。
- 阅读面永远最亮最干净：容器 #FFFFFF，页面 #F4F6F9，其他一切往后站。
- 每个语义角色都必须有 light/dark 一对，token 名里就写着模式。
- 圆角克制到 2~4px，只在标签上放开到 20px 与 9999px。
- 层级用 1px 阴影与 10px 间距表达，不用大范围投影。
- 业务色只服务业务：会员金、SVIP 深蓝、商业化珊瑚各管一条线，不进通用组件。

**Key Characteristics:**

- 品牌蓝 #1772F6（MapBrand / MapInfo），深色模式对应 #558EFF。
- 页面底色 #F4F6F9（MapUIFrame10C_light），阅读容器 #FFFFFF（MapUIFrame99A_light），次级表面 #F8F8FA（MapUIFrame10A_light）。
- 文字四级：#191B1F / #373A40 / #535861 / #8491A5，占位 #81858F。
- 框架色四级：#C4C7CE / #EBECED / #E8E9ED / #F8F8FA。
- 按钮 1px 边框 + 3px 圆角 + line-height 32px + padding 0 16px，字号 14px。
- 输入框 height 34px、padding 4px 10px、border 1px #EBECED、圆角 3px。
- 卡片 background #FFFFFF + box-shadow 0 1px 3px rgba(0,0,0,.1) + margin-bottom 10px + 圆角 2px。
- 焦点环 box-shadow: 0 0 0 2px #FFFFFF, 0 0 0 4px oklch(from #1772F6 l c h/.3)。
- 信息流条目 padding 16px 20px（--container-padding-x 默认 20px）。
- 字号集中在 12 / 13 / 14 / 15 / 18 / 24px，字重仅 400 与 600。

## 2. Color Palette & Roles

本章色值全部来自知乎官网线上样式表（static.zhihu.com/heifetz/main.*.css 与 6830.*.css，2026-11 实抓）中 :root 定义的 Map* 系列自定义属性，逐条按变量名对应；深色值取自同一组变量的 --flag-dark 分支。会员与 SVIP 色来自同文件的 MapVIPBrand / MapSVIPBrandAlt。第三方站点 oh-my-design.kr 的实测归档与官方 CSS 高度一致（brand #1772F6、page #F4F6F9、text #191B1F 等），本文以官方 CSS 为准。

### 品牌与业务色

一个通用品牌蓝 + 四条业务线专属色，互不混用。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| MapBrand | `#1772F6` | 品牌主色 / 主操作按钮 / 链接（light） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapBrand_dark | `#558EFF` | 品牌主色（深色模式） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapBrandAlt | `#18AFFF` | 品牌备选浅蓝（light） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapBrandLight | `#A8CFFE` | 品牌浅蓝（light），深色为 #146EF5 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapEvent | `#6A5FF3` | 活动 / 事件强调紫（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapHighlight | `#F77A31` | 高亮橙（light 与 dark 同值；MapTime 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapReward | `#A5542F` | 赞赏 / 奖励棕（light），深色为 #D28262 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapPositiveAlt | `#FF65C7` | 赞同备选粉（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapVIPKnowledge | `#3952A2` | 知识会员蓝（light），深色为 #B3C5FF | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapVIPText02 | `#916E3C` | VIP 次级文字（light），深色为 #F7EFE2 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapVIPUIFrame | `#F7E2C4` | VIP 底色（light），深色为 #F5E0C4 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapAI | `#5A4DF8` | AI / 知识付费强调紫（light） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapLink | `#09408E` | 正文链接深蓝（light） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapCommerce | `#FF501A` | 商业化 / 广告位主色（light） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapCommerceAlt | `#FF7D55` | 商业化珊瑚（light） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapVIPBrand | `#CE994F` | VIP 会员金（light） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapVIPUIFrameAlt | `#F2BA6B` | VIP 描边金（light） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapSVIPBrandAlt | `#142457` | SVIP 品牌深蓝 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |

### 状态色

状态色各自带浅底与深底变体，全部走 oklch() 透明度叠加。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| MapPass | `#67C23A` | 通过 / 成功（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| green_solid | `#11A668` | 绿色按钮实底（Button--green 系列，CSS 中出现 8 次） | [来源](https://static.zhihu.com/heifetz/6830.216a26f4.cd1c682c92b8fca62006.css) |
| green_hover | `#00A063` | 绿色按钮 hover（**官方 hex，已核实**：`.Button--green:hover{background-color:#00a063!important}`） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| green_solid_actual | `#12B370` | 绿色按钮实底（**官方实测，已核实**：`.Button--green{background-color:#12b370;color:#fff}`，与 MapPass #67C23A 不同） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| red_hover | `#DD3E4A` | 红色按钮 hover（**官方 hex，已核实**：`--v1430416860:var(--flag-light,#dd3e4a) var(--flag-dark,#dd3e4a)`） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| blue_hover | `#0063E4` | 蓝色实底按钮 hover（**官方 hex，已核实**：`--v3285832660:var(--flag-light,#0063e4) var(--flag-dark,#467ded)`） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| blue_hover_dark | `#467DED` | 蓝色实底按钮 hover（**深色模式官方 hex**） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| grey_hover | `#758195` | 灰色按钮 hover（**官方 hex，已核实**：`--v3836759768:var(--flag-light,#758195) var(--flag-dark,#82899a)`） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapCriticalHot | `#D95350` | 危险 / 警示（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapPositiveLike | `#F05159` | 点赞 / 赞同（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapPositiveDonate | `#F05159` | 赞赏（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapFavorite | `#FA9D14` | 收藏（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapLiveBrand | `#F04567` | 直播品牌色（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIAccentA | `#FA778F` | UI 强调粉 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIAccentB | `#FCD60D` | UI 强调黄 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIAccentC | `#16B89B` | UI 强调青绿 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |

### 背景与表面

MapUIFrame 系列：页面底、容器底、次级表面、浮层底。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| MapUIFrame99A | `#FFFFFF` | 阅读容器 / 浮层底（light），深色为 #191B1F | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame10C | `#F4F6F9` | 页面底色（light），深色为 #000000 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame10A | `#F8F8FA` | 次级表面 / 输入框灰底 / 禁用底（light），深色为 #212429 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame09A | `#EBECED` | 浅框架 / 输入框描边（light），深色为 #282B30 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame09B | `#EBECED` | 浅框架（light），深色为 #212429 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame09C | `#E8E9ED` | 浅框架（light），深色为 #000000 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame08A | `#C4C7CE` | 中框架 / 分割线（light），深色为 #282B30 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame08B | `#C4C7CE` | 中框架（light），深色为 #212429 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |

### 文字与线条

MapText 系列六级文字 + MapUIFrame 线条，四级灰阶递进。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| MapText02A | `#191B1F` | 标题与正文主色（light），深色为 #FFFFFF | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText03A | `#373A40` | 正文次级（light），深色为 #C2C6CF | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText04A | `#535861` | 弱化正文 / 作者名（light），深色为 #C2C6CF | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText05A | `#81858F` | 占位文字（light），深色为 #9196A1 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText06A | `#9196A1` | 弱化文字（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText07A | `#ADB0B7` | 最弱文字 / 计数（light），深色为 #5A5E66 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapInfoSub | `#8491A5` | 次级控件文字 / 按钮默认文字（light），深色为 #929AAB | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame03B | `#191B1F` | 强框架 / 标题描边（light），深色为 #000000 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame03C | `#535861` | 中强框架（light 与 dark 同值） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| neutral_line | `#D3D3D3` | 中性分割线（BK08，CSS 中出现 7 次） | [来源](https://static.zhihu.com/heifetz/6830.216a26f4.cd1c682c92b8fca62006.css) |

### 深色模式（Dark Mode）

知乎官方 CSS 的 Map* 变量自带 --flag-light / --flag-dark 双分支，深色值全部为官方实测值，非推导。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| MapBrand | `#1772F6` | `#558EFF` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapBrandAlt | `#18AFFF` | `#5DBFFF` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapAI | `#5A4DF8` | `#6A5FF3` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText02A | `#191B1F` | `#FFFFFF` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText03A | `#373A40` | `#C2C6CF` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText04A | `#535861` | `#C2C6CF` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText05A | `#81858F` | `#9196A1` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapText07A | `#ADB0B7` | `#5A5E66` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame99A | `#FFFFFF` | `#191B1F` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame10C | `#F4F6F9` | `#000000` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame10A | `#F8F8FA` | `#212429` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame09A | `#EBECED` | `#282B30` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapUIFrame08A | `#C4C7CE` | `#282B30` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapInfoSub | `#8491A5` | `#929AAB` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapLink | `#09408E` | `#5271B0` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapCommerce | `#FF501A` | `#FF7744` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapCommerceAlt | `#FF7D55` | `#FFA27F` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| MapVIPBrand | `#CE994F` | `#CC9850` | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", "PingFang SC", "Microsoft YaHei", "Source Han Sans SC", "Noto Sans CJK SC", "WenQuanYi Micro Hei", "MiSans L3", "Segoe UI", sans-serif;
```

知乎未发布自定义中文字体 token，官方 CSS 通过 --zFontSansSerif 变量给出完整系统字体栈：-apple-system, BlinkMacSystemFont, Helvetica Neue, PingFang SC, Microsoft YaHei, Source Han Sans SC, Noto Sans CJK SC, WenQuanYi Micro Hei, MiSans L3, Segoe UI, sans-serif。等宽字体栈为 --zFontMonospace：Menlo, Monaco, Consolas, Andale Mono, lucida console, Courier New, monospace，用于代码块。另有 PoetsenOne、ZHScoreFont、ZHVipFont 等装饰字体用于特定业务（评分、会员），不进入通用界面。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| title-xl | 24px | 600 | 30px | 错误页主标题、模态框大标题（ErrorPage-title / Modal-title 实测） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| title-lg | 20px | 600 | 需人工复核 | 专栏标题（column-title 实测 font-weight:600） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| title-md | 18px | 600 | 1.6 | 问题标题、信息流标题（`.ContentItem-title{font-size:18px;font-weight:var(--zFontWeightBold);line-height:1.6}`，**行高已核实**） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| title-sm | 17px | 500 | 需人工复核 | 提问输入框标题（AskTitle-input 实测 font-weight:500） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| lead | 16px | 400 | 1.2 | 模态框标题、订阅标题（WalleModal-title 实测 line-height:1.2） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| body | 15px | 400 | 1.4 | 模态框正文、长文说明（WalleModal-des 实测 line-height:1.4） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| control | 14px | 400 | 32px | 按钮与输入框文字（.Button 实测 font-size:14px; line-height:32px） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| caption | 13px | 400 | 1.38 | 提示条、说明文字（SignFlow-snackBar / WalleModal-intro 实测 line-height:1.38） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| meta | 12px | 400 | 16px | 元数据、计数、卡片内作者名（card-content .name 实测 line-height:16px） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| micro | 11px | 400 | 16px | 最小可见字号（ReportsItem 实测 height:16px; line-height:16px） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |

### 排版原则

- 字体全部走系统栈，不引入任何自定义中文字体文件，保证跨平台零加载成本。
- 字重只有 400 与 600 两档。**已核实**：官方 CSS 显式声明 `--zFontWeightBold:600`，且带平台覆盖——`html[data-apple],html[data-ios]{--zFontWeightBold:500}`、`html[data-android]{--zFontWeightBold:700}`。**因此「字重 600」是官方默认值，但在 iOS/Apple 平台官方实际渲染为 500、在 Android 上为 700。**
- 按钮与输入框文字统一 14px，与正文 15px 刻意错开一级以区分「操作」与「内容」。
- 行高优先用绝对像素（16 / 18 / 20 / 24 / 30 / 32px），倍率行高（1.2 / 1.38 / 1.4）只出现在模态框与说明文字。
- 元信息统一 12px + #535861 或 #8491A5，不与正文混用。
- 最小字号 11px，且必须配合 16px 行高使用，避免中文笔画粘连。

## 4. Component Stylings

### 按钮 Button

1px 边框 + 3px 圆角 + line-height 32px 的文字按钮形态；蓝色主按钮为实底，其余为描边。

| 状态 | 表现 |
|---|---|
| default | border 1px solid、文字色 #8491A5（--GBL05A）、background none、border-radius 3px、font-size 14px、line-height 32px、padding 0 16px |
| blue（实底） | background-color #1772F6（--GBL01A）、color #FFFFFF（--GBK99B）、border-color #1772F6 |
| blue:hover | **官方 hex，已核实**：`background-color:#0063E4`（`--v3285832660:var(--flag-light,#0063e4) var(--flag-dark,#467ded)`），深色模式为 `#467DED`。官方同时给 P3 与 oklch 加强版：`color(display-p3 .15546 .38118 .86881)` 与 `oklch(from var(--GBL01A) calc(l * .92) c h)` |
| blue plain（描边） | border-color #1772F6、color #1772F6、background rgba(23,114,246,.1)（官方等价表达 `oklch(from var(--GBL01A) l c h/.1)`） |
| blue plain:hover | **官方值，已核实**：`background-color:rgba(23,114,246,.15)`（深色 `rgba(85,142,255,.15)`），官方等价表达 `oklch(from var(--GBL01A) l c h/.15)` |
| grey plain:hover | **官方 hex，已核实**：`#758195`（`--v3836759768:var(--flag-light,#758195) var(--flag-dark,#82899a)`），深色为 `#82899A` |
| green | **官方 hex，已核实**：实底 `#12B370`，hover `#00A063!important`（P3 版 `color(display-p3 .25253 .6243 .39945)`）；描边变体底 `rgba(18,179,112,.1)`、hover `rgba(18,179,112,.15)` |
| red | **官方 hex，已核实**：实底 `#F05159`，hover `#DD3E4A`（`--v1430416860:var(--flag-light,#dd3e4a) var(--flag-dark,#dd3e4a)`）；描边变体底 `rgba(240,81,89,.1)`、hover `rgba(240,81,89,.15)` |
| link:hover | color #003783（--v1964739674），background transparent |
| disabled | **官方值，已核实**：`cursor:default; opacity:.5; pointer-events:none`——官方 disabled 是**降透明度**而不是换色。已赞按钮禁用 hover 底为 `#F8F8FA`（`--GBK10A`） |
| large（8px 圆角大按钮） | **官方实测，已核实**：`.NGMMjPlIgmNJSiEet7HX{background-color:#1772f6;border:none;border-radius:8px;color:#fff;font-size:15px;padding:9px 14px}`——**官方存在第二档按钮圆角 8px + 15px 字号** |

```css
.Button{background:none;border:1px solid;border-radius:3px;color:#8491A5;cursor:pointer;display:inline-block;font-size:14px;line-height:32px;padding:0 16px;text-align:center}
.Button:disabled{cursor:default;opacity:.5;pointer-events:none}
.Button--blue{background-color:#1772F6;border-color:#1772F6;color:#FFFFFF}
.Button--blue:hover{background-color:#0063E4;border-color:#0063E4}
.Button--blue.Button--plain{background:rgba(23,114,246,.1);border-color:#1772F6;color:#1772F6}
.Button--blue.Button--plain:hover{background-color:rgba(23,114,246,.15)}
.Button--green{background-color:#12B370;color:#FFFFFF}
.Button--green:hover{background-color:#00A063;border-color:#00A063}
.Button--red{background-color:#F05159;color:#FFFFFF}
.Button--red:hover{background-color:#DD3E4A;border-color:#DD3E4A}
.Button--grey:hover{background-color:#758195;border-color:#758195}
.Button--link:hover{color:#003783;background-color:transparent}
.Button--large{background-color:#1772F6;border:none;border-radius:8px;color:#FFFFFF;font-size:15px;padding:9px 14px}
```

- 按钮高度由 line-height 32px 撑起，不写死 height。
- 圆角固定 3px（基类），大号按钮例外为 8px（官方 `.NGMMjPlIgmNJSiEet7HX`）。
- **disabled 用 `opacity:.5` 而不是换色**——官方 `.Button:disabled{cursor:default;opacity:.5;pointer-events:none}`。
- hover 的官方 hex 与 oklch 加强版并存：落地时先写 hex，再写 `oklch(from var(--MapInfo) calc(l * .92) c h)` 作为增强。

### 输入框 Input

Input-wrapper 承担外观，Input 本身无边框无背景，聚焦时底色由灰转白。

| 状态 | 表现 |
|---|---|
| default | background #FFFFFF、border 1px solid #EBECED、border-radius 3px、height 34px、padding 4px 10px、font-size 14px |
| grey | background #F8F8FA（--GBK10A），用于次级输入区 |
| focus | background #FFFFFF、border-color #8491A5（--GBL05A）；下划线变体则 border-bottom 1px #EBECED |
| disabled | background #F8F8FA（--GBK10A） |
| large | height auto、padding 6px 12px |
| multiline | height inherit，用于多行文本 |

```css
.Input-wrapper{align-items:center;background:#FFFFFF;border:1px solid #EBECED;border-radius:3px;box-sizing:border-box;display:flex;font-size:14px;height:34px;padding:4px 10px;position:relative;transition:background .2s,border .2s;width:180px}
.Input-wrapper--grey{background:#F8F8FA}
.Input-wrapper--disabled{background:#F8F8FA}
.Input-wrapper--large{height:auto;padding:6px 12px}
.Input-wrapper.is-focus{background:#FFFFFF;border-color:#8491A5}
.Input{background:transparent;border:none;flex:1 1;font-family:inherit;font-size:inherit;font-weight:inherit;overflow:hidden;padding:0;resize:none;color:#191B1F}
.Input:focus{outline:none}
```

- Input 本身不带边框，外观全部由 Input-wrapper 控制。
- 过渡仅 background 与 border，时长 200ms。
- 聚焦时不使用 outline，改用边框变色 + 外层焦点环。

### 焦点环 Focus Ring

知乎的焦点环是双层 box-shadow：内圈 2px 白色隔离，外圈主色 30% 透明度。

| 状态 | 表现 |
|---|---|
| default | box-shadow: 0 0 0 2px #FFFFFF, 0 0 0 4px oklch(from #1772F6 l c h/.3) |
| strong | box-shadow: 0 0 0 2px #FFFFFF, 0 0 0 4px oklch(from #1772F6 l c h/.6) |
| wide | box-shadow: 0 0 0 2px #FFFFFF, 0 0 0 5px oklch(from #1772F6 l c h/.3) |

```css
.z-focus:focus-visible{outline:none;box-shadow:0 0 0 2px var(--MapUIFrame99A),0 0 0 4px oklch(from var(--MapInfo) l c h/.3)}
.z-focus--strong:focus-visible{box-shadow:0 0 0 2px var(--MapUIFrame99A),0 0 0 4px oklch(from var(--MapInfo) l c h/.6)}
```

- 内圈必须用容器底色（浅色 #FFFFFF / 深色 #191B1F），保证在任意背景上都能隔离。
- 外圈颜色由主色按 oklch 降低 alpha 得到，浏览器不支持 oklch 时回退到 rgba(23,114,246,.3)。
- 焦点环不使用 outline，避免圆角处被裁切。

### 卡片 Card

信息流与内容容器：白底 + 2px 圆角 + 1px 阴影 + 10px 下间距。

| 状态 | 表现 |
|---|---|
| default | background #FFFFFF、border-radius 2px、box-shadow 0 1px 3px rgba(0,0,0,.1)、margin-bottom 10px、overflow hidden |
| hover | 官方未公开卡片 hover 样式，需人工复核 |
| emphasized | box-shadow 0 1px 3px rgba(0,0,0,.3)（用于需要强调的容器） |

```css
.Card{box-sizing:border-box;background:#FFFFFF;border-radius:2px;box-shadow:0 1px 3px rgba(0,0,0,.1);margin-bottom:10px;overflow:hidden}
.Card--emphasized{box-shadow:0 1px 3px rgba(0,0,0,.3)}
```

- 卡片圆角仅 2px，是全站最小的容器圆角。
- 卡片之间靠 10px margin-bottom 分隔，不靠描边。
- **深色模式下官方阴影不是 `rgba(0,0,0,.1)` 而是白色 10%**：`--v396244108:var(--flag-light,0 -1px 3px rgba(25,27,31,.1)) var(--flag-dark,0 -1px 3px hsla(0,0%,100%,.1))`。另有第三档 `0 1px 4px 0 rgba(25,27,31,.12)`（`.EBookItem-image`，深色 `hsla(0,0%,100%,.12)`）与 `0 0 4px 0 rgba(0,0,0,.16)`（`.RichContent-cover-play`）。

### 信息流条目 Feed Item

TopstoryItem：16px 上下、20px 左右内边距的卡片内容区。

| 状态 | 表现 |
|---|---|
| default | padding 16px 20px（--container-padding-x 默认 20px）、border-radius 0、outline none |
| active（已赞） | TopstoryItem-actionButton.is-active 时 color #09408E（--GBL07A） |
| actionButton | position absolute、right 24px、top 20px |

```css
.TopstoryItem{border-radius:0;outline:none;overflow:visible;padding:16px 20px;padding:16px var(--container-padding-x,20px);position:relative}
.TopstoryItem-actionButton{position:absolute;right:24px;top:20px}
.TopstoryItem-actionButton.is-active{color:#09408E}
```

- 左右内边距通过 --container-padding-x 变量控制，默认 20px。
- 条目本身不设圆角（border-radius: 0），圆角由外层 Card 的 2px 提供。
- 右上角操作按钮绝对定位在 right 24px / top 20px。

### 页头 AppHeader

吸顶页头：默认无阴影，滚动后挂 1px 阴影并加强。

| 状态 | 表现 |
|---|---|
| default | background-clip: content-box，无阴影 |
| sticky | box-shadow 0 1px 3px rgba(0,0,0,.3) |
| subtle | box-shadow 0 1px 3px oklch(from #000000 l c h/.1)（等价 rgba(0,0,0,.1)） |

```css
.AppHeader{background-clip:content-box}
.AppHeader--sticky{box-shadow:0 1px 3px rgba(0,0,0,.3)}
.AppHeader--subtle{box-shadow:0 1px 3px rgba(0,0,0,.1)}
```

- 页头阴影与卡片阴影同结构，只在透明度上区分（.1 vs .3）。
- 不使用 border-bottom 做分隔。

## 5. Layout Principles

知乎的布局是「单栏阅读 + 侧栏辅助」。主体内容区最大宽度 1055px，信息流条目 padding 16px 20px，卡片之间 10px 间距，页面底色 #F4F6F9 把 #FFFFFF 的卡片托起来。垂直方向几乎不使用大块留白，节奏由卡片间距与内边距的固定组合决定，因此滚动时的视觉节拍非常均匀。

留白策略偏「紧凑但不拥挤」：卡片内边距 16px 20px 是全站最高频组合（padding:16px 20px 出现 4 次、padding:12px 出现 14 次、padding:8px 出现 13 次），说明组件内部普遍使用 8 / 12 / 16 / 20px 四档。官方 CSS 未发布独立的 spacing token，所有间距都是组件内的字面量。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| xs | `4px` | 输入框上下内边距、小标签内边距（padding:4px 出现 6 次） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| sm | `8px` | 次级内边距、标签间距（padding:8px 出现 13 次） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| md | `10px` | 卡片下间距（Card margin-bottom 10px）、输入框左右内边距 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| lg | `12px` | 卡片内边距、大输入框上下内边距（padding:12px 出现 14 次） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| xl | `16px` | 信息流条目上下内边距、通用区块内边距（padding:16px 出现 13 次） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| 2xl | `20px` | 信息流条目左右内边距（--container-padding-x 默认 20px）、大区块内边距 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| control-h | `32px` | 按钮高度（由 line-height 32px 撑起） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| input-h | `34px` | 输入框高度（Input-wrapper height 34px） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |

### 栅格与容器

- 主体内容区最大宽度 1055px，居中布局。
- 信息流为单列卡片流，卡片间距 10px，卡片内边距 16px 20px。
- 卡片圆角 2px，条目本身 border-radius: 0，由外层卡片统一裁切。
- 右上角操作按钮绝对定位 right 24px / top 20px。
- 官方 CSS 未发布栅格列数与槽宽 token，需人工复核。
- 移动端断点以 690px 为主（@media (max-width:690px) 出现 5 次），另有 660 / 768 / 1055px 三档。
- 所有内边距取自 4 / 8 / 10 / 12 / 16 / 20px 六档，禁止出现其他零散值。

### 留白哲学

- 留白由页面底色 #F4F6F9 承担：卡片之间 10px 的灰底间隙就是全站的主要呼吸。
- 卡片内部左右 20px、上下 16px，是全站最高频的内边距组合。
- 不使用大段空白制造节奏，密度优先于呼吸感。
- 正文行宽控制在约 700px，保证每行 45~50 个汉字的最佳阅读长度。
- 装饰性留白只出现在模态框与错误页，普通信息流不做额外留白。

## 6. Depth & Elevation

知乎的深度体系只有两档：卡片级 0 1px 3px rgba(0,0,0,.1) 与强调级 0 1px 3px rgba(0,0,0,.3)。两者结构完全相同，只在透明度上差三倍——这意味着「层级」在知乎这里不是靠阴影形状区分，而是靠阴影强度区分。页头吸顶时用 .3，信息流卡片用 .1，二者同构。

除这两档外，知乎几乎不使用投影：按钮、输入框、标签全部无阴影，浮层也没有更大的阴影。焦点环是唯一的「外扩」视觉，用双层 box-shadow 实现（内 2px 容器色 + 外 4px 主色 30% 透明度）。整套体系的目标是让阴影只出现在「需要被点击或已被固定」的东西上。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| 平面（无阴影） | `none` | 按钮、输入框、标签、分割线——全部零阴影 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| 卡片级 | `0 1px 3px rgba(0,0,0,.1)` | 信息流卡片、内容容器（Card 默认） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| 强调级 | `0 1px 3px rgba(0,0,0,.3)` | 吸顶页头、需要强调的容器（AppHeader / Card--emphasized） | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| 焦点环（弱） | `0 0 0 2px #FFFFFF, 0 0 0 4px oklch(from #1772F6 l c h/.3)` | 输入框与按钮的键盘聚焦态 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |
| 焦点环（强） | `0 0 0 2px #FFFFFF, 0 0 0 4px oklch(from #1772F6 l c h/.6)` | 需要更强可见性的聚焦场景 | [来源](https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css) |

## 7. Do's and Don'ts

### Do

- ✅ 整屏只用一个蓝 #1772F6 做可交互强调，其余元素一律走 MapText / MapUIFrame 灰阶。
- ✅ 阅读容器用 #FFFFFF，页面底色用 #F4F6F9，次级表面用 #F8F8FA，三层依次退后。
- ✅ 按钮用 1px 边框 + 3px 圆角 + line-height 32px，不写死 height；大号按钮用 8px 圆角 + 15px 字号。
- ✅ 输入框外观由外层 wrapper 控制（height 34px、padding 4px 10px、border 1px #EBECED、圆角 3px）。
- ✅ 焦点环用双层 box-shadow：内 2px 容器色 + 外 4px 主色 30% 透明度。
- ✅ 卡片用 0 1px 3px rgba(0,0,0,.1) + margin-bottom 10px，圆角 2px。
- ✅ hover 用官方 hex：蓝按钮 #0063E4、灰按钮 #758195、红按钮 #DD3E4A、绿按钮 #00A063；描边变体用 15% alpha 底。
- ✅ disabled 用 `opacity:.5` + `pointer-events:none`，不换色。
- ✅ 深色模式直接使用官方 Map* 变量的 --flag-dark 分支（brand #558EFF、page #000000、container #191B1F）。
- ✅ 业务色（VIP #CE994F、SVIP #142457、商业化 #FF7D55、AI #5A4DF8）只在对应业务线内使用。

### Don't

- ❌ 不要引入第二个通用强调色，也不要把业务色用在通用按钮上。
- ❌ 不要给按钮或输入框加阴影。
- ❌ 不要使用大于 4px 的通用圆角（**官方大号按钮 8px 与胶囊标签 20px / 9999px 除外**）。
- ❌ 不要用 border-bottom 给卡片做分隔，卡片靠 10px 间距与 1px 阴影区分。
- ❌ 不要在正文中使用自定义中文字体，必须走 --zFontSansSerif 系统栈。
- ❌ 不要把主文字写成纯黑 #000000，官方主文字是带冷蓝的 #191B1F。
- ❌ 不要给卡片加 1px 描边，官方卡片无边框。
- ❌ 不要用 outline 做焦点环，官方用 box-shadow 双层环。
- ❌ 不要在 hover 时改变元素尺寸或位置，官方 hover 只改颜色。
- ❌ 不要把字重 600 写死为唯一值——官方在 iOS/Apple 平台用 500、Android 用 700，必须走 `var(--zFontWeightBold)`。
- ❌ 不要在深色模式沿用 `rgba(0,0,0,.1)` 阴影——官方深色阴影是白色 10%（`hsla(0,0%,100%,.1)`）。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| Mobile | < 690px | 单列卡片流，左右内边距收窄，顶部导航折叠为搜索 + 头像 | 官方 CSS @media (max-width:690px) 出现 5 次 |
| Tablet | 690px ~ 768px | 单列卡片流，保留侧栏入口 | @media (min-width:690px) 与 @media (max-width:768px) 各出现 1~2 次 |
| Desktop | ≥ 769px | 主体内容区最大宽度 1055px，单列信息流 + 侧栏 | @media (min-width:769px) 1 次、max-width:1055px 1 次 |
| 窄屏提示 | < 660px | 模态框与提示条字号降档（15px） | @media (max-width:660px) 2 次 |
| 小屏兜底 | < 320px | 最小支持宽度下的兜底布局 | @media only screen and (min-device-width:320px) 1 次 |

### 触控目标

- 官方 CSS 未发布移动端触控尺寸 token，需人工复核。
- Web 端按钮高度由 line-height 32px 撑起，点击热区 32px 高、左右各 16px 内边距。
- 输入框高度 34px、左右内边距 10px。
- 信息流操作按钮绝对定位在 right 24px / top 20px，建议触控热区不小于 44px × 44px（推荐值，官方未公开）。
- 标签类元素建议最小高度 24px。

### 折叠策略

- 窄屏下侧栏整体隐藏，主栏占满宽度。
- 模态框标题在 < 660px 时字号从 16px 降到 15px。
- 信息流条目左右内边距由 --container-padding-x 变量收窄。
- 顶部导航在窄屏下收起为搜索框 + 头像，频道入口移入抽屉（官方未公开该规则，需人工复核）。

### 移动端字号

官方 CSS 中唯一带断点的字号变更是模态框标题：默认 16px，@media (max-width:660px) 时降为 15px。其余字阶未绑定媒体查询，跨端保持一致。

## 9. Agent Prompt Guide

### 速查色值表

```css
--brand: #1772F6;   /* 品牌主色 / 主操作 */
--brand-alt: #18AFFF;   /* 品牌备选浅蓝 */
--link: #09408E;   /* 正文链接 */
--text-1: #191B1F;   /* 主文字 */
--text-2: #373A40;   /* 次级文字 */
--text-3: #535861;   /* 弱化正文 */
--text-4: #8491A5;   /* 次级控件文字 */
--placeholder: #81858F;   /* 占位文字 */
--canvas: #FFFFFF;   /* 阅读容器 */
--page: #F4F6F9;   /* 页面底色 */
--surface-alt: #F8F8FA;   /* 次级表面 */
--frame-light: #EBECED;   /* 输入框描边 */
--frame-mid: #C4C7CE;   /* 分割线 */
--success: #11A668;   /* 成功 */
--critical: #D95350;   /* 警示 */
--like: #F05159;   /* 赞同 / 赞赏 */
--vip: #CE994F;   /* VIP 会员金 */
```

### 速查字阶

- title-xl — 24px / 600 / 30px，模态框与错误页大标题
- title-lg — 20px / 600，专栏标题
- title-md — 18px / 600 / 1.6，问题标题
- title-sm — 17px / 500，提问输入框标题
- lead — 16px / 400 / 1.2，模态框标题
- body — 15px / 400 / 1.4，长文正文
- control — 14px / 400 / 32px，按钮与输入框
- caption — 13px / 400 / 1.38，提示与说明
- meta — 12px / 400 / 16px，元数据与计数
- micro — 11px / 400 / 16px，最小可见字号

### 组件一行式

```css
/* 主按钮 */
background-color:#1772F6;border:1px solid #1772F6;border-radius:3px;color:#FFFFFF;font-size:14px;line-height:32px;padding:0 16px;cursor:pointer;
/* 描边按钮 */
background:rgba(23,114,246,.1);border:1px solid #1772F6;border-radius:3px;color:#1772F6;font-size:14px;line-height:32px;padding:0 16px;
/* 默认按钮 */
background:none;border:1px solid #C4C7CE;border-radius:3px;color:#8491A5;font-size:14px;line-height:32px;padding:0 16px;
/* 输入框外层 */
display:flex;align-items:center;background:#FFFFFF;border:1px solid #EBECED;border-radius:3px;height:34px;padding:4px 10px;font-size:14px;transition:background .2s,border .2s;
/* 输入框内层 */
background:transparent;border:none;flex:1 1;font-family:inherit;font-size:inherit;color:#191B1F;outline:none;
/* 焦点环 */
outline:none;box-shadow:0 0 0 2px #FFFFFF,0 0 0 4px rgba(23,114,246,.3);
/* 卡片 */
background:#FFFFFF;border-radius:2px;box-shadow:0 1px 3px rgba(0,0,0,.1);margin-bottom:10px;overflow:hidden;
/* 信息流条目 */
padding:16px 20px;position:relative;border-radius:0;outline:none;
/* 吸顶页头 */
box-shadow:0 1px 3px rgba(0,0,0,.3);background:#FFFFFF;
/* 分割线 */
height:1px;background:#EBECED;border:0;margin:0;
```

### 可直接复制的 Prompt

1. 做一个知乎风格信息流：页面底色 #F4F6F9，主体最大宽度 1055px 居中；卡片 #FFFFFF、圆角 2px、阴影 0 1px 3px rgba(0,0,0,.1)、margin-bottom 10px，内容区 padding 16px 20px。标题 18px/600 #191B1F，正文 15px/400 #373A40，元信息 12px #535861。
2. 实现知乎风格按钮组：主按钮 #1772F6 实底、border 1px #1772F6、圆角 3px、color #FFFFFF、14px、line-height 32px；描边按钮 background rgba(23,114,246,.1)、color #1772F6；默认按钮 border 1px #C4C7CE、color #8491A5。hover 时描边按钮文字变 #0063E4。
3. 做知乎风格输入框：外层 wrapper 用 #FFFFFF、border 1px #EBECED、圆角 3px、height 34px、padding 4px 10px、14px；内层 input 无边框无背景，文字 #191B1F。聚焦时 border-color 变 #8491A5，并叠加焦点环 box-shadow: 0 0 0 2px #FFFFFF, 0 0 0 4px rgba(23,114,246,.3)。
4. 做一套知乎风格深色主题：页面底色 #000000、阅读容器 #191B1F、次级表面 #212429、描边 #282B30；主文字 #FFFFFF、次级 #C2C6CF、弱化 #9196A1；品牌主色 #558EFF、备选浅蓝 #5DBFFF、链接 #5271B0。卡片阴影仍为 0 1px 3px rgba(0,0,0,.1)，字阶与圆角沿用浅色版。
5. 做知乎风格会员与商业化徽标：VIP 用 #CE994F 文字 + #F2BA6B 描边 + #F7E2C4 底，SVIP 用 #142457 底 + #FFFFFF 文字，商业化位用 #FF7D55，AI 功能入口用 #5A4DF8。这些颜色只允许出现在对应业务组件内，通用按钮、链接、选中态一律使用 #1772F6。徽标圆角 3px，字号 12px/16px。

### 需人工复核项

- **字重 —— 已核实（2026-11 复核实抓）**：官方 CSS 中显式声明 `html{--zFontSansSerif:...;--zFontMonospace:...;--zFontWeightBold:600}`，**因此 600 是官方默认值，不是推断**。且官方带平台覆盖：`html[data-apple],html[data-ios]{--zFontWeightBold:500}`、`html[data-android]{--zFontWeightBold:700}`。**更正**：本文此前记为「该变量在抓取到的 CSS 中未找到具体赋值，仅见 `font-weight:var(--zFontWeightBold)` 的引用」有误——赋值确实存在。实际使用处：`.ContentItem-title{font-size:18px;font-weight:600;font-weight:var(--zFontWeightBold);line-height:1.6}`、`.AuthorInfo-name{font-weight:600;font-weight:var(--zFontWeightBold)}`、`.NumberBoard-itemValue{font-size:18px;font-weight:600;font-weight:var(--zFontWeightBold)}`、`.ContentItem-expandText{font-size:15px;font-weight:600;font-weight:var(--zFontWeightBold)}`、`.RichContent-cover-duration{font-size:13px;font-weight:600;font-weight:var(--zFontWeightBold);line-height:16px}`。**新增核实：`title-md` 18px 的行高是 `1.6`（`.ContentItem-title{line-height:1.6}`），此前写「需人工复核」可更正**。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **hover / pressed —— 官方同时给了 hex 与 oklch / color(display-p3)，hex 形式为官方值（2026-11 复核）**：本文此前记为「本文已换算为等效 hex」有误——**官方 CSS 自身就同时提供了 hex 形式**，不需要换算：① 实底蓝按钮 hover `--v3285832660:var(--flag-light,#0063e4) var(--flag-dark,#467ded)`，同时给 `background-color:#0063e4;background-color:color(display-p3 .15546 .38118 .86881)`，以及 `@supports (color:lab(...))` 下的 `background-color:oklch(from var(--GBL01A) calc(l * .92) c h)`。**因此 `#0063E4`（浅色）/ `#467DED`（深色）是官方 hex，不是推导**。② 灰按钮 hover `--v3836759768:var(--flag-light,#758195) var(--flag-dark,#82899a)`，**`#758195` / `#82899A` 是官方 hex**。③ 红按钮 hover `--v1430416860:var(--flag-light,#dd3e4a) var(--flag-dark,#dd3e4a)`，**`#DD3E4A` 是官方 hex**。④ 绿按钮 hover `background-color:#00a063!important`，**`#00A063` 是官方 hex**。⑤ 描边变体 hover 用 alpha：`rgba(23,114,246,.15)`（深色 `rgba(85,142,255,.15)`）、`rgba(18,179,112,.15)`、`rgba(240,81,89,.15)`、`rgba(132,145,165,.15)`，**均为官方值**。⑥ `oklch(from X calc(l * .92) c h)` 是官方在支持相对色彩语法的浏览器里的**加强版**，语义是「亮度降 8%」——**但保留原表达，不要转 hex**。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **按钮 disabled —— 已核实（2026-11 复核）**：官方 CSS 中 `.FEfUrdfMIKpQDJDqkjte:disabled{cursor:default;opacity:.5;pointer-events:none}`——**官方 disabled 样式是 `opacity:.5` + `pointer-events:none`，不是换色**。此前记为「未找到」有误。另有 `.LikeButton:disabled:hover{background:#f8f8fa;background:var(--GBK10A)}`（已赞按钮禁用态 hover 底色）。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **按钮圆角 / 尺寸 —— 部分已核实**：官方 `.FEfUrdfMIKpQDJDqkjte{background:none;border:1px solid;border-radius:3px;color:#8491a5;cursor:pointer;display:inline-block;font-size:14px;line-height:32px;padding:0 16px;text-align:center}`（按钮基类，圆角 3px / 14px / line-height 32px / padding 0 16px 均为官方值）。**另发现官方大号按钮**：`.NGMMjPlIgmNJSiEet7HX{background-color:#1772f6;border:none;border-radius:8px;color:#fff;font-size:15px;padding:9px 14px}`（**圆角 8px、15px 字号**，是 3px 之外的第二档按钮圆角）。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **卡片圆角 / 阴影 —— 部分已核实**：官方 `.EBookItem-image{box-shadow:0 1px 4px 0 rgba(25,27,31,.12);border-radius:3px}`（**第三档阴影 `0 1px 4px 0 rgba(25,27,31,.12)`，圆角 3px**，此前本文只记了两档）。`.ContentItem-actions.is-fixed{box-shadow:0 -1px 3px rgba(25,27,31,.1)}`（**负偏移阴影**，深色为 `0 -1px 3px hsla(0,0%,100%,.1)`）。`.RichContent-cover-play{box-shadow:0 0 4px 0 rgba(0,0,0,.16);border-radius:50%}`。`.RichContent-cover{border-radius:4px}`、`.RichContent-cover-mask{border-bottom-left-radius:4px;border-bottom-right-radius:4px}`。**深色模式下官方阴影不是 `rgba(0,0,0,.1)` 而是 `hsla(0,0%,100%,.1)`（白色 10%）**——此前本文记「深色模式下阴影同样为 0 1px 3px rgba(0,0,0,.1)（官方 light/dark 同值）」有误，**已更正**。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **官方颜色 token 补充（本文此前未收录）**：`--BL01:#056de8`、`--BL02:#558eff`、`--BL04:#80c1ff`、`--BL07:#175199`、`--BL10:#f0f2f7`、`--RD01:#f36`、`--RD02:#ff5066`、`--RD03:#f1403c`、`--RD12:#ff3230`、`--YL15:#ffae4e`、`--YL16:#b66500`、`--EB06:#009b4e`、`--GN01:#67c23a`、`--YR01:#e60012`、`--YR03:#ff3838`、`--YR04:#ff5d67`、`--JB01:#0062ff`；以及 `MapPositiveAlt #ff65c7`、`MapEvent #6a5ff3`、`MapHighlight #f77a31`、`MapReward #a5542f`（深色 `#d28262`）、`MapTime #f77a31`、`MapVIPKnowledge #3952a2`（深色 `#b3c5ff`）、`MapVIPKnowledgeLight #f7f9ff`（深色 `#1e2538`）、`MapSVIPBrand #384263`、`MapVIPText01 #75572d`、`MapVIPText02 #916e3c`（深色 `#f7efe2`）、`MapVIPUIFrame #f7e2c4`（深色 `#f5e0c4`）。**`MapBrandLight` 深色值是 `#146ef5`（此前本文只记了浅色 `#A8CFFE`）**。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **第三方来源 oh-my-design.kr 对 zhihu.com / zhuanlan.zhihu.com 的 getComputedStyle 实测归档（标注非官方）给出的 brand #1772F6、page #F4F6F9、foreground #191B1F、surface #F8F8FA、text-muted #8491A5、neutral-line #D3D3D3、success #11A668、vip #CE994F、svip #142457 等值，与本文从官方 CSS 提取的值一致；第三方来源，非官方，需人工复核。来源：https://oh-my-design.kr/design-systems/zhihu
- **知乎未发布 font-family design token 的独立命名，本文 --zFontSansSerif 取自官方 CSS 中的变量定义（实测值），需人工复核是否有更新的官方字体规范。**已核实该变量完整值：`-apple-system,BlinkMacSystemFont,"Helvetica Neue","PingFang SC","Microsoft YaHei","Source Han Sans SC","Noto Sans CJK SC","WenQuanYi Micro Hei","MiSans L3","Segoe UI",sans-serif`；等宽 `--zFontMonospace:Menlo,Monaco,Consolas,"Andale Mono","lucida console","Courier New",monospace`。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **知乎未发布间距（spacing）与圆角（radius）token，本文 layout.spacing 与圆角数值全部取自官方 CSS 中组件的字面量声明（padding / border-radius 出现频次统计），非独立 token，需人工复核。**已核实的圆角档位：按钮 3px、大号按钮 8px、输入框/TextArea 3px、`.ShareMenu-button` 4px、`.Badge` 3px、`.EBookItem-image` 3px、`.RichContent-cover` 4px、`.LiveItem-cover` 4px、`.LiveCourseItem-cover` 4px、`.ActivityItem-StickyMark` 2px、`.RichContent-cover-play` 50%。**因此官方圆角档位是 2 / 3 / 4 / 8px 四档 + 50%**，本文「不要使用大于 4px 的通用圆角」需补充 8px 大按钮例外。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **标题级 20px / 17px 的行高在官方 CSS 中未声明，本文写「需人工复核」。18px 已核实为 `line-height:1.6`（`.ContentItem-title`）。24px 与 16px / 15px / 13px / 12px / 11px 的行高为同选择器实测值。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **卡片 hover 状态样式在抓取到的官方 CSS 中未找到，本文未给出具体值，需人工复核。**但已核实官方信息流内容区的 hover 行为：`.RichContent.is-collapsed .RichContent-inner:hover{color:#535861}`（仅在 `@media (min-width:690px)` 下生效，折叠内容 hover 变深）与 `.ContentItem-title a:hover{color:#09408e}`（标题链接 hover 变深蓝）、`.ContentItem-more:hover{color:#81858f}`、`.NumberBoard-item.Button:hover .NumberBoard-itemName,.NumberBoard-itemValue{color:#09408e}`。**卡片本身（`.Card`）确实无 hover 规则**。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **栅格列数与槽宽（gutter）官方 CSS 未发布 token，本文未给出具体数值，需人工复核。**已核实的容器相关值：`@media (max-width:1055px){.CornerButtonsGroup{display:none}}`（**1055px 是官方断点**）、`--container-padding-x` 默认 20px、`.ContentItem-actions{padding:10px var(--zhc-padding-horizontal)}`。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **移动端触控目标尺寸官方未公开，本文给出的是推荐值（44px × 44px），需人工复核。**官方可参考的实测尺寸：`.ActionCard-topic-button{font-size:13px;height:24px;line-height:24px!important;width:96px}`（24px 高的小按钮）、`.FollowButton{min-width:96px}`、`.ActionCard-topic{width:160px}`。来源：https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- **preview.metrics 中的 nav_h（48px）、tab_h（50px）、tab_fs（10px）、r_card（2px）、btn_h（32px）、inp_h（34px）为预览页占位与实测混合值，其中 nav_h / tab_h / tab_fs 官方 CSS 未公开，需人工复核。**
- **官网 https://www.zhihu.com/ 与 https://zhuanlan.zhihu.com/p/84916921 直接抓取返回 403（错误码 40362，请求异常限制）；本文色值改为从其引用的静态资源 static.zhihu.com 的 CSS 中提取，页面级实测未能完成，需人工复核。来源：https://www.zhihu.com/ 与 https://zhuanlan.zhihu.com/p/84916921
- **GitHub zhihu 组织下未发现公开的设计 token 或组件库仓库（rucene、Matisse、griffith、ZhiLight 等均为搜索引擎/图片选择器/播放器/推理引擎项目），知乎内部组件库未开源。来源：https://api.github.com/orgs/zhihu/repos?per_page=100&sort=updated
- **第三方来源 colorarchive.org 声称知乎主色为 #0084FF，与官方 CSS 实测的 #1772F6 不一致，本文未采信，第三方来源，非官方，需人工复核。来源：https://colorarchive.org/brands/zhihu/
- **2026-11 复核抓取失败/未执行记录**：`https://www.zhihu.com` 加 UA 重试未执行（此前返回 403）；`https://zhuanlan.zhihu.com` 未抓取（本次未执行）；`https://m.zhihu.com` 未抓取（本次未执行）。本次官方值全部来自 HTTP 200 的 3 个 static.zhihu.com CSS 文件（main / 6830 / main-signin-routes）。

### 来源

- https://static.zhihu.com/heifetz/main.216a26f4.a4bd881d429a521aee20.css
- https://static.zhihu.com/heifetz/6830.216a26f4.cd1c682c92b8fca62006.css
- https://static.zhihu.com/heifetz/main-signin-routes.216a26f4.af8a83f168051e46e1a4.css
- https://www.zhihu.com/
- https://zhuanlan.zhihu.com/p/84916921
- https://api.github.com/orgs/zhihu/repos?per_page=100&sort=updated
- https://oh-my-design.kr/design-systems/zhihu
- https://colorarchive.org/brands/zhihu/
