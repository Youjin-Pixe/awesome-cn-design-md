# 小红书 DESIGN.md

> 单一品牌红 + 透明中性色 + 大圆角 + 零阴影：把界面做成用户照片的画框

> 目录：`designs/xiaohongshu/` · 分类：内容与社区

## 1. Visual Theme & Atmosphere

小红书（RED）是 SaaS 控制台的反面。打开 App 你看到的不是「小红书」，而是别人的早餐、酒店沙发、试了三次才买下的口红。整个界面都在努力做一只透明的画框：白色表面、低噪组件、没有阴影栈来争夺注意力。一切都向用户上传的图片让步。

调色板克制到近乎粗暴。近白画布（`#FFFFFF` / `#F5F5F5`）覆盖了每个页面的大部分。中性色不是离散的灰阶，而是**半透明叠加层**（`rgba(48,48,52, 0.05~0.20)`）——同一个填充值，落在白底上是 hover，落在卡片上是分割线，落在按钮上是禁用态。品牌红 `#FF2442` 是系统允许的唯一饱和色，只出现在 tab 指示器、爱心激活态和主 CTA 上。语义色（成功绿、警示橙、信息蓝）作为 token 存在，但在消费流程里几乎看不见——危险态没有独立颜色，直接复用品牌红。

形态是柔和的。卡片圆角 12–16px。按钮一路圆到胶囊（`border-radius: 9999px`）。阴影基本不存在——深度来自间距与圆角，而不是 elevation。标志性布局是双列（移动端）或五列（PC）瀑布流，行与行不对齐——图片高度决定卡片高度，这种错位**就是**真实感。

字体是 PingFang SC，全程中等字重。没有细体展示字，没有全大写拉丁标题。层级紧凑（`H1: 32/600`，正文 `14-16/400`），字距为 `0`，数字使用自定义的 `RED Number` 字体族，让点赞数对齐。文案的语气与视觉一致：第二人称、对话式、绝不企业腔。「你的生活兴趣社区」——是**你的**，不是「该平台」。

**关键词：** 单一品牌红 / 透明叠加中性色 / 大圆角 / 零阴影 / 瀑布流 / 内容优先 / 第二人称

**情绪：** 日常感 / 生活方式 / 杂志感 / 不让人觉得在用软件

**信息密度：** 高。发现页瀑布流是密集的——内容密度就是价值主张。界面本身极安静。

**设计哲学：**

- 从图片开始，而不是从外壳开始。先铺一张大照片或瀑布流，再尽可能安静地围绕它搭建界面。
- 一个强调色：如果你在一屏里用过一次 `#FF2442`，那就够了。
- 透明中性色：需要 hover/禁用/按压时，先伸手去拿 `rgba(48,48,52,.10)`，而不是一个新的灰 hex。
- 可点的东西都是胶囊。如果它看起来像方按钮，那就是错的。
- 在 hover 或弹窗提出要求之前，不加阴影。默认 elevation 是平的。
- 界面是画框，颜色故事由用户上传的图片来讲。

**Key Characteristics:**

- 品牌红 `#FF2442`（token 层）/ `#FF2E4D`（组件层，pixel-replica 专用）——绝不同时出现两个饱和色
- 透明中性色 `rgba(48,48,52, .05/.10/.20)` 替代离散灰阶
- 到处大圆角：卡片 12–16px，按钮全胶囊，底部抽屉仅顶部 16px
- 近乎零阴影——默认 flat
- PingFang SC，仅 400 / 500 / 600 三个字重，无细体展示字
- 内容（用户照片）是颜色来源——界面让步
- 移动端次级操作用底部抽屉，不用居中弹窗
- 语气：第二人称、生活方式、绝不 SaaS 企业腔

## 2. Color Palette & Roles

全部色值采样自 `https://www.xiaohongshu.com/explore` 生产环境的内联 `<style>` 块（`:root, .force-light` 与 `:root[dark], .force-dark` 两组）。

### Primary Brand 品牌主色

小红书线上系统里**同时存在两个红**。它们按**表面**而非情绪分工——选错表面是最常见的生成失误，规则在第 9 章「品牌红消歧」中明确。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Brand Red — Token | `#FF2442` | `--primary` / `--color-red`。设计系统的事实来源。用于强调、激活 tab、爱心、主 CTA。**默认用这个。** | [来源](https://www.xiaohongshu.com/explore) |
| Brand Red — Component | `#FF2E4D` | 硬编码在 `.reds-button-new.primary`、`.active-bar`、描边按钮边框上。比 token 红略粉、略亮（红通道同为 `FF`，绿 `24`→`2E`，蓝 `42`→`4D`）。**仅在像素级复刻现有组件时使用。** | [来源](https://www.xiaohongshu.com/explore) |
| Star Yellow | `#FDBC5F` | 收藏/星标激活图标填充（采样自 `<symbol id="collected">` SVG）。**唯一允许出现黄色的地方。** | [来源](https://www.xiaohongshu.com/explore) |

### Neutrals 表面（透明叠加体系）

中性色不是离散的灰阶，而是同一墨色 `rgb(48,48,52)` 的三档 alpha。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Surface | `#FFFFFF` | `--bg`。卡片、弹窗 | [来源](https://www.xiaohongshu.com/explore) |
| Canvas | `#F5F5F5` | `--bg0`。卡片背后的页面背景 | [来源](https://www.xiaohongshu.com/explore) |
| Subtle | `#FAFAFA` | `--bg0-lighter` / `--color-information-background`。信息背景 | [来源](https://www.xiaohongshu.com/explore) |
| Fill 1 | `rgba(48,48,52,0.05)` | `--fill1`。最浅 hover、分组线 | [来源](https://www.xiaohongshu.com/explore) |
| Fill 2 | `rgba(48,48,52,0.10)` | `--fill2`。hover 表面、禁用按钮背景、「已关注」态 | [来源](https://www.xiaohongshu.com/explore) |
| Fill 3 | `rgba(48,48,52,0.20)` | `--fill3`。按压态 | [来源](https://www.xiaohongshu.com/explore) |
| Separator | `rgba(0,0,0,0.08)` | `--separator`。发丝边框 | [来源](https://www.xiaohongshu.com/explore) |
| Separator Strong | `rgba(0,0,0,0.20)` | `--separator2`。强分隔 | [来源](https://www.xiaohongshu.com/explore) |
| Opaque Separator | `#EAEAEA` | `--opaque-separator`。需要真实实色边框时使用 | [来源](https://www.xiaohongshu.com/explore) |

### Text 文字（软黑，绝不用纯黑）

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Title / Primary | `rgba(0,0,0,0.80)` | `--title`。标题。软黑，绝不是纯黑 | [来源](https://www.xiaohongshu.com/explore) |
| Paragraph / Secondary | `rgba(0,0,0,0.62)` | `--paragraph`。正文、次要文字 | [来源](https://www.xiaohongshu.com/explore) |
| Description | `rgba(0,0,0,0.45)` | `--description`。辅助说明 | [来源](https://www.xiaohongshu.com/explore) |
| Disabled / Placeholder | `rgba(0,0,0,0.27)` | `--disabled` / `--placeholder` | [来源](https://www.xiaohongshu.com/explore) |

### Semantic 语义色（仅 token 层，消费流程中几乎不可见）

**危险态没有独立 token**——danger 直接复用 `--primary`（品牌红）。这意味着生成的「删除账号」按钮和「关注」按钮在默认情况下视觉完全相同。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Success | `#02B940` | `--success`。背景变体 `#EAF8EF`（`--success2`） | [来源](https://www.xiaohongshu.com/explore) |
| Warning | `#FF7D03` | `--warning`。背景变体 `#FFF2E6`（`--warning2`） | [来源](https://www.xiaohongshu.com/explore) |
| Info | `#3D8AF5` | `--info` / `--color-blue`。消费流程中几乎从不出现 | [来源](https://www.xiaohongshu.com/explore) |
| Link | `#133667` | `--link`。深海军蓝，不是典型的链接蓝。实践中强调用品牌红代替 | [来源](https://www.xiaohongshu.com/explore) |
| Danger / Error | `复用 #FF2442` | 无独立 token——danger 复用 `--primary`。当差异重要时，用描边样式 + 品牌红文字或前置破坏性图标来区分 | [来源](https://www.xiaohongshu.com/explore) |

### Functional Gradients 功能渐变（系统里仅允许的渐变）

**品牌红本身永不渐变。** 系统中唯一的渐变是功能性的。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| Search Hotspot Hint | `linear-gradient(90deg, #FF2543 0%, #FF5225 100%)` | `--search-hotspot-hint`。仅用于热搜角标 | [来源](https://www.xiaohongshu.com/explore) |
| Video Player Mask | `linear-gradient(180deg, rgba(0,0,0,0.25), rgba(0,0,0,0) 50%, rgba(0,0,0,0.75))` | `--mask-video-player-mask`。视频瓦片上下渐变遮罩 | [来源](https://www.xiaohongshu.com/explore) |

### 深色模式（Dark Mode）

深色模式跟随 `prefers-color-scheme: dark` 并支持手动覆盖；源码同时尊重 `:root[dark]` 属性与 `.force-dark` 类。深色表面是带紫倾向的近黑，不是纯 `#000`。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| Surface | `#FFFFFF` | `#19191E` | [来源](https://www.xiaohongshu.com/explore) |
| Canvas | `#F5F5F5` | `#0E0E11` | [来源](https://www.xiaohongshu.com/explore) |
| Title | `rgba(0,0,0,0.80)` | `rgba(255,255,255,0.84)` | [来源](https://www.xiaohongshu.com/explore) |
| Paragraph | `rgba(0,0,0,0.62)` | `rgba(255,255,255,0.56)` | [来源](https://www.xiaohongshu.com/explore) |
| Brand Primary | `#FF2442` | `#FF2E4D` | [来源](https://www.xiaohongshu.com/explore) |
| Separator | `rgba(0,0,0,0.08)` | `rgba(255,255,255,0.07)` | [来源](https://www.xiaohongshu.com/explore) |

## 3. Typography Rules

### 字体族

```css
font-family: -apple-system, 'Helvetica Neue', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft Yahei', Arial, sans-serif;
```

数字专用字体族：

```css
font-family: 'RED Number', PingFang SC, -apple-system, 'Helvetica Neue', Arial, sans-serif;
```

每个 `--Typography-FontFamily-*` 变量都解析为 `PingFang SC`，**没有独立的展示字体**。移动 App 内嵌方正悠黑（FZ YouHei），用户可回退到系统 PingFang SC / Noto Sans CJK SC。数字使用自定义 `RED Number` 族（Regular 400 / Medium 500 / Bold 700），用于点赞数、粉丝数、统计展示，解决 PingFang 非等宽数字的对齐问题。**`RED Number` 必须写在字体栈里，不能单独引用**——终端用户没装它，脱离 fallback 链会静默回退到系统字体并破坏数字对齐。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| --h1 | 32px | 600 | 40px (125%) | 页面主标题 | [来源](https://www.xiaohongshu.com/) |
| --h2 | 24px | 600 | 32px (133%) | 区块标题 | [来源](https://www.xiaohongshu.com/) |
| --h3 | 20px | 600 | 28px (140%) | 卡片标题 | [来源](https://www.xiaohongshu.com/) |
| --t1 | 18px | 600 | 26px (144%) | 强标签 | [来源](https://www.xiaohongshu.com/) |
| --t2 | 16px | 500 | 24px (150%) | 中等标签 | [来源](https://www.xiaohongshu.com/) |
| --t3 | 14px | 500 | 20px (143%) | 次级标签 | [来源](https://www.xiaohongshu.com/) |
| --b1 | 16px | 400 | 24px (150%) | 大正文 | [来源](https://www.xiaohongshu.com/) |
| --b1-loose | 16px | 400 | 26px (162%) | 长文正文 | [来源](https://www.xiaohongshu.com/) |
| --b2 | 14px | 400 | 20px (143%) | 标准正文 | [来源](https://www.xiaohongshu.com/) |
| --b2-loose | 14px | 400 | 22px (157%) | 长文标准正文 | [来源](https://www.xiaohongshu.com/) |
| --c1 | 13px | 400 | 20px (154%) | 说明文字 | [来源](https://www.xiaohongshu.com/) |
| --c2 | 12px | 400 | 18px (150%) | 小说明文字 | [来源](https://www.xiaohongshu.com/) |
| --c3 | 10px | 400 | 14px (140%) | 角标 / 最小档 | [来源](https://www.xiaohongshu.com/) |

### 排版原则

- **紧凑的标题阶梯。** 最大展示字号是 32/600——没有 48px / 64px 的英雄字号。密度胜过视觉跳跃。
- **只有三个字重：** 400（Regular）、500（Medium）、600（Semibold）。700 专属于 `--number-emphasized-font-weight`。没有细体。
- **字距为零。** 每个 `--Typography-Spacing-*` token 都是 `0`。组件级覆盖（cookie banner、分类标题）手工调到 `-0.3px`–`-0.64px`，但基础 token 是平的。
- **软黑，不是纯黑。** 标题文字是 `rgba(0,0,0,0.80)`。正文和标题从不使用纯 `#000`。
- **专用数字字体。** 计数、统计、关注数一律使用 `RED Number` 以实现等宽对齐。
- `*-emphasized` 变体（如 `--c1-emphasized`）把同字号提到 500 字重。

## 4. Component Stylings

### 按钮 Button

| 状态 | 表现 |
|---|---|
| primary default | 背景 `#FF2442`（pixel-replica 时 `#FF2E4D`），文字 `#FFFFFF` / 500 / 14px，胶囊圆角 `9999px`，padding `8px 20px`（小）/ `12px 32px`（大），无阴影 |
| secondary (filled) default | 背景 `rgba(48,48,52,0.10)`（`--fill2`）软灰，文字 `rgba(0,0,0,0.80)`（`--title`），同样胶囊圆角 |
| secondary (outlined) default | 背景 `#FFFFFF`，边框 `1px solid #FF2E4D`，文字 `#FF2E4D`，胶囊圆角。用于个人卡片上未关注态的关注 CTA |
| icon button | 纯图标 24px 叠计数 12px `rgba(0,0,0,0.45)`，无底板。激活态：图标翻成 `#FF2442`（爱心）或 `#FDBC5F`（星标），计数文字同色 |
| hover / pressed | 系统未公开声明按钮的 hover/pressed 色值。填充态按钮按相邻 token 推断为 `--fill2`（hover）→ `--fill3`（pressed），**需人工复核** |

```css
.reds-btn-primary{
  background:#FF2442; color:#fff;
  font-size:14px; font-weight:500;
  border-radius:9999px; border:0;
  padding:8px 20px;      /* large: 12px 32px */
  box-shadow:none;
}
.reds-btn-secondary{
  background:rgba(48,48,52,.10); color:rgba(0,0,0,.80);
  border-radius:9999px; border:0;
}
.reds-btn-outlined{
  background:#fff; color:#FF2E4D;
  border:1px solid #FF2E4D; border-radius:9999px;
}
```

**HTML 结构：**

```html
<div class="reds-btn-area" role="group" aria-label="笔记操作">
  <button type="button" class="reds-btn reds-btn_primary" aria-label="关注作者">
    + 关注
  </button>
  <button type="button" class="reds-btn reds-btn_secondary" aria-label="稍后再看">
    稍后再看
  </button>
  <button type="button" class="reds-btn reds-btn_outlined" aria-label="关注作者">
    关注
  </button>
  <button type="button" class="reds-btn reds-btn_primary reds-btn_loading"
          aria-busy="true" aria-live="polite">
    <span class="reds-spinner" aria-hidden="true"></span>
    <span class="reds-btn__label">正在发布</span>
  </button>
  <button type="button" class="reds-btn reds-btn_primary reds-btn_disabled"
          disabled aria-disabled="true">
    内容审核中
  </button>
  <button type="button" class="reds-icon-btn" aria-label="点赞 1.2 万" aria-pressed="true">
    <span class="reds-icon reds-icon_like" aria-hidden="true"></span>
    <span class="reds-icon-btn__count">1.2 万</span>
  </button>
</div>
```

**React：**

```jsx
const redsBtnCss = `
.reds-btn{
  display:inline-flex; align-items:center; justify-content:center;
  height:36px; padding:8px 20px; border:0;
  border-radius:var(--radius-pill);           /* 9999px 胶囊 */
  font-size:14px; font-weight:500; line-height:1;
  box-shadow:none;
  transition:background-color .15s linear;
}
.reds-btn_primary{ background:var(--primary); color:var(--on-primary); }
.reds-btn_secondary{ background:var(--fill2); color:var(--title); }
.reds-btn_outlined{
  background:var(--bg); color:var(--primary-component);
  border:1px solid var(--primary-component);
}
.reds-btn_primary:hover{ background:var(--primary-component); }
.reds-btn_secondary:hover{ background:var(--fill3); }
.reds-btn_disabled{ background:var(--fill2); color:var(--disabled); cursor:not-allowed; }
.reds-btn_loading{ pointer-events:none; opacity:.72; }
.reds-spinner{
  width:14px; height:14px; margin-right:6px; border-radius:50%;
  border:2px solid var(--separator2); border-top-color:var(--on-primary);
}
`;

export function RedsButton({
  variant = 'primary', loading = false, disabled = false,
  children, onClick, ...rest
}) {
  const cls = [
    'reds-btn',
    `reds-btn_${variant}`,
    loading && 'reds-btn_loading',
    disabled && 'reds-btn_disabled',
  ].filter(Boolean).join(' ');

  return (
    <>
      <style>{redsBtnCss}</style>
      <button
        type="button"
        className={cls}
        disabled={disabled || loading}
        aria-busy={loading || undefined}
        aria-disabled={disabled || undefined}
        onClick={disabled || loading ? undefined : onClick}
        {...rest}
      >
        {loading && <span className="reds-spinner" aria-hidden="true" />}
        <span className="reds-btn__label">{children}</span>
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
    class="reds-btn"
    :class="[
      `reds-btn_${variant}`,
      loading && 'reds-btn_loading',
      disabled && 'reds-btn_disabled'
    ]"
    :disabled="disabled || loading"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    @click="onClick"
  >
    <span v-if="loading" class="reds-spinner" aria-hidden="true"></span>
    <span class="reds-btn__label"><slot>关注</slot></span>
  </button>
</template>

<style scoped>
.reds-btn{
  display:inline-flex; align-items:center; justify-content:center;
  height:36px; padding:8px 20px; border:0;
  border-radius:var(--radius-pill);
  font-size:14px; font-weight:500; line-height:1; box-shadow:none;
}
.reds-btn_primary{ background:var(--primary); color:var(--on-primary); }
.reds-btn_secondary{ background:var(--fill2); color:var(--title); }
.reds-btn_outlined{
  background:var(--bg); color:var(--primary-component);
  border:1px solid var(--primary-component);
}
.reds-btn_primary:hover{ background:var(--primary-component); }
.reds-btn_secondary:hover{ background:var(--fill3); }
.reds-btn_disabled{ background:var(--fill2); color:var(--disabled); cursor:not-allowed; }
.reds-btn_loading{ pointer-events:none; opacity:.72; }
</style>
```

- **可点的东西都是胶囊。** 如果它看起来像方按钮，那就是错的。
- 图标按钮没有底板：24px 图标 + 12px 计数上下堆叠。

### 关注按钮 Follow Button（三态，最高辨识度组件）

| 状态 | 表现 |
|---|---|
| 未关注 | 背景 `#FF2442`，标签 `+ 关注`，文字白色，胶囊 |
| 已关注 | 背景 `rgba(48,48,52,0.10)`，标签 `已关注`，文字 `rgba(0,0,0,0.45)`，胶囊 |
| 互相关注 | 背景 `rgba(48,48,52,0.10)`，标签 `互相关注`，文字 `rgba(0,0,0,0.62)`，胶囊 |

```css
/* 未关注 */
.follow-idle{ background:#FF2442; color:#fff; border-radius:9999px; padding:8px 20px; font-size:14px; font-weight:500; }
/* 已关注 */
.follow-done{ background:rgba(48,48,52,.10); color:rgba(0,0,0,.45); border-radius:9999px; padding:8px 20px; }
/* 互相关注 */
.follow-mutual{ background:rgba(48,48,52,.10); color:rgba(0,0,0,.62); border-radius:9999px; padding:8px 20px; }
```

**HTML 结构：**

```html
<div class="reds-follow" role="group" aria-label="关注状态">
  <button type="button" class="reds-follow__btn reds-follow__btn--idle"
          aria-label="关注 @周末在家做饭">
    + 关注
  </button>
  <button type="button" class="reds-follow__btn reds-follow__btn--done"
          aria-pressed="true" aria-label="已关注 @周末在家做饭，点击取消">
    已关注
  </button>
  <button type="button" class="reds-follow__btn reds-follow__btn--mutual"
          aria-pressed="true" aria-label="与 @周末在家做饭 互相关注">
    互相关注
  </button>
  <button type="button" class="reds-follow__btn reds-follow__btn--idle"
          disabled aria-disabled="true" aria-label="关注不可用">
    关注
  </button>
</div>
```

**React：**

```jsx
const redsFollowCss = `
.reds-follow__btn{
  border:0; border-radius:var(--radius-pill);
  padding:8px 20px; font-size:14px; font-weight:500; line-height:1;
  box-shadow:none; height:36px;
}
.reds-follow__btn--idle{ background:var(--primary); color:var(--on-primary); }
.reds-follow__btn--done{ background:var(--fill2); color:var(--description); }
.reds-follow__btn--mutual{ background:var(--fill2); color:var(--paragraph); }
.reds-follow__btn:disabled{
  background:var(--fill2); color:var(--disabled); cursor:not-allowed;
}
.reds-follow__btn--loading{ pointer-events:none; opacity:.72; }
`;

const LABEL = { idle: '+ 关注', done: '已关注', mutual: '互相关注' };

export function RedsFollowButton({
  status = 'idle', loading = false, disabled = false, onToggle, ...rest
}) {
  const cls = [
    'reds-follow__btn',
    `reds-follow__btn--${status}`,
    loading && 'reds-follow__btn--loading',
  ].filter(Boolean).join(' ');

  return (
    <>
      <style>{redsFollowCss}</style>
      <button
        type="button"
        className={cls}
        disabled={disabled || loading}
        aria-pressed={status !== 'idle'}
        aria-busy={loading || undefined}
        aria-disabled={disabled || undefined}
        onClick={disabled || loading ? undefined : onToggle}
        {...rest}
      >
        {loading ? '处理中' : LABEL[status]}
      </button>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  status: { type: String, default: 'idle' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['toggle'])
const LABEL = { idle: '+ 关注', done: '已关注', mutual: '互相关注' }
function onToggle (e) {
  if (props.disabled || props.loading) return
  emit('toggle', e)
}
</script>

<template>
  <button
    type="button"
    class="reds-follow__btn"
    :class="[
      `reds-follow__btn--${status}`,
      loading && 'reds-follow__btn--loading'
    ]"
    :disabled="disabled || loading"
    :aria-pressed="status !== 'idle'"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    @click="onToggle"
  >
    {{ loading ? '处理中' : LABEL[status] }}
  </button>
</template>

<style scoped>
.reds-follow__btn{
  border:0; border-radius:var(--radius-pill);
  padding:8px 20px; font-size:14px; font-weight:500; line-height:1;
  box-shadow:none; height:36px;
}
.reds-follow__btn--idle{ background:var(--primary); color:var(--on-primary); }
.reds-follow__btn--done{ background:var(--fill2); color:var(--description); }
.reds-follow__btn--mutual{ background:var(--fill2); color:var(--paragraph); }
.reds-follow__btn:disabled{
  background:var(--fill2); color:var(--disabled); cursor:not-allowed;
}
.reds-follow__btn--loading{ pointer-events:none; opacity:.72; }
</style>
```

- 信息流卡片变体：`6px 14px` padding + 12px 文字。
- 个人主页变体：`8px 20px` padding + 14px 文字。

### 卡片 Card（信息流 / 笔记卡片）

| 状态 | 表现 |
|---|---|
| default | 白色卡片坐在 `#F5F5F5` 画布上——分隔来自画布色，不是 elevation。圆角 12px（大型特性卡片 16px） |
| PC hover | 轻微 `translateY(-2px)` 加极淡阴影 `0 4px 12px rgba(0,0,0,0.08)` |
| mobile | 无 hover 态 |

```css
.note-card{
  background:#fff; border-radius:12px; box-shadow:none;
}
.note-card__img{ display:block; width:100%; border-radius:12px 12px 0 0; }
.note-card__title{ padding:12px; font-size:14px; line-height:20px; color:rgba(0,0,0,.80); }
.note-card__foot{ display:flex; align-items:center; gap:8px; padding:0 12px 12px; font-size:12px; color:rgba(0,0,0,.45); }
.note-card:hover{ transform:translateY(-2px); box-shadow:0 4px 12px rgba(0,0,0,.08); }  /* PC only */
```

**HTML 结构：**

```html
<article class="reds-note-card" aria-labelledby="reds-note-1">
  <a href="/note/1" class="reds-note-card__cover" aria-label="笔记封面：周末在家做的早餐">
    <img class="reds-note-card__img" src="/img/breakfast.jpg" alt="一桌中式早餐，豆浆与煎蛋" />
  </a>
  <h3 id="reds-note-1" class="reds-note-card__title">
    周末在家做的早餐，十分钟搞定一桌
  </h3>
  <footer class="reds-note-card__foot">
    <img class="reds-avatar" src="/img/a.jpg" alt="" aria-hidden="true" />
    <span class="reds-note-card__author">周末在家做饭</span>
    <button type="button" class="reds-icon-btn" aria-label="点赞 1.2 万" aria-pressed="false">
      <span class="reds-icon reds-icon_like" aria-hidden="true"></span>
      <span class="reds-icon-btn__count">1.2 万</span>
    </button>
  </footer>
</article>
```

**React：**

```jsx
const redsCardCss = `
.reds-note-card{
  background:var(--bg);                 /* #FFFFFF 坐在 #F5F5F5 画布上 */
  border-radius:var(--radius-card);     /* 12px */
  box-shadow:none;                      /* 默认 flat */
  overflow:hidden;
}
.reds-note-card__img{
  display:block; width:100%;
  border-radius:var(--radius-card) var(--radius-card) 0 0;
}
.reds-note-card__title{
  margin:0; padding:12px;
  font-size:14px; line-height:20px; color:var(--title);
  display:-webkit-box; -webkit-line-clamp:2; overflow:hidden;
}
.reds-note-card__foot{
  display:flex; align-items:center; gap:8px;
  padding:0 12px 12px; font-size:12px; color:var(--description);
}
.reds-note-card__count{ font-family:var(--font-number); }
.reds-note-card:hover{
  transform:translateY(-2px);
  box-shadow:var(--elev-subtle);        /* 仅浅色模式，PC only */
}
`;

export function RedsNoteCard({
  title = '周末在家做的早餐', author = '周末在家做饭',
  likes = '1.2 万', ratio = '3 / 4', liked = false,
  loading = false, disabled = false, onLike, ...rest
}) {
  return (
    <>
      <style>{redsCardCss}</style>
      <article
        className="reds-note-card"
        aria-busy={loading || undefined}
        aria-disabled={disabled || undefined}
        {...rest}
      >
        <div style={{ aspectRatio: ratio }} className="reds-note-card__cover" />
        <h3 className="reds-note-card__title">{title}</h3>
        <footer className="reds-note-card__foot">
          <span>{author}</span>
          <button
            type="button"
            className="reds-icon-btn"
            aria-pressed={liked}
            disabled={disabled || loading}
            onClick={disabled || loading ? undefined : onLike}
          >
            <span className="reds-note-card__count">{likes}</span>
          </button>
        </footer>
      </article>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  title: { type: String, default: '周末在家做的早餐' },
  author: { type: String, default: '周末在家做饭' },
  likes: { type: String, default: '1.2 万' },
  ratio: { type: String, default: '3 / 4' },
  liked: { type: Boolean, default: false },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['like'])
function onLike (e) {
  if (props.disabled || props.loading) return
  emit('like', e)
}
</script>

<template>
  <article
    class="reds-note-card"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
  >
    <div class="reds-note-card__cover" :style="{ aspectRatio: ratio }"></div>
    <h3 class="reds-note-card__title">{{ title }}</h3>
    <footer class="reds-note-card__foot">
      <span>{{ author }}</span>
      <button
        type="button"
        class="reds-icon-btn"
        :aria-pressed="liked"
        :disabled="disabled || loading"
        @click="onLike"
      >
        <span class="reds-note-card__count">{{ likes }}</span>
      </button>
    </footer>
  </article>
</template>

<style scoped>
.reds-note-card{
  background:var(--bg);
  border-radius:var(--radius-card);
  box-shadow:none; overflow:hidden;
}
.reds-note-card__cover{ width:100%; background:var(--bg0); }
.reds-note-card__title{
  margin:0; padding:12px;
  font-size:14px; line-height:20px; color:var(--title);
  display:-webkit-box; -webkit-line-clamp:2; overflow:hidden;
}
.reds-note-card__foot{
  display:flex; align-items:center; gap:8px;
  padding:0 12px 12px; font-size:12px; color:var(--description);
}
.reds-note-card__count{ font-family:var(--font-number); }
.reds-note-card:hover{
  transform:translateY(-2px); box-shadow:var(--elev-subtle);
}
</style>
```

- 结构：图片顶到卡片上边缘 → 标题（1–2 行，12px padding）→ 底部（32px 圆形头像 + 昵称 + 爱心 + 计数）。
- 图片只裁切顶部两角；底部两角是直角，因为图片填满了图片区域。
- **卡片内图片上方没有纵向 padding**——图片紧贴卡片顶部。

### 输入框 / 搜索 Input

| 状态 | 表现 |
|---|---|
| default | 背景 `#F5F5F5`，无边框（聚焦时可能加 `1px solid` 的 `--separator`），胶囊圆角（或更高的字段用 20px），高 36–40px，前置放大镜图标 |
| focus | 可能加 `1px solid var(--separator)`。具体 focus 表现未在采样中确认，**需人工复核** |

```css
.reds-search{
  background:#F5F5F5; border:none;
  border-radius:9999px; height:36px;
  padding:8px 16px; font-size:14px;
  color:rgba(0,0,0,.80);
}
.reds-search::placeholder{ color:rgba(0,0,0,.27); }
```

**HTML 结构：**

```html
<form class="reds-search" role="search" aria-label="搜索笔记">
  <label class="reds-search__label" for="reds-search-input">搜索笔记、商品、用户</label>
  <span class="reds-search__icon" aria-hidden="true"></span>
  <input
    id="reds-search-input"
    class="reds-search__input"
    type="search"
    name="q"
    placeholder="搜索笔记、商品、用户"
    autocomplete="off"
    aria-describedby="reds-search-hint"
  />
  <span id="reds-search-hint" class="reds-search__hint">大家都在搜：周末早餐</span>
  <button type="submit" class="reds-search__submit" aria-label="搜索">搜索</button>
</form>
```

- 搜索输入框是胶囊形，高 36–40px。
- 热搜角标使用唯一允许的功能渐变 `linear-gradient(90deg,#FF2543,#FF5225)`。

### 标签页 Tabs / Segmented Control

| 状态 | 表现 |
|---|---|
| active | 文字色变为 `rgba(0,0,0,0.80)`、字重提到 600；下划线用 `#FF2E4D`，宽度与文字宽度一致 |
| inactive | 文字 `rgba(0,0,0,0.45)`，字重 400 |

```css
.reds-tab{ font-size:14px; font-weight:400; color:rgba(0,0,0,.45); padding-bottom:8px; position:relative; }
.reds-tab.is-active{ color:rgba(0,0,0,.80); font-weight:600; }
.reds-tab.is-active::after{
  content:''; position:absolute; left:0; right:0; bottom:0;
  height:2px; background:#FF2E4D;
}
```

**HTML 结构：**

```html
<div class="reds-tabs" role="tablist" aria-label="发现页频道">
  <button type="button" class="reds-tab is-active" role="tab"
          id="reds-tab-explore" aria-selected="true" aria-controls="reds-panel-explore">
    发现
  </button>
  <button type="button" class="reds-tab" role="tab"
          id="reds-tab-follow" aria-selected="false" aria-controls="reds-panel-follow"
          tabindex="-1">
    关注
  </button>
  <button type="button" class="reds-tab" role="tab"
          id="reds-tab-nearby" aria-selected="false" aria-controls="reds-panel-nearby"
          tabindex="-1">
    附近
  </button>
</div>
<div id="reds-panel-explore" role="tabpanel" aria-labelledby="reds-tab-explore">
  <p class="reds-tabs__panel-text">你刚划过的东西，都在这里</p>
</div>
```

- **纯文字 tab + 2px 下划线**——绝不用胶囊背景，绝不用彩色 chip。
- tab 间距约 40px。

### 标签与角标 Tags / Badges

| 状态 | 表现 |
|---|---|
| tag default | 胶囊矩形，`padding: 4px 12px`，`font-size: 12px`，背景 `rgba(48,48,52,0.10)` + 文字 `rgba(0,0,0,0.62)` |
| tag trending | 背景 `#FF2442` + 白色文字 |
| numeric badge | 背景 `#FF2442` + 白色数字，最小 16×16，胶囊 |
| red dot | 8px 直径，相对图标角偏移 `-4px / -4px` |
| HOT marker | 小胶囊，`#FF6B35` 或品牌红，10px 白色文字 |

```css
.reds-tag{ padding:4px 12px; border-radius:9999px; font-size:12px; background:rgba(48,48,52,.10); color:rgba(0,0,0,.62); }
.reds-tag--hot{ background:#FF2442; color:#fff; }
.reds-badge{ min-width:16px; height:16px; border-radius:9999px; background:#FF2442; color:#fff; font-size:10px; }
.reds-dot{ width:8px; height:8px; border-radius:50%; background:#FF2442; }
```

**HTML 结构：**

```html
<ul class="reds-tag-list" aria-label="笔记话题">
  <li class="reds-tag">穿搭</li>
  <li class="reds-tag">美食</li>
  <li class="reds-tag reds-tag--hot">热</li>
</ul>
<div class="reds-badge-demo" aria-label="角标示例">
  <span class="reds-badge" role="status" aria-label="有 12 条新消息">12</span>
  <span class="reds-dot" role="status" aria-label="有新消息"></span>
  <span class="reds-hot">HOT</span>
</div>
```

### 头像 Avatar

| 状态 | 表现 |
|---|---|
| default | 始终圆形（`border-radius: 50%`），无白色描边 |
| feed size | 28–32px |
| profile hero size | 80–96px |
| 认证角标 | 位于右下角，尺寸约为头像直径的 25–30%；红 V（创作者）/ 蓝 V（企业） |

```css
.reds-avatar{ border-radius:50%; width:32px; height:32px; }
.reds-avatar--hero{ width:88px; height:88px; }
.reds-avatar__badge{ width:26%; height:26%; right:0; bottom:0; }
```

**HTML 结构：**

```html
<div class="reds-avatar-row" aria-label="作者信息">
  <img class="reds-avatar" src="/img/a.jpg" alt="周末在家做饭的头像" width="32" height="32" />
  <span class="reds-avatar__name">周末在家做饭</span>
</div>
<div class="reds-profile-head">
  <img class="reds-avatar reds-avatar--hero" src="/img/a.jpg"
       alt="周末在家做饭的头像" width="88" height="88" />
  <span class="reds-avatar__badge" aria-label="创作者认证"></span>
  <h2 class="reds-profile-head__name">周末在家做饭</h2>
  <p class="reds-profile-head__bio">每周更新两次，都很简单</p>
</div>
```

### 底部抽屉 Bottom Sheet（移动端，替代大多数弹窗）

| 状态 | 表现 |
|---|---|
| default | 从屏幕底部滑出，覆盖在 `rgba(0,0,0,0.5)` 蒙层上；**仅顶部圆角 `16px 16px 0 0`** |
| drag handle | `4px × 36px`，色 `#E0E0E0`，居中，距顶边约 6px |
| dismiss | 下拉超过阈值，或点击蒙层 |

```css
.reds-sheet{
  background:#fff; border-radius:16px 16px 0 0;
  box-shadow:none;            /* 抽屉完全没有阴影，蒙层提供分隔 */
}
.reds-sheet__handle{ width:36px; height:4px; border-radius:2px; background:#E0E0E0; margin:6px auto 0; }
.reds-scrim{ background:rgba(0,0,0,.5); }
```

**HTML 结构：**

```html
<div class="reds-scrim" aria-hidden="true"></div>
<div class="reds-sheet" role="dialog" aria-modal="true" aria-labelledby="reds-sheet-title">
  <span class="reds-sheet__handle" aria-hidden="true"></span>
  <h2 id="reds-sheet-title" class="reds-sheet__title">分享到</h2>
  <ul class="reds-sheet__list" role="list">
    <li><button type="button" class="reds-sheet__item">微信好友</button></li>
    <li><button type="button" class="reds-sheet__item">复制链接</button></li>
    <li><button type="button" class="reds-sheet__item">举报这篇笔记</button></li>
  </ul>
  <button type="button" class="reds-sheet__cancel" aria-label="关闭抽屉">取消</button>
</div>
```

- 用于：分享、举报、更多操作、评论撰写——移动端上几乎所有在 PC 上会是弹窗的东西。

### PC 弹窗 Modal

| 状态 | 表现 |
|---|---|
| default | 居中，白色背景，12px 圆角，轻阴影 `0 8px 32px rgba(0,0,0,0.12)`——这是阴影唯一显眼的地方 |

```css
.reds-modal{ background:#fff; border-radius:12px; box-shadow:0 8px 32px rgba(0,0,0,.12); }
```

**HTML 结构：**

```html
<div class="reds-scrim" aria-hidden="true"></div>
<div class="reds-modal" role="dialog" aria-modal="true" aria-labelledby="reds-modal-title">
  <h2 id="reds-modal-title" class="reds-modal__title">删除这篇笔记？</h2>
  <p class="reds-modal__body">删除后无法恢复，你的点赞和收藏也会一起消失。</p>
  <div class="reds-modal__actions" role="group" aria-label="确认操作">
    <button type="button" class="reds-btn reds-btn_secondary">再想想</button>
    <button type="button" class="reds-btn reds-btn_primary">删除</button>
  </div>
</div>
```

### 宿主环境规范

小红书是**Web 优先被采样**的产品：`https://www.xiaohongshu.com/explore` 生产环境的内联 `<style>` 块是本 spec 全部 token 的来源，瀑布流列数、图片比例、抽屉与拖拽柄尺寸都在同一批采样中可核实。移动端 App 的布局数值（列宽百分比、行间距、rpx 边距）来自同一份来源文档的观察，标注为**需人工复核**。

#### 小红书 Web 瀑布流（官方可核实）

发现页瀑布流用 JavaScript 定位（`translate3d` + ResizeObserver）实现，不是 CSS Grid——图片加载完成前卡片高度未知。列数随视口宽度折叠，**列间距全程恒为 10px**。

| 项 | 值 | 说明 |
|---|---|---|
| ≥ 960px | `5 列` | 完整瀑布流，侧栏可见；Desktop 断点 |
| 690 – 960px | `4 列` | Small Desktop，标准阅读宽度 |
| 500 – 690px | `3 列` | Tablet，padding 放宽，触控目标保持 44px 以上 |
| < 500px | `2 列` | Mobile，App 式密度，贴边瀑布流 |
| 列间距 | `10px（恒定）` | 5 → 4 → 3 → 2 列全程保持 10px，不随断点变化 |
| 行间距 | `需人工复核` | 来源文档只明确给出列间距恒 10px；PC 行间距具体数值**需人工复核** |
| 卡片对齐 | `刻意不对齐` | 图片高度决定卡片高度，跨列可变高度就是真实感；不要把卡片钉到同一高度 |
| 移动端列宽 | `约视口宽度的 48.2%` | 双列布局，每列约 48.2%；行间距约 7px，外侧边距每侧 `12rpx`（375px 下约 6px） |
| 卡片圆角 | `12px（大型特性卡片 16px）` | 白色卡片坐在 `#F5F5F5` 画布上，分隔来自画布色而不是 elevation |
| 卡片图片裁切 | `仅上方两角` | 图片只裁切顶部两角，底部两角是直角，因为图片填满了图片区域；卡片内图片上方无纵向 padding |

```css
/* 瀑布流：列数随断点折叠，列间距恒 10px */
.reds-feed{
  column-gap:10px;
  background:var(--bg0);            /* #F5F5F5 画布 */
}
@media (min-width:960px){ .reds-feed{ column-count:5; } }
@media (min-width:690px) and (max-width:959px){ .reds-feed{ column-count:4; } }
@media (min-width:500px) and (max-width:689px){ .reds-feed{ column-count:3; } }
@media (max-width:499px){ .reds-feed{ column-count:2; } }

.reds-note-card{
  break-inside:avoid;
  margin-bottom:10px;
  background:var(--bg);              /* #FFFFFF */
  border-radius:12px;
  box-shadow:none;
}
.reds-note-card__img{
  display:block; width:100%;
  border-radius:12px 12px 0 0;
}
```

- 列间距 10px 是**跨断点恒定值**，不要按断点放大成 12px / 16px。
- 移动端列宽约 48.2%、行间距约 7px、外侧 `12rpx`——这些属于移动端观察值，**需人工复核**。
- 生产环境用 JS 定位瀑布流（`translate3d` + ResizeObserver），CSS `column-count` 只是等价近似；真实实现要考虑慢图加载时的布局抖动。
- 卡片高度必须可变。3:4 的图旁边放 4:5 的图就是这个感觉——不要把两者补到同高。

#### 图片比例与笔记详情（官方可核实）

图片比例在**上传时确定**，不是渲染时裁切。详情页 PC 为双栏。

| 项 | 值 | 说明 |
|---|---|---|
| 竖图 | `3:4` | 笔记图片的三种官方比例之一，上传时确定 |
| 方图 | `1:1` | 同上 |
| 横图 | `4:3` | 同上 |
| 详情页总宽 | `约 1100px` | PC 双栏布局总宽 |
| 详情页左栏 | `约 500px` | 图片轮播 |
| 详情页右栏 | `约 500px` | 元数据 + 评论，评论区独立滚动 |
| 个人主页横幅 | `16:9` | 顶部横幅图；圆形头像（80–96px）压住横幅/内容边缘，无白色描边 |
| 头像尺寸 | `28–32px（信息流）/ 80–96px（主页）` | 始终圆形 `border-radius: 50%` |
| 认证角标 | `头像直径的 25–30%` | 位于右下角；红 V（创作者）/ 蓝 V（企业） |
| 控制台（B2B） | `200–240px 侧栏 + 约 1000–1100px 内容区` | 创作者/广告控制台；约 768px 以下侧栏塌成汉堡抽屉，统计卡片行折成 2-up |

```css
/* 图片比例由上传决定，用 aspect-ratio 预留占位避免布局抖动 */
.reds-cover{ width:100%; background:var(--bg0); }
.reds-cover--portrait{ aspect-ratio:3/4; }
.reds-cover--square{ aspect-ratio:1/1; }
.reds-cover--landscape{ aspect-ratio:4/3; }

/* 详情页 PC 双栏 */
.reds-detail{
  display:flex; gap:0; max-width:1100px; margin:0 auto;
  background:var(--bg);
}
.reds-detail__media{ width:500px; flex:none; }
.reds-detail__meta{ width:500px; flex:none; overflow-y:auto; }
@media (max-width:768px){
  .reds-detail{ flex-direction:column; }
  .reds-detail__media,
  .reds-detail__meta{ width:100%; }
}
```

- 图片比例是**数据属性**（上传时确定），不是 CSS 裁切参数——渲染层只负责按比例预留空间。
- 详情页在移动端塌成单列堆叠：图片轮播在上，正文 + 评论在下。
- 个人主页统计行在移动端仍保持 3 列横排；tab 条保持横向并可溢出滚动。
- 控制台侧栏宽度 200–240px，统计卡片**不加左边框彩色强调条**（那是 SaaS / dashboard 的特征）。

#### 底部抽屉与触控（官方可核实）

移动端上几乎所有在 PC 会是弹窗的东西都用底部抽屉。抽屉**完全没有阴影**——蒙层提供分隔。

| 项 | 值 | 说明 |
|---|---|---|
| 抽屉圆角 | `16px 16px 0 0` | **仅顶部圆角**；底部贴边为直角 |
| 拖拽柄 | `4px × 36px` | 色 `#E0E0E0`，居中，距顶边约 6px |
| 抽屉阴影 | `none` | 抽屉完全没有阴影，分隔由蒙层提供 |
| 蒙层 | `rgba(0,0,0,0.5)` | 抽屉与弹窗共用 |
| 最小触控目标 | `44×44px` | 移动端下限；图标按钮渲染 24px 图标，外包 44×44px 热区 |
| 胶囊按钮高度 | `36–40px` | 移动端保持此高度以满足触控下限，不靠增大圆角 |
| 抽屉 dismiss | `下拉超过阈值 / 点击蒙层` | 两种关闭方式 |
| PC 弹窗阴影 | `0 8px 32px rgba(0,0,0,0.12)` | 居中弹窗；这是阴影唯一显眼的地方，仅浅色模式 |

```css
/* 底部抽屉：仅顶部圆角，无阴影 */
.reds-scrim{ background:rgba(0,0,0,.5); }
.reds-sheet{
  background:var(--bg);
  border-radius:16px 16px 0 0;
  box-shadow:none;
}
.reds-sheet__handle{
  width:36px; height:4px; border-radius:2px;
  background:#E0E0E0; margin:6px auto 0;
}
/* 触控热区 */
.reds-icon-btn{ min-width:44px; min-height:44px; }
.reds-icon-btn > .reds-icon{ width:24px; height:24px; }
```

- 抽屉**只有顶部圆角**——写成 `border-radius:16px` 会让底边出现圆角，抽屉看起来像浮空卡片而不是从底部滑出的面板。
- 拖拽柄固定 `4px × 36px`、`#E0E0E0`、居中、距顶约 6px，不要放大或换色。
- 移动端次级操作默认用底部抽屉；居中弹窗只留给 PC 与确认类操作。
- 图标按钮的热区必须 44×44px，即使图标只画 24px。

## 5. Layout Principles

基础单位 8px。常用档位 `4 / 8 / 12 / 16 / 20 / 24 / 32`。区块间距跳到 `48 / 64`。

发现页是**五列瀑布流**（PC）或**双列瀑布流**（移动端），列间距始终 10px，行与行刻意不对齐。实现是 JavaScript 定位（`translate3d` + ResizeObserver），不是 CSS Grid，因为图片加载完成前卡片高度未知；这也早于 CSS Masonry 的普及（截至 2026 年在多数浏览器中仍在 flag 后）。JS 方案换来跨浏览器一致性，代价是慢图加载时的布局抖动风险。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| xs | `4px` | tag 内纵向 padding、角标偏移 | [来源](https://www.xiaohongshu.com/explore) |
| sm | `8px` | 头像与昵称间距、图标与计数 | [来源](https://www.xiaohongshu.com/explore) |
| md | `12px` | 卡片内 padding、tag 左右 padding | [来源](https://www.xiaohongshu.com/explore) |
| lg | `16px` | 标准间距单位 | [来源](https://www.xiaohongshu.com/explore) |
| xl | `20px` | 关注按钮左右 padding（个人主页变体） | [来源](https://www.xiaohongshu.com/explore) |
| 2xl | `24px` | 区块间距 | [来源](https://www.xiaohongshu.com/explore) |
| 3xl | `32px` | 大区块间距、关注按钮左右 padding（大号） | [来源](https://www.xiaohongshu.com/explore) |
| section | `48px / 64px` | 区块级间距 | [来源](https://www.xiaohongshu.com/explore) |

### 栅格与容器

- PC 发现页瀑布流：≥960px 五列 / 690–960px 四列 / 500–690px 三列 / <500px 两列，**列间距始终 10px**。
- 移动端双列：每列约视口宽度的 48.2%，行间距约 7px，外侧边距每侧 `12rpx`（375px 下约 6px）。
- 笔记详情（PC）：双栏——左侧约 500px 图片轮播 / 右侧约 500px 元数据 + 评论，总宽约 1100px；图片比例在上传时确定（竖 3:4 / 方 1:1 / 横 4:3）。
- 个人主页：顶部 16:9 横幅图；圆形头像（80–96px）压住横幅/内容边缘；三项统计横排（关注 / 粉丝 / 获赞与收藏）；下方 tab 条（笔记 / 收藏 / 赞过）。
- 创作者/广告控制台（B2B）：标准左导航控制台——200–240px 侧栏 + 约 1000–1100px 内容区；内容区顶部是一排统计卡片。**卡片不加左边框彩色强调条。**
- 瀑布流刻意不对齐行——可变图片高度就是真实感。

### 留白哲学

- 发现页网格是密集的——**内容**密度就是价值主张。
- 区块 padding 放在**信息流之间**，而不是信息流内部。
- 卡片内图片上方没有纵向 padding——图片紧贴卡片顶部。
- 表面是白色，靠画布色 `#F5F5F5` 与间距分隔，不靠阴影。

## 6. Depth & Elevation

三个层级，使用极其节制。**阴影是例外，不是规则。** 深度来自：① 背景色对比（`#F5F5F5` 画布托 `#FFFFFF` 卡片）、② 大圆角（卡片因为圆角而视觉上浮起）、③ 元素间的留白。

没有新拟态，没有玻璃拟态，没有彩色阴影。底部抽屉完全没有阴影——蒙层提供分隔。深色模式下，`rgba(0,0,0,*)` 阴影在 `#19191E` 画布上不可见，因此**直接去掉 PC 卡片的 hover 效果**（`translateY(-2px)` 与 alpha-on-black 阴影在暗色表面上都是无效操作）。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Flat (0) | `none` | 默认——信息流卡片、标签、按钮（两种模式） | [来源](https://www.xiaohongshu.com/explore) |
| Subtle (1) | `0 4px 12px rgba(0,0,0,0.08)` | PC 卡片 hover（仅浅色模式） | [来源](https://www.xiaohongshu.com/explore) |
| Modal (2) | `0 8px 32px rgba(0,0,0,0.12)` | PC 居中弹窗（仅浅色模式） | [来源](https://www.xiaohongshu.com/explore) |
| Scrim | `rgba(0,0,0,0.5)` | 底部抽屉与弹窗的蒙层 | [来源](https://www.xiaohongshu.com/explore) |
| Dark mode | `去掉阴影，或替换为 1px 发丝线 rgba(255,255,255,0.07)` | 深色模式下阴影在 #19191E 上不可见 | [来源](https://www.xiaohongshu.com/explore) |

### 深色模式实现

小红书**官方有深色值**，且深色表面是带紫倾向的近黑而不是纯 `#000`：表面 `#19191E`、画布 `#0E0E11`、标题 `rgba(255,255,255,0.84)`、正文 `rgba(255,255,255,0.56)`、分隔线 `rgba(255,255,255,0.07)`，品牌红在深色侧换档为 `#FF2E4D`。最关键的一条：**深色模式必须去掉全部阴影，以及 PC 卡片 hover 的 `translateY(-2px)`**——`rgba(0,0,0,*)` 阴影在 `#19191E` 画布上不可见，上移 2px 在近黑背景上也没有可感知的位移，这两者在暗色画布上都是无效操作。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`），深色侧同时清零全部阴影与 hover 位移

```css
/* 1. 浅色默认 */
:root{
  --primary: #FF2442;
  --primary-component: #FF2E4D;
  --on-primary: #FFFFFF;
  --bg: #FFFFFF;
  --bg0: #F5F5F5;
  --title: rgba(0,0,0,0.80);
  --paragraph: rgba(0,0,0,0.62);
  --description: rgba(0,0,0,0.45);
  --disabled: rgba(0,0,0,0.27);
  --fill1: rgba(48,48,52,0.05); --fill2: rgba(48,48,52,0.10); --fill3: rgba(48,48,52,0.20);
  --separator: rgba(0,0,0,0.08);
  --elev-subtle: 0 4px 12px rgba(0,0,0,0.08);
  --elev-modal: 0 8px 32px rgba(0,0,0,0.12);
  --card-lift: translateY(-2px);
}
/* 2. 跟随系统深色：阴影与 hover 位移全部清零 */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --primary: #FF2E4D;
    --bg: #19191E;
    --bg0: #0E0E11;
    --title: rgba(255,255,255,0.84);
    --paragraph: rgba(255,255,255,0.56);
    --separator: rgba(255,255,255,0.07);
    --fill2: rgba(255,255,255,0.10);
    --elev-subtle: none;   /* 暗色画布上不可见 */
    --elev-modal: none;
    --card-lift: none;     /* translateY(-2px) 在近黑上无感 */
    color-scheme: dark;
  }
}
/* 3. 手动覆盖（优先级高于系统） */
:root[data-theme='light']{
  --elev-subtle: 0 4px 12px rgba(0,0,0,0.08);
  --card-lift: translateY(-2px);
}
:root[data-theme='dark']{
  --primary: #FF2E4D;
  --bg: #19191E;
  --bg0: #0E0E11;
  --title: rgba(255,255,255,0.84);
  --paragraph: rgba(255,255,255,0.56);
  --separator: rgba(255,255,255,0.07);
  --elev-subtle: none;
  --elev-modal: none;
  --card-lift: none;
  color-scheme: dark;
}
/* 4. 组件只引用变量 */
body{ background:var(--bg0); color:var(--title); }
.reds-note-card{ background:var(--bg); border-radius:12px; box-shadow:none; }
.reds-note-card:hover{ transform:var(--card-lift); box-shadow:var(--elev-subtle); }
.reds-modal{ background:var(--bg); border-radius:12px; box-shadow:var(--elev-modal); }
.reds-sheet{ background:var(--bg); border-radius:16px 16px 0 0; box-shadow:none; }
.reds-btn_primary{ background:var(--primary); color:var(--on-primary); }
```

- **深色下必须去掉全部阴影。** `rgba(0,0,0,0.08)` 落在 `#19191E` 上没有可见差别，保留它只会制造脏边。
- **深色下必须去掉 PC 卡片 hover 的 `translateY(-2px)`。** 近黑画布上没有可感知的位移，只会让卡片边缘在 hover 时出现 2px 的色阶断线。
- 深色不是纯黑：`#19191E` 表面 / `#0E0E11` 画布，都带紫倾向。
- 品牌红在深色侧**换档**：`#FF2442` → `#FF2E4D`（更亮、更粉），以在近黑表面上维持对比。
- 文字整体换档到白色 alpha：标题 `0.84`、正文 `0.56`；分隔线 `rgba(255,255,255,0.07)`。
- 透明中性色体系在深色侧映射为 `rgba(255,255,255,0.10)`——alpha 语义跨版本对齐，所以结构、间距、圆角、字号完全不变。
- 底部抽屉在两版都无阴影；蒙层 `rgba(0,0,0,0.5)` 在深色侧依然成立。

## 7. Do's and Don'ts

### Do

- ✅ 把品牌红当作单数。一屏一个 CTA 强调，不让第二个饱和色竞争。
- ✅ 用透明填充叠加（`rgba(48,48,52,0.05/.10/.20)`）表达 hover / 禁用 / 按压——不要用独立的灰色阶。
- ✅ 大圆角：卡片 12–16px，按钮全胶囊。
- ✅ 标题用 `rgba(0,0,0,0.80)`、正文用 `rgba(0,0,0,0.62)`——永远软黑。
- ✅ 计数与统计用 `RED Number`（或任何等宽数字栈）。
- ✅ 让用户上传的图片承担颜色故事。界面是画框。
- ✅ 移动端次级操作默认用底部抽屉；居中弹窗只留给 PC 与确认类操作。
- ✅ Tab 是文字 + 2px 下划线。永远如此。
- ✅ 用第二人称、对话式文案。「你刚划过的东西」比「发现热门内容」更像小红书。
- ✅ 卡片高度可变。3:4 的图旁边放 4:5 的图就是这个感觉——不要把两者补到同高。

### Don't

- ❌ 不要用紫色、深蓝或黑金作为主色。科技 / 金融 / 奢侈品的词汇是错误的类型——小红书是生活方式。
- ❌ 不要给品牌红本身加渐变。唯一的渐变是功能性的（热搜角标、视频遮罩）。
- ❌ 不要用品牌色填满整个 hero。品牌红只做强调；红色边框的 hero 读起来像促销海报，不是信息流。
- ❌ **不要伪造 `小红书` 字标或 RED logotype。** token 不可保护，字标可以——那才是品牌标识中真正有 IP 风险的部分。需要 logo 占位时，输出一个带标签的灰块（例如写着 `LOGO` 的空胶囊，文字 `rgba(0,0,0,0.45)`），让用户自己放入授权资产。
- ❌ 不要用 Inter、Helvetica 或 Roboto 作为中文展示字体。PingFang SC 是系统——拉丁 fallback 链以 `-apple-system` 开头。
- ❌ **不要在生成的 CSS 里单独引用 `RED Number` 字体族。** 终端用户没装它；脱离 PingFang fallback 链会静默回退到系统字体并破坏数字对齐。必须写在字体栈里。
- ❌ 不要在正文字号上用 light / thin 字重。笔记承载密集中文，细字重会摧毁移动端可读性。
- ❌ 不要给卡片加左边框彩色强调条（那是 SaaS / dashboard 的特征）。卡片靠画布色与圆角分隔。
- ❌ 不要加浓重阴影。具体阈值：避免 alpha 深于 `rgba(0,0,0,0.15)` 或扩散大于 `16px`。如果在手机上伸直手臂还看得见阴影，对这个系统来说就太重了。
- ❌ 不要堆砌玻璃拟态、新拟态或 2020 年代的趋势效果。视觉时代参照是「生活方式杂志」，不是「技术演示」。
- ❌ 不要写「Trusted by 10,000+ teams」式的企业社会证明。UGC 的信任来自真实的人，不是 logo 墙。
- ❌ 不要用全大写拉丁写 hero CTA。中文句首大写、拉丁句首大写，无例外。
- ❌ 不要用库存商务摄影（握手、笔记本特写、会议室）。用真实生活的 UGC 风格图片。
- ❌ 不要用 3D 等距 / blob / 抽象网络插画。它们是 SaaS 营销的特征。小红书用真实照片或手绘编辑插画。
- ❌ 不要用第三人称写文案（「该平台提供……」）。永远用第二人称（「你想看的」）。
- ❌ 不要展示无法验证的统计声明（「快 10 倍」「节省 N 小时」）。小红书的品牌声音是情感共鸣，不是指标承诺。
- ❌ 不要用橙 / 黄作为 Toast 强调色。这个系统里的强调就是品牌红，句号。
- ❌ 不要把每张卡片钉到同一高度。跨列可变卡片高度就是真实感——不要「修正」它。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。所有色值都来自本 spec 已记录的小红书 token。

#### 品牌红是单数：一屏一个 CTA 强调

品牌红 `#FF2442`（token）/ `#FF2E4D`（组件层）是系统允许的**唯一饱和色**。语义色只在 token 层存在，消费流程里几乎看不见。

**✅ 正确：**

```css
.reds-btn_primary{ background:var(--primary); color:var(--on-primary); }
.reds-icon_like[aria-pressed='true']{ color:var(--primary); }
.reds-tab.is-active::after{ background:var(--primary-component); }
/* 其余全部交给透明中性色 */
.reds-btn_secondary{ background:var(--fill2); color:var(--title); }
```

**❌ 错误：**

```css
.reds-btn_primary{ background:var(--primary); }
.reds-toast{ background:var(--warning); }        /* 橙 */
.reds-toast--ok{ background:var(--success); }     /* 绿 */
.reds-hero{ background:linear-gradient(135deg,#FF2442,#7B3FE4); }
.reds-tag--vip{ background:#FFD700; color:#000; }
```

**为什么：** 小红书的界面是用户照片的画框，颜色故事由图片来讲。当界面自己开始用第二个、第三个饱和色时，它就从画框变成了竞争者——橙色 Toast、紫色渐变 hero、金色 VIP 标签都是从「生活方式」滑向「促销海报」的信号。

#### 透明填充叠加代替离散灰阶

中性色不是离散灰阶，而是同一墨色 `rgb(48,48,52)` 的三档 alpha：`.05` / `.10` / `.20`。

**✅ 正确：**

```css
.reds-btn_secondary{ background:var(--fill2); }       /* rgba(48,48,52,.10) */
.reds-btn_secondary:hover{ background:var(--fill3); } /* rgba(48,48,52,.20) */
.reds-cell:hover{ background:var(--fill1); }          /* rgba(48,48,52,.05) */
.reds-btn_disabled{ background:var(--fill2); color:var(--disabled); }
```

**❌ 错误：**

```css
.reds-btn_secondary{ background:#EFEFEF; }
.reds-btn_secondary:hover{ background:#E0E0E0; }
.reds-cell:hover{ background:#F2F2F2; }
.reds-btn_disabled{ background:#EEEEEE; color:#BBBBBB; }
```

**为什么：** 同一墨色的 alpha 分级保证了「同一个填充值落在白底上是 hover、落在卡片上是分割线、落在按钮上是禁用态」——它是一套语义，不是一组色阶。换成离散灰之后，这些状态就变成了彼此无关的颜色，深色模式下必须逐个重写；alpha 体系则可以整体映射到 `rgba(255,255,255,0.10)`。

#### 可点的东西都是胶囊

按钮一路圆到 `border-radius: 9999px`；卡片 12–16px；抽屉仅顶部 16px。

**✅ 正确：**

```css
.reds-btn{ border-radius:var(--radius-pill); padding:8px 20px; }
.reds-tag{ border-radius:var(--radius-pill); padding:4px 12px; }
.reds-search{ border-radius:var(--radius-pill); height:36px; }
.reds-badge{ border-radius:var(--radius-pill); min-width:16px; height:16px; }
.reds-note-card{ border-radius:12px; }
```

**❌ 错误：**

```css
.reds-btn{ border-radius:4px; padding:8px 20px; }
.reds-tag{ border-radius:2px; }
.reds-search{ border-radius:6px; }
.reds-badge{ border-radius:2px; }
.reds-note-card{ border-radius:4px; }
```

**为什么：** 「可点的东西都是胶囊」是小红书最容易识别的一条形态规则——它让「什么能点」在不读文字的前提下就能判断。方角按钮会立刻把界面拉向后台管理系统的语汇，也破坏了 12–16px 卡片与 9999px 控件之间的两档圆角语言。

#### 零阴影：深度来自画布色与圆角

默认 elevation 是平的。阴影只有两处例外：PC 卡片 hover `0 4px 12px rgba(0,0,0,0.08)` 与 PC 弹窗 `0 8px 32px rgba(0,0,0,0.12)`，且都只在浅色模式。

**✅ 正确：**

```css
.reds-page{ background:var(--bg0); }   /* #F5F5F5 画布 */
.reds-note-card{
  background:var(--bg);              /* #FFFFFF 卡片 */
  border-radius:12px;
  box-shadow:none;
}
.reds-sheet{ background:var(--bg); border-radius:16px 16px 0 0; box-shadow:none; }
```

**❌ 错误：**

```css
.reds-page{ background:#FFFFFF; }
.reds-note-card{
  background:var(--bg);
  border-radius:12px;
  box-shadow:0 6px 24px rgba(0,0,0,.18);
}
.reds-sheet{ box-shadow:0 -8px 32px rgba(0,0,0,.25); }
```

**为什么：** 小红书的分层靠 `#F5F5F5` 画布托 `#FFFFFF` 卡片——这是色阶，不是高度。把画布也改成白色并加上阴影，等于凭空引入第二套分层机制：阴影的 alpha 一旦深于 `rgba(0,0,0,0.15)` 或扩散大于 16px，在手机上伸直手臂还看得见，对这个系统来说就太重了。底部抽屉同理——蒙层已经提供分隔。

#### 标题软黑，文字不用纯黑

标题 `rgba(0,0,0,0.80)`（`--title`）、正文 `rgba(0,0,0,0.62)`（`--paragraph`）、辅助 `rgba(0,0,0,0.45)`（`--description`）、禁用/占位 `rgba(0,0,0,0.27)`（`--disabled`）。

**✅ 正确：**

```css
.reds-note-card__title{ color:var(--title); }        /* rgba(0,0,0,.80) */
.reds-note-card__foot{ color:var(--description); }   /* rgba(0,0,0,.45) */
.reds-article__body{ color:var(--paragraph); }       /* rgba(0,0,0,.62) */
.reds-search::placeholder{ color:var(--disabled); }  /* rgba(0,0,0,.27) */
```

**❌ 错误：**

```css
.reds-note-card__title{ color:#000000; }
.reds-note-card__foot{ color:#999999; }
.reds-article__body{ color:#333333; }
.reds-search::placeholder{ color:#CCCCCC; }
```

**为什么：** 纯黑在白色卡片上对比度拉满，会让标题像印刷品一样「顶」出来，与小红书柔和的圆角语言冲突；离散灰阶则会让主次关系脱离 alpha 语义。软黑 + alpha 的组合在深色模式下可以整体换档到 `rgba(255,255,255,0.84)` / `0.56`，纯黑与实色灰做不到这一点。

#### 卡片高度可变，行与行刻意不对齐

图片比例在上传时确定（3:4 / 1:1 / 4:3），卡片高度随图片变化——**跨列可变高度就是真实感**。

**✅ 正确：**

```css
.reds-feed{ column-count:2; column-gap:10px; }
.reds-note-card{ break-inside:avoid; margin-bottom:10px; }
.reds-note-card__cover{ width:100%; }
.reds-note-card__cover--portrait{ aspect-ratio:3/4; }
.reds-note-card__cover--landscape{ aspect-ratio:4/3; }
```

**❌ 错误：**

```css
.reds-feed{ display:grid; grid-template-columns:repeat(2,1fr); gap:10px; }
.reds-note-card{ height:280px; }
.reds-note-card__img{ height:200px; object-fit:cover; }
.reds-note-card__title{ height:40px; overflow:hidden; }
```

**为什么：** 把所有卡片钉到同一高度等于把瀑布流压成整齐的商品栅格——错位消失了，UGC 的真实感也随之消失，用户上传的 3:4 与 4:3 图片被强行裁成统一比例。固定标题高度还会让两行标题的笔记露出半行截断。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| Mobile | < 500px | 发现页 2 列 | App 式密度，贴边瀑布流 |
| Tablet | 500–690px | 发现页 3 列 | padding 放宽，触控目标保持 44px+ |
| Small Desktop | 690–960px | 发现页 4 列 | 标准阅读宽度 |
| Desktop | ≥ 960px | 发现页 5 列 | 完整瀑布流，侧栏可见 |

### 触控目标

- 移动端最小触控目标 44×44px。图标按钮渲染 24px 图标，外包 44×44px 热区。
- 胶囊按钮在移动端保持 36–40px 高，以满足触控下限而不增大圆角。

### 折叠策略

- 发现页：5 → 4 → 3 → 2 列；列间距全程保持 10px。
- 笔记详情：PC 双栏布局在移动端塌成单列堆叠（图片轮播在上，正文 + 评论在下）。
- 个人主页：统计行在移动端仍保持 3 列横排；tab 条保持横向并可溢出滚动。
- 控制台（创作者 / 广告）：约 768px 以下侧栏塌成汉堡抽屉；统计卡片行折成 2-up。

### 移动端字号

正文字号不缩到 14px 以下。小说明文字保持 12px，以在保持密度的同时不牺牲中文字符的可读性。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary: #FF2442;   /* 品牌红（token，默认） */
--primary-component: #FF2E4D;   /* 组件层红（仅 pixel-replica） */
--star: #FDBC5F;   /* 收藏激活 */
--bg: #FFFFFF;   /* 表面 / 卡片 / 弹窗 */
--bg0: #F5F5F5;   /* 画布 / 页面背景 */
--bg0-lighter: #FAFAFA;   /* 信息背景 */
--title: rgba(0,0,0,.80);   /* 标题软黑 */
--paragraph: rgba(0,0,0,.62);   /* 正文 */
--description: rgba(0,0,0,.45);   /* 辅助说明 */
--disabled: rgba(0,0,0,.27);   /* 禁用 / 占位符 */
--fill1: rgba(48,48,52,.05);   /* 最浅 hover / 分组线 */
--fill2: rgba(48,48,52,.10);   /* hover / 禁用底 / 已关注 */
--fill3: rgba(48,48,52,.20);   /* 按压态 */
--separator: rgba(0,0,0,.08);   /* 发丝边框 */
--success: #02B940;   /* 成功（token 层） */
--warning: #FF7D03;   /* 警示（token 层） */
--info: #3D8AF5;   /* 信息（token 层） */
--link: #133667;   /* 深海军蓝链接 */
--dark-surface: #19191E;   /* 深色表面 */
--dark-canvas: #0E0E11;   /* 深色画布 */
```

### 速查字阶

- 字体：`-apple-system, 'Helvetica Neue', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft Yahei', Arial, sans-serif`
- 数字字体：`'RED Number', PingFang SC, -apple-system, 'Helvetica Neue', Arial, sans-serif`（必须写在栈里）
- 标题：20–32px，字重 600，行高 125–140%
- 正文：14–16px，字重 400，行高 143–150%
- 说明：12–13px，字重 400，行高 150–154%
- 角标：10px / 400 / 140%
- 字距：0
- 字重只有 400 / 500 / 600（700 专属于数字强调）

### 组件一行式

```css
/* 主 CTA */
background:#FF2442; color:#fff; border-radius:9999px; padding:8px 20px; font-weight:500; font-size:14px; border:0;
/* 关注按钮（未关注） */
background:#FF2442; color:#fff; border-radius:9999px; padding:8px 20px; font-size:14px; font-weight:500;
/* 关注按钮（已关注） */
background:rgba(48,48,52,.10); color:rgba(0,0,0,.45); border-radius:9999px; padding:8px 20px;
/* 信息流卡片 */
background:#fff; border-radius:12px; box-shadow:none;
/* Tab 指示器 */
height:2px; background:#FF2E4D; width:match-text;  /* 激活文字 rgba(0,0,0,.80) / 600 */
/* 搜索输入框 */
background:#F5F5F5; border-radius:9999px; padding:8px 16px; height:36px; border:none;
/* 底部抽屉 */
border-radius:16px 16px 0 0; background:#fff; box-shadow:none;  /* 拖拽柄 4x36px #E0E0E0 居中 */
/* 标签 */
padding:4px 12px; border-radius:9999px; font-size:12px; background:rgba(48,48,52,.10); color:rgba(0,0,0,.62);
/* 数字角标 */
min-width:16px; height:16px; border-radius:9999px; background:#FF2442; color:#fff;
/* 页面画布 */
background:#F5F5F5; color:rgba(0,0,0,.80);
```

### 可直接复制的 Prompt

1. 做一个小红书风格的发现页：页面背景 `#F5F5F5`，双列瀑布流，列间距 10px，**卡片高度随图片比例变化、行与行不对齐**；卡片 `#FFFFFF`、圆角 12px、无阴影，图片紧贴卡片顶部并只裁切上方两角；标题 14px/400 `rgba(0,0,0,0.80)` 最多两行，12px padding；底部一行 32px 圆形头像 + 昵称 12px `rgba(0,0,0,0.45)` + 爱心图标 24px 与计数 12px（用 `font-family: 'RED Number', PingFang SC, sans-serif`）。全页只有品牌红一个饱和色。
2. 做一个小红书风格的笔记详情页（PC 双栏）：总宽约 1100px，左侧约 500px 图片轮播（3:4 竖图），右侧约 500px 元数据与评论；标题 20px/600 `rgba(0,0,0,0.80)`，正文 16px/400 行高 24px `rgba(0,0,0,0.62)`；作者行 32px 圆形头像 + 昵称 14px/500；「关注」按钮 `#FF2442` 胶囊、`8px 20px` padding、白色 14px/500 文字；评论区每条 14px 正文 + 12px `rgba(0,0,0,0.45)` 元数据；右侧评论区独立滚动。
3. 做一个小红书风格的个人主页：顶部 16:9 横幅图；圆形头像 88px 压住横幅下边缘、无白色描边；昵称 24px/600 `rgba(0,0,0,0.80)`，简介 14px `rgba(0,0,0,0.62)`；三项统计横排（关注 / 粉丝 / 获赞与收藏），数字用 `'RED Number', PingFang SC, sans-serif` 20px/600、标签 12px `rgba(0,0,0,0.45)`；下方 tab 条「笔记 / 收藏 / 赞过」纯文字 + 2px 下划线 `#FF2E4D`，激活文字 `rgba(0,0,0,0.80)` / 600，未激活 `rgba(0,0,0,0.45)` / 400。
4. 做一个小红书风格的分享底部抽屉（移动端）：蒙层 `rgba(0,0,0,0.5)`；抽屉 `#FFFFFF`、仅顶部圆角 `16px 16px 0 0`、**无阴影**；顶部拖拽柄 `4px × 36px` 色 `#E0E0E0` 居中、距顶约 6px；内含分享渠道图标 32px 圆形 + 12px 文字 `rgba(0,0,0,0.62)`，以及「举报」等次级操作 16px `rgba(0,0,0,0.80)`，每项高 44px 以上。
5. 把上面的页面切到深色模式：表面 `#19191E`、画布 `#0E0E11`、标题 `rgba(255,255,255,0.84)`、正文 `rgba(255,255,255,0.56)`、分隔线 `rgba(255,255,255,0.07)`、品牌红改为 `#FF2E4D`；**去掉全部阴影与 PC 卡片 hover 的 `translateY(-2px)`**（它们在暗色画布上是无效操作）。结构、间距、圆角、字号与浅色版完全一致。

### 需人工复核项

- 按钮的 hover / pressed / disabled 色值：采样中未观察到填充态按钮的 hover 与 pressed 表现。文档中「`--fill2`（hover）→ `--fill3`（pressed）」是按相邻 token 的推断，**需人工复核**。
- 搜索框 focus 态：文档写「聚焦时可能加 `1px solid` 的 `--separator`」，采样未确认，**需人工复核**。
- `#FF6B35`（HOT marker 备选色）：出现在原始采样描述中，但未在本文档的 token 表中定位到对应 CSS 变量，**需人工复核**。
- 「品牌红消歧」中 `#FF2442` 与 `#FF2E4D` 的差异是否有意（可达性 / 大面积填充人体工学）还是历史漂移（未合并回 token 的硬编码覆盖），上游文档未说明，**需人工复核**。
- 破坏性操作的视觉处理：生产环境的 destructive 样式在本次快照中不可直接观察，文档中的「描边 + 品牌红文字 + 前置图标」是防御性默认值，**需人工复核**。

### 来源

- https://www.xiaohongshu.com/explore
- https://www.xiaohongshu.com/
- https://github.com/nexu-io/open-design/blob/main/design-systems/xiaohongshu/DESIGN.md
- https://github.com/nexu-io/open-design/commit/937ec1874249578600a130dfc11d040f4627c1a2
