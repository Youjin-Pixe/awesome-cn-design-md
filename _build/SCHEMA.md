# spec JSON schema（`_build/specs/<slug>.json`）

生成器 `_build/gen.py` 读取本 schema，产出 `designs/<slug>/DESIGN.md` + `preview.html` + `preview-dark.html`。
**所有字符串里的中文引号用「」，不要用未转义的英文双引号。** 字符串内的英文双引号必须转义为 `\"`。

## 顶层字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `slug` | string | 目录名，拼音全小写，与文件名一致 |
| `name_zh` | string | 品牌中文名 |
| `category` | string | 只能是：`社交与通讯` / `内容与社区` / `电商与本地生活` / `工具与效率` / `金融与支付` / `地图与出行` / `音乐与娱乐` |
| `tagline` | string | 一句话设计气质，≤40 字 |
| `theme` | object | 见下 |
| `palette` | object | 见下 |
| `typography` | object | 见下 |
| `components` | array | 见下 |
| `layout` | object | 见下 |
| `depth` | object | 见下 |
| `dos` | array[string] | 至少 8 条 |
| `donts` | array[string] | 至少 8 条 |
| `responsive` | object | 见下 |
| `prompt` | object | 见下 |
| `verify` | array[string] | **需人工复核项**，每条写清「什么值 / 为什么不确定 / 来源 URL」 |
| `sources` | array[string] | 全部来源 URL，去重 |
| `preview` | object | 见下 |
| `preview_samples` | object | 可选，见下 |

## `theme`

```json
{
  "paragraphs": ["3~4 段，每段 100~200 字，描述视觉气质、色彩策略、形态语言、层级机制"],
  "keywords": ["6~8 个关键词"],
  "mood": ["3~5 个情绪词"],
  "density": "一句话说明信息密度，并给出具体数字（每屏多少行/多少元素）",
  "philosophy": ["5~6 条设计哲学，每条一句完整的话"],
  "characteristics": ["7~10 条 Key Characteristics，每条带具体色值或尺寸"]
}
```

## `palette`

```json
{
  "intro": "一段说明色值从哪来、怎么核实的",
  "groups": [
    {
      "title": "分组标题，如 品牌与功能色 / 状态色 / 背景与表面 / 文字与线条",
      "note": "可选，分组说明；没有就写空字符串",
      "colors": [
        {"name": "语义名", "hex": "#RRGGBB 或 rgba(...)", "role": "功能角色", "source": "URL 或空字符串"}
      ]
    }
  ],
  "dark": {
    "note": "深色模式说明；没有官方深色值就写「未公开声明，需人工复核」并给 pairs 空数组",
    "pairs": [
      {"name": "语义名", "light": "#...", "dark": "#...", "source": "URL 或空字符串"}
    ]
  },
  "flat": [
    {"name": "短名", "hex": "#...", "role": "一句话角色"}
  ]
}
```

- `groups` 至少 3 组，每组至少 4 条，总计至少 14 条。
- `flat` 是给 preview 色板用的，**18~20 条**，覆盖主色/辅助/状态/背景/文字/线条。
- `source` 空字符串表示无来源，生成器会渲染成 `—`。**没有来源的必须同时在 `verify` 里说明。**

## `typography`

```json
{
  "stack": "完整 CSS font-family 字符串",
  "digits": "数字专用字体栈，没有就写空字符串",
  "family_note": "字体族说明，100~200 字",
  "scale": [
    {"token": "Token 名", "size": "16px", "weight": "400", "lh": "1.5 或 24px", "usage": "使用场景", "source": "URL 或空字符串"}
  ],
  "principles": ["5~6 条排版原则"]
}
```

- `scale` 至少 8 级。
- 拿不到字重就写 `"weight": "需人工复核"`；拿不到行高写 `"lh": "需人工复核"`。

## `components`

数组，每项：

```json
{
  "title": "组件名（中文 + 英文，如 按钮 Button）",
  "intro": "可选，一句话",
  "states": [
    {"state": "状态名", "desc": "表现描述，带具体色值/尺寸"}
  ],
  "css": "该组件的 CSS 代码块字符串（多行用 \\n）",
  "bullets": ["补充要点"]
}
```

- 至少 5 个组件。
- **拿不到的状态不要编造**：写 `{"state": "hover", "desc": "官方未公开，需人工复核"}`。
- 至少 3 个组件必须有 `states` 数组。

## `layout`

```json
{
  "paragraphs": ["2~3 段布局说明"],
  "spacing": [
    {"token": "xs", "value": "4px", "usage": "用途", "source": "URL 或空字符串"}
  ],
  "grid": ["5~7 条栅格与容器规则"],
  "whitespace": ["4~5 条留白哲学"]
}
```

- `spacing` 至少 6 条。拿不到官方间距就写推荐值 + `source` 留空 + 在 `verify` 说明。

## `depth`

```json
{
  "paragraphs": ["2 段深度与层级说明"],
  "levels": [
    {"level": "层级名", "treatment": "CSS 值或色值", "use": "用途", "source": "URL 或空字符串"}
  ]
}
```

- `levels` 至少 4 条。

## `responsive`

```json
{
  "breakpoints": [
    {"name": "Mobile", "width": "< 500px", "layout": "布局", "notes": "备注"}
  ],
  "touch": ["3~5 条触控目标规则"],
  "collapse": ["3~4 条折叠策略"],
  "type_note": "移动端字号说明"
}
```

- `breakpoints` 至少 3 条。官方未公开就写 `{"name": "未公开", "width": "需人工复核", "layout": "需人工复核", "notes": "来源 URL"}`。

## `prompt`

```json
{
  "quick_colors": [
    {"var": "--primary", "value": "#1677FF", "role": "角色"}
  ],
  "quick_type": ["6~8 条速查字阶"],
  "oneliners": [
    {"name": "主按钮", "css": "background:#1677FF; ..."}
  ],
  "prompts": ["5 条可直接复制的 prompt，每条 80~200 字，含具体 hex 与尺寸"]
}
```

- `quick_colors` 至少 12 条；`oneliners` 至少 8 条。

## `preview`

```json
{
  "color_source": "色值来源说明，会渲染到 preview 页脚",
  "metrics": {
    "stack": "预览页 font-family",
    "h1": "24px",
    "r_card": "8px", "r_btn": "8px", "r_inp": "6px",
    "btn_h": "44px", "btn_pad": "0 20px", "btn_fs": "16px", "btn_fw": "500",
    "gap": "12px", "card_pad": "12px",
    "card_extra": "border:1px solid var(--line);",
    "inp_h": "40px", "inp_fs": "16px", "inp_pad": "12px",
    "nav_h": "48px", "tab_h": "50px", "tab_fs": "10px"
  },
  "light": {
    "bg": "...", "surface": "...", "text": "...", "text2": "...", "text3": "...",
    "line": "...", "fill": "...", "fill_hover": "...", "fill_active": "...",
    "primary": "...", "primary_hover": "...", "primary_active": "...",
    "on_primary": "...", "primary_tint": "...", "input_bg": "...",
    "elev1": "...", "elev2": "..."
  },
  "dark": { 同 light 的 17 个键 }
}
```

- `elev1` / `elev2` 没有官方阴影就写 `"none"`。
- `dark` 若官方未公开深色模式：把 `bg`/`surface`/`text` 等按主色推导一套**合理深色值**，并在 `verify` 里明确写「深色模式为推导值，非官方，需人工复核」。

## `preview_samples`（可选）

```json
{
  "cards": [{"title": "...", "text": "...", "foot": "..."}],
  "tabs": ["首页", "发现", "消息", "我的"],
  "tags": ["推荐", "热门"],
  "nav_title": "品牌名",
  "primary_label": "主要操作",
  "secondary_label": "次要操作",
  "ghost_label": "文字按钮",
  "placeholder": "搜索"
}
```

## 铁律

1. **不许编造 hex、字号、圆角、阴影。** 查不到就写 `null`（JSON 里）或字符串 `需人工复核`，并在 `verify` 里列出。
2. **每个值都要么有 `source` URL，要么在 `verify` 里被点名。**
3. 第三方来源（非官方仓库/官网/官方文档）必须在 `verify` 里标明「第三方来源，需人工复核」。
4. 文档面向编码 agent，所有描述必须可执行：给具体数值，不给「比较圆润」这种话。
5. 写完用 `python -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" <file>` 自检 JSON 合法。
