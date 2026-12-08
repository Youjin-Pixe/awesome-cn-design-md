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
- 卡片描边 N300 #DEE0E3、1px 内描边；可交互控件描边 N350 #D0D3D6（官方色彩页描边与填表明文）。
- 间距以 4px 为元素单位扩展（官方小程序样式页给出）；带投影卡片间距 16px、不带投影 12px（官方卡片页给出）。
- 基础按钮高度梯度 24 / 28 / 32 / 40 / 48px（Medium 32px 最常见）、图标按钮 20 / 24 / 28 / 32 / 36px（Medium 28px 最常见），两套官方梯度并存（官方按钮页给出）。
- 文字按钮默认无底色，交互状态才有背景底色，交互热区大于内容区域（官方文字按钮页给出）。

## 2. Color Palette & Roles

飞书是本次四个品牌中官方公开度最高的一个。本次实际抓取到官方一手来源：① 官方色彩页 https://open.feishu.cn/document/design-specification/design-language/color 的 .md 版本（HTTP 200，含全部明文色值与四张官方色板图）；② 官方小程序样式页 https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style 的 .md 版本（HTTP 200，含 N 代号全量 hex 图与功能色代号图）；③ 官方卡片颜色枚举页 https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color 的 .md 版本（HTTP 200，含 14 色系 × 11 档的浅色/深色全量 hex 表）；④ 官方样式页 / 字体页 / 输入框页 / 按钮页 / 表格页 / 卡片页 / 布局页的 .md 版本。据此核实并更正：功能色四档 hex、N300/N200/N100/N50 具体 hex、深色模式全套官方色值、分割线与交互态透明度、按钮与输入框高度梯度、字阶与行高全表。**注意：open.feishu.cn 的 .md 版本是官方提供的纯 Markdown 版本（页面 head 中有 alternate 声明），比 HTML 版更适合抓取正文。**

### 品牌色与功能色（官方色板页明文）

本组全部来自官方色彩页 https://open.feishu.cn/document/design-specification/design-language/color 的功能色色板图（图中明文标注 hex）。文字态功能色四档：Success #32A645 / Warning #ED6D0C / Error #F54A45 / Info #1456F0；内容态功能色四档：Success #35BD4B / Warning #FF811A / Error #F54A45 / Info #1456F0。小程序样式页另给出一套功能色代号：Error_R500 #F54A45 / Warning_O500 #FF8800 / Success_G500 #34C724 / Info_B500 #3370ff。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand-blue / B600 / Info | `#1456F0` | 主品牌色；官方色彩页功能色 Info 档；官方卡片颜色枚举 blue / blue-600 | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| link-blue / B700 | `#1C4CBA` | 消息卡片超链接文字色（官方消息卡片规范明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| blue-500 | `#336DF4` | blue 家族 -500 档（官方卡片颜色枚举表明文） | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| func-success-text | `#32A645` | 功能色 Success 文字态（官方色彩页功能色色板图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| func-warning-text | `#ED6D0C` | 功能色 Warning 文字态（官方色彩页功能色色板图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| func-error-text | `#F54A45` | 功能色 Error 文字态与内容态同值（官方色彩页功能色色板图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| func-success-content | `#35BD4B` | 功能色 Success 内容态（官方色彩页功能色色板图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| func-warning-content | `#FF811A` | 功能色 Warning 内容态（官方色彩页功能色色板图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| gadget-error-R500 | `#F54A45` | 小程序样式页功能色 Error_R500（官方图文明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| gadget-warning-O500 | `#FF8800` | 小程序样式页功能色 Warning_O500（官方图文明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| gadget-success-G500 | `#34C724` | 小程序样式页功能色 Success_G500（官方图文明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| gadget-info-B500 | `#3370FF` | 小程序样式页功能色 Info_B500（官方图文明文）；与品牌色 #1456F0 并存于官方文档 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |

### 中性色（官方 14 级灰阶，N 代号与 hex 全量对应）

官方小程序样式页的中性色色板图给出 N1000 / N950 / N900 / N800 / N700 / N650 / N600 / N500 / N400 / N350 / N300 / N200 / N100 / N50 / N00 共 15 个代号的 hex；官方卡片颜色枚举表给出同一批 grey-* 档位并附深色主题对应值。此前「N300 / N200 / N100 / N50 官方只给代号未给 hex」的判断已更正。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| N1000 black | `#000000` | 纯黑（无彩色） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| N950 | `#0F1114` | 最深灰阶 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| N900 text-primary | `#1F2329` | 一级标题与正文；消息卡片普通文本色（官方字体页明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| N800 icon-primary | `#2B2F36` | 一级图标色（官方图标页与灰阶图） | [来源](https://open.feishu.cn/document/design-specification/design-language/icon) |
| N700 | `#373C43` | 灰阶第七档 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| N650 | `#51565D` | 灰阶第六档半 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| N600 text-secondary | `#646A73` | 二级标题与二级正文；消息卡片文本列表 / 备注色（官方明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| N500 text-tertiary | `#8F959E` | 输入框引导语、提示文字、辅助信息；三级图标与 tab 未选中图标（官方明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| N400 disabled / control-border | `#BBBFC4` | Disable 状态文字与图标；可交互控件描边色（官方明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| N350 | `#D0D3D6` | Border 1 可交互控件描边（官方色彩页描边与填充表明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| N300 card-border | `#DEE0E3` | Border 2 卡片描边（官方色彩页描边与填充表明文；此前为推荐值，现已核实） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| N200 bg | `#EFF0F1` | Background 1 / Disable Fill（官方色彩页背景色表与描边填充表明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| N100 bg | `#F2F3F5` | Background 2（官方色彩页背景色表明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| N50 bg | `#F5F6F7` | Background 3（官方色彩页背景色表明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| N00 bg-white | `#FFFFFF` | 页面与卡片背景白；深色模式对应 #1A1A1A（官方卡片颜色枚举） | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |

### 分割线与交互状态色（官方透明度规则）

官方小程序样式页把分割线与 hover / press / focus 全部定义为 N900 的不同透明度；官方色彩页另给出中性色统一透明度梯度 5/10/15/20/30/40/50/60/69/80/89%，且限定中性色透明度只能用 #1F2329 与 #FFFFFF 两个色号。官方样式页确认 Feed 与设置页分割线色值为 #1f2329, 15%。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| divider | `rgba(31,35,41,0.15)` | 分割线：N900 的 15% 透明度（官方明文；N900 = #1F2329） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| hover-fill | `rgba(31,35,41,0.08)` | Hover 态：N900 的 8% 透明度（官方图文明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| press-fill | `rgba(31,35,41,0.12)` | Pressed 按压态：N900 的 12% 透明度（官方图文明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| focus-fill | `rgba(31,35,41,0.12)` | Focus 态：N900 的 12% 透明度（官方图文明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| disabled-fill | `#BBBFC4` | Disabled 态：N400 #BBBFC4（官方图文明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| selected-fill | `rgba(20,86,240,0.08)` | 列表选中项背景：品牌蓝 #1456F0 的 8% 透明度（官方 ae.feishu.cn 列表页明文） | [来源](https://ae.feishu.cn/hc/zh-CN/articles/602306360669) |
| shadow-base | `#1F2327` | 投影色值（官方样式页明文，PC 端四方向一致） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |
| shadow-primary | `#245BDB` | 主色投影 shadow-down-pri 色值（官方样式页明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |
| overlay-mask | `rgba(0,0,0,0.55)` | 弹窗 / 浮层遮罩：#000000 55%（官方样式页背景色表明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |

### 官方圆角与投影参数（非色值 token）

圆角五档与投影 S1~S5 参数均为官方样式页明文；本组列出圆角数值，色值见上组。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Radius-XS | `4px` | 4px：标签 Tag、复选框、卡片内信息组、Doc 表格外框、菜单 item（官方给尺寸，无色值） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |
| Radius-S | `6px` | 6px：矩形按钮、输入框、下拉选择、下拉菜单、常驻提示、临时提示、文字/图标按钮 hover 背景色块（官方给尺寸） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |
| Radius-M | `8px` | 8px：工具栏、应用卡片、对话框、弹窗、穿梭框、气泡卡片、Tooltips、菜单面板、卡片 Card（官方给尺寸） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |
| Radius-L | `10px` | 10px：承载较复杂内容的大卡片容器、全屏模态页面、列表 list（官方给尺寸） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |
| Radius-XL | `全圆角` | 全圆角：全圆角按钮、悬浮按钮——需要聚焦、提升点击率的组件（官方给形态） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |

### 深色模式（Dark Mode）

飞书官方卡片颜色枚举页给出 14 色系 × 11 档的浅色/深色双列 hex 全表，深色模式不再是推导值。本表摘录中性色全 15 档与蓝/红/绿/橙四系的代表档；完整表见来源页。官方色彩页同时规定：中性色使用透明度时只能用 #1F2329 与 #FFFFFF 两个色号。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| bg-white / N00 | `#FFFFFF` | `#1A1A1A` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N50 背景第三档 | `#F5F6F7` | `#1A1A1A` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N100 背景第二档 | `#F2F3F5` | `#292929` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N200 背景第一档 | `#EFF0F1` | `#373737` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N300 卡片描边 | `#DEE0E3` | `#434343` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N350 控件描边 | `#D0D3D6` | `#505050` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N400 禁用 | `#BBBFC4` | `#5F5F5F` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N500 三级文字 | `#8F959E` | `#757575` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N600 二级文字 | `#646A73` | `#A6A6A6` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N650 | `#51565D` | `#CFCFCF` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N700 | `#373C43` | `#E0E0E0` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N800 一级图标 | `#2B2F36` | `#E8E8E8` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N900 一级文字 | `#1F2329` | `#EBEBEB` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N950 | `#0F1114` | `#F8F8F8` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| N1000 | `#000000` | `#FFFFFF` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| brand-blue / blue-600 | `#1456F0` | `#75A4FF` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| blue-500 | `#336DF4` | `#4C88FF` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| blue-400 | `#5083FB` | `#3370EB` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| red-400 / Error | `#F54A45` | `#D14642` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| green-400 | `#32A645` | `#35872A` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |
| orange-400 | `#ED6D0C` | `#B85E1A` | [来源](https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color) |

## 3. Typography Rules

### 字体族

```css
font-family: LarkHackSafariFont, LarkEmojiFont, LarkChineseQuote, -apple-system, BlinkMacSystemFont, "Helvetica Neue", Tahoma, "PingFang SC", "Microsoft Yahei", Arial, "Hiragino Sans GB", sans-serif;
```

数字专用字体族：

```css
font-family: "Lark Circular", "DIN Alternate", "Helvetica Neue", Arial, sans-serif;
```

官方字体页只给字重规范，字体族名称以图片渲染，未能提取文本。本次改从飞书官网生产 CSS 取得官方字体栈：https://sf3-scmcdn-cn.feishucdn.com/obj/feishu-static/marketing-fe/feishu-website/static/css/vendor-feishu-foundation-DSxhiJZq.css 中 `.ud__lang-zh body, .ud__lang-zh input, .ud__lang-zh button, .ud__lang-zh select, .ud__lang-zh optgroup, .ud__lang-zh textarea` 的 font-family 声明为 `LarkHackSafariFont, LarkEmojiFont, LarkChineseQuote, -apple-system, BlinkMacSystemFont, Helvetica Neue, Tahoma, PingFang SC, Microsoft Yahei, Arial, Hiragino Sans GB, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", Segoe UI Symbol, "Noto Color Emoji"`。这是官方生产样式表里的实际字体回落栈，非推导。digits 栈优先 Lark Circular（官网 index CSS 中出现 Lark Circular 与 Feishu Brand 字体声明），用于数字等宽对齐；Lark Circular 是否为现行官方数字字体仍需人工复核。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| pc-特大标题 | 30px | 600 | 46px | PC 端页面级标题（官方字体页 PC 端字阶图明文：字号 30，行高 46，字重 Semibold） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-一级标题 | 24px | 600 | 36px | PC 端大标题（官方字阶图明文：字号 24，行高 36，Semibold） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-二级标题 | 20px | 500 | 30px | PC 端内容标题（官方字阶图明文：字号 20，行高 30，Medium） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-三级标题 | 18px | 500 | 28px | PC 端内容标题（官方字阶图明文：字号 18，行高 28，Medium） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-四级标题 | 16px | 500 | 24px | PC 端群名称或弹窗标题（官方字阶图明文：字号 16，行高 24，Medium） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-五级标题 | 16px | 400 | 24px | PC 端标题性 Tab（官方字阶图明文：字号 16，行高 24，Regular） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-辅助标题 | 14px | 500 | 22px | PC 端列表 Feed 会话 Button 文字加粗（官方字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-正文 | 14px | 400 | 22px | PC 端列表 Feed 会话 Button 文字（官方字阶图明文；同消息卡片正文 14px） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-正文辅助 | 12px | 400 | 20px | PC 端正文字辅助（官方字阶图明文；同消息卡片备注 12px） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-辅助 | 12px | 500 | 20px | PC 端标签加粗文字（官方字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-小辅助 | 10px | 500 | 16px | PC 端标签文字加粗（官方字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| pc-最小辅助 | 10px | 400 | 16px | PC 端最小辅助如标签（官方字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-特大标题 | 26px | 600 | 40px | 移动端 1 倍环境页面级标题（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-一级标题 | 24px | 600 | 36px | 移动端大标题（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-二级标题 | 20px | 500 | 30px | 移动端内容标题（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-三级标题 | 17px | 500 | 26px | 移动端三级标题（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-四级标题 | 17px | 400 | 26px | 移动端 Button 文字、Feed 人名（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-辅助标题 | 16px | 500 | 24px | 移动端辅助标题、CTA Button（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-正文 | 16px | 400 | 24px | 移动端会话内文（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-正文大辅助 | 14px | 500 | 22px | 移动端 Toast 文案（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-正文辅助 | 14px | 400 | 22px | 移动端 Tab 标签、引用、Feed 辅助（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-辅助 | 12px | 500 | 20px | 移动端标签加粗文字（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-小辅助 | 12px | 400 | 20px | 移动端 Icon 辅助文字（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-次小辅助 | 10px | 500 | 16px | 移动端 Tag 类加粗文字（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| mb-最小辅助 | 10px | 400 | 16px | 移动端 Tab bar 注释（官方移动端字阶图明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/font) |
| card-title | 16px | 500 | 24px | 消息卡片标题：官方明文「标题文本为 16px Medium」 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| card-body | 14px | 400 | 22px | 消息卡片普通文本：官方明文「普通文本字号均为 14px」 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| card-note | 12px | 400 | 18px | 消息卡片文本列表 / 备注：官方明文「字号 12px，颜色 #646A73」 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| table-cell | 14px | 400 | 22px | 表格单元格文本：官方明文「文本字号 14px Regular，行高 22px」 | [来源](https://open.feishu.cn/document/design-specification/component---data-display/table) |
| doc-body | 16px | 400 | 28px | 云文档正文：推荐值（对齐移动端正文 16px / 行高 24px 与 PC 端 4N 间距），官方未单独给出文档正文行高，需人工复核 | — |

### 排版原则

- 字重只有三档：Regular 400、Medium 500、Semibold 600，且 600 仅用于大标题加粗——官方明文。
- PC 端字阶全表为官方明文：30/46、24/36、20/30、18/28、16/24、14/22、12/20、10/16（字号/行高），不要自造中间档。
- 移动端 1 倍环境字阶全表为官方明文：26/40、24/36、20/30、17/26、16/24、14/22、12/20、10/16。
- PC 与移动端共用同一字重体系，移动端正文为 16px 而非 14px——这是飞书与钉钉的排版差异。
- 消息卡片字阶固定三级：标题 16px Medium、正文 14px Regular、备注 12px，颜色分别是 #1F2329 与 #646A73。
- 同一页面文字颜色不超过三种，特殊场景最多四种——官方明文限定。
- 一级标题与正文用 N900 #1F2329，二级用 N600 #646A73，提示用 N500 #8F959E，禁用用 N400 #BBBFC4。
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
  border:1px solid #DEE0E3;    /* N300 卡片描边，官方色彩页明文 */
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
- N300 卡片描边 #DEE0E3 为官方色彩页描边与填表明文（Border 2），已核实。

### 按钮 Button

官方基础按钮页给出完整高度梯度：ExtraLarge 48px / Large 40px / Medium 32px（最常见）/ Small 28px / ExtraSmall 24px；官方图标按钮页另给出一套梯度 ExtraLarge 36px / Large 32px / Medium 28px（最常见）/ Small 24px / ExtraSmall 20px。两套并存，说明按钮高度按组件变体不同而不同。

| 状态 | 表现 |
|---|---|
| default（基础按钮） | Medium 高度 32px（最常见），圆角 Radius-S 6px；按钮组中两按钮间距通常为 12px（官方基础按钮页明文） |
| 尺寸梯度（基础按钮） | ExtraLarge 48px（系统大版本升级提示、付费引导弹窗）/ Large 40px（登录注册页、VC 视频面板）/ Medium 32px（最常见，页面 header、弹窗抽屉 footer）/ Small 28px（列表或内容内联编辑）/ ExtraSmall 24px（空间非常有限）（官方基础按钮页明文） |
| 尺寸梯度（图标按钮） | ExtraLarge 36px（飞书内暂未发现场景）/ Large 32px（极少使用）/ Medium 28px（最常见，页面与弹窗抽屉 header 点位）/ Small 24px（列表表格内操作、卡片头部工具栏、侧边栏收起展开）/ ExtraSmall 20px（日期面板切换）（官方图标按钮页明文） |
| hover | 官方文字按钮页明文：默认状态下无底色，交互状态才有背景底色；交互热区大于内容区域 |
| pressed | 按压态背景为 N900 的 12% 透明度（官方小程序样式页给出） |
| disabled | 文字与图标使用 N400 #BBBFC4（官方明文：Disable 状态使用 N400） |
| 变体优先级 | 五级：主要按钮 Primary（最高）/ 主要危险按钮 Primary-Danger / 蓝色次要按钮 Secondary-Primary / 次要危险按钮 Secondary-Danger / 次要按钮 Secondary-Default（最低）（官方基础按钮页明文） |
| 组合限制 | 同一区域仅使用一个主要按钮；按钮组内样式不超过两种；避免蓝色面性、蓝色线性、灰色线性三种同时出现（官方基础按钮页明文） |

```css
.btn{
  height:32px;padding:0 12px;          /* Medium 32px 官方明文 */
  border-radius:6px;           /* Radius-S 官方明文 */
  border:1px solid #D0D3D6;    /* N350 Border 1 可交互控件描边，官方色彩页明文 */
  background:#FFFFFF;color:#1F2329;
  font-size:14px;font-weight:500;line-height:22px;
  display:inline-flex;align-items:center;justify-content:center;
}
.btn-primary{background:#1456F0;border-color:#1456F0;color:#FFFFFF}
.btn-text{background:transparent;border-color:transparent;color:#1456F0}
.btn-text:hover{background:rgba(31,35,41,0.08)}
.btn-text:active{background:rgba(31,35,41,0.12)}
.btn[disabled]{color:#BBBFC4;border-color:#BBBFC4;cursor:not-allowed}
```

- 基础按钮 Medium 是 32px，图标按钮 Medium 是 28px——两套官方梯度并存，不要混用。
- 按钮圆角固定 Radius-S 6px，官方把「矩形按钮、输入框、全局提示」归为同一圆角档。
- 可交互控件描边用 N350 #D0D3D6（官方色彩页 Border 1），不是 N400。
- 按钮组间距：Medium 12px、Small 8px（两页均明文）。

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
  border:1px solid #DEE0E3;          /* N300 卡片描边，官方色彩页明文 */
}
.card.is-s1{box-shadow:0 1px 2px -2px rgba(31,35,39,0.02)}
.card.is-s2{box-shadow:0 2px 4px -4px rgba(31,35,39,0.02)}
.card.is-s3{box-shadow:0 3px 6px -6px rgba(31,35,39,0.05)}
.card.is-dragging{opacity:.95;box-shadow:0 3px 6px -6px rgba(31,35,39,0.05)}
```

- 官方投影参数表（PC 端 shadow-down，色值 #1F2327）：S1 X0/Y1/Blur2/Spread-2/2%；S2 X0/Y2/Blur4/Spread-4/2%；S3 X0/Y3/Blur6/Spread-6/5%；S4 X0/Y4/Blur8/Spread-8/6%；S5 X0/Y6/Blur12/Spread-10/，S5 transparency 为 6%（官方明文）。
- 官方明文：投影如已足够区分层级，则可不增加描边或分割线。
- 官方明文：卡片背景色与页面背景色需要有足够对比度，避免卡片与页面融为一体。
- 无投影时可用蓝色外框与背景区分，通常用于多个卡片并排且需加重选择状态的情况。

### 输入框 Input

官方输入框页给出完整尺寸：高度 28px / 32px / 40px 三档，最小宽度 240px、最大宽度 600px。此前「官方未公开输入框高度」的判断已更正。

| 状态 | 表现 |
|---|---|
| default | 圆角 Radius-S 6px，描边 Border 1 #D0D3D6（官方色彩页明文）；占位符文字 N500 #8F959E（官方明文） |
| 尺寸 | 高度 28px / 32px / 40px 三个尺寸；最小宽度 240px，最大宽度 600px（官方输入框页明文） |
| 七种状态 | Normal、Hover、Activated、Inputting、Input complete、Disable、Error 七个状态，所有状态都有明确区分（官方输入框页明文） |
| focus | Activated 态；官方未给出具体描边色值，本表用品牌蓝 #1456F0，需人工复核 |
| disabled | 文字与描边使用 N400 #BBBFC4；背景为 Background 1 #EFF0F1（官方色彩页明文：输入框 disable 态时的背景色） |
| 带图标输入框 | icon 距输入框边距 12px，icon 与文字间距 8px，多个 icon 之间间距 8px（官方输入框页明文） |
| 数字增减器 | 宽度固定 32px，不随输入框宽度变化（官方输入框页明文） |
| 文本域 | 高度支持自定义，推荐高度 92px（官方输入框页明文） |

```css
.input{
  height:32px;padding:0 12px;      /* 官方三档之一 32px */
  min-width:240px;max-width:600px;  /* 官方明文 */
  border-radius:6px;            /* Radius-S 官方明文 */
  border:1px solid #D0D3D6;     /* Border 1 官方色彩页明文 */
  background:#FFFFFF;
  font-size:14px;line-height:22px;color:#1F2329;
}
.input::placeholder{color:#8F959E}  /* N500 官方明文 */
.input[disabled]{color:#BBBFC4;border-color:#BBBFC4;background:#EFF0F1}
```

- 输入框高度官方明确给出三档 28 / 32 / 40px，不是推荐值。
- 输入框最小宽度 240px、最大宽度 600px 是官方明文，不要让输入框无限撑满。
- disabled 态背景是 Background 1 #EFF0F1，官方色彩页背景色表写明「输入框 disable 态时的背景色」。
- 输入框圆角固定 Radius-S 6px，与按钮同档。

### 列表项 List Item

消息列表、文档树、表格行的通用形态。官方 ae.feishu.cn 给出选中与悬浮的背景色定义。

| 状态 | 表现 |
|---|---|
| default | 文字 N900 #1F2329，二级信息 N600 #646A73，三级图标与未选中 tab 图标 N500 #8F959E（官方明文） |
| hover | 悬浮项背景色 #1F2329、8% 透明度（官方 ae.feishu.cn 列表页与小程序样式页双出处） |
| selected | 选中项背景色 #3370FF、8% 透明度（官方 ae.feishu.cn 列表页明文；官方小程序功能色 Info_B500 同为 #3370ff） |
| disabled | 文字与图标使用 N400 #BBBFC4（官方明文） |
| 表格行高（官方） | 官方表格页给出三档行高：基础型（文本内容与上下分割线间距 12px，优先选择）/ 紧凑型（8px）/ 宽松型（16px）；文本类列 14px 字号、22px 行高（官方表格页明文） |
| 表格列宽（官方） | 勾选列固定 40px，展开列固定 28px，列内容距单元格左右各 12px；人员头像列与标签元素 24px（官方表格页明文） |

```css
.list-item{
  display:flex;align-items:center;gap:8px;
  height:48px;padding:0 16px;   /* 行高仍为推荐值，官方只给表格行高三档 */
  color:#1F2329;font-size:14px;line-height:22px;
}
.list-item:hover{background:rgba(31,35,41,0.08)}
.list-item:active{background:rgba(31,35,41,0.12)}
.list-item.is-selected{background:rgba(51,112,255,0.08)}
.list-item .sub{color:#646A73;font-size:12px}
.list-item .ico{color:#8F959E}
```

- 官方列表页给出的选中背景是 #3370FF 8%，与品牌色 #1456F0 不同——两个蓝在官方文档中并存（#3370ff 同时是小程序功能色 Info_B500）。
- hover 与 press 分别是 N900 的 8% 与 12%，分割线是 15%，三档透明度递增关系必须保持。
- 行高 48px 仍为推荐值：官方只公开了表格的三档行高（基础 12px / 紧凑 8px / 宽松 16px padding），未公开通用列表项行高。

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

与钉钉的第三重差异在留白策略：飞书把大量空间留给文档正文与协作区域，官方表格页给出三档行高（基础 12px / 紧凑 8px / 宽松 16px padding）并要求「如无特殊需求优先选择基础型」；钉钉把空间留给流程节点与组织架构树，列表更密、卡片更满。飞书的界面在视觉上「更空」，因为它假设用户会长时间停留在文档里；钉钉的界面「更满」，因为它假设用户是快速完成一个审批动作就离开。**云文档正文的具体行高与最大行宽官方未公开，仍需人工复核。**

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| base | `4px` | 间距基准单位：官方明文「以 4px 为元素单位进行扩展」；官方间距阶梯图为 4 / 8 / 12 / 16 / 20 / 24 | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style) |
| title-content | `12px` | 消息卡片标题与内容的间距（官方明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| component-gap | `16px` | 消息卡片内容区组件之间的间距（官方明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications) |
| card-gap-shadow | `16px` | 带投影卡片之间的间距（官方明文建议） | [来源](https://open.larkenterprise.com/document/design-specification/component---data-display/card) |
| card-gap-flat | `12px` | 不带投影卡片之间的间距（官方明文建议） | [来源](https://open.larkenterprise.com/document/design-specification/component---data-display/card) |
| card-inner | `12px` | 卡片整体内容与卡片容器上下左右边距建议 12px（官方卡片页明文） | [来源](https://open.feishu.cn/document/design-specification/component---data-display/card) |
| btn-group-m | `12px` | Medium 尺寸按钮组中两按钮间距（官方明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/component---data-entry/button/button_basic) |
| btn-group-s | `8px` | Small 尺寸按钮组中两按钮间距（官方明文） | [来源](https://open.feishu.cn/document/tools-and-resources/design-specification/component---data-entry/button/button_basic) |
| table-row-base | `12px` | 表格基础型行高：文本内容与上下分割线间距 12px，官方称「如无特殊需求优先选择基础型」 | [来源](https://open.feishu.cn/document/design-specification/component---data-display/table) |
| table-row-compact | `8px` | 表格紧凑型行高（官方明文） | [来源](https://open.feishu.cn/document/design-specification/component---data-display/table) |
| table-row-loose | `16px` | 表格宽松型行高（官方明文） | [来源](https://open.feishu.cn/document/design-specification/component---data-display/table) |
| table-cell-x | `12px` | 列内容始终距离单元格左右 12px（官方明文） | [来源](https://open.feishu.cn/document/design-specification/component---data-display/table) |
| input-icon-edge | `12px` | 带图标输入框 icon 距输入框边距 12px（官方明文） | [来源](https://open.feishu.cn/document/design-specification/component---data-entry/input) |
| input-icon-gap | `8px` | 带图标输入框 icon 与文字、多 icon 之间间距 8px（官方明文） | [来源](https://open.feishu.cn/document/design-specification/component---data-entry/input) |
| border | `1px` | 描边宽度：Web 端可交互控件 1px、卡片 1px（inside 内描边）、Feed 与设置页分割线 1px、移动端 0.5px（官方明文） | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |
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
| Level 1 无投影卡片 | `background:#FFFFFF; border:1px solid #DEE0E3（N300 卡片描边，官方色彩页明文，内描边）` | 多个小卡片或嵌套卡片，通过描边与背景划分层级 | [来源](https://open.feishu.cn/document/design-specification/design-language/color) |
| Level 2 Shadow-S-down（S1） | `box-shadow:0 1px 2px -2px rgba(31,35,39,0.02)` | 应用卡片、功能入口、消息提示等小投影场景 | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| Level 3 Shadow-M-down（S2） | `box-shadow:0 2px 4px -4px rgba(31,35,39,0.02)` | 卡片 Hover & Pressed 态由 Border N300 升级为 Border N300 + Shadow-M | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |
| Level 4 Shadow-L-down（S3） | `box-shadow:0 3px 6px -6px rgba(31,35,39,0.05)` | Banner、邀请卡片等大面积卡片；拖拽态透明度 95% + Shadow-L-down | [来源](https://open.larkenterprise.com/document/design-specification/component---data-display/card) |
| Level 5 Shadow-S4 / S5 | `S4: 0 4px 8px -8px rgba(31,35,39,0.06)；S5: 0 6px 12px -10px rgba(31,35,39,0.06)（S1~S5 全部参数为官方样式页明文，S5 transparency 6%）` | 更高高程的全屏模态页与浮动面板 | [来源](https://open.feishu.cn/document/design-specification/design-language/style) |
| 方向变体 | `向下 y 为正 / 向上 y 为负 / 向右 x 为正 / 向左 x 为负` | 向下用于顶导与常规卡片；向上用于底部导航工具栏；向右用于左侧导航与侧拉窗；向左用于右侧导航与侧拉窗 | [来源](https://open.larkenterprise.com/document/design-specification/design-language/style) |

## 7. Do's and Don'ts

### Do

- ✅ 品牌色 #1456F0 只用于链接文字、button 文字和部分菜单的选中态文字——官方限定的三类场景。
- ✅ 文字颜色严格按 N900 #1F2329 / N600 #646A73 / N500 #8F959E / N400 #BBBFC4 四档取用。
- ✅ 同一页面文字颜色不超过三种，特殊场景最多四种（官方明文限定）。
- ✅ 背景色常规模式只用 N50 #F5F6F7 / N100 #F2F3F5 / N200 #EFF0F1 三档；可交互控件描边 N350 #D0D3D6（Border 1），卡片描边 N300 #DEE0E3（Border 2）——均为官方色彩页明文。
- ✅ 分割线用 N900 的 15% 透明度，hover 用 8%，press 用 12%，三档递增关系不要打乱。
- ✅ 圆角按面积递增取用：4px 原子组件 / 6px 按钮输入框 / 8px 小卡片 / 10px 大卡片与全屏模态 / 全圆角聚焦按钮；同一界面不超过 2 种。
- ✅ 投影用官方 S1~S5 参数表，色值 #1F2327，X 恒为 0px，Y 从 1px 递增到 6px。
- ✅ 消息卡片标题 16px Medium、正文 14px、备注 12px #646A73；标题与内容间距 12px，组件间距 16px。
- ✅ 基础按钮高度取 24 / 28 / 32 / 40 / 48px 梯度（Medium 32px 最常见）；图标按钮取 20 / 24 / 28 / 32 / 36px 梯度（Medium 28px 最常见）——两套官方梯度并存。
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
- ❌ 不要混用 #3370FF 与 #1456F0 两个蓝而不做说明：#1456F0 是官方色彩页与字体页的品牌色（也是卡片枚举 blue-600），#3370FF 是官方小程序功能色 Info_B500 与官方列表页选中项背景色；两者在官方文档中并存且各有定位。
- ❌ 不要让卡片背景与页面背景过于接近而没有投影，官方明文列为「避免」情形。
- ❌ 不要把 Link 用在非富文本/IM 场景，官方明文「除以下场景外，其他场景不推荐使用」。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开（官方） | 需人工复核 | 需人工复核 | 飞书官方样式页、字体页、卡片页、输入框页、表格页与消息卡片规范均未给出任何响应式断点数值；官方只提供 Mobile @1x 组件档位、0.5px 描边与移动端独立字阶表。来源：https://open.feishu.cn/document/design-specification/design-language/style 与 https://open.feishu.cn/document/design-specification/design-language/font |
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

官方字体页分别给出 PC 端与移动端（1 倍环境）两套完整字阶表，均为图文明文：PC 端 30/46、24/36、20/30、18/28、16/24、14/22、12/20、10/16；移动端 26/40、24/36、20/30、17/26、16/24、14/22、12/20、10/16。移动端正文为 16px（PC 端为 14px），这是官方给出的跨端差异，不再是推导值。官方卡片文本枚举同时支持为移动端与桌面端定义不同字号。来源：https://open.feishu.cn/document/design-specification/design-language/font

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

- 品牌色 #1456F0 —— **已核实**。官方色彩页明文：「选取基础色中的蓝色 #1456F0 作为品牌色。应用场景包括：行动号召、选中状态、信息高亮、插画设计等」；官方字体页明文：「主品牌色选取了功能色中的蓝色 #1456F0」。来源：https://open.feishu.cn/document/design-specification/design-language/color 与 https://open.feishu.cn/document/design-specification/design-language/font
- 功能色具体 hex —— **已核实，本次新增**。官方色彩页功能色色板图明文给出两套四档：文字态 Success #32A645 / Warning #ED6D0C / Error #F54A45 / Info #1456F0；内容态 Success #35BD4B / Warning #FF811A / Error #F54A45 / Info #1456F0。此前文档中的状态绿 #34C724、状态红 #F54A45、状态橙「需人工复核」、状态灰「需人工复核」已按官方值更正。来源：https://open.feishu.cn/document/design-specification/design-language/color（图片 https://sf3-cn.feishucdn.com/obj/open-platform-opendoc/ed834ed2c12527dca79b073b6f606b02_Fu1CITN7bZ.png 与 https://sf3-cn.feishucdn.com/obj/open-platform-opendoc/10f9c1ca284329308071d61e0ad5bfbc_zBzYnCQGjt.png）
- 小程序功能色代号 —— **已核实，本次新增**。官方小程序样式页功能色图明文：Error_R500 #F54A45 / Warning_O500 #FF8800 / Success_G500 #34C724 / Info_B500 #3370ff。即此前来自第三方的 #34C724 与 #3370FF 恰好与官方小程序功能色一致，但来源须改为官方。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style（图片 https://sf3-cn.feishucdn.com/obj/open-platform-opendoc/6915f734f1e122fa4be8ffa313000450_W5n5zwK5Nk.png）
- blue 家族 -600 与八色分类色板 —— **已核实，本次新增**。官方卡片颜色枚举页给出 blue / blue-50~blue-900 全 11 档浅色与深色 hex（blue-600 浅 #1456F0 / 深 #75A4FF，blue-500 浅 #336DF4 / 深 #4C88FF），并给出 carmine / green / indigo / lime / grey / orange / purple / red / sunflower / turquoise / violet / wathet / yellow 共 14 色系 × 11 档。第三方仓库 riba2534/feishu-cli 的色板不再作为来源。来源：https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color
- N300 / N200 / N100 / N50 的具体 hex —— **已核实，本次更正**。官方小程序样式页中性色图明文：N1000 #000000 / N950 #0F1114 / N900 #1F2329 / N800 #2B2F36 / N700 #373C43 / N650 #51565D / N600 #646A73 / N500 #8F959E / N400 #BBBFC4 / N350 #D0D3D6 / N300 #DEE0E3 / N200 #EFF0F1 / N100 #F2F3F5 / N50 #F5F6F7 / N00 #FFFFFF。此前「N300 填 #DEE0E3 是推荐值」的判断已更正为官方值。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style（图片 https://sf3-cn.feishucdn.com/obj/open-platform-opendoc/1d40e3c67beaa123dffca2560dd7a869_dEcWAkV3IM.png）
- 描边与填充色 —— **已核实，本次新增**。官方色彩页描边与填表明文：Border 1（可交互控件描边）#D0D3D6 / Border 2（卡片描边）#DEE0E3 / Disable Fill #EFF0F1；Checkbox 未选中描边 #8F959E、选中 disable 描边 #BBBFC4、未选中 disable 填充 #EFF0F1。来源：https://open.feishu.cn/document/design-specification/design-language/color
- 背景色三档 —— **已核实，本次新增**。官方色彩页背景色表明文：Background 1 #EFF0F1（输入框 disable 背景、下拉选项 hover 背景）/ Background 2 #F2F3F5 / Background 3 #F5F6F7；官方样式页另给弹窗遮罩 rgba(0,0,0,0.55)。来源：https://open.feishu.cn/document/design-specification/design-language/color 与 https://open.feishu.cn/document/design-specification/design-language/style
- 品牌色 #1456F0 与列表选中色 #3370FF 的关系 —— **已核实，两个蓝在官方文档中并存且各有定位**。#1456F0 是官方色彩页与字体页明文的品牌色、也是卡片枚举 blue-600；#3370FF 是官方小程序功能色 Info_B500、也是官方 ae.feishu.cn 列表页选中项背景色。两者不是新旧版本关系，需人工复核现行客户端以哪个为列表选中主色。来源：https://open.feishu.cn/document/design-specification/design-language/color 、 https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style 、 https://ae.feishu.cn/hc/zh-CN/articles/602306360669
- 深色模式全部 UI 色值 —— **已核实，本次更正**。官方卡片颜色枚举页给出深色主题全套对应值：N00 #0A0A0A / N50 #1A1A1A / N100 #292929 / N200 #373737 / N300 #434343 / N350 #505050 / N400 #5F5F5F / N500 #757575 / N600 #A6A6A6 / N650 #CFCFCF / N700 #E0E0E0 / N800 #E8E8E8 / N900 #EBEBEB / N950 #F8F8F8 / N1000 #FFFFFF；blue-600 深 #75A4FF / blue-500 深 #4C88FF / blue-400 深 #3370EB。此前文档中的 #E8E9EB / #A0A4AA / #73787E / #4E5258 / #4C83FF / #6E9BFF 全部为推导值，已按官方值更正。来源：https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color
- 分割线与交互态透明度 —— **已核实，本次解决冲突**。官方小程序样式页图文明文：Divider N900 15% / Hover N900 8% / Focus N900 12% / Pressed N900 12% / Disabled N400 #BBBFC4，与该页正文文字「分割线：N900，15%透明度；Hover态：N900，8%透明度；Press按压态：N900，12%透明度」完全一致。官方样式页分割线表同样给出「#1f2329, 15%」。此前两个镜像域 8%/12% vs 10%/15% 的冲突已解决：现行官方值为 15% / 8% / 12% / 12%。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style 与 https://open.feishu.cn/document/design-specification/design-language/style
- 中性色透明度梯度 —— **已核实，本次新增**。官方色彩页明文：中性色使用透明度时只能使用 #1F2329 与 #FFFFFF 两种色号，适用亮色与暗色背景，并适用统一梯度 5% / 10% / 15% / 20% / 30% / 40% / 50% / 60% / 69% / 80% / 89%。来源：https://open.feishu.cn/document/design-specification/design-language/color
- 字体族 —— **已核实，本次更正**。官方字体页仍以图片渲染字体族示例，但飞书官网生产 CSS https://sf3-scmcdn-cn.feishucdn.com/obj/feishu-static/marketing-fe/feishu-website/static/css/vendor-feishu-foundation-DSxhiJZq.css 中 `.ud__lang-zh body,input,button,select,optgroup,textarea` 的 font-family 声明为 `LarkHackSafariFont, LarkEmojiFont, LarkChineseQuote, -apple-system, BlinkMacSystemFont, Helvetica Neue, Tahoma, PingFang SC, Microsoft Yahei, Arial, Hiragino Sans GB, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", Segoe UI Symbol, "Noto Color Emoji"`，为官方生产字体栈，非推导。digits 栈的 Lark Circular 来自官网 index CSS 中的 font-family 声明，其是否为现行数字专用字体需人工复核。
- 字重 400 / 500 / 600 —— 已核实。官方字体页明文：「飞书在 Mac 里只出现 Regular『代码400』和 Medium『代码500』的两种字体重量，大标题类型加粗会使用 semibold『代码600』」。来源：https://open.feishu.cn/document/design-specification/design-language/font
- PC 端字阶与行高 —— **已核实，本次新增**。官方字体页 PC 端字阶图明文：30/46 Semibold、24/36 Semibold、20/30 Medium、18/28 Medium、16/24 Medium、16/24 Regular、14/22 Medium、14/22 Regular、12/20 Regular、12/20 Medium、10/16 Medium、10/16 Regular。来源：https://open.feishu.cn/document/design-specification/design-language/font（图片 https://sf3-cn.feishucdn.com/obj/open-platform-opendoc/f88398e5c2ab105097c52efedae10a32_tfFHsEUOCi.png）
- 移动端字阶与行高 —— **已核实，本次新增**。官方字体页移动端字阶图明文：26/40 Semibold、24/36 Semibold、20/30 Medium、17/26 Medium、17/26 Regular、16/24 Medium、16/24 Regular、14/22 Medium、14/22 Regular、12/20 Medium、12/20 Regular、10/16 Medium、10/16 Regular。来源：https://open.feishu.cn/document/design-specification/design-language/font（图片 https://sf3-cn.feishucdn.com/obj/open-platform-opendoc/a215b6ce0965a98f43319e8174bdd59e_HLSHutsOI5.png）
- 圆角 Radius-XS 4px / Radius-S 6px / Radius-M 8px / Radius-L 10px / Radius-XL 全圆角 及「同一界面不要超过 2 种圆角」—— 已核实。官方样式页明文。来源：https://open.feishu.cn/document/design-specification/design-language/style
- PC 端投影 shadow-down 参数表 —— 已核实并补全。官方样式页明文给出 S1~S5 三行参数与色值 #1F2327：S1 X0/Y1/Blur2/Spread-2/2%，S2 X0/Y2/Blur4/Spread-4/2%，S3 X0/Y3/Blur6/Spread-6/5%，S4 X0/Y4/Blur8/Spread-8/6%，S5 X0/Y6/Blur12/Spread-10/6%。此前「S5 transparency 被截断需人工复核」已解决，S5 为 6%。主色投影 shadow-down-pri 色值 #245BDB 亦为官方明文。来源：https://open.feishu.cn/document/design-specification/design-language/style
- 按钮高度梯度 —— **已核实，本次更正**。官方基础按钮页明文：ExtraLarge 48px / Large 40px / Medium 32px（最常见）/ Small 28px / ExtraSmall 24px；官方图标按钮页明文：ExtraLarge 36px / Large 32px / Medium 28px（最常见）/ Small 24px / ExtraSmall 20px。两套梯度并存，按变体区分。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/component---data-entry/button/button_basic 与 https://open.feishu.cn/document/design-specification/component---data-entry/button/button_icon
- 输入框高度与宽度 —— **已核实，本次更正**。官方输入框页明文：「输入框高度有 28px，32px，40px 三个尺寸，原则上不对宽度做限制，但建议输入框最小宽度 240px，最大宽度 600px」；数字增减器宽度固定 32px；文本域推荐高度 92px；带图标输入框 icon 距边 12px、icon 间 8px。此前「官方未公开输入框高度」的判断已更正。来源：https://open.feishu.cn/document/design-specification/component---data-entry/input
- 表格行高与列宽 —— **已核实，本次新增**。官方表格页明文：按行高提供基础（12px padding，优先选择）/ 紧凑（8px）/ 宽松（16px）三型；文本类列 14px 字号、22px 行高；勾选列宽固定 40px、展开列固定 28px；列内容距单元格左右 12px；人员头像列与标签元素 24px；分割线 1px N900*15%。来源：https://open.feishu.cn/document/design-specification/component---data-display/table
- 卡片间距与描边 —— 已核实。官方卡片页明文：带投影卡片间距 16px、不带投影 12px；内容与容器边距建议 12px；标题与内容间距 12px；描边 color N300、border 1px inside 内描边；拖拽态透明度 95% + Shadow-L-down。来源：https://open.feishu.cn/document/design-specification/component---data-display/card
- 消息卡片 #1F2329（普通文本）/ #1C4CBA（超链接）/ #646A73（文本列表 12px）与 16px Medium 标题、14px 正文、12px 备注、标题与内容 12px、组件间距 16px —— 已核实。官方消息卡片设计规范明文。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications
- 卡片文本尺寸枚举 heading-0 30px / heading-1 24px / heading-2 20px / heading-3 18px / heading-4 16px / heading 16px / normal 14px / xxxx-large 30px / large 16px / medium 14px / small 12px / x-small 10px —— 已核实。官方 plain-text 组件文档明文。来源：https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text
- 间距基准 4px —— 已核实并补全阶梯。官方小程序样式页明文「在设计上，以 4px 为元素单位进行扩展」，间距阶梯图为 4 / 8 / 12 / 16 / 20 / 24。来源：https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style
- 列表项行高 48px、侧栏宽度 —— **仍为推荐值，需人工复核**。官方只公开了表格的三档行高（基础 12px / 紧凑 8px / 宽松 16px padding）与表格列宽，未公开通用列表项行高与侧栏宽度。已尝试来源：https://open.feishu.cn/document/design-specification/design-language/style 、 https://open.feishu.cn/document/design-specification/component---data-display/table 、 https://open.feishu.cn/document/design-specification/design-language/layout
- 文档正文行高 1.6~1.8 与最大行宽 —— **仍为推荐值，需人工复核**。官方设计语言页、字体页、布局页均未给出云文档正文的行高与最大行宽；本文档 doc-body token 记为 16px / 28px 行高（对齐移动端正文 16px 与 4N 间距），需人工复核。
- 响应式断点（<768px / 768~1024px / ≥1024px）—— **仍为推导值，需人工复核**。官方样式页给出了 Mobile @1x 组件与 0.5px 描边档位，官方字体页给出了移动端独立字阶表，但均未给出任何断点数值；本文档断点为推导值。来源：https://open.feishu.cn/document/design-specification/design-language/style 与 https://open.feishu.cn/document/design-specification/design-language/font
- 第三方来源已全部替换 —— 原 riba2534/feishu-cli 的 blue 家族与八色色板、larksuite/cli 的颜色枚举文档，现已分别由官方卡片颜色枚举页 https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color 与官方小程序样式页 https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style 取代，spec 中不再引用第三方仓库作为色值来源。
- 抓取方法说明 —— open.feishu.cn 的 HTML 页面为前端渲染，web_fetch 只返回标题；**但同一 URL 加 `.md` 后缀可取到官方纯 Markdown 正文（页面 head 中有 alternate 声明）**，本次全部官方色值与尺寸均通过 .md 版本取得。来源：https://open.feishu.cn/document/design-specification/design-language/color.md 、 https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color.md
- 与钉钉的气质差异说明 —— 钉钉的品牌蓝 #007FFF 来自 dingtalk.com 官网 CSS 实测，官方 JSON 卡片规范明确「实际色值与透明度由客户端按当前平台与主题解析，协议不固定色值」；飞书则给出确定数值。本文档「与钉钉差异」的相关表述基于此对比，需人工复核。来源：https://open.dingtalk.com/document/development/json-card-design-specification.md

### 来源

- https://open.feishu.cn/document/design-specification/design-language/color
- https://open.feishu.cn/document/design-specification/design-language/color.md
- https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style
- https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color
- https://open.feishu.cn/document/feishu-cards/enumerations-for-fields-related-to-color.md
- https://open.feishu.cn/document/design-specification/design-language/font
- https://open.feishu.cn/document/design-specification/design-language/style
- https://open.feishu.cn/document/tools-and-resources/design-specification/component---data-entry/button/button_basic
- https://open.feishu.cn/document/design-specification/component---data-entry/button/button_icon
- https://open.feishu.cn/document/design-specification/component---data-entry/input
- https://open.feishu.cn/document/design-specification/component---data-display/table
- https://open.feishu.cn/document/design-specification/component---data-display/card
- https://open.feishu.cn/document/design-specification/design-language/icon
- https://open.feishu.cn/document/design-specification/design-language/layout
- https://open.feishu.cn/document/tools-and-resources/design-specification/message-card-design-specifications
- https://open.feishu.cn/document/tools-and-resources/design-specification/gadget-design-specification/visual-specifications/style
- https://open.larkoffice.com/document/feishu-cards/card-json-v2-components/content-components/plain-text
- https://ae.feishu.cn/hc/zh-CN/articles/602306360669
- https://sf3-scmcdn-cn.feishucdn.com/obj/feishu-static/marketing-fe/feishu-website/static/css/vendor-feishu-foundation-DSxhiJZq.css
- https://sf3-scmcdn-cn.feishucdn.com/obj/feishu-static/marketing-fe/feishu-website/static/css/index-CirhDfhg.css
- https://sf3-scmcdn-cn.feishucdn.com/obj/feishu-static/marketing-fe/feishu-website/static/css/vendor-feishu-components-JAnyQWwL.css
- https://www.feishu.cn/
- https://open.dingtalk.com/document/development/json-card-design-specification.md
