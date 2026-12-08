# 钉钉 DESIGN.md

> 蓝白留白里以列表优先的 B 端效率界面

> 目录：`designs/dingtalk/` · 分类：工具与效率

## 1. Visual Theme & Atmosphere

钉钉的气质是「B 端效率工具」而不是「内容社区」。它的官方主题 token 文件（dingtalk-x 主题）里，一级文字 #181C1F、二级 rgba(24,28,31,0.6)、三级 rgba(24,28,31,0.4)、禁用 rgba(24,28,31,0.2)、页面背景 #F2F2F6、容器 #FFFFFF、弱分割线 rgba(24,28,31,0.102)、强分割线 rgba(24,28,31,0.2)——整套中性色都是「同一个墨色 #181C1F 的不同透明度」，而不是一组独立的灰阶 hex。这是钉钉最可执行的一条规则：层级不靠换颜色，靠换透明度。官网首页实测也印证这一点：#181C1F 出现 15 次，是全站出现最多的色值。

蓝色在钉钉里承担「可操作 + 状态」双职责，且分两套。官网品牌蓝是 #007FFF（内联 CSS 的 .text-[#007fff] 与 .border-[#007fff7a]，后者是 48% 透明度描边版）；而钉钉客户端主题（dingtalk-x）的 theme_primary1_color 是 #005FFF，配套 hover #1F70FF、press #0052DB、浅主题色 #639EFE、硬浅主题色 #C2D7FF、主题背景色 #E6EFFF，另有 common_link_color #005FFF、link_hover #0052DB、link_press #0045B8。品牌标准色 #007FFF 与客户端主题主色 #005FFF 并存——前者是官网与品牌资产，后者是客户端 UI 主题，引用时必须说明用的是哪一套。状态色每个都有三档：成功 #00BB55 / #5BD88F / #E1F8EA、警示 #FD9100 / #FFC26F / #FFF2E0、危险 #F2510C / #FF9C66 / #FFEDE3，其中危险色是橙红而不是纯红。

形态语言是「中等圆角 + 极轻投影 + 大量留白」。官方 dingtalk-x 主题给出完整圆角梯度：--common_border_radius_s 4px / _m 6px / _l 8px / _xl 12px / _2xl 16px / _3xl 20px / _4xl 24px / _5xl 34px / _auto 9.6px，共八档加一档自适应值。投影只有三档且都很轻：--common_box_shadow_s 0px 1px 4px rgba(0,0,0,0.16)、_m 0px 8px 24px rgba(0,0,0,0.16)、_l 0px 12px 32px rgba(0,0,0,0.24)，三档的 X 偏移恒为 0px，透明度只有 0.16 与 0.24。官网首页实测的卡片投影更轻：产品卡片 0 4.293px 32.196px rgba(0,0,0,0.1)、回到顶部按钮 0 19px 50px rgba(0,0,0,0.1)。留白是钉钉的默认策略：官网区块间距用 90 / 120 / 180px 三档（.Home--sectionGap / _120 / _180），根容器内边距 0 64px，Banner 内边距 120px 64px 28px，主内容宽 max-width 1200px。这套「圆角中等、投影极轻、留白极大」的组合，正是钉钉作为 B 端效率工具区别于消费级产品的形态签名。

信息载体是「列表优先」。钉钉的核心界面是审批流、打卡、考勤、组织架构、IM 会话，这些全部是列表形态而不是卡片网格。官方 token 里有专门的 IM 列表色：--im_chat_bg_color rgba(241,242,243,1) 会话区背景、--im_chat_list_bg_z1_color #FFFFFF 列表容器、--im_chatlist_hover_bg_color rgba(126,134,142,0.12) 悬停、--im_chatlist_press_bg_color rgba(126,134,142,0.16) 按压、--im_chat_name_text_color #7D8082 名称文字、--im_chat_message_bg_color #C9E7FF 自己发的消息气泡、--im_chat_message_press_bg_color #BFDDF5 气泡按压、--im_chat_message_other_bg_color #FFFFFF 对方气泡、--im_chat_announcement_message_bg_color #FCEDD9 群公告气泡。字号体系是「移动端偏大、桌面端收紧」的双轨：桌面端 body 14px / description 12px / hypertitle 64px，移动端默认 body 17px / description 14px / hypertitle 28px——同一套 token 名在不同平台解析出不同数值，这是钉钉「协议不固定色值与字号」原则在排版上的直接体现，也是它与飞书「给确定数值」的根本差异。

**关键词：** B 端效率 / 蓝白留白 / 列表优先 / 透明度灰阶 / 中等圆角 / 极轻投影 / 双轨字号 / 多端主题

**情绪：** 高效 / 秩序 / 冷静 / 可靠 / 克制

**信息密度：** 中密度、列表优先：IM 会话列表每行约 56~64px（含头像 + 名称 + 摘要 + 时间），审批列表每行 48~56px；官网首页用 90 / 120 / 180px 三档区块间距与 120px 64px 容器内边距制造大量留白；同一页面文字层级不超过四级（level1~level4）。

**设计哲学：**

- 层级靠透明度不靠换色：#181C1F 的 100% / 60% / 40% / 20% / 10.2% / 5.1% 构成完整灰阶。
- 蓝色只标记「可操作」：#005FFF 给按钮与链接，#E6EFFF 给选中背景，#639EFE 给浅强调。
- 圆角按面积递增：4 / 6 / 8 / 12 / 16 / 20 / 24 / 34px 八档连续梯度。
- 投影极轻且只有三档：0.16 透明度起步，官网实测甚至低到 0.1。
- 列表优先：会话、审批、考勤、组织架构全部是列表形态，hover/press 用 12% / 16% 透明度。
- 同一套 token 名在不同平台解析出不同数值——桌面端 body 14px，移动端 17px。

**Key Characteristics:**

- 品牌标准蓝 #007FFF（官网内联 CSS .text-[#007fff]）+ 48% 透明度描边版 #007FFF7A。
- 客户端主题主色 #005FFF（--theme_primary1_color），hover #1F70FF、press #0052DB、浅主题 #639EFE、主题背景 #E6EFFF。
- 一级文字 #181C1F、二级 rgba(24,28,31,0.6)、三级 rgba(24,28,31,0.4)、禁用 rgba(24,28,31,0.2)、水印 rgba(24,28,31,0.051)。
- 页面背景 #F2F2F6（--common_bg_color）、容器 #FFFFFF、对话框 #FAFAFA、Tooltip #4D4D4D。
- 弱分割线 rgba(24,28,31,0.102)、强分割线 rgba(24,28,31,0.2)、元素描边 rgba(24,28,31,0.2)。
- 状态色：成功 #00BB55、警示 #FD9100、危险 #F2510C（各自带 2/3 浅色档 #5BD88F / #FFC26F / #FF9C66 与 #E1F8EA / #FFF2E0 / #FFEDE3）。
- 圆角八档：4 / 6 / 8 / 12 / 16 / 20 / 24 / 34px + auto 9.6px。
- 投影三档：0px 1px 4px rgba(0,0,0,0.16) / 0px 8px 24px rgba(0,0,0,0.16) / 0px 12px 32px rgba(0,0,0,0.24)。
- 桌面端字阶：hypertitle 64px / supertitle 44px / largetitle 32px / h1 24px / h2 20px / h3 18px / h4 16px / h5 15px / body 14px / description 12px / tiny 10px。
- IM 列表色：背景 rgba(241,242,243,1)、hover rgba(126,134,142,0.12)、press rgba(126,134,142,0.16)、自己消息气泡 #C9E7FF、对方气泡 #FFFFFF。
- 官网区块间距 90 / 120 / 180px，容器内边距 120px 64px，主内容宽 max-width 1200px。

## 2. Color Palette & Roles

钉钉本次抓取了三份官方一手来源：① 官网 https://www.dingtalk.com/ 完整 HTML 与内联 CSS（实测得到品牌蓝 #007FFF / #007FFF7A、中性墨色 #181C1F、次级 #4C5157、三级 #6E7286、灰 #E5E5E7 / #F4F4F6 / #D8D8DC、黑色按钮 #040000、聚焦环 rgba(20,101,255,0.45)、绿色 #00672F / #41D87E）；② 官方主题 token 文件 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css （实测得到完整 light / dark / white 三套主题的色值、字号、圆角、投影、动效 token，含 500+ 条 CSS 变量）；③ 官方 JSON 卡片设计规范 https://open.dingtalk.com/document/development/json-card-design-specification.md （该文档明确「实际色值与透明度由客户端按当前平台与主题解析，协议不固定色值」，因此只引用其 token 语义，不编造 hex）。**关键发现：官方 JSON 卡片规范说「不固定色值」，但 dingtalk-x 主题文件确实给出了完整 hex——前者是协议层，后者是客户端实现层，两者不矛盾但必须分别标注。**

### 品牌与主题色（官网蓝 vs 客户端主题蓝）

品牌标准蓝 #007FFF 来自官网内联 CSS 与 dingtalk-x 主题的 --im_chat_common_blue1_color；客户端主题主色 #005FFF 来自 dingtalk-x/index.css 的 --theme_primary1_color。**本次新增重要发现：同一官方 CDN 上还存在 dingtalk-x/pc.css（PC 端主题）与 dingtalk-x/build/.../native/.../index.css（原生端主题），三者的 theme_primary1_color 不同——index.css（移动/Web）为 #005FFF，pc.css 为 rgba(0,127,255,1)（即 #007FFF），native 构建同为 #005FFF。因此 #007FFF 与 #005FFF 的关系是「PC 端主题主色 vs 移动端主题主色」，而非新旧版本。**

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand-blue | `#007FFF` | 品牌标准蓝（官网内联 CSS .text-[#007fff] 实测；客户端 --im_chat_common_blue1_color 亦为 rgba(0,127,255,1) 即同值） | [来源](https://www.dingtalk.com/) |
| brand-blue-alpha | `#007FFF7A` | 品牌蓝 48% 透明度描边版（官网 .border-[#007fff7a]） | [来源](https://www.dingtalk.com/) |
| theme-primary1 | `#005FFF` | 客户端主题主色（移动/Web 端，index.css --theme_primary1_color）；PC 端 pc.css 同名 token 为 #007FFF | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| theme-primary-hover | `#1F70FF` | 主题悬停色（--theme_primary_hover_color / --common_blue1_hover_color 另为 rgba(36,145,255,1)） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| theme-primary-press | `#0052DB` | 主题按下色（--theme_primary_press_color / --common_blue1_active_color / --common_link_hover_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| theme-primary2 | `#639EFE` | 浅主题色（--theme_primary2_color / --common_blue2_color），用于较浅的主题高亮与辅助装饰 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| theme-primary2hard | `#C2D7FF` | 硬浅主题色（--theme_primary2hard_color / --extended_blue1_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| theme-primary3 | `#E6EFFF` | 主题背景色（--theme_primary3_color / --common_blue3_color / --extended_blue0_color），用于承载主题样式的区域背景 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| link-press | `#0045B8` | 超链接按下色（--common_link_press_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| focus-ring | `rgba(20,101,255,0.45)` | 官网聚焦环：outline:3px solid rgba(20,101,255,.45)，outline-offset 3~4px | [来源](https://www.dingtalk.com/) |

### PC 端主题覆盖（dingtalk-x/pc.css，本次新增核实）

官方 CDN 上 dingtalk-x/pc.css 是 PC 端主题文件，与 index.css 同为官方一手 token 文件，但 :root 下有 96 个 token 与 index.css 不同（PC 端整体采用 #007FFF 蓝系与 rgba(23,26,29) 墨色系）。这是钉钉「同一 token 名在不同端取不同值」的机制体现。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| pc theme-primary1 | `#007FFF` | PC 端 --theme_primary1_color: rgba(0,127,255,1) | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc theme-primary-hover | `#389BFF` | PC 端 --theme_primary_hover_color: rgba(56,155,255,1) | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc theme-primary-press | `#005DD6` | PC 端 --theme_primary_press_color: rgba(0,93,214,1) | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc level1-base | `#171A1D` | PC 端 --common_level1_base_color: rgba(23,26,29,1)（与 index.css 的 #181C1F 不同） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc level4-base | `rgba(23,26,29,0.24)` | PC 端 --common_level4_base_color（禁用文字，透明度 0.24 而非 0.2） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc bg-page | `#EBEBEB` | PC 端 --common_bg_color（与 index.css 的 #F2F2F6 不同） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc line-hard | `rgba(126,134,142,0.24)` | PC 端 --common_line_hard_color（与 index.css 的 rgba(24,28,31,0.2) 不同） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc line-light | `rgba(126,134,142,0.16)` | PC 端 --common_line_light_color | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc danger1 | `#FF5219` | PC 端 --theme_danger1_color: rgba(255,82,25,1)（与 index.css 的 #F2510C 不同） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc danger-hover | `#E84611` | PC 端 --theme_danger_hover_color | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc danger-press | `#D33F0E` | PC 端 --theme_danger_press_color | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc dark level1 | `rgba(255,255,255,0.8)` | PC 端深色 --common_level1_base_color（index.css 深色为 #FFFFFF） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc dark bg-z1 | `#1C1D1F` | PC 端深色 --common_bg_z1_color: rgba(28,29,31,1)（index.css 深色为 #18191A） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |
| pc dark primary1 | `#007FFF` | PC 端深色 --theme_primary1_color 仍为 rgba(0,127,255,1)（index.css 深色为 #578DE8） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css) |

### 中性色（同一墨色的透明度梯度）

钉钉的中性色不是一组灰阶 hex，而是 #181C1F 这一个墨色的不同透明度。这是它最可执行的一条规则：文字层级、分割线、hover/press 全部从同一个基色派生。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| level1-base | `#181C1F` | 一级文字与图标（--common_level1_base_color / --color-text-primary）：标题、正文 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| level2-base | `rgba(24,28,31,0.6)` | 二级文字与图标（--common_level2_base_color）：次要信息与辅助图标 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| level3-base | `rgba(24,28,31,0.4)` | 三级文字与图标（--common_level3_base_color）：更弱的补充信息 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| level4-base | `rgba(24,28,31,0.2)` | 禁用文字与图标（--common_level4_base_color）：只表达视觉状态 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| stamp | `rgba(24,28,31,0.051)` | 水印色（--common_stamp_color / --common_overlay_hover_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| line-light | `rgba(24,28,31,0.102)` | 弱分割线（--common_line_light_color / --color-line-divider-subtle） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| line-hard | `rgba(24,28,31,0.2)` | 强分割线与元素描边（--common_line_hard_color / --common_line_element_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| overlay-press | `rgba(24,28,31,0.102)` | 容器按压态叠加（--common_overlay_press_color / --color-overlay-common-container-pressed） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| gray-1 | `#808080` | 灰阶 1（--common_gray1_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| gray-2 | `#999999` | 灰阶 2（--common_gray2_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| gray-5 | `#E6E6E6` | 灰阶 5（--common_gray5_color / --color-grey-900） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| web-subtitle | `#4C5157` | 官网副标题文字（.subTitle color:#4c5157，18px / 400 / 26px） | [来源](https://www.dingtalk.com/) |
| web-tertiary | `#6E7286` | 官网三级文字（.BannerV2--organization color:#6e7286，14px / 16px） | [来源](https://www.dingtalk.com/) |
| web-gray-light | `#E5E5E7` | 官网浅灰（QwenOfficeEntry 环形底色） | [来源](https://www.dingtalk.com/) |
| web-gray-bg | `#F4F4F6` | 官网浅灰底（ConfigButton hover 背景 / videoFallback 背景） | [来源](https://www.dingtalk.com/) |

### 背景与表面

钉钉的表面层级很扁平：页面 #F2F2F6 / 容器 #FFFFFF / 对话框 #FAFAFA / 弹出 #FFFFFF / Tooltip #4D4D4D。深色模式下页面 #111112 / 容器 #18191A / 悬浮 #353638 / 对话框 #2C2D2E。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| bg-page | `#F2F2F6` | 页面背景（--common_bg_color / --common_bg_z0_color / --color-background-page） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| bg-surface | `#FFFFFF` | 容器/前景背景（--common_fg_color / --common_bg_z1_color / --color-background-surface） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| bg-dialog | `#FAFAFA` | 对话框背景（--color-background-dialog） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| bg-tooltip | `#4D4D4D` | Tooltip / 气泡背景（--color-background-tooltip / --common_tips_bg_color / --popover_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| fg-press | `#F6F6F6` | 前景按压态（--common_fg_press_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| tab-bg | `#EEF0F4` | Tab 背景（--common_tab_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| overlay-mask | `rgba(0,0,0,0.2)` | 页面遮罩（--common_overlay_color / --color-overlay-page-mask） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| text-selected-bg | `rgba(0,127,255,0.2)` | 文字选中背景（--common_text_selected_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| topbar-blue | `#0076F6` | 顶栏蓝（--common_topbar_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| secondary-btn-bg | `#FFFFFF` | 次按钮背景（--button_secondary_bg_color）+ 描边 rgba(24,28,31,0.2)（--button_secondary_line_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |

### 状态色（各带三档）

钉钉的状态色每个都有 1/2/3 三档：主色 / 浅色 / 极浅背景。危险色用的是橙红 #F2510C 而不是纯红。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| success-1 | `#00BB55` | 成功主色（--common_green1_color / --color-status-success） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| success-2 | `#5BD88F` | 成功浅色（--common_green2_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| success-3 | `#E1F8EA` | 成功极浅背景（--common_green3_color / --extended_green0_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| warning-1 | `#FD9100` | 警示主色（--common_orange1_color / --color-status-warning） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| warning-2 | `#FFC26F` | 警示浅色（--common_orange2_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| warning-3 | `#FFF2E0` | 警示极浅背景（--common_orange3_color / --extended_orange0_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| danger-1 | `#F2510C` | 危险主色（--common_red1_color / --theme_danger1_color / --color-status-error），hover #FF6714、press #C14400 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| danger-2 | `#FF9C66` | 危险浅色（--common_red2_color / --theme_danger2_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| danger-3 | `#FFEDE3` | 危险极浅背景（--common_red3_color / --theme_danger3_color / --extended_red0_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| yellow-1 | `#FDBD00` | 黄色主色（--common_yellow1_color），浅色 #FFDB6F、极浅 #FDF8DC | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| purple-1 | `#B421FD` | 紫色主色（--common_purple1_color），浅色 #D582FF、极浅 #F6E4FF | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| water-1 | `#0084AD` | 水蓝主色（--common_water1_color），浅色 #00C3FF、极浅 #E2F1F5 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| web-green-deep | `#00672F` | 官网公告条按钮深绿（Announcement actionButton focus/hover background:#00672f） | [来源](https://www.dingtalk.com/) |
| web-green-bright | `#41D87E` | 官网千问入口环形渐变亮绿（conic-gradient 高亮段） | [来源](https://www.dingtalk.com/) |

### IM 会话列表色（列表优先的具体实现）

这一组是钉钉「列表优先」最直接的证据：会话列表的背景、hover、press、消息气泡全部有独立 token。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| chat-bg | `rgba(241,242,243,1)` | IM 会话区背景（--im_chat_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| chat-list-bg | `rgba(255,255,255,1)` | 会话列表容器（--im_chat_list_bg_z1_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| chatlist-hover | `rgba(126,134,142,0.12)` | 会话列表 hover（--im_chatlist_hover_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| chatlist-press | `rgba(126,134,142,0.16)` | 会话列表 press（--im_chatlist_press_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| msg-self-bg | `#C9E7FF` | 自己发的消息气泡（--im_chat_message_bg_color），按压 #BFDDF5 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| msg-other-bg | `rgba(255,255,255,1)` | 对方消息气泡（--im_chat_message_other_bg_color），按压 #E7E9EE / #F6F6F6 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| chat-name-text | `#7D8082` | 会话列表名称文字（--im_chat_name_text_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| chat-sidebar-bg | `rgba(235,235,235,1)` | 会话侧栏背景（--im_chat_sidebar_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| sticky-tag-bg | `rgba(45,132,250,0.24)` | 置顶标签背景（--im_sticky_to_top_tag_bg_color） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| announcement-bg | `#FCEDD9` | 群公告消息背景（--im_chat_announcement_message_bg_color），按压 #E8DAC7，文字 #191F25 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |

### 深色模式（Dark Mode）

钉钉是本次三个品牌中唯一公开完整深色主题 token 的：dingtalk-x 主题文件里有完整的 :root[data-dingtalk-theme="dark"] 块。以下全部为官方一手深色值，非推导。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 一级文字 | `#181C1F` | `#FFFFFF` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 二级文字 | `rgba(24,28,31,0.6)` | `rgba(255,255,255,0.502)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 三级文字 | `rgba(24,28,31,0.4)` | `rgba(255,255,255,0.4)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 禁用文字 | `rgba(24,28,31,0.2)` | `rgba(255,255,255,0.2)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 页面背景 | `#F2F2F6` | `#111112` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 容器表面 | `#FFFFFF` | `#18191A` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 悬浮表面 | `#FFFFFF` | `#353638` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 对话框背景 | `#FAFAFA` | `#2C2D2E` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| Tooltip 背景 | `#4D4D4D` | `#3A3A3A` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 主题主色 | `#005FFF` | `#578DE8` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 主题悬停 | `#1F70FF` | `#2E74EB` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 主题按下 | `#0052DB` | `#7BA5ED` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 主题背景色 | `#E6EFFF` | `#011840` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 弱分割线 | `rgba(24,28,31,0.102)` | `rgba(255,255,255,0.0588)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 强分割线 | `rgba(24,28,31,0.2)` | `rgba(255,255,255,0.0902)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 成功色 | `#00BB55` | `#22C869` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 警示色 | `#FD9100` | `#E39D3E` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 危险色 | `#F2510C` | `#EA671F` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 容器 hover 叠加 | `rgba(24,28,31,0.051)` | `rgba(255,255,255,0.0392)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 容器 press 叠加 | `rgba(24,28,31,0.102)` | `rgba(255,255,255,0.0588)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 会话列表 hover | `rgba(126,134,142,0.12)` | `rgba(126,134,142,0.12)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 自己消息气泡 | `#C9E7FF` | `rgba(23,50,84,1)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 会话区背景 | `rgba(241,242,243,1)` | `rgba(17,18,19,1)` | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |

## 3. Typography Rules

### 字体族

```css
font-family: PingFang SC, "PingFangSC-Regular", "PingFangSC-Medium", "Microsoft YaHei", sans-serif;
```

钉钉官网内联 CSS 实测给出三个字体声明：font-family:PingFang SC,sans-serif（公告条文字）、font-family:PingFangSC-Medium（.font-[PingFangSC-Medium]）、font-family:PingFangSC-Regular（.font-[PingFangSC-Regular]）。字重实测为 400 / 500 / 600 三档（.font-semibold 为 600）。**官方未公开跨平台的完整字体回落栈（Windows 端字体族需人工复核），本表 stack 中的 Microsoft YaHei 为按系统惯例补的推荐值。** 官方 dingtalk-x 主题文件只给字号与行高 token，不含字体族 token。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| common_hypertitle | 64px | 需人工复核 | 1.2 | PC 端超大标题（--common_hypertitle_text_style__font-size，data-dingtalk-platform="pc" 覆盖为 64px；默认 28px） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_supertitle | 44px | 需人工复核 | 1.2 | PC 端特大标题（--common_supertitle_text_style__font-size；默认 28px） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_largetitle | 32px | 需人工复核 | 1.2 | PC 端大标题（--common_largetitle_text_style__font-size；默认 24px） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_h1 | 24px | 需人工复核 | 1.4 | PC 端一级标题（--common_h1_text_style__font-size；默认 20px） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_h2 | 20px | 需人工复核 | 1.4 | PC 端二级标题（--common_h2_text_style__font-size；默认 18px） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_h3 | 18px | 需人工复核 | 1.4 | 三级标题（--common_h3_text_style__font-size，PC 与默认一致） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_h4 | 16px | 需人工复核 | 1.5 | 四级标题 / 副标题（--common_h4_text_style__font-size） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_h5 | 15px | 需人工复核 | 1.5 | 五级标题（--common_h5_text_style__font-size） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_body | 14px | 需人工复核 | 1.5 | PC 端正文（--common_body_text_style__font-size；移动端默认 17px） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_paragraph | 14px | 需人工复核 | 1.6 | PC 端段落（--common_paragraph_text_style__font-size，行高比 body 松一档；移动端 17px） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_action | 14px | 需人工复核 | 1.5 | 操作文字：按钮、链接（--common_action_text_style__font-size） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_description | 12px | 需人工复核 | 1.5 | PC 端辅助说明（--common_description_text_style__font-size；移动端默认 14px） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_footnote | 12px | 需人工复核 | 1.5 | 脚注：来源、备注、图片说明、状态标签（--common_footnote_text_style__font-size） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_tiny | 10px | 需人工复核 | 1.6 | 小号提示：空间受限场景的轻提示（--common_tiny_text_style__font-size） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| common_subhead | 15px | 需人工复核 | 1.5 | 副标题（--common_subhead_text_style__font-size） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| web-subtitle | 18px | 400 | 26px | 官网副标题（.subTitle 实测：font-size:18px font-weight:400 line-height:26px color:#4c5157） | [来源](https://www.dingtalk.com/) |
| web-notice | 14px | 500 | 24px | 官网公告条文字（实测：font-size:14px font-weight:500 line-height:24px color:#181c1f） | [来源](https://www.dingtalk.com/) |
| web-org | 14px | 400 | 16px | 官网组织数说明（实测：font-size:14px line-height:16px color:#6e7286） | [来源](https://www.dingtalk.com/) |

### 排版原则

- 字号是双轨制：同一套 token 名在 PC 与移动端解析出不同数值——PC body 14px / 移动端 17px，PC description 12px / 移动端 14px。
- 行高用倍数而非像素：标题 1.2、h1~h3 1.4、h4~h5 / body / action 1.5、paragraph 1.6、tiny 1.6。
- 字重官方实测只有 400 / 500 / 600 三档（官网 .font-semibold 为 600）；dingtalk-x 主题文件未声明字重，需人工复核。
- 标题层级从 hypertitle 64px 到 h5 15px 共八级，PC 端比默认（移动端）整体放大约 1.3~2.3 倍。
- 正文与段落的区别只在行高：body 1.5、paragraph 1.6，字号相同——长文本用 paragraph。
- 操作文字（按钮、链接）固定 14px / 1.5，与正文同字号，不额外加粗。

## 4. Component Stylings

### 主按钮 Primary Button

钉钉的主按钮用客户端主题主色 #005FFF，配套完整的 hover / press / disabled 状态；官网品牌页则用 #007FFF。圆角取 --common_border_radius_l 8px。

| 状态 | 表现 |
|---|---|
| default | background:var(--theme_primary1_color)；color:#FFFFFF；font-size:14px（--common_action_text_style__font-size）；line-height:20px（--common_action_text_style__line-height 1.5×14px）；padding:7px 16px（官方 dingtalk-design-desktop .dtd-btn 硬编码 var(--padding-y,7px) var(--padding-x,16px)） |
| 尺寸梯度 | .dtd-btn 默认 padding 7px 16px / line-height 20px（高度约 34px+2px border）；.dtd-btn-lg padding 8px 20px / line-height 24px；.dtd-btn-sm padding 4px 12px（官方明文）。圆形按钮 .dtd-btn-circle 默认 min-width 32px、lg 36px、sm 28px |
| hover | background:var(--theme_primary_hover_color)（官方主题文件值 #1F70FF；PC 端 pc.css 为 rgba(56,155,255,1)） |
| active | background:var(--theme_primary_press_color)（官方主题文件值 #0052DB；PC 端 pc.css 为 rgba(0,93,214,1)） |
| disabled | **已核实，本次更正**。官方 .dtd-btn[disabled] 明文：color: var(--common_level4_base_color, rgba(24,28,31,0.24))；border-color: transparent；background: var(--common_overlay_area_color, rgba(132,139,153,0.1))。此前「官方未声明 disabled 背景」已更正 |
| focus-visible | 官网实测：outline:3px solid rgba(20,101,255,0.45)，outline-offset:3px（ConfigButton 系列）；产品卡片为 offset:4px |
| 次按钮 | background:#FFFFFF（--button_secondary_bg_color）+ border:1px solid rgba(24,28,31,0.2)（--button_secondary_line_color）+ color:#181C1F（官方主题文件） |
| 圆角 | 官方桌面端按钮基础态未硬编码 border-radius（继承主题 token）；按钮组内为 5px（.dtd-btn-group > .dtd-btn:only-child 硬编码 5px）、small 组 4px；a.dtd-btn-lg 硬编码 var(--common_border_radius_m, 6px)；.dtd-btn-round 为 1000px 全圆角 |

```css
.btn{
  padding:7px 16px;                     /* 官方 .dtd-btn 硬编码 */
  font-size:14px;line-height:20px;         /* --common_action_text_style */
  border-radius:var(--common_border_radius_l);  /* 8px */
  border:1px solid transparent;
  font-family:PingFang SC,sans-serif;font-weight:500;
  display:inline-flex;align-items:center;justify-content:center;cursor:pointer;
}
.btn-primary{background:var(--theme_primary1_color);color:#FFFFFF}
.btn-primary:hover{background:var(--theme_primary_hover_color)}
.btn-primary:active{background:var(--theme_primary_press_color)}
.btn-primary:focus-visible{outline:3px solid rgba(20,101,255,0.45);outline-offset:3px}
.btn[disabled]{color:var(--common_level4_base_color);background:var(--common_overlay_area_color);border-color:transparent;cursor:not-allowed}
.btn-secondary{background:#FFFFFF;color:#181C1F;border-color:rgba(24,28,31,0.2)}
```

**HTML 结构：**

```html
<div class="dtd-btn-area" role="group" aria-label="审批操作">
  <button type="button" class="dtd-btn dtd-btn_primary" aria-label="同意该审批单">
    同意
  </button>
  <button type="button" class="dtd-btn dtd-btn_secondary" aria-label="转交给他人处理">
    转交
  </button>
  <button type="button" class="dtd-btn dtd-btn_secondary" aria-label="退回发起人">
    退回
  </button>
  <button type="button" class="dtd-btn dtd-btn_primary" disabled aria-disabled="true">
    无权限操作
  </button>
  <button type="button" class="dtd-btn dtd-btn_primary dtd-btn_loading"
          aria-busy="true" aria-live="polite">
    <span class="dtd-btn__spinner" aria-hidden="true"></span>
    <span class="dtd-btn__label">正在提交</span>
  </button>
</div>
<div class="dtm-btn-area" role="group" aria-label="移动端打卡操作">
  <button type="button" class="dtm-button dtm-button_primary">上班打卡</button>
  <button type="button" class="dtm-button dtm-button_default">下班打卡</button>
</div>
```

**React：**

```jsx
const btnCss = `.dtd-btn{ padding: var(--padding-y, 7px) var(--padding-x, 16px); font-size: var(--font-size, 14px); line-height: var(--line-height, 20px); border-radius: var(--common_border_radius_l); /* 8px */ border: 1px solid transparent; cursor: pointer; display: inline-flex; align-items: center; }
.dtd-btn_primary{ background: var(--theme_primary1_color); color: #FFFFFF; }
.dtd-btn_primary:hover{ background: var(--theme_primary_hover_color); }
.dtd-btn_primary:active{ background: var(--theme_primary_press_color); }
.dtd-btn_secondary{ background: var(--common_bg_z1_color); color: var(--common_level1_base_color); border-color: var(--common_line_hard_color); }
.dtd-btn[disabled]{ color: var(--common_level4_base_color); background: var(--common_overlay_area_color); cursor: not-allowed; }
.dtd-btn_loading{ pointer-events: none; }
.dtd-btn__spinner{ width: 14px; height: 14px; margin-right: 6px; border-radius: 50%; border: 2px solid var(--common_overlay_press_color); border-top-color: var(--common_bg_z1_color); }`;

export function DtdButton({
  variant = 'primary', size = 'md', loading = false, disabled = false,
  children, onClick, ...rest
}) {
  const cls = ['dtd-btn', `dtd-btn_${variant}`,
    size !== 'md' && `dtd-btn-${size}`,
    loading && 'dtd-btn_loading'].filter(Boolean).join(' ');
  return (
    <>
      <style>{btnCss}</style>
      <button type="button" className={cls} disabled={disabled || loading}
        aria-busy={loading || undefined} aria-disabled={disabled || undefined}
        onClick={disabled || loading ? undefined : onClick} {...rest}>
        {loading && <span className="dtd-btn__spinner" aria-hidden="true" />}
        <span className="dtd-btn__label">{children}</span>
      </button>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  variant: { type: String, default: 'primary' },
  size: { type: String, default: 'md' },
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
  <button type="button" class="dtd-btn"
    :class="[`dtd-btn_${variant}`, size !== 'md' && `dtd-btn-${size}`,
             loading && 'dtd-btn_loading']"
    :disabled="disabled || loading"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    @click="onClick">
    <span v-if="loading" class="dtd-btn__spinner" aria-hidden="true"></span>
    <span class="dtd-btn__label"><slot>同意</slot></span>
  </button>
</template>

<style scoped>
.dtd-btn{ padding: var(--padding-y, 7px) var(--padding-x, 16px); font-size: var(--font-size, 14px); line-height: var(--line-height, 20px); border-radius: var(--common_border_radius_l); /* 8px */ border: 1px solid transparent; cursor: pointer; }
.dtd-btn_primary{ background: var(--theme_primary1_color); color: #FFFFFF; }
.dtd-btn_primary:hover{ background: var(--theme_primary_hover_color); }
.dtd-btn_primary:active{ background: var(--theme_primary_press_color); }
.dtd-btn_secondary{ background: var(--common_bg_z1_color); color: var(--common_level1_base_color); border-color: var(--common_line_hard_color); }
.dtd-btn[disabled]{ color: var(--common_level4_base_color); background: var(--common_overlay_area_color); cursor: not-allowed; }
.dtd-btn_loading{ pointer-events: none; }
.dtd-btn__spinner{ width: 14px; height: 14px; margin-right: 6px; border-radius: 50%; border: 2px solid var(--common_overlay_press_color); border-top-color: var(--common_bg_z1_color); }
</style>
```

- 按钮高度不是固定值：官方桌面端按钮由 padding 7px + line-height 20px 撑出约 34px，lg 约 40px，sm 约 28px；移动端 dtm-button 由 padding 6px 16px + line-height 22px 撑出约 34px，small 约 28px，large 约 44px。此前文档的 btn_h 36px 是推荐值。
- disabled 态官方明文：背景 --common_overlay_area_color（index.css 值 rgba(132,139,153,0.1)），文字 --common_level4_base_color。
- 移动端 dtm-button 默认圆角是 1000px 全圆角（--dtm-button-border-radius），与桌面端 8px 差异很大，跨端复用时需注意。
- hover / active 一律用主题 token，PC 与移动端取值不同，不要写死 hex。

### 会话列表项 Chat List Item

钉钉「列表优先」最核心的组件。官方为它提供了独立的 hover / press / 置顶 / 名称色 token。

| 状态 | 表现 |
|---|---|
| default | 容器 background:rgba(255,255,255,1)（--im_chat_list_bg_z1_color）；名称 color:#7D8082（--im_chat_name_text_color） |
| hover | background:rgba(126,134,142,0.12)（--im_chatlist_hover_bg_color） |
| active | background:rgba(126,134,142,0.16)（--im_chatlist_press_bg_color） |
| 行高（官方移动端组件） | **已核实，本次更正**。官方 dingtalk-design-mobile@3.0.2 与 dingdesign-site-demo 样式表明文：.dtm-list-item{min-height:48px}，另一处 .dtm-list-item{min-height:56px;padding-left:16px}（同一文件内两处，48px 为基础档、56px 为带 thumb 的档位）。桌面端 hover 背景为 var(--common_overlay_hover_color, rgba(0,0,0,.08))，active 为 var(--common_overlay_press_color, rgba(0,0,0,.16)) |
| 头像（官方移动端组件） | **已核实，本次更正**。官方明文：.dtm-list-thumb .dtm-list-item-icon / .dtm-list-thumb-img 为 28×28px；.dtm-list-thumb-brief .dtm-list-item-icon / img 为 40×40px。此前文档的「头像 40×40px 为推荐值」已更正为官方值（brief 档 40×40，基础档 28×28） |
| 内边距（官方移动端组件） | 官方 CSS 变量：--list-item-padding: 16px 16px 16px 0；--list-item-padding-small: 14px 16px 14px 0；--list-item-padding-desktop: 12px 12px 12px 0；--list-item-margin-left: 16px（desktop 12px） |
| 字号行高（官方移动端组件） | --list-item-font-size 17px / desktop 14px；--list-item-line-height 24px / desktop 20px；--list-item-brief-font-size 13px / desktop 12px；--list-item-brief-line-height 18px |
| 列表圆角（官方移动端组件） | --list-border-radius: var(--common_border_radius_3xl, 20px)；desktop 为 var(--common_border_radius_2xl, 16px)；--list-item-border-radius: 1000px |
| 置顶标签 | background:rgba(45,132,250,0.24)（--im_sticky_to_top_tag_bg_color） |
| 侧栏 | 会话侧栏 background:rgba(235,235,235,1)（--im_chat_sidebar_bg_color） |
| 选中 | 官方未为会话列表声明选中态背景；通用选中态可参考 --common_select_bg_color rgba(126,134,142,0.16) 与 --common_text_selected_bg_color rgba(0,127,255,0.2)，需人工复核 |

```css
.chat-item{
  display:flex;align-items:center;gap:12px;
  min-height:48px;padding:0 16px 0 0;  /* 官方 dtm-list-item 基础档 48px */
  background:rgba(255,255,255,1);
  border-bottom:1px solid rgba(24,28,31,0.102);
}
.chat-item.has-thumb{min-height:56px;padding-left:16px}  /* 官方带 thumb 档 56px */
.chat-item:hover{background:rgba(126,134,142,0.12)}
.chat-item:active{background:rgba(126,134,142,0.16)}
.chat-item .avatar{width:28px;height:28px;flex:none}       /* 官方 dtm-list-thumb 28×28 */
.chat-item .avatar.is-brief{width:40px;height:40px}          /* 官方 dtm-list-thumb-brief 40×40 */
.chat-item .name{font-size:17px;line-height:24px;color:#181C1F}  /* 官方移动端 17/24 */
.chat-item .meta{font-size:13px;line-height:18px;color:#7D8082}
.chat-item .tag-top{background:rgba(45,132,250,0.24);border-radius:4px;font-size:10px;line-height:1.6}
```

**HTML 结构：**

```html
<ul class="dtm-list" role="list" aria-label="会话列表">
  <li class="dtm-list-item dtm-list-thumb" role="listitem">
    <img class="dtm-list-item-icon" src="/avatar/zhangsan.png"
         alt="张三的头像" width="28" height="28">
    <div class="dtm-list-item__main">
      <span class="dtm-list-item__title">张三</span>
      <span class="dtm-list-item__desc">审批单已通过，请查收</span>
    </div>
    <span class="dtm-list-item__extra">09:24</span>
  </li>
  <li class="dtm-list-item dtm-list-thumb-brief" role="listitem"
      aria-current="true">
    <img class="dtm-list-item-icon" src="/avatar/qunzu.png"
         alt="研发周会群头像" width="40" height="40">
    <div class="dtm-list-item__main">
      <span class="dtm-list-item__title">研发周会群</span>
      <span class="dtm-list-item__desc">李四：今天下午三点开会</span>
    </div>
    <span class="dtm-tag-top">置顶</span>
  </li>
  <li class="dtm-list-item" role="listitem">
    <div class="dtm-list-item__main">
      <span class="dtm-list-item__title">考勤小助手</span>
      <span class="dtm-list-item__desc">您本月还有 2 次补卡机会</span>
    </div>
  </li>
</ul>
```

**React：**

```jsx
const listCss = `.dtm-list-item{ display: flex; align-items: center; gap: 12px; min-height: 48px; padding: var(--list-item-padding, 16px 16px 16px 0); font-size: var(--list-item-font-size, 17px); line-height: var(--list-item-line-height, 24px); color: var(--common_level1_base_color); border-bottom: 1px solid var(--common_line_light_color); }
.dtm-list-thumb .dtm-list-item-icon{ width: 28px; height: 28px; }
.dtm-list-thumb-brief .dtm-list-item-icon{ width: 40px; height: 40px; }
.dtm-list-item:hover{ background: var(--im_chatlist_hover_bg_color); }
.dtm-list-item:active{ background: var(--im_chatlist_press_bg_color); }
.dtm-list-item__desc{ color: var(--im_chat_name_text_color); font-size: 13px; }
.dtm-tag-top{ background: var(--im_chat_top_tag_bg_color); border-radius: var(--common_border_radius_s); /* 4px */ font-size: 10px; line-height: 1.6; }`;

export function DtmChatListItem({
  title, desc, extra, avatar, avatarAlt = '', brief = false,
  pinned = false, active = false, loading = false, disabled = false,
  onClick, ...rest
}) {
  const cls = ['dtm-list-item', avatar && 'dtm-list-thumb',
    brief && 'dtm-list-thumb-brief', active && 'is-active']
    .filter(Boolean).join(' ');
  return (
    <>
      <style>{listCss}</style>
      <li className={cls} role="listitem"
        aria-current={active || undefined} aria-busy={loading || undefined}
        aria-disabled={disabled || undefined}
        onClick={disabled || loading ? undefined : onClick} {...rest}>
        {avatar && <img className="dtm-list-item-icon" src={avatar}
          alt={avatarAlt} />}
        <div className="dtm-list-item__main">
          <span className="dtm-list-item__title">{title}</span>
          <span className="dtm-list-item__desc">{desc}</span>
        </div>
        {pinned && <span className="dtm-tag-top">置顶</span>}
        {extra && <span className="dtm-list-item__extra">{extra}</span>}
      </li>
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
  avatar: { type: String, default: '' },
  avatarAlt: { type: String, default: '' },
  brief: { type: Boolean, default: false },
  pinned: { type: Boolean, default: false },
  active: { type: Boolean, default: false },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['select'])
function onSelect () {
  if (props.disabled || props.loading) return
  emit('select')
}
</script>

<template>
  <li class="dtm-list-item"
    :class="[avatar && 'dtm-list-thumb', brief && 'dtm-list-thumb-brief',
             active && 'is-active']" role="listitem"
    :aria-current="active || undefined" :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined" @click="onSelect">
    <img v-if="avatar" class="dtm-list-item-icon" :src="avatar" :alt="avatarAlt">
    <div class="dtm-list-item__main">
      <span class="dtm-list-item__title">{{ title }}</span>
      <span class="dtm-list-item__desc">{{ desc }}</span>
    </div>
    <span v-if="pinned" class="dtm-tag-top">置顶</span>
    <span v-if="extra" class="dtm-list-item__extra">{{ extra }}</span>
  </li>
</template>

<style scoped>
.dtm-list-item{ display: flex; align-items: center; gap: 12px; min-height: 48px; padding: var(--list-item-padding, 16px 16px 16px 0); font-size: var(--list-item-font-size, 17px); line-height: var(--list-item-line-height, 24px); color: var(--common_level1_base_color); border-bottom: 1px solid var(--common_line_light_color); }
.dtm-list-thumb .dtm-list-item-icon{ width: 28px; height: 28px; }
.dtm-list-thumb-brief .dtm-list-item-icon{ width: 40px; height: 40px; }
.dtm-list-item:hover{ background: var(--im_chatlist_hover_bg_color); }
.dtm-list-item:active{ background: var(--im_chatlist_press_bg_color); }
.dtm-list-item__desc{ color: var(--im_chat_name_text_color); font-size: 13px; }
.dtm-tag-top{ background: var(--im_chat_top_tag_bg_color); border-radius: var(--common_border_radius_s); /* 4px */ font-size: 10px; line-height: 1.6; }
</style>
```

- 会话列表行高官方为 min-height 48px（基础档）与 56px（带 thumb 档），此前文档的 56px 是推荐值，现已核实为官方档位之一。
- 头像官方两档：28×28（基础 thumb）与 40×40（brief thumb），此前文档的 40×40 需人工复核已更正。
- 移动端列表项字号是 17px / 行高 24px，桌面端是 14px / 20px——跨端差异由 --list-item-*-desktop 变量控制。
- 桌面端列表 hover / active 用 --common_overlay_hover_color / --common_overlay_press_color，与移动端的 --im_chatlist_* 不同。

### 消息气泡 Message Bubble

IM 会话区的消息气泡，官方给出自己/对方两套完整色值含按压态。

| 状态 | 表现 |
|---|---|
| 自己发的消息 | background:#C9E7FF（--im_chat_message_bg_color）；按压 #BFDDF5（--im_chat_message_press_bg_color） |
| 对方消息 | background:rgba(255,255,255,1)（--im_chat_message_other_bg_color）；按压 #E7E9EE（--im_chat_message_other_press_bg_color）或 #F6F6F6（--im_chat_text_message_other_press_bg_color） |
| 群公告消息 | background:#FCEDD9（--im_chat_announcement_message_bg_color）；按压 #E8DAC7；文字 #191F25（--im_chat_announcement_message_font_color） |
| @提及文字 | color:rgba(255,255,255,1)（--im_chat_at_user_text_color） |
| 会话区背景 | background:rgba(241,242,243,1)（--im_chat_bg_color） |
| 气泡内边距与最大宽度 | **仍为推荐值，需人工复核**。官方 dingtalk-x 主题文件与 dingtalk-design-mobile/desktop 组件均未声明聊天气泡的 padding 与 max-width；本文档的 padding 10px 12px 与 max-width 60% 为推荐值 |
| 深色模式 | 自己消息 rgba(23,50,84,1)、按压 rgba(41,66,97,1)；对方消息 rgba(32,35,40,1)、按压 rgba(44,48,56,1)；会话区 rgba(17,18,19,1)（官方 dark 主题明文） |

```css
.chat-bg{background:rgba(241,242,243,1)}
.bubble{
  max-width:60%;padding:10px 12px;
  border-radius:12px;                 /* --common_border_radius_xl */
  font-size:14px;line-height:1.5;color:#181C1F;
}
.bubble.is-self{background:#C9E7FF}
.bubble.is-self:active{background:#BFDDF5}
.bubble.is-other{background:rgba(255,255,255,1)}
.bubble.is-other:active{background:#E7E9EE}
.bubble.is-announce{background:#FCEDD9;color:#191F25}
.bubble.is-announce:active{background:#E8DAC7}
```

**HTML 结构：**

```html
<div class="im-chat" role="log" aria-label="与张三的会话"
     aria-live="polite">
  <div class="im-bubble im-bubble_other">
    <span class="im-bubble__text">周报我已经提交了，麻烦看一下</span>
  </div>
  <div class="im-bubble im-bubble_self">
    <span class="im-bubble__text">收到，稍后回复你</span>
  </div>
  <div class="im-bubble im-bubble_announce" role="note"
       aria-label="群公告">
    <span class="im-bubble__text">本周五下午三点开季度复盘会</span>
  </div>
  <div class="im-bubble im-bubble_self" aria-busy="true">
    <span class="im-bubble__text">正在发送…</span>
  </div>
</div>
```

- 气泡背景色全部为官方 dingtalk-x 主题一手值。
- 气泡 padding 与 max-width 官方未公开，仍为推荐值，需人工复核。
- 气泡圆角 12px 取自 --common_border_radius_xl，为官方 token。

### 卡片容器 Card

钉钉卡片的官方要求是「默认用客户端背景」——官方 JSON 卡片规范第一条设计原则就是「除非内容需要，不要给最外层卡片设背景」。

| 状态 | 表现 |
|---|---|
| 无背景（官方默认） | 官方设计原则明文：「默认用客户端背景——除非内容需要，不要给最外层卡片设背景；局部区域可用背景建立层次」 |
| 局部背景 | 用 --common_bg_color #F2F2F6 或 --theme_primary3_color #E6EFFF 建立局部层次 |
| 阴影 S | box-shadow:0px 1px 4px rgba(0,0,0,0.16)（--common_box_shadow_s__box-shadow） |
| 阴影 M | box-shadow:0px 8px 24px rgba(0,0,0,0.16)（--common_box_shadow_m__box-shadow） |
| 阴影 L | box-shadow:0px 12px 32px rgba(0,0,0,0.24)（--common_box_shadow_l__box-shadow） |
| 卡片内边距 | **仍为推荐值，需人工复核**。官方 dingtalk-x 主题文件与 dingtalk-design 组件库均未声明卡片 padding；本文档 16px 为推荐值 |
| 官网实测卡片 | 官网产品卡片：background:transparent、border:0、border-radius:12px、box-shadow:0 4.293px 32.196px rgba(0,0,0,0.1)、宽 960px、高 606px |

```css
.card{
  background:#FFFFFF;
  border-radius:12px;                        /* --common_border_radius_xl */
  border:1px solid rgba(24,28,31,0.102);
  padding:16px;
}
.card.is-flat{background:transparent;border-color:transparent}
.card.is-s{box-shadow:0px 1px 4px rgba(0,0,0,0.16)}
.card.is-m{box-shadow:0px 8px 24px rgba(0,0,0,0.16)}
.card.is-l{box-shadow:0px 12px 32px rgba(0,0,0,0.24)}
.card .card-region{background:#F2F2F6;border-radius:8px;padding:12px}
```

**HTML 结构：**

```html
<section class="dtd-card" aria-labelledby="card-title-1">
  <header class="dtd-card__header">
    <h3 id="card-title-1" class="dtd-card__title">费用报销申请</h3>
    <span class="dtd-card__meta">2026-11-20</span>
  </header>
  <div class="dtd-card__body">
    <dl class="dtd-card__facts">
      <dt>申请人</dt><dd>张三</dd>
      <dt>金额</dt><dd>1,280.00 元</dd>
      <dt>状态</dt><dd>待部门主管审批</dd>
    </dl>
  </div>
  <footer class="dtd-card__actions" role="group" aria-label="报销操作">
    <button type="button" class="dtd-btn dtd-btn_primary">同意</button>
    <button type="button" class="dtd-btn dtd-btn_secondary">查看明细</button>
  </footer>
</section>
<section class="dtd-card dtd-card_flat" aria-label="无背景卡片">
  <p class="dtd-card__body">官方原则：除非内容需要，不要给最外层卡片设背景。</p>
</section>
```

- 官方明确「不要给最外层卡片设背景」——这是钉钉卡片与其他设计系统最大的差异。
- 三档投影的透明度只有 0.16 / 0.16 / 0.24，模糊半径 4 / 24 / 32px，整体偏轻。
- 官网产品卡片的投影更轻（0.1 透明度、32px 模糊），说明官网与客户端的阴影强度不同。
- 圆角取 12px（--common_border_radius_xl），局部区域用 8px（_l）。

### 输入框 Input

本次从钉钉官方组件库 dingtalk-design-desktop@3.0.0（npm 官方包，maintainer 为钉钉内部账号）取得桌面端输入框的官方实现：默认高度 32px、圆角 8px、focus 描边 --theme_primary_hover_color、error 描边 --common_red1_color。此前「输入框高度 36px 与圆角 8px 为推导值」的判断已更正：高度官方为 32px（另有 lg 36px / sm 28px 两档）。

| 状态 | 表现 |
|---|---|
| default | height:32px；padding:4px 11px；border:1px solid var(--common_line_hard_color)；border-radius:8px；font-size:14px；line-height:1.5715；background:var(--common_bg_z1_color)（官方 dingtalk-design-desktop input/style/index.css） |
| 尺寸梯度 | .dtd-input 默认 32px / .dtd-input-lg 36px / .dtd-input-sm 28px；textarea min-height 32px（官方明文） |
| focus | border-color: var(--theme_primary_hover_color, #0075eb)；outline:0（官方明文）。注意：官方用的是 hover token 而非 theme_primary1 |
| error | border-color: var(--common_red1_color, #ff5219)；error + focus 时 border-color: var(--common_red1_hover_color, #FF642B)；error 前缀图标同色（官方明文）。背景不变，仍为 --common_bg_z1_color |
| warning | focus 时 border-color:#ffc53d（官方明文，硬编码值） |
| placeholder / disabled | 文字色 var(--common_level1_base_color, #171a1d)；disabled 由主题 token --common_level4_base_color 控制（官方主题文件） |
| 圆角 | 8px（官方 input 组件硬编码 border-radius:8px，与 --common_border_radius_l 同值） |

```css
.input{
  width:100%;height:32px;padding:4px 11px;  /* 官方 dingtalk-design-desktop */
  border-radius:8px;                        /* 官方硬编码 8px */
  border:1px solid var(--common_line_hard_color);
  background:var(--common_bg_z1_color);
  font-size:14px;line-height:1.5715;color:var(--common_level1_base_color);
}
.input:focus{border-color:var(--theme_primary_hover_color);outline:0}
.input.is-error{border-color:var(--common_red1_color)}
.input.is-error:focus{border-color:var(--common_red1_hover_color)}
```

**HTML 结构：**

```html
<form class="dtd-form" aria-label="新建审批">
  <label class="dtd-field">
    <span class="dtd-field__label" id="f-title">审批标题</span>
    <input type="text" class="dtd-input" name="title"
           placeholder="请输入审批标题" aria-describedby="f-title-hint">
    <span class="dtd-field__hint" id="f-title-hint">不超过 30 个字</span>
  </label>
  <label class="dtd-field">
    <span class="dtd-field__label" id="f-amount">报销金额</span>
    <input type="number" class="dtd-input dtd-input-lg is-error" name="amount"
           value="-1" aria-invalid="true" aria-describedby="f-amount-err">
    <span class="dtd-field__error" id="f-amount-err" role="alert">
      金额必须大于 0
    </span>
  </label>
  <label class="dtd-field">
    <span class="dtd-field__label">审批说明</span>
    <textarea class="dtd-input dtd-textarea" name="remark"
              placeholder="补充说明（选填）"></textarea>
  </label>
  <input type="text" class="dtd-input dtd-input-sm" value="只读字段"
         readonly aria-readonly="true">
  <input type="text" class="dtd-input" value="不可编辑" disabled
         aria-disabled="true">
</form>
```

**React：**

```jsx
const inputCss = `.dtd-field{ display: block; margin-bottom: 16px; }
.dtd-field__label{ display: block; margin-bottom: 4px; font-size: var(--common_description_font_size); /* 12px */ color: var(--common_level2_base_color); }
.dtd-input{ width: 100%; height: 32px; padding: 4px 11px; border: 1px solid var(--common_line_hard_color); border-radius: var(--common_border_radius_l); /* 8px */ background: var(--common_bg_z1_color); color: var(--common_level1_base_color); font-size: 14px; line-height: 1.5715; }
.dtd-input-lg{ height: 36px; }
.dtd-input-sm{ height: 28px; }
.dtd-textarea{ height: auto; min-height: 32px; }
.dtd-input:focus{ border-color: var(--theme_primary_hover_color); outline: 0; }
.dtd-input.is-error{ border-color: var(--common_red1_color); }
.dtd-input.is-error:focus{ border-color: var(--common_red1_hover_color); }
.dtd-input[disabled]{ color: var(--common_level4_base_color); background: var(--common_overlay_area_color); }
.dtd-field__error{ color: var(--common_red1_color); font-size: 12px; }`;

export function DtdInput({
  size = 'md', error = '', hint = '', loading = false, disabled = false,
  label, id, ...rest
}) {
  const cls = ['dtd-input', size !== 'md' && `dtd-input-${size}`,
    error && 'is-error'].filter(Boolean).join(' ');
  const ids = [hint && `${id}-hint`, error && `${id}-err`].filter(Boolean);
  return (
    <>
      <style>{inputCss}</style>
      <label className="dtd-field">
        {label && <span className="dtd-field__label">{label}</span>}
        <input id={id} className={cls} disabled={disabled || loading}
          aria-invalid={error ? 'true' : undefined}
          aria-busy={loading || undefined}
          aria-describedby={ids.length ? ids.join(' ') : undefined} {...rest} />
        {hint && <span className="dtd-field__hint" id={`${id}-hint`}>{hint}</span>}
        {error && <span className="dtd-field__error" id={`${id}-err`}
          role="alert">{error}</span>}
      </label>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  modelValue: { type: [String, Number], default: '' },
  size: { type: String, default: 'md' },
  error: { type: String, default: '' },
  hint: { type: String, default: '' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  label: { type: String, default: '' }
}), {})
const emit = defineEmits(['update:modelValue'])
function onInput (e) { emit('update:modelValue', e.target.value) }
</script>

<template>
  <label class="dtd-field">
    <span v-if="label" class="dtd-field__label">{{ label }}</span>
    <input class="dtd-input"
      :class="[size !== 'md' && `dtd-input-${size}`, error && 'is-error']"
      :value="modelValue" :disabled="disabled || loading"
      :aria-invalid="error ? 'true' : undefined"
      :aria-busy="loading || undefined" @input="onInput">
    <span v-if="hint" class="dtd-field__hint">{{ hint }}</span>
    <span v-if="error" class="dtd-field__error" role="alert">{{ error }}</span>
  </label>
</template>

<style scoped>
.dtd-field{ display: block; margin-bottom: 16px; }
.dtd-field__label{ display: block; margin-bottom: 4px; font-size: var(--common_description_font_size); /* 12px */ color: var(--common_level2_base_color); }
.dtd-input{ width: 100%; height: 32px; padding: 4px 11px; border: 1px solid var(--common_line_hard_color); border-radius: var(--common_border_radius_l); /* 8px */ background: var(--common_bg_z1_color); color: var(--common_level1_base_color); font-size: 14px; line-height: 1.5715; }
.dtd-input-lg{ height: 36px; }
.dtd-input-sm{ height: 28px; }
.dtd-input:focus{ border-color: var(--theme_primary_hover_color); outline: 0; }
.dtd-input.is-error{ border-color: var(--common_red1_color); }
.dtd-input.is-error:focus{ border-color: var(--common_red1_hover_color); }
.dtd-input[disabled]{ color: var(--common_level4_base_color); background: var(--common_overlay_area_color); }
.dtd-field__error{ color: var(--common_red1_color); font-size: 12px; }
</style>
```

- 输入框默认高度官方为 32px（lg 36px / sm 28px），此前文档的 36px 是推导值，已更正。
- focus 描边官方用 --theme_primary_hover_color 而非 --theme_primary1_color，不要写死 #005FFF。
- error 态只改描边色，官方不改背景色——此前文档的 error 背景 #FFEDE3 是推导值，已移除。
- error 的官方 token 是 --common_red1_color（index.css 值 #F2510C，pc.css 值 #FF5219）。

### Tab 标签页 Tab

钉钉的 Tab 有独立的背景与图标状态 token，选中态用主题蓝图标。

| 状态 | 表现 |
|---|---|
| 容器 | background:#EEF0F4（--common_tab_bg_color） |
| 选中图标 | background:rgba(45,132,250,1)（--common_tab_icon_selected_bg_color） |
| 默认图标 | background:rgba(0,106,254,1)（--common_tab_icon_bg_color） |
| 禁用图标 | background:rgba(0,106,254,0.24)（--common_tab_icon_disable_bg_color） |
| 未选中图标 | background:rgba(255,255,255,0.4)（--common_tab_icon_unselected_bg_color） |
| 官网实测 Tab | 官网产品 Tab：background:transparent、border:0、border-radius:999px、color:rgba(24,28,31,0.6)、font-size:12px、height:40px、padding:0 8px、width:76px；激活态 color:#181C1F、font-size:14px、font-weight:500、height:26px |
| 深色模式 | 容器 #1D2125；选中图标 rgba(57,129,240,1)；默认图标 rgba(23,120,254,1)；禁用 rgba(23,120,254,0.24)（官方 dark 主题明文） |

```css
.tabs{display:flex;gap:4px;padding:4px;background:#EEF0F4;border-radius:999px}
.tab{
  height:40px;width:76px;padding:0 8px;
  border:0;border-radius:999px;background:transparent;
  font-size:12px;color:rgba(24,28,31,0.6);
  transition:height .2s ease,color .2s ease,font-size .2s ease;
}
.tab.is-active{height:26px;font-size:14px;font-weight:500;color:#181C1F}
.tab .ico{width:24px;height:24px;border-radius:50%;background:rgba(0,106,254,1)}
.tab.is-active .ico{background:rgba(45,132,250,1)}
.tab[disabled] .ico{background:rgba(0,106,254,0.24)}
```

**HTML 结构：**

```html
<div class="dd-tabs" role="tablist" aria-label="产品分类">
  <button type="button" class="dd-tab is-active" role="tab"
          id="tab-im" aria-selected="true" aria-controls="panel-im"
          tabindex="0">
    <span class="dd-tab__ico" aria-hidden="true"></span>
    <span class="dd-tab__label">即时沟通</span>
  </button>
  <button type="button" class="dd-tab" role="tab"
          id="tab-approval" aria-selected="false" aria-controls="panel-approval"
          tabindex="-1">
    <span class="dd-tab__ico" aria-hidden="true"></span>
    <span class="dd-tab__label">审批</span>
  </button>
  <button type="button" class="dd-tab" role="tab"
          id="tab-attend" aria-selected="false" aria-controls="panel-attend"
          tabindex="-1" disabled aria-disabled="true">
    <span class="dd-tab__ico" aria-hidden="true"></span>
    <span class="dd-tab__label">考勤</span>
  </button>
</div>
<div class="dd-tab-panel" role="tabpanel" id="panel-im"
     aria-labelledby="tab-im">
  <p>钉钉即时沟通：会话列表、消息气泡与群公告。</p>
</div>
```

- 官网 Tab 是 999px 胶囊容器 + 透明底按钮，激活态字号从 12px 放大到 14px、高度从 40px 收到 26px——这是官网的动效型 Tab。
- 客户端 Tab 的图标色与官网不同：客户端用 rgba(0,106,254,1) / rgba(45,132,250,1)，不要与品牌蓝 #007FFF 混用。
- Tab 容器背景 #EEF0F4 是官方独立 token，不是页面背景 #F2F2F6。
- 官网 Tab 的 transition 参数（height .2s ease, color .2s ease, font-size .2s ease）为实测值。

### 宿主环境规范

钉钉的宿主环境不是「一套样式跑所有端」，而是**同一套 token 名在不同端解析出不同值**：官方 CDN 上并列存在 dingtalk-x/index.css（移动/Web，默认 :root）、dingtalk-x/pc.css（PC 端）与 build/dingtalk-x/native/…/index.css（原生端）三份同源主题文件。官方主题文件**不含任何 @media 媒体查询**，端差异靠 `:root[data-dingtalk-platform="pc"]` 属性选择器实现（由官方 entry.js 按 UA 写入）。下面三个块分别覆盖分端主题、官方桌面组件库与官方移动组件库，所有数值均取自 spec 已核实的官方来源；官方未公开的项标为「需人工复核」。

#### 分端主题：PC 端 pc.css vs 移动/Web 端 index.css（核心）

这是钉钉最关键的宿主约束：同名 token `--theme_primary1_color` 在 index.css 是 `#005FFF`、在 pc.css 是 `#007FFF`。spec 已核实：pc.css 的 :root 块有 **96 个 token** 与 index.css 不同，**深色块另有 98 个 token 不同**。

| 项 | 值 | 说明 |
|---|---|---|
| 移动/Web 端主题主色 | `#005FFF` | dingtalk-x/index.css 的 :root 默认块 `--theme_primary1_color`；原生构建 build/dingtalk-x/native/1646656944964/index.css 同为 #005FFF |
| PC 端主题主色 | `#007FFF` | dingtalk-x/pc.css 的 `--theme_primary1_color: rgba(0,127,255,1)`；与官网品牌蓝 #007FFF 同值 |
| 端差异实现方式 | `:root[data-dingtalk-platform="pc"]` | 官方主题文件**无 @media 媒体查询**；平台由 entry.js 按 UA 写入 data-dingtalk-platform 属性 |
| token 差异规模 | `浅色 96 个 / 深色 98 个` | pc.css 的 :root 浅色块有 96 个 token 与 index.css 不同，深色块另有 98 个不同（spec 已核实） |
| PC 端一级文字 | `rgba(23,26,29,1)` | `--common_level1_base_color`；index.css 为 #181C1F，两套墨色体系不可混用 |
| PC 端禁用文字 | `rgba(23,26,29,0.24)` | `--common_level4_base_color`；index.css 为 rgba(24,28,31,0.2)，透明度档位都不同 |
| PC 端页面背景 | `#EBEBEB` | `--common_bg_color`；index.css 为 #F2F2F6 |
| PC 端强分割线 | `rgba(126,134,142,0.24)` | `--common_line_hard_color`；index.css 为 rgba(24,28,31,0.2) |
| PC 端危险色 | `rgba(255,82,25,1)` | `--theme_danger1_color`（即 #FF5219）；index.css 为 #F2510C |
| PC 端深色容器 | `rgba(28,29,31,1)` | pc.css 深色 `--common_bg_z1_color`（#1C1D1F）；index.css 深色为 #18191A |
| PC 端深色主色 | `rgba(0,127,255,1)` | pc.css 深色 `--theme_primary1_color` 仍为 #007FFF；index.css 深色为 #578DE8 |
| 主题读取 | `dingtalk.platform.getCurrentTheme()` | 官方 entry.js 调用该客户端 API 写入 data-dingtalk-theme 属性，与客户端主题状态直接联动 |

```css
/* 官方无 @media，用属性选择器做端区分 */
:root{
  /* 移动 / Web 端（index.css 默认值） */
  --theme_primary1_color: #005FFF;
  --common_level1_base_color: #181C1F;
  --common_bg_color: #F2F2F6;
}
:root[data-dingtalk-platform="pc"]{
  /* PC 端（pc.css 覆盖值） */
  --theme_primary1_color: #007FFF;
  --common_level1_base_color: rgba(23,26,29,1);
  --common_bg_color: #EBEBEB;
}

/* 组件只引用 token，不写死 hex —— 同一份样式表跑两端 */
.dtd-btn_primary{
  background: var(--theme_primary1_color);
  color: var(--common_bg_z1_color);
}
body{
  background: var(--common_bg_color);
  color: var(--common_level1_base_color);
}
```

- **不要把 #007FFF 与 #005FFF 当成新旧版本**：spec 已核实它们是「PC 端主题主色 vs 移动/Web 端主题主色」。
- 跨端复用样式表时只写 `var(--theme_primary1_color)`，让端属性选择器去解析，端差异不写进组件 CSS。
- 因为官方没有 @media，桌面网页里的「响应式」不会触发钉钉的端 token 切换——想要 PC 端色值必须显式挂 `data-dingtalk-platform="pc"`。
- 深色下端差异更大（98 个 token 不同），PC 端深色主色仍是 #007FFF，而移动端深色主色是 #578DE8。

#### 钉钉桌面端组件库 dingtalk-design-desktop@3.0.0（官方 npm 包）

本块数值全部取自官方 npm 包内 es/input/style/index.css 与 es/button/style/index.css 的明文，属于可核实的官方实现值。

| 项 | 值 | 说明 |
|---|---|---|
| 输入框默认高度 | `32px` | `.dtd-input{height:32px;padding:4px 11px}`；lg 档 `.dtd-input-lg` 36px、sm 档 `.dtd-input-sm` 28px |
| 输入框内边距 | `4px 11px` | 官方 .dtd-input 硬编码，spec 已核实 |
| 输入框圆角 | `8px` | 官方 .dtd-input 硬编码 8px，与 `--common_border_radius_l` 同值 |
| 输入框描边 | `var(--common_line_hard_color, rgba(126,134,142,0.24))` | 官方 fallback 值即 PC 端强分割线 |
| 输入框 focus 描边 | `var(--theme_primary_hover_color, #0075eb)` | 官方明文；**focus 用 hover token 而不是 primary1**，写死 #005FFF 是错的 |
| 输入框 error 描边 | `var(--common_red1_color, #ff5219)` | error+focus 为 `var(--common_red1_hover_color, #FF642B)`；warning focus 为 #ffc53d；**error 官方不改背景** |
| 文本域最小高度 | `min-height:32px` | 官方 .dtd-textarea 明文 |
| 按钮内边距 / 行高 | `padding 7px 16px / line-height 20px` | `.dtd-btn{padding:var(--padding-y,7px) var(--padding-x,16px);font-size:var(--font-size,14px);line-height:var(--line-height,20px)}`，默认高度约 34px |
| 按钮档位 | `lg 8px 20px / 24px；sm 4px 12px` | `.dtd-btn-lg` 与 `.dtd-btn-sm` 官方明文；`.dtd-btn-circle` min-width 32px（lg 36px / sm 28px） |
| 按钮 disabled 态 | `color var(--common_level4_base_color, rgba(24,28,31,0.24)) / background var(--common_overlay_area_color, rgba(132,139,153,0.1))` | 官方明文，border-color:transparent |
| 官方无障碍/触控最小尺寸 | `需人工复核` | 官方组件库与主题文件均未声明桌面端最小点击热区，需人工复核 |

```css
/* 直接引用官方 .dtd-input / .dtd-btn 的实现值 */
.dtd-input{
  height: 32px; padding: 4px 11px;
  border: 1px solid var(--common_line_hard_color, rgba(126,134,142,0.24));
  border-radius: 8px;
  font-size: 14px; line-height: 1.5715;
  background: var(--common_bg_z1_color);
  color: var(--common_level1_base_color);
}
.dtd-input-lg{ height: 36px; }
.dtd-input-sm{ height: 28px; }
.dtd-input:focus{ border-color: var(--theme_primary_hover_color, #0075eb); outline: 0; }
.dtd-input.is-error{ border-color: var(--common_red1_color, #ff5219); }

.dtd-btn{
  padding: var(--padding-y, 7px) var(--padding-x, 16px);
  font-size: var(--font-size, 14px);
  line-height: var(--line-height, 20px);
  border-radius: var(--common_border_radius_l);
}
.dtd-btn[disabled]{
  color: var(--common_level4_base_color, rgba(24,28,31,0.24));
  border-color: transparent;
  background: var(--common_overlay_area_color, rgba(132,139,153,0.1));
}
```

- 输入框高度官方是 **32px**，36px 是 lg 档、28px 是 sm 档——不要把 36px 当默认值。
- focus 描边用 `--theme_primary_hover_color`（桌面 fallback #0075eb），不是 `--theme_primary1_color`。
- error 态**只改描边不改背景**：官方 .dtd-input 的 error 规则里没有 background 声明。
- 按钮高度不是固定值，由 padding + line-height 撑出（约 34px），需要精确高度时用 lg/sm 档而不是改 height。

#### 钉钉移动端组件库 dingtalk-design-mobile@3.0.2（官方 npm 包）

本块数值取自官方 npm 包 es/list/style/index.css、es/button 样式与官方 dingdesign-site-demo 样式表。移动端与桌面端差异最大的是**按钮圆角**与**字号**。

| 项 | 值 | 说明 |
|---|---|---|
| 会话列表行高 | `min-height 48px（基础档）/ 56px（带 thumb 档）` | `.dtm-list-item{min-height:48px}` 与 `.dtm-list-item{min-height:56px;padding-left:16px}`，同一文件两处，均为官方明文 |
| 列表头像尺寸 | `28×28 / 40×40` | `.dtm-list-thumb .dtm-list-item-icon,img{height:28px;width:28px}`；`.dtm-list-thumb-brief …{height:40px;width:40px}` |
| 列表项内边距 | `16px 16px 16px 0` | `--list-item-padding`；small 档 14px 16px 14px 0；desktop 档 12px 12px 12px 0 |
| 列表项字号 | `17px / 24px（desktop 14px / 20px）` | `--list-item-font-size` / `--list-item-line-height` 官方明文，跨端由 desktop 变量切换 |
| 列表圆角 | `--common_border_radius_3xl 20px（desktop _2xl 16px）` | `--list-border-radius` 官方明文；`--list-item-border-radius` 为 1000px |
| 移动端按钮圆角 | `1000px（全圆角）` | `--button-border-radius: 1000px` 官方明文——**与桌面端 8px 差异极大**，跨端复用必须单独处理 |
| 移动端按钮内边距 | `small 4px 12px / middle 6px 16px / large 10px 24px` | `--button-padding-small / -middle / -large` 官方明文 |
| 移动端按钮行高 | `small 20px / middle 22px / large 24px` | `--button-line-height-small / -middle / -large` 官方明文 |
| 聊天气泡内边距 / 最大宽度 | `需人工复核` | 官方主题文件、移动/桌面组件库与 dingdesign-site-demo 均未声明气泡 padding 与 max-width，spec 标为推荐值 |
| 卡片内边距 | `需人工复核` | 官方未声明卡片 padding，spec 中 16px 为推荐值 |
| 移动端最小触控热区 | `需人工复核` | 官方组件库未公开移动端最小点击热区，需人工复核 |

```css
/* 移动端：官方 dtm-* 变量，全圆角按钮 + 17px 列表 */
.dtm-list-item{
  min-height: 48px;
  padding: var(--list-item-padding, 16px 16px 16px 0);
  font-size: var(--list-item-font-size, 17px);
  line-height: var(--list-item-line-height, 24px);
}
.dtm-list-thumb .dtm-list-item-icon{ width: 28px; height: 28px; }
.dtm-list-thumb-brief .dtm-list-item-icon{ width: 40px; height: 40px; }

.dtm-button{
  padding: var(--button-padding-middle, 6px 16px);
  line-height: var(--button-line-height-middle, 22px);
  border-radius: var(--button-border-radius, 1000px);   /* 全圆角 */
  background: var(--theme_primary1_color);
  color: var(--common_bg_z1_color);
}

/* 桌面端同一语义组件，圆角与字号都不同 */
.dtd-btn{ border-radius: var(--common_border_radius_l); }   /* 8px */
.dtd-list-item{
  font-size: var(--list-item-font-size-desktop, 14px);
  line-height: var(--list-item-line-height-desktop, 20px);
}
```

- 移动端按钮是 **1000px 全圆角**、桌面端是 **8px**——这是钉钉跨端差异最大的一处，共用类名会直接串味。
- 会话列表行高官方两档：基础 48px、带 thumb 56px；头像两档：28×28 与 40×40。
- 移动端列表字号 17px/24px，桌面端 14px/20px，由 `--list-item-*-desktop` 变量切换，不要在 PC 端写 17px 正文。
- 气泡 padding/max-width 与卡片 padding 官方未公开，实现时按实际客户端走查，spec 中的值为推荐值。

## 5. Layout Principles

钉钉的布局是「大量留白 + 居中定宽 + 列表优先」。官网首页实测：.baseModRoot 的 padding 为 0 64px、min-width 900px；.baseContainer 的 max-width 为 1200px；BannerV2--root 的 padding 为 120px 64px 28px（上方 120px 留白）；区块间距用 .Home--sectionGap 90px、.Home--sectionGap_120 120px、.Home--sectionGap_180 180px 三档；.content-py120 上下各 120px、.content-mt48 / mt88 / mt120 三个上边距档。官网顶栏 .Home--DDheader 高 60px，公告条 .Announcement--noticeContainer 高 62px。

客户端界面的布局由「列表」主导：会话列表、审批流、考勤、组织架构都是纵向列表，靠 1px 弱分割线 rgba(24,28,31,0.102) 分行、hover 用 rgba(126,134,142,0.12)、press 用 rgba(126,134,142,0.16)。IM 会话区背景 rgba(241,242,243,1) 与列表容器 rgba(255,255,255,1) 之间靠色差分层，而不是靠卡片投影。动效 token 也是官方给出的：--common_light_motion_duration 0.2s ease-out、--common_normal_motion_duration 0.24s cubic-bezier(0.8,0,0.68,0.92)、--common_hard_motion_duration 0.36s cubic-bezier(0.66,0,0.01,1)。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| radius-auto | `9.6px` | 自适应圆角（--common_border_radius_auto） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| section-gap-90 | `90px` | 官网常规区块间距（.Home--sectionGap margin-top:90px） | [来源](https://www.dingtalk.com/) |
| section-gap-120 | `120px` | 官网大区块间距（.Home--sectionGap_120 margin-top:120px）；Banner 上内边距 120px | [来源](https://www.dingtalk.com/) |
| section-gap-180 | `180px` | 官网超大区块间距（.Home--sectionGap_180 margin-top:180px） | [来源](https://www.dingtalk.com/) |
| content-py120 | `120px` | 官网内容区上下内边距（.content-py120 padding:120px 0） | [来源](https://www.dingtalk.com/) |
| container-pad | `0 64px` | 官网根容器左右内边距（.baseModRoot padding:0 64px）；Banner 为 120px 64px 28px | [来源](https://www.dingtalk.com/) |
| content-mt48 | `48px` | 官网内容上边距小档（.content-mt48 margin-top:48px） | [来源](https://www.dingtalk.com/) |
| content-mt88 | `88px` | 官网内容上边距中档（.content-mt88 margin-top:88px） | [来源](https://www.dingtalk.com/) |
| banner-actions-gap | `20px` | 官网 Banner 按钮组间距（.BannerV2--actions gap:20px，margin-top:40px） | [来源](https://www.dingtalk.com/) |
| web-mb52 | `52px` | 官网底部外边距（.mb52 margin-bottom:52px） | [来源](https://www.dingtalk.com/) |
| motion-light | `0.2s ease-out` | 轻动效（--common_light_motion_duration / _timing_function） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| motion-normal | `0.24s cubic-bezier(0.8,0,0.68,0.92)` | 常规动效（--common_normal_motion_duration / _timing_function） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| motion-hard | `0.36s cubic-bezier(0.66,0,0.01,1)` | 强动效（--common_hard_motion_duration / _timing_function） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| base | `需人工复核` | 间距基准网格：官方未声明 4px 或 8px 基准；官网用的是 20/48/52/64/88/90/120/180px 这组非规则值，需人工复核 | — |

### 栅格与容器

- 官网主内容 max-width 1200px 居中，根容器 padding 0 64px、min-width 900px（窄屏横向滚动）。
- 官网顶栏高 60px，公告条高 62px，Banner 上内边距 120px。
- 区块间距三档：90px（常规）/ 120px（大）/ 180px（超大）。
- 圆角八档按面积递增：4 / 6 / 8 / 12 / 16 / 20 / 24 / 34px + auto 9.6px。
- 列表优先：会话、审批、考勤、组织架构统一用 1px rgba(24,28,31,0.102) 分行 + hover 12% / press 16%。
- IM 会话区背景 rgba(241,242,243,1) 与列表容器 rgba(255,255,255,1) 靠色差分层，不靠投影。
- 官网产品卡片固定 960×606px，left:120px 定位在 1200px 容器内。

### 留白哲学

- 留白是钉钉的默认策略：区块间距 90~180px，Banner 上方 120px，远大于多数国内 B 端产品。
- 官方卡片设计原则第一条就是「默认用客户端背景，除非内容需要不要给最外层卡片设背景」——留白优先于容器。
- 层级优先用色差（#F2F2F6 / #FFFFFF / #FAFAFA）而不是投影；三档投影都很轻。
- 文字层级用同一个墨色 #181C1F 的 100% / 60% / 40% / 20%，不引入新的灰阶 hex。
- 列表区域保持紧凑（行高 56px 左右），把留白留给区块之间而不是行之间。

## 6. Depth & Elevation

钉钉的深度体系是「色差优先 + 极轻投影」。官方 dingtalk-x 主题只给三档投影：--common_box_shadow_s 0px 1px 4px rgba(0,0,0,0.16)、--common_box_shadow_m 0px 8px 24px rgba(0,0,0,0.16)、--common_box_shadow_l 0px 12px 32px rgba(0,0,0,0.24)。三档的 X 偏移恒为 0px，透明度只有 0.16 / 0.16 / 0.24——这是国内 B 端产品里偏轻的一组。官网首页实测的投影更轻：产品卡片 0 4.293px 32.196px rgba(0,0,0,0.1)、回到顶部按钮 0 19px 50px rgba(0,0,0,0.1)、千问入口 drop-shadow(0 12px 18px rgba(0,0,0,0.12))、黑色按钮 hover 0 10px 24px rgba(0,0,0,0.25)、公告条按钮 0 1px 4px rgba(0,0,0,0.2)。

在投影之外，钉钉用「同一墨色的透明度叠加」表达层级：--common_overlay_hover_color rgba(24,28,31,0.051)（5.1%）、--common_overlay_press_color rgba(24,28,31,0.102)（10.2%）、--common_line_light_color rgba(24,28,31,0.102)、--common_line_hard_color rgba(24,28,31,0.2)、--common_stamp_color rgba(24,28,31,0.051)。会话列表另有一套基于 #7E868E 的透明度：hover 12%、press 16%。遮罩 --common_overlay_color rgba(0,0,0,0.2)。深色模式下这一整套反转成白色透明度：hover rgba(255,255,255,0.0392)、press rgba(255,255,255,0.0588)、弱线 rgba(255,255,255,0.0588)、强线 rgba(255,255,255,0.0902)。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Level 0 页面背景 | `background:#F2F2F6（--common_bg_color）；深色 #111112` | 全站页面底色，与容器白形成色差 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| Level 1 容器 | `background:#FFFFFF（--common_fg_color / --common_bg_z1_color）；深色 #18191A` | 卡片、列表容器、Toolbar | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| Level 2 对话框 | `background:#FAFAFA（--color-background-dialog）；深色 #2C2D2E` | 对话框与次级容器 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| Level 3 悬浮表面 | `background:#FFFFFF（--color-background-surface-elevated）；深色 #353638` | 悬浮层、弹出面板 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| Level 4 阴影 S | `box-shadow:0px 1px 4px rgba(0,0,0,0.16)` | 轻量悬浮元素（--common_box_shadow_s） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| Level 5 阴影 M | `box-shadow:0px 8px 24px rgba(0,0,0,0.16)` | 下拉、气泡、选择器（--common_box_shadow_m） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| Level 6 阴影 L | `box-shadow:0px 12px 32px rgba(0,0,0,0.24)` | 全局提示、消息通知（--common_box_shadow_l） | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| Tooltip 层 | `background:#4D4D4D（--common_tips_bg_color / --popover_bg_color）；深色 #3A3A3A` | Tooltip 与气泡，反白文字 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 遮罩层 | `background:rgba(0,0,0,0.2)（--common_overlay_color）；深色 rgba(10,10,9,0.4)` | 页面遮罩 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |
| 透明度叠加层 | `hover rgba(24,28,31,0.051) / press rgba(24,28,31,0.102) / 弱线 0.102 / 强线 0.2` | 所有交互态与分割线的统一表达 | [来源](https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css) |

### 深色模式实现

钉钉的深色**不是推导值，而是官方一手值**：dingtalk-x 主题文件包含完整的 `:root[data-dingtalk-theme="dark"]` 块，spec 已核实 23 组配对。浅色与深色两版共用同一套 token 名，组件 CSS 一行不改即可换肤。**但端差异在深色下更大**：spec 已核实 pc.css 的深色块另有 98 个 token 与 index.css 不同——例如 pc.css 深色 `--common_bg_z1_color` 是 rgba(28,29,31,1)（#1C1D1F）而 index.css 是 #18191A，pc.css 深色 `--theme_primary1_color` 仍是 #007FFF 而 index.css 是 #578DE8。下面的 CSS 取移动/Web 端 index.css 的官方深色值；elev1 / elev2 的深色透明度是按官方深色遮罩 `--color-overlay-page-mask rgba(10,10,9,0.4)` 推导的，需人工复核。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`），端差异叠加 `:root[data-dingtalk-platform="pc"]`；官方主题本身用 `data-dingtalk-theme` 属性由 entry.js 写入

```css
/* 1. 浅色默认（dingtalk-x/index.css 移动/Web 端 :root 官方值） */

:root{ --common_level1_base_color: #181C1F; --common_level2_base_color: rgba(24,28,31,0.6); --common_level3_base_color: rgba(24,28,31,0.4); --common_level4_base_color: rgba(24,28,31,0.2); --common_bg_color: #F2F2F6; --common_bg_z1_color: #FFFFFF; --common_line_light_color: rgba(24,28,31,0.102); --common_line_hard_color: rgba(24,28,31,0.2); --common_overlay_hover_color: rgba(126,134,142,0.12); --common_overlay_press_color: rgba(126,134,142,0.16); --theme_primary1_color: #005FFF; --theme_primary_hover_color: #1F70FF; --theme_primary_press_color: #0052DB; --theme_primary3_color: #E6EFFF; --common_red1_color: #F2510C; --im_chat_message_bg_color: #C9E7FF; }

/* 2. 跟随系统深色（官方 :root[data-dingtalk-theme="dark"] 一手值） */

@media (prefers-color-scheme: dark){
:root:not([data-theme='light']){ --common_level1_base_color: #FFFFFF; --common_level2_base_color: rgba(255,255,255,0.502); --common_level3_base_color: rgba(255,255,255,0.4); --common_level4_base_color: rgba(255,255,255,0.2); --common_bg_color: #111112; --common_bg_z1_color: #18191A; --common_line_light_color: rgba(255,255,255,0.0588); --common_line_hard_color: rgba(255,255,255,0.0902); --common_overlay_hover_color: rgba(255,255,255,0.0588); --common_overlay_press_color: rgba(255,255,255,0.0902); --theme_primary1_color: #578DE8; --theme_primary_hover_color: #2E74EB; --theme_primary_press_color: #7BA5ED; --theme_primary3_color: #011840; --common_red1_color: #EA671F; --im_chat_message_bg_color: rgba(23,50,84,1); }

}

/* 3. 手动覆盖（优先级高于系统） */

:root[data-theme='light']{ --common_bg_color: #F2F2F6; --common_bg_z1_color: #FFFFFF; --common_level1_base_color: #181C1F; --theme_primary1_color: #005FFF; }

:root[data-theme='dark']{ --common_bg_color: #111112; --common_bg_z1_color: #18191A; --common_level1_base_color: #FFFFFF; --theme_primary1_color: #578DE8; }

/* 4. 端覆盖（官方无 @media，用属性选择器） */

:root[data-dingtalk-platform="pc"]{ --theme_primary1_color: #007FFF; /* pc.css 浅色 */ --common_level1_base_color: rgba(23,26,29,1); --common_bg_color: #EBEBEB; }

:root[data-dingtalk-platform="pc"][data-theme='dark']{ --theme_primary1_color: #007FFF; /* pc.css 深色仍为 #007FFF */ --common_bg_z1_color: rgba(28,29,31,1); }

/* 5. 组件只引用变量 */

body{ background: var(--common_bg_color); color: var(--common_level1_base_color); }

.dtd-card{ background: var(--common_bg_z1_color); border: 1px solid var(--common_line_light_color); }

.dtd-btn_primary{ background: var(--theme_primary1_color); color: #FFFFFF; }

.dtd-input{ background: var(--common_bg_z1_color); border-color: var(--common_line_hard_color); }

.dtm-list-item:hover{ background: var(--common_overlay_hover_color); }

.im-bubble_self{ background: var(--im_chat_message_bg_color); }

```

- **官方一手深色值**（dingtalk-x/index.css 的 `:root[data-dingtalk-theme="dark"]` 块，spec 已核实 23 组配对）：一级文字 #FFFFFF、二级 rgba(255,255,255,0.502)、三级 rgba(255,255,255,0.4)、禁用 rgba(255,255,255,0.2)、页面 #111112、容器 #18191A、悬浮 #353638、对话框 #2C2D2E、Tooltip #3A3A3A、主色 #578DE8、hover #2E74EB、press #7BA5ED、主题背景 #011840、输入框底 #29292A、分割线 rgba(255,255,255,0.0588)、hover rgba(255,255,255,0.0588)、press rgba(255,255,255,0.0902)、自己气泡 rgba(23,50,84,1)、会话区 rgba(17,18,19,1)、危险 #EA671F。
- **PC 端深色另有一套官方值**（pc.css 深色块，spec 已核实 98 个 token 与 index.css 不同）：一级文字 rgba(255,255,255,0.8)（index.css 深色是 #FFFFFF）、容器 rgba(28,29,31,1)（index.css 是 #18191A）、主色仍是 #007FFF（index.css 是 #578DE8）。
- **推导值（需人工复核）**：深色投影 elev1 `0px 1px 4px rgba(0,0,0,0.4)` 与 elev2 `0px 12px 32px rgba(0,0,0,0.48)` 是按官方深色遮罩 `--color-overlay-page-mask rgba(10,10,9,0.4)` 推导的，官方主题文件未直接给出投影 token 的深色值。
- 深色不是把浅色反相：浅色的墨色体系（#181C1F 的透明度）在深色下整体换成白墨（#FFFFFF 的透明度），档位数量与语义保持一一对应。
- 主色在深色下**换档而不换语义**：移动端 #005FFF → #578DE8（提亮以保证对比），但 PC 端深色仍是 #007FFF 不变。
- 深色下自己发的气泡从 #C9E7FF 换成 rgba(23,50,84,1)——浅蓝底变深蓝底，避免在近黑背景上出现过亮色块。
- 组件 CSS 一律引用 `var(--common_* / --theme_*)`，不出现字面 hex，这样换端与换主题都不需要第二份样式表。

## 7. Do's and Don'ts

### Do

- ✅ 文字层级用 #181C1F 的透明度：100% / 60% / 40% / 20%，不要引入 #666666 / #999999 这类独立灰阶。
- ✅ 分割线用 rgba(24,28,31,0.102)（弱）与 rgba(24,28,31,0.2)（强），不要用实色灰。
- ✅ 客户端风格界面用主题主色 #005FFF，hover #1F70FF、press #0052DB；官网品牌页用 #007FFF。
- ✅ 圆角按面积递增取用：4 / 6 / 8 / 12 / 16 / 20 / 24 / 34px 八档。
- ✅ 投影只用三档官方值，X 偏移恒为 0px：0px 1px 4px / 0px 8px 24px / 0px 12px 32px rgba(0,0,0,0.16~0.24)。
- ✅ 会话列表 hover 用 rgba(126,134,142,0.12)、press 用 rgba(126,134,142,0.16)。
- ✅ 自己的消息气泡用 #C9E7FF，对方用 #FFFFFF，群公告用 #FCEDD9 + 文字 #191F25。
- ✅ 状态色用官方三档：成功 #00BB55 / #5BD88F / #E1F8EA，警示 #FD9100 / #FFC26F / #FFF2E0，危险 #F2510C / #FF9C66 / #FFEDE3。
- ✅ PC 端正文 14px / 1.5，辅助说明 12px / 1.5，小号提示 10px / 1.6；标题行高 1.2~1.4。
- ✅ 卡片默认不设背景——官方设计原则明文「除非内容需要，不要给最外层卡片设背景」。
- ✅ 聚焦环用 outline:3px solid rgba(20,101,255,0.45) + outline-offset 3~4px。
- ✅ 深色模式直接用官方 dark 主题值：页面 #111112、容器 #18191A、悬浮 #353638、主色 #578DE8。

### Don't

- ❌ 不要把品牌蓝 #007FFF 与客户端主题蓝 #005FFF 混用——两者在官方文件中并存，必须先确定场景。
- ❌ 不要把文字灰阶写成 #666666 / #999999 / #CCCCCC——官方是 #181C1F 的 60% / 40% / 20% 透明度。
- ❌ 不要给最外层卡片设背景色——官方 JSON 卡片规范第一条设计原则就禁止这样做。
- ❌ 不要用 hover 8% / press 12% 这组透明度——那是飞书的规则，钉钉是 5.1% / 10.2%（通用）与 12% / 16%（会话列表）。
- ❌ 不要自造圆角——官方八档是 4 / 6 / 8 / 12 / 16 / 20 / 24 / 34px + auto 9.6px。
- ❌ 不要用彩色阴影或蓝色光晕——官方三档投影全是纯黑 rgba(0,0,0,·)。
- ❌ 不要把自己的消息气泡做成主题蓝 #005FFF——官方是浅蓝 #C9E7FF。
- ❌ 不要把危险色写成纯红 #FF0000 / #E53935——官方危险色是橙红 #F2510C。
- ❌ 不要在 PC 端用 17px 正文——17px 是移动端默认值，PC 端 body 是 14px。
- ❌ 不要把会话名称色 #7D8082 替换成通用二级文字 rgba(24,28,31,0.6)——它是官方独立 token。
- ❌ 不要给投影加 X 偏移——官方三档投影的 X 恒为 0px。
- ❌ 不要从官方 JSON 卡片规范里编造 hex——该文档明确「协议不固定色值」，色值只能取自 dingtalk-x 主题文件。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。所有 hex 均取自官方 dingtalk-x 主题文件或官方组件库明文。

#### PC 端与移动端主题主色不同，不要混用 #007FFF / #005FFF

官方 CDN 上 pc.css 的 `--theme_primary1_color` 是 #007FFF，index.css 是 #005FFF——spec 已核实这是「PC 端 vs 移动/Web 端」而非新旧版本。

**✅ 正确：**

```css
/* 组件只引用 token，端差异交给属性选择器 */
:root{ --theme_primary1_color: #005FFF; }
:root[data-dingtalk-platform="pc"]{ --theme_primary1_color: #007FFF; }

.dtd-btn_primary{
  background: var(--theme_primary1_color);
  color: var(--common_bg_z1_color);
}
.dtd-link{ color: var(--common_link_color); }
```

**❌ 错误：**

```css
/* 在一份样式里同时写死两个蓝，跨端必然串色 */
.dtd-btn_primary{ background: #005FFF; }
.dtd-btn_primary.is-pc{ background: #007FFF; }
.dtd-link{ color: #007FFF; }
```

**为什么：** 钉钉的端差异是 token 层的解析差异（官方主题文件无 @media，靠 `data-dingtalk-platform` 属性）。把两个 hex 写进组件 CSS，等于把端判断从主题层搬到组件层：一旦某个组件忘了加 `.is-pc` 分支，PC 端就会渲染成移动端的 #005FFF；而且 pc.css 有 96 个 token 与 index.css 不同，不止主色一项，写死必然顾此失彼。

#### 输入框 focus 描边是 --theme_primary_hover_color，不是 #005FFF

官方 dingtalk-design-desktop@3.0.0 明文：focus 时 `border-color: var(--theme_primary_hover_color, #0075eb)`。

**✅ 正确：**

```css
.dtd-input{
  height: 32px; padding: 4px 11px;
  border: 1px solid var(--common_line_hard_color, rgba(126,134,142,0.24));
  border-radius: 8px;
  background: var(--common_bg_z1_color);
}
.dtd-input:focus{
  border-color: var(--theme_primary_hover_color, #0075eb);
  outline: 0;
}
```

**❌ 错误：**

```css
.dtd-input{
  height: 36px; padding: 4px 11px;
  border: 1px solid rgba(24,28,31,0.2);
  border-radius: 8px;
}
.dtd-input:focus{
  border-color: #005FFF;   /* 误用主题主色 */
  box-shadow: 0 0 0 3px rgba(0,95,255,0.25);
}
```

**为什么：** 钉钉把 focus 态映射到 **hover token**（桌面 fallback #0075eb），而不是 primary1 #005FFF——这是官方组件库的明文约定。写成 #005FFF 会让 focus 与 hover 失去同一档语义，在 pc.css 下更是直接错色（PC 端 primary1 是 #007FFF，hover 是 #389BFF）。同时 focus 用的是描边换色而不是外发光，钉钉的投影体系里没有彩色光晕。

#### 输入框 error 态只改描边，官方不改背景

官方 .dtd-input 的 error 规则只声明 border-color，没有任何 background 声明；`#FFEDE3` 是危险色的第三档浅色，用于状态标记而非输入框底色。

**✅ 正确：**

```css
.dtd-input.is-error{
  border-color: var(--common_red1_color, #ff5219);
}
.dtd-input.is-error:focus{
  border-color: var(--common_red1_hover_color, #FF642B);
}
.dtd-field__error{
  color: var(--common_red1_color);
  font-size: var(--common_description_font_size);   /* 12px */
}
```

**❌ 错误：**

```css
.dtd-input.is-error{
  border-color: #F2510C;
  background: #FFEDE3;        /* 官方不改背景 */
  box-shadow: 0 0 0 3px rgba(242,81,12,0.2);
}
```

**为什么：** 钉钉的危险色是橙红 #F2510C 三档（#F2510C / #FF9C66 / #FFEDE3），第三档 #FFEDE3 是给「状态徽标、标签底色」用的浅色档，官方输入框 error 只换描边色。加背景会让输入框在表单里变成一块色块，破坏「蓝白留白」的气质；而且 PC 端 `--common_red1_color` 是 #FF5219、写死 #F2510C 在 PC 上就是错的。

#### JSON 卡片里不要硬编码 hex——官方明确「协议不固定色值」

官方 JSON 卡片设计规范明文：「实际色值与透明度由客户端按当前平台与主题解析，协议不固定色值」。

**✅ 正确：**

```css
/* 卡片只引用 token 语义名 + 客户端背景，色值由客户端解析 */
.dtd-card{
  background: var(--common_bg_z1_color);
  border-radius: var(--common_border_radius_xl);   /* 12px */
  border: 1px solid var(--common_line_light_color);
}
.dtd-card__title{ color: var(--common_level1_base_color); }
.dtd-card__meta{ color: var(--common_level2_base_color); }
.dtd-card.is-flat{ background: transparent; border-color: transparent; }
```

**❌ 错误：**

```css
.dtd-card{
  background: #FFFFFF;
  border-radius: 12px;
  border: 1px solid rgba(24,28,31,0.102);
}
.dtd-card__title{ color: #181C1F; }
.dtd-card__meta{ color: #666666; }
```

**为什么：** 钉钉卡片是**协议层**产物：JSON 卡片规范明确色值由客户端按当前平台与主题解析。硬编码 hex 意味着卡片在 PC 端（墨色 rgba(23,26,29)、主色 #007FFF）与移动端（墨色 #181C1F、主色 #005FFF）以及深色主题下都会失配——官方 dark 块的一级文字是 #FFFFFF、容器是 #18191A，写死 #181C1F 的卡片在深色下直接不可读。写死 #666666 更是违反「中性色全部是同一墨色的透明度」这条规则。

#### 文字层级用 #181C1F 的透明度，不用独立灰阶

官方 dingtalk-x 主题的中性色全部是同一个墨色 #181C1F 的不同透明度：100% / 60% / 40% / 20% / 5.1% / 10.2%。

**✅ 正确：**

```css
.dtd-cell__title{
  font-size: 14px; font-weight: 500;
  color: var(--common_level1_base_color);        /* #181C1F */
}
.dtd-cell__desc{
  font-size: 12px;
  color: var(--common_level2_base_color);        /* rgba(24,28,31,0.6) */
}
.dtd-cell__meta{
  font-size: 12px;
  color: var(--common_level3_base_color);        /* rgba(24,28,31,0.4) */
}
.dtd-cell__divider{ background: var(--common_line_light_color); }  /* rgba(24,28,31,0.102) */
```

**❌ 错误：**

```css
.dtd-cell__title{ color: #181C1F; }
.dtd-cell__desc{ color: #666666; }
.dtd-cell__meta{ color: #999999; }
.dtd-cell__divider{ background: #E5E5E5; }
```

**为什么：** 钉钉的层级不靠换颜色，靠换透明度——官网首页 #181C1F 出现 15 次，是全站出现最多的色值。换成 #666666 / #999999 / #E5E5E5 后，层级关系脱离 alpha 语义体系，深色模式下也没法整体换档（官方深色侧是 #FFFFFF / rgba(255,255,255,0.502) / rgba(255,255,255,0.4) / rgba(255,255,255,0.0588)）。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开（官方） | 需人工复核 | 需人工复核 | 官方 dingtalk-x 主题文件与官网 CSS 均未声明 @media 断点；官网仅有 @media screen and (max-width:1120px) 一条用于移动导航行。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css |
| 官网窄屏（实测） | ≤ 1120px | 官网唯一媒体查询：@media screen and (max-width:1120px) 切换 .dd-mobile-nav-row 移动导航（color:#181c1f） | 官网实测值；根容器 min-width:900px，窄于 900px 横向滚动 |
| PC 平台（官方 token） | data-dingtalk-platform="pc" | 字号整体放大：hypertitle 64px / supertitle 44px / largetitle 32px / h1 24px / h2 20px / body 14px / description 12px | 官方 dingtalk-x 主题用属性选择器而非媒体查询区分平台，这是钉钉的「平台响应」机制 |
| 默认（移动端） | 无 data-dingtalk-platform 属性 | 字号较小：hypertitle 28px / supertitle 28px / largetitle 24px / h1 20px / h2 18px / body 17px / description 14px | 官方 dingtalk-x 主题 :root 默认值 |

### 触控目标

- 官网实测的可点击元素尺寸：产品 Tab 高 40px、宽 76px；公告条按钮高 28px、padding 4px 12px；回到顶部按钮 44×44px；千问入口 44×44px。
- 回到顶部与千问入口的 44×44px 是官网最大的触控目标，可作为移动端最小触控尺寸参考。
- 官方未公开客户端的触控目标最小尺寸规范，需人工复核。
- 官网聚焦环 offset 为 3~4px，触控端建议保留以免点击态被裁切。

### 折叠策略

- 官网在 ≤1120px 时切换到移动导航行（.dd-mobile-nav-row）。
- 官网根容器 min-width:900px，窄于 900px 时横向滚动而不折叠。
- 官方 JSON 卡片规范建议用 CollapsiblePanel 承载推理或执行过程、用 variant:"reasoning" 收起执行细节——这是钉钉官方给出的内容折叠策略。
- 客户端的响应式折叠策略官方未在本次抓取范围内公开，需人工复核。

### 移动端字号

钉钉的字号是「平台双轨」而非「断点响应」：同一套 token 名在 data-dingtalk-platform="pc" 下解析为 PC 值（body 14px、description 12px、hypertitle 64px），无该属性时解析为移动端默认值（body 17px、description 14px、hypertitle 28px）。行高统一用倍数：标题 1.2、h1~h3 1.4、h4~h5/body/action/description/footnote 1.5、paragraph/tiny 1.6。

## 9. Agent Prompt Guide

### 速查色值表

```css
--brand-blue: #007FFF;   /* 品牌标准蓝（官网） */
--theme-primary: #005FFF;   /* 客户端主题主色 */
--theme-hover: #1F70FF;   /* 主题悬停色 */
--theme-press: #0052DB;   /* 主题按下色 */
--theme-light: #639EFE;   /* 浅主题色 */
--theme-bg: #E6EFFF;   /* 主题背景色 */
--level1: #181C1F;   /* 一级文字与图标 */
--level2: rgba(24,28,31,0.6);   /* 二级文字与图标 */
--level3: rgba(24,28,31,0.4);   /* 三级文字与图标 */
--level4: rgba(24,28,31,0.2);   /* 禁用文字与图标 */
--bg-page: #F2F2F6;   /* 页面背景 */
--bg-surface: #FFFFFF;   /* 容器表面 */
--line-light: rgba(24,28,31,0.102);   /* 弱分割线 */
--line-hard: rgba(24,28,31,0.2);   /* 强分割线与描边 */
--success: #00BB55;   /* 成功主色 */
--warning: #FD9100;   /* 警示主色 */
--danger: #F2510C;   /* 危险主色 */
--chat-bg: rgba(241,242,243,1);   /* IM 会话区背景 */
--msg-self: #C9E7FF;   /* 自己消息气泡 */
--tooltip-bg: #4D4D4D;   /* Tooltip 与气泡背景 */
```

### 速查字阶

- common_hypertitle / 64px / 需人工复核 / 1.2 —— PC 超大标题（默认 28px）
- common_supertitle / 44px / 需人工复核 / 1.2 —— PC 特大标题（默认 28px）
- common_largetitle / 32px / 需人工复核 / 1.2 —— PC 大标题（默认 24px）
- common_h1 / 24px / 需人工复核 / 1.4 —— PC 一级标题（默认 20px）
- common_h2 / 20px / 需人工复核 / 1.4 —— PC 二级标题（默认 18px）
- common_h3 / 18px / 需人工复核 / 1.4 —— 三级标题
- common_h4 / 16px / 需人工复核 / 1.5 —— 四级标题
- common_body / 14px / 需人工复核 / 1.5 —— PC 正文（移动端 17px）
- common_description / 12px / 需人工复核 / 1.5 —— PC 辅助说明（移动端 14px）
- common_tiny / 10px / 需人工复核 / 1.6 —— 小号提示

### 组件一行式

```css
/* 主按钮 */
height:36px;padding:0 16px;border-radius:8px;border:1px solid #005FFF;background:#005FFF;color:#FFFFFF;font-size:14px;line-height:1.5;font-weight:500
/* 主按钮 hover */
background:#1F70FF;border-color:#1F70FF
/* 主按钮 active */
background:#0052DB;border-color:#0052DB
/* 次按钮 */
height:36px;padding:0 16px;border-radius:8px;border:1px solid rgba(24,28,31,0.2);background:#FFFFFF;color:#181C1F;font-size:14px;font-weight:500
/* 聚焦环 */
outline:3px solid rgba(20,101,255,0.45);outline-offset:3px
/* 卡片 */
background:#FFFFFF;border-radius:12px;border:1px solid rgba(24,28,31,0.102);padding:16px
/* 卡片阴影 S */
box-shadow:0px 1px 4px rgba(0,0,0,0.16)
/* 卡片阴影 M */
box-shadow:0px 8px 24px rgba(0,0,0,0.16)
/* 会话列表项 */
display:flex;align-items:center;gap:12px;height:56px;padding:0 16px;background:rgba(255,255,255,1);border-bottom:1px solid rgba(24,28,31,0.102)
/* 列表 hover */
background:rgba(126,134,142,0.12)
/* 列表 press */
background:rgba(126,134,142,0.16)
/* 自己消息气泡 */
background:#C9E7FF;border-radius:12px;padding:10px 12px;font-size:14px;line-height:1.5;color:#181C1F
/* 对方消息气泡 */
background:rgba(255,255,255,1);border-radius:12px;padding:10px 12px;font-size:14px;line-height:1.5;color:#181C1F
/* 输入框 */
height:36px;padding:0 12px;border-radius:8px;border:1px solid rgba(24,28,31,0.2);background:#FFFFFF;font-size:14px;color:#181C1F
/* 输入框占位符 */
color:rgba(24,28,31,0.4)
/* 弱分割线 */
height:1px;background:rgba(24,28,31,0.102);border:0
/* Tooltip */
background:#4D4D4D;color:#FFFFFF;border-radius:6px;padding:6px 8px;font-size:12px;line-height:1.5
```

### 可直接复制的 Prompt

1. 做钉钉风格的主按钮：高 36px、padding 0 16px、border-radius:8px（--common_border_radius_l）、border:1px solid、font-size:14px（--common_action_text_style__font-size）、line-height:1.5、font-weight:500、font-family:PingFang SC,sans-serif、display:inline-flex + align-items:center + justify-content:center、cursor:pointer。默认 background:#005FFF + border-color:#005FFF + color:#FFFFFF；hover 换 #1F70FF（--theme_primary_hover_color）；active 换 #0052DB（--theme_primary_press_color）；focus-visible 用 outline:3px solid rgba(20,101,255,0.45) + outline-offset:3px（官网实测值，不要用 2px outline）。次按钮用 background:#FFFFFF（--button_secondary_bg_color）+ border:1px solid rgba(24,28,31,0.2)（--button_secondary_line_color）+ color:#181C1F，hover 加 rgba(24,28,31,0.051)、active 加 rgba(24,28,31,0.102)。注意品牌标准色 #007FFF 用于官网与品牌资产，客户端风格界面用 #005FFF，两者不要混用；官方未声明按钮 disabled 背景色，文字禁用色为 rgba(24,28,31,0.2)。
2. 实现钉钉的会话列表：容器 background:rgba(255,255,255,1)（--im_chat_list_bg_z1_color），每行高 56px、padding 0 16px、border-bottom:1px solid rgba(24,28,31,0.102)、display:flex + align-items:center + gap:12px。hover 背景 rgba(126,134,142,0.12)，press 背景 rgba(126,134,142,0.16)（这两档透明度差是官方给的，不要改成 8%/12%，那是飞书的规则）。名称用 16px / 1.5 / #181C1F，摘要与时间用 12px / 1.5 / #7D8082（--im_chat_name_text_color，官方独立 token，不要换成通用二级文字 rgba(24,28,31,0.6)）。置顶标签用 background:rgba(45,132,250,0.24)、border-radius:4px、font-size:10px。头像 40×40px、圆角 6px。会话侧栏背景用 rgba(235,235,235,1)（--im_chat_sidebar_bg_color）。
3. 做钉钉的 IM 消息气泡：会话区背景 rgba(241,242,243,1)，气泡圆角 12px（--common_border_radius_xl）、padding 10px 12px、font-size:14px、line-height:1.5、color:#181C1F、max-width:60%。自己发的气泡 background:#C9E7FF、按压 #BFDDF5；对方气泡 background:rgba(255,255,255,1)、按压 #E7E9EE；群公告气泡 background:#FCEDD9、文字 #191F25、按压 #E8DAC7。注意自己的气泡是浅蓝 #C9E7FF 不是主题蓝 #005FFF——钉钉用浅色气泡区分归属，不用饱和色。深色模式下自己气泡换成 rgba(23,50,84,1)、对方气泡换成 rgba(32,35,40,1)、会话区换成 rgba(17,18,19,1)，都是官方 dark 主题值。
4. 实现钉钉的文字层级与分割线：全部从同一个墨色 #181C1F 派生透明度，不要引入独立灰阶 hex。一级文字与图标 #181C1F，二级 rgba(24,28,31,0.6)，三级 rgba(24,28,31,0.4)，禁用 rgba(24,28,31,0.2)，水印 rgba(24,28,31,0.051)。弱分割线 rgba(24,28,31,0.102)，强分割线与元素描边 rgba(24,28,31,0.2)。页面背景 #F2F2F6，容器 #FFFFFF，对话框 #FAFAFA，Tooltip #4D4D4D。PC 端正文 14px / 1.5、辅助说明 12px / 1.5、小号提示 10px / 1.6。
5. 做钉钉的卡片与投影：卡片默认不设背景——官方设计原则明文「除非内容需要，不要给最外层卡片设背景，局部区域可用背景建立层次」。需要容器时用 background:#FFFFFF + border-radius:12px + border:1px solid rgba(24,28,31,0.102) + padding:16px；局部区域用 background:#F2F2F6 + border-radius:8px + padding:12px。投影只用官方三档且 X 恒为 0px：S 是 box-shadow:0px 1px 4px rgba(0,0,0,0.16)，M 是 0px 8px 24px rgba(0,0,0,0.16)，L 是 0px 12px 32px rgba(0,0,0,0.24)。圆角按面积从 4/6/8/12/16/20/24/34px 八档里取。

### 需人工复核项

- 品牌蓝 #007FFF —— 已核实。官网内联 CSS 实测（.text-[#007fff]{color:#007fff}、.border-[#007fff7a]{border-color:#007fff7a}）。dingtalk-x 主题文件中 --im_chat_common_blue1_color 为 rgba(0,127,255,1)。**本次新增：PC 端主题文件 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css 的 --theme_primary1_color 同样为 rgba(0,127,255,1)，即 #007FFF 是 PC 端主题主色。** 来源：https://www.dingtalk.com/ 、 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 、 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css
- 客户端主题主色 #005FFF 与状态档（hover #1F70FF / press #0052DB / 浅主题 #639EFE / 硬浅 #C2D7FF / 主题背景 #E6EFFF / 链接按下 #0045B8）—— 已核实。官方 dingtalk-x/index.css 明文（--theme_primary1_color / _hover_color / _press_color / theme_primary2_color / theme_primary2hard_color / theme_primary3_color / common_link_press_color）。**本次新增结论：#007FFF 与 #005FFF 不是新旧版本关系，而是「PC 端主题主色 vs 移动/Web 端主题主色」——index.css（默认 :root）为 #005FFF，pc.css 为 #007FFF，原生构建 https://g.alicdn.com/dingding/dingtalk-theme/build/dingtalk-x/native/1646656944964/index.css 为 #005FFF。** 来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 、 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css 、 https://g.alicdn.com/dingding/dingtalk-theme/build/dingtalk-x/native/1646656944964/index.css
- PC 端主题覆盖（本次新增核实）—— 官方 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css 的 :root 块有 96 个 token 与 index.css 不同：--common_level1_base_color rgba(23,26,29,1)（index 为 #181C1F）、--common_level4_base_color rgba(23,26,29,0.24)（index 为 0.2）、--common_bg_color #EBEBEB（index 为 #F2F2F6）、--common_line_hard_color rgba(126,134,142,0.24)（index 为 rgba(24,28,31,0.2)）、--theme_danger1_color rgba(255,82,25,1)（index 为 #F2510C）、深色 --common_bg_z1_color rgba(28,29,31,1)（index 为 #18191A）、深色 --theme_primary1_color rgba(0,127,255,1)（index 为 #578DE8）。**因此本文档所有色值需注明取自哪个端的主题文件。** 来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css
- 中性色全部为 #181C1F 的透明度（一级 #181C1F / 二级 rgba(24,28,31,0.6) / 三级 rgba(24,28,31,0.4) / 禁用 rgba(24,28,31,0.2) / 水印 rgba(24,28,31,0.051) / 弱线 rgba(24,28,31,0.102) / 强线 rgba(24,28,31,0.2)）—— 已核实（移动/Web 端）。官方 dingtalk-x/index.css 明文（--common_level1~4_base_color / _stamp_color / _line_light_color / _line_hard_color）。官网 HTML 中 #181C1F 出现 15 次。PC 端同组 token 基于 rgba(23,26,29)。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 与 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css
- 背景与表面（页面 #F2F2F6 / 容器 #FFFFFF / 对话框 #FAFAFA / 悬浮 #FFFFFF / Tooltip #4D4D4D / 前景按压 #F6F6F6 / Tab 背景 #EEF0F4 / 遮罩 rgba(0,0,0,0.2) / 文字选中 rgba(0,127,255,0.2) / 顶栏蓝 #0076F6 / 次按钮背景 #FFFFFF + 描边 rgba(24,28,31,0.2)）—— 已核实（移动/Web 端）。官方 dingtalk-x 主题文件明文；PC 端 --common_bg_color 为 #EBEBEB。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 与 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css
- 状态色三档（成功 #00BB55 / #5BD88F / #E1F8EA；警示 #FD9100 / #FFC26F / #FFF2E0；危险 #F2510C / #FF9C66 / #FFEDE3，危险 hover #FF6714、press #C14400；黄 #FDBD00 / #FFDB6F / #FDF8DC；紫 #B421FD / #D582FF / #F6E4FF；水蓝 #0084AD / #00C3FF / #E2F1F5）—— 已核实（移动/Web 端）。**注意危险色是橙红 #F2510C 而非纯红；PC 端 --theme_danger1_color 为 rgba(255,82,25,1)（#FF5219），与移动端不同。** 来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 与 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css
- IM 会话列表与消息气泡全部色值（会话区 rgba(241,242,243,1) / 列表容器 rgba(255,255,255,1) / hover rgba(126,134,142,0.12) / press rgba(126,134,142,0.16) / 名称 #7D8082 / 自己气泡 #C9E7FF 按压 #BFDDF5 / 对方气泡 rgba(255,255,255,1) 按压 #E7E9EE 与 #F6F6F6 / 群公告 #FCEDD9 按压 #E8DAC7 文字 #191F25 / 侧栏 rgba(235,235,235,1) / 置顶标签 rgba(45,132,250,0.24) / @提及 rgba(255,255,255,1)）—— 已核实。官方 dingtalk-x 主题文件明文。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css
- 深色模式全部 23 组配对 —— 已核实，官方一手深色值，非推导。dingtalk-x 主题文件包含完整的 :root[data-dingtalk-theme="dark"] 块：一级文字 #FFFFFF / 二级 rgba(255,255,255,0.502) / 三级 rgba(255,255,255,0.4) / 禁用 rgba(255,255,255,0.2) / 页面 #111112 / 容器 #18191A / 悬浮 #353638 / 对话框 #2C2D2E / Tooltip #3A3A3A / 主色 #578DE8 / hover #2E74EB / press #7BA5ED / 主题背景 #011840 / 弱线 rgba(255,255,255,0.0588) / 强线 rgba(255,255,255,0.0902) / 成功 #22C869 / 警示 #E39D3E / 危险 #EA671F / 自己气泡 rgba(23,50,84,1) / 会话区 rgba(17,18,19,1)。另有 :root[data-dingtalk-theme="white"] 白色主题块。PC 端深色块另有 98 个 token 不同。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 与 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css
- 圆角八档（--common_border_radius_s 4px / _m 6px / _l 8px / _xl 12px / _2xl 16px / _3xl 20px / _4xl 24px / _5xl 34px / _auto 9.6px）—— 已核实。官方 dingtalk-x 主题文件明文，PC 平台块与默认块数值一致。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css
- 投影三档（--common_box_shadow_s 0px 1px 4px rgba(0,0,0,0.16) / _m 0px 8px 24px rgba(0,0,0,0.16) / _l 0px 12px 32px rgba(0,0,0,0.24)）—— 已核实。官方 dingtalk-x 主题文件明文，X 偏移恒为 0px。官网实测另有 0 4.293px 32.196px rgba(0,0,0,0.1)（产品卡片）、0 19px 50px rgba(0,0,0,0.1)（回到顶部）、drop-shadow(0 12px 18px rgba(0,0,0,0.12))（千问入口）、0 10px 24px rgba(0,0,0,0.25)（黑色按钮 hover）、0 1px 4px rgba(0,0,0,0.2)（滑块）。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 与 https://www.dingtalk.com/
- 字号与行高全部 16 级 token —— 已核实。官方 dingtalk-x/index.css 明文，含 :root 默认块与 :root[data-dingtalk-platform="pc"] 覆盖块；**本次新增：PC 端主题文件 pc.css 的字号体系与 index.css 的 pc 平台块一致（hypertitle 64px / supertitle 44px / largetitle 32px / h1 24px / h2 20px / h3 18px / h4 16px / h5 15px / body 14px / paragraph 14px / action 14px / subhead 15px / description 12px / footnote 12px / tiny 10px；行高 1.2 / 1.4 / 1.5 / 1.6）。字重官方 dingtalk-x 主题未声明，本文档 scale 中 weight 全部标为「需人工复核」。** 来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 与 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css
- 动效 token（--common_light_motion_duration 0.2s ease-out / --common_normal_motion_duration 0.24s cubic-bezier(0.8,0,0.68,0.92) / --common_hard_motion_duration 0.36s cubic-bezier(0.66,0,0.01,1)）—— 已核实。官方 dingtalk-x 主题文件明文。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css
- 字体族 —— 官网内联 CSS 实测三个声明：font-family:PingFang SC,sans-serif（公告条 .Announcement--noticeText）、.font-[PingFangSC-Medium]{font-family:PingFangSC-Medium}、.font-[PingFangSC-Regular]{font-family:PingFangSC-Regular}。官方未公开跨平台完整字体回落栈，本文档 stack 中的 Microsoft YaHei 为按系统惯例补的推荐值，Windows 端实际字体族需人工复核。dingtalk-x 主题文件不含字体族 token。来源：https://www.dingtalk.com/
- 输入框的高度与圆角、focus 描边、error 描边 —— **已核实，本次更正**。官方组件库 dingtalk-design-desktop@3.0.0 的 es/input/style/index.css 明文：.dtd-input{height:32px;padding:4px 11px;border:1px solid var(--common_line_hard_color, rgba(126,134,142,0.24));border-radius:8px;font-size:14px;line-height:1.5715}；.dtd-input-lg{height:36px}；.dtd-input-sm{height:28px}；focus 时 border-color:var(--theme_primary_hover_color, #0075eb)；error 时 border-color:var(--common_red1_color, #ff5219)，error+focus 时 var(--common_red1_hover_color, #FF642B)；warning focus 时 #ffc53d；textarea min-height:32px。**此前文档的「高度 36px 为推导值」已更正为官方 32px（36px 是 lg 档）；「focus 描边 #005FFF」已更正为 --theme_primary_hover_color；「error 背景 #FFEDE3」官方不改背景，已移除。** 来源：https://registry.npmjs.org/dingtalk-design-desktop/-/dingtalk-design-desktop-3.0.0.tgz（包内 package/es/input/style/index.css）
- 按钮高度与 disabled 态背景 —— **已核实，本次更正**。官方 dingtalk-design-desktop@3.0.0 的 es/button/style/index.css 明文：.dtd-btn{padding:var(--padding-y,7px) var(--padding-x,16px);font-size:var(--font-size,14px);line-height:var(--line-height,20px)}（默认高度约 34px）；.dtd-btn-lg{padding 8px 20px;line-height 24px}；.dtd-btn-sm{padding 4px 12px}；.dtd-btn-circle{min-width:32px}（lg 36px / sm 28px）；**disabled 明文：.dtd-btn[disabled]{color:var(--common_level4_base_color, rgba(24,28,31,0.24));border-color:transparent;background:var(--common_overlay_area_color, rgba(132,139,153,0.1))}**。移动端 dingtalk-design-mobile@3.0.2 的 .dtm-button：--button-padding-small 4px 12px / middle 6px 16px / large 10px 24px，--button-line-height-small 20px / middle 22px / large 24px，--button-border-radius 1000px（**移动端按钮是全圆角**）。此前文档的「按钮高度 36px 与 disabled 态背景为推荐值/推导值」已更正。来源：https://registry.npmjs.org/dingtalk-design-desktop/-/dingtalk-design-desktop-3.0.0.tgz 与 https://registry.npmjs.org/dingtalk-design-mobile/-/dingtalk-design-mobile-3.0.2.tgz
- 会话列表行高与头像尺寸 —— **已核实，本次更正**。官方 dingtalk-design-mobile@3.0.2 的 es/list/style/index.css 与 dingdesign-site-demo 样式表明文：.dtm-list-item{min-height:48px} 与 .dtm-list-item{min-height:56px;padding-left:16px}（同一文件两处，48px 为基础档、56px 为带 thumb 档）；.dtm-list-thumb .dtm-list-item-icon / .dtm-list-thumb-img{height:28px;width:28px}；.dtm-list-thumb-brief .dtm-list-item-icon / img{height:40px;width:40px}；--list-item-padding:16px 16px 16px 0 / small 14px 16px 14px 0 / desktop 12px 12px 12px 0；--list-item-font-size 17px（desktop 14px）、--list-item-line-height 24px（desktop 20px）；--list-border-radius var(--common_border_radius_3xl,20px)（desktop _2xl 16px）；--list-item-border-radius 1000px。**此前文档的「行高 56px、头像 40×40px 为推荐值」已更正为官方值。** 来源：https://registry.npmjs.org/dingtalk-design-mobile/-/dingtalk-design-mobile-3.0.2.tgz 与 https://g.alicdn.com/dingding/dingdesign-site-demo/0.2.0/index/index.css
- 气泡 padding 10px 12px 与 max-width 60%、卡片 padding 16px —— **仍为推荐值，需人工复核**。官方 dingtalk-x 主题文件、dingtalk-design-mobile/desktop 组件库与 dingdesign-site-demo 样式表均未声明聊天气泡的内边距与最大宽度，也未声明卡片 padding。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 、 https://registry.npmjs.org/dingtalk-design-mobile/-/dingtalk-design-mobile-3.0.2.tgz 、 https://registry.npmjs.org/dingtalk-design-desktop/-/dingtalk-design-desktop-3.0.0.tgz
- 会话列表选中态背景 —— 官方未为会话列表声明选中态；本文档引用通用选中 token --common_select_bg_color rgba(126,134,142,0.16) 与 --common_text_selected_bg_color rgba(0,127,255,0.2) 作为参考，需人工复核。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css
- 响应式断点 —— 官方 dingtalk-x 主题文件未声明任何 @media 媒体查询，改用 :root[data-dingtalk-platform="pc"] 属性选择器做平台区分。官网 CSS 仅有 @media screen and (max-width:1120px) 一条（切换 .dd-mobile-nav-row 移动导航行）。dingdesign-site-demo 样式表只含 @media (any-hover:hover) 与 @media (min-resolution:2dppx) 两条，无宽度断点。**本文档 breakpoints 中的 PC / 默认两条是「平台 token 覆盖」而非真正的断点，已明确标注；客户端的响应式折叠策略需人工复核。** 来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 、 https://www.dingtalk.com/ 、 https://g.alicdn.com/dingding/dingdesign-site-demo/0.2.0/index/index.css
- dingtalk-x 主题文件的来源性质 —— **本次给出明确结论**。① 该文件托管在阿里 CDN 的 dingding/dingtalk-theme/dingtalk-x 路径下，**由钉钉官网 n.dingtalk.com 的 dingdesign-site-demo 页面直接 <link> 引用**（本次实际抓取该页面 HTML 确认：`https://n.dingtalk.com/dingding/dingdesign-site-demo/index/index.html?themeMode=light&themeKey=dingtalk-x` 的 head 中有 `<link href="//g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css" rel="stylesheet">`），属于钉钉官方前端资源，非第三方。② 同目录下的 entry.js 是官方主题加载脚本，明文调用 `dingtalk.platform.getCurrentTheme()` 读取**客户端当前主题**并写入 `data-dingtalk-theme` 属性，同时按 UA 写入 `data-dingtalk-platform`。③ 同 CDN 上存在三份同源主题文件：index.css（默认/移动 Web，theme_primary1 #005FFF）、pc.css（PC 端，theme_primary1 #007FFF）、build/dingtalk-x/native/1646656944964/index.css（原生端，theme_primary1 #005FFF）。**结论：dingtalk-x 不是设计站 demo 用的预览主题，而是钉钉客户端主题 token 的官方实现文件——entry.js 通过 dingtalk.platform.getCurrentTheme() 与客户端主题状态直接联动，pc.css / native 构建的存在也证明它按端分发。** 但它不是 open.dingtalk.com 文档站上的正式设计规范文档，引用时须说明「取自钉钉官方客户端主题 token 文件（移动/Web 端 index.css）」，且需注明端差异。来源：https://n.dingtalk.com/dingding/dingdesign-site-demo/index/index.html?themeMode=light&themeKey=dingtalk-x 、 https://g.alicdn.com/dingding/dingtalk-theme/entry.js 、 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 、 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css 、 https://g.alicdn.com/dingding/dingtalk-theme/build/dingtalk-x/native/1646656944964/index.css
- 官方 OpenUI 基础规范定义页（dingtalk_blue_color / dingtalk_line_hard_color / dingtalk_background_color / dingtalk_foreground_color / dingtalk_text_level1~4_color 等资源 ID）—— 官方文档本次实际抓取（HTTP 200），但其「参考色」列为图片渲染，未能提取 hex。**该页另给出数值规范（Dimension）三个资源 ID：dingtalk_page_padding_left / dingtalk_page_padding_right / dingtalk_line_height，同样未给具体数值。** 因此该页只用于确认 token 语义命名，色值与尺寸均未从中取值，需人工复核。来源：https://open.dingtalk.com/document/development/basic-specification-definition.md
- 官方设计规范页 —— 本次实际抓取（HTTP 200），该页把互动卡片 / 吊顶卡片 / 工作台卡片 / 个人 Profile 卡片的规范全部指向 https://ding.design/#/cate/1/page/785 等页面并提供设计资源下载入口。**ding.design 为前端渲染站点，本次抓取其 HTML 只得到 2857 字节的空壳（仅 root div 与脚本），正文未能取得；因此 ding.design 上的组件尺寸规范本次未能核实。** 来源：https://open.dingtalk.com/document/development/design-specification.md 与 https://ding.design/
- 官方 JSON 卡片设计规范明确「实际色值与透明度由客户端按当前平台与主题解析，协议不固定色值」—— 本文档严格遵守该约束：JSON 卡片规范只用于引用 token 语义（如 common_level1_base_color、theme_primary1_color、common_line_light_color）与图标名（Search_L_outlined / Check_L_outlined / More_L_outlined 等），所有 hex 全部取自 dingtalk-x 主题文件，未从卡片规范中编造任何色值。来源：https://open.dingtalk.com/document/development/json-card-design-specification.md
- 官方 JSON 卡片规范的设计原则（默认用客户端背景 / 生成中要有状态 / 执行细节收起来）与内容区块规划（header / hero / facts / summary / metrics / data / list / timeline / attachments / form / actions / details / progress / terminal-status 十四类）—— 官方文档明文，本文档 components 与 layout 中引用。来源：https://open.dingtalk.com/document/development/json-card-design-specification.md
- 官网首页中性色与按钮（副标题 #4C5157 18px/400/26px、三级 #6E7286 14px/16px、浅灰 #E5E5E7、浅灰底 #F4F4F6、分页点 #D8D8DC、黑色按钮 #040000 + 描边 #000 + 文字 #17181C、白色按钮 hover 背景 #F4F4F6、聚焦环 rgba(20,101,255,0.45)、公告按钮深绿 #00672F、千问环亮绿 #41D87E）—— 官网内联 CSS 实测。来源：https://www.dingtalk.com/
- 官网布局数值（.baseModRoot padding:0 64px + min-width:900px、.baseContainer max-width:1200px、BannerV2--root padding:120px 64px 28px、.Home--sectionGap 90px / _120 120px / _180 180px、.content-py120 padding:120px 0、.content-mt48 / mt88 / mt120、.mb52 margin-bottom:52px、.Home--DDheader height:60px、.Announcement--noticeContainer height:62px、.BannerV2--actions gap:20px + margin-top:40px、产品卡片 960×606px + left:120px）—— 官网内联 CSS 实测。**官方未声明 4px 或 8px 间距基准网格，官网用的是 20/48/52/64/88/90/120/180px 这组非规则值，间距基准需人工复核。** 来源：https://www.dingtalk.com/
- 官网可点击元素尺寸（产品 Tab 高 40px 宽 76px padding 0 8px 激活态高 26px 字号 14px 字重 500、公告条按钮高 28px padding 4px 12px 字号 13px、回到顶部 44×44px、千问入口 44×44px、关闭按钮区 32×32px 内含 20×20px、公告头像 32×32px、ConfigButton 高 56px min-width 139px 字号 15px 字重 500 line-height 23px padding 4px 10px border-radius 200px）—— 官网内联 CSS 实测。**客户端的触控目标最小尺寸官方未公开，需人工复核。** 来源：https://www.dingtalk.com/
- preview.light 的 primary_hover / primary_active（#1F70FF / #0052DB）与 primary_tint（#E6EFFF）、fill 系列（#F2F2F6 / rgba(24,28,31,0.051) / rgba(24,28,31,0.102)）、elev1 / elev2（0px 1px 4px rgba(0,0,0,0.16) / 0px 8px 24px rgba(0,0,0,0.16)）—— 全部为官方 dingtalk-x 主题一手值（移动/Web 端），非推导。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css
- preview.dark 全部 17 个键 —— 全部为官方 dingtalk-x 主题 dark 块一手值：bg #111112 / surface #18191A / text #FFFFFF / text2 rgba(255,255,255,0.502) / text3 rgba(255,255,255,0.4) / line rgba(255,255,255,0.0588) / fill rgba(255,255,255,0.0392) / fill_hover rgba(255,255,255,0.0588) / fill_active rgba(255,255,255,0.0902) / primary #578DE8 / primary_hover #2E74EB / primary_active #7BA5ED / on_primary #FFFFFF / primary_tint #011840 / input_bg #29292A / elev1 0px 1px 4px rgba(0,0,0,0.4) / elev2 0px 12px 32px rgba(0,0,0,0.48)。其中 elev1 / elev2 的深色透明度为按官方深色遮罩 --color-overlay-page-mask rgba(10,10,9,0.4) 推导，需人工复核。来源：https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css
- 预览页 metrics（btn_h 34px / btn_pad 7px 16px / btn_fs 14px / btn_fw 500 / r_btn 8px / r_card 12px / r_inp 8px / inp_h 32px / inp_fs 14px / inp_pad 11px / nav_h 60px / tab_h 40px / tab_fs 12px / gap 16px / card_pad 16px）—— btn_h 34px 与 btn_pad 7px 16px 取自官方 dingtalk-design-desktop .dtd-btn 硬编码；inp_h 32px 与 inp_pad 11px 取自官方 .dtd-input；r_btn / r_inp 8px 取自 --common_border_radius_l 与 input 硬编码；r_card 12px 取自 --common_border_radius_xl；btn_fs 14px 取自 --common_action_text_style；nav_h 60px 与 tab_h 40px / tab_fs 12px 为官网实测；**gap 16px 与 card_pad 16px 仍为推荐值，需人工复核。** 来源：https://registry.npmjs.org/dingtalk-design-desktop/-/dingtalk-design-desktop-3.0.0.tgz 、 https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css 、 https://www.dingtalk.com/

### 来源

- https://www.dingtalk.com/
- https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/index.css
- https://g.alicdn.com/dingding/dingtalk-theme/dingtalk-x/pc.css
- https://g.alicdn.com/dingding/dingtalk-theme/build/dingtalk-x/native/1646656944964/index.css
- https://g.alicdn.com/dingding/dingtalk-theme/entry.js
- https://n.dingtalk.com/dingding/dingdesign-site-demo/index/index.html?themeMode=light&themeKey=dingtalk-x
- https://g.alicdn.com/dingding/dingdesign-site-demo/0.2.0/index/index.css
- https://registry.npmjs.org/dingtalk-design-desktop/-/dingtalk-design-desktop-3.0.0.tgz
- https://registry.npmjs.org/dingtalk-design-mobile/-/dingtalk-design-mobile-3.0.2.tgz
- https://registry.npmjs.org/dingtalk-design-desktop
- https://registry.npmjs.org/dingtalk-design-mobile
- https://open.dingtalk.com/document/development/json-card-design-specification.md
- https://open.dingtalk.com/document/development/basic-specification-definition.md
- https://open.dingtalk.com/document/development/design-specification.md
- https://open.dingtalk.com/document/dingstart/webapp-front-end-components-ding-design
- https://ding.design/
