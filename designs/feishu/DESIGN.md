# 飞书 DESIGN.md

> 蓝白秩序里为文档与协作留白的效率界面

> 目录：`designs/feishu/` · 分类：工具与效率

## 1. Visual Theme & Atmosphere

飞书的气质是「文档与协作」而不是「审批与打卡」。它的界面骨架是白底 + 中性灰阶 + 一条贯穿全局的蓝色强调线：品牌色 #1456F0（官方字体页明文写出）只出现在链接文字、button 文字和部分菜单的选中态文字上——官方把品牌色的应用场景限定为这三类，意味着蓝色在飞书里是「可跳转 / 可操作」的语义标记，而不是大面积的主题铺色。这与钉钉形成第一重差异：钉钉的 #007FFF 更饱和、铺得更满，强调的是组织与流程的临场感。

中性色体系是飞书最扎实的一层。官方灰阶色板包含从白到黑 14 个颜色，其中黑、白为无彩色，灰色中融入一定量蓝色以提升阅读体验；官方还明确限定了使用规则——同一页面文字颜色不应超过三种（特殊场景最多四种）：一级标题与正文用 N900、二级标题与二级正文用 N600、输入框引导语与提示文字用 N500、Disable 状态用 N400。背景色常规模式限定为 N50 / N100 / N200 三种；可交互控件描边用 N400、卡片描边用 N300；分割线是 N900 的 15% 透明度，hover 8%、press 12%。这套规则的存在说明飞书的设计语言是「用规则替代装饰」。

形态语言是「面积越大圆角越大」的连续梯度：Radius-XS 4px 给标签与复选框等原子组件，Radius-S 6px 给按钮、输入框与全局提示，Radius-M 8px 给工具栏与应用卡片等小型容器，Radius-L 10px 给承载复杂内容的大卡片与全屏模态页，Radius-XL 全圆角只给需要聚焦、提升点击率的按钮。官方还补了一条纪律：同一界面中建议不要使用超过 2 种圆角类型。投影整体「比较轻量」，并且官方明确给出了 PC 端 shadow-down 的完整参数表（S1 到 S5，色值 #1F2327，X 恒为 0px，Y 从 1px 递增到 6px，Blur 从 2px 到 12px，Spread 从 -2px 到 -10px，transparency 从 2% 到 6%）。

与钉钉的第二重差异在信息载体的重心：飞书的核心界面是文档、多维表格、消息卡片与协作光标，消息卡片有专门的官方设计规范（标题 16px Medium、标题与内容间距 12px、组件间距 16px、普通文本 14px #1F2329、超链接 #1C4CBA、文本列表 12px #646A73）；钉钉的核心界面是审批流、打卡、考勤与组织架构，卡片协议只给语义 token ID 而不固定色值。飞书的规范是「给数值」，钉钉的规范是「给变量名」——这本身就说明飞书面向协作内容的确定性渲染，钉钉面向多端主题的动态解析。

**关键词：** 文档优先 / 蓝白秩序 / 中性灰阶 14 级 / 轻量投影 / 圆角梯度 / 消息卡片 / 规则替代装饰 / 大量留白

**情绪：** 冷静 / 有序 / 高效 / 克制 / 协作感

**信息密度：** 中高但留白充足：桌面端消息列表一屏 10~14 行（行高约 48~56px），文档正文区行高 1.6~1.8；消息卡片标题 16px、正文 14px、备注 12px，标题与内容间距 12px、组件间距 16px；官方要求同一页面文字颜色不超过三种。

**设计哲学：**

- 品牌色只标记「可跳转与可操作」：链接文字、button 文字、部分菜单选中态文字，仅此三类。
- 用规则替代装饰：文字颜色、背景色、描边、分割线、hover/press 透明度全部有官方限定取值范围。
- 面积越大圆角越大：4 / 6 / 8 / 10px 与全圆角构成一条连续梯度，同一界面不超过 2 种圆角。
- 投影整体轻量：只表达高程，不表达装饰，参数表 S1~S5 由官方给出。
- 中性色带蓝调：14 级灰阶融入一定量蓝色，为界面提供更好的阅读体验。
- 同一页面文字颜色不超过三种，最多四种——靠规则而不是靠设计师克制。

**Key Characteristics:**

- 品牌色 #1456F0（官方字体页明文）：仅用于链接文字、button 文字和部分菜单的选中态文字。
- 正文墨色 #1F2329（N900）、二级文字 #646A73（N600）、三级 #8F959E（N500）、禁用 #BBBFC4（N400），均为官方字体页给出。
- 消息卡片正文色 #1F2329、超链接 #1C4CBA、文本列表灰 #646A73，均为官方消息卡片规范给出。
- 圆角梯度 Radius-XS 4px / Radius-S 6px / Radius-M 8px / Radius-L 10px / Radius-XL 全圆角，官方样式页给出。
- PC 端投影 shadow-down 色值 #1F2327，S1~S5 参数：Y 1/2/3/4/6px，Blur 2/4/6/8/12px，Spread -2/-4/-6/-8/-10px，transparency 2/2/5/6/%。
- 字重仅三档：Regular 400、Medium 500、Semibold 600（仅大标题加粗使用），官方字体页给出。
- 分割线为 N900 的 15% 透明度，hover 态 8%、press 态 12%（官方小程序样式页给出）。
- 卡片描边 N300、1px 内描边；可交互控件描边 N400（官方给出）。
- 间距以 4px 为元素单位扩展（官方小程序样式页给出）；带投影卡片间距 16px、不带投影 12px（官方卡片页给出）。
- 按钮高度梯度 20 / 24 / 28 / 32 / 36 / 48px，Medium 28px 为最常见尺寸（官方按钮页给出）。
- 文字按钮默认无底色，交互状态才有背景底色，交互热区大于内容区域（官方文字按钮页给出）。

## 2. Color Palette & Roles

飞书是本次四个品牌中官方公开度最高的一个。本次实际抓取了官方来源 https://open.feishu.cn/document/design-specification/design-language/style 、 https://open.feishu.cn/document/design-specification/design-language/font 、 https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications （均 HTTP 200，但 open.feishu.cn 域为前端渲染，抓取结果只有标题）——因此改用同源镜像域 open.larkenterprise.com / open.larksuite.com / open.larkoffice.com 抓取到正文，成功提取到官方数值：品牌色 #1456F0、灰阶 #1F2329 / #646A73 / #8F959E / #BBBFC4、圆角 4/6/8/10px 与全圆角、投影 S1~S5 参数表（色值 #1F2327）、字重 400/500/600、消息卡片 16px/14px/12px 与 #1F2329/#1C4CBA/#646A73、间距 12px/16px、描边 N300/N400、分割线 N900 15% / hover 8% / press 12%、按钮高度 20~48px。**注意：本研究数据 tokens-b.json 中的 primary #3370FF 来自第三方仓库（riba2534/feishu-cli），非官方；官方字体页明文的品牌色是 #1456F0，已据此更正。** 功能色（blue 家族的具体色阶值）官方色板以图片给出，未能提取 hex，仍标为需人工复核。

### 品牌与功能色

品牌色 #1456F0 为官方字体页明文写出，官方把它的应用场景限定为「链接文字、button 文字和部分菜单的选中态文字」。第三方仓库给出的 #3370FF 属 blue 家族 -600 档，非官方，已更正。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand-blue | `#1456F0` | 主品牌色（官方字体页明文）：链接文字、button 文字、部分菜单选中态文字——仅此三类场景 | [来源](https://open.larkenterprise.com/document/design-specification/design-language/font) |
| link-blue | `#1C4CBA` | 消息卡片超链接文字色（官方消息卡片规范明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| blue-family-600 | `#3370FF` | blue 家族 -600 档（第三方仓库引用官方色系家族，第三方来源，非官方，需人工复核） | [来源](https://github.com/riba2534/feishu-cli/blob/a7bb5c905064062576080382e0bc4cc339871c53/skills/feishu-cli-visual/references/workflows/dataviz/references/palette.md) |
| state-green | `#34C724` | 彩色标题「绿色代表完成 / 成功」（官方消息卡片规范给出语义，具体 hex 来自第三方，需人工复核） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| state-red | `#F54A45` | 彩色标题「红色代表错误 / 异常」（语义官方给出，hex 来自第三方，需人工复核） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| state-orange | `需人工复核` | 彩色标题「橙色代表警告 / 警示」：官方给出语义，未给 hex | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| state-grey | `需人工复核` | 彩色标题「灰色代表失效」：官方给出语义，未给 hex | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |

### 中性色（官方灰阶，融入蓝调）

官方灰阶色板包含从白到黑 14 个颜色，黑白为无彩色，灰色中融入一定量蓝色。官方字体页明文给出 N900 / N600 / N500 / N400 四个文字色值；N00 / N100 / N200 / N300 官方只给代号未给 hex。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| N900 text-primary | `#1F2329` | 一级标题与正文；消息卡片普通文本色（官方明文） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/font) |
| N800 icon-primary | `#2B2F36` | 一级图标色（官方图标页） | [来源](https://open.feishu.cn/document/design-specification/design-language/icon) |
| N600 text-secondary | `#646A73` | 二级标题与二级正文；消息卡片文本列表 / 备注色（官方明文） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/font) |
| N500 text-tertiary | `#8F959E` | 输入框引导语、提示文字、辅助信息；三级图标与 tab 未选中图标（官方明文） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/font) |
| N400 disabled | `#BBBFC4` | Disable 状态文字与图标；可交互控件（输入框、选择器）描边色（官方明文） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/font) |
| N300 card-border | `需人工复核` | 卡片描边色（官方只给代号 N300，未给 hex） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| N200 bg | `需人工复核` | 背景色第三档（官方常规模式限定 N50 / N100 / N200 三种，未给 hex） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| N100 bg | `需人工复核` | 背景色第二档（官方未给 hex） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| N00 bg-white | `#FFFFFF` | 页面与卡片背景白；深色模式对应 bg-white 的 #1A1A1A（官方卡片颜色枚举） | [来源](https://raw.githubusercontent.com/larksuite/cli/main/skills/lark-im/references/card/resource/colors.md) |

### 分割线与交互状态色（官方透明度规则）

官方小程序样式页把分割线与 hover / press 全部定义为 N900 的不同透明度，这是飞书最可执行的一条色彩规则。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| divider | `rgba(31,35,41,0.15)` | 分割线：N900 的 15% 透明度（官方明文；N900 = #1F2329） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| hover-fill | `rgba(31,35,41,0.08)` | Hover 态背景：N900 的 8% 透明度（官方明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| press-fill | `rgba(31,35,41,0.12)` | Press 按压态背景：N900 的 12% 透明度（官方明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| selected-fill | `rgba(20,86,240,0.08)` | 列表选中项背景：品牌蓝 #1456F0 的 8% 透明度（官方 ae.feishu.cn 列表页给出） | [来源](https://ae.feishu.cn/hc/zh-CN/articles/602306360669) |
| shadow-base | `#1F2327` | PC 端 shadow-down 投影色值（官方样式页明文，与正文墨色 #1F2329 略有差异） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |

### 官方圆角与投影参数（非色值 token）

以下五档圆角与五级投影为官方样式页明文给出，是本次抓取中价值最高的一手数据。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Radius-XS | `需人工复核` | 4px：标签 Tag、复选框、卡片内信息组、Doc 表格外框、菜单 item（官方给尺寸，无色值） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| Radius-S | `需人工复核` | 6px：矩形按钮、输入框、下拉选择、下拉菜单、常驻提示、临时提示、文字/图标按钮 hover 背景色块（官方给尺寸） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| Radius-M | `需人工复核` | 8px：工具栏、应用卡片、对话框、弹窗、穿梭框、气泡卡片、Tooltips、菜单面板、卡片 Card（官方给尺寸） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| Radius-L | `需人工复核` | 10px：承载较复杂内容的大卡片容器、全屏模态页面、列表 list（官方给尺寸） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| Radius-XL | `需人工复核` | 全圆角：全圆角按钮、悬浮按钮——需要聚焦、提升点击率的组件（官方给形态） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |

### 深色模式（Dark Mode）

飞书官方未在设计语言页公开完整的深色 UI token 表；但官方卡片颜色枚举明确给出 bg-white 的深色值为 #1A1A1A，官方灰阶规则（融入蓝调、14 级）也适用于深色。以下深色值为按官方 bg-white 深色值与灰阶规则推导，非官方完整深色规范，需人工复核。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| bg-white / N00 | `#FFFFFF` | `#1A1A1A` | [来源](https://raw.githubusercontent.com/larksuite/cli/main/skills/lark-im/references/card/resource/colors.md) |
| text-primary / N900 | `#1F2329` | `#E8E9EB` | — |
| text-secondary / N600 | `#646A73` | `#A0A4AA` | — |
| text-tertiary / N500 | `#8F959E` | `#73787E` | — |
| disabled / N400 | `#BBBFC4` | `#4E5258` | — |
| brand-blue | `#1456F0` | `#4C83FF` | — |
| link-blue | `#1C4CBA` | `#6E9BFF` | — |
| divider | `rgba(31,35,41,0.15)` | `rgba(255,255,255,0.12)` | — |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Lark Circular", "Helvetica Neue", Arial, sans-serif;
```

数字专用字体族：

```css
font-family: "Lark Circular", "DIN Alternate", "Helvetica Neue", Arial, sans-serif;
```

官方字体页（open.larkenterprise.com 镜像，正文已抓到）给出的是**字重规范**而非字体族：「飞书在 Mac 里只出现 Regular『代码400』和 Medium『代码500』的两种字体重量，大标题类型加粗会使用 semibold『代码600』」。具体字体族名称官方页面以图片渲染，未能提取文本，需人工复核。本表 stack 为按 macOS / Windows 中文系统字体惯例整理的推荐值；digits 栈优先 Lark Circular（飞书自家拉丁字体，第三方实测 feishu.cn 使用 Lark Circular + PingFang SC），用于消息计数、时间戳、表格数字，保证等宽对齐。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| card-title | 16px | 500 | 24px | 消息卡片标题：官方明文「标题文本为 16px Medium」 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| card-body | 14px | 400 | 22px | 消息卡片普通文本：官方明文「普通文本字号均为 14px」；也用于列表与常规正文 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| card-note | 12px | 400 | 18px | 消息卡片文本列表 / 备注：官方明文「字号 12px，颜色 #646A73」 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| heading-0 | 30px | 600 | 38px | 卡片文本尺寸枚举 heading-0 特大标题（官方 plain-text 组件枚举） | [来源](https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text) |
| heading-1 | 24px | 600 | 32px | 一级标题（官方 plain-text 组件枚举 heading-1） | [来源](https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text) |
| heading-2 | 20px | 500 | 28px | 二级标题（官方 plain-text 组件枚举 heading-2） | [来源](https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text) |
| heading-3 | 18px | 500 | 26px | 三级标题（官方 plain-text 组件枚举 heading-3） | [来源](https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text) |
| heading-4 | 16px | 500 | 24px | 四级标题（官方 plain-text 组件枚举 heading-4，与 heading 同为 16px） | [来源](https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text) |
| x-small | 10px | 400 | 14px | 卡片文本尺寸枚举 x-small：仅用于标签角标等极小辅助信息（官方枚举） | [来源](https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text) |
| doc-body | 16px | 400 | 28px | 云文档正文：推荐值，官方未在设计语言页给出文档正文行高，需人工复核 | — |

### 排版原则

- 字重只有三档：Regular 400、Medium 500、Semibold 600，且 600 仅用于大标题加粗——官方明文。
- 消息卡片字阶固定三级：标题 16px Medium、正文 14px Regular、备注 12px，颜色分别是 #1F2329 与 #646A73。
- 同一页面文字颜色不超过三种，特殊场景最多四种——官方明文限定。
- 一级标题与正文用 N900 #1F2329，二级用 N600 #646A73，提示用 N500 #8F959E，禁用用 N400 #BBBFC4。
- 标题字阶按 30 / 24 / 20 / 18 / 16px 五级递减（官方卡片文本枚举），不要自造 22px / 26px。
- 超链接统一 #1C4CBA，与品牌色 #1456F0 分工：#1456F0 给 button 与菜单选中，#1C4CBA 给正文内链接。

## 4. Component Stylings

### 消息卡片 Message Card

飞书最核心的信息载体，也是它与钉钉差异最明显的组件：官方为消息卡片单独出了设计规范，给出完整数值。

| 状态 | 表现 |
|---|---|
| 常规标题 | 标题 16px Medium，颜色 #1F2329；适用于常规场景，无需重点强调指引的卡片（官方明文） |
| 彩色标题 | 可配置为应用品牌色或语义色：绿色代表完成/成功、橙色代表警告/警示、红色代表错误/异常、灰色代表失效（官方明文） |
| 彩色标题使用限制 | 适合群聊中使用；建议单聊中尽量使用常规标题，若需彩色标题须避免每张卡片都带，以免重复高亮失去重点（官方明文） |
| 普通文本 | 14px，颜色 #1F2329；超链接文字颜色 #1C4CBA；支持加粗、删除线、Emoji、@用户（官方明文） |
| 文本列表 / 备注 | 限定为小字号灰色文本，12px，颜色 #646A73（官方明文） |
| 结构间距 | 标题与内容间距 12px；内容区组件之间间距 16px（官方明文） |

```css
.msg-card{
  background:#FFFFFF;
  border-radius:8px;           /* Radius-M 卡片 Card */
  border:1px solid #DEE0E3;    /* N300 卡片描边，hex 需人工复核 */
  padding:12px 16px;
}
.msg-card .title{font-size:16px;font-weight:500;color:#1F2329;line-height:24px}
.msg-card .title.is-color{color:#1456F0}
.msg-card .body{font-size:14px;font-weight:400;color:#1F2329;line-height:22px;margin-top:12px}
.msg-card .body a{color:#1C4CBA}
.msg-card .note{font-size:12px;color:#646A73;line-height:18px;margin-top:16px}
```

- 标题与内容间距固定 12px，内容区组件之间固定 16px——这两个数字是官方明文，不要改成 8px / 12px。
- 彩色标题不要每张卡片都用，官方明确警告「以免重复高亮失去重点强调的作用」。
- 文本列表样式被官方限定为「小字号灰色文本」，字号 12px、颜色 #646A73，不可改成正文色。
- N300 卡片描边的具体 hex 官方只给代号，本例填 #DEE0E3 为推荐值，需人工复核。

### 按钮 Button

官方给出完整高度梯度与三种类型区分。Medium 28px 是最常见尺寸。

| 状态 | 表现 |
|---|---|
| default | Medium 高度 28px（最常见），圆角 Radius-S 6px；按钮组中两按钮间距通常为 12px（官方明文） |
| hover | 官方文字按钮页明文：默认状态下无底色，交互状态才有背景底色；交互热区大于内容区域 |
| pressed | 按压态背景为 N900 的 12% 透明度（官方小程序样式页给出） |
| disabled | 文字与图标使用 N400 #BBBFC4（官方明文：Disable 状态使用 N400） |
| 尺寸梯度 | ExtraSmall 20px / Small 24px / Medium 28px（最常见）/ Large 32px（极少使用）/ ExtraLarge 36px（飞书内暂未发现场景）/ 悬浮按钮 Large 48px、Medium 40px、Small 36px（官方明文） |

```css
.btn{
  height:28px;padding:0 12px;
  border-radius:6px;           /* Radius-S */
  border:1px solid #BBBFC4;    /* N400 可交互控件描边 */
  background:#FFFFFF;color:#1F2329;
  font-size:14px;font-weight:500;line-height:1;
  display:inline-flex;align-items:center;justify-content:center;
}
.btn-primary{background:#1456F0;border-color:#1456F0;color:#FFFFFF}
.btn-text{background:transparent;border-color:transparent;color:#1456F0}
.btn-text:hover{background:rgba(31,35,41,0.08)}
.btn-text:active{background:rgba(31,35,41,0.12)}
.btn[disabled]{color:#BBBFC4;border-color:#BBBFC4;cursor:not-allowed}
```

- 按钮圆角固定 Radius-S 6px；只有全圆角按钮与悬浮按钮用 Radius-XL 全圆角。
- 按钮组间距：Medium 尺寸两按钮间距 12px，Small 尺寸两按钮间距 8px（官方明文）。
- 官方明文：「按钮尺寸应与头像尺寸保持一致，交互遵循基础按钮次级 default 样式」。
- Button_Link 与 Button_Text 的区别：Link 表示不强调操作的跳转或需节约空间，Text 强调操作且无视觉/空间利用率影响。

### 卡片容器 Card

官方卡片页给出完整的背景 / 圆角 / 描边 / 投影四要素与三档投影选择规则。

| 状态 | 表现 |
|---|---|
| 无投影 | 多个小卡片或嵌套卡片场景，通过描边、背景划分层级（官方明文） |
| 小投影 Shadow-S-down（S1） | 应用卡片、功能入口、消息提示等（官方明文场景；参数 X 0 / Y 1px / Blur 2px / Spread -2px / transparency 2% / 色值 #1F2327） |
| 中投影 Shadow-M-down（S2） | 官方卡片页列为小投影档的第二选择；Hover & Pressed 态由 Border N300 升级为 Border N300 + Shadow-M（官方明文） |
| 大投影 Shadow-L-down（S3） | Banner、邀请卡片等大面积卡片；拖拽态透明度 95% 并使用 Shadow-L-down 加重选择视觉效果（官方明文） |
| 间距规则 | 带投影的卡片之间建议 16px，不带投影的卡片之间建议 12px（官方明文） |

```css
.card{
  background:#FFFFFF;
  border-radius:8px;                 /* Radius-M 卡片 Card */
  border:1px solid #DEE0E3;          /* N300 1px 内描边，hex 需人工复核 */
}
.card.is-s1{box-shadow:0 1px 2px -2px rgba(31,35,39,0.02)}
.card.is-s2{box-shadow:0 2px 4px -4px rgba(31,35,39,0.02)}
.card.is-s3{box-shadow:0 3px 6px -6px rgba(31,35,39,0.05)}
.card.is-dragging{opacity:.95;box-shadow:0 3px 6px -6px rgba(31,35,39,0.05)}
```

- 官方投影参数表（PC 端 shadow-down，色值 #1F2327）：S1 X0/Y1/Blur2/Spread-2/2%；S2 X0/Y2/Blur4/Spread-4/2%；S3 X0/Y3/Blur6/Spread-6/5%；S4 X0/Y4/Blur8/Spread-8/6%；S5 X0/Y6/Blur12/Spread-10/（transparency 需人工复核）。
- 官方明文：投影如已足够区分层级，则可不增加描边或分割线。
- 官方明文：卡片背景色与页面背景色需要有足够对比度，避免卡片与页面融为一体。
- 无投影时可用蓝色外框与背景区分，通常用于多个卡片并排且需加重选择状态的情况。

### 输入框 Input

Radius-S 6px，描边用 N400；引导语用 N500。官方未公开输入框高度。

| 状态 | 表现 |
|---|---|
| default | 圆角 Radius-S 6px，描边 N400（#BBBFC4 官方给 hex）；占位符文字 N500 #8F959E（官方明文） |
| focus | 官方未公开，需人工复核（推荐：描边切换为品牌蓝 #1456F0） |
| filled | 输入文字 N900 #1F2329 |
| disabled | 文字与描边使用 N400 #BBBFC4（官方明文：Disable 状态使用 N400） |

```css
.input{
  height:32px;padding:0 12px;
  border-radius:6px;            /* Radius-S 输入框 */
  border:1px solid #BBBFC4;     /* N400 可交互控件描边 */
  background:#FFFFFF;
  font-size:14px;color:#1F2329;
}
.input::placeholder{color:#8F959E}  /* N500 输入框引导语 */
.input[disabled]{color:#BBBFC4;border-color:#BBBFC4}
```

- 输入框圆角固定 Radius-S 6px，与按钮同档——官方把「矩形按钮、输入框、全局提示」归为同一圆角档。
- 占位符颜色必须是 N500 #8F959E，官方把它定义为「输入框引导语、提示文字、辅助信息」。
- 高度 32px 为推荐值（对应 Large 按钮高度档），官方未公开输入框高度，需人工复核。

### 列表项 List Item

消息列表、文档树、表格行的通用形态。官方 ae.feishu.cn 给出选中与悬浮的背景色定义。

| 状态 | 表现 |
|---|---|
| default | 文字 N900 #1F2329，二级信息 N600 #646A73，三级图标与未选中 tab 图标 N500 #8F959E（官方明文） |
| hover | 悬浮项背景色 #1F2329、8% 透明度（官方 ae.feishu.cn 列表页明文） |
| selected | 选中项背景色 #3370FF、8% 透明度（官方 ae.feishu.cn 列表页明文；注意此处官方用的是 #3370FF 而非品牌色 #1456F0） |
| disabled | 文字与图标使用 N400 #BBBFC4（官方明文） |

```css
.list-item{
  display:flex;align-items:center;gap:8px;
  height:48px;padding:0 16px;
  color:#1F2329;font-size:14px;
}
.list-item:hover{background:rgba(31,35,41,0.08)}
.list-item:active{background:rgba(31,35,41,0.12)}
.list-item.is-selected{background:rgba(51,112,255,0.08)}
.list-item .sub{color:#646A73;font-size:12px}
.list-item .ico{color:#8F959E}
```

- 官方列表页给出的选中背景是 #3370FF 8%，与品牌色 #1456F0 不同——两个蓝在官方文档中并存，混用前需人工复核。
- hover 与 press 分别是 N900 的 8% 与 12%，分割线是 15%，三档透明度递增关系必须保持。
- 行高 48px 为推荐值，官方未公开列表行高，需人工复核。

### 文字按钮 Button_Text

官方单独出页的组件，因为它与 Link、Button_Link 三者最容易混淆。

| 状态 | 表现 |
|---|---|
| default | 默认状态下无底色，文字使用品牌色 #1456F0（官方明文：默认无底色，交互状态有背景底色，交互热区大于内容区域） |
| hover | 出现背景底色（N900 8% 透明度） |
| pressed | 背景底色加深（N900 12% 透明度） |
| Button_Link 区分 | 鼠标悬浮时文字内容变色，交互热区即内容区域；一般没有前缀图标（官方明文） |
| Link 区分 | hover 显/隐下划线，文本颜色不发生变化（有代码层面明确的约定样式）；除指定场景外飞书内不推荐使用（官方明文） |

```css
.btn-text{
  background:transparent;border:0;padding:4px 8px;
  color:#1456F0;font-size:14px;font-weight:500;
  border-radius:6px;                 /* Radius-S */
}
.btn-text:hover{background:rgba(31,35,41,0.08)}
.btn-text:active{background:rgba(31,35,41,0.12)}
.btn-link{background:transparent;border:0;padding:0;color:#1456F0;font-size:14px}
.btn-link:hover{color:#1C4CBA}
```

- 官方明文：Button_Text 用于弱优先级的行动操作（创建、删除等）与飞书 URL 统一识别的内容场景（文档、多维表格链接）。
- 官方明文：Button_Link 用于页面空间紧凑、文本内联或同时出现多组文字按钮需节约空间的场景。
- 官方明文：Link 除富文本、IM 发消息等指定场景外不推荐使用。
- 文字按钮的交互热区大于内容区域——不要把 padding 设成 0。

## 5. Layout Principles

飞书的布局是「侧栏 + 主区」的双栏结构，侧栏承载导航树（消息、文档、表格、日历），主区承载内容。整体建立在 4px 基线上——官方小程序样式页明文「在设计上，以 4px 为元素单位进行扩展」。所有间距都是 4 的倍数：消息卡片的标题与内容 12px、组件之间 16px；卡片之间带投影 16px、不带投影 12px；按钮组 Medium 间距 12px、Small 间距 8px。

与钉钉的第三重差异在留白策略：飞书把大量空间留给文档正文与协作区域，正文行高 1.6~1.8、行宽控制在舒适阅读宽度；钉钉把空间留给流程节点与组织架构树，列表更密、卡片更满。飞书的界面在视觉上「更空」，因为它假设用户会长时间停留在文档里；钉钉的界面「更满」，因为它假设用户是快速完成一个审批动作就离开。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| base | `4px` | 间距基准单位：官方明文「以 4px 为元素单位进行扩展」 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| title-content | `12px` | 消息卡片标题与内容的间距（官方明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| component-gap | `16px` | 消息卡片内容区组件之间的间距（官方明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| card-gap-shadow | `16px` | 带投影卡片之间的间距（官方明文建议） | [来源](https://open.larkenterprise.com/document/design-specification/component---data-display/card) |
| card-gap-flat | `12px` | 不带投影卡片之间的间距（官方明文建议） | [来源](https://open.larkenterprise.com/document/design-specification/component---data-display/card) |
| btn-group-m | `12px` | Medium 尺寸按钮组中两按钮间距（官方明文） | [来源](https://open.feishu.cn/document/design-specification/component---data-entry/button/button_icon) |
| btn-group-s | `8px` | Small 尺寸按钮组中两按钮间距（官方明文） | [来源](https://open.feishu.cn/document/design-specification/component---data-entry/button/button_icon) |
| border | `1px` | 描边宽度：Web 端可交互控件 1px、卡片 1px（inside 内描边）、Feed 与设置页分割线 1px、移动端 0.5px（官方明文） | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| text-btn-pad | `4px 8px` | 文字按钮内边距（推导值，官方只说「交互热区大于内容区域」，未给数值） | — |

### 栅格与容器

- 间距以 4px 为基线扩展，所有间距取 4 的倍数。
- 侧栏 + 主区双栏：侧栏固定宽度承载导航树，主区自适应承载内容（侧栏宽度官方未公开，需人工复核）。
- 卡片之间：带投影 16px，不带投影 12px。
- 消息卡片内部：标题与内容 12px，内容组件之间 16px。
- 同一界面中建议不要使用超过 2 种圆角类型（官方明文）。
- 背景色常规模式限定为 N50 / N100 / N200 三种，用于协调界面层级关系（官方明文）。
- 描边宽度：Web 1px、移动端 @1x 0.5px；Feed / 设置页 / 列表分割线 Web 1px、Mobile 0.5px。

### 留白哲学

- 留白服务于长时阅读：文档正文行高 1.6~1.8，行宽控制在舒适阅读宽度内。
- 投影已足够区分层级时不再加描边或分割线——官方明文鼓励「少画线」。
- 卡片与页面背景必须有足够对比度，靠色差而不是靠留白量来分层。
- 同一界面不超过 2 种圆角，靠圆角一致性而不是靠间距变化来制造节奏。
- 留白优先给内容区（文档、表格、卡片），导航与工具栏保持紧凑。

## 6. Depth & Elevation

飞书的深度体系是「投影 + 描边 + 色块」三选一，官方明确说这三者「都能起到划分信息模块和层级的作用，在设计时，需要根据页面层级判断是否增加描边或分割线，如仅使用投影即够区分，则可不增加描边或分割线」。投影整体「比较轻量」，光源被假定为高度不变的自然光，只影响投影方向（x / y 值），不影响模糊与扩展。

官方给出 PC 端 shadow-down 的完整参数表，色值 #1F2327：S1 为 X 0 / Y 1px / Blur 2px / Spread -2px / transparency 2%；S2 为 X 0 / Y 2px / Blur 4px / Spread -4px / 2%；S3 为 X 0 / Y 3px / Blur 6px / Spread -6px / 5%；S4 为 X 0 / Y 4px / Blur 8px / Spread -8px / 6%；S5 为 X 0 / Y 6px / Blur 12px / Spread -10px。投影方向分四类：向下（y 为正）用于顶部导航栏与常规卡片；向上（y 为负）用于底部导航或工具栏；向右（x 为正）用于左侧导航栏与左侧侧拉窗；向左（x 为负）用于右侧导航栏与右侧侧拉窗。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Level 0 页面背景 | `background:N00 #FFFFFF 或 N100 / N200（常规模式限定这三档）` | 页面与卡片共用背景，靠色差分层 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| Level 1 无投影卡片 | `background:#FFFFFF; border:1px solid N300（内描边）` | 多个小卡片或嵌套卡片，通过描边与背景划分层级 | [来源](https://open.larkenterprise.com/document/design-specification/component---data-display/card) |
| Level 2 Shadow-S-down（S1） | `box-shadow:0 1px 2px -2px rgba(31,35,39,0.02)` | 应用卡片、功能入口、消息提示等小投影场景 | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| Level 3 Shadow-M-down（S2） | `box-shadow:0 2px 4px -4px rgba(31,35,39,0.02)` | 卡片 Hover & Pressed 态由 Border N300 升级为 Border N300 + Shadow-M | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| Level 4 Shadow-L-down（S3） | `box-shadow:0 3px 6px -6px rgba(31,35,39,0.05)` | Banner、邀请卡片等大面积卡片；拖拽态透明度 95% + Shadow-L-down | [来源](https://open.larkenterprise.com/document/design-specification/component---data-display/card) |
| Level 5 Shadow-S4 / S5 | `S4: 0 4px 8px -8px rgba(31,35,39,0.06)；S5: 0 6px 12px -10px rgba(31,35,39,0.06)（S5 transparency 需人工复核）` | 更高高程的全屏模态页与浮动面板 | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| 方向变体 | `向下 y 为正 / 向上 y 为负 / 向右 x 为正 / 向左 x 为负` | 向下用于顶导与常规卡片；向上用于底部导航工具栏；向右用于左侧导航与侧拉窗；向左用于右侧导航与侧拉窗 | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |

## 7. Do's and Don'ts

### Do

- ✅ 品牌色 #1456F0 只用于链接文字、button 文字和部分菜单的选中态文字——官方限定的三类场景。
- ✅ 文字颜色严格按 N900 #1F2329 / N600 #646A73 / N500 #8F959E / N400 #BBBFC4 四档取用。
- ✅ 同一页面文字颜色不超过三种，特殊场景最多四种（官方明文限定）。
- ✅ 背景色常规模式只用 N50 / N100 / N200 三档；可交互控件描边 N400，卡片描边 N300。
- ✅ 分割线用 N900 的 15% 透明度，hover 用 8%，press 用 12%，三档递增关系不要打乱。
- ✅ 圆角按面积递增取用：4px 原子组件 / 6px 按钮输入框 / 8px 小卡片 / 10px 大卡片与全屏模态 / 全圆角聚焦按钮；同一界面不超过 2 种。
- ✅ 投影用官方 S1~S5 参数表，色值 #1F2327，X 恒为 0px，Y 从 1px 递增到 6px。
- ✅ 消息卡片标题 16px Medium、正文 14px、备注 12px #646A73；标题与内容间距 12px，组件间距 16px。
- ✅ 按钮高度取 20 / 24 / 28 / 32 / 36 / 48px 梯度，Medium 28px 为默认首选。
- ✅ 字重只用 400 / 500 / 600 三档，600 仅用于大标题加粗（官方明文）。
- ✅ 卡片之间带投影 16px、不带投影 12px；按钮组 Medium 间距 12px、Small 间距 8px。
- ✅ 投影已足够区分层级时不再加描边或分割线——官方明文鼓励少画线。

### Don't

- ❌ 不要把品牌色 #1456F0 铺成大色块背景或用作装饰性渐变；官方限定它只出现在文字上。
- ❌ 不要在同一界面使用超过 2 种圆角类型（官方明文）。
- ❌ 不要给原子组件（标签、复选框）用 8px 圆角——官方把它们固定在 Radius-XS 4px。
- ❌ 不要用 22px / 26px / 34px 这类自造字号；官方标题字阶是 30 / 24 / 20 / 18 / 16px。
- ❌ 不要在正文里用 #1456F0 当链接色——正文内超链接官方指定为 #1C4CBA。
- ❌ 不要给投影加负 Y 值以外的任意 X 值；官方 shadow-down 表里 X 恒为 0px。
- ❌ 不要把分割线写成实色 #E5E5E5——官方定义是 N900 的 15% 透明度。
- ❌ 不要在消息卡片里每张都用彩色标题，官方明确警告会「重复高亮失去重点强调的作用」。
- ❌ 不要把消息卡片的文本列表改成正文色，官方限定它为 12px #646A73 小字号灰色文本。
- ❌ 不要混用 #3370FF 与 #1456F0 两个蓝而不做说明：官方字体页的品牌色是 #1456F0，官方列表页的选中背景用的是 #3370FF 8%，两者并存需人工复核。
- ❌ 不要让卡片背景与页面背景过于接近而没有投影，官方明文列为「避免」情形。
- ❌ 不要把 Link 用在非富文本/IM 场景，官方明文「除以下场景外，其他场景不推荐使用」。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开（官方） | 需人工复核 | 需人工复核 | 飞书官方样式页、字体页、卡片页与消息卡片规范均未给出任何响应式断点；来源 https://open.larkenterprise.com/document/design-specification/design-language/style |
| Mobile | < 768px | 侧栏收起为抽屉，主区全宽；圆角按 Mobile @1x 档位取用，描边 0.5px | 官方样式页给出 Mobile @1x 组件与 0.5px 描边，但未给断点数值；本断点为推导值，需人工复核 |
| Tablet | 768px ~ 1024px | 侧栏固定 200px，主区自适应 | 推导值，非官方，需人工复核 |
| Desktop | ≥ 1024px | 侧栏固定 240px + 主区自适应，文档正文限制最大行宽 | 推导值，非官方，需人工复核 |

### 触控目标

- 按钮尺寸应与头像尺寸保持一致（官方明文），触屏端最小取 Small 24px 或 Medium 28px。
- 文字按钮的交互热区大于内容区域（官方明文），触屏端建议外扩到至少 32px 高。
- 列表项行高不小于 48px（推荐值，官方未公开列表行高）。
- 悬浮按钮 Large 48px / Medium 40px / Small 36px（官方明文），触屏端优先取 40px 或 48px。
- 移动端描边降为 0.5px（官方明文），避免 1px 描边在 @1x 屏上过粗。

### 折叠策略

- 侧栏在窄屏下收起为抽屉，主区占满宽度。
- 卡片间距在窄屏下由 16px 降为 12px（官方给的两档间距）。
- 按钮组在窄屏下由 Medium 28px 降为 Small 24px，组内间距由 12px 降为 8px（官方给的两档）。
- 消息卡片的组件间距 16px 保持不变，标题与内容 12px 保持不变——这两项是官方硬性数值。

### 移动端字号

官方卡片文本枚举同时支持为移动端与桌面端定义不同字号（text_size 字段说明「你也可分别为移动端和桌面端定义不同的字号」）。桌面端标题 30/24/20/18/16px、正文 14px、备注 12px；移动端建议正文保持 14px、标题降一档，需人工复核。

## 9. Agent Prompt Guide

### 速查色值表

```css
--brand: #1456F0;   /* 主品牌色：链接/按钮/菜单选中文字（官方） */
--link: #1C4CBA;   /* 正文内超链接色（官方） */
--text-1: #1F2329;   /* N900 一级标题与正文（官方） */
--text-2: #646A73;   /* N600 二级标题与二级正文（官方） */
--text-3: #8F959E;   /* N500 提示文字与三级图标（官方） */
--text-disabled: #BBBFC4;   /* N400 禁用态与控件描边（官方） */
--icon-1: #2B2F36;   /* N800 一级图标（官方） */
--bg-white: #FFFFFF;   /* N00 页面与卡片背景（官方） */
--divider: rgba(31,35,41,0.15);   /* N900 15% 分割线（官方规则） */
--hover: rgba(31,35,41,0.08);   /* N900 8% hover 背景（官方规则） */
--press: rgba(31,35,41,0.12);   /* N900 12% press 背景（官方规则） */
--selected: rgba(51,112,255,0.08);   /* 列表选中背景（官方列表页） */
--shadow-color: #1F2327;   /* 投影色值（官方） */
--shadow-s1: 0 1px 2px -2px rgba(31,35,39,0.02);   /* S1 小投影（官方参数） */
--shadow-s3: 0 3px 6px -6px rgba(31,35,39,0.05);   /* S3 大投影（官方参数） */
--radius-xs: 4px;   /* 标签/复选框（官方） */
--radius-s: 6px;   /* 按钮/输入框（官方） */
--radius-m: 8px;   /* 卡片/对话框（官方） */
--radius-l: 10px;   /* 大卡片/全屏模态（官方） */
```

### 速查字阶

- card-title / 16px / 500 / 24px —— 消息卡片标题（官方）
- card-body / 14px / 400 / 22px —— 消息卡片正文与列表（官方）
- card-note / 12px / 400 / 18px —— 消息卡片备注 #646A73（官方）
- heading-0 / 30px / 600 / 38px —— 特大标题（官方枚举）
- heading-1 / 24px / 600 / 32px —— 一级标题（官方枚举）
- heading-2 / 20px / 500 / 28px —— 二级标题（官方枚举）
- heading-3 / 18px / 500 / 26px —— 三级标题（官方枚举）
- heading-4 / 16px / 500 / 24px —— 四级标题（官方枚举）
- x-small / 10px / 400 / 14px —— 角标（官方枚举）

### 组件一行式

```css
/* 消息卡片 */
background:#FFFFFF;border-radius:8px;border:1px solid #DEE0E3;padding:12px 16px
/* 卡片标题 */
font-size:16px;font-weight:500;color:#1F2329;line-height:24px
/* 卡片正文 */
font-size:14px;font-weight:400;color:#1F2329;line-height:22px
/* 卡片备注 */
font-size:12px;color:#646A73;line-height:18px
/* 卡片内链接 */
color:#1C4CBA
/* 主按钮 */
height:28px;padding:0 12px;border-radius:6px;border:1px solid #1456F0;background:#1456F0;color:#FFFFFF;font-size:14px;font-weight:500
/* 次按钮 */
height:28px;padding:0 12px;border-radius:6px;border:1px solid #BBBFC4;background:#FFFFFF;color:#1F2329;font-size:14px;font-weight:500
/* 文字按钮 */
background:transparent;border:0;padding:4px 8px;border-radius:6px;color:#1456F0;font-size:14px;font-weight:500
/* 输入框 */
height:32px;padding:0 12px;border-radius:6px;border:1px solid #BBBFC4;background:#FFFFFF;font-size:14px;color:#1F2329
/* 分割线 */
height:1px;background:rgba(31,35,41,0.15);border:0
/* 列表 hover */
background:rgba(31,35,41,0.08)
/* 列表选中 */
background:rgba(51,112,255,0.08)
/* S1 卡片 */
box-shadow:0 1px 2px -2px rgba(31,35,39,0.02);border-radius:8px
/* S3 大卡片 */
box-shadow:0 3px 6px -6px rgba(31,35,39,0.05);border-radius:10px
```

### 可直接复制的 Prompt

1. 做一个飞书消息卡片：白底 #FFFFFF，Radius-M 8px 圆角，1px N300 描边，内边距 12px 16px。标题 16px Medium #1F2329，标题与内容间距 12px；正文 14px Regular #1F2329 行高 22px；备注 / 文本列表 12px #646A73；内容区组件之间间距 16px。正文内超链接用 #1C4CBA，不要用品牌色 #1456F0——官方把 #1456F0 限定为 button 文字、菜单选中态与链接文字三类，消息卡片正文链接是 #1C4CBA。
2. 实现飞书的按钮体系：Medium 高度 28px（最常见尺寸）、Radius-S 6px 圆角、14px / 500 字重。主按钮背景 #1456F0 文字 #FFFFFF；次按钮白底 #FFFFFF、1px #BBBFC4 描边、文字 #1F2329；文字按钮透明底、#1456F0 文字、hover 时出现 rgba(31,35,41,0.08) 背景、press 时 rgba(31,35,41,0.12)。按钮组间距 Medium 12px、Small 8px。禁用态文字与描边统一用 N400 #BBBFC4。
3. 做飞书的卡片容器与投影：Radius-M 8px 圆角，白底 #FFFFFF。可选三档投影，参数必须严格照官方表——S1 是 box-shadow:0 1px 2px -2px rgba(31,35,39,0.02)，S2 是 0 2px 4px -4px rgba(31,35,39,0.02)，S3 是 0 3px 6px -6px rgba(31,35,39,0.05)，投影色值 #1F2327，X 恒为 0px。带投影的卡片之间间距 16px，不带投影的卡片之间 12px。如果投影已足够区分层级，就不要再加描边或分割线。
4. 实现飞书的文字层级与分割线：同一页面文字颜色不超过三种。一级标题与正文用 #1F2329，二级用 #646A73，输入框引导语与提示文字用 #8F959E，禁用态用 #BBBFC4，一级图标用 #2B2F36。分割线必须写成 N900 的 15% 透明度即 rgba(31,35,41,0.15)，不要写成实色灰；hover 背景是 8% 透明度，press 是 12% 透明度。背景色只用 N50 / N100 / N200 三档，可交互控件描边用 N400，卡片描边用 N300。
5. 做飞书的列表项与输入框：列表项行高 48px、左右内边距 16px，hover 背景 rgba(31,35,41,0.08)，选中背景 rgba(51,112,255,0.08)，主文字 #1F2329、副信息 12px #646A73、图标 #8F959E。输入框高度 32px、Radius-S 6px 圆角、1px #BBBFC4 描边、占位符 #8F959E、输入文字 #1F2329，禁用态文字与描边都换成 #BBBFC4。所有间距取 4px 的倍数，圆角在同一界面内不超过 2 种。

### 需人工复核项

- 品牌色 #1456F0 —— **官方字体页明文写出**（本次实际抓取到正文）：「主品牌色选取了功能色中的蓝色 #1456F0，传达出套件产品高效、智能化、简洁、冷静的设计风格」。来源：https://open.larkenterprise.com/document/design-specification/design-language/font （open.feishu.cn 同源镜像域；open.feishu.cn 域为前端渲染，web_fetch 只返回标题）
- 本研究数据 tokens-b.json 中的 primary #3370FF —— **第三方来源，非官方，已更正为 #1456F0**。#3370FF 来自第三方仓库 riba2534/feishu-cli 引用官方 blue 色系家族 -600 档。来源：https://github.com/riba2534/feishu-cli/blob/a7bb5c905064062576080382e0bc4cc339871c53/skills/feishu-cli-visual/references/workflows/dataviz/references/palette.md
- 灰阶 #1F2329 / #646A73 / #8F959E / #BBBFC4 —— 官方字体页明文给出（对应一二级主标题与一级正文 / 副标题二级正文 / Placeholder 次要信息 / Disable）。来源：https://open.larkenterprise.com/document/design-specification/design-language/font
- 消息卡片 #1F2329（普通文本）/ #1C4CBA（超链接）/ #646A73（文本列表 12px）与 16px Medium 标题、14px 正文、12px 备注、标题与内容 12px、组件间距 16px —— 官方消息卡片设计规范明文，本次实际抓取到正文。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications
- 圆角 Radius-XS 4px / Radius-S 6px / Radius-M 8px / Radius-L 10px / Radius-XL 全圆角 及「同一界面不要超过 2 种圆角」—— 官方样式页明文，本次实际抓取到正文。来源：https://open.larkenterprise.com/document/design-specification/design-language/style
- PC 端投影 shadow-down 参数表 —— 官方样式页明文给出 S1~S5 与色值 #1F2327：S1 X0/Y1/Blur2/Spread-2/2%，S2 X0/Y2/Blur4/Spread-4/2%，S3 X0/Y3/Blur6/Spread-6/5%，S4 X0/Y4/Blur8/Spread-8/6%，S5 X0/Y6/Blur12/Spread-10。**S5 的 transparency 数值在抓取结果中被截断，需人工复核。** 来源：https://open.larkenterprise.com/document/design-specification/design-language/style
- 字重 400 / 500 / 600 及「Mac 里只出现 Regular 与 Medium 两种字重，大标题加粗使用 semibold」—— 官方字体页明文。来源：https://open.larkenterprise.com/document/design-specification/design-language/font
- 字体族名称 —— 官方字体页以图片渲染字体族示例，未能提取文本；本文档 stack 为推荐值，需人工复核。第三方实测站 designlang.app 报告 feishu.cn 使用 Lark Circular + PingFang SC，**第三方来源，非官方，需人工复核**。来源：https://designlang.app/design-index/feishu.cn
- 分割线 N900 15% / hover 8% / press 12%（open.feishu.cn 版本）与 hover 10% / press 15%（open.larksuite.com 2022 版）—— 两个官方镜像域给出不同数值（8%/12% vs 10%/15%），本文档采用较新的 2023-04-06 open.feishu.cn 版本（8% / 12%），需人工复核以确认现行值。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style
- N300 / N200 / N100 / N50 的具体 hex —— 官方小程序样式页与卡片页只给代号（如「卡片描边颜色 N300」「背景色建议限定为 N50、N100、N200 三种」），未给 hex。本文档 N300 填 #DEE0E3 为推荐值，需人工复核。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style
- 功能色具体 hex（状态绿 #34C724、状态红 #F54A45、状态橙、状态灰）—— 官方消息卡片规范只给出语义（「绿色代表完成/成功、橙色代表警告/警示、红色代表错误/异常、灰色代表失效」），未给 hex；本文档的 #34C724 / #F54A45 来自第三方仓库，**第三方来源，非官方，需人工复核**。官方色板页 open.feishu.cn/document/design-specification/design-language/color 经 web_fetch 与 r.jina.ai 两种方式抓取均返回「The documentation could not be found」，未能取得。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications
- 品牌色 #1456F0 与列表选中色 #3370FF 的关系 —— 官方字体页的品牌色是 #1456F0，而官方 ae.feishu.cn 列表页给出的选中项背景是 #3370FF、8% 透明度。两个蓝在官方文档中并存，本文档两者都保留并标注，需人工复核以确认哪个是现行品牌色。来源：https://ae.feishu.cn/hc/zh-CN/articles/602306360669
- 卡片描边 #DEE0E3 —— 官方只给代号 N300，本文档为推荐值，需人工复核。来源：https://open.larkenterprise.com/document/design-specification/component---data-display/card
- 列表项行高 48px、输入框高度 32px、侧栏宽度 —— 官方未公开，本文档为推荐值，需人工复核。已尝试来源：https://open.larkenterprise.com/document/design-specification/design-language/style
- 文档正文行高 1.6~1.8 与最大行宽 —— 官方设计语言页未给文档正文排版数值，本文档为推荐值，需人工复核。
- 响应式断点（<768px / 768~1024px / ≥1024px）—— 官方样式页给出了 Mobile @1x 组件与 0.5px 描边档位，但未给任何断点数值；本文档为推导值，非官方，需人工复核。来源：https://open.larkenterprise.com/document/design-specification/design-language/style
- 深色模式全部 UI 色值（#E8E9EB / #A0A4AA / #73787E / #4E5258 / #4C83FF / #6E9BFF / rgba(255,255,255,0.12)）—— **深色模式为推导值，非官方，需人工复核**。唯一官方深色数据是卡片颜色枚举给出的 bg-white 深色值 #1A1A1A。来源：https://raw.githubusercontent.com/larksuite/cli/main/skills/lark-im/references/card/resource/colors.md
- blue 家族 -600 档 #3370FF 及 blue/yellow/turquoise/orange/purple/red/carmine/green 八色分类色板 —— 来自第三方仓库 riba2534/feishu-cli，**第三方来源，非官方，需人工复核**。该仓库自述「所有色值由飞书开放平台色系家族派生」，但未给出官方色板原始出处。来源：https://github.com/riba2534/feishu-cli/blob/a7bb5c905064062576080382e0bc4cc339871c53/skills/feishu-cli-visual/references/workflows/dataviz/references/palette.md
- 卡片颜色枚举（14 色系、-50 到 -900 后缀、grey -00 到 -1000、bg-white 浅色 #ffffff / 深色 #1A1A1A）—— 来自 larksuite/cli 仓库的资源文档，**第三方整理的官方枚举，来源为 GitHub 而非 open.feishu.cn，需人工复核**。官方颜色枚举页 open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color 经 web_fetch 抓取只返回标题，未能取得正文。来源：https://raw.githubusercontent.com/larksuite/cli/main/skills/lark-im/references/card/resource/colors.md
- open.feishu.cn 域的三个必抓 URL —— 已全部实际抓取（均 HTTP 200），但该域为前端渲染，web_fetch 只返回页面标题；正文通过同源镜像域 open.larkenterprise.com / open.larksuite.com / open.larkoffice.com 取得。三份官方 URL 原文：https://open.feishu.cn/document/design-specification/design-language/style 、 https://open.feishu.cn/document/design-specification/design-language/font 、 https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications
- 卡片文本尺寸枚举 heading-0 30px / heading-1 24px / heading-2 20px / heading-3 18px / heading-4 16px / heading 16px / normal 14px / xxxx-large 30px / large 16px / medium 14px / small 12px / x-small 10px —— 官方 plain-text 组件文档明文，本次实际抓取。来源：https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text
- 按钮高度梯度（ExtraSmall 20px / Small 24px / Medium 28px 最常见 / Large 32px 极少使用 / ExtraLarge 36px 飞书内暂未发现场景 / 悬浮按钮 48/40/36px）与按钮组间距（Medium 12px / Small 8px）—— 官方图标按钮页与悬浮按钮页明文，本次通过搜索结果取得正文。来源：https://open.feishu.cn/document/design-specification/component---data-entry/button/button_icon
- 卡片间距（带投影 16px / 不带投影 12px）、描边参数（color N300、border 1px inside 内描边）、投影档位选择与拖拽态（透明度 95% + Shadow-L-down）—— 官方卡片页明文。来源：https://open.larkenterprise.com/document/design-specification/component---data-display/card
- 与钉钉的气质差异说明 —— 钉钉的品牌蓝 #007FFF 来自 dingtalk.com 官网 CSS 实测，官方 JSON 卡片规范明确「实际色值与透明度由客户端按当前平台与主题解析，协议不固定色值」；飞书则给出确定数值。本文档「与钉钉差异」的相关表述基于此对比，需人工复核。来源：https://open.dingtalk.com/document/development/json-card-design-specification.md

### 来源

- https://open.feishu.cn/document/design-specification/design-language/style
- https://open.feishu.cn/document/design-specification/design-language/font
- https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications
- https://open.feishu.cn/document/design-specification/design-language/icon
- https://open.feishu.cn/document/design-specification/design-language/color
- https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style
- https://open.feishu.cn/document/design-specification/component---data-entry/button/button_icon
- https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color
- https://open.larkenterprise.com/document/design-specification/design-language/style
- https://open.larkenterprise.com/document/design-specification/design-language/font
- https://open.larkenterprise.com/document/design-specification/component---data-display/card
- https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text
- https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/interactive-components/button
- https://ae.feishu.cn/hc/zh-CN/articles/602306360669
- https://raw.githubusercontent.com/larksuite/cli/main/skills/lark-im/references/card/resource/colors.md
- https://raw.githubusercontent.com/galvingao/larksuite-docs/1ab99011eb3ad16a013e2d7f5b174f73f969f167/docs/developer-guides/develop-gadgets-not-recommended/gadget-design-specification/visual-specifications/style.md
- https://github.com/riba2534/feishu-cli/blob/a7bb5c905064062576080382e0bc4cc339871c53/skills/feishu-cli-visual/references/workflows/dataviz/references/palette.md
- https://designlang.app/design-index/feishu.cn
- https://open.dingtalk.com/document/development/json-card-design-specification.md
