# Ant Design 桌面版 DESIGN.md

> seed token + 派生算法：14px 基准、6px 圆角、32px 控件高度的蓝色中后台

> 目录：`designs/ant-design/` · 分类：工具与效率

## 1. Visual Theme & Atmosphere

Ant Design 桌面版的核心不是一张色值表，而是一套**派生算法**。设计师只写十几个 seed token（`colorPrimary: '#1677ff'`、`fontSize: 14`、`borderRadius: 6`、`controlHeight: 32`、`sizeUnit: 4`、`sizeStep: 4`、`motionUnit: 0.1`…），`components/theme/themes/default/index.ts` 把它们喂给 `genColorMapToken` / `genFontMapToken` / `genSizeMapToken` / `genControlHeight` / `genCommonMapToken` 五个生成器，产出上千个 map token 与 alias token。改一个 `colorPrimary`，整套 hover / active / border / bg / text 10 档色阶全部重算——这是它与本仓库已收录的 `alipay`（用 `ant-design-mobile` 的静态 Less 变量）最本质的区别。

色阶派生由 `@ant-design/colors` 的 `generate()` 完成：在 HSV 空间里向上生成 5 个浅色（色相步长 2、饱和度步长 0.16、亮度步长 0.05），向下生成 4 个深色（饱和度步长 0.05、亮度步长 0.15）。`#1677ff` 由此得到 `#e6f4ff / #bae0ff / #91caff / #69b1ff / #4096ff / #1677ff / #0958d9 / #003eb3 / #002c8c / #001d66`。再由 `genColorMapToken` 映射成语义：`colorPrimaryBg`=第1档、`colorPrimaryBgHover`=第2档、`colorPrimaryBorder`=第3档、`colorPrimaryBorderHover`=第4档、`colorPrimaryHover`=第5档、`colorPrimary`=第6档、`colorPrimaryActive`=第7档、`colorPrimaryTextHover/Text/TextActive`=第8/9/10档。

与 `alipay` 的第二个区别是**中性色的派生方式**。桌面版不写死灰阶 hex，而是用 `colorTextBase`（默认 `#000`）+ alpha 派生文字四级：`colorText` 0.88、`colorTextSecondary` 0.65、`colorTextTertiary` 0.45、`colorTextQuaternary` 0.25；用 `colorBgBase`（默认 `#fff`）+ `FastColor.darken()` 派生背景：`colorBgLayout` = darken(4) = `#f5f5f5`、`colorBgContainer` = `#ffffff`、`colorBorder` = darken(15) = `#d9d9d9`、`colorBorderSecondary` = darken(6) = `#f0f0f0`。而 `ant-design-mobile` 是移动优先的精简版，把这些值直接写成静态 Less 变量，没有 seed→map→alias 三层结构。

第三个区别是**暗黑模式是独立算法而不是反色**。`themes/dark/colors.ts` 用 `presetDarkPalettes` 预置色板（`#1677ff` → `#111a2c / #112545 / #15325b / #15417e / #1554ad / #1668dc / #3c89e8 / #65a9f3 / #8dc5f8 / #b7dcfa`），`generateColorPalettes` 的档位映射也被反转（`5: colors[6]`、`6: colors[5]`、`7: colors[4]`），`colorBgBase` 默认 `#000`、`colorTextBase` 默认 `#fff`，`getSolidColor` 从 `darken` 换成 `lighten`。结果是深色下 `colorPrimary` 变成 `#1668dc`、`colorBgContainer` 变成 `#141414`、`colorBgElevated` 变成 `#1f1f1f`、`colorBgLayout` 变成 `#000000`——主色略微压暗而不是提亮，这与 `alipay` 深色把主色提亮到 `#3086FF` 的做法方向相反。

**关键词：** seed token / 派生算法 / colorMap / 企业级中后台 / 蓝色主导 / 6px 圆角 / 14px 基准 / 暗色算法

**情绪：** 专业 / 稳定 / 中性 / 可扩展

**信息密度：** 中高。桌面表单页可容纳 8–12 行 32px 控件，行间距 16px，卡片内边距 24px，表格单元格上下 padding 各 16px。

**设计哲学：**

- 设计师只给 seed，工程师拿到 map 与 alias：三层 token 结构（Seed → Map → Alias）是它的骨架。
- 色阶由算法生成而非手写，保证改一个主色时整套语义色一致重算。
- 中性色用 alpha 与 darken/lighten 派生，不写死灰阶，天然支持深浅两套主题。
- 尺寸走 4 的倍数：`sizeUnit` 4 × `sizeStep` 4 派生出 4/8/12/16/20/24/32/48。
- 控件高度统一：controlHeight 32，SM 24（×0.75）、XS 16（×0.5）、LG 40（×1.25）。
- 圆角也由算法派生：`borderRadius` 6 → XS 2、SM 4、LG 8、Outer 4。

**Key Characteristics:**

- 主色 `colorPrimary` `#1677FF`，hover `#4096FF`、active `#0958D9`、bg `#E6F4FF`、border `#91CAFF`。
- 功能色 seed：成功 `#52C41A`、警告 `#FAAD14`、错误 `#FF4D4F`、信息 `#1677FF`。
- 预设色 13 个：blue / purple / cyan / green / magenta / red / orange / yellow / volcano / geekblue / gold / lime / pink（pink 为 magenta 的废弃别名）。
- 文字四级 alpha：`rgba(0,0,0,0.88)` / `0.65` / `0.45` / `0.25`。
- 背景三级：`colorBgLayout` `#F5F5F5`、`colorBgContainer` `#FFFFFF`、`colorBgElevated` `#FFFFFF`。
- 边框两级：`colorBorder` `#D9D9D9`、`colorBorderSecondary` `#F0F0F0`；分割线 `colorSplit` `rgba(5,5,5,0.06)`。
- 圆角四档：XS 2 / SM 4 / 基础 6 / LG 8，另有 Outer 4。
- 控件高度四档：XS 16 / SM 24 / 默认 32 / LG 40。
- 字阶由 `fontSize` 14 经 `base × e^(i/5)` 派生：12 / 14 / 16 / 20 / 24 / 30 / 38 / 46 / 56 / 68。
- 动效三档时长 0.1s / 0.2s / 0.3s，曲线 `cubic-bezier(0.215, 0.61, 0.355, 1)`。

## 2. Color Palette & Roles

seed 色值取自 `components/theme/themes/seed.ts`（HTTP 200 实读）。10 档色阶与全部 map / alias token 由**官方算法**产出：本次把 `@ant-design/colors@8.0.1` 的 `generate()`、`@ant-design/fast-color@3.0.1` 的 `FastColor`、`themes/default/colors.ts`、`themes/dark/colors.ts`、`themes/shared/genColorMapToken.ts`、`components/theme/util/alias.ts`、`util/getAlphaColor.ts` 逐文件抓取后逐行移植执行，并用官方测试 `components/theme/__tests__/token.test.tsx` 的断言（`colorPrimary: '#ff0000'` → `colorPrimaryHover: '#ff3029'`、`orange: '#ff8800'` → `orange9: '#8c3d00'`）交叉验证通过。

### 主色派生 10 档（colorPrimary → 语义映射）

`generate('#1677ff')` 的 10 档输出；`genColorMapToken` 把第 1/2/3/4/5/6/7/8/9/10 档分别映射为 Bg / BgHover / Border / BorderHover / Hover / Base / Active / TextHover / Text / TextActive。注意第 8/9/10 档复用第 5/6/7 档（`8: colors[4]`、`9: colors[5]`、`10: colors[6]`）。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| colorPrimaryBg | `#E6F4FF` | 第 1 档：主色浅底（选中项背景 `controlItemBgActive`、按钮 light 底） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorPrimaryBgHover | `#BAE0FF` | 第 2 档：主色浅底 hover（`controlItemBgActiveHover`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorPrimaryBorder | `#91CAFF` | 第 3 档：主色描边（按钮 light active 底） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorPrimaryBorderHover | `#69B1FF` | 第 4 档：主色描边 hover | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorPrimaryHover | `#4096FF` | 第 5 档：主按钮 hover、default 按钮 hover 边框与文字 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorPrimary | `#1677FF` | 第 6 档：品牌主色（主按钮底、链接、选中菜单项文字） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| colorPrimaryActive | `#0958D9` | 第 7 档：主按钮 active、default 按钮 active 边框与文字 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorPrimaryTextHover | `#4096FF` | 第 8 档（复用第 5 档）：主色文字 hover | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorPrimaryText | `#1677FF` | 第 9 档（复用第 6 档）：主色文字 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorPrimaryTextActive | `#0958D9` | 第 10 档（复用第 7 档）：主色文字 active | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |

### 功能色与预设色（seed 声明值）

这些是 `seed.ts` 里写死的 seed 值，不是派生值。它们的 10 档色阶同样由 `generate()` 生成。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| colorSuccess | `#52C41A` | 成功 seed（`green` 预设色） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| colorWarning | `#FAAD14` | 警告 seed（`gold` 预设色） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| colorError | `#FF4D4F` | 错误 seed（注意不是预设 `red` 的 `#F5222D`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| colorInfo | `#1677FF` | 信息 seed（与主色同值） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset red | `#F5222D` | `defaultPresetColors.red`，预设色板基准 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset orange | `#FA8C16` | `defaultPresetColors.orange` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset volcano | `#FA541C` | `defaultPresetColors.volcano` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset geekblue | `#2F54EB` | `defaultPresetColors.geekblue` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset purple | `#722ED1` | `defaultPresetColors.purple` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset cyan | `#13C2C2` | `defaultPresetColors.cyan` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset magenta | `#EB2F96` | `defaultPresetColors.magenta`（`pink` 是它的废弃别名） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset yellow | `#FADB14` | `defaultPresetColors.yellow` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| preset lime | `#A0D911` | `defaultPresetColors.lime` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| colorErrorBgFilledHover | `#FFDFDC` | `mix(errorColors[1], errorColors[3], 50)`，危险按钮 light 态 hover 底 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |

### 中性色派生（colorTextBase / colorBgBase）

全部由 `themes/default/colors.ts` 的 `generateNeutralColorPalettes` 从 `#000` / `#fff` 派生：`getAlphaColor` 给文字与填充加 alpha，`getSolidColor`（`FastColor.darken`）给背景与边框降亮度。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| colorText | `rgba(0,0,0,0.88)` | 主要文字、标题（`colorTextHeading` 别名） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorTextSecondary | `rgba(0,0,0,0.65)` | 次要文字、标签文字（`colorTextLabel`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorTextTertiary | `rgba(0,0,0,0.45)` | 三级文字、描述、图标（`colorIcon`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorTextQuaternary | `rgba(0,0,0,0.25)` | 四级文字、占位符、禁用文字（`colorTextPlaceholder` / `colorTextDisabled`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorFill | `rgba(0,0,0,0.15)` | 填充最强档（`colorBgTextActive`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorFillSecondary | `rgba(0,0,0,0.06)` | 次级填充（`colorFillContent`、`colorBgTextHover`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorFillTertiary | `rgba(0,0,0,0.04)` | 三级填充（`colorBgContainerDisabled`、`controlItemBgHover`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorFillQuaternary | `rgba(0,0,0,0.02)` | 四级填充（`colorFillAlter`、`controlTmpOutline`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorBgLayout | `#F5F5F5` | `darken('#fff', 4)`：页面级底色、Layout footer 背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorBgContainer | `#FFFFFF` | `darken('#fff', 0)`：容器、卡片、输入框、表格底 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorBorder | `#D9D9D9` | `darken('#fff', 15)`：组件描边、default 按钮边框 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorBorderSecondary | `#F0F0F0` | `darken('#fff', 6)`：次级描边、表格表头分隔线 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| colorBgMask | `rgba(0,0,0,0.45)` | `new FastColor('#000').setA(0.45)`：Modal / Drawer 蒙层 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| colorSplit | `rgba(5,5,5,0.06)` | `getAlphaColor(colorBorderSecondary, colorBgContainer)`：分割线 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| controlOutline | `rgba(5,145,255,0.1)` | `getAlphaColor(colorPrimaryBg, colorBgContainer)`：输入框聚焦外环、主按钮阴影色 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |

### 组件级固定色（Layout / Table / Menu）

这些值写死在组件 style 里，不参与 seed 派生，是 Ant Design 桌面版中后台气质的来源。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Layout headerBg | `#001529` | Layout Header 默认背景（深蓝） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/layout/style/index.ts) |
| Layout siderBg | `#001529` | Layout Sider 默认背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/layout/style/index.ts) |
| Layout triggerBg | `#002140` | Sider 折叠触发条背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/layout/style/index.ts) |
| Menu darkItemBg | `#001529` | 深色菜单项背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/menu/style/index.ts) |
| Table headerBg | `#FAFAFA` | `onBackground(colorFillAlter, colorBgContainer)`：表头背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/table/style/index.ts) |
| Table rowHoverBg | `#FAFAFA` | 表格行 hover 背景（与表头同值） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/table/style/index.ts) |
| Menu itemSelectedBg | `#E6F4FF` | `controlItemBgActive` = `colorPrimaryBg`：选中菜单项背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/menu/style/index.ts) |
| Menu itemHoverBg | `rgba(0,0,0,0.06)` | `colorBgTextHover` = `colorFillSecondary`：菜单项 hover 背景 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/menu/style/index.ts) |
| colorTextLightSolid | `#FFFFFF` | `colorWhite`：主按钮文字、深色菜单选中项文字 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| colorErrorOutline | `rgba(255,38,5,0.06)` | `getAlphaColor(colorErrorBg, colorBgContainer)`：错误态输入框聚焦外环 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |

### 深色模式（Dark Mode）

深色主题由 `themes/dark/colors.ts` + `themes/dark/index.ts` 独立实现：`presetDarkPalettes` 预置色板替代 `generate()`，`generateColorPalettes` 的档位映射反转（`5: colors[6]`、`6: colors[5]`、`7: colors[4]`、`8: colors[6]`、`9: colors[5]`、`10: colors[4]`），`getSolidColor` 从 `darken` 换成 `lighten`，`colorBgBase` 默认 `#000`、`colorTextBase` 默认 `#fff`。`dark/index.ts` 还额外把 `colorPrimaryBg` 覆写为 `colorPrimaryBorder`、`colorPrimaryBgHover` 覆写为 `colorPrimaryBorderHover`。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| colorPrimary | `#1677FF` | `#1668DC` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorPrimaryHover | `#4096FF` | `#3C89E8` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorPrimaryActive | `#0958D9` | `#1554AD` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorPrimaryBg | `#E6F4FF` | `#15325B` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/index.ts) |
| colorPrimaryBgHover | `#BAE0FF` | `#15417E` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/index.ts) |
| colorPrimaryBorder | `#91CAFF` | `#15325B` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorSuccess | `#52C41A` | `#49AA19` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorWarning | `#FAAD14` | `#D89614` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorError | `#FF4D4F` | `#DC4446` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorText | `rgba(0,0,0,0.88)` | `rgba(255,255,255,0.85)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorTextSecondary | `rgba(0,0,0,0.65)` | `rgba(255,255,255,0.65)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorTextTertiary | `rgba(0,0,0,0.45)` | `rgba(255,255,255,0.45)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorTextQuaternary | `rgba(0,0,0,0.25)` | `rgba(255,255,255,0.25)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorFill | `rgba(0,0,0,0.15)` | `rgba(255,255,255,0.18)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorFillSecondary | `rgba(0,0,0,0.06)` | `rgba(255,255,255,0.12)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorFillTertiary | `rgba(0,0,0,0.04)` | `rgba(255,255,255,0.08)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorFillQuaternary | `rgba(0,0,0,0.02)` | `rgba(255,255,255,0.04)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorBgLayout | `#F5F5F5` | `#000000` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorBgContainer | `#FFFFFF` | `#141414` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorBgElevated | `#FFFFFF` | `#1F1F1F` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorBgSpotlight | `rgba(0,0,0,0.85)` | `#424242` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorBorder | `#D9D9D9` | `#424242` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorBorderSecondary | `#F0F0F0` | `#303030` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts) |
| colorBgMask | `rgba(0,0,0,0.45)` | `rgba(0,0,0,0.45)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |
| controlOutline | `rgba(5,145,255,0.1)` | `rgba(23,117,249,0.31)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| colorErrorOutline | `rgba(255,38,5,0.06)` | `rgba(238,38,56,0.11)` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans', sans-serif, 'Apple Color Emoji', 'Segoe UI Emoji', 'Segoe UI Symbol', 'Noto Color Emoji';
```

字体族是 seed token `fontFamily` 的原样值（`seed.ts` 第 38–40 行），优先系统界面字体，后接 Roboto / Helvetica Neue / Arial / Noto Sans 备用，末尾补四个 emoji 字体以保证彩色表情在 Windows / macOS / Linux 上一致。代码用 `fontFamilyCode: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, Courier, monospace`。**没有中文字体声明**——Ant Design 桌面版把中文交给系统回退，这是它与 `ant-design-mobile`（明确写 PingFang SC）的一个差异。字阶不是手写的：`genFontSizes(14)` 用 `14 × e^(i/5)` 生成 10 级再向下取偶数，行高统一用 `(fontSize + 8) / fontSize`。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| fontSizeHeading1 | 38px | 600 | 1.2105 | 一级标题（`fontSizes[6]`，`fontWeightStrong`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| fontSizeHeading2 | 30px | 600 | 1.2667 | 二级标题（`fontSizes[5]`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| fontSizeHeading3 | 24px | 600 | 1.3333 | 三级标题（`fontSizes[4]`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| fontSizeHeading4 | 20px | 600 | 1.4 | 四级标题（`fontSizes[3]` = `fontSizeXL`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| fontSizeHeading5 | 16px | 600 | 1.5 | 五级标题、Modal 标题、Card 头部（`fontSizes[2]` = `fontSizeLG`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| fontSizeXL | 20px | 400 | 1.4 | 超大正文（`fontSizes[3]`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| fontSizeLG | 16px | 400 | 1.5 | 大号正文、大号按钮与输入框（`fontSizes[2]`，`fontHeightLG` 24） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| fontSize | 14px | 400 | 1.5714 | 全局正文基准、按钮与输入框默认字号、表格单元格（`fontSizes[1]`，`fontHeight` 22） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| fontSizeSM | 12px | 400 | 1.6667 | 小号文字、Tag 文字、图标尺寸 `fontSizeIcon`（`fontSizes[0]`，`fontHeightSM` 20） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| display-56 | 56px | 需人工复核 | 1.1429 | 算法产出的第 9 级（`fontSizes[8]`），官方未映射到具名 token | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |
| display-68 | 68px | 需人工复核 | 1.1176 | 算法产出的第 10 级（`fontSizes[9]`），官方未映射到具名 token | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts) |

### 排版原则

- **字阶是算出来的**：改 `fontSize` seed 一个值，10 级字号与全部行高同步重算（`base × e^(i/5)`，取偶数）。
- **行高公式固定为 `(fontSize + 8) / fontSize`**：12px→1.6667、14px→1.5714、16px→1.5、20px→1.4、24px→1.3333、30px→1.2667、38px→1.2105。
- **`fontHeight` 是行高的像素取整**：14px×1.5714=22、16px×1.5=24、12px×1.6667=20，控件高度由它与 padding 反推。
- **字重只有 400 与 600**：正文 400，`fontWeightStrong` 600 用于标题与强调，组件 token `Button.fontWeight` 显式写 400。
- **正文基准是 14px**，比 `ant-design-mobile` 的 17px 主力小一号——桌面端靠信息密度取胜，移动端靠可读性。
- **字体族不含中文字体**，中文走系统回退；生成界面时不要擅自插入 PingFang SC 到 font-family 首位。

## 4. Component Stylings

### 按钮 Button

高度由 `controlHeight` 决定，字号由 `fontSize` 决定，横向内边距由 `paddingContentHorizontal - lineWidth` 决定——按钮几乎没有写死的尺寸。

| 状态 | 表现 |
|---|---|
| primary default | 背景 `colorPrimary` `#1677FF`，文字 `colorTextLightSolid` `#FFFFFF`，阴影 `0 2px 0 rgba(5,145,255,0.1)`（`primaryShadow`） |
| primary hover | 背景切到 `colorPrimaryHover` `#4096FF`（`--ant-button-bg-color-hover`） |
| primary active | 背景切到 `colorPrimaryActive` `#0958D9` |
| default default | 背景 `colorBgContainer` `#FFFFFF`、边框 `colorBorder` `#D9D9D9`、文字 `colorText`、阴影 `0 2px 0 rgba(0,0,0,0.02)`（`defaultShadow`） |
| default hover | 边框与文字都切到 `colorPrimaryHover` `#4096FF`，背景不变 |
| default active | 边框与文字都切到 `colorPrimaryActive` `#0958D9`，背景不变 |
| disabled | 背景 `colorBgContainerDisabled` = `colorFillTertiary` `rgba(0,0,0,0.04)`，边框 `colorBorderDisabled` `#D9D9D9`，文字 `colorTextDisabled` `rgba(0,0,0,0.25)` |
| danger | 背景 `colorError` `#FF4D4F`、阴影 `0 2px 0 rgba(255,38,5,0.06)`；hover `#FF7875`、active `#D9363E`；light 态 hover 底 `#FFDFDC` |
| text / link | 文字态 hover 背景 `textHoverBg` = `colorFillTertiary` `rgba(0,0,0,0.04)`；link 态 hover 背景 `transparent`，颜色走 `colorLinkHover` |
| focus | `lineWidthFocus` = `lineWidth × 3` = 3px，`focusOutline` 默认 true |

```css
.ant-btn{
  height: 32px;                     /* controlHeight */
  padding-inline: 15px;              /* paddingContentHorizontal(16) - lineWidth(1) */
  font-size: 14px; font-weight: 400;
  line-height: 1.5714;               /* getLineHeight(14) */
  border-radius: 6px;                /* borderRadius */
  border: 1px solid #d9d9d9;         /* lineWidth + colorBorder */
}
.ant-btn-primary{ background:#1677ff; border-color:#1677ff; color:#fff; box-shadow:0 2px 0 rgba(5,145,255,.1); }
.ant-btn-primary:hover{ background:#4096ff; border-color:#4096ff; }
.ant-btn-primary:active{ background:#0958d9; border-color:#0958d9; }
.ant-btn-default:hover{ color:#4096ff; border-color:#4096ff; }
.ant-btn-default:active{ color:#0958d9; border-color:#0958d9; }
.ant-btn[disabled]{ background:rgba(0,0,0,.04); border-color:#d9d9d9; color:rgba(0,0,0,.25); }
```

**HTML 结构：**

```html
<div class="ant-btn-group" role="group" aria-label="订单操作">
  <button type="button" class="ant-btn ant-btn-primary ant-btn-default">
    <span>立即购买</span>
  </button>
  <button type="button" class="ant-btn ant-btn-default">
    <span>加入购物车</span>
  </button>
  <button type="button" class="ant-btn ant-btn-dashed ant-btn-default">
    <span>稍后再看</span>
  </button>
  <button type="button" class="ant-btn ant-btn-primary ant-btn-dangerous">
    <span>取消订单</span>
  </button>
  <button type="button" class="ant-btn ant-btn-text" aria-label="查看物流">
    <span>查看物流</span>
  </button>
  <button type="button" class="ant-btn ant-btn-link" aria-label="查看账单详情">
    <span>查看账单详情</span>
  </button>
  <button type="button" class="ant-btn ant-btn-primary" disabled aria-disabled="true">
    <span>余额不足</span>
  </button>
  <button type="button" class="ant-btn ant-btn-primary ant-btn-loading"
          aria-busy="true" aria-live="polite">
    <span class="ant-btn-loading-icon" aria-hidden="true"></span>
    <span>正在提交</span>
  </button>
</div>
<button type="button" class="ant-btn ant-btn-primary ant-btn-lg ant-btn-block">
  <span>确认收货</span>
</button>
```

**React（官方包）：**

```jsx
import { Button, ConfigProvider } from 'antd';

export default function Demo() {
  return (
    <ConfigProvider theme={{ token: { colorPrimary: '#1677FF' } }}>
      <Button type="primary" loading={false}>立即购买</Button>
      <Button type="default">加入购物车</Button>
      <Button type="dashed">稍后再看</Button>
      <Button type="primary" danger>取消订单</Button>
      <Button type="text">查看物流</Button>
      <Button type="link" href="/bill/detail">查看账单详情</Button>
      <Button type="primary" disabled>余额不足</Button>
      <Button type="primary" size="large" block>确认收货</Button>
    </ConfigProvider>
  );
}

// 改 seed 一个值 → 10 档色阶与 hover / active / border / bg / text 全部重算
// export const BrandTheme = {
//   token: { colorPrimary: '#1677FF', borderRadius: 6, controlHeight: 32, fontSize: 14 },
//   components: { Button: { fontWeight: 400 } }
// };
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Button, ConfigProvider } from 'ant-design-vue';

const loading = ref(false);
const theme = {
  token: {
    colorPrimary: '#1677FF',
    borderRadius: 6,
    controlHeight: 32,
    fontSize: 14,
  },
};
function onBuy() {
  loading.value = true;
  setTimeout(() => { loading.value = false; }, 800);
}
</script>

<template>
  <ConfigProvider :theme="theme">
    <Button type="primary" :loading="loading" @click="onBuy">立即购买</Button>
    <Button type="default">加入购物车</Button>
    <Button type="dashed">稍后再看</Button>
    <Button type="primary" danger>取消订单</Button>
    <Button type="text">查看物流</Button>
    <Button type="primary" size="large" block>确认收货</Button>
  </ConfigProvider>
</template>

<style>
/* 组件 CSS 变量由 ConfigProvider 注入，类名与 DOM 层级保持官方原样 */
.ant-btn{ height: 32px; padding-inline: 15px; border-radius: 6px; }
</style>
```

- 三档高度：SM 24px、默认 32px、LG 40px（`controlHeight × 0.75 / 1 / 1.25`）。
- 三档字号：SM 14px、默认 14px、LG 16px（`contentFontSizeSM` / `contentFontSize` / `contentFontSizeLG`）。
- 三档横向内边距：SM 7px（`8 - lineWidth`）、默认 15px、LG 15px。
- 纵向内边距由公式反推：`max((controlHeight - fontSize × lineHeight) / 2 - lineWidth, 0)`，默认档算出约 4px。
- 图标与文字间距 `iconGap` = `marginXS` 8px。
- 按钮有 5 种 variant：outlined / dashed / solid / filled / text，另有 `ghost` 背景变体。

### 输入框 Input

高度与内边距完全由公式推导，聚焦时用 `controlOutlineWidth` 2px 的外环而不是改边框色。

| 状态 | 表现 |
|---|---|
| default | 背景 `colorBgContainer` `#FFFFFF`、边框 `colorBorder` `#D9D9D9`、文字 14px `colorText`、占位符 `colorTextPlaceholder` `rgba(0,0,0,0.25)` |
| hover | 边框切到 `hoverBorderColor` = `colorPrimaryHover` `#4096FF`，背景不变（`hoverBg` = `colorBgContainer`） |
| active / focus | 边框切到 `activeBorderColor` = `colorPrimary` `#1677FF`，外环 `activeShadow` = `0 0 0 2px rgba(5,145,255,0.1)` |
| error focus | 外环 `errorActiveShadow` = `0 0 0 2px rgba(255,38,5,0.06)`（`colorErrorOutline`） |
| warning focus | 外环 `warningActiveShadow` = `0 0 0 2px rgba(255,215,5,0.1)`（`colorWarningOutline`） |
| disabled | 文字 `colorTextDisabled` `rgba(0,0,0,0.25)`，背景 `colorBgContainerDisabled` `rgba(0,0,0,0.04)` |

```css
.ant-input{
  height: 32px;                                  /* controlHeight */
  padding-block: 4px;                             /* round((32 - 14*1.5714)/2) - 1 */
  padding-inline: 11px;                           /* paddingSM(12) - lineWidth(1) */
  font-size: 14px; line-height: 1.5714;
  border: 1px solid #d9d9d9;
  border-radius: 6px;
  background: #ffffff;
}
.ant-input:hover{ border-color:#4096ff; }
.ant-input:focus{ border-color:#1677ff; box-shadow:0 0 0 2px rgba(5,145,255,.1); }
.ant-input::placeholder{ color: rgba(0,0,0,.25); }
```

**HTML 结构：**

```html
<div class="ant-form-item">
  <label class="ant-form-item-label" for="ad-input-name" id="ad-label-name">
    <span class="ant-form-item-required" aria-hidden="true">*</span>收货人
  </label>
  <div class="ant-form-item-control">
    <span class="ant-input-affix-wrapper ant-input-affix-wrapper-lg">
      <span class="ant-input-prefix" aria-hidden="true"></span>
      <input id="ad-input-name" class="ant-input" type="text"
             placeholder="请输入收货人姓名"
             aria-labelledby="ad-label-name"
             aria-required="true" aria-invalid="false" autocomplete="name">
      <span class="ant-input-suffix" aria-hidden="true"></span>
    </span>
    <div class="ant-form-item-explain ant-form-item-explain-error" role="alert">
      请输入收货人姓名
    </div>
  </div>
</div>
<div class="ant-input-group-wrapper">
  <div class="ant-input-group">
    <span class="ant-input-group-addon">订单号</span>
    <input class="ant-input" type="text" value="TB202611200001"
           aria-label="订单号" readonly>
  </div>
</div>
```

**React（官方包）：**

```jsx
import { Input, Form, ConfigProvider } from 'antd';

export default function AddressForm() {
  return (
    <ConfigProvider theme={{ token: { colorPrimary: '#1677FF' } }}>
      <Form layout="vertical">
        <Form.Item
          label="收货人"
          name="receiver"
          rules={[{ required: true, message: '请输入收货人姓名' }]}
        >
          <Input placeholder="请输入收货人姓名" allowClear maxLength={20} />
        </Form.Item>
        <Form.Item label="订单号" name="orderNo">
          <Input addonBefore="订单号" defaultValue="TB202611200001" readOnly />
        </Form.Item>
        <Form.Item label="备注" name="remark" validateStatus="error" help="请输入备注">
          <Input.TextArea rows={3} status="error" placeholder="选填" />
        </Form.Item>
      </Form>
    </ConfigProvider>
  );
}

// 聚焦反馈是 2px 外环（controlOutlineWidth = lineWidth × 2），不是改边框色
// token: { controlOutlineWidth: 2, colorPrimary: '#1677FF', colorError: '#FF4D4F' }
```

**Vue 3（官方包）：**

```vue
<script setup>
import { reactive } from 'vue';
import { Input, Form, ConfigProvider } from 'ant-design-vue';

const form = reactive({ receiver: '', orderNo: 'TB202611200001', remark: '' });
const theme = { token: { colorPrimary: '#1677FF', borderRadius: 6, controlHeight: 32 } };

function onFinish(values) {
  console.log('提交', values);
}
</script>

<template>
  <ConfigProvider :theme="theme">
    <Form layout="vertical" :model="form" @finish="onFinish">
      <Form.Item label="收货人" name="receiver"
                 :rules="[{ required: true, message: '请输入收货人姓名' }]">
        <Input v-model:value="form.receiver" placeholder="请输入收货人姓名" allow-clear />
      </Form.Item>
      <Form.Item label="订单号" name="orderNo">
        <Input v-model:value="form.orderNo" addon-before="订单号" readonly />
      </Form.Item>
    </Form>
  </ConfigProvider>
</template>

<style>
/* 官方：padding-block 由 (controlHeight - fontSize × lineHeight) / 2 - lineWidth 反推 */
.ant-input{ height: 32px; padding-block: 4px; padding-inline: 11px; }
.ant-input:hover{ border-color: var(--ant-color-primary-hover); }
.ant-input:focus{ border-color: var(--ant-color-primary); box-shadow: 0 0 0 2px rgba(5,145,255,.1); }
</style>
```

- 横向内边距：默认 11px（`paddingSM 12 - lineWidth 1`）、SM 7px（`controlPaddingHorizontalSM 8 - 1`）、LG 11px。
- 纵向内边距由 `(controlHeight - fontSize × lineHeight) / 2 - lineWidth` 算出并保留一位小数。
- 前后置标签（addon）背景 `addonBg` = `colorFillAlter` `rgba(0,0,0,0.02)`。
- 前缀后缀内边距 `inputAffixPadding` = `paddingXXS` 4px。
- 聚焦外环宽度 `controlOutlineWidth` = `lineWidth × 2` = 2px。

### 卡片 Card

头部高度由字号与行高反推，body 内边距取 `paddingLG` 24px。

| 状态 | 表现 |
|---|---|
| default | 背景 `colorBgContainer` `#FFFFFF`，头部文字 `fontSizeLG` 16px `colorTextHeading` |
| small | 头部高度 `fontSize × lineHeight + paddingXS × 2` = 14×1.5714+16 ≈ 38px，头部与 body 内边距都固定 12px |
| actions | 操作区背景 `actionsBg` = `colorBgContainer`，每项外边距 `12px 0`（`paddingSM`） |

```css
.ant-card{ background:#ffffff; border-radius:8px; }   /* borderRadiusLG */
.ant-card-head{ min-height: 56px; }                   /* fontSizeLG*lineHeightLG + padding*2 = 24+32 */
.ant-card-head-title{ font-size:16px; }               /* headerFontSize = fontSizeLG */
.ant-card-body{ padding: 24px; }                      /* bodyPadding = paddingLG */
.ant-card-small .ant-card-body{ padding: 12px; }       /* bodyPaddingSM 固定 12 */
```

**HTML 结构：**

```html
<div class="ant-card ant-card-bordered">
  <div class="ant-card-head">
    <div class="ant-card-head-title">收货信息</div>
    <div class="ant-card-extra">
      <a class="ant-btn ant-btn-link" href="/address/edit">编辑</a>
    </div>
  </div>
  <div class="ant-card-body">
    <p class="ant-typography">收货人：张小明</p>
    <p class="ant-typography ant-typography-secondary">浙江省杭州市余杭区文一西路 969 号</p>
  </div>
  <ul class="ant-card-actions">
    <li><span>设为默认</span></li>
    <li><span>删除地址</span></li>
  </ul>
</div>
<div class="ant-card ant-card-small ant-card-bordered">
  <div class="ant-card-head">
    <div class="ant-card-head-title">物流轨迹</div>
  </div>
  <div class="ant-card-body">包裹已到达杭州转运中心</div>
</div>
```

- 头部高度公式：`fontSizeLG × lineHeightLG + padding × 2` = 16×1.5+32 = 56px。
- 小号头部高度：`fontSize × lineHeight + paddingXS × 2` = 14×1.5714+16 ≈ 38px。
- 头部与 body 内边距默认都取 `paddingLG` 24px，小号固定 12px。
- 头部 extra 文字颜色 `extraColor` = `colorText`。
- 圆角取 `borderRadiusLG` 8px。

### 模态框 Modal

圆角 `borderRadiusLG` 8px，标题用 `fontSizeHeading5` 16px，默认非线框模式下 header / body / footer 都不加内边距。

| 状态 | 表现 |
|---|---|
| default | 背景 `contentBg` = `colorBgElevated`（浅色 `#FFFFFF`、深色 `#1F1F1F`），标题 16px `colorTextHeading`，圆角 8px |
| wireframe: false（默认） | `contentPadding` = `20px 24px`（`paddingMD` + `paddingContentHorizontalLG`），`bodyPadding` = 0，`footerPadding` = 0 |
| wireframe: true | `contentPadding` = 0、`bodyPadding` = `paddingLG` 24px、`footerPadding` = `8px 16px` |
| footer | `footerBg` = `transparent` |
| mask | `colorBgMask` `rgba(0,0,0,0.45)` |

```css
.ant-modal-content{ background:#ffffff; border-radius:8px; }   /* colorBgElevated + borderRadiusLG */
.ant-modal-header{ padding: 20px 24px; }                      /* contentPadding */
.ant-modal-title{ font-size:16px; line-height:1.5; }         /* fontSizeHeading5 + lineHeightHeading5 */
.ant-modal-body{ padding: 0; }                                /* wireframe=false */
.ant-modal-footer{ background: transparent; padding: 0; }
```

**HTML 结构：**

```html
<div class="ant-modal-root">
  <div class="ant-modal-mask" aria-hidden="true"></div>
  <div class="ant-modal-wrap" role="dialog" aria-modal="true"
       aria-labelledby="ad-modal-title" aria-describedby="ad-modal-body">
    <div class="ant-modal" role="document">
      <div class="ant-modal-content">
        <button type="button" class="ant-modal-close" aria-label="关闭">
          <span class="ant-modal-close-x" aria-hidden="true"></span>
        </button>
        <div class="ant-modal-header">
          <div class="ant-modal-title" id="ad-modal-title">确认删除该收货地址？</div>
        </div>
        <div class="ant-modal-body" id="ad-modal-body">
          <p>删除后该地址将不再出现在结算页，此操作不可撤销。</p>
        </div>
        <div class="ant-modal-footer">
          <button type="button" class="ant-btn ant-btn-default"><span>取消</span></button>
          <button type="button" class="ant-btn ant-btn-primary"><span>确认删除</span></button>
        </div>
      </div>
    </div>
  </div>
</div>
```

**React（官方包）：**

```jsx
import { useState } from 'react';
import { Modal, Button, ConfigProvider, theme } from 'antd';

export default function DeleteConfirm() {
  const [open, setOpen] = useState(false);
  return (
    <ConfigProvider theme={{ token: { colorPrimary: '#1677FF' } }}>
      <Button type="primary" danger onClick={() => setOpen(true)}>删除地址</Button>
      <Modal
        open={open}
        title="确认删除该收货地址？"
        onOk={() => setOpen(false)}
        onCancel={() => setOpen(false)}
        okText="确认删除"
        cancelText="取消"
        maskClosable={false}
      >
        <p>删除后该地址将不再出现在结算页，此操作不可撤销。</p>
      </Modal>
    </ConfigProvider>
  );
}

// 深色用官方算法，不要手写深色 hex：
// <ConfigProvider theme={{ algorithm: theme.darkAlgorithm, token: { colorPrimary: '#1677FF' } }}>
// → colorPrimary #1668DC / colorBgContainer #141414 / colorBgElevated #1F1F1F
```

**Vue 3（官方包）：**

```vue
<script setup>
import { ref } from 'vue';
import { Modal, Button, ConfigProvider } from 'ant-design-vue';

const open = ref(false);
const themeConfig = { token: { colorPrimary: '#1677FF', borderRadiusLG: 8 } };

function onOk() { open.value = false; }
function onCancel() { open.value = false; }
</script>

<template>
  <ConfigProvider :theme="themeConfig">
    <Button type="primary" danger @click="open = true">删除地址</Button>
    <Modal
      v-model:open="open"
      title="确认删除该收货地址？"
      ok-text="确认删除"
      cancel-text="取消"
      :mask-closable="false"
      @ok="onOk"
      @cancel="onCancel"
    >
      <p>删除后该地址将不再出现在结算页，此操作不可撤销。</p>
    </Modal>
  </ConfigProvider>
</template>

<style>
/* 官方默认（非 wireframe）：header padding 20px 24px，body / footer padding 0 */
.ant-modal-content{ background: var(--ant-color-bg-elevated); border-radius: 8px; }
.ant-modal-header{ padding: 20px 24px; }
.ant-modal-body{ padding: 0; }
.ant-modal-footer{ background: transparent; padding: 0; }
</style>
```

- 标题字号 `titleFontSize` = `fontSizeHeading5` 16px，行高 `titleLineHeight` = `lineHeightHeading5` 1.5。
- 头部高度 `modalHeaderHeight` = 标题行高 + 上下 padding。
- 默认（非线框）模式下 body 与 footer 的 padding 都是 0，间距由业务内容自行控制。
- 背景用 `colorBgElevated` 而不是 `colorBgContainer`——深色主题下这两者不同（`#1F1F1F` vs `#141414`）。
- 线框模式（`wireframe: true`）会改回 V4 的带内边距样式。

### 菜单 Menu（侧边导航）

中后台导航主力。项高 `controlHeightLG` 40px，折叠宽度 80px，选中项背景取 `controlItemBgActive`。

| 状态 | 表现 |
|---|---|
| item default | 文字 `colorText` `rgba(0,0,0,0.88)`、背景 `colorBgContainer` `#FFFFFF`、内边距 `padding` 16px |
| item hover | 背景 `itemHoverBg` = `colorBgTextHover` `rgba(0,0,0,0.06)`，文字颜色不变 |
| item selected | 文字 `colorPrimary` `#1677FF`、背景 `itemSelectedBg` = `controlItemBgActive` `#E6F4FF` |
| dark theme | 背景 `darkItemBg` `#001529`、选中文字 `colorTextLightSolid` `#FFFFFF`、选中背景 `colorPrimary` `#1677FF`、hover 背景 `transparent` |
| collapsed | 宽度 `collapsedWidth` = `controlHeightLG × 2` = 80px，图标放大到 `fontSizeLG` 16px |

```css
.ant-menu-item{ height:40px; padding-inline:16px; border-radius:8px; }  /* controlHeightLG / padding / borderRadiusLG */
.ant-menu-item:hover{ background: rgba(0,0,0,.06); }                        /* colorBgTextHover */
.ant-menu-item-selected{ color:#1677ff; background:#e6f4ff; }            /* controlItemBgActive */
.ant-menu-dark .ant-menu-item{ background:#001529; color:rgba(255,255,255,.85); }
.ant-menu-dark .ant-menu-item-selected{ background:#1677ff; color:#fff; }
.ant-menu-inline-collapsed{ width:80px; }
```

**HTML 结构：**

```html
<nav class="ant-menu ant-menu-light ant-menu-inline" role="menu"
     aria-label="系统导航" style="width: 200px;">
  <div class="ant-menu-item ant-menu-item-selected" role="menuitem"
       aria-selected="true" tabindex="0">
    <span class="ant-menu-item-icon" aria-hidden="true"></span>
    <span class="ant-menu-title-content">订单管理</span>
  </div>
  <div class="ant-menu-item" role="menuitem" aria-selected="false" tabindex="-1">
    <span class="ant-menu-item-icon" aria-hidden="true"></span>
    <span class="ant-menu-title-content">商品管理</span>
  </div>
  <div class="ant-menu-submenu ant-menu-submenu-inline" role="none">
    <div class="ant-menu-submenu-title" role="menuitem" aria-expanded="true"
         aria-haspopup="true" tabindex="0">
      <span class="ant-menu-item-icon" aria-hidden="true"></span>
      <span class="ant-menu-title-content">数据报表</span>
      <i class="ant-menu-submenu-arrow" aria-hidden="true"></i>
    </div>
    <ul class="ant-menu-sub ant-menu-inline" role="menu">
      <li class="ant-menu-item" role="menuitem" aria-selected="false" tabindex="-1">
        <span class="ant-menu-title-content">销售日报</span>
      </li>
    </ul>
  </div>
</nav>
```

- 项高 `itemHeight` = `controlHeightLG` 40px。
- 折叠宽度 `collapsedWidth` = `controlHeightLG × 2` = 80px。
- 图标尺寸 `iconSize` = `fontSize` 14px，折叠时 `collapsedIconSize` = `fontSizeLG` 16px。
- 图标右间距 `iconMarginInlineEnd` = `controlHeightSM - fontSize` = 24 - 14 = 10px。
- 横向菜单行高 `controlHeightLG × 1.15` = 46px，选中时底部 2px（`lineWidthBold`）色条。
- 子菜单项圆角 `borderRadiusSM` 4px，菜单项圆角 `borderRadiusLG` 8px。

### 表格 Table

表头背景由 `colorFillAlter` 叠到 `colorBgContainer` 上算出，单元格内边距取 `padding` 16px。

| 状态 | 表现 |
|---|---|
| header | 背景 `#FAFAFA`（`onBackground(colorFillAlter, colorBgContainer)`）、文字 `colorTextHeading` `rgba(0,0,0,0.88)`、分隔线 `colorBorderSecondary` `#F0F0F0` |
| row default | 背景 `colorBgContainer` `#FFFFFF`，单元格 14px，padding 16px |
| row hover | 背景 `rowHoverBg` `#FAFAFA` |
| row selected | 背景 `controlItemBgActive` `#E6F4FF`，hover 时切到 `controlItemBgActiveHover` `#BAE0FF` |
| sort active | 表头背景 `colorFillSecondarySolid` `#F0F0F0` |
| middle size | 单元格 padding 降为 `paddingSM` 12px |

```css
.ant-table-thead > tr > th{ background:#fafafa; color:rgba(0,0,0,.88); padding:16px; }
.ant-table-tbody > tr > td{ padding:16px; font-size:14px; background:#ffffff; }
.ant-table-tbody > tr:hover > td{ background:#fafafa; }
.ant-table-tbody > tr.ant-table-row-selected > td{ background:#e6f4ff; }
.ant-table-wrapper{ border-radius: 8px; }   /* headerBorderRadius = borderRadiusLG */
```

**HTML 结构：**

```html
<div class="ant-table-wrapper">
  <table class="ant-table ant-table-bordered" role="table" aria-label="订单列表">
    <thead class="ant-table-thead">
      <tr>
        <th class="ant-table-cell ant-table-cell-ellipsis" scope="col"
            aria-sort="ascending">
          <span class="ant-table-column-title">订单号</span>
          <span class="ant-table-column-sorter" aria-hidden="true"></span>
        </th>
        <th class="ant-table-cell" scope="col">收货人</th>
        <th class="ant-table-cell" scope="col">金额</th>
      </tr>
    </thead>
    <tbody class="ant-table-tbody">
      <tr class="ant-table-row ant-table-row-selected" aria-selected="true">
        <td class="ant-table-cell">TB202611200001</td>
        <td class="ant-table-cell">张小明</td>
        <td class="ant-table-cell">¥ 299.00</td>
      </tr>
      <tr class="ant-table-row">
        <td class="ant-table-cell">TB202611200002</td>
        <td class="ant-table-cell">李小红</td>
        <td class="ant-table-cell">¥ 1,280.00</td>
      </tr>
    </tbody>
  </table>
</div>
```

**React（官方包）：**

```jsx
import { Table, Tag, ConfigProvider } from 'antd';

const columns = [
  { title: '订单号', dataIndex: 'orderNo', key: 'orderNo', sorter: (a, b) => a.orderNo.localeCompare(b.orderNo) },
  { title: '收货人', dataIndex: 'receiver', key: 'receiver' },
  { title: '金额', dataIndex: 'amount', key: 'amount', align: 'right' },
  {
    title: '状态',
    dataIndex: 'status',
    key: 'status',
    render: (s) => <Tag color={s === 'done' ? 'success' : 'warning'}>{s === 'done' ? '已完成' : '待付款'}</Tag>,
  },
];

const data = [
  { key: '1', orderNo: 'TB202611200001', receiver: '张小明', amount: '¥ 299.00', status: 'done' },
  { key: '2', orderNo: 'TB202611200002', receiver: '李小红', amount: '¥ 1,280.00', status: 'pending' },
];

export default function OrderTable() {
  return (
    <ConfigProvider theme={{ token: { colorPrimary: '#1677FF' } }}>
      <Table columns={columns} dataSource={data} rowSelection={{}} size="default" />
    </ConfigProvider>
  );
}
```

**Vue 3（官方包）：**

```vue
<script setup>
import { Table, Tag, ConfigProvider } from 'ant-design-vue';

const columns = [
  { title: '订单号', dataIndex: 'orderNo', key: 'orderNo', sorter: true },
  { title: '收货人', dataIndex: 'receiver', key: 'receiver' },
  { title: '金额', dataIndex: 'amount', key: 'amount', align: 'right' },
  { title: '状态', dataIndex: 'status', key: 'status' },
];
const data = [
  { key: '1', orderNo: 'TB202611200001', receiver: '张小明', amount: '¥ 299.00', status: 'done' },
  { key: '2', orderNo: 'TB202611200002', receiver: '李小红', amount: '¥ 1,280.00', status: 'pending' },
];
const themeConfig = { token: { colorPrimary: '#1677FF', borderRadiusLG: 8 } };
</script>

<template>
  <ConfigProvider :theme="themeConfig">
    <Table :columns="columns" :data-source="data" row-key="key">
      <template #bodyCell="{ column, record }">
        <template v-if="column.key === 'status'">
          <Tag :color="record.status === 'done' ? 'success' : 'warning'">
            {{ record.status === 'done' ? '已完成' : '待付款' }}
          </Tag>
        </template>
      </template>
    </Table>
  </ConfigProvider>
</template>

<style>
/* 表头与行 hover 共用 #FAFAFA（colorFillAlter 叠到 colorBgContainer） */
.ant-table-thead > tr > th{ background: #fafafa; padding: 16px; }
.ant-table-tbody > tr > td{ padding: 16px; }
</style>
```

- 表头圆角 `headerBorderRadius` = `borderRadiusLG` 8px。
- 单元格上下与左右内边距都取 `padding` 16px（middle 档取 `paddingSM` 12px）。
- 表头与行 hover 共用同一个 `#FAFAFA`（都来自 `colorFillAlter` 叠加）。
- 表头排序激活背景 `#F0F0F0` 来自 `colorFillSecondary` 叠加。
- 表格底部背景与表头相同（`footerBg`）。

### 布局 Layout 与标签 Tag

Layout 的 Header 高 = `controlHeight × 2` = 64px；Tag 的高度为 `auto`，靠内边距与 `lineHeightSM × fontSizeSM` 撑开。

| 状态 | 表现 |
|---|---|
| Layout Header | 高 64px、背景 `#001529`、内边距 `0 16px`、文字 `colorText` |
| Layout Footer | 背景 `colorBgLayout` `#F5F5F5`、内边距 `24px 16px`（`controlHeightSM` + `paddingInline`） |
| Sider trigger | 高 `controlHeightLG + marginXXS × 2` = 48px、背景 `#002140` |
| Tag default | 字号 `fontSizeSM` 12px、行高 `lineHeightSM × 12` = 20px、圆角 `borderRadiusSM` 4px、内边距 `tagPaddingHorizontal - lineWidth` |
| Tag icon | 图标尺寸 `fontSizeIcon` = `fontSizeSM` 12px，图标左间距 `paddingXXS - lineWidth` = 3px |

```css
.ant-layout-header{ height:64px; padding:0 16px; background:#001529; line-height:64px; }
.ant-layout-footer{ padding:24px 16px; background:#f5f5f5; }
.ant-layout-sider-trigger{ height:48px; background:#002140; }
.ant-tag{ height:auto; font-size:12px; line-height:20px; border-radius:4px; padding-inline:7px; }
```

**HTML 结构：**

```html
<div class="ant-layout" style="min-height: 100vh;">
  <header class="ant-layout-header" role="banner">
    <div class="ant-typography ant-typography-strong" style="color: #FFFFFF;">订单中心</div>
  </header>
  <div class="ant-layout">
    <aside class="ant-layout-sider ant-layout-sider-dark" style="width: 200px;"
           aria-label="侧边导航"></aside>
    <main class="ant-layout-content" role="main">
      <div class="ant-tag-group" role="group" aria-label="订单状态">
        <span class="ant-tag ant-tag-blue">进行中</span>
        <span class="ant-tag ant-tag-success">已完成</span>
        <span class="ant-tag ant-tag-warning">待付款</span>
        <span class="ant-tag ant-tag-error">已取消</span>
        <span class="ant-tag ant-tag-default">已归档</span>
      </div>
    </main>
  </div>
  <footer class="ant-layout-footer" role="contentinfo">
    © 2026 示例站点
  </footer>
</div>
```

- Header 高 = `controlHeight × 2` = 64px，且 `line-height` 同步设为 64px。
- Header 横向内边距 = `paddingInline`（= `padding` 16px）。
- Sider 折叠触发条高 48px，零宽触发高 `controlHeightLG` 40px。
- Tag 行高由 `lineHeightSM × fontSizeSM` 算出为 20px，不是固定值。
- Tag 圆角用 `borderRadiusSM` 4px，与按钮的 6px 区分。

### 宿主环境规范

Ant Design 桌面版的宿主环境就是浏览器 + React / Vue 运行时，**没有小程序宿主这一层**。它的「主题定制机制」不是覆盖 Less 变量，而是 `ConfigProvider` + `theme` 的三层 token 派生：设计师只写十几个 seed token（`colorPrimary` / `fontSize` / `borderRadius` / `controlHeight` / `sizeUnit` / `sizeStep` / `motionUnit` …），`genColorMapToken` / `genFontMapToken` / `genSizeMapToken` / `genControlHeight` / `genCommonMapToken` 五个生成器把它们展开成上千个 map token 与 alias token，最后由组件消费。

#### ConfigProvider + theme：Seed → Map → Alias 三层派生

以下机制与数值全部来自 `ant-design` 官方仓库（`components/theme/`），可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| 第 1 层 Seed | `colorPrimary / fontSize / borderRadius / controlHeight …` | `themes/seed.ts` 声明的十几个手写值：`colorPrimary: '#1677ff'`、`fontSize: 14`、`borderRadius: 6`、`controlHeight: 32`、`sizeUnit: 4`、`sizeStep: 4`、`motionUnit: 0.1` |
| 第 2 层 Map | `genColorMapToken / genFontMapToken / genSizeMapToken …` | 五个生成器把 seed 展开成 map token：`colorPrimaryBg / BgHover / Border / BorderHover / Hover / Active / TextHover / Text / TextActive`、`fontSizeSM/LG/XL`、`sizeXXS…sizeXXL` |
| 第 3 层 Alias | `components/theme/util/alias.ts` | 把 map token 复用为语义 alias：`paddingXXS…paddingXL`、`colorSplit`、`controlOutline`、`colorBgTextHover` 等 |
| 色阶生成算法 | `@ant-design/colors generate()` | HSV 空间派生 10 档：向上 5 个浅色（hueStep 2、saturationStep 0.16、brightnessStep 0.05），向下 4 个深色（saturationStep 0.05、brightnessStep 0.15） |
| 中性色派生 | `colorTextBase alpha + FastColor.darken()` | 文字四级 alpha 0.88 / 0.65 / 0.45 / 0.25；背景与边框用 `FastColor.darken()`：colorBgLayout = darken(4) = `#F5F5F5`、colorBorder = darken(15) = `#D9D9D9`、colorBorderSecondary = darken(6) = `#F0F0F0` |
| 深色切换 | `algorithm: theme.darkAlgorithm` | `themes/dark/` 独立实现：`presetDarkPalettes` 预置色板替代 `generate()`、档位映射反转、`getSolidColor` 从 `darken` 换成 `lighten` |
| 基准值 | `14px 正文 / 6px 圆角 / 32px 控件高 / 4px 尺寸单位` | `fontSize` 14 → 10 级字阶 `14 × e^(i/5)`；`borderRadius` 6 → XS 2 / SM 4 / LG 8；`controlHeight` 32 → SM 24 / XS 16 / LG 40；`sizeUnit` 4 × `sizeStep` 4 → 4/8/12/16/20/24/32/48 |

```css
/* 主题定制入口：ConfigProvider 的 theme，不是改源码 */
import { ConfigProvider, theme } from 'antd';

<ConfigProvider
  theme={{
    token: {                 // 第 1 层 seed
      colorPrimary: '#1677FF',
      fontSize: 14,
      borderRadius: 6,
      controlHeight: 32,
      sizeUnit: 4,
      sizeStep: 4,
      motionUnit: 0.1,
    },
    components: {            // 组件级 token 覆盖（可选）
      Button: { fontWeight: 400 },
      Modal: { borderRadiusLG: 8 },
    },
    algorithm: theme.defaultAlgorithm,   // 深色换成 theme.darkAlgorithm
  }}
>
  <App />
</ConfigProvider>
```

- 改主色只改 `colorPrimary` 一个 seed，`colorPrimaryHover` / `Active` / `Bg` / `Border` / `Text*` 共 10 档全部由 `generate()` 重算。
- 不要手写 10 档色阶：官方值 `#E6F4FF / #BAE0FF / #91CAFF / #69B1FF / #4096FF / #1677FF / #0958D9 / #003EB3 / #002C8C / #001D66` 是 `generate('#1677ff')` 的输出，换 seed 就会整体变化。
- 文字色不要写灰阶 hex：`colorText` / `Secondary` / `Tertiary` / `Quaternary` 是 `colorTextBase` 加 alpha 0.88 / 0.65 / 0.45 / 0.25 派生。
- 组件类名（`ant-btn` / `ant-input` / `ant-card` / `ant-modal`）与 DOM 层级由组件自身渲染，不要改；定制只走 `theme.token` / `theme.components`。

#### 官方 10 档色阶与语义映射（官方可核实）

`genColorMapToken` 把 10 档依次映射为 Bg / BgHover / Border / BorderHover / Hover / Base / Active / TextHover / Text / TextActive，其中第 8/9/10 档复用第 5/6/7 档（`8: colors[4]`、`9: colors[5]`、`10: colors[6]`）。

| 项 | 值 | 说明 |
|---|---|---|
| 第 1 档 → colorPrimaryBg | `#E6F4FF` | 主色浅底；`controlItemBgActive`、Menu 选中项背景、按钮 light 底 |
| 第 2 档 → colorPrimaryBgHover | `#BAE0FF` | 主色浅底 hover；`controlItemBgActiveHover` |
| 第 3 档 → colorPrimaryBorder | `#91CAFF` | 主色描边；按钮 light active 底 |
| 第 4 档 → colorPrimaryBorderHover | `#69B1FF` | 主色描边 hover |
| 第 5 档 → colorPrimaryHover | `#4096FF` | 主按钮 hover、default 按钮 hover 边框与文字 |
| 第 6 档 → colorPrimary | `#1677FF` | 品牌主色；主按钮底、链接、选中菜单项文字 |
| 第 7 档 → colorPrimaryActive | `#0958D9` | 主按钮 active、default 按钮 active 边框与文字 |
| 第 8/9/10 档 → TextHover / Text / TextActive | `#4096FF / #1677FF / #0958D9` | 复用第 5/6/7 档 |
| 中性文字 | `rgba(0,0,0,0.88) / 0.65 / 0.45 / 0.25` | colorText / Secondary / Tertiary / Quaternary |
| 中性背景与边框 | `#F5F5F5 / #FFFFFF / #D9D9D9 / #F0F0F0` | colorBgLayout / colorBgContainer / colorBorder / colorBorderSecondary |

```css
/* 深浅两套都由算法派生，业务侧只声明 seed */
:root{
  /* 浅色（defaultAlgorithm） */
  --ant-color-primary: #1677FF;
  --ant-color-primary-hover: #4096FF;
  --ant-color-primary-active: #0958D9;
  --ant-color-primary-bg: #E6F4FF;
  --ant-color-primary-border: #91CAFF;
  --ant-color-text: rgba(0,0,0,0.88);
  --ant-color-text-secondary: rgba(0,0,0,0.65);
  --ant-color-text-tertiary: rgba(0,0,0,0.45);
  --ant-color-text-quaternary: rgba(0,0,0,0.25);
  --ant-color-bg-layout: #F5F5F5;
  --ant-color-bg-container: #FFFFFF;
  --ant-color-border: #D9D9D9;
  --ant-color-border-secondary: #F0F0F0;
  --ant-color-split: rgba(5,5,5,0.06);
  --ant-control-outline: rgba(5,145,255,0.1);
}
```

- 这些 hex 是 `generate('#1677ff')` 在当前算法参数下的输出，不是可以随手改的常量；换 seed 后必须重新用 `getDesignToken()` 读取。
- `colorSplit` `rgba(5,5,5,0.06)` 与 `controlOutline` `rgba(5,145,255,0.1)` 是 alias 层用 `getAlphaColor()` 叠出来的，同样不要手写。
- 深色下 `controlOutline` 变成 `rgba(23,117,249,0.31)`、`colorErrorOutline` 变成 `rgba(238,38,56,0.11)`，是算法派生而不是反相。

## 5. Layout Principles

桌面端的布局单位是 4：`sizeUnit` 4 × `sizeStep` 4 由 `genSizeMapToken` 派生出 `sizeXXS` 4 / `sizeXS` 8 / `sizeSM` 12 / `size` 16 / `sizeMD` 20 / `sizeLG` 24 / `sizeXL` 32 / `sizeXXL` 48。这 8 档同时被 `alias.ts` 复用为 `paddingXXS`…`paddingXL` 与 `marginXXS`…`marginXXL`，所以「间距」和「尺寸」在 Ant Design 里是同一套刻度。另有 4 档内容内边距：`paddingContentHorizontalLG` 24 / `paddingContentVerticalLG` 16 / `paddingContentHorizontal` 16 / `paddingContentVertical` 12 / `paddingContentHorizontalSM` 16 / `paddingContentVerticalSM` 8。

响应式断点是硬编码的 7 档（`alias.ts` 第 35–41 行）：`screenXS` 480、`screenSM` 576、`screenMD` 768、`screenLG` 992、`screenXL` 1200、`screenXXL` 1600、`screenXXXL` 1920，并配套 `Min` / `Max` 边界值。布局骨架是 Layout 三段式：Header 64px + Sider（可折叠到 80px）+ Content，Content 内用 Row/Col 24 列栅格。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| sizeXXS / paddingXXS | `4px` | 最小间距、输入框前后缀内边距、Tag 图标左间距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts) |
| sizeXS / paddingXS / marginXS | `8px` | 小间距、按钮图标与文字间距（`iconGap`）、小号卡片头部内边距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts) |
| sizeSM / paddingSM / marginSM | `12px` | 中小的间距、输入框横向内边距基数、表格 middle 档单元格内边距、卡片操作项外边距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts) |
| size / padding / margin | `16px` | 默认间距、菜单项内边距、Layout Header 横向内边距、表格单元格内边距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts) |
| sizeMD / paddingMD / marginMD | `20px` | Modal 头部上内边距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts) |
| sizeLG / paddingLG / marginLG | `24px` | 卡片 body 与头部内边距、Modal 头部横向内边距、Layout Footer 纵向内边距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts) |
| sizeXL / paddingXL / marginXL | `32px` | 大区块间距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts) |
| sizeXXL / marginXXL | `48px` | 页面级最大间距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts) |
| paddingContentHorizontal | `16px` | 内容区横向内边距（`sizeMS`）；按钮横向内边距 = 它减 `lineWidth` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| paddingContentHorizontalLG | `24px` | 大号内容区横向内边距（`sizeLG`）；Modal 头部横向内边距 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| paddingContentVertical | `12px` | 内容区纵向内边距（`sizeSM`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| controlPaddingHorizontal | `12px` | 控件横向内边距基数；大号输入框用它减 `lineWidth` | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |

### 栅格与容器

- Row/Col 24 列栅格；断点 7 档：480 / 576 / 768 / 992 / 1200 / 1600 / 1920。
- Layout 三段式：Header 高 64px（`controlHeight × 2`），Sider 默认 200px 宽可折叠到 80px（`controlHeightLG × 2`），Content 铺满。
- Header 横向内边距 16px、Footer 内边距 `24px 16px`。
- 卡片 body 内边距 24px，小号卡片固定 12px。
- 表格单元格内边距 16px（middle 档 12px），表头圆角 8px。
- Modal 内容区横向内边距 24px、纵向 20px（默认非线框模式）。
- 菜单项高 40px、内边距 16px；折叠态宽 80px、图标 16px。

### 留白哲学

- 表单行间距取 `margin` 16px，行内控件间距取 `marginXS` 8px。
- 卡片内部留白 24px，是内容与容器边界的默认呼吸距离。
- 区块之间用 `marginLG` 24px 或 `marginXL` 32px 分隔，页面级用 `marginXXL` 48px。
- 表格靠 16px 单元格内边距制造密度，而不是靠缩小字号。
- 不留装饰性空白——中后台界面的空白全部用于分组与对齐。

## 6. Depth & Elevation

Ant Design 桌面版有完整的四档投影，全部由 `colorShadow`（默认 `#000`）乘以不同 alpha 生成（`alias.ts` 的 `getShadowColor`）。`boxShadowTertiary` 是最轻的一档，用于按钮与输入框；`boxShadowCard` 用于卡片；`boxShadow` / `boxShadowSecondary` 用于浮层（下拉、Tooltip、Modal）；另有 4 个方向的 `boxShadowDrawer*` 与 4 个方向的 `boxShadowTabsOverflow*` 内阴影。

深色主题下 `colorShadow` 变成 `rgba(255, 255, 255, 0.2)`，投影 alpha 再乘 0.2，于是深色模式的阴影几乎不可见（`boxShadow` 的三层 alpha 只有 0.016 / 0.024 / 0.01）。这是官方设计意图：深色下靠色阶差而不是阴影分层。此外按钮自带一层「底部 2px 阴影」作为立体感（`defaultShadow` / `primaryShadow` / `dangerShadow`），宽度取 `controlOutlineWidth`。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat（0） | `none` | 表格行、菜单项、Tag、Layout 骨架默认无阴影 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/table/style/index.ts) |
| Border（1px） | `1px solid colorBorder #D9D9D9` | 按钮、输入框、卡片、表格边框（`lineWidth` 1） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts) |
| Fill（背景色阶） | `#F5F5F5 页面 → #FFFFFF 容器 → #FAFAFA 表头/hover → #F0F0F0 排序激活` | 页面 / 容器 / 表头 的层级分离 | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts) |
| Tertiary | `0 1px 2px 0 rgba(0,0,0,0.05), 0 1px 6px -1px rgba(0,0,0,0.03), 0 2px 4px 0 rgba(0,0,0,0.03)` | 最轻浮起（`boxShadowTertiary`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| Card | `0 1px 2px -2px rgba(0,0,0,0.16), 0 3px 6px 0 rgba(0,0,0,0.12), 0 5px 12px 4px rgba(0,0,0,0.09)` | 卡片浮起（`boxShadowCard`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| Popup | `0 6px 16px 0 rgba(0,0,0,0.08), 0 3px 6px -4px rgba(0,0,0,0.12), 0 9px 28px 8px rgba(0,0,0,0.05)` | 下拉、Tooltip、Modal 等浮层（`boxShadow` / `boxShadowSecondary`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts) |
| Button Press | `0 2px 0 rgba(5,145,255,0.1)（primary）/ 0 2px 0 rgba(0,0,0,0.02)（default）/ 0 2px 0 rgba(255,38,5,0.06)（danger）` | 按钮底部的 2px 立体阴影（宽度 = `controlOutlineWidth`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/button/style/token.ts) |
| Focus Outline | `0 0 0 2px rgba(5,145,255,0.1)` | 输入框聚焦外环（`activeShadow`，宽度 `controlOutlineWidth` 2px） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/input/style/token.ts) |
| Scrim（蒙层） | `rgba(0,0,0,0.45)` | Modal / Drawer 蒙层（`colorBgMask`） | [来源](https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts) |

### 深色模式实现

Ant Design 桌面版的深色是**算法派生**而不是反色：`themes/dark/colors.ts` 用 `presetDarkPalettes` 预置色板替代 `generate()`，`generateColorPalettes` 的档位映射被反转（`5: colors[6]`、`6: colors[5]`、`7: colors[4]`），`colorBgBase` 默认 `#000`、`colorTextBase` 默认 `#fff`，`getSolidColor` 从 `darken` 换成 `lighten`。结果是深色下 `colorPrimary` 从 `#1677FF` **压暗**到 `#1668DC`、`colorBgContainer` `#141414`、`colorBgElevated` `#1F1F1F`、`colorBgLayout` `#000000` —— 主色压暗而不是提亮，与 `ant-design-mobile` 把主色提亮到 `#3086FF` 的方向相反。正确做法是给 `ConfigProvider` 传 `algorithm: theme.darkAlgorithm`，不要手写深色 hex。

**切换策略：** ConfigProvider `algorithm: theme.darkAlgorithm`（官方算法派生）+ `prefers-color-scheme` / `[data-theme]` 手动覆盖 CSS 变量（仅用于脱离 antd 运行时的静态页面）

```css
/* 1. 官方推荐：交给算法派生（React 运行时），不要手写深色 hex
   import { ConfigProvider, theme } from 'antd';
   <ConfigProvider theme={{ algorithm: theme.darkAlgorithm, token: { colorPrimary: '#1677FF' } }}>
     <App />
   </ConfigProvider>                                   */

/* 2. 浅色默认（defaultAlgorithm 派生值） */
:root{
  --ant-color-primary: #1677FF;        --ant-color-primary-hover: #4096FF;
  --ant-color-primary-active: #0958D9; --ant-color-primary-bg: #E6F4FF;
  --ant-color-primary-border: #91CAFF; --ant-control-outline: rgba(5,145,255,0.1);
  --ant-color-text: rgba(0,0,0,0.88);          --ant-color-text-secondary: rgba(0,0,0,0.65);
  --ant-color-text-tertiary: rgba(0,0,0,0.45); --ant-color-text-quaternary: rgba(0,0,0,0.25);
  --ant-color-bg-layout: #F5F5F5;   --ant-color-bg-container: #FFFFFF;
  --ant-color-bg-elevated: #FFFFFF; --ant-color-border: #D9D9D9;
  --ant-color-border-secondary: #F0F0F0;
}

/* 3. 跟随系统深色（darkAlgorithm 派生值，主色压暗而非提亮） */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --ant-color-primary: #1668DC;        --ant-color-primary-hover: #3C89E8;
    --ant-color-primary-active: #1554AD; --ant-color-primary-bg: #15325B;
    --ant-color-primary-border: #15325B; --ant-control-outline: rgba(23,117,249,0.31);
    --ant-color-text: rgba(255,255,255,0.85);          --ant-color-text-secondary: rgba(255,255,255,0.65);
    --ant-color-text-tertiary: rgba(255,255,255,0.45); --ant-color-text-quaternary: rgba(255,255,255,0.25);
    --ant-color-bg-layout: #000000;   --ant-color-bg-container: #141414;
    --ant-color-bg-elevated: #1F1F1F; --ant-color-border: #424242;
    --ant-color-border-secondary: #303030;
  }
}

/* 4. 手动覆盖（优先级高于系统） */
:root[data-theme='dark']{
  --ant-color-primary: #1668DC;        --ant-color-primary-hover: #3C89E8;
  --ant-color-primary-active: #1554AD; --ant-color-primary-bg: #15325B;
  --ant-color-primary-border: #15325B; --ant-control-outline: rgba(23,117,249,0.31);
  --ant-color-text: rgba(255,255,255,0.85);          --ant-color-text-secondary: rgba(255,255,255,0.65);
  --ant-color-text-tertiary: rgba(255,255,255,0.45); --ant-color-text-quaternary: rgba(255,255,255,0.25);
  --ant-color-bg-layout: #000000;   --ant-color-bg-container: #141414;
  --ant-color-bg-elevated: #1F1F1F; --ant-color-border: #424242;
  --ant-color-border-secondary: #303030;
}
:root[data-theme='light']{ color-scheme: light; }

/* 5. 组件只引用变量 */
body{ background: var(--ant-color-bg-layout); color: var(--ant-color-text); }
.ant-card{ background: var(--ant-color-bg-container); }
.ant-modal-content{ background: var(--ant-color-bg-elevated); }
.ant-btn-primary{ background: var(--ant-color-primary); color: var(--ant-color-text-light-solid); }
```

- **必须用算法派生**：深色下所有值由 `themes/dark/` 重新计算，手写 hex 会在换 seed 时整体失配。
- 主色方向是**压暗**：`#1677FF` → `#1668DC`、hover `#3C89E8`、active `#1554AD`；`ant-design-mobile` 的 `#3086FF` 是提亮，两者方向相反，不要互相照搬。
- 背景靠色阶分层不靠阴影：`colorBgLayout` `#000000` / `colorBgContainer` `#141414` / `colorBgElevated` `#1F1F1F` / `colorBorder` `#424242`；深色 `colorShadow` 是 `rgba(255,255,255,0.2)`，阴影 alpha 被压到 0.01–0.024 几乎不可见。
- 文字 alpha 从黑墨换白墨并微调：0.88/0.65/0.45/0.25 → 0.85/0.65/0.45/0.25；填充 `rgba(0,0,0,0.15|0.06|0.04|0.02)` → `rgba(255,255,255,0.18|0.12|0.08|0.04)`。
- 功能色同步换档：成功 `#52C41A` → `#49AA19`、警告 `#FAAD14` → `#D89614`、错误 `#FF4D4F` → `#DC4446`。
- 聚焦外环 `controlOutline` 从 `rgba(5,145,255,0.1)` 变成 `rgba(23,117,249,0.31)`；`colorBgMask` 保持 `rgba(0,0,0,0.45)`。
- 结构、尺寸（14px / 6px / 32px / 4px 单位）与浅色完全一致；深色只改色值。

## 7. Do's and Don'ts

### Do

- ✅ 改主色只改 `colorPrimary` seed 一个值，其余 10 档色阶与 hover / active / border / bg / text 语义全部由算法重算。
- ✅ 主色用 `#1677FF`，hover `#4096FF`、active `#0958D9`、浅底 `#E6F4FF`、描边 `#91CAFF`。
- ✅ 文字用 alpha：主要 `rgba(0,0,0,0.88)`、次要 `0.65`、三级 `0.45`、四级/占位/禁用 `0.25`。
- ✅ 背景三级：页面 `#F5F5F5`、容器 `#FFFFFF`、表头/行 hover `#FAFAFA`。
- ✅ 边框两级：`#D9D9D9` 常规、`#F0F0F0` 次级；分割线用 `rgba(5,5,5,0.06)`。
- ✅ 圆角四档：XS 2 / SM 4 / 基础 6 / LG 8（卡片与 Modal 用 8）。
- ✅ 控件高度四档：XS 16 / SM 24 / 默认 32 / LG 40。
- ✅ 间距走 4 的倍数：4 / 8 / 12 / 16 / 20 / 24 / 32 / 48px。
- ✅ 字号用算法产出的 12 / 14 / 16 / 20 / 24 / 30 / 38，行高用 `(fontSize + 8) / fontSize`。
- ✅ 输入框聚焦用 2px 外环 `0 0 0 2px rgba(5,145,255,0.1)`，不要改成改边框色。
- ✅ 深色模式用 `#000000` 页面 / `#141414` 容器 / `#1F1F1F` 浮层 / `#424242` 边框，主色 `#1668DC`。
- ✅ 响应式断点用官方 7 档：480 / 576 / 768 / 992 / 1200 / 1600 / 1920。

### Don't

- ❌ 不要手写主色的 10 档色阶——必须用 `generate()` 算法或直接引用 `colorPrimaryBg` / `colorPrimaryHover` 等语义 token。
- ❌ 不要写死灰阶 hex 做文字色，必须用 `colorText` / `colorTextSecondary` / `colorTextTertiary` / `colorTextQuaternary` 的 alpha 值。
- ❌ 不要把 `ant-design-mobile` 的静态 Less 变量（`#333333` / `#666666` / `#999999`）搬过来——桌面版没有这三档灰阶。
- ❌ 不要给深色模式写「主色提亮」的逻辑：官方深色算法把 `colorPrimary` 压暗到 `#1668DC`，方向与移动版相反。
- ❌ 不要用 500 或 700 字重——只有 400 与 `fontWeightStrong` 600。
- ❌ 不要在 font-family 首位插入 PingFang SC：官方 `fontFamily` seed 没有中文字体声明。
- ❌ 不要把卡片圆角写成 6px——卡片与 Modal 用 `borderRadiusLG` 8px，6px 是按钮与输入框的 `borderRadius`。
- ❌ 不要把控件高度写成 28 / 36 / 44px：官方四档是 16 / 24 / 32 / 40。
- ❌ 不要给按钮加 3px 以上的圆角或做成胶囊形——桌面版按钮固定 `borderRadius` 6px。
- ❌ 不要在深色模式依赖阴影分层：官方深色 `colorShadow` 是 `rgba(255,255,255,0.2)`，阴影 alpha 被压到 0.01–0.024，几乎不可见。
- ❌ 不要给 Modal 加 body / footer 内边距：默认非线框模式下 `bodyPadding` 与 `footerPadding` 都是 0。
- ❌ 不要忽略 `wireframe` 开关：开启后 Modal 与卡片的内边距会整体改回 V4 风格。

### 正反例对比

下面 4 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### 主题定制走 ConfigProvider，不改源码也不硬编码色阶

Ant Design 的主题入口是 `theme.token`，10 档色阶由 `generate()` 派生。

**✅ 正确：**

```css
<ConfigProvider theme={{ token: { colorPrimary: '#1677FF' } }}>
  <App />
</ConfigProvider>

/* 组件只读语义 token */
.ant-btn-primary{ background: var(--ant-color-primary); }
.ant-btn-primary:hover{ background: var(--ant-color-primary-hover); }
```

**❌ 错误：**

```css
/* 手写 10 档 + 覆盖组件样式 */
.ant-btn-primary{ background: #1677FF !important; }
.ant-btn-primary:hover{ background: #4096FF !important; }
.ant-btn-primary:active{ background: #0958D9 !important; }
.my-brand .ant-btn{ border-radius: 6px; }
```

**为什么：** 手写色阶会在换 seed 时与算法脱节：`colorPrimaryHover` 是 `generate()` 的第 5 档，换主色后必须重算。`!important` 还会盖掉组件自身由 alias token 派生的阴影（`primaryShadow` 0 2px 0 rgba(5,145,255,0.1)）与聚焦外环。

#### 类名与 DOM 层级照官方，不自造包裹层

`ant-btn` / `ant-input-affix-wrapper` / `ant-card-head` / `ant-modal-content` 是官方结构。

**✅ 正确：**

```css
<button type="button" class="ant-btn ant-btn-primary ant-btn-lg ant-btn-block">
  <span>确认收货</span>
</button>
```

**❌ 错误：**

```css
<div class="my-btn-wrap">
  <button class="ant-btn primary large">
    确认收货
  </button>
</div>
```

**为什么：** `ant-btn-lg` / `ant-btn-block` 是官方 size 修饰类，内边距与高度由 `controlHeight` 与 `paddingContentHorizontal - lineWidth` 反推（默认 15px）。自造包裹层会打断 `iconGap`（`marginXS` 8px）与 loading 图标的居中计算，也让 `ConfigProvider` 注入的 CSS 变量继承链失效。

#### 深色用 `theme.darkAlgorithm`，不手写深色 hex、不用反相

官方深色是独立算法：`presetDarkPalettes` + 档位映射反转 + `lighten` 替代 `darken`。

**✅ 正确：**

```css
import { ConfigProvider, theme } from 'antd';

<ConfigProvider theme={{
  algorithm: theme.darkAlgorithm,
  token: { colorPrimary: '#1677FF' },
}}>
  <App />
</ConfigProvider>
/* → colorPrimary #1668DC / colorBgContainer #141414 / colorBgElevated #1F1F1F */
```

**❌ 错误：**

```css
[data-theme='dark']{ filter: invert(1) hue-rotate(180deg); }
[data-theme='dark'] .ant-btn-primary{ background: #3086FF; }
[data-theme='dark'] .ant-card{ background: #1a1a1a; }
```

**为什么：** 反相会把品牌色变成橙褐色并打乱 alpha 文字层级。官方深色算法把主色**压暗**到 `#1668DC`（`#1677FF` → `#1668DC`），与 `ant-design-mobile` 把主色**提亮**到 `#3086FF` 的方向相反；背景走 `colorBgBase` `#000` + `lighten`：`#141414` 容器 / `#1F1F1F` 浮层 / `#424242` 边框。手写 `#3086FF` 是把移动版做法搬到桌面版。

#### 不要把组件库 token 与 App 品牌 token 混为一谈

`--ant-*` 是 antd 注入的 alias token；App 自己的品牌色应另起变量名。

**✅ 正确：**

```css
/* antd 侧：只改 seed */
<ConfigProvider theme={{ token: { colorPrimary: '#1677FF' } }}>
  <App />
</ConfigProvider>

/* App 侧：独立的品牌变量 */
:root{
  --app-brand: #1677FF;
  --app-brand-pressed: #0958D9;
}
.app-hero{ background: var(--app-brand); }
```

**❌ 错误：**

```css
/* 直接改 antd 的 alias 变量 */
:root{
  --ant-color-primary: #FF6A00;
  --ant-color-primary-hover: #FF8A3D;
  --ant-color-bg-container: #FFF7F0;
}
.ant-layout-header{ background: var(--ant-color-primary); }
```

**为什么：** `--ant-*` 由 `ConfigProvider` 按当前 algorithm 运行时注入，手工改写会在下次渲染或切到 `darkAlgorithm` 时被覆盖，而且 hover / active / bg / border 不会跟着重算。App 品牌色应走自己的变量，或通过 `theme.token.colorPrimary` 交给算法统一派生。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| screenXS | 480px（Min 480 / Max 575） | 手机竖屏：单列，控件可降为 SM 档 | `alias.ts` 硬编码值 |
| screenSM | 576px（Min 576 / Max 767） | 大屏手机 / 小平板：两列栅格 | `alias.ts` 硬编码值 |
| screenMD | 768px（Min 768 / Max 991） | 平板：Sider 折叠为 80px，内容区两到三列 | `alias.ts` 硬编码值 |
| screenLG | 992px（Min 992 / Max 1199） | 笔记本：Sider 展开 200px，内容区三到四列 | `alias.ts` 硬编码值 |
| screenXL | 1200px（Min 1200 / Max 1599） | 桌面：完整中后台布局 | `alias.ts` 硬编码值 |
| screenXXL | 1600px（Min 1600 / Max 1919） | 大屏：内容区放宽，卡片网格加列 | `alias.ts` 硬编码值 |
| screenXXXL | 1920px（Min 1920） | 超大屏 | `alias.ts` 硬编码值，无 Max |

### 触控目标

- 桌面端控件默认高 32px，触控场景应切到 `controlHeightLG` 40px。
- 按钮 SM 24px 档仅用于密集工具条，不建议作为触屏主操作。
- 菜单项高 40px，天然满足触屏下限。
- 输入框聚焦外环 2px（`controlOutlineWidth`），在触屏上可作为视觉反馈。
- 表格单元格内边距 16px，中等档 12px——触屏表格建议用默认档。

### 折叠策略

- Sider 在窄屏下折叠到 `collapsedWidth` 80px，图标从 14px 放大到 16px。
- Sider 折叠触发条高 48px（`controlHeightLG + marginXXS × 2`），零宽触发高 40px。
- Row/Col 栅格按 7 档断点逐级减少列数，从 24 列栅格里取更少的 span。
- Tabs 溢出时用四向内阴影 `boxShadowTabsOverflow*` 提示可滚动，不做折叠。

### 移动端字号

字号不随断点缩放：`fontSize` seed 14px 在所有断点保持不变。若窄屏需要更大字号，应通过 `ConfigProvider theme.token.fontSize` 全局改 seed（会连带重算 10 级字阶与全部行高），而不是写媒体查询。

## 9. Agent Prompt Guide

### 速查色值表

```css
--ant-color-primary: #1677FF;   /* 主色（colorPrimary seed） */
--ant-color-primary-hover: #4096FF;   /* 主色 hover（第 5 档） */
--ant-color-primary-active: #0958D9;   /* 主色 active（第 7 档） */
--ant-color-primary-bg: #E6F4FF;   /* 主色浅底（第 1 档） */
--ant-color-primary-border: #91CAFF;   /* 主色描边（第 3 档） */
--ant-color-success: #52C41A;   /* 成功 */
--ant-color-warning: #FAAD14;   /* 警告 */
--ant-color-error: #FF4D4F;   /* 错误 */
--ant-color-text: rgba(0,0,0,0.88);   /* 主要文字 */
--ant-color-text-secondary: rgba(0,0,0,0.65);   /* 次要文字 */
--ant-color-text-tertiary: rgba(0,0,0,0.45);   /* 三级文字 / 图标 */
--ant-color-text-quaternary: rgba(0,0,0,0.25);   /* 占位符 / 禁用 */
--ant-color-bg-layout: #F5F5F5;   /* 页面底色 */
--ant-color-bg-container: #FFFFFF;   /* 容器 / 卡片 / 表格 */
--ant-color-border: #D9D9D9;   /* 组件描边 */
--ant-color-border-secondary: #F0F0F0;   /* 次级描边 */
--ant-color-bg-mask: rgba(0,0,0,0.45);   /* Modal 蒙层 */
--ant-control-outline: rgba(5,145,255,0.1);   /* 输入框聚焦外环 / 主按钮阴影 */
```

### 速查字阶

- 字体：`-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans', sans-serif`（无中文字体声明）
- 小号文字 / Tag：12px / 400 / 1.6667（`fontSizeSM`）
- 全局正文 / 按钮 / 输入框 / 表格：14px / 400 / 1.5714（`fontSize`，`fontHeight` 22）
- 大号正文 / 卡片头部 / Modal 标题：16px / 400·600 / 1.5（`fontSizeLG` / `fontSizeHeading5`）
- 四级标题：20px / 600 / 1.4（`fontSizeHeading4`）
- 三级标题：24px / 600 / 1.3333（`fontSizeHeading3`）
- 二级标题：30px / 600 / 1.2667（`fontSizeHeading2`）
- 一级标题：38px / 600 / 1.2105（`fontSizeHeading1`）
- 字重只有 400 与 600（`fontWeightStrong`）

### 组件一行式

```css
/* 主按钮 */
height:32px; padding:0 15px; font-size:14px; font-weight:400; line-height:1.5714; border-radius:6px; border:1px solid #1677ff; background:#1677ff; color:#fff; box-shadow:0 2px 0 rgba(5,145,255,.1);
/* 主按钮 hover */
background:#4096ff; border-color:#4096ff;
/* 主按钮 active */
background:#0958d9; border-color:#0958d9;
/* 次按钮 */
height:32px; padding:0 15px; font-size:14px; border-radius:6px; border:1px solid #d9d9d9; background:#fff; color:rgba(0,0,0,.88); box-shadow:0 2px 0 rgba(0,0,0,.02);
/* 次按钮 hover */
color:#4096ff; border-color:#4096ff;
/* 禁用按钮 */
background:rgba(0,0,0,.04); border-color:#d9d9d9; color:rgba(0,0,0,.25); cursor:not-allowed;
/* 输入框 */
height:32px; padding:4px 11px; font-size:14px; line-height:1.5714; border:1px solid #d9d9d9; border-radius:6px; background:#fff; color:rgba(0,0,0,.88);
/* 输入框聚焦 */
border-color:#1677ff; box-shadow:0 0 0 2px rgba(5,145,255,.1); outline:0;
/* 卡片 */
background:#fff; border-radius:8px; box-shadow:0 1px 2px -2px rgba(0,0,0,.16), 0 3px 6px 0 rgba(0,0,0,.12), 0 5px 12px 4px rgba(0,0,0,.09);
/* 菜单项 */
height:40px; padding:0 16px; border-radius:8px; color:rgba(0,0,0,.88);
/* 菜单项选中 */
color:#1677ff; background:#e6f4ff;
/* 表格表头 */
background:#fafafa; color:rgba(0,0,0,.88); padding:16px; font-size:14px;
```

### 可直接复制的 Prompt

1. 做一个 Ant Design 桌面版风格的中后台列表页：页面底色 `#F5F5F5`，顶部 Layout Header 高 64px、背景 `#001529`、文字 `rgba(0,0,0,0.88)` 反白、内边距 `0 16px`；左侧 Sider 宽 200px、背景 `#001529`、菜单项高 40px 内边距 16px 圆角 8px、选中项文字 `#1677FF` 背景 `#E6F4FF`、hover 背景 `rgba(0,0,0,0.06)`；内容区卡片背景 `#FFFFFF` 圆角 8px 内边距 24px、投影 `0 1px 2px -2px rgba(0,0,0,0.16), 0 3px 6px 0 rgba(0,0,0,0.12), 0 5px 12px 4px rgba(0,0,0,0.09)`；右上角主按钮高 32px 圆角 6px 背景 `#1677FF` 白字 14px。
2. 做一个 Ant Design 风格的查询表单：卡片内边距 24px；每行标签 14px `rgba(0,0,0,0.88)`、控件高 32px 圆角 6px 边框 1px `#D9D9D9`、横向内边距 11px、占位符 `rgba(0,0,0,0.25)`；hover 边框变 `#4096FF`，聚焦边框变 `#1677FF` 并加外环 `0 0 0 2px rgba(5,145,255,0.1)`；行间距 16px、控件间距 8px；底部两个按钮：主按钮 `#1677FF`、次按钮白底 `#D9D9D9` 边框，hover 时边框与文字都变 `#4096FF`。
3. 做一个 Ant Design 风格的数据表格：表头背景 `#FAFAFA`、文字 `rgba(0,0,0,0.88)`、内边距 16px、分隔线 `#F0F0F0`；数据行背景 `#FFFFFF`、hover 变 `#FAFAFA`、选中行背景 `#E6F4FF`；单元格 14px 内边距 16px；表格圆角 8px；分页器放在右下角，按钮高 32px 圆角 6px、当前页背景 `#1677FF` 白字、其余页白底 `#D9D9D9` 边框。
4. 做一个 Ant Design 风格的确认 Modal：蒙层 `rgba(0,0,0,0.45)`；内容区背景 `#FFFFFF` 圆角 8px、投影 `0 6px 16px 0 rgba(0,0,0,0.08), 0 3px 6px -4px rgba(0,0,0,0.12), 0 9px 28px 8px rgba(0,0,0,0.05)`；头部内边距 `20px 24px`、标题 16px/600 `rgba(0,0,0,0.88)`；body 内边距 0（由业务内容自行控制）；底部按钮区背景透明、内边距 0，按钮高 32px 圆角 6px，「取消」白底 `#D9D9D9` 边框、「确定」`#1677FF` 白字。
5. 把上面的任何页面切到 Ant Design 暗色算法：页面底色 `#000000`、容器 `#141414`、浮层 `#1F1F1F`、聚光背景 `#424242`、边框 `#424242`、次级边框 `#303030`；文字换成 `rgba(255,255,255,0.85)` / `0.65` / `0.45` / `0.25`；填充换成 `rgba(255,255,255,0.18)` / `0.12` / `0.08` / `0.04`；主色从 `#1677FF` 换成 `#1668DC`、hover `#3C89E8`、active `#1554AD`、浅底 `#15325B`、描边 `#15325B`；成功 `#49AA19`、警告 `#D89614`、错误 `#DC4446`；聚焦外环换成 `rgba(23,117,249,0.31)`；阴影几乎不可见（alpha 0.01–0.024），靠色阶分层。

### 需人工复核项

- 全部 map / alias token 为**官方算法派生值**：本次未使用 ant-design 运行时，而是把 `@ant-design/colors@8.0.1`（`es/generate.js`、`es/presets.js`）、`@ant-design/fast-color@3.0.1`（`es/FastColor.js`）、`components/theme/themes/default/colors.ts`、`themes/dark/colors.ts`、`themes/shared/genColorMapToken.ts`、`components/theme/util/alias.ts`、`util/getAlphaColor.ts` 逐文件抓取（均 HTTP 200）后逐行移植为 Python 执行。已用官方测试 `components/theme/__tests__/token.test.tsx` 的两条断言交叉验证：`colorPrimary '#ff0000'` → `colorPrimaryHover '#ff3029'`（一致）、`orange '#ff8800'` → `orange9 '#8c3d00'`（一致）。仍建议用真实 ant-design 运行时跑一次 `getDesignToken()` 复核。
- `colorError` 的 10 档色阶与 `@ant-design/colors` 预置 `red` 色板不同：`seed.ts` 的 `colorError` 是 `#FF4D4F`（不是预设 `red` 的 `#F5222D`），且 `default/index.ts` 只在 `token[colorKey] === presetPrimaryColors[colorKey]` 时才用预置色板。因此 `colorErrorBg` = `#FFF2F0`、`colorErrorBorder` = `#FFCCC7`、`colorErrorHover` = `#FF7875`、`colorErrorActive` = `#D9363E`，而非预置 red 的 `#FFF1F0 / #FFA39E / #FF7875 / #CF1322`。需人工复核。
- 深色主题下 `colorError` / `colorSuccess` / `colorWarning` 用的是 `generateDarkPalette()` 的预置暗色板（`redDark` / `greenDark` / `goldDark` 映射不到 `#FF4D4F` / `#52C41A` / `#FAAD14` 这三个 seed 值，因为预置键是 `#F5222D` / `#52C41A` / `#FAAD14`），因此走 `generate(baseColor, { theme: 'dark' })` 兜底路径。本次深色 `colorError` = `#DC4446`、`colorSuccess` = `#49AA19`、`colorWarning` = `#D89614` 为该兜底路径的推导值，需人工复核。
- preview 的 `primary_tint`：浅色填 `#E6F4FF`（`colorPrimaryBg`）、深色填 `#15325B`（深色 `colorPrimaryBg`，已被 `dark/index.ts` 覆写为 `colorPrimaryBorder`）。均为官方 token，但 preview 用它表示「主色浅底」属语义映射，需人工复核。
- preview 的 `fill_hover` / `fill_active`：浅色填 `rgba(0,0,0,0.06)`（`colorFillSecondary`）与 `rgba(0,0,0,0.15)`（`colorFill`），深色填 `rgba(255,255,255,0.12)` 与 `rgba(255,255,255,0.18)`。这些是官方 token，但组件层把它们定义为 `colorBgTextHover` / `colorBgTextActive`（文字 hover 背景），preview 用作按钮填充 hover/active 属语义映射，需人工复核。
- preview 的 `tab_h` 填 48px：官方 `components/` 下未找到 Tabs 组件的默认高度 token 文件（`components/tabs/style/index.ts` 存在但本次未抓取解析）。48px 为推荐值，需人工复核。
- preview 的 `inp_h` 填 32px：取自 `controlHeight` seed（`seed.ts` 第 69 行），官方 alias 中未单独声明输入框高度。需人工复核。
- preview 的 `r_card` 填 8px：取自 `borderRadiusLG`（`genRadius(6)` 的输出），官方未在 Card 组件 token 中显式声明圆角变量（Card 用 `token.borderRadiusLG`）。需人工复核。
- preview 的 `nav_h` 填 64px：取自 `Layout.headerHeight = controlHeight × 2`（`components/layout/style/index.ts` 第 203 行）。需人工复核是否适用于所有导航场景。
- `typography.scale` 中 `display-56` 与 `display-68` 两级：字号与行高由 `genFontSizes(14)` 算出（`fontSizes[8]` = 56、`fontSizes[9]` = 68），但 `genFontMapToken` 未给它们分配具名 token，字重写「需人工复核」。
- 「15 个唯一 hex」这一任务背景值已复现：`seed.ts` + `themes/default/colors.ts` + `themes/dark/colors.ts` 三个文件的唯一 hex 并集恰为 15 个（`#000` `#fff` `#1677ff` `#52c41a` `#faad14` `#ff4d4f` `#13c2c2` `#2f54eb` `#722ed1` `#a0d911` `#eb2f96` `#f5222d` `#fa541c` `#fa8c16` `#fadb14`）。加上算法派生色阶后唯一 hex 为 69 个。
- 尝试过但 404 的 URL：`https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMap.ts`（HTTP 404，正确文件名是 `genColorMapToken.ts`）。
- 尝试过但未抓取的 URL：`https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/compact/genCompactSizeMapToken.ts`（HTTP 200，已抓取但未写入 spec，紧凑模式尺寸档位未纳入本文档）；`components/tabs/style/index.ts`（未抓取）。

### 来源

- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/seed.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colors.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/colorAlgorithm.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/default/theme.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colors.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/dark/colorAlgorithm.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genColorMapToken.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genCommonMapToken.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontMapToken.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genFontSizes.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genRadius.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genSizeMapToken.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/shared/genControlHeight.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/ColorMap.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/themes/compact/genCompactSizeMapToken.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/alias.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/getAlphaColor.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/util/genPresetColor.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/interface/seeds.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/interface/maps/colors.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/interface/maps/font.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/interface/maps/size.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/interface/maps/style.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/interface/alias.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/theme/__tests__/token.test.tsx
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/button/style/token.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/button/style/variant.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/input/style/token.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/card/style/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/modal/style/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/menu/style/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/menu/style/theme.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/layout/style/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/layout/style/sider.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/table/style/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/tag/style/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/typography/style/index.ts
- https://raw.githubusercontent.com/ant-design/ant-design/master/components/grid/style/index.ts
- https://unpkg.com/@ant-design/colors@8.0.1/es/generate.js
- https://unpkg.com/@ant-design/colors@8.0.1/es/presets.js
- https://unpkg.com/@ant-design/fast-color@3.0.1/es/FastColor.js
- https://api.github.com/repos/ant-design/ant-design/git/trees/master?recursive=1
