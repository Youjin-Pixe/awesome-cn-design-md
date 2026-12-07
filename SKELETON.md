# awesome-cn-design-md — 项目骨架

> 状态：**已完成**。本文件保留为骨架与验收基线，正文见 `README.md` 与 `designs/`。
> 本文件的原始读者是接手的 AI。先读完第 0 节再动手。

---

## 0. 给 DeepSeek 的任务说明（先读）

你要做的是把这个骨架填成一个可直接发布的开源仓库。规则：

1. **不要改骨架的目录结构、章节顺序、文件命名**——它们对齐 `VoltAgent/awesome-design-md` 的已验证格式（该仓库 136k stars）。
2. **你负责填充的是内容**：每个品牌的 `DESIGN.md`、`preview.html` / `preview-dark.html`、README 的分类条目与演示位。
3. **不留空标记**：不允许出现 `<!-- 待填 -->` / `[占位]` / `TBD` / `Lorem ipsum` 这类未完成标记就提交。`scripts/check.py` 会拦截。
4. hex 色值、字号、间距等**必须是核实过的值**，不要编造；拿不准的写"需人工复核"并标注来源 URL。
5. 每个 `DESIGN.md` 写完后自测：把一个页面描述丢给编码 agent，看它生成的结果是否带上该品牌的视觉特征。
6. 输出顺序：先填完 3 个样板品牌（微信 / 抖音 / 小红书），跑通预览，再批量铺其余品牌。
7. 每完成一个品牌，在 README 的 Collection 表里加一行（格式见第 4 节）。

交付判定：README 顶部有两张对比图位、Collection 至少 12 个品牌、每个品牌有 DESIGN.md + 两个 preview、License 为 MIT。

---

## 1. 项目定位（README 开头用）

一句话定位（可直接抄）：

> 中文产品生态的设计系统知识包。把微信、支付宝、抖音、淘宝、小红书的设计语言写成 `DESIGN.md`，丢进你的项目，让 AI 直接生成同款中文界面。

对这个项目的解释（README 第二节用）：

- `AGENTS.md` 告诉编码 agent「怎么建这个项目」；`DESIGN.md` 告诉它「这个项目该长什么样」。
- 纯 Markdown，无需 Figma 导出、无需 JSON schema、无需专用工具。放进项目根目录即可被任何 AI 编码 agent 读取。
- 与英文版 `awesome-design-md` 的关系：不是翻译，是**补齐中文产品生态**——做中文 App 时最需要的恰恰是这套。

README 顶部演示位（必须有两个，这是涨星关键）：

```
[ 丢入 DESIGN.md 之前：通用 AI 生成页面截图 ]
              ↓
[ 丢入 DESIGN.md 之后：带品牌视觉特征的页面截图 ]

演示动图：docs/assets/before-after.gif
```

已实现为 4 帧循环 GIF（1200×620，80 KB），由 `_build/make_gif.py` 用 Pillow 绘制，可重跑：

- 帧 0：左右静态对比（通用 AI 页面 vs 微信规范页面）
- 帧 1：高亮右侧三处差异点（8px 圆角、无阴影、主色按钮）
- 帧 2：右栏扫光
- 帧 3：右栏加品牌绿描边

> 说明：动图用代码绘制的示意页面演示「设计语言差异」，不含任何品牌真实截图或标识。

---

## 2. 目录结构（不要改）

```
awesome-cn-design-md/
├─ README.md                  # 项目主页，含演示位、分类集合、用法
├─ LICENSE                    # MIT
├─ CONTRIBUTING.md            # 如何新增一个品牌
├─ SKELETON.md                # 本文件：骨架与验收基线
├─ .gitignore
├─ docs/
│  └─ assets/
│     └─ before-after.gif      # 顶部演示动图（最大的涨星杠杆）
├─ designs/
│  ├─ _TEMPLATE/
│  │  ├─ DESIGN.md             # 九章模板（第 3 节）
│  │  ├─ preview.html          # 视觉目录：色板/字阶/按钮/卡片
│  │  └─ preview-dark.html     # 深色版
│  ├─ wechat/
│  ├─ douyin/
│  ├─ xiaohongshu/
│  ├─ alipay/
│  ├─ taobao/
│  └─ ...                      # 品牌按拼音命名，全小写
├─ scripts/
│  └─ check.py                  # 校验：每个品牌目录必须有三个文件且九章齐全
├─ _build/                      # 构建期：生成器 + spec 数据 + schema
│  ├─ gen.py                    # spec JSON → DESIGN.md + 两版 preview
│  ├─ specs/*.json              # 17 个品牌 + _TEMPLATE 的结构化数据
│  ├─ make_gif.py               # 生成 before-after.gif
│  ├─ fill_collection.py        # 填充 README Collection 并同步 Count 徽章
│  ├─ htmlcheck.py              # preview HTML 结构校验（标签配平 / CSS 括号 / 板块齐全）
│  └─ SCHEMA.md                 # spec 字段规范
└─ _research/                   # 调研证据（original-html/ 已 gitignore）
```

每个品牌目录固定三个文件：`DESIGN.md`、`preview.html`、`preview-dark.html`。

---

## 3. DESIGN.md 标准模板（九章，逐字保留标题）

对齐 Stitch DESIGN.md specification 的九章结构。完整可复制的空白模板见
`designs/_TEMPLATE/DESIGN.md`；各章的必填字段与最低数量见 `CONTRIBUTING.md` 第 3 步。

```markdown
# [品牌名] DESIGN.md

> [一句话设计气质，例：绿意、克制、工具化的国民 IM]

## 1. Visual Theme & Atmosphere
（关键词、情绪、密度、设计哲学、Key Characteristics）

## 2. Color Palette & Roles
（每个颜色 = 语义名 + hex + 功能角色 + 来源 URL。含主色、辅助色、中性色、状态色、深色对照）

## 3. Typography Rules
（字体族 + 完整字阶表：字号 / 字重 / 行高 / 使用场景 + 排版原则）

## 4. Component Stylings
（按钮、卡片、输入框、导航、标签栏——含 default / hover / active / disabled 状态与 CSS 代码块）

## 5. Layout Principles
（间距刻度、栅格与容器、留白哲学）

## 6. Depth & Elevation
（阴影体系、层级、表面高度）

## 7. Do's and Don'ts
（设计护栏与反模式，各至少 8 条，每条具体到数值）

## 8. Responsive Behavior
（断点、触控目标尺寸、折叠策略、移动端字号）

## 9. Agent Prompt Guide
（速查色值表 + 组件一行式 CSS + 5 条可直接复制的 prompt + 需人工复核项 + 来源清单）
```

`preview.html` 固定展示：色板 swatch、字阶、按钮各状态、卡片、导航条。深浅两版结构相同，只换表面色。

---

## 4. 第一批品牌清单（README Collection 表）

按此表铺开；每个条目在 README 里写成「**加粗品牌名** — 一句话设计特征」。

### 首批样板（先做这 3 个，跑通流程）
| 品牌 | 目录 | 设计特征种子（已核实展开） |
|---|---|---|
| 微信 | `wechat/` | 绿色主色 `#07C160`、白底、极简、8px 圆角卡片、底部 tabbar、17px 正文、克制的信息密度 |
| 抖音 | `douyin/` | 全屏沉浸、近黑画布 `#161823` + 品红 `#FE2C55` / 青 `#25F4EE` 撞色、白色 alpha 分级、零阴影 |
| 小红书 | `xiaohongshu/` | 白底 12px 圆角卡片瀑布流、红色 `#FF2442` 强调、生活方式感、图文并重、零阴影 |

### 第二批（已铺完）
支付宝、淘宝、拼多多、京东、美团、哔哩哔哩、知乎、微博、网易云音乐、高德地图、飞书、钉钉、QQ、快手。

> 种子描述是提纲，不是事实。hex 值、精确字号必须查证后填入，查不到的标注"需人工复核"。

README 的 Collection 按场景分组呈现（不要按公司）：
`社交与通讯` / `内容与社区` / `电商与本地生活` / `工具与效率` / `金融与支付` / `地图与出行` / `音乐与娱乐`。

---

## 5. README 剩余章节（按顺序补齐）

1. 标题 + 徽章区：[Awesome] [Count] [Last Update] [License: MIT]
2. 定位与演示位（第 1 节）
3. What is DESIGN.md? — 定义 + 与 AGENTS.md 对比表
4. Request a DESIGN.md — 让用户留言想要哪个品牌（issue 模板链接）
5. Collection — 第 4 节的表，按场景分组
6. What's Inside Each DESIGN.md — 第 3 节的九章表 + 每品牌三文件说明
7. How to Use — 两步：① 复制品牌目录的 DESIGN.md 到项目根目录 ② 告诉 AI agent 用它
8. Contributing — 见 CONTRIBUTING.md
9. License — MIT + 免责声明（设计特征归属各品牌原作者，本项目仅作研究整理）

---

## 6. 完成情况（对照原始 TODO 清单）

- [x] 填 3 个样板品牌的 DESIGN.md（微信 / 抖音 / 小红书）
- [x] 为每个样板品牌写 `preview.html` 与 `preview-dark.html`
- [x] 生成 `docs/assets/before-after.gif`（4 帧循环对比动图，1200×620，由 `_build/make_gif.py` 生成，可重跑）
- [x] 补齐第 5 节 README 的 9 个章节
- [x] 写 `CONTRIBUTING.md`（新增品牌的步骤 + PR 检查项）
- [x] 写 `scripts/check.py`（校验九章 + 三文件齐全 + 占位残留 + hex 合法 + preview 对称 + Collection 一致）
- [x] 铺第二批 14 个品牌
- [x] 全文检查：无未完成标记残留、无编造的 hex 值、Collection 条目数与目录数一致

**验收结果：** `python scripts/check.py --strict` 输出 `[pass] 全部校验通过`，17 个品牌目录全部 `ok`。

**目录结构与第 2 节一致，仅新增两项构建期辅助目录：**

- `_build/` —— 生成器（`gen.py`）、spec 数据（`specs/*.json`）、动图脚本（`make_gif.py`）、
  Collection 填充（`fill_collection.py`）、HTML 校验（`htmlcheck.py`）、schema 说明（`SCHEMA.md`）。
  保留它是为了让 `designs/` 可以被重新生成与审计。
- `_research/` —— 原始调研证据（各品牌 token JSON、官网 HTML 与官方 CSS 快照）。
  已列入 `.gitignore` 的 `official-html/`，不随发行包分发。

### 各品牌主色与核实状态

| 品牌 | 目录 | 主色 | 核实状态 |
|---|---|---|---|
| 微信 | `wechat/` | `#07C160` | 已核实（Tencent/weui 官方 less 变量） |
| 抖音 | `douyin/` | `#FE2C55` | 已核实（douyin.com 生产 CSS 实测 424 个自定义属性） |
| 小红书 | `xiaohongshu/` | `#FF2442` | 已核实（xiaohongshu.com/explore 内联 CSS） |
| 支付宝 | `alipay/` | `#1677FF` | 已核实（ant-design-mobile 官方 theme-default.less + theme-dark.less） |
| 淘宝 | `taobao/` | `#FF5000` | 已核实（taobao.com 官方 CSS `--tbpc-primary-theme-color`） |
| 拼多多 | `pinduoduo/` | `#E02E24` | 已核实（官方 CSS，出现 25 次） |
| 京东 | `jingdong/` | `#FA2C19` | 已核实（jd-opensource/nutui v4 variables.scss） |
| 美团 | `meituan/` | `#FFD100` | 已核实（meituan.com 官方 CSS `.bg-[#FFD100]`） |
| 哔哩哔哩 | `bilibili/` | `#00AEEC` | 已核实（官方首页 CSS `--brand_blue`）；与小程序文档 `#FB7299` 口径冲突，已在第 9 章标注 |
| 知乎 | `zhihu/` | `#1772F6` | 已核实（官方 main CSS `MapBrand`） |
| 微博 | `weibo/` | `#FF8200` | **需人工复核**（第三方 getComputedStyle 实测；官方设计规范为 2014 版，无 hex） |
| 网易云音乐 | `netease-music/` | `#C20C0C` | 已核实（music.163.com 官方 core CSS `.s-fc6`） |
| 高德地图 | `amap/` | `#0091FF` | **需人工复核**（第三方品牌色库；官方 JS API 仅公开 11 个地图样式 ID） |
| 飞书 | `feishu/` | `#1456F0` | 已核实（官方字体规范页明文） |
| 钉钉 | `dingtalk/` | `#007FFF`（品牌标准色）/ `#005FFF`（客户端主题主色） | 已核实（dingtalk.com 官网 + dingtalk-theme 主题 CSS）；两个蓝并存已标注 |
| QQ | `qq/` | `#1EBAFC`（官方色板图）/ `#0052D9`（TDesign brand-color） | 已核实（qq.design 官方色板 PNG + TDesign 官方 token）；两个蓝并存已标注 |
| 快手 | `kuaishou/` | `#FF4906` | 已核实（simple-icons 条目，source 指向官方素材库）；建议人工下载 Logo PNG 复核 |

各品牌的完整「需人工复核项」清单与来源 URL 见对应 `DESIGN.md` 第 9 章。

---

## 7. 不做什么（边界）

- 不做中文翻译版的英文品牌 DESIGN.md——英文版已有且质量高，重复无价值。
- 不做 Figma 插件、不做 JSON schema、不做闭源格式。保持纯 Markdown。
- 不收录无法核实设计细节的品牌；宁可少一个，不要凑数。
