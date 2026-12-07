# Contributing

感谢参与 awesome-cn-design-md。本仓库的硬性标准只有一条：**不许编造数值。**

---

## 收录标准

一个品牌值得收录，必须满足：

1. **有可核实的官方来源。** 至少满足以下之一：
   - 官方开源组件库的 token 文件（如 `Tencent/weui`、`jd-opensource/nutui`、`ant-design/ant-design-mobile`、`Tencent/tdesign-common`、`youzan/vant`、`DouyinFE/semi-design`、`arco-design`）
   - 官方设计规范文档 / 设计团队公开站点（如 `developer.open-douyin.com` 的视觉规范、`tdesign.tencent.com`）
   - 品牌官网生产环境的 CSS（用浏览器 devtools 的 `getComputedStyle` 或抓取 stylesheet 读取 `--` 自定义属性与 hex）
2. **是该中文产品生态里有辨识度的设计语言。** 如果一个品牌和已有品牌在视觉上无法区分，不要重复收录。
3. **覆盖移动端或桌面端之一。** 纯 B 端后台、纯硬件界面、纯车载界面不收录。

**不收录**的情况：

- 只有第三方博客 / 色板站 / AI 生成的归档作为唯一来源，且无法找到官方值 → 可以收录，但该品牌的所有数值必须标「需人工复核」，并把第三方来源 URL 列在第 9 章
- 官方色盘只给图片、无可提取数值 → 允许收录，但必须明确写「官方色盘为图片形式，未提供可核实 hex，需人工复核」
- 品牌已下线或无法访问 → 不收录

---

## 新增一个品牌的步骤

### 1. 复制模板

```bash
cp -r designs/_TEMPLATE designs/<slug>
```

`<slug>` 是品牌名的**拼音全小写**，不带连字符、不带数字。例：`wechat` / `douyin` / `xiaohongshu` / `netease-music`（多词品牌用连字符）。

### 2. 核实设计 token

按以下优先级找来源，**每抓到一个值就记下它的 URL**：

```powershell
# 官方开源仓库的 token 文件（最可靠）
curl -sL https://raw.githubusercontent.com/<org>/<repo>/<branch>/<path/to/variables.less>

# 官方 GitHub API 列目录树，定位 token 文件
curl -sL "https://api.github.com/repos/<org>/<repo>/git/trees/<branch>?recursive=1"
```

浏览器侧核实官网 CSS：

```js
// 在品牌官网控制台执行，导出全部自定义属性
const s = getComputedStyle(document.documentElement);
const out = [];
for (const sheet of document.styleSheets) {
  try {
    for (const rule of sheet.cssRules) {
      if (rule.selectorText === ':root' || rule.selectorText?.includes('root')) {
        for (const p of rule.style) if (p.startsWith('--')) out.push(`${p}: ${s.getPropertyValue(p)}`);
      }
    }
  } catch (e) { /* 跨域样式表跳过 */ }
}
console.log(out.join('\n'));
```

**核实纪律：**

- 每个 hex / 字号 / 圆角 / 阴影都必须能指回一个 URL 或一次 `getComputedStyle` 实测
- 抓不到就写「需人工复核」，**不要用相邻 token 推断后当成事实**（推断值必须显式标注为推断）
- 第三方来源（colorarchive / color5 / sokosumi / 个人博客）必须标明「第三方来源，非官方，需人工复核」
- 官方未公开的数值（字重、行高、间距、阴影、动效）一律写「需人工复核」，不要用行业惯例填充

### 3. 填写 DESIGN.md

严格保持**九章结构与标题逐字不变**：

```
# <品牌名> DESIGN.md

> <一句话设计气质>

## 1. Visual Theme & Atmosphere
## 2. Color Palette & Roles
## 3. Typography Rules
## 4. Component Stylings
## 5. Layout Principles
## 6. Depth & Elevation
## 7. Do's and Don'ts
## 8. Responsive Behavior
## 9. Agent Prompt Guide
```

各章的必填内容见 `designs/_TEMPLATE/DESIGN.md`，每章的字段表在模板里写全了。最低要求：

| 章节 | 最低数量 |
|---|---|
| 1 | 3 段 paragraphs + 6 关键词 + 3 情绪 + 密度 + 5 条哲学 + 7 条 Key Characteristics |
| 2 | 3 个分组、共 ≥14 条色值，每条带来源；深色模式对照表 |
| 3 | 字体栈 + ≥8 级字阶 + 5 条排版原则 |
| 4 | ≥5 个组件，其中 ≥3 个带 states 表 |
| 5 | ≥2 段 + ≥6 档间距 + ≥5 条栅格 + ≥4 条留白 |
| 6 | 2 段 + ≥4 个层级 |
| 7 | Do ≥8 条 + Don't ≥8 条 |
| 8 | ≥3 个断点 + ≥3 条触控 + ≥3 条折叠 |
| 9 | ≥12 条速查色值 + ≥8 条组件一行式 + 5 条 prompt + 需人工复核清单 + 来源清单 |

### 4. 写 preview.html / preview-dark.html

两版结构必须完全一致，**只换表面色与文本色**。必含板块：

1. 色板 swatch（每格显示色块 + 语义名 + hex + 角色）
2. 字阶表（token / 字号 / 字重 / 行高 / 渲染样例）
3. 按钮各状态（default / hover / active / disabled）
4. 卡片
5. 输入框
6. 标签
7. 导航条 + 标签栏
8. 页脚（色值来源 + 深浅版互链 + 归属声明）

两版必须互相链接（`preview.html` 链到 `preview-dark.html`，反之亦然），并都链回 `DESIGN.md`。

### 5. 自测

把一个页面描述丢给编码 agent，看它生成的结果是否带上该品牌的视觉特征。例：

```
读 designs/wechat/DESIGN.md，然后生成一个「设置页」。
```

如果 agent 的产出**没有**出现该品牌的特征（微信的绿 + 17px 正文 + 8px 圆角 + 无阴影），说明 DESIGN.md 写得不够可执行——回去补第 4 章和第 9 章的组件一行式。

### 6. 跑校验

```bash
python scripts/check.py
python scripts/check.py --strict   # warning 也算失败
```

### 7. 更新 README

在 `README.md` 的 Collection 对应场景分组下加一行：

```markdown
| **品牌名** — 一句话设计特征 | [`slug/`](designs/slug/) |
```

场景分组只能是这七组：`社交与通讯` / `内容与社区` / `电商与本地生活` / `工具与效率` / `金融与支付` / `地图与出行` / `音乐与娱乐`。

同时更新 README 顶部的 `[Count]` 徽章数字。

### 8. 提 PR

PR 标题格式：`feat(designs): add <品牌名>`。

---

## PR 检查项

提 PR 前逐条确认：

- [ ] `designs/<slug>/` 下有三个文件：`DESIGN.md`、`preview.html`、`preview-dark.html`
- [ ] `python scripts/check.py` 通过（`--strict` 也通过）
- [ ] 九章标题齐全、顺序正确、逐字未改
- [ ] 全仓库无 `<!-- TODO -->` / `[占位]` / `TBD` / `FIXME` / `Lorem ipsum` 残留
- [ ] 每个 hex 色值都是合法格式（`#RGB` / `#RRGGBB` / `#RRGGBBAA`）
- [ ] 每个数值要么有来源 URL，要么在第 9 章「需人工复核项」里被点名
- [ ] 第三方来源已标明「第三方来源，非官方，需人工复核」
- [ ] `preview.html` 与 `preview-dark.html` 的 CSS 变量键集合完全一致
- [ ] README 的 Collection 已加该品牌，且条目总数等于品牌目录数
- [ ] README 顶部 `[Count]` 徽章已更新
- [ ] **未收录任何品牌字标、logo、图形标识**（需要 logo 时输出带「LOGO」字样的中性色块）
- [ ] 未使用库存商务摄影、3D 等距插画等 SaaS 营销风格素材
- [ ] DESIGN.md 已通过「丢给编码 agent 自测」

---

## 修改已有品牌

修改已有品牌时，**不要删掉原有的来源 URL**。如果发现某个值错了：

1. 在 PR 里说明旧值错在哪、新值的来源是什么
2. 保留「需人工复核」项直到新来源被确认
3. 如果是官方 token 变更（例如品牌升级了主色），在 PR 里附上变更前后的官方来源

---

## 目录命名约定

| 品牌 | 目录名 |
|---|---|
| 微信 | `wechat` |
| 抖音 | `douyin` |
| 小红书 | `xiaohongshu` |
| 网易云音乐 | `netease-music` |
| 哔哩哔哩 | `bilibili` |

规则：**拼音全小写**，多词用连字符，不带数字、不带下划线、不带大写。

---

## 行为准则

- 对事不对人。PR 评审只看数值与来源。
- 质疑一个数值时，附上你的来源，不要只说「这个不对」。
- 「需人工复核」不是失败，是诚实。宁可标十个待复核，也不要编十个值。
