# awesome-cn-design-md

> 中文产品生态的设计系统知识包。把微信、支付宝、抖音、淘宝、小红书的设计语言写成 `DESIGN.md`，丢进你的项目，让 AI 直接生成同款中文界面。

[![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/sindresorhus/awesome)
[![Count](https://img.shields.io/badge/brands-21-07C160?style=flat-square)](#collection)
[![Last Update](https://img.shields.io/badge/updated-2026--11-576B95?style=flat-square)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

![丢入 DESIGN.md 前后对比](docs/assets/before-after.gif)

**丢入 `DESIGN.md` 之前**：AI 生成的是全世界都长一样的界面——Inter 字体、紫蓝渐变 hero、20px 圆角、到处是阴影。

**丢入 `DESIGN.md` 之后**：AI 生成的界面带上了该品牌的视觉特征——微信的 `#07C160`、17px 正文、8px 圆角、零阴影、发丝分割线。

---

## 目录

- [这个项目是什么](#what-is-designmd)
- [Request a DESIGN.md](#request-a-designmd)
- [Collection](#collection)
- [每个 DESIGN.md 里有什么](#whats-inside-each-designmd)
- [How to Use](#how-to-use)
- [Contributing](#contributing)
- [License](#license)

---

## What is DESIGN.md?

`AGENTS.md` 告诉编码 agent **「怎么建这个项目」**；`DESIGN.md` 告诉它 **「这个项目该长什么样」**。

| | `AGENTS.md` | `DESIGN.md` |
|---|---|---|
| 回答的问题 | 怎么构建、怎么测试、怎么提交 | 界面该长什么样 |
| 关注点 | 命令、工具链、目录约定 | 色值、字阶、组件、布局、层级 |
| 变更频率 | 随项目结构变化 | 随设计语言变化 |
| 读者 | 编码 agent | 编码 agent |
| 格式 | Markdown | Markdown |

**纯 Markdown，无需 Figma 导出、无需 JSON schema、无需专用工具。** 放进项目根目录即可被任何 AI 编码 agent 读取。

### 与英文版 awesome-design-md 的关系

不是翻译，是**补齐中文产品生态**。做中文 App 时最需要的恰恰是这套：

- 中文字体栈（PingFang SC / 方正悠黑 / 微软雅黑）而不是 Inter
- 移动端 17px / 15px 正文基准而不是 14px / 16px 桌面基准
- `rpx` / `safe-area-inset` / 全面屏适配
- 微信小程序 / 抖音小玩法 / 支付宝小程序的宿主环境约束
- 中文文案语气（第二人称、对话式、不用企业腔）
- 直播礼物、PK 对战、拼团、瀑布流这些中文产品独有的机制

### 数值纪律

本仓库的每个 hex、字号、圆角、阴影都**必须可核实**：

- **已核实**：取自官方开源组件库的 token 文件、官方设计规范文档，或品牌官网生产环境的 CSS。每条都带来源 URL。
- **需人工复核**：官方未公开的数值，写「需人工复核」并附尝试过的来源 URL。**绝不编造，也不拿行业惯例填充。**

每个 `DESIGN.md` 的第 9 章末尾都有「需人工复核项」清单与完整来源列表。

**当前状态：17 个品牌的主色全部来自官方一手来源。** 官方来源包括 Tencent/weui、jd-opensource/nutui、ant-design-mobile、Tencent/tdesign-common、Tencent/dingtalk-theme 等官方开源仓库，以及各品牌官网生产环境 CSS 与官方设计规范文档。

**核实轮次（2026-12）**：对全部 322 条「需人工复核」项做过一轮定向核实，96 条升级为已核实，并更正了多处与官方不符的值（例如高德主色 `#0091FF` → `#0F89F5`：原值在官方 CSS 中只出现在 hover 态）。仍标「需人工复核」的条目多为官方确实未公开的数值（间距刻度、断点、阴影、字重等），各条都附了尝试过的来源 URL。

复核统计见 [`_build/verify_report.json`](_build/verify_report.json)，可用 `python _build/verify_report.py` 重新生成。

---

## Request a DESIGN.md

想要哪个品牌？[开一个 issue](../../issues/new?template=request-brand.yml)，格式：

```
品牌名：
官网 / 官方组件库 / 官方设计规范 URL：
你为什么需要它：
```

收录标准见 [CONTRIBUTING.md](CONTRIBUTING.md#收录标准)：**必须有可核实的官方来源**（官方开源 token 仓库 / 官方设计规范 / 官网生产 CSS 三者之一）。只有第三方博客或色板站作为唯一来源的品牌，会被收录但全部数值标「需人工复核」。

---

## Collection

按场景分组。每个品牌目录固定三个文件：`DESIGN.md`、`preview.html`、`preview-dark.html`。

<!-- COLLECTION:BEGIN -->

### 社交与通讯

IM 与熟人社交。列表优先、单一强调色、高信息密度。

| 品牌 | 设计特征 | 核实状态 | 预览 |
|---|---|---|---|
| **QQ** | 天蓝主色配圆润胶囊的年轻化社交界面 | 主色已核实 | [浅色](designs/qq/preview.html) · [深色](designs/qq/preview-dark.html) |
| **微信** | 绿意、克制、工具化的国民 IM：白底、细线、8px 圆角、17px 正文 | 主色已核实 | [浅色](designs/wechat/preview.html) · [深色](designs/wechat/preview-dark.html) |

### 内容与社区

信息流与 UGC。内容是主角，界面是画框。

| 品牌 | 设计特征 | 核实状态 | 预览 |
|---|---|---|---|
| **哔哩哔哩** | 青蓝主色配粉橙点缀的活泼二次元视频社区 | 主色已核实 | [浅色](designs/bilibili/preview.html) · [深色](designs/bilibili/preview-dark.html) |
| **抖音** | 暗色优先的沉浸式短视频：近黑画布、单一品红强调、文字只用白色 alpha 分级 | 主色已核实 | [浅色](designs/douyin/preview.html) · [深色](designs/douyin/preview-dark.html) |
| **快手** | 橙红点燃的沉浸式全屏短视频界面 | 主色已核实 | [浅色](designs/kuaishou/preview.html) · [深色](designs/kuaishou/preview-dark.html) |
| **微博** | 灰底白卡之上只留一抹官方橙的信息流 | 主色已核实 | [浅色](designs/weibo/preview.html) · [深色](designs/weibo/preview-dark.html) |
| **小红书** | 单一品牌红 + 透明中性色 + 大圆角 + 零阴影：把界面做成用户照片的画框 | 主色已核实 | [浅色](designs/xiaohongshu/preview.html) · [深色](designs/xiaohongshu/preview-dark.html) |
| **知乎** | 近乎隐形的中性界面，只留一个可交互的蓝 | 主色已核实 | [浅色](designs/zhihu/preview.html) · [深色](designs/zhihu/preview-dark.html) |

### 电商与本地生活

交易与履约。价格、促销、SKU 的视觉权重最高。

| 品牌 | 设计特征 | 核实状态 | 预览 |
|---|---|---|---|
| **京东** | 京东红主导，价格与履约信息高对比的货架式界面 | 主色已核实 | [浅色](designs/jingdong/preview.html) · [深色](designs/jingdong/preview-dark.html) |
| **美团** | 明黄 #FFD100 配黑字 #111925：街头效率感，一次点击解决一顿饭 | 主色已核实 | [浅色](designs/meituan/preview.html) · [深色](designs/meituan/preview-dark.html) |
| **拼多多** | 正红 #E02E24 + 0.02rem 极小圆角：把促销密度做到物理极限 | 主色已核实 | [浅色](designs/pinduoduo/preview.html) · [深色](designs/pinduoduo/preview-dark.html) |
| **淘宝** | 橙红主色驱动的大促式货架：价格即视觉，价格色就是主题色 | 主色已核实 | [浅色](designs/taobao/preview.html) · [深色](designs/taobao/preview-dark.html) |
| **有赞 Vant** | 移动电商的促销密度：#EE0A24 红、4px 圆角、14px 正文、88px 商品图 | 主色已核实 | [浅色](designs/vant/preview.html) · [深色](designs/vant/preview-dark.html) |

### 工具与效率

B 端协作与办公。蓝白留白、紧凑列表、状态明确。

| 品牌 | 设计特征 | 核实状态 | 预览 |
|---|---|---|---|
| **Ant Design 桌面版** | seed token + 派生算法：14px 基准、6px 圆角、32px 控件高度的蓝色中后台 | 主色已核实 | [浅色](designs/ant-design/preview.html) · [深色](designs/ant-design/preview-dark.html) |
| **字节 Arco Design** | B 端中后台的秩序感：#165DFF 蓝、2px 圆角、14px 正文、三级灰阶容器 | 主色已核实 | [浅色](designs/arco-design/preview.html) · [深色](designs/arco-design/preview-dark.html) |
| **钉钉** | 蓝白留白里以列表优先的 B 端效率界面 | 主色已核实 | [浅色](designs/dingtalk/preview.html) · [深色](designs/dingtalk/preview-dark.html) |
| **飞书** | 蓝白秩序里为文档与协作留白的效率界面 | 主色已核实 | [浅色](designs/feishu/preview.html) · [深色](designs/feishu/preview-dark.html) |
| **腾讯 TDesign 移动端** | 圆润、年轻、移动优先：10px 起步字阶 + 6px 默认圆角 + 8px 间距基准 | 主色已核实 | [浅色](designs/tdesign-mobile/preview.html) · [深色](designs/tdesign-mobile/preview-dark.html) |

### 金融与支付

金融与支付。克制可信，数字与安全提示优先。

| 品牌 | 设计特征 | 核实状态 | 预览 |
|---|---|---|---|
| **支付宝** | 克制可信的金融蓝，靠线与灰阶分层而非阴影 | 主色已核实 | [浅色](designs/alipay/preview.html) · [深色](designs/alipay/preview-dark.html) |

### 地图与出行

地图与导航。图层优先，定位与路线是视觉重心。

| 品牌 | 设计特征 | 核实状态 | 预览 |
|---|---|---|---|
| **高德地图** | 以官方蓝为方向感的地图优先工具界面 | 主色已核实 | [浅色](designs/amap/preview.html) · [深色](designs/amap/preview-dark.html) |

### 音乐与娱乐

音视频消费。沉浸式全屏，播放控件是唯一强调。

| 品牌 | 设计特征 | 核实状态 | 预览 |
|---|---|---|---|
| **网易云音乐** | 黑胶红黑气质里，红色只留给播放键与关键强调 | 主色已核实 | [浅色](designs/netease-music/preview.html) · [深色](designs/netease-music/preview-dark.html) |

<!-- COLLECTION:END -->

---

## What's Inside Each DESIGN.md

每个品牌目录三个文件：

| 文件 | 内容 |
|---|---|
| `DESIGN.md` | 九章设计系统文档，编码 agent 读这个 |
| `preview.html` | 浅色版视觉目录：色板 swatch、字阶、按钮各状态、卡片、输入框、标签、导航条与标签栏 |
| `preview-dark.html` | 深色版，结构与浅色版完全一致，只换表面色与文本色 |

`DESIGN.md` 的九章结构，对齐 Stitch DESIGN.md specification：

| # | 章节 | 内容 |
|---|---|---|
| 1 | Visual Theme & Atmosphere | 视觉气质、关键词、情绪、信息密度、设计哲学、Key Characteristics |
| 2 | Color Palette & Roles | 每个颜色 = 语义名 + hex + 功能角色 + 来源 URL。含主色、辅助色、中性色、状态色、深色模式对照 |
| 3 | Typography Rules | 字体族 + 完整字阶表（字号/字重/行高/使用场景）+ 排版原则 |
| 4 | Component Stylings | 按钮、卡片、输入框、导航、标签栏——含 default / hover / active / disabled 各状态与 CSS 代码块 |
| 5 | Layout Principles | 间距刻度、栅格与容器、留白哲学 |
| 6 | Depth & Elevation | 阴影体系、层级、表面高度 |
| 7 | Do's and Don'ts | 设计护栏与反模式，各至少 8 条，每条具体到数值 |
| 8 | Responsive Behavior | 断点、触控目标尺寸、折叠策略、移动端字号 |
| 9 | Agent Prompt Guide | 速查色值表、速查字阶、组件一行式 CSS、5 条可直接复制的 prompt、需人工复核项、来源清单 |

**每个组件都带可直接复制的 CSS**，不是「大概是这样」而是 `background:#07C160; border-radius:8px; height:48px;`。

---

## How to Use

### 第一步：复制 DESIGN.md 到项目根目录

```bash
# 例：做一个微信风格的界面
cp designs/wechat/DESIGN.md /path/to/your-project/DESIGN.md
```

或者只复制你需要的章节，或者把内容粘进 `AGENTS.md` / `CLAUDE.md` / `.cursorrules`。

### 第二步：告诉 AI agent 用它

```
读项目根目录的 DESIGN.md，然后生成一个「设置页」。
```

```
按 DESIGN.md 的规范，重构这个登录页。
```

```
用 DESIGN.md 的色板和字阶，给我一个消息列表组件。
```

### 第三步（可选）：对照 preview 检查产出

在浏览器打开 `designs/<品牌>/preview.html` 与 `preview-dark.html`，把 agent 的产出和视觉目录对比。差在哪，就回去补 `DESIGN.md` 第 4 章的组件一行式。

### 自测方法

每个 `DESIGN.md` 写完后的自测标准：**把一个页面描述丢给编码 agent，看它生成的结果是否带上该品牌的视觉特征。**

如果 agent 的产出没有出现该品牌的特征，说明 `DESIGN.md` 写得不够可执行——回去补第 4 章和第 9 章。

---

## Contributing

见 [CONTRIBUTING.md](CONTRIBUTING.md)。新增品牌的步骤、目录命名约定、PR 检查项都在里面。

核心纪律：**不许编造数值。** 查不到就写「需人工复核」并附尝试过的来源 URL。

```bash
python scripts/check.py           # 结构校验：九章齐全 + 三文件齐全 + 无占位残留 + hex 合法 + preview 对称
python scripts/check.py --strict  # warning 也算失败
python scripts/check.py --list    # 列出全部品牌
```

---

## License

[MIT](LICENSE) · [免责声明](DISCLAIMER.md)

**免责声明：** 设计特征归属各品牌原作者，本项目仅作研究整理，与文中提及的任何品牌无关联、未获其授权或背书。完整内容见 [DISCLAIMER.md](DISCLAIMER.md)。

- 文中色值、字号、圆角、阴影等设计 token 取自各品牌公开发布的官方开源组件库、官方设计规范文档，或其官网生产环境 CSS。这些数值本身不受著作权保护，但**不构成对任何品牌视觉标识的使用许可**。
- 各品牌的名称、字标、logo、图形标识均为其各自所有者的注册商标。本仓库**不收录、不生成、不建议生成**这些标识。需要 logo 占位时，请使用带「LOGO」字样的中性色块，由使用者自行放入已获授权的资产。
- 使用本仓库的 DESIGN.md 生成的界面，其视觉相似性可能触及他人权益。使用者自行承担全部法律与商业风险。
- 标注为「需人工复核」的数值未经官方来源证实，请勿直接用于生产。

Design tokens are facts about publicly observable interfaces and are not protectable; brand names, wordmarks and logos are. This repository documents the former and deliberately omits the latter.
