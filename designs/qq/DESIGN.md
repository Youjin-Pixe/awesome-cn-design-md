# QQ DESIGN.md

> 天蓝主色配圆润胶囊的年轻化社交界面

> 目录：`designs/qq/` · 分类：社交与通讯

## 1. Visual Theme & Atmosphere

QQ 的气质是「年轻化 + 圆润 + 天蓝」。品牌色板来自 qq.design 官方品牌颜色规范页的色板图，本次用 read_image 工具实际查看 2402×2168 原始 PNG 并逐值读取图上标注的 RGB 后转 HEX：QQ蓝 R30/G186/B252 = #1EBAFC（PANTONE 2191 C，主色）、QQ黄 R249/G174/B8 = #F9AE08（PANTONE 1235 C，标志色1）、QQ红 R232/G28/B39 = #EA1C26（PANTONE 199 C，标志色2）、QQ黑 R0/G0/B0 = #000000（PANTONE BLACK C，标志色3）、QQ灰1 R173/G173/B173 = #ADADAD（PANTONE Cool Gray 5C，辅色1）、QQ灰2 R214/G214/B214 = #D6D6D6（PANTONE Cool Gray 2C，辅色2）。这六色是品牌资产色，其中 QQ 蓝的饱和度与明度都很高（HSL 约 193° / 97% / 55%），是典型的「年轻化」高饱和天蓝，与腾讯蓝 #0052D9 的沉稳中后台气质形成鲜明对比。

界面级 token 大量来自腾讯 TDesign 官方仓库（QQ 系界面同源）。TDesign 的品牌色与 QQ 品牌蓝不同：--td-brand-color 是 #0052D9（腾讯蓝，brand-color-7），hover #366EF4（brand-color-6）、active #003CAB（brand-color-8）、focus #D9E1FF（brand-color-2）、disabled #B5C7FF（brand-color-3）、浅选中 #F2F3FF（brand-color-1）。功能色为错误 #D54941、告警 #E37318、成功 #2BA471，各自带 hover / active / light 三档（错误 hover #F6685D / active #AD352F / light #FFF0ED，告警 hover #FA9550 / active #BE5A00 / light #FFF1E9，成功 hover #56C08D / active #008858 / light #E3F9E9）。文字用「黑色 + 透明度」而不是灰阶 hex：--td-text-color-primary rgba(0,0,0,90%)、secondary rgba(0,0,0,60%)、placeholder rgba(0,0,0,40%)、disabled rgba(0,0,0,26%)、watermark rgba(0,0,0,10%)。背景 --td-bg-color-page #EEEEEE、容器 #FFFFFF、次级容器 #F3F3F3、分割线 --td-border-level-1-color #E8E8E8、边框 --td-border-level-2-color #DDDDDD，底下还有 --td-gray-color-1 到 -14 共 14 级灰阶（#F3F3F3 到 #181818）。这套 token 是腾讯通用设计系统，**不等同于 QQ 客户端实测**。

形态语言是「圆润」。TDesign 官方圆角 token 共七档：--td-radius-small 2px、default 3px、medium 6px、large 9px、extraLarge 12px、round 999px、circle 50%。与飞书（4/6/8/10px）、钉钉（4/6/8/12/16/20/24/34px）相比，TDesign 的默认圆角更小（3px）但额外提供 9px 与 999px 两档——这意味着 QQ 系界面可以做出「小圆角控件 + 大圆角胶囊」的反差：按钮与输入框用 3px 的方控件，标签、头像、胶囊按钮、胶囊 Tab 用 999px 与 50%。间距 token 走 2px 起步的密集刻度：--td-size-1 2px 到 --td-size-16 72px，共 16 档；组件高度 --td-comp-size-xxxs 16px 到 --td-comp-size-xxxxxl 72px 共 11 档；组件左右内边距 7 档（2/4/8/12/16/24/32px）；组件间距 9 档；弹出层边距 5 档。这套刻度允许 2px 级的微调，而不是强制 4/8px 网格。

字阶是「标题 600 字重 + 正文 400 字重」的两档制。TDesign 官方 font token 共 19 级：display-large 64px/72px、display-medium 48px/56px、headline-large 36px/44px、headline-medium 28px/36px、headline-small 24px/32px、title-extraLarge 20px/28px、title-large 18px/26px、title-medium 16px/24px、title-small 14px/22px、body-large 16px/24px、body-medium 14px/22px、body-small 12px/20px、mark-small 12px/20px、mark-medium 14px/22px、link-small 12px/20px、link-medium 14px/22px、link-large 16px/24px。所有 title / headline / display / mark 级都是 600 字重，所有 body / link 级都是 400 字重——这是 TDesign 明确的两档字重规则，不引入 500 或 700。行高用绝对像素而非倍数（14px 配 22px、16px 配 24px、20px 配 28px、24px 配 32px）。字体族是 PingFang SC, Microsoft YaHei, Arial Regular（常规）与 PingFang SC, Microsoft YaHei, Arial Medium（中号字重）；TDesign 官方说明加粗的中文字体跨平台不等价——macOS 苹方 Semibold 对应 Windows 微软雅黑 bold。

**关键词：** 天蓝主色 / 年轻化 / 圆润胶囊 / 高饱和 / 透明度文字 / 两档字重 / 密集间距 / 腾讯 TDesign 同源

**情绪：** 年轻 / 轻快 / 亲和 / 活泼 / 明亮

**信息密度：** 中高密度但控件偏小：TDesign 组件高度从 16px（xxxs）到 72px（xxxxxl）共 11 档，常用 m 档 32px / l 档 36px；会话列表行高建议 56~64px；正文字号 14px / 行高 22px，一屏可放 12~16 行列表项。

**设计哲学：**

- 品牌蓝 #1EBAFC 只做主色与标志，不做大面积背景铺色；QQ 黄/红只在标志与运营场景出现。
- 圆润优先：圆角 token 提供 999px 胶囊与 50% 圆形，用于头像、标签、胶囊按钮。
- 文字用黑色加透明度（90%/60%/40%/26%）而不是灰阶 hex，保证在任何底色上的一致对比。
- 字重只有两档：标题 600、正文 400，不引入 500 / 700。
- 间距从 2px 起步的 16 档密集刻度，允许 2px 级的微调而不是强制 4/8px 网格。
- 界面 token 与品牌色分离：品牌色来自 qq.design，界面 token 来自 TDesign，两者不混用。

**Key Characteristics:**

- QQ蓝 #1EBAFC（R30/G186/B252，PANTONE 2191 C，官方色板图主色）。
- QQ黄 #F9AE08、QQ红 #EA1C26、QQ黑 #000000 为官方标志色1/2/3；QQ灰1 #ADADAD、QQ灰2 #D6D6D6 为官方辅色1/2。
- TDesign 品牌色 #0052D9（--td-brand-color-7），hover #366EF4、active #003CAB、浅选中 #F2F3FF。
- TDesign 功能色：错误 #D54941、告警 #E37318、成功 #2BA471。
- 文字色用黑色透明度：primary rgba(0,0,0,90%)、secondary rgba(0,0,0,60%)、placeholder rgba(0,0,0,40%)、disabled rgba(0,0,0,26%)。
- 背景 --td-bg-color-page #EEEEEE、容器 #FFFFFF、容器 hover #F3F3F3、容器 active #E8E8E8、次级容器 #F3F3F3。
- 分割线 --td-border-level-1-color #E8E8E8、边框 --td-border-level-2-color #DDDDDD。
- 圆角七档：2px / 3px / 6px / 9px / 12px / 999px / 50%。
- 间距 16 档：--td-size-1 2px 递增到 --td-size-16 72px。
- 组件高度 11 档：16 / 20 / 24 / 28 / 32 / 36 / 40 / 48 / 56 / 64 / 72px。
- 字阶 19 级，标题 600 字重、正文 400 字重；body-medium 14px/22px 为基准。
- 投影三档：shadow-1 0 1px 10px rgba(0,0,0,5%)+0 4px 5px rgba(0,0,0,8%)+0 2px 4px -1px rgba(0,0,0,12%)；shadow-2 / shadow-3 递增。

## 2. Color Palette & Roles

色值来自两类官方来源并严格分层标注。① 品牌资产色：qq.design 官方品牌颜色规范页的色板图 https://qzonestyle.gtimg.cn/qzone/qzact/act/external/qdesign/Brand/BrandDesign/Color/Color_1_1.png （本次用 read_image 工具实际查看 2402×2168 原始图，逐值读取图上标注的 RGB 再转 HEX：QQ蓝 30/186/252、QQ黄 249/174/8、QQ红 232/28/39、QQ黑 0/0/0、QQ灰1 173/173/173、QQ灰2 214/214/214）。② 界面级 token：腾讯 TDesign 官方仓库 tdesign-common 的四个 less 文件，本次全部实际抓取（均 HTTP 200）：_light.less（色值）、_font.less（字阶与字体族）、_radius.less（圆角）、_size.less（间距与组件尺寸），另抓 _dark.less 取得完整深色主题。**重要：TDesign 是腾讯通用设计系统，不等同于 QQ 客户端；引用时必须写明「来自腾讯 TDesign 官方 token（QQ 系界面同源）」。**

### 品牌资产色（qq.design 官方色板图实测）

六色全部来自官方色板图，本次用 read_image 逐值读取图上标注的 RGB 后转 HEX，并记录了图上给出的 CMYK 与 PANTONE 编号。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| QQ蓝 | `#1EBAFC` | 主色（R30/G186/B252，C82/M11/Y0/K0，PANTONE 2191 C） | [来源](https://qq.design/brand/BrandDesign/Color/) |
| QQ黄 | `#F9AE08` | 标志色1（R249/G174/B8，C0/M31/Y98/K0，PANTONE 1235 C） | [来源](https://qq.design/brand/BrandDesign/Color/) |
| QQ红 | `#EA1C26` | 标志色2（R232/G28/B39，C0/M100/Y72/K0，PANTONE 199 C） | [来源](https://qq.design/brand/BrandDesign/Color/) |
| QQ黑 | `#000000` | 标志色3（R0/G0/B0，C0/M0/Y0/K100，PANTONE BLACK C） | [来源](https://qq.design/brand/BrandDesign/Color/) |
| QQ灰1 | `#ADADAD` | 辅色1（R173/G173/B173，C13/M9/Y10/K27，PANTONE Cool Gray 5C） | [来源](https://qq.design/brand/BrandDesign/Color/) |
| QQ灰2 | `#D6D6D6` | 辅色2（R214/G214/B214，C5/M3/Y5/K11，PANTONE Cool Gray 2C） | [来源](https://qq.design/brand/BrandDesign/Color/) |

### TDesign 品牌色与功能色（腾讯 TDesign 官方 token，QQ 系界面同源）

TDesign 的品牌色是腾讯蓝 #0052D9，与 QQ 品牌蓝 #1EBAFC 不同。做 QQ 品牌页用 #1EBAFC，做 QQ 系客户端风格界面用 TDesign 的 #0052D9 及其状态档。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| td-brand-color | `#0052D9` | 品牌可操作色（--td-brand-color = --td-brand-color-7） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-brand-hover | `#366EF4` | 品牌 hover 态（--td-brand-color-hover = --td-brand-color-6） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-brand-active | `#003CAB` | 品牌点击态（--td-brand-color-active = --td-brand-color-8） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-brand-disabled | `#B5C7FF` | 品牌禁用态（--td-brand-color-disabled = --td-brand-color-3） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-brand-light | `#F2F3FF` | 浅色选中态（--td-brand-color-light = --td-brand-color-1） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-brand-light-hover | `#D9E1FF` | 浅色选中 hover（--td-brand-color-light-hover = --td-brand-color-2） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-brand-focus | `#D9E1FF` | 品牌 focus 态（--td-brand-color-focus = --td-brand-color-2） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-error | `#D54941` | 错误色（--td-error-color = --td-error-color-6），hover #F6685D、active #AD352F、浅色 #FFF0ED | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-warning | `#E37318` | 告警色（--td-warning-color = --td-warning-color-5），hover #FA9550、active #BE5A00、浅色 #FFF1E9 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-success | `#2BA471` | 成功色（--td-success-color = --td-success-color-5），hover #56C08D、active #008858、浅色 #E3F9E9 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-text-brand | `#0052D9` | 品牌文字色（--td-text-color-brand） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-text-link | `#003CAB` | 链接文字色（--td-text-color-link = --td-brand-color-8） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |

### 文字与图标（黑色 + 透明度，非灰阶 hex）

TDesign 的文字色不用 #333333 / #666666 这类灰阶 hex，而是纯黑加透明度。这保证了在任意底色上都有一致的对比度关系。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| td-text-primary | `rgba(0,0,0,90%)` | 主要文字（--td-text-color-primary = --td-font-gray-1） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-text-secondary | `rgba(0,0,0,60%)` | 次要文字（--td-text-color-secondary = --td-font-gray-2） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-text-placeholder | `rgba(0,0,0,40%)` | 占位符与说明（--td-text-color-placeholder = --td-font-gray-3） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-text-disabled | `rgba(0,0,0,26%)` | 禁用文字（--td-text-color-disabled = --td-font-gray-4） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-text-anti | `#FFFFFF` | 反色文字（--td-text-color-anti） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-text-watermark | `rgba(0,0,0,10%)` | 水印文字（--td-text-color-watermark） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-font-white-1 | `rgba(255,255,255,100%)` | 深底主文字（--td-font-white-1） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-font-white-2 | `rgba(255,255,255,55%)` | 深底次要文字（--td-font-white-2） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-font-white-3 | `rgba(255,255,255,35%)` | 深底占位符（--td-font-white-3） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-font-white-4 | `rgba(255,255,255,22%)` | 深底禁用（--td-font-white-4） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |

### 背景、表面与线条（TDesign 灰阶 1~14）

TDesign 提供 14 级灰阶（--td-gray-color-1 #F3F3F3 到 --td-gray-color-14 #181818），并在其上派生页面/容器/组件三层背景与两级边框。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| td-bg-page | `#EEEEEE` | 页面背景（--td-bg-color-page = --td-gray-color-2） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-bg-container | `#FFFFFF` | 容器背景（--td-bg-color-container） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-bg-container-hover | `#F3F3F3` | 容器 hover（--td-bg-color-container-hover = --td-gray-color-1） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-bg-container-active | `#E8E8E8` | 容器 active（--td-bg-color-container-active = --td-gray-color-3） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-bg-secondary | `#F3F3F3` | 次级容器（--td-bg-color-secondarycontainer = --td-gray-color-1） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-bg-component | `#E8E8E8` | 组件背景（--td-bg-color-component = --td-gray-color-3），hover #DDDDDD、active #A6A6A6 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-bg-secondarycomponent | `#DDDDDD` | 次级组件背景（--td-bg-color-secondarycomponent = --td-gray-color-4） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-border-level-1 | `#E8E8E8` | 分割线与组件描边（--td-border-level-1-color / --td-component-stroke = --td-gray-color-3） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-border-level-2 | `#DDDDDD` | 边框与组件边框（--td-border-level-2-color / --td-component-border = --td-gray-color-4） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-gray-5 | `#C6C6C6` | 灰阶 5（--td-gray-color-5） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-gray-7 | `#8B8B8B` | 灰阶 7（--td-gray-color-7） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-gray-10 | `#4B4B4B` | 灰阶 10（--td-gray-color-10） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-gray-14 | `#181818` | 灰阶 14，最深（--td-gray-color-14），深色模式页面背景 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-mask-active | `rgba(0,0,0,60%)` | 弹出遮罩（--td-mask-active） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| td-scroll-track | `#FFFFFF` | 滚动条轨道（--td-scroll-track-color）；滚动条 rgba(0,0,0,10%)、hover rgba(0,0,0,30%) | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |

### 深色模式（Dark Mode）

TDesign 官方仓库提供完整的 _dark.less 主题文件（本次实际抓取，HTTP 200），因此以下深色值全部为官方一手值，非推导。注意深色模式下品牌色反转：--td-brand-color 指向 brand-color-8 #4582E6（浅色时是 brand-color-7 #0052D9），hover 指向 brand-color-7 #2667D4，active 指向 brand-color-9 #699EF5。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 主要文字 | `rgba(0,0,0,90%)` | `rgba(255,255,255,90%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 次要文字 | `rgba(0,0,0,60%)` | `rgba(255,255,255,55%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 占位符文字 | `rgba(0,0,0,40%)` | `rgba(255,255,255,35%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 禁用文字 | `rgba(0,0,0,26%)` | `rgba(255,255,255,22%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 品牌色 | `#0052D9` | `#4582E6` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 品牌 hover | `#366EF4` | `#2667D4` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 品牌 active | `#003CAB` | `#699EF5` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 品牌浅选中 | `#F2F3FF` | `#1B2F51` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 错误色 | `#D54941` | `#C64751` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 告警色 | `#E37318` | `#CF6E2D` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 成功色 | `#2BA471` | `#059465` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 页面背景 | `#EEEEEE` | `#181818` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 容器背景 | `#FFFFFF` | `#242424` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 容器 hover | `#F3F3F3` | `#2C2C2C` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 容器 active | `#E8E8E8` | `#4B4B4B` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 分割线 | `#E8E8E8` | `#393939` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 边框 | `#DDDDDD` | `#5E5E5E` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 弹出遮罩 | `rgba(0,0,0,60%)` | `rgba(0,0,0,40%)` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |
| 滚动条轨道 | `#FFFFFF` | `#333333` | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less) |

## 3. Typography Rules

### 字体族

```css
font-family: PingFang SC, Microsoft YaHei, Arial Regular;
```

字体族来自腾讯 TDesign 官方 token（QQ 系界面同源），本次实际抓取 _font.less：--td-font-family 为 PingFang SC, Microsoft YaHei, Arial Regular（常规字重），--td-font-family-medium 为 PingFang SC, Microsoft YaHei, Arial Medium（中号字重）。TDesign 官方说明：「TDesign 共分为两种字重：加粗体和常规体。因操作系统默认字体字重的差异性，在加粗的中文字体中，macOS 苹方 Semibold 对应的是 Windows 微软雅黑 bold。」**QQ 官方品牌站（qq.design）未公开界面字体栈；本表 stack 取自 TDesign，不是 QQ 客户端实测，需人工复核。** 官方未设独立数字字体栈，digits 留空。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| display-large | 64px | 600 | 72px | 超大展示标题（--td-font-display-large） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| display-medium | 48px | 600 | 56px | 展示标题（--td-font-display-medium） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| headline-large | 36px | 600 | 44px | 大标题（--td-font-headline-large） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| headline-medium | 28px | 600 | 36px | 中标题（--td-font-headline-medium） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| headline-small | 24px | 600 | 32px | 小标题（--td-font-headline-small） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| title-extraLarge | 20px | 600 | 28px | 超大标题（--td-font-title-extraLarge） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| title-large | 18px | 600 | 26px | 大标题（--td-font-title-large） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| title-medium | 16px | 600 | 24px | 中标题（--td-font-title-medium）：卡片标题、会话名称 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| title-small | 14px | 600 | 22px | 小标题（--td-font-title-small）：列表项标题、Tab 文字 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| body-large | 16px | 400 | 24px | 大正文（--td-font-body-large） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| body-medium | 14px | 400 | 22px | 正文基准（--td-font-body-medium）：消息内容、列表摘要、按钮文字 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| body-small | 12px | 400 | 20px | 小正文（--td-font-body-small）：时间戳、辅助说明 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| mark-small | 12px | 600 | 20px | 小号强调标记（--td-font-mark-small） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| mark-medium | 14px | 600 | 22px | 强调标记（--td-font-mark-medium）：未读数、关键词高亮 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| link-small | 12px | 400 | 20px | 小链接（--td-font-link-small） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| link-medium | 14px | 400 | 22px | 链接（--td-font-link-medium） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |
| link-large | 16px | 400 | 24px | 大链接（--td-font-link-large） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less) |

### 排版原则

- 字重只有两档：所有 title / headline / display / mark 级都是 600，所有 body / link 级都是 400——TDesign 官方明文。
- 基准正文是 body-medium 14px / 22px；列表摘要、消息内容、按钮文字都落在这一档。
- 行高用绝对像素而非倍数：14px 配 22px、16px 配 24px、20px 配 28px、24px 配 32px。
- 标题字阶 14 / 16 / 18 / 20 / 24 / 28 / 36 / 48 / 64px 九级，正文字阶 12 / 14 / 16px 三级。
- 字体族分两档：常规用 --td-font-family（PingFang SC, Microsoft YaHei, Arial Regular），中号字重用 --td-font-family-medium。
- 加粗的中文字体跨平台不等价：macOS 苹方 Semibold 对应 Windows 微软雅黑 bold（TDesign 官方说明）。

## 4. Component Stylings

### 主按钮 Primary Button

TDesign 的按钮高度走 --td-comp-size 十一档梯度，常用 m 档 32px；圆角取 --td-radius-default 3px（方按钮）或 --td-radius-round 999px（胶囊按钮）。

| 状态 | 表现 |
|---|---|
| default | background:#0052D9（--td-brand-color）；color:#FFFFFF（--td-text-color-anti）；font-size:14px / line-height:22px（--td-font-body-medium）；圆角 3px（--td-radius-default）；左右内边距 --td-comp-paddingLR-l 16px |
| hover | background:#366EF4（--td-brand-color-hover = --td-brand-color-6） |
| active | background:#003CAB（--td-brand-color-active = --td-brand-color-8） |
| focus | background:#D9E1FF（--td-brand-color-focus = --td-brand-color-2），包括鼠标与键盘聚焦 |
| disabled | background:#B5C7FF（--td-brand-color-disabled = --td-brand-color-3）；文字 rgba(0,0,0,26%)（--td-text-color-disabled） |
| 浅色选中 | background:#F2F3FF（--td-brand-color-light = --td-brand-color-1）；hover #D9E1FF（--td-brand-color-light-hover） |
| 尺寸梯度 | --td-comp-size-xxxs 16px / xxs 20px / xs 24px / s 28px / m 32px / l 36px / xl 40px / xxl 48px / xxxl 56px / xxxxl 64px / xxxxxl 72px |

```css
.btn{
  height:32px;                              /* --td-comp-size-m */
  padding:0 16px;                            /* --td-comp-paddingLR-l */
  border-radius:3px;                         /* --td-radius-default */
  border:0;
  font-family:PingFang SC, Microsoft YaHei, Arial Regular;
  font-size:14px;line-height:22px;            /* --td-font-body-medium */
  display:inline-flex;align-items:center;justify-content:center;cursor:pointer;
}
.btn-primary{background:#0052D9;color:#FFFFFF}
.btn-primary:hover{background:#366EF4}
.btn-primary:active{background:#003CAB}
.btn-primary:focus{background:#D9E1FF}
.btn-primary[disabled]{background:#B5C7FF;color:rgba(0,0,0,26%);cursor:not-allowed}
.btn-light{background:#F2F3FF;color:#0052D9}
.btn-light:hover{background:#D9E1FF}
.btn-round{border-radius:999px}               /* --td-radius-round 胶囊 */
.btn-s{height:28px;padding:0 12px}           /* --td-comp-size-s / paddingLR-m */
.btn-l{height:36px;padding:0 20px}           /* --td-comp-size-l / paddingLR-xl */
```

**HTML 结构：**

```html
<div class="t-btn-group" role="group" aria-label="发送消息操作">
  <button type="button" class="t-btn t-btn--primary" aria-label="发送消息">
    发送消息
  </button>
  <button type="button" class="t-btn t-btn--outline" aria-label="存为草稿">
    存为草稿
  </button>
  <button type="button" class="t-btn t-btn--ghost" aria-label="取消">
    取消
  </button>
  <button type="button" class="t-btn t-btn--primary t-btn--disabled"
          disabled aria-disabled="true">
    今日已达上限
  </button>
  <button type="button" class="t-btn t-btn--primary t-btn--loading"
          aria-busy="true" aria-live="polite">
    <span class="t-loading" aria-hidden="true"></span>
    <span class="t-btn__label">正在发送</span>
  </button>
</div>
<div class="t-btn-group t-btn-group--block" role="group" aria-label="会话操作">
  <button type="button" class="t-btn t-btn--primary t-btn--block">
    同意并添加为好友
  </button>
</div>
```

**React：**

```jsx
const btnCss = `
.t-btn{
  height: var(--td-comp-size-m);
  padding: 0 var(--td-comp-paddingLR-l);
  border: 0;
  border-radius: var(--td-radius-default);
  font-family: var(--td-font-family);
  font-size: var(--td-font-size-body-medium);
  line-height: var(--td-line-height-body-medium);
  font-weight: 400;
  display: inline-flex; align-items: center; justify-content: center;
  cursor: pointer;
}
.t-btn--primary{ background: var(--td-brand-color); color: var(--td-text-color-anti); }
.t-btn--primary:hover{ background: var(--td-brand-color-hover); }
.t-btn--primary:active{ background: var(--td-brand-color-active); }
.t-btn--primary:focus{ background: var(--td-brand-color-focus); }
.t-btn--outline{ background: transparent; color: var(--td-brand-color);
  box-shadow: inset 0 0 0 1px var(--td-component-border); }
.t-btn--ghost{ background: transparent; color: var(--td-text-color-secondary); }
.t-btn--block{ display: flex; width: 100%; }
.t-btn--disabled{ background: var(--td-brand-color-disabled);
  color: var(--td-text-color-disabled); cursor: not-allowed; }
.t-btn--loading{ pointer-events: none; }
`;

export function TBtn({
  variant = 'primary', block = false, loading = false,
  disabled = false, children, onClick, ...rest
}) {
  const cls = [
    't-btn', `t-btn--${variant}`,
    block && 't-btn--block',
    loading && 't-btn--loading',
    disabled && 't-btn--disabled',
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
        {loading && <span className="t-loading" aria-hidden="true" />}
        <span className="t-btn__label">{children}</span>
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
    class="t-btn"
    :class="[
      `t-btn--${variant}`,
      block && 't-btn--block',
      loading && 't-btn--loading',
      disabled && 't-btn--disabled'
    ]"
    :disabled="disabled || loading"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    @click="onClick"
  >
    <span v-if="loading" class="t-loading" aria-hidden="true"></span>
    <span class="t-btn__label"><slot>发送消息</slot></span>
  </button>
</template>

<style scoped>
.t-btn{
  height: var(--td-comp-size-m);
  padding: 0 var(--td-comp-paddingLR-l);
  border: 0;
  border-radius: var(--td-radius-default);
  font-family: var(--td-font-family);
  font-size: var(--td-font-size-body-medium);
  line-height: var(--td-line-height-body-medium);
  font-weight: 400;
  display: inline-flex; align-items: center; justify-content: center;
  cursor: pointer;
}
.t-btn--primary{ background: var(--td-brand-color); color: var(--td-text-color-anti); }
.t-btn--primary:hover{ background: var(--td-brand-color-hover); }
.t-btn--primary:active{ background: var(--td-brand-color-active); }
.t-btn--primary:focus{ background: var(--td-brand-color-focus); }
.t-btn--outline{ background: transparent; color: var(--td-brand-color);
  box-shadow: inset 0 0 0 1px var(--td-component-border); }
.t-btn--ghost{ background: transparent; color: var(--td-text-color-secondary); }
.t-btn--block{ display: flex; width: 100%; }
.t-btn--disabled{ background: var(--td-brand-color-disabled);
  color: var(--td-text-color-disabled); cursor: not-allowed; }
.t-btn--loading{ pointer-events: none; }
</style>
```

- 五个状态全部有官方 token：default #0052D9 / hover #366EF4 / active #003CAB / focus #D9E1FF / disabled #B5C7FF，不要自己调色。
- focus 态是浅蓝 #D9E1FF 而不是加 outline——这是 TDesign 的做法。
- 胶囊按钮用 --td-radius-round 999px，这是 QQ 系「圆润」气质的直接来源。
- 组件高度有 11 档（16~72px），按钮常用 s 28px / m 32px / l 36px。

### 卡片容器 Card

TDesign 的卡片靠「容器白 + 三档投影」建立层级，投影是三层叠加的复合阴影。

| 状态 | 表现 |
|---|---|
| 无投影 | background:#FFFFFF（--td-bg-color-container）+ border:1px solid #E8E8E8（--td-border-level-1-color） |
| shadow-1（基础/下层） | box-shadow:0 1px 10px rgba(0,0,0,5%), 0 4px 5px rgba(0,0,0,8%), 0 2px 4px -1px rgba(0,0,0,12%)；官方注释「基础/下层 投影 hover 使用的组件包括：表格」 |
| shadow-2（中层） | box-shadow:0 3px 14px 2px rgba(0,0,0,5%), 0 8px 10px 1px rgba(0,0,0,6%), 0 5px 5px -3px rgba(0,0,0,10%)；官方注释「中层投影 下拉 使用的组件包括：下拉菜单 / 气泡确认框 / 选择器」 |
| shadow-3（上层） | box-shadow:0 6px 30px 5px rgba(0,0,0,5%), 0 16px 24px 2px rgba(0,0,0,4%), 0 8px 10px -5px rgba(0,0,0,8%)；官方注释「上层投影（警示/弹窗）使用的组件包括：全局提示 / 消息通知」 |
| 内描边 | 弹窗类组件内描边：inset 0 .5px 0 #DCDCDC（--td-shadow-inset-top），另有 right / bottom / left 三个方向变体 |
| 容器 hover | background:#F3F3F3（--td-bg-color-container-hover = --td-gray-color-1） |
| 容器 active | background:#E8E8E8（--td-bg-color-container-active = --td-gray-color-3） |
| 深色模式 | 容器 #242424、hover #2C2C2C、active #4B4B4B；shadow-1 换成 0 4px 6px rgba(0,0,0,6%), 0 1px 10px rgba(0,0,0,8%), 0 2px 4px rgba(0,0,0,12%) |

```css
.card{
  background:#FFFFFF;                        /* --td-bg-color-container */
  border-radius:9px;                         /* --td-radius-large */
  border:1px solid #E8E8E8;                  /* --td-border-level-1-color */
  padding:16px;                              /* --td-size-6 */
}
.card:hover{background:#F3F3F3}
.card:active{background:#E8E8E8}
.card.is-shadow-1{box-shadow:0 1px 10px rgba(0,0,0,5%),0 4px 5px rgba(0,0,0,8%),0 2px 4px -1px rgba(0,0,0,12%)}
.card.is-shadow-2{box-shadow:0 3px 14px 2px rgba(0,0,0,5%),0 8px 10px 1px rgba(0,0,0,6%),0 5px 5px -3px rgba(0,0,0,10%)}
.card.is-shadow-3{box-shadow:0 6px 30px 5px rgba(0,0,0,5%),0 16px 24px 2px rgba(0,0,0,4%),0 8px 10px -5px rgba(0,0,0,8%)}
.card.is-dialog{box-shadow:inset 0 .5px 0 #DCDCDC}
```

**HTML 结构：**

```html
<article class="t-card" aria-labelledby="card-title-1">
  <header class="t-card__header">
    <h3 id="card-title-1" class="t-card__title">群聊「产品设计评审」</h3>
    <span class="t-card__meta">12 人在线</span>
  </header>
  <div class="t-card__body">
    <p class="t-card__desc">本周四下午三点评审新版会话列表，请提前上传设计稿。</p>
    <ul class="t-card__list">
      <li class="t-card__list-item">张伟：已上传首页稿</li>
      <li class="t-card__list-item">李娜：补充了深色模式截图</li>
    </ul>
  </div>
  <footer class="t-card__footer">
    <button type="button" class="t-btn t-btn--primary">进入群聊</button>
    <button type="button" class="t-btn t-btn--ghost">消息免打扰</button>
  </footer>
</article>
<article class="t-card t-card--shadow-2" aria-labelledby="card-title-2">
  <header class="t-card__header">
    <h3 id="card-title-2" class="t-card__title">文件传输助手</h3>
  </header>
  <div class="t-card__body">
    <p class="t-card__desc">刚刚发送了 3 张图片</p>
  </div>
</article>
```

- 三档投影都是三层叠加的复合阴影，不是一层——照抄官方值，不要简化成单层。
- 投影透明度极低（5% / 8% / 12%），是「几乎看不见但能感知」的类型。
- 官方给每档投影标注了适用组件：shadow-1 表格、shadow-2 下拉/气泡/选择器、shadow-3 全局提示/消息通知。
- 圆角取 --td-radius-large 9px 或 --td-radius-extraLarge 12px，是 QQ 系「圆润」气质的容器档位。

### 输入框 Input

TDesign 输入框用 --td-bg-color-specialcomponent 作背景（浅色下固定为白色，深色下为 transparent），边框用 --td-component-border。

| 状态 | 表现 |
|---|---|
| default | height:32px（--td-comp-size-m）；padding:0 12px（--td-comp-paddingLR-m）；border:1px solid #DDDDDD（--td-component-border = --td-gray-color-4）；border-radius:3px（--td-radius-default）；background:#FFFFFF（--td-bg-color-specialcomponent）；font-size:14px / line-height:22px；color:rgba(0,0,0,90%) |
| placeholder | color:rgba(0,0,0,40%)（--td-text-color-placeholder = --td-font-gray-3） |
| hover | 官方未为输入框单独声明 hover 边框色；组件背景 hover 为 #DDDDDD（--td-bg-color-component-hover），需人工复核 |
| focus | 官方未为输入框声明 focus 边框色；品牌 focus 色为 #D9E1FF（--td-brand-color-focus），需人工复核 |
| disabled | background:#EEEEEE（--td-bg-color-component-disabled = --td-gray-color-2）；color:rgba(0,0,0,26%)（--td-text-color-disabled） |
| 深色模式 | background:transparent（--td-bg-color-specialcomponent 深色下为 transparent）；边框 #5E5E5E（--td-component-border = --td-gray-color-9）；禁用背景 #2C2C2C |

```css
.input{
  width:100%;height:32px;                   /* --td-comp-size-m */
  padding:0 12px;                            /* --td-comp-paddingLR-m */
  border-radius:3px;                         /* --td-radius-default */
  border:1px solid #DDDDDD;                  /* --td-component-border */
  background:#FFFFFF;                        /* --td-bg-color-specialcomponent */
  font-family:PingFang SC, Microsoft YaHei, Arial Regular;
  font-size:14px;line-height:22px;color:rgba(0,0,0,90%);
}
.input::placeholder{color:rgba(0,0,0,40%)}
.input[disabled]{background:#EEEEEE;color:rgba(0,0,0,26%);cursor:not-allowed}
.input.is-error{border-color:#D54941}          /* --td-error-color */
```

**HTML 结构：**

```html
<form class="t-form" aria-label="搜索联系人">
  <label class="t-form__label" for="qq-search">搜索联系人或群聊</label>
  <div class="t-input__wrap">
    <input id="qq-search" class="t-input" type="search"
           placeholder="输入昵称、备注或群号"
           aria-describedby="qq-search-tip" autocomplete="off">
    <button type="submit" class="t-input__clear" aria-label="清空输入内容">清空</button>
  </div>
  <p id="qq-search-tip" class="t-form__tip">支持拼音首字母检索，最多显示 20 条结果</p>
</form>
<form class="t-form" aria-label="修改备注">
  <label class="t-form__label" for="qq-remark">好友备注</label>
  <input id="qq-remark" class="t-input is-error" type="text"
         value="产品@张伟" aria-invalid="true" aria-describedby="qq-remark-err">
  <p id="qq-remark-err" class="t-form__err" role="alert">备注中不能包含 @ 符号</p>
  <label class="t-form__label" for="qq-disabled">群号（不可修改）</label>
  <input id="qq-disabled" class="t-input" type="text" value="812345678" disabled>
</form>
```

**React：**

```jsx
const inputCss = `
.t-input__wrap{ position: relative; display: flex; align-items: center; }
.t-input{
  width: 100%;
  height: var(--td-comp-size-m);
  padding: 0 var(--td-comp-paddingLR-m);
  border-radius: var(--td-radius-default);
  border: 1px solid var(--td-component-border);
  background: var(--td-bg-color-container);
  font-family: var(--td-font-family);
  font-size: var(--td-font-size-body-medium);
  line-height: var(--td-line-height-body-medium);
  color: var(--td-text-color-primary);
}
.t-input::placeholder{ color: var(--td-text-color-placeholder); }
.t-input:focus{ border-color: var(--td-brand-color); background: var(--td-brand-color-light); }
.t-input:disabled{
  background: var(--td-bg-color-page);
  color: var(--td-text-color-disabled);
  cursor: not-allowed;
}
.t-input.is-error{ border-color: var(--td-error-color); }
.t-input__clear{
  position: absolute; right: var(--td-size-2);
  height: var(--td-comp-size-xs); padding: 0 var(--td-comp-paddingLR-s);
  border: 0; border-radius: var(--td-radius-default);
  background: transparent; color: var(--td-text-color-secondary);
}
`;

export function TInput({
  label = '搜索联系人', value = '', placeholder = '输入昵称、备注或群号',
  disabled = false, error = '', onChange, ...rest
}) {
  const id = rest.id || 't-input-' + label;
  const tipId = id + '-tip';
  return (
    <>
      <style>{inputCss}</style>
      <div className="t-form">
        <label className="t-form__label" htmlFor={id}>{label}</label>
        <div className="t-input__wrap">
          <input
            id={id}
            className={'t-input' + (error ? ' is-error' : '')}
            value={value}
            placeholder={placeholder}
            disabled={disabled}
            aria-invalid={error ? 'true' : undefined}
            aria-describedby={tipId}
            onChange={disabled ? undefined : onChange}
            {...rest}
          />
          {!disabled && value && (
            <button type="button" className="t-input__clear" aria-label="清空输入内容">清空</button>
          )}
        </div>
        <p id={tipId} className="t-form__tip" role={error ? 'alert' : undefined}>
          {error || '支持拼音首字母检索，最多显示 20 条结果'}
        </p>
      </div>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  label: { type: String, default: '搜索联系人' },
  modelValue: { type: String, default: '' },
  placeholder: { type: String, default: '输入昵称、备注或群号' },
  disabled: { type: Boolean, default: false },
  loading: { type: Boolean, default: false },
  error: { type: String, default: '' }
}), {})
const emit = defineEmits(['update:modelValue'])
const inputId = 't-input-' + Math.random().toString(36).slice(2, 8)
const tipId = inputId + '-tip'
function onInput (e) {
  if (props.disabled) return
  emit('update:modelValue', e.target.value)
}
</script>

<template>
  <div class="t-form">
    <label class="t-form__label" :for="inputId">{{ label }}</label>
    <div class="t-input__wrap">
      <input
        :id="inputId"
        class="t-input"
        :class="{ 'is-error': !!error }"
        :value="modelValue"
        :placeholder="placeholder"
        :disabled="disabled || loading"
        :aria-invalid="error ? 'true' : undefined"
        :aria-describedby="tipId"
        :aria-busy="loading || undefined"
        @input="onInput"
      >
      <button
        v-if="!disabled && modelValue"
        type="button"
        class="t-input__clear"
        aria-label="清空输入内容"
        @click="emit('update:modelValue', '')"
      >清空</button>
    </div>
    <p :id="tipId" class="t-form__tip" :role="error ? 'alert' : undefined">
      {{ error || '支持拼音首字母检索，最多显示 20 条结果' }}
    </p>
  </div>
</template>

<style scoped>
.t-input__wrap{ position: relative; display: flex; align-items: center; }
.t-input{
  width: 100%;
  height: var(--td-comp-size-m);
  padding: 0 var(--td-comp-paddingLR-m);
  border-radius: var(--td-radius-default);
  border: 1px solid var(--td-component-border);
  background: var(--td-bg-color-container);
  font-family: var(--td-font-family);
  font-size: var(--td-font-size-body-medium);
  line-height: var(--td-line-height-body-medium);
  color: var(--td-text-color-primary);
}
.t-input::placeholder{ color: var(--td-text-color-placeholder); }
.t-input:focus{ border-color: var(--td-brand-color); background: var(--td-brand-color-light); }
.t-input:disabled{
  background: var(--td-bg-color-page);
  color: var(--td-text-color-disabled);
  cursor: not-allowed;
}
.t-input.is-error{ border-color: var(--td-error-color); }
.t-input__clear{
  position: absolute; right: var(--td-size-2);
  height: var(--td-comp-size-xs); padding: 0 var(--td-comp-paddingLR-s);
  border: 0; border-radius: var(--td-radius-default);
  background: transparent; color: var(--td-text-color-secondary);
}
</style>
```

- 边框用 --td-component-border #DDDDDD，比分割线 --td-border-level-1-color #E8E8E8 更深一档。
- 占位符固定 rgba(0,0,0,40%)，不要用 #BBBBBB 这类灰阶。
- 禁用态背景是 #EEEEEE（与页面背景同色），文字 rgba(0,0,0,26%)。
- hover 与 focus 的边框色官方未单独声明，本例为按品牌 focus 色推导，需人工复核。

### 标签与胶囊 Tag / Chip

QQ 系「圆润」气质最直观的组件：--td-radius-round 999px 让标签变成胶囊，--td-radius-circle 50% 让头像变成圆形。

| 状态 | 表现 |
|---|---|
| 默认标签 | background:#F3F3F3（--td-bg-color-secondarycontainer）；color:rgba(0,0,0,60%)（--td-text-color-secondary）；border-radius:999px（--td-radius-round）；font-size:12px / line-height:20px（--td-font-body-small）；height:20px（--td-comp-size-xxs）；padding:0 8px（--td-comp-paddingLR-s） |
| 选中标签 | background:#0052D9（--td-brand-color）；color:#FFFFFF（--td-text-color-anti） |
| 浅选中标签 | background:#F2F3FF（--td-brand-color-light）；color:#0052D9（--td-text-color-brand）；hover 背景 #D9E1FF（--td-brand-color-light-hover） |
| 强调标签 | font-size:14px / line-height:22px / font-weight:600（--td-font-mark-medium）；用于未读数、关键词高亮 |
| 禁用标签 | background:#EEEEEE（--td-bg-color-component-disabled）；color:rgba(0,0,0,26%)（--td-text-color-disabled） |
| 头像 | border-radius:50%（--td-radius-circle）；尺寸取 --td-comp-size-xxs 20px / xs 24px / s 28px / m 32px / l 36px / xl 40px / xxl 48px |

```css
.tag{
  display:inline-flex;align-items:center;
  height:20px;                              /* --td-comp-size-xxs */
  padding:0 8px;                            /* --td-comp-paddingLR-s */
  border-radius:999px;                      /* --td-radius-round 胶囊 */
  background:#F3F3F3;                        /* --td-bg-color-secondarycontainer */
  color:rgba(0,0,0,60%);                    /* --td-text-color-secondary */
  font-size:12px;line-height:20px;           /* --td-font-body-small */
}
.tag.is-active{background:#0052D9;color:#FFFFFF}
.tag.is-light{background:#F2F3FF;color:#0052D9}
.tag.is-light:hover{background:#D9E1FF}
.tag.is-mark{font-size:14px;line-height:22px;font-weight:600}
.tag[disabled]{background:#EEEEEE;color:rgba(0,0,0,26%)}
.avatar{width:40px;height:40px;border-radius:50%}  /* --td-comp-size-xl + --td-radius-circle */
```

**HTML 结构：**

```html
<div class="t-tag-group" role="list" aria-label="联系人标签">
  <span class="t-tag" role="listitem">同事</span>
  <span class="t-tag is-active" role="listitem" aria-current="true">星标好友</span>
  <span class="t-tag is-light" role="listitem">设计组</span>
  <span class="t-tag is-mark" role="listitem">重要</span>
  <span class="t-tag" role="listitem" aria-disabled="true">已离职</span>
</div>
<div class="t-tag-group t-tag-group--closable" role="group" aria-label="已选筛选条件">
  <button type="button" class="t-tag is-light">
    只看未读
    <span class="t-tag__close" aria-hidden="true">×</span>
    <span class="t-sr-only">移除筛选条件「只看未读」</span>
  </button>
  <button type="button" class="t-tag is-light">
    包含图片
    <span class="t-tag__close" aria-hidden="true">×</span>
    <span class="t-sr-only">移除筛选条件「包含图片」</span>
  </button>
</div>
```

- 胶囊标签的圆角是 999px 而不是 10px / 12px——这是 TDesign 专门为圆润形态留的 token。
- 头像用 --td-radius-circle 50%，尺寸走 --td-comp-size 梯度（20 / 24 / 28 / 32 / 36 / 40 / 48px）。
- 默认标签背景是次级容器 #F3F3F3 而不是页面背景 #EEEEEE——两者差一档灰度。
- 强调标签（未读数、关键词）用 mark-medium 14px / 22px / 600 字重。

### 会话列表项 Chat List Item

QQ 作为社交与通讯产品，会话列表是最高频界面。TDesign 未提供 IM 专用 token，本组件用通用容器与文字 token 组合。

| 状态 | 表现 |
|---|---|
| default | background:#FFFFFF（--td-bg-color-container）；border-bottom:1px solid #E8E8E8（--td-border-level-1-color）；名称 font-size:16px / line-height:24px / font-weight:600 / color:rgba(0,0,0,90%)（--td-font-title-medium）；摘要 font-size:14px / line-height:22px / color:rgba(0,0,0,60%) |
| hover | background:#F3F3F3（--td-bg-color-container-hover = --td-gray-color-1） |
| active | background:#E8E8E8（--td-bg-color-container-active = --td-gray-color-3） |
| 选中 | background:#F2F3FF（--td-brand-color-light = --td-brand-color-1）；文字色保持 rgba(0,0,0,90%) |
| 时间戳 | font-size:12px / line-height:20px / color:rgba(0,0,0,40%)（--td-font-body-small + --td-text-color-placeholder） |
| 未读角标 | background:#0052D9（--td-brand-color）；color:#FFFFFF；border-radius:999px；font-size:12px / font-weight:600（--td-font-mark-small）；或用错误色 #D54941 表达强提醒 |
| 行高与头像 | 行高 56px 与头像 40×40px 为推荐值，TDesign 未声明列表行高，需人工复核 |
| 深色模式 | 容器 #242424、hover #2C2C2C、active #4B4B4B、分割线 #393939、选中 #1B2F51 |

```css
.chat-item{
  display:flex;align-items:center;gap:12px;
  height:56px;padding:0 16px;
  background:#FFFFFF;
  border-bottom:1px solid #E8E8E8;
}
.chat-item:hover{background:#F3F3F3}
.chat-item:active{background:#E8E8E8}
.chat-item.is-selected{background:#F2F3FF}
.chat-item .avatar{width:40px;height:40px;border-radius:50%;flex:none}
.chat-item .name{font-size:16px;line-height:24px;font-weight:600;color:rgba(0,0,0,90%)}
.chat-item .summary{font-size:14px;line-height:22px;color:rgba(0,0,0,60%)}
.chat-item .time{font-size:12px;line-height:20px;color:rgba(0,0,0,40%)}
.chat-item .badge{
  min-width:20px;height:20px;padding:0 6px;
  border-radius:999px;background:#0052D9;color:#FFFFFF;
  font-size:12px;line-height:20px;font-weight:600;text-align:center;
}
```

**HTML 结构：**

```html
<ul class="t-chat-list" role="listbox" aria-label="最近会话">
  <li class="t-chat-item" role="option" aria-selected="false" tabindex="0">
    <img class="t-chat-item__avatar" src="/avatar/1.png" alt="张伟的头像">
    <div class="t-chat-item__main">
      <div class="t-chat-item__row">
        <span class="t-chat-item__name">张伟</span>
        <time class="t-chat-item__time" datetime="2026-11-20T18:42">18:42</time>
      </div>
      <p class="t-chat-item__summary">设计稿我已经传到群里了</p>
    </div>
    <span class="t-chat-item__badge" aria-label="3 条未读消息">3</span>
  </li>
  <li class="t-chat-item is-selected" role="option" aria-selected="true" tabindex="-1">
    <img class="t-chat-item__avatar" src="/avatar/2.png" alt="产品设计评审群头像">
    <div class="t-chat-item__main">
      <div class="t-chat-item__row">
        <span class="t-chat-item__name">产品设计评审</span>
        <time class="t-chat-item__time" datetime="2026-11-20T17:10">17:10</time>
      </div>
      <p class="t-chat-item__summary">李娜：深色模式的截图我补一下</p>
    </div>
  </li>
  <li class="t-chat-item is-muted" role="option" aria-selected="false" tabindex="-1">
    <img class="t-chat-item__avatar" src="/avatar/3.png" alt="文件传输助手图标">
    <div class="t-chat-item__main">
      <div class="t-chat-item__row">
        <span class="t-chat-item__name">文件传输助手</span>
        <time class="t-chat-item__time" datetime="2026-11-19T09:05">昨天</time>
      </div>
      <p class="t-chat-item__summary">[图片] 3 张</p>
    </div>
  </li>
</ul>
```

**React：**

```jsx
const chatCss = `
.t-chat-item{
  display: flex; align-items: center; gap: var(--td-size-5);
  height: var(--td-comp-size-xxxl);
  padding: 0 var(--td-size-6);
  background: var(--td-bg-color-container);
  border-bottom: 1px solid var(--td-border-level-1-color);
}
.t-chat-item:hover{ background: var(--td-bg-color-container-hover); }
.t-chat-item:active{ background: var(--td-bg-color-container-active); }
.t-chat-item.is-selected{ background: var(--td-brand-color-light); }
.t-chat-item__avatar{
  width: var(--td-comp-size-xl); height: var(--td-comp-size-xl);
  border-radius: var(--td-radius-circle); flex: none;
}
.t-chat-item__name{
  font-size: var(--td-font-size-title-medium);
  line-height: var(--td-line-height-title-medium);
  font-weight: 600; color: var(--td-text-color-primary);
}
.t-chat-item__summary{
  font-size: var(--td-font-size-body-medium);
  line-height: var(--td-line-height-body-medium);
  color: var(--td-text-color-secondary);
}
.t-chat-item__time{
  font-size: var(--td-font-size-body-small);
  line-height: var(--td-line-height-body-small);
  color: var(--td-text-color-placeholder);
}
.t-chat-item__badge{
  min-width: var(--td-comp-size-xxs); height: var(--td-comp-size-xxs);
  padding: 0 var(--td-size-3); border-radius: var(--td-radius-round);
  background: var(--td-brand-color); color: var(--td-text-color-anti);
}
`;

export function TChatItem({
  name = '张伟', summary = '设计稿我已经传到群里了', time = '18:42',
  avatar = '/avatar/1.png', unread = 0, selected = false,
  disabled = false, loading = false, onSelect,
}) {
  const cls = ['t-chat-item', selected && 'is-selected', disabled && 'is-disabled']
    .filter(Boolean).join(' ');
  return (
    <>
      <style>{chatCss}</style>
      <li
        className={cls}
        role="option"
        aria-selected={selected}
        aria-disabled={disabled || undefined}
        aria-busy={loading || undefined}
        tabIndex={selected ? -1 : 0}
        onClick={disabled || loading ? undefined : onSelect}
      >
        <img className="t-chat-item__avatar" src={avatar} alt={name + '的头像'} />
        <div className="t-chat-item__main">
          <div className="t-chat-item__row">
            <span className="t-chat-item__name">{name}</span>
            <time className="t-chat-item__time">{time}</time>
          </div>
          <p className="t-chat-item__summary">{loading ? '正在同步消息…' : summary}</p>
        </div>
        {unread > 0 && (
          <span className="t-chat-item__badge" aria-label={`${unread} 条未读消息`}>{unread}</span>
        )}
      </li>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  name: { type: String, default: '张伟' },
  summary: { type: String, default: '设计稿我已经传到群里了' },
  time: { type: String, default: '18:42' },
  avatar: { type: String, default: '/avatar/1.png' },
  unread: { type: Number, default: 0 },
  selected: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  loading: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['select'])
function onSelect () {
  if (props.disabled || props.loading) return
  emit('select', props.name)
}
</script>

<template>
  <li
    class="t-chat-item"
    :class="{ 'is-selected': selected, 'is-disabled': disabled }"
    role="option"
    :aria-selected="selected"
    :aria-disabled="disabled || undefined"
    :aria-busy="loading || undefined"
    :tabindex="selected ? -1 : 0"
    @click="onSelect"
  >
    <img class="t-chat-item__avatar" :src="avatar" :alt="name + '的头像'">
    <div class="t-chat-item__main">
      <div class="t-chat-item__row">
        <span class="t-chat-item__name">{{ name }}</span>
        <time class="t-chat-item__time">{{ time }}</time>
      </div>
      <p class="t-chat-item__summary">{{ loading ? '正在同步消息…' : summary }}</p>
    </div>
    <span v-if="unread > 0" class="t-chat-item__badge" :aria-label="unread + ' 条未读消息'">
      {{ unread }}
    </span>
  </li>
</template>

<style scoped>
.t-chat-item{
  display: flex; align-items: center; gap: var(--td-size-5);
  height: var(--td-comp-size-xxxl);
  padding: 0 var(--td-size-6);
  background: var(--td-bg-color-container);
  border-bottom: 1px solid var(--td-border-level-1-color);
}
.t-chat-item:hover{ background: var(--td-bg-color-container-hover); }
.t-chat-item:active{ background: var(--td-bg-color-container-active); }
.t-chat-item.is-selected{ background: var(--td-brand-color-light); }
.t-chat-item__avatar{
  width: var(--td-comp-size-xl); height: var(--td-comp-size-xl);
  border-radius: var(--td-radius-circle); flex: none;
}
.t-chat-item__name{
  font-size: var(--td-font-size-title-medium);
  line-height: var(--td-line-height-title-medium);
  font-weight: 600; color: var(--td-text-color-primary);
}
.t-chat-item__summary{
  font-size: var(--td-font-size-body-medium);
  line-height: var(--td-line-height-body-medium);
  color: var(--td-text-color-secondary);
}
.t-chat-item__time{
  font-size: var(--td-font-size-body-small);
  line-height: var(--td-line-height-body-small);
  color: var(--td-text-color-placeholder);
}
.t-chat-item__badge{
  min-width: var(--td-comp-size-xxs); height: var(--td-comp-size-xxs);
  padding: 0 var(--td-size-3); border-radius: var(--td-radius-round);
  background: var(--td-brand-color); color: var(--td-text-color-anti);
}
</style>
```

- hover / active 用容器背景的两档灰度（#F3F3F3 / #E8E8E8），不是透明度叠加——这是 TDesign 与钉钉/飞书的关键差异。
- 选中态用品牌浅色 #F2F3FF 而不是品牌蓝 #0052D9，避免列表被大面积染蓝。
- 名称用 title-medium 16px / 600，摘要用 body-medium 14px / 400，时间用 body-small 12px / 400——三级字阶分明。
- 行高 56px 与头像 40px 为推荐值，TDesign 未声明列表行高，需人工复核。

### Tab 标签页 Tab

TDesign 的 Tab 文字走 title-small 14px / 22px / 600，选中态用品牌色文字 + 2px 品牌色下划线。

| 状态 | 表现 |
|---|---|
| default | font-size:14px / line-height:22px / font-weight:600（--td-font-title-small）；color:rgba(0,0,0,60%)（--td-text-color-secondary）；height:40px（--td-comp-size-xl）；padding:0 16px（--td-comp-paddingLR-l） |
| hover | color:rgba(0,0,0,90%)（--td-text-color-primary）；背景 #F3F3F3（--td-bg-color-container-hover） |
| active（选中） | color:#0052D9（--td-text-color-brand）；下划线 2px solid #0052D9 |
| disabled | color:rgba(0,0,0,26%)（--td-text-color-disabled） |
| 胶囊型 Tab | border-radius:999px（--td-radius-round）；选中态 background:#F2F3FF + color:#0052D9；这是 QQ 系圆润 Tab 的做法 |
| 深色模式 | 默认文字 rgba(255,255,255,55%)；选中文字 #4582E6（--td-brand-color 深色值）；浅选中背景 #1B2F51 |

```css
.tabs{display:flex;background:#FFFFFF;border-bottom:1px solid #E8E8E8}
.tab{
  height:40px;                              /* --td-comp-size-xl */
  padding:0 16px;                            /* --td-comp-paddingLR-l */
  display:inline-flex;align-items:center;
  font-size:14px;line-height:22px;font-weight:600;  /* --td-font-title-small */
  color:rgba(0,0,0,60%);
  border-bottom:2px solid transparent;
  cursor:pointer;
}
.tab:hover{color:rgba(0,0,0,90%);background:#F3F3F3}
.tab.is-active{color:#0052D9;border-bottom-color:#0052D9}
.tab[disabled]{color:rgba(0,0,0,26%);cursor:not-allowed}
.tabs.is-pill{background:#F3F3F3;border-radius:999px;padding:4px;border-bottom:0}
.tabs.is-pill .tab{height:32px;border-radius:999px;border-bottom:0}
.tabs.is-pill .tab.is-active{background:#F2F3FF;color:#0052D9}
```

**HTML 结构：**

```html
<div class="t-tabs" role="tablist" aria-label="消息分类">
  <button type="button" class="t-tab is-active" role="tab"
          id="tab-msg" aria-selected="true" aria-controls="panel-msg">
    消息
  </button>
  <button type="button" class="t-tab" role="tab"
          id="tab-contact" aria-selected="false" aria-controls="panel-contact" tabindex="-1">
    联系人
  </button>
  <button type="button" class="t-tab" role="tab"
          id="tab-group" aria-selected="false" aria-controls="panel-group" tabindex="-1">
    群聊
  </button>
  <button type="button" class="t-tab" role="tab" disabled aria-disabled="true">
    空间
  </button>
</div>
<div id="panel-msg" class="t-tab-panel" role="tabpanel" aria-labelledby="tab-msg">
  <p class="t-tab-panel__empty">暂无新消息</p>
</div>
<div id="panel-contact" class="t-tab-panel" role="tabpanel" aria-labelledby="tab-contact" hidden>
  <p class="t-tab-panel__empty">通讯录共 128 位联系人</p>
</div>
<div class="t-tabs t-tabs--pill" role="tablist" aria-label="会话筛选">
  <button type="button" class="t-tab is-active" role="tab" aria-selected="true">全部</button>
  <button type="button" class="t-tab" role="tab" aria-selected="false">未读</button>
  <button type="button" class="t-tab" role="tab" aria-selected="false">置顶</button>
</div>
```

- Tab 文字固定用 title-small 14px / 600 字重，不是 body-medium 400。
- 选中态用 2px 品牌色下划线 + 品牌色文字，不用背景色块（胶囊型除外）。
- 胶囊型 Tab 用 --td-radius-round 999px + 浅选中 #F2F3FF，是 QQ 系圆润气质的常见做法。
- Tab 高度取 --td-comp-size-xl 40px，胶囊内层取 --td-comp-size-m 32px。

### 宿主环境规范

QQ 侧的界面 token 来自腾讯 TDesign 官方仓库（QQ 系界面同源），是**以 CSS px 声明的 Web 规范**，并通过 `--td-*` 变量体系对外暴露。落到 QQ 小程序与 TDesign 桌面宿主时，变量名保持不变，但注入方式与渲染单位由宿主决定——下面区分「TDesign 官方可核实」与「宿主约定、需人工复核」两类数值。

#### QQ 小程序（宿主环境约定）

本块的数值属于小程序宿主层约定，TDesign 官方仓库未声明，**需人工复核**；TDesign 侧可核实的值在下一块。

| 项 | 值 | 说明 |
|---|---|---|
| 设计稿宽度 | `750rpx` | 小程序通用约定以 750rpx 为设计稿基准；TDesign 官方四个 less 主题文件未声明此值，**需人工复核** |
| rpx 换算 | `1rpx = 屏宽 / 750` | 在 375px 宽设备上 2rpx = 1px，因此 TDesign 的 14px 正文对应 28rpx。宿主约定，**需人工复核** |
| 自定义导航栏高度 | `需人工复核` | QQ 小程序导航栏的官方高度未在本 spec 的来源中记录，**需人工复核**；实现上应通过宿主 API 实测后写入 CSS 变量，而不是硬编码 |
| 胶囊按钮安全区 | `需人工复核` | 右上角胶囊的具体宽高与右边距未在本 spec 的来源中记录，**需人工复核** |
| tabBar 高度 | `需人工复核` | QQ 小程序原生 tabBar 默认高度为宿主约定值，TDesign 侧可核实的组件高度档位见下一块；**需人工复核** |
| 底部安全区 | `env(safe-area-inset-bottom)` | 全面屏机型底部安全区用 `env(safe-area-inset-bottom)` 叠加；TDesign 官方 less 文件未声明安全区处理，此为宿主约定，**需人工复核** |

```css
/* 宿主层：安全区 + 变量注入（宿主侧变量名保持 --td-* 不变） */
.page{
  --status-bar-height: 0px;   /* 由宿主 API 注入，需人工复核取值来源 */
  padding-top: var(--status-bar-height);
  background: var(--td-bg-color-page);        /* #EEEEEE */
}
.t-navbar-custom{
  height: calc(var(--td-comp-size-xxxl) + var(--status-bar-height));
  padding-top: var(--status-bar-height);
  background: var(--td-bg-color-container);   /* #FFFFFF */
  border-bottom: 1px solid var(--td-border-level-1-color);
}
.t-safe-bottom{ padding-bottom: env(safe-area-inset-bottom, 0px); }
```

- 小程序端不要直接照抄 TDesign 的 px 值：先用 750rpx 设计稿换算，14px 正文 → 28rpx，32px 组件高度 → 64rpx。
- 自定义导航栏必须同时容纳状态栏与右上角胶囊；用宿主 API 实测，不要写死右边距。
- 底部固定元素（tabBar、底部按钮区、Toast）一律叠加 `env(safe-area-inset-bottom)`。
- `--td-*` 变量体系在小程序侧同样可用：把 TDesign 的 less 变量编译成 CSS 变量后注入页面根节点即可，组件 CSS 不需要改写。

#### TDesign 桌面宿主（官方可核实）

以下数值全部来自 TDesign 官方仓库的 `_size.less` / `_radius.less` / `_font.less`，可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| 间距刻度 16 档 | `--td-size-1 2px → --td-size-16 72px` | 完整序列为 2 / 4 / 6 / 8 / 12 / 16 / 20 / 24 / 28 / 32 / 36 / 40 / 48 / 56 / 64 / 72px；允许 2px 级微调，不强制 4/8px 网格 |
| 组件高度 11 档 | `--td-comp-size-xxxs 16px → -xxxxxl 72px` | 完整序列为 16 / 20 / 24 / 28 / 32 / 36 / 40 / 48 / 56 / 64 / 72px；常用 s 28px / m 32px / l 36px |
| 组件左右内边距 7 档 | `--td-comp-paddingLR-xxs 2px → -xxl 32px` | 2 / 4 / 8 / 12 / 16 / 24 / 32px；上下内边距 `--td-comp-paddingTB-*` 同刻度 |
| 组件间距 9 档 | `--td-comp-margin-xxs 2px → -xxxxl 40px` | 2 / 4 / 8 / 12 / 16 / 20 / 24 / 32 / 40px |
| 弹出层边距 5 档 | `--td-pop-padding-s 4px → -xxl 16px` | 4 / 6 / 8 / 12 / 16px |
| 圆角七档 | `2 / 3 / 6 / 9 / 12 / 999px / 50%` | `--td-radius-small` / `-default` / `-medium` / `-large` / `-extraLarge` / `-round` / `-circle`；`_radius.less` 全文仅这七条 token |
| 字阶 19 级 | `display-large 64px/72px → link-large 16px/24px` | 从 `--td-font-display-large`（64px / 行高 72px）到 `--td-font-link-large`（16px / 行高 24px）共 19 级；行高一律为绝对像素，不写倍数 |
| 字重两档 | `600 / 400` | title / headline / display / mark 级为 600，body / link 级为 400；官方明文「TDesign 共分为两种字重：加粗体和常规体」 |
| 字体族 | `PingFang SC, Microsoft YaHei, Arial Regular` | `--td-font-family`；中号字重 `--td-font-family-medium` 为 PingFang SC, Microsoft YaHei, Arial Medium。**QQ 官方品牌站 qq.design 未公开界面字体栈，需人工复核** |
| 响应式断点 | `未定义` | TDesign 官方四个 less 主题文件（_light / _font / _radius / _size / _dark）**均未声明任何 `@media` 断点**；qq.design 品牌站亦未公开响应式规范（已核实） |

```css
/* 桌面宿主：全部走 --td-* 变量，不写字面 px 档位之外的值 */
.app{
  background: var(--td-bg-color-page);                 /* #EEEEEE */
  padding: var(--td-size-6);                            /* 16px */
}
.t-card{
  background: var(--td-bg-color-container);             /* #FFFFFF */
  border: 1px solid var(--td-border-level-1-color);     /* #E8E8E8 */
  border-radius: var(--td-radius-large);                /* 9px */
  padding: var(--td-size-6);                            /* 16px */
}
.t-btn{ height: var(--td-comp-size-m); }                /* 32px */
.t-btn--pill{ border-radius: var(--td-radius-round); }  /* 999px */
```

- 间距、圆角、字阶、组件高度四套刻度都是**封闭枚举**：只允许落在已给出的档位上，不要自造 10px / 22px / 26px。
- 圆角是 QQ 系圆润气质的来源：胶囊 `999px` 与圆形 `50%` 在任何宿主、任何断点都保留。
- 官方**无 `@media`**：桌面宿主不要假设存在内置响应式栅格，宽度收敛由外层容器 `max-width` 自行处理。
- 字阶 19 级全部是绝对像素 + 绝对行高（14px 配 22px、16px 配 24px），不写 `line-height: 1.5` 这类倍数。

## 5. Layout Principles

TDesign 的布局建立在「2px 起步的 16 档间距刻度 + 11 档组件高度」之上。间距 token --td-size-1 到 --td-size-16 依次为 2 / 4 / 6 / 8 / 12 / 16 / 20 / 24 / 28 / 32 / 36 / 40 / 48 / 56 / 64 / 72px；组件高度 --td-comp-size-xxxs 到 --td-comp-size-xxxxxl 依次为 16 / 20 / 24 / 28 / 32 / 36 / 40 / 48 / 56 / 64 / 72px；组件左右内边距 --td-comp-paddingLR-xxs 到 -xxl 为 2 / 4 / 8 / 12 / 16 / 24 / 32px；组件上下内边距同刻度；组件间距 --td-comp-margin-xxs 到 -xxxxl 为 2 / 4 / 8 / 12 / 16 / 20 / 24 / 32 / 40px；弹出层整体边距 --td-pop-padding-s 到 -xxl 为 4 / 6 / 8 / 12 / 16px。这套刻度允许 2px 级的微调（--td-size-1 2px、--td-size-3 6px、--td-size-5 12px），而不是强制 4/8px 网格——这是 TDesign 与多数设计系统的差异。

层级靠「页面灰 #EEEEEE + 容器白 #FFFFFF + 次级容器 #F3F3F3」三级背景色差，加上三档极轻投影。QQ 作为社交与通讯产品，界面以会话列表、消息气泡、联系人列表为主，这些都落在「列表 + 1px 分割线 #E8E8E8」的形态上。圆润感的来源不是间距，而是圆角：胶囊 999px 与圆形 50% 让标签、头像、胶囊按钮、胶囊 Tab 形成统一的圆润语言，与 3px 默认圆角的方控件形成「小圆角控件 + 大圆角胶囊」的反差。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| td-size-1 | `2px` | 最小间距与组件最小内边距（--td-size-1 / --td-comp-paddingLR-xxs / --td-comp-paddingTB-xxs / --td-comp-margin-xxs） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-2 | `4px` | 紧凑间距（--td-size-2 / --td-comp-paddingLR-xs / --td-pop-padding-s） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-3 | `6px` | 小间距（--td-size-3 / --td-pop-padding-m） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-4 | `8px` | 常规小间距（--td-size-4 / --td-comp-paddingLR-s / --td-comp-margin-s / --td-pop-padding-l） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-5 | `12px` | 组件内边距（--td-size-5 / --td-comp-paddingLR-m / --td-comp-margin-m / --td-pop-padding-xl） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-6 | `16px` | 容器内边距与组件间距主档（--td-size-6 / --td-comp-paddingLR-l / --td-comp-margin-l / --td-pop-padding-xxl / --td-comp-size-xxxs） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-7 | `20px` | 大间距与小组件高度（--td-size-7 / --td-comp-margin-xl / --td-comp-size-xxs） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-8 | `24px` | 区块间距与组件高度（--td-size-8 / --td-comp-paddingLR-xl / --td-comp-margin-xxl / --td-comp-size-xs） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-10 | `32px` | 大区块间距与标准组件高度（--td-size-10 / --td-comp-paddingLR-xxl / --td-comp-margin-xxxl / --td-comp-size-m） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-12 | `40px` | 大区块间距与组件高度（--td-size-12 / --td-comp-margin-xxxxl / --td-comp-size-xl） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-13 | `48px` | 超大间距与大组件高度（--td-size-13 / --td-comp-size-xxl） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-size-16 | `72px` | 最大间距与最大组件高度（--td-size-16 / --td-comp-size-xxxxxl） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-comp-size-m | `32px` | 标准组件高度（按钮、输入框、胶囊 Tab 内层） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |
| td-pop-padding-xxl | `16px` | 弹出层整体边距最大档（--td-pop-padding-xxl = --td-size-6） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less) |

### 栅格与容器

- 间距走 2px 起步的 16 档刻度（2/4/6/8/12/16/20/24/28/32/36/40/48/56/64/72px），允许 2px 级微调，不强制 4/8px 网格。
- 组件高度走 11 档（16/20/24/28/32/36/40/48/56/64/72px），常用 s 28px / m 32px / l 36px。
- 组件左右内边距 7 档：2 / 4 / 8 / 12 / 16 / 24 / 32px；上下内边距同刻度。
- 组件间距 9 档：2 / 4 / 8 / 12 / 16 / 20 / 24 / 32 / 40px。
- 弹出层整体边距 5 档：4 / 6 / 8 / 12 / 16px。
- 背景三级：页面 #EEEEEE / 容器 #FFFFFF / 次级容器 #F3F3F3；分割线 #E8E8E8、边框 #DDDDDD。
- 圆角七档按面积递增：2 / 3 / 6 / 9 / 12px + 胶囊 999px + 圆形 50%。

### 留白哲学

- 留白靠 16 档间距刻度灵活组合，而不是固定的 8px 倍数——需要紧凑时可用 6px / 12px。
- 层级优先用背景色差（#EEEEEE / #FFFFFF / #F3F3F3）与 1px #E8E8E8 分割线，投影只在悬浮层使用。
- 圆润感来自圆角（999px 胶囊 / 50% 圆形）而不是来自留白量。
- 会话列表与联系人列表保持紧凑（行高 56px 左右），把留白留给区块之间。
- 投影透明度极低（5%~12%），靠「几乎看不见的阴影」表达高程，不占视觉重量。

## 6. Depth & Elevation

TDesign 的深度体系是「三级背景色差 + 三档复合投影 + 弹窗内描边」。背景三级为：--td-bg-color-page #EEEEEE（--td-gray-color-2）、--td-bg-color-container #FFFFFF、--td-bg-color-secondarycontainer #F3F3F3（--td-gray-color-1）。组件背景另有三档：--td-bg-color-component #E8E8E8、hover #DDDDDD、active #A6A6A6；次级组件 --td-bg-color-secondarycomponent #DDDDDD、hover #C6C6C6、active #777777。投影三档都是三层叠加的复合阴影，官方为每档标注了适用组件：shadow-1「基础/下层，hover 使用的组件包括：表格」、shadow-2「中层投影 下拉，使用的组件包括：下拉菜单 / 气泡确认框 / 选择器」、shadow-3「上层投影（警示/弹窗），使用的组件包括：全局提示 / 消息通知」。

弹窗类组件（气泡确认框 / 全局提示 / 消息通知）还有一组内描边：--td-shadow-inset-top inset 0 .5px 0 #DCDCDC，另有 right / bottom / left 三个方向变体（inset .5px 0 0 #DCDCDC 等）。表格有专用阴影色 --td-table-shadow-color rgba(0,0,0,8%)。深色模式下投影的透明度提高到 6% / 12% / 10% / 16% / 14% / 20%，内描边色从 #DCDCDC 换成 #5E5E5E，表格阴影色提高到 rgba(0,0,0,55%)。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Level 0 页面背景 | `background:#EEEEEE（--td-bg-color-page = --td-gray-color-2）；深色 #181818` | 全站页面底色 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| Level 1 次级容器 | `background:#F3F3F3（--td-bg-color-secondarycontainer = --td-gray-color-1）；深色 #2C2C2C` | 次级容器、默认标签背景、胶囊 Tab 容器 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| Level 2 容器 | `background:#FFFFFF（--td-bg-color-container）；深色 #242424` | 卡片、列表容器、输入框背景 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| Level 3 组件背景 | `background:#E8E8E8（--td-bg-color-component），hover #DDDDDD、active #A6A6A6` | 组件级填充（开关、滑块轨道等） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| Level 4 shadow-1（基础/下层） | `box-shadow:0 1px 10px rgba(0,0,0,5%), 0 4px 5px rgba(0,0,0,8%), 0 2px 4px -1px rgba(0,0,0,12%)` | 表格 hover（官方注释） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| Level 5 shadow-2（中层） | `box-shadow:0 3px 14px 2px rgba(0,0,0,5%), 0 8px 10px 1px rgba(0,0,0,6%), 0 5px 5px -3px rgba(0,0,0,10%)` | 下拉菜单 / 气泡确认框 / 选择器（官方注释） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| Level 6 shadow-3（上层） | `box-shadow:0 6px 30px 5px rgba(0,0,0,5%), 0 16px 24px 2px rgba(0,0,0,4%), 0 8px 10px -5px rgba(0,0,0,8%)` | 全局提示 / 消息通知（官方注释） | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| 弹窗内描边 | `box-shadow:inset 0 .5px 0 #DCDCDC（--td-shadow-inset-top）；深色 #5E5E5E` | 气泡确认框 / 全局提示 / 消息通知的内描边 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| 遮罩层 | `background:rgba(0,0,0,60%)（--td-mask-active）；禁用遮罩 rgba(255,255,255,60%)` | 弹出遮罩、禁用遮罩、二维码遮罩 rgba(255,255,255,96%) | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |
| 表格专用阴影 | `--td-table-shadow-color:rgba(0,0,0,8%)；深色 rgba(0,0,0,55%)` | 表格固定列阴影 | [来源](https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less) |

### 深色模式实现

TDesign 的深色主题是**官方一手声明的一整套变量**（`_dark.less`），不是把浅色值反相：页面底从 `#EEEEEE` 切到 `#181818`、容器从 `#FFFFFF` 切到 `#242424`，文字从黑墨 90% / 60% / 40% / 26% 切到白墨 90% / 55% / 35% / 22%，品牌色从 `#0052D9` 换档到 `#4582E6`（`--td-brand-color` 指向 `--td-brand-color-8`）。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`）

```css
/* 1. 浅色默认（手动 light 覆盖同值） */
:root, :root[data-theme='light']{
  --td-brand-color: #0052D9;            --td-brand-color-hover: #366EF4;
  --td-text-color-primary: rgba(0,0,0,90%);
  --td-text-color-secondary: rgba(0,0,0,60%);
  --td-text-color-placeholder: rgba(0,0,0,40%);
  --td-text-color-disabled: rgba(0,0,0,26%);
  --td-bg-color-page: #EEEEEE;          --td-bg-color-container: #FFFFFF;
  --td-bg-color-secondarycontainer: #F3F3F3;
  --td-border-level-1-color: #E8E8E8;   --td-component-border: #DDDDDD;
}

/* 2. 跟随系统深色（官方 _dark.less 一手值） */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --td-brand-color: #4582E6;          --td-brand-color-hover: #2667D4;
    --td-text-color-primary: rgba(255,255,255,90%);
    --td-text-color-secondary: rgba(255,255,255,55%);
    --td-text-color-placeholder: rgba(255,255,255,35%);
    --td-text-color-disabled: rgba(255,255,255,22%);
    --td-bg-color-page: #181818;        --td-bg-color-container: #242424;
    --td-bg-color-secondarycontainer: #2C2C2C;
  }
}

/* 3. 手动覆盖（优先级高于系统） */
:root[data-theme='dark']{
  --td-brand-color: #4582E6;            --td-brand-color-hover: #2667D4;
  --td-text-color-primary: rgba(255,255,255,90%);
  --td-text-color-secondary: rgba(255,255,255,55%);
  --td-text-color-placeholder: rgba(255,255,255,35%);
  --td-text-color-disabled: rgba(255,255,255,22%);
  --td-bg-color-page: #181818;          --td-bg-color-container: #242424;
  --td-bg-color-secondarycontainer: #2C2C2C;
}

/* 4. 组件只引用变量 */
body{ background: var(--td-bg-color-page); color: var(--td-text-color-primary); }
.t-card{ background: var(--td-bg-color-container); }
.t-btn--primary{ background: var(--td-brand-color); color: #FFFFFF; }
.t-chat-item{ background: var(--td-bg-color-container); }
```

- 深色不是纯黑：页面底 `#181818` / 容器 `#242424` / 次级容器 `#2C2C2C`，三级都在近黑区间内，靠色差而非投影分层。
- 品牌色换档：`--td-brand-color` 从 `#0052D9`（brand-color-7）切到 `#4582E6`（brand-color-8），hover 从 `#366EF4` 切到 `#2667D4`——不要在深色下沿用浅色品牌蓝。
- 文字层级保持「同一墨色 + alpha 分级」的结构，只是墨色从黑换成白：90% / 55% / 35% / 22%。
- 投影透明度在深色下整体提高（6% / 12% / 10% / 16% / 14% / 20%），弹窗内描边色从 `#DCDCDC` 换成 `#5E5E5E`，表格阴影色提高到 `rgba(0,0,0,55%)`。
- 组件 CSS 一律引用 `var(--td-*)`，不出现字面 hex——切换主题不需要第二份样式表。
- 结构、间距、字号、圆角在两版完全一致；深色只改色值。

## 7. Do's and Don'ts

### Do

- ✅ QQ 品牌页与运营物料用品牌蓝 #1EBAFC；QQ 系客户端风格界面用 TDesign 的 #0052D9，两者不混用。
- ✅ TDesign 按钮的五个状态全部用官方 token：default #0052D9 / hover #366EF4 / active #003CAB / focus #D9E1FF / disabled #B5C7FF。
- ✅ 文字色用黑色加透明度：primary rgba(0,0,0,90%)、secondary rgba(0,0,0,60%)、placeholder rgba(0,0,0,40%)、disabled rgba(0,0,0,26%)。
- ✅ 圆角按面积递增取用：2 / 3 / 6 / 9 / 12px；胶囊与圆形用 999px / 50%。
- ✅ 间距用 --td-size 十六档刻度（2~72px），需要紧凑时可用 6px / 12px，不必强制 8px 倍数。
- ✅ 组件高度用 --td-comp-size 十一档（16~72px），按钮常用 s 28px / m 32px / l 36px。
- ✅ 投影照抄官方三档复合阴影值，不要简化成单层；每档的适用组件按官方注释选用。
- ✅ 字重只有两档：标题与标记 600、正文与链接 400，不引入 500 / 700。
- ✅ 正文基准用 body-medium 14px / 22px；标题用 title-medium 16px / 24px 或 title-small 14px / 22px。
- ✅ 会话列表 hover / active 用容器背景两档灰度 #F3F3F3 / #E8E8E8，不用透明度叠加。
- ✅ 选中态用品牌浅色 #F2F3FF（--td-brand-color-light），避免大面积品牌蓝。
- ✅ 深色模式直接用 TDesign 官方 _dark.less 值：页面 #181818、容器 #242424、品牌 #4582E6。

### Don't

- ❌ 不要把 TDesign 的品牌色 #0052D9 说成「QQ 客户端实测色」——它是腾讯通用设计系统的 token，QQ 品牌蓝是 #1EBAFC。
- ❌ 不要把文字灰阶写成 #333333 / #666666 / #999999——TDesign 官方是纯黑加 90% / 60% / 40% / 26% 透明度。
- ❌ 不要引入 500 或 700 字重——TDesign 只有 600（标题/标记）与 400（正文/链接）两档。
- ❌ 不要把圆角统一成 8px——TDesign 的七档是 2 / 3 / 6 / 9 / 12 / 999px / 50%，胶囊与圆形是圆润气质的来源。
- ❌ 不要把三档复合投影简化成单层 box-shadow——每档都是三层叠加。
- ❌ 不要用 4/8px 强制网格——TDesign 的间距刻度从 2px 起步，含 6px / 12px / 20px / 28px 等非 8 倍数档。
- ❌ 不要把选中态做成品牌蓝 #0052D9 满底——官方浅选中是 #F2F3FF。
- ❌ 不要给 focus 态加 outline——TDesign 的 focus 是背景换 #D9E1FF。
- ❌ 不要把 TDesign 的深色品牌色写成 #0052D9——深色下 --td-brand-color 指向 #4582E6。
- ❌ 不要自造 22px / 26px / 30px 字号——TDesign 字阶是 12/14/16/18/20/24/28/36/48/64px。
- ❌ 不要把行高写成倍数——TDesign 行高是绝对像素（14px 配 22px、16px 配 24px）。
- ❌ 不要声称 TDesign 的色值是 QQ 客户端实测——引用时必须写明「来自腾讯 TDesign 官方 token（QQ 系界面同源）」。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### QQ 品牌蓝 #1EBAFC 与 TDesign 品牌色 #0052D9 是两个不同的蓝

前者来自 qq.design 官方品牌色板图（R30/G186/B252），后者是 TDesign 界面 token（`--td-brand-color`）。

**✅ 正确：**

```css
/* 品牌页 / 运营位：用 QQ 品牌蓝 */
.brand-hero{
  background: #1EBAFC;   /* qq.design 官方色板图实测 */
  color: #FFFFFF;
}
/* 客户端风格界面：用 TDesign 界面 token */
.t-btn--primary{
  background: var(--td-brand-color);  /* #0052D9 */
  color: var(--td-text-color-anti);
}
```

**❌ 错误：**

```css
.t-btn--primary{
  background: #1EBAFC;   /* 把品牌资产色当成界面 token */
  color: #FFFFFF;
}
.brand-hero{
  background: #0052D9;   /* 把界面 token 当成品牌色 */
}
```

**为什么：** `#1EBAFC` 是 QQ 的品牌资产色（PANTONE 2191 C），只用于品牌表达；`#0052D9` 是 TDesign 的 `--td-brand-color`，承担按钮、链接、选中态等界面语义。混用会让品牌页失去识别度，也会让客户端控件的 hover / active / disabled 状态档（#366EF4 / #003CAB / #B5C7FF）失去对应关系。

#### 字重只有 400 与 600 两档

TDesign 官方明文「共分为两种字重：加粗体和常规体」；title / headline / display / mark 级为 600，body / link 级为 400。

**✅ 正确：**

```css
.t-card__title{
  font-family: var(--td-font-family);
  font-size: var(--td-font-size-title-medium);        /* 16px */
  line-height: var(--td-line-height-title-medium);    /* 24px */
  font-weight: 600;
}
.t-card__desc{
  font-size: var(--td-font-size-body-medium);         /* 14px */
  line-height: var(--td-line-height-body-medium);     /* 22px */
  font-weight: 400;
}
```

**❌ 错误：**

```css
.t-card__title{
  font-size: 16px; line-height: 24px;
  font-weight: 500;
}
.t-card__desc{
  font-size: 14px; line-height: 22px;
  font-weight: 700;
}
```

**为什么：** 500 在 Windows 上会回退到不确定的字重（苹方 Semibold 与微软雅黑 bold 的对应关系官方另有说明），700 则直接打破「只有 600 与 400」的层级契约。TDesign 的层级完全由 19 级字阶 + 两档字重表达，引入第三档会让标题与正文的分界变得模糊。

#### 文字用黑色加透明度，不转实色灰

primary `rgba(0,0,0,90%)` / secondary `rgba(0,0,0,60%)` / placeholder `rgba(0,0,0,40%)` / disabled `rgba(0,0,0,26%)`。

**✅ 正确：**

```css
.t-chat-item__name{ color: var(--td-text-color-primary); }      /* rgba(0,0,0,90%) */
.t-chat-item__summary{ color: var(--td-text-color-secondary); } /* rgba(0,0,0,60%) */
.t-chat-item__time{ color: var(--td-text-color-placeholder); }  /* rgba(0,0,0,40%) */
.t-chat-item__more{ color: var(--td-text-color-disabled); }     /* rgba(0,0,0,26%) */
```

**❌ 错误：**

```css
.t-chat-item__name{ color: #333333; }
.t-chat-item__summary{ color: #666666; }
.t-chat-item__time{ color: #999999; }
.t-chat-item__more{ color: #CCCCCC; }
```

**为什么：** TDesign 的文字层级是「同一黑墨的 alpha 分级」，在任意底色（白容器 #FFFFFF、灰底 #EEEEEE、浅选中 #F2F3FF）上都保持一致的对比关系。换成实色灰后，在浅蓝选中态上会出现明显的色偏；深色模式下也无法整体换档——深色侧对应的是 `rgba(255,255,255,90% / 55% / 35% / 22%)`。

#### focus 态是背景换 #D9E1FF，不是 outline

`--td-brand-color-focus` 指向 `--td-brand-color-2` #D9E1FF。

**✅ 正确：**

```css
.t-btn--primary:focus{
  background: var(--td-brand-color-focus);   /* #D9E1FF */
  color: var(--td-text-color-brand);      /* #0052D9 */
  outline: none;
}
.t-input:focus{
  border-color: var(--td-brand-color);
  background: var(--td-brand-color-light);  /* #F2F3FF */
  outline: none;
}
```

**❌ 错误：**

```css
.t-btn--primary:focus{
  outline: 2px solid #0052D9;
  outline-offset: 2px;
}
.t-input:focus{
  box-shadow: 0 0 0 3px rgba(0,82,217,.3);
}
```

**为什么：** TDesign 把 focus 表达为**颜色语义**（背景切到 #D9E1FF / #F2F3FF），而不是浏览器默认的轮廓环。引入 outline 或外发光会在密集的会话列表里产生大量高对比线条，与「靠背景色差分层」的体系冲突。

#### 投影是三层叠加的复合阴影，不简化成单层

shadow-1 / -2 / -3 每档都是三层 `rgba(0,0,0,x%)` 叠加，透明度极低（4%~12%）。

**✅ 正确：**

```css
.t-card.is-shadow-1{
  box-shadow:
    0 1px 10px rgba(0,0,0,5%),
    0 4px 5px rgba(0,0,0,8%),
    0 2px 4px -1px rgba(0,0,0,12%);
}
.t-popup.is-shadow-3{
  box-shadow:
    0 6px 30px 5px rgba(0,0,0,5%),
    0 16px 24px 2px rgba(0,0,0,4%),
    0 8px 10px -5px rgba(0,0,0,8%);
}
```

**❌ 错误：**

```css
.t-card.is-shadow-1{
  box-shadow: 0 4px 12px rgba(0,0,0,.15);
}
.t-popup.is-shadow-3{
  box-shadow: 0 12px 32px rgba(0,0,0,.25);
}
```

**为什么：** 三档投影各自对应官方标注的组件（shadow-1 表格 hover、shadow-2 下拉/气泡确认框/选择器、shadow-3 全局提示/消息通知），每档的三层分别承担「接触阴影 + 中距离 + 远距离」。简化成单层后高程关系会失真，且透明度从 5%~12% 提到 15%~25% 会让界面变脏。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开（官方） | 需人工复核 | 需人工复核 | TDesign 官方四个 less 主题文件（_light / _font / _radius / _size / _dark）均未声明任何 @media 断点；qq.design 品牌站亦未公开响应式规范。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less |
| Mobile | < 768px | 组件高度降档（按钮取 --td-comp-size-s 28px 或 xs 24px），间距取 --td-size-4 8px / -5 12px；列表行高 56px | 推导值，非官方，需人工复核 |
| Tablet | 768px ~ 1024px | 组件高度取 --td-comp-size-m 32px，间距取 --td-size-6 16px；卡片双列 | 推导值，非官方，需人工复核 |
| Desktop | ≥ 1024px | 组件高度取 --td-comp-size-m 32px 或 l 36px，间距取 --td-size-6 16px / -8 24px；卡片三列 | 推导值，非官方，需人工复核 |

### 触控目标

- TDesign 组件高度最小档 --td-comp-size-xxxs 16px 显然不是触控尺寸；触屏端建议不低于 --td-comp-size-s 28px。
- 触屏端按钮建议取 --td-comp-size-m 32px 或 l 36px，左右内边距取 --td-comp-paddingLR-l 16px。
- 头像触控目标建议不低于 --td-comp-size-xl 40px（官方提供到 72px 的档位）。
- 列表项行高建议 56px（--td-comp-size-xxxl），官方未声明列表行高，需人工复核。
- 官方四个 less 文件未提供触控目标最小尺寸规范，需人工复核。

### 折叠策略

- 组件高度按 --td-comp-size 十一档逐级降档：Desktop l 36px → Tablet m 32px → Mobile s 28px。
- 间距按 --td-size 刻度降档：Desktop --td-size-8 24px → Tablet --td-size-6 16px → Mobile --td-size-5 12px。
- 组件左右内边距按 --td-comp-paddingLR 降档：xl 24px → l 16px → m 12px。
- 圆角档位保持不变（胶囊 999px 与圆形 50% 在任何断点都保留），这是圆润气质的一致性要求。

### 移动端字号

TDesign 的字号是固定像素值，不随断点缩放：正文 body-medium 14px / 22px 为基准，小正文 body-small 12px / 20px，标题 title-small 14px / 22px、title-medium 16px / 24px。移动端建议正文保持 14px（不低于 12px），标题从 title-medium 16px 降到 title-small 14px。官方未公开移动端字号规范，需人工复核。

## 9. Agent Prompt Guide

### 速查色值表

```css
--qq-blue: #1EBAFC;   /* QQ 品牌主色（官方色板图） */
--qq-yellow: #F9AE08;   /* QQ 标志色1 */
--qq-red: #EA1C26;   /* QQ 标志色2 */
--qq-gray-1: #ADADAD;   /* QQ 辅色1 */
--td-brand: #0052D9;   /* TDesign 品牌可操作色 */
--td-brand-hover: #366EF4;   /* TDesign 品牌 hover */
--td-brand-active: #003CAB;   /* TDesign 品牌 active */
--td-brand-light: #F2F3FF;   /* TDesign 浅色选中态 */
--td-error: #D54941;   /* 错误色 */
--td-warning: #E37318;   /* 告警色 */
--td-success: #2BA471;   /* 成功色 */
--td-text-1: rgba(0,0,0,90%);   /* 主要文字 */
--td-text-2: rgba(0,0,0,60%);   /* 次要文字 */
--td-text-3: rgba(0,0,0,40%);   /* 占位符文字 */
--td-bg-page: #EEEEEE;   /* 页面背景 */
--td-bg-container: #FFFFFF;   /* 容器背景 */
--td-bg-secondary: #F3F3F3;   /* 次级容器 */
--td-border-1: #E8E8E8;   /* 分割线与组件描边 */
--td-border-2: #DDDDDD;   /* 边框与组件边框 */
--td-radius-round: 999px;   /* 胶囊圆角 */
```

### 速查字阶

- display-large / 64px / 600 / 72px —— 超大展示标题
- display-medium / 48px / 600 / 56px —— 展示标题
- headline-large / 36px / 600 / 44px —— 大标题
- headline-medium / 28px / 600 / 36px —— 中标题
- headline-small / 24px / 600 / 32px —— 小标题
- title-extraLarge / 20px / 600 / 28px —— 超大标题
- title-large / 18px / 600 / 26px —— 大标题
- title-medium / 16px / 600 / 24px —— 中标题（卡片标题、会话名称）
- title-small / 14px / 600 / 22px —— 小标题（列表项标题、Tab）
- body-large / 16px / 400 / 24px —— 大正文
- body-medium / 14px / 400 / 22px —— 正文基准（消息、摘要、按钮）
- body-small / 12px / 400 / 20px —— 小正文（时间戳、辅助说明）
- mark-medium / 14px / 600 / 22px —— 强调标记（未读数、关键词）

### 组件一行式

```css
/* 主按钮 */
height:32px;padding:0 16px;border-radius:3px;border:0;background:#0052D9;color:#FFFFFF;font-size:14px;line-height:22px;font-weight:400
/* 主按钮 hover */
background:#366EF4
/* 主按钮 active */
background:#003CAB
/* 主按钮 focus */
background:#D9E1FF
/* 主按钮 disabled */
background:#B5C7FF;color:rgba(0,0,0,26%);cursor:not-allowed
/* 胶囊按钮 */
height:32px;padding:0 16px;border-radius:999px;background:#0052D9;color:#FFFFFF;font-size:14px;line-height:22px
/* 卡片 */
background:#FFFFFF;border-radius:9px;border:1px solid #E8E8E8;padding:16px
/* 卡片 shadow-1 */
box-shadow:0 1px 10px rgba(0,0,0,5%),0 4px 5px rgba(0,0,0,8%),0 2px 4px -1px rgba(0,0,0,12%)
/* 卡片 shadow-2 */
box-shadow:0 3px 14px 2px rgba(0,0,0,5%),0 8px 10px 1px rgba(0,0,0,6%),0 5px 5px -3px rgba(0,0,0,10%)
/* 卡片 shadow-3 */
box-shadow:0 6px 30px 5px rgba(0,0,0,5%),0 16px 24px 2px rgba(0,0,0,4%),0 8px 10px -5px rgba(0,0,0,8%)
/* 输入框 */
height:32px;padding:0 12px;border-radius:3px;border:1px solid #DDDDDD;background:#FFFFFF;font-size:14px;line-height:22px;color:rgba(0,0,0,90%)
/* 输入框占位符 */
color:rgba(0,0,0,40%)
/* 胶囊标签 */
display:inline-flex;align-items:center;height:20px;padding:0 8px;border-radius:999px;background:#F3F3F3;color:rgba(0,0,0,60%);font-size:12px;line-height:20px
/* 标签选中 */
background:#0052D9;color:#FFFFFF
/* 圆形头像 */
width:40px;height:40px;border-radius:50%
/* 列表 hover */
background:#F3F3F3
/* 列表 active */
background:#E8E8E8
/* 列表选中 */
background:#F2F3FF
/* 分割线 */
height:1px;background:#E8E8E8;border:0
/* Tab 选中 */
color:#0052D9;border-bottom:2px solid #0052D9
```

### 可直接复制的 Prompt

1. 做 QQ 品牌页或运营物料：主色用 QQ蓝 #1EBAFC（官方色板图 R30/G186/B252、C82/M11/Y0/K0、PANTONE 2191 C），标志色用 QQ黄 #F9AE08（PANTONE 1235 C）、QQ红 #EA1C26（PANTONE 199 C）、QQ黑 #000000（PANTONE BLACK C），辅色用 QQ灰1 #ADADAD（PANTONE Cool Gray 5C）与 QQ灰2 #D6D6D6（PANTONE Cool Gray 2C）。#1EBAFC 只做主色与关键强调，不铺大面积背景；黄红只在标志与运营场景出现，不要用作按钮或状态色。注意：这是品牌资产色，不是界面 token——做客户端风格界面要改用 TDesign 的 #0052D9，两者在官方来源中并存且不同，引用时必须说明用的是哪一套。
2. 实现 TDesign 风格（QQ 系界面同源）的主按钮：高 32px（--td-comp-size-m）、padding 0 16px（--td-comp-paddingLR-l）、border-radius:3px（--td-radius-default）、border:0、font-size:14px、line-height:22px、font-weight:400、font-family:PingFang SC, Microsoft YaHei, Arial Regular、display:inline-flex + align-items:center + justify-content:center、cursor:pointer。五个状态全部用官方 token——default background:#0052D9 + color:#FFFFFF；hover #366EF4（--td-brand-color-hover = brand-color-6）；active #003CAB（--td-brand-color-active = brand-color-8）；focus #D9E1FF（--td-brand-color-focus = brand-color-2，注意是换背景色不是加 outline，这是 TDesign 的做法）；disabled background:#B5C7FF + color:rgba(0,0,0,26%) + cursor:not-allowed。胶囊按钮把 border-radius 换成 999px（--td-radius-round），这是 QQ 系圆润气质的直接来源。尺寸梯度另有 s 28px / l 36px / xl 40px / xxl 48px 可选，左右内边距对应 --td-comp-paddingLR-m 12px / -l 16px / -xl 24px。
3. 做 TDesign 风格的卡片与投影：background:#FFFFFF（--td-bg-color-container）、border-radius:9px（--td-radius-large）、border:1px solid #E8E8E8（--td-border-level-1-color）、padding:16px（--td-size-6）；hover 背景换 #F3F3F3、active 换 #E8E8E8。投影必须照抄官方三档复合阴影，不要简化成单层——shadow-1 是 box-shadow:0 1px 10px rgba(0,0,0,5%), 0 4px 5px rgba(0,0,0,8%), 0 2px 4px -1px rgba(0,0,0,12%)（官方注释：基础/下层投影，表格 hover 用）；shadow-2 是 0 3px 14px 2px rgba(0,0,0,5%), 0 8px 10px 1px rgba(0,0,0,6%), 0 5px 5px -3px rgba(0,0,0,10%)（中层投影，下拉菜单/气泡确认框/选择器用）；shadow-3 是 0 6px 30px 5px rgba(0,0,0,5%), 0 16px 24px 2px rgba(0,0,0,4%), 0 8px 10px -5px rgba(0,0,0,8%)（上层投影，全局提示/消息通知用）。弹窗类组件另加内描边 inset 0 .5px 0 #DCDCDC。
4. 实现 TDesign 的文字层级：全部用纯黑加透明度，不要写 #333333 / #666666 这类灰阶 hex——TDesign 官方是 --td-font-gray-1 到 -4 四档黑色透明度。主要文字 rgba(0,0,0,90%)、次要文字 rgba(0,0,0,60%)、占位符与说明 rgba(0,0,0,40%)、禁用 rgba(0,0,0,26%)、水印 rgba(0,0,0,10%)、反色 #FFFFFF；深底上的文字用 --td-font-white-1 到 -4（rgba(255,255,255,100% / 55% / 35% / 22%)）。字重只有两档：标题与标记用 600，正文与链接用 400，不要引入 500 或 700。会话列表的三级字阶是——名称 title-medium 16px / 24px / 600 / rgba(0,0,0,90%)；摘要 body-medium 14px / 22px / 400 / rgba(0,0,0,60%)；时间 body-small 12px / 20px / 400 / rgba(0,0,0,40%)。行高用绝对像素不用倍数（14px 配 22px、16px 配 24px、20px 配 28px、24px 配 32px）。
5. 做 QQ 系圆润风格的标签、头像与 Tab：胶囊标签 display:inline-flex + align-items:center、height:20px（--td-comp-size-xxs）、padding:0 8px（--td-comp-paddingLR-s）、border-radius:999px（--td-radius-round）、background:#F3F3F3（--td-bg-color-secondarycontainer，注意是次级容器不是页面背景 #EEEEEE）、color:rgba(0,0,0,60%)、font-size:12px / line-height:20px（--td-font-body-small）；选中态 background:#0052D9 + color:#FFFFFF；浅选中 background:#F2F3FF + color:#0052D9、hover 换 #D9E1FF；禁用态 background:#EEEEEE + color:rgba(0,0,0,26%)；强调标签（未读数、关键词高亮）用 mark-medium 14px / 22px / 600。头像 border-radius:50%（--td-radius-circle），尺寸取 40px（--td-comp-size-xl），另有 20/24/28/32/36/48px 档。Tab 高 40px（--td-comp-size-xl）、padding 0 16px、font-size:14px / 22px / 600（--td-font-title-small）、默认 color:rgba(0,0,0,60%)、hover 换 #F3F3F3 背景、选中 color:#0052D9 + border-bottom:2px solid #0052D9。间距用 --td-size 刻度（2/4/6/8/12/16/20/24px），不必强制 8px 倍数。

### 需人工复核项

- QQ蓝 #1EBAFC —— **官方色板图实测，本次用 read_image 工具实际查看原始 PNG**（2402×2168px），图上标注 R: 30 / G: 186 / B: 252、C: 82 / M: 11 / Y: 0 / K: 0、PANTONE 2191 C、#1EBAFC，标注为「主色」。来源：https://qq.design/brand/BrandDesign/Color/ 与 https://qzonestyle.gtimg.cn/qzone/qzact/act/external/qdesign/Brand/BrandDesign/Color/Color_1_1.png
- QQ黄 #F9AE08 / QQ红 #EA1C26 / QQ黑 #000000 / QQ灰1 #ADADAD / QQ灰2 #D6D6D6 —— 同一张官方色板图实测，图上分别标注为标志色1 / 标志色2 / 标志色3 / 辅色1 / 辅色2，并给出 RGB、CMYK 与 PANTONE 编号（1235 C / 199 C / BLACK C / Cool Gray 5C / Cool Gray 2C）。来源：https://qzonestyle.gtimg.cn/qzone/qzact/act/external/qdesign/Brand/BrandDesign/Color/Color_1_1.png
- TDesign 品牌色 #0052D9 与状态档（hover #366EF4 / active #003CAB / disabled #B5C7FF / focus #D9E1FF / light #F2F3FF / light-hover #D9E1FF）—— **来自腾讯 TDesign 官方 token（QQ 系界面同源），不等同于 QQ 客户端实测**。本次实际抓取 _light.less（HTTP 200）确认 --td-brand-color 指向 --td-brand-color-7 #0052D9。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- TDesign 功能色（错误 #D54941 / 告警 #E37318 / 成功 #2BA471 及各自 hover / active / light 档）—— 来自腾讯 TDesign 官方 token（QQ 系界面同源）。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- TDesign 文字色用黑色加透明度（primary rgba(0,0,0,90%) / secondary rgba(0,0,0,60%) / placeholder rgba(0,0,0,40%) / disabled rgba(0,0,0,26%) / watermark rgba(0,0,0,10%) / anti #FFFFFF）与深底白字四档（rgba(255,255,255,100% / 55% / 35% / 22%)）—— 来自腾讯 TDesign 官方 token（QQ 系界面同源）。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- TDesign 背景与线条（页面 #EEEEEE / 容器 #FFFFFF / 容器 hover #F3F3F3 / 容器 active #E8E8E8 / 次级容器 #F3F3F3 / 组件 #E8E8E8 / 分割线 #E8E8E8 / 边框 #DDDDDD / 灰阶 1~14 #F3F3F3~#181818）—— 来自腾讯 TDesign 官方 token（QQ 系界面同源）。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- TDesign 圆角七档（small 2px / default 3px / medium 6px / large 9px / extraLarge 12px / round 999px / circle 50%）—— 本次实际抓取 _radius.less（HTTP 200），文件全文仅这七条 token。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_radius.less
- TDesign 间距 16 档（--td-size-1 2px 到 --td-size-16 72px）、组件高度 11 档（--td-comp-size-xxxs 16px 到 -xxxxxl 72px）、组件左右/上下内边距 7 档、组件间距 9 档、弹出层边距 5 档 —— 本次实际抓取 _size.less（HTTP 200），文件全文给出全部 token。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less
- TDesign 字阶 19 级（display-large 64px/72px 到 link-large 16px/24px）与字重两档规则（title/headline/display/mark 级 600，body/link 级 400）—— 本次实际抓取 _font.less（HTTP 200），文件全文给出 --td-font-size-* 与 --td-line-height-* 与 --td-font-* 三组 token。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less
- TDesign 字体族（--td-font-family: PingFang SC, Microsoft YaHei, Arial Regular；--td-font-family-medium: PingFang SC, Microsoft YaHei, Arial Medium）与官方说明「TDesign 共分为两种字重：加粗体和常规体；macOS 苹方 Semibold 对应 Windows 微软雅黑 bold」—— 来自腾讯 TDesign 官方 token（QQ 系界面同源）。**QQ 官方品牌站 qq.design 未公开界面字体栈，本表 stack 不是 QQ 客户端实测，需人工复核。** 来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less 与 https://tdesign.tencent.com/source
- TDesign 投影三档（shadow-1 / shadow-2 / shadow-3）与内描边（inset 0 .5px 0 #DCDCDC 四方向）、表格阴影色 rgba(0,0,0,8%)、遮罩三档（active rgba(0,0,0,60%) / disabled rgba(255,255,255,60%) / background rgba(255,255,255,96%)）—— 来自腾讯 TDesign 官方 token（QQ 系界面同源），官方注释给出了每档投影的适用组件。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- 深色模式全部 19 组配对 —— **官方一手深色值，非推导**。本次实际抓取 _dark.less（HTTP 200）：文字 rgba(255,255,255,90% / 55% / 35% / 22%)、品牌 #4582E6（--td-brand-color 指向 brand-color-8）、hover #2667D4、active #699EF5、浅选中 #1B2F51、错误 #C64751、告警 #CF6E2D、成功 #059465、页面 #181818、容器 #242424、容器 hover #2C2C2C、容器 active #4B4B4B、分割线 #393939、边框 #5E5E5E、遮罩 rgba(0,0,0,40%)、滚动条轨道 #333333。**注意深色模式下品牌色反转：浅色用 brand-color-7，深色用 brand-color-8。** 来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less
- TDesign 是腾讯通用设计系统，不等同于 QQ 客户端 —— 本文档所有标注「TDesign」的色值、字号、圆角、间距、阴影均来自腾讯官方 tdesign-common 仓库，**引用时必须写明「来自腾讯 TDesign 官方 token（QQ 系界面同源）」，不得声称为 QQ 客户端实测**。QQ 客户端自身未公开独立 token 文件，需人工复核。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- QQ 品牌蓝 #1EBAFC 与 TDesign 品牌色 #0052D9 的关系 —— 两个蓝在官方来源中并存且不同：#1EBAFC 来自 qq.design 品牌颜色规范（品牌资产色），#0052D9 来自 TDesign（界面 token）。**本文档两者都保留并分别标注用途（品牌页 vs 客户端风格界面），需人工复核 QQ 客户端实际使用的是哪一个。** 来源：https://qq.design/brand/BrandDesign/Color/ 与 https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- qq.design 品牌站的其它规范页面（字体、图形、布局）—— 本次尝试抓取 https://qq.design/brand/BrandDesign/Color/ 时 web_fetch 超时（30s），未能取得 HTML 正文；品牌色值改由已保存的官方色板图 PNG 通过 read_image 逐值读取。**qq.design 的字体规范、图形规范、布局规范页面本次未能抓取，需人工复核。** 来源：https://qq.design/brand/BrandDesign/Color/
- 输入框的 hover 与 focus 边框色 —— 官方 TDesign 四个 less 文件未为输入框单独声明 hover / focus 边框色；本文档 input 组件的 hover 与 focus 态标为「官方未公开，需人工复核」，error 态用 --td-error-color #D54941 为官方值。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- 会话列表行高 56px、头像 40×40px、列表项内边距 0 16px、摘要与时间的具体组合 —— **为推荐值，非官方，需人工复核**。TDesign 未提供 IM 会话列表专用 token，也未声明列表行高。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less
- 会话列表选中态背景 #F2F3FF —— 本文档用 --td-brand-color-light（官方浅选中色）作为会话列表选中背景；TDesign 未为会话列表单独声明选中态，需人工复核。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- 响应式断点（<768px / 768~1024px / ≥1024px）—— **为推导值，非官方，需人工复核**。TDesign 官方四个 less 主题文件均未声明任何 @media 媒体查询；qq.design 品牌站亦未公开响应式规范。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less
- 触控目标最小尺寸 —— 官方 TDesign 未提供触控目标规范；本文档 touch 条目基于 --td-comp-size 十一档（最小 16px 显然非触控尺寸）与常用档位推导，需人工复核。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less
- preview.light 的 17 个键 —— 全部取自 TDesign 官方 _light.less 一手值：bg #EEEEEE / surface #FFFFFF / text rgba(0,0,0,90%) / text2 rgba(0,0,0,60%) / text3 rgba(0,0,0,40%) / line #E8E8E8 / fill #F3F3F3 / fill_hover #F3F3F3 / fill_active #E8E8E8 / primary #0052D9 / primary_hover #366EF4 / primary_active #003CAB / on_primary #FFFFFF / primary_tint #F2F3FF / input_bg #FFFFFF / elev1 = shadow-1 / elev2 = shadow-2。**注意：fill 与 fill_hover 都填了 #F3F3F3（--td-gray-color-1），因为 TDesign 的容器 hover 背景与次级容器背景同值——这是官方 token 的实际取值，不是笔误。** 来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- preview.dark 的 17 个键 —— 全部取自 TDesign 官方 _dark.less 一手值：bg #181818 / surface #242424 / text rgba(255,255,255,90%) / text2 rgba(255,255,255,55%) / text3 rgba(255,255,255,35%) / line #393939 / fill #2C2C2C / fill_hover #2C2C2C / fill_active #4B4B4B / primary #4582E6 / primary_hover #2667D4 / primary_active #699EF5 / on_primary #FFFFFF / primary_tint #1B2F51 / input_bg transparent / elev1 = 深色 shadow-1 / elev2 = 深色 shadow-2。来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less
- 预览页 metrics（btn_h 32px / btn_pad 0 16px / btn_fs 14px / btn_fw 400 / r_btn 3px / r_card 9px / r_inp 3px / inp_h 32px / inp_fs 14px / inp_pad 12px / nav_h 48px / tab_h 40px / tab_fs 14px / gap 16px / card_pad 16px）—— btn_h 32px（--td-comp-size-m）、btn_pad 0 16px（--td-comp-paddingLR-l）、btn_fs 14px（--td-font-body-medium）、r_btn 3px（--td-radius-default）、r_card 9px（--td-radius-large）、r_inp 3px、inp_h 32px、inp_pad 12px（--td-comp-paddingLR-m）、tab_h 40px（--td-comp-size-xl）、gap 16px（--td-size-6）、card_pad 16px 均为官方 token 值；**nav_h 48px（--td-comp-size-xxl）与 tab_fs 14px（--td-font-title-small）为按官方组件高度与字阶取的推荐值，需人工复核。** 来源：https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less 与 https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less

### 来源

- https://qq.design/brand/BrandDesign/Color/
- https://qzonestyle.gtimg.cn/qzone/qzact/act/external/qdesign/Brand/BrandDesign/Color/Color_1_1.png
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_light.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_dark.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_font.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_radius.less
- https://raw.githubusercontent.com/Tencent/tdesign-common/develop/style/web/theme/_size.less
- https://tdesign.tencent.com/source
