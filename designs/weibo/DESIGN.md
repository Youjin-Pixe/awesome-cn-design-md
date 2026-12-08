# 微博 DESIGN.md

> 灰底白卡之上只留一抹官方橙的信息流

> 目录：`designs/weibo/` · 分类：内容与社区

## 1. Visual Theme & Atmosphere

微博的界面骨架是「灰底 + 白卡 + 细分割线」三层：页面底色铺一层中性灰 #F2F2F2，信息流每一条博文落在白色容器 #FFFFFF 里，容器之间靠 1px 分割线 #E6E6E6 和 10px／15px／20px 三种栅格单元块切分。橙色 #FF8200（官方生产 CSS 的 .bg-brand）只出现在「搜索提交」「登录胶囊」「当前选中导航」「关注按钮」这类必须被按下去的位置，其余全部让给灰阶。这是一种导视型配色——颜色不是装饰，而是路标：看到橙，就知道这里可以点。

形态语言偏保守。官方视觉规范给出的栅格体系是 30px 模数：两栏版 560-20-380、通栏版 940，顶部导航高度仅 25px，属于典型的「把纵向空间全部让给内容」的高密度信息流取向。字号体系也压在 12px／14px 两级——正文与链接 12px，标题 14px 加粗——这套 2011 年的官方建议至今仍是微博 Web 端信息流最鲜明的性格：字小、行密、一屏能塞下一整屏讨论。

层级机制几乎不靠阴影。官方 2014 版《应用设计规范》正文没有给出投影 token，卡片与卡片之间的区分完全由「灰底 vs 白容器」的色差、1px 分割线、以及模块间距共同完成；官方生产 CSS 中出现的阴影只有 Tailwind 默认两档（.shadow-sm 与 .shadow），量级极轻。官方在 Logo 规范里也明确写了：应避免过重的渐变质感、水晶和发光。

色彩纪律被写进了官方禁止事项：应用内色彩「尽量控制在三种色彩以内，避免应用界面颜色杂乱而使主题不明确」；图标「无需添加任何装饰性效果，如高光、圆角等」；并且明确禁止漂浮层、漂浮图标等干扰型交互效果。翻译成设计语言就是：微博的克制不是审美偏好，而是产品约束——它要同时承载热搜、转发链、话题广场、超话、直播入口，视觉噪音必须让位给信息量。

**关键词：** 高信息密度 / 灰底白卡 / 橙色导视 / 30px 模数栅格 / 平面无阴影 / 12/14px 双级字阶 / 分割线分层

**情绪：** 克制 / 喧闹中的秩序 / 工具感 / 克制的高饱和 / 老实

**信息密度：** 极高：桌面端 1080px 视口一屏可容纳 6~8 条博文卡片，每条卡片含头像、昵称、时间、正文 2~4 行、话题标签与 4 个操作图标；官方建议正文 12px、标题 14px，顶部导航仅 25px 高。

**设计哲学：**

- 颜色是路标不是装饰：橙色只给「可按下的主操作」，其余位置一律灰阶。
- 把纵向空间全部让给内容：顶部导航压到 25px，页面用通栏 940px 铺满。
- 用色差与分割线分层，不用阴影分层：白卡落在灰底上就是最深的层级。
- 栅格以 30px 为模数变化，10/15/20px 三个单元块是所有间距的最小公约数。
- 图标不加高光、不加圆角、不加渐变，平面化是官方明文要求。
- 同一页面色彩控制在三种以内，视觉噪音必须让位给信息量。

**Key Characteristics:**

- 品牌橙 #FF8200（官方生产 CSS .bg-brand 已确认）只用于主操作按钮、链接文字与描边。
- 页面灰底 #F2F2F2（官方 .bg-line）配白色容器 #FFFFFF（官方 .bg-card），靠色差而非阴影分层。
- 正文与链接 12px、标题 14px 加粗——官方 2011 版平台应用设计规范的字阶建议。
- 正文 12px、标题 14px 加粗——官方 2011 版平台应用设计规范的字阶建议。
- 栅格三单元块：绿 10px、红 15px、紫 20px；30px 为模数单位。
- 两栏版 560-20-380、通栏版 940，均为官方视觉规范给定值。
- 个人主页页卡 icon 高度限定 20px，含投影不超过 22×22px——投影只允许出现在图标级元素。
- 应用内图标尺寸仅两档：80×80（应用详情页）与 16×16（浮动层预览），16px 图标必须重新设计而非缩小。
- 微博发布器 490×215px（无图）／490×350px（含图），好友选择器 425×435px，提示框 370px／120px 两档。
- 中性灰阶 #333333／#636363／#939393（官方 .text-main／.text-mainb／.text-sub）承担全部文字层级。

## 2. Color Palette & Roles

微博官方公开的设计规范有两份：2014 版《应用设计规范》（栅格、导航高度、icon 尺寸、布局分栏）与 2011 版《平台应用设计规范》（字号、字体族、组件尺寸、禁止事项）。两份文档都以文字和配图给出尺寸，**没有公开任何 hex 色值**。但本次实际抓取到微博官方登录页 https://passport.weibo.com/ （HTTP 200）引用的官方生产样式表 https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （HTTP 200，28338 bytes），其中以 Tailwind 语义类名公开了品牌色与中性色 token：.bg-brand / .text-brand / .border-brand = rgb(255 130 0) 即 **#FF8200**，.hover\:bg-brandhover = rgb(255 89 0) 即 **#FF5900**，.text-main = #333333，.text-mainb = #636363，.text-sub = #939393，.bg-line / .border-line = #F2F2F2，.border-lineb = #E6E6E6，.bg-card = #FFFFFF，.bg-cardin = #F9F9F9；并含完整的官方深色 token：.dark\:bg-branddark = #EA8011，.dark\:hover\:bg-brandhoverdark = #E54F00，.dark\:text-maindark = #BFBFBF，.dark\:text-mainbdark = #999999，.dark\:text-subdark = #797979，.dark\:bg-carddark = #191919，.dark\:bg-cardindark = #131313，.dark\:bg-linedark / .dark\:border-linedark = #222222，.dark\:border-linebdark = #151515。圆角与阴影官方同样给出：.rounded-sm=2px、.rounded-lg=8px、.rounded-\[12px\]=12px、.rounded-\[22px\]=22px、.rounded-full=9999px，.shadow-sm=0 1px 2px 0 rgb(0 0 0/.05)、.shadow=0 1px 3px 0 rgb(0 0 0/.1),0 1px 2px -1px rgb(0 0 0/.1)。本表品牌橙与灰阶已由该官方 CSS 确认；仍标「第三方来源」的条目（字标暖黑、链接蓝）未在官方 CSS 中出现，需人工复核。

### 品牌与功能色

品牌橙 #FF8200 已由官方生产 CSS 确认（.bg-brand / .text-brand / .border-brand）。字标暖黑与链接蓝未在官方 CSS 中出现，仍为第三方来源。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand-orange | `#FF8200` | 品牌橙：官方生产 CSS 中的 brand token，用于主操作按钮、链接文字与描边——全站唯一强调色 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.bg-brand / .text-brand / .border-brand = rgb(255 130 0)）) |
| wordmark-ink | `#231916` | 新浪字标暖黑：顶部导航中的新浪微博字标文字与 Logo 主体色 | [来源](https://oh-my-design.kr/ko/design-systems/weibo) |
| link-blue | `#0C73C2` | 链接蓝：正文中的可点击链接、话题 #标签# 文字 | [来源](https://greasyfork.org/en/scripts/599289-x-%e5%be%ae%e5%8d%9a-%e7%9a%ae%e8%82%a4-weibo-skin/code) |
| hot-rank-red | `需人工复核` | 热搜榜序号与「爆」「沸」标签的强调红：承担榜单热度语义，官方未公开色值 | — |

### 文字与线条

灰阶已由官方生产 CSS 确认：.text-main=#333333、.text-mainb=#636363、.text-sub=#939393、.border-lineb=#E6E6E6。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| text-primary | `#333333` | 正文主色：博文正文、昵称、评论内容 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.text-main = rgb(51 51 51)）) |
| text-secondary | `#636363` | 次要文字：官方 .text-mainb（#636363）；原第三方值 #666666 已被官方值取代 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.text-mainb = rgb(99 99 99)）) |
| text-tertiary | `#939393` | 三级文字：官方 .text-sub（#939393）；原第三方值 #999999 已被官方值取代 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.text-sub = rgb(147 147 147)）) |
| border | `#E6E6E6` | 分割线与卡片描边：官方 .border-lineb（#E6E6E6）；原第三方值 #D9D9D9 已被官方值取代 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.border-lineb = rgb(230 230 230)）) |
| divider-hairline | `#F2F2F2` | 浅分割线：官方 .border-line（#F2F2F2），用于最轻一档分组 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.border-line = rgb(242 242 242)）) |

### 背景与表面

背景与表面已由官方生产 CSS 确认：.bg-line=#F2F2F2、.bg-card=#FFFFFF、.bg-cardin=#F9F9F9。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| bg-page | `#F2F2F2` | 页面灰底：全站最底层背景，承载所有白卡 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.bg-line = rgb(242 242 242)）) |
| bg-container | `#FFFFFF` | 白色容器：博文卡片、右侧模块、对话框、发布器 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.bg-card = rgb(255 255 255)）) |
| bg-topbar | `#F9F9F9` | 次级容器底色：官方 .bg-cardin（#F9F9F9），可用于顶导/内嵌面板；官方未单独命名顶导底色 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.bg-cardin = rgb(249 249 249)）) |
| bg-hover-fill | `#F9F9F9` | hover 填充：官方 .hover\:bg-cardin（#F9F9F9） | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （.hover\:bg-cardin = rgb(249 249 249)）) |

### 官方可查的尺寸型 token（非色值）

以下四项来自微博官方设计规范，是本次抓取中唯一能确认为官方一手数据的 token。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| grid-unit-green | `需人工复核` | 栅格单元块「绿色 = 10px」：视觉规范 B1 定义的最小间距单位，官方未公开该单元块的填充色值 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| grid-unit-red | `需人工复核` | 栅格单元块「红色 = 15px」：模块内间距单位，官方未公开填充色值 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| grid-unit-purple | `需人工复核` | 栅格单元块「紫色 = 20px」：模块间间距单位，官方未公开填充色值 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| topbar-height | `需人工复核` | 顶部导航高度 25px（尺寸 token，非色值）：官方 B3.1 明文给定 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |

### 深色模式（Dark Mode）

深色值全部来自官方生产 CSS https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css 的 dark 变体类：.dark\:bg-linedark=#222222、.dark\:bg-carddark=#191919、.dark\:bg-cardindark=#131313、.dark\:text-maindark=#BFBFBF、.dark\:text-mainbdark=#999999、.dark\:text-subdark=#797979、.dark\:border-linedark=#222222、.dark\:border-linebdark=#151515、.dark\:bg-branddark=#EA8011、.dark\:hover\:bg-brandhoverdark=#E54F00。仅 link-blue 的深色值仍为推导值。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| bg-page | `#F2F2F2` | `#222222` | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| bg-container | `#FFFFFF` | `#191919` | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| text-primary | `#333333` | `#BFBFBF` | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| text-secondary | `#636363` | `#999999` | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| text-tertiary | `#939393` | `#797979` | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| border | `#E6E6E6` | `#151515` | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| brand-orange | `#FF8200` | `#EA8011` | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| link-blue | `#0C73C2` | `#4DA3E0` | — |

## 3. Typography Rules

### 字体族

```css
font-family: "Helvetica Neue", Helvetica, Arial, Tahoma, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "微软雅黑", "WenQuanYi Micro Hei", sans-serif;
```

数字专用字体族：

```css
font-family: Arial, Tahoma, "Helvetica Neue", sans-serif;
```

微博官方 2011 版《平台应用设计规范》给出的字体建议是：中文使用宋体、新宋体、黑体、微软雅黑，英文使用 Arial、Tahoma，并明确要求「应用内尽量控制在三种以内的字体样式」。这是目前唯一可查的官方字体声明，且已是 2011 年的历史版本——现行微博 Web 端与客户端的实际 font-family 栈未在任何官方文档中公开，本表 stack 为按官方建议与现代中文渲染惯例整理的推荐值，需人工复核。数字专用栈优先 Arial / Tahoma，用于转发数、评论数、点赞数与热搜阅读量，保证数字等宽对齐不跳动。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| body | 12px | 400 | 1.6 | 博文正文、评论正文、链接文字——官方 2011 版规范建议值 | [来源](https://open.weibo.com/wiki/%E5%B9%B3%E5%8F%B0%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| title | 14px | 700 | 1.5 | 模块标题、昵称、对话框标题——官方建议「标题部分使用 14 号字（加粗）」 | [来源](https://open.weibo.com/wiki/%E5%B9%B3%E5%8F%B0%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| nav | 12px | 400 | 25px | 顶部导航项文字，行高锁死为官方给定的 25px 顶导高度 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| caption | 12px | 400 | 1.4 | 时间戳、来源设备、转发链摘要 | — |
| tag | 12px | 400 | 1.4 | 话题 #标签# 与超话标签文字，与正文同字号靠颜色区分 | — |
| count | 12px | 400 | 1 | 转发 / 评论 / 点赞计数数字，使用 digits 字体栈 | — |
| h3 | 16px | 700 | 1.4 | 个人主页昵称、右侧模块主标题（推荐值，官方未公开） | — |
| h2 | 18px | 700 | 1.4 | 话题页 / 超话页主标题（推荐值，官方未公开） | — |
| h1 | 22px | 700 | 1.3 | 登录页、品牌页大标题（推荐值，官方未公开） | — |
| display | 28px | 700 | 1.2 | 热搜榜 Top3 序号与运营位大数字（推荐值，官方未公开） | — |

### 排版原则

- 正文与链接统一 12px，标题统一 14px 加粗——两级字阶就是微博信息流的全部节奏。
- 同一屏内字号层级不超过 4 级，靠颜色（#333333 / #636363 / #939393）而不是靠字号拉开信息主次。
- 数字（转发数、评论数、阅读量）一律走 Arial / Tahoma 字体栈，保证等宽不跳动。
- 行高取 1.5~1.6 倍，正文行距比浏览器默认略松，用于抵消 12px 小字的拥挤感。
- 中文优先无衬线（微软雅黑 / PingFang SC），仅在官方历史建议的宋体场景保留衬线回退。
- 应用内字体样式控制在三种以内（官方明文要求），禁止为单个模块引入新字体。

## 4. Component Stylings

### 加关注按钮 Follow Button

微博最具代表性的单点交互，官方视觉规范 B5.1 专门为其单独出图；官方 2011 版规范要求按钮文字「要清晰描述其动作或功能，如『加关注』」。

| 状态 | 表现 |
|---|---|
| default（未关注） | 橙底 #FF8200 白字，文字「+ 关注」；圆角与高度官方未公开，需人工复核 |
| hover | 官方未公开，需人工复核 |
| active / pressed | 官方未公开，需人工复核 |
| following（已关注） | 文案切换为「已关注」并置灰为 #939393 文字 + 描边态；官方未给具体色值，需人工复核 |
| disabled | 官方未公开，需人工复核 |

```css
.follow-btn{
  display:inline-flex;align-items:center;justify-content:center;
  height:28px;padding:0 12px;
  background:#FF8200;color:#FFFFFF;
  border:1px solid #FF8200;
  font-size:12px;font-weight:700;line-height:1;
  cursor:pointer;
}
.follow-btn.is-following{
  background:#FFFFFF;color:#939393;border-color:#E6E6E6;
}
```

**HTML 结构：**

```html
<div class="wb-follow" role="group" aria-label="关注操作">
  <button type="button" class="wb-follow-btn" aria-label="关注 张伟">
    <span class="wb-follow-btn__icon" aria-hidden="true">+</span>
    <span class="wb-follow-btn__label">加关注</span>
  </button>
  <button type="button" class="wb-follow-btn is-following" aria-pressed="true"
          aria-label="已关注 张伟，点击取消关注">
    已关注
  </button>
  <button type="button" class="wb-follow-btn" disabled aria-disabled="true">
    对方已设置隐私
  </button>
  <button type="button" class="wb-follow-btn is-loading"
          aria-busy="true" aria-live="polite">
    <span class="wb-loading" aria-hidden="true"></span>
    <span class="wb-follow-btn__label">正在提交</span>
  </button>
</div>
```

**React：**

```jsx
const followCss = `
.wb-follow-btn{
  display: inline-flex; align-items: center; justify-content: center;
  height: 28px; padding: 0 12px;
  background: var(--wb-brand);
  color: var(--wb-text-anti);
  border: 1px solid var(--wb-brand);
  border-radius: var(--wb-radius-sm);
  font-size: 12px; font-weight: 700; line-height: 1;
  cursor: pointer;
}
.wb-follow-btn:hover{ background: var(--wb-brand-hover); border-color: var(--wb-brand-hover); }
.wb-follow-btn.is-following{
  background: var(--wb-bg-container);
  color: var(--wb-text-tertiary);
  border-color: var(--wb-border);
}
.wb-follow-btn:disabled{
  background: var(--wb-bg-hover-fill);
  color: var(--wb-text-tertiary);
  border-color: var(--wb-border);
  cursor: not-allowed;
}
.wb-follow-btn.is-loading{ pointer-events: none; opacity: .8; }
`;

export function WbFollowBtn({
  following = false, loading = false, disabled = false,
  name = '张伟', onToggle, ...rest
}) {
  const cls = [
    'wb-follow-btn',
    following && 'is-following',
    loading && 'is-loading',
  ].filter(Boolean).join(' ');

  return (
    <>
      <style>{followCss}</style>
      <button
        type="button"
        className={cls}
        disabled={disabled || loading}
        aria-pressed={following}
        aria-busy={loading || undefined}
        aria-disabled={disabled || undefined}
        aria-label={following ? `已关注 ${name}，点击取消关注` : `关注 ${name}`}
        onClick={disabled || loading ? undefined : onToggle}
        {...rest}
      >
        {loading && <span className="wb-loading" aria-hidden="true" />}
        <span className="wb-follow-btn__label">
          {loading ? '正在提交' : following ? '已关注' : '加关注'}
        </span>
      </button>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  following: { type: Boolean, default: false },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  name: { type: String, default: '张伟' }
}), {})
const emit = defineEmits(['toggle'])
function onToggle () {
  if (props.disabled || props.loading) return
  emit('toggle', !props.following)
}
</script>

<template>
  <button
    type="button"
    class="wb-follow-btn"
    :class="{ 'is-following': following, 'is-loading': loading }"
    :disabled="disabled || loading"
    :aria-pressed="following"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    :aria-label="following ? `已关注 ${name}，点击取消关注` : `关注 ${name}`"
    @click="onToggle"
  >
    <span v-if="loading" class="wb-loading" aria-hidden="true"></span>
    <span class="wb-follow-btn__label">
      {{ loading ? '正在提交' : following ? '已关注' : '加关注' }}
    </span>
  </button>
</template>

<style scoped>
.wb-follow-btn{
  display: inline-flex; align-items: center; justify-content: center;
  height: 28px; padding: 0 12px;
  background: var(--wb-brand);
  color: var(--wb-text-anti);
  border: 1px solid var(--wb-brand);
  border-radius: var(--wb-radius-sm);
  font-size: 12px; font-weight: 700; line-height: 1;
  cursor: pointer;
}
.wb-follow-btn:hover{ background: var(--wb-brand-hover); border-color: var(--wb-brand-hover); }
.wb-follow-btn.is-following{
  background: var(--wb-bg-container);
  color: var(--wb-text-tertiary);
  border-color: var(--wb-border);
}
.wb-follow-btn:disabled{
  background: var(--wb-bg-hover-fill);
  color: var(--wb-text-tertiary);
  border-color: var(--wb-border);
  cursor: not-allowed;
}
.wb-follow-btn.is-loading{ pointer-events: none; opacity: .8; }
</style>
```

- 按钮文案必须描述动作本身（加关注 / 已关注 / 互相关注），禁止使用「确定」这类无信息量文案——官方 2011 版规范原文要求。
- 应用内必须使用新浪微博统一按钮样式，第三方应用不得自定义按钮皮肤（官方规范 A5 / B5）。
- 高度 28px 为推荐值，官方未公开按钮高度 token，需人工复核。

### 博文卡片 Feed Card

信息流的最小单元：白色容器落在 #F2F2F2 灰底上，靠 1px #E6E6E6 分割线与 10/15/20px 栅格单元切分。

| 状态 | 表现 |
|---|---|
| default | 白底 #FFFFFF，描边 #E6E6E6 1px，内边距取 15px 栅格单元 |
| hover | 官方未公开，需人工复核（推荐：背景不变，操作图标由 #939393 提亮到 #636363） |
| expanded（展开全文） | 正文区高度随内容增长，展开按钮使用 link-blue #0C73C2 文字按钮 |

```css
.feed-card{
  background:#FFFFFF;
  border-bottom:1px solid #E6E6E6;
  padding:15px 20px;
}
.feed-card .meta{font-size:12px;color:#939393;line-height:1.4}
.feed-card .body{font-size:12px;color:#333333;line-height:1.6;margin-top:10px}
.feed-card .topic{color:#0C73C2}
```

**HTML 结构：**

```html
<article class="wb-feed-card" aria-labelledby="wb-card-1">
  <header class="wb-feed-card__hd">
    <a class="wb-feed-card__author" href="/u/1234567890">张伟</a>
    <span class="wb-feed-card__meta">
      <time datetime="2026-11-20T18:42">今天 18:42</time>
      <span class="wb-feed-card__from">来自 微博网页版</span>
    </span>
  </header>
  <div class="wb-feed-card__bd">
    <p class="wb-feed-card__text">
      新版信息流改完了，卡片间距统一走 20px 栅格单元。
      <a class="wb-feed-card__topic" href="/topic/设计评审">#设计评审#</a>
    </p>
  </div>
  <footer class="wb-feed-card__ft" role="group" aria-label="博文操作">
    <button type="button" class="wb-feed-card__act" aria-label="转发 128">
      转发 <span class="wb-count">128</span>
    </button>
    <button type="button" class="wb-feed-card__act" aria-label="评论 36">
      评论 <span class="wb-count">36</span>
    </button>
    <button type="button" class="wb-feed-card__act" aria-pressed="false" aria-label="点赞 512">
      赞 <span class="wb-count">512</span>
    </button>
  </footer>
</article>
```

**React：**

```jsx
const cardCss = `
.wb-feed-card{
  background: var(--wb-bg-container);
  border-bottom: 1px solid var(--wb-border);
  padding: 15px 20px;
}
.wb-feed-card__author{ color: var(--wb-text-primary); font-size: 12px; font-weight: 700; }
.wb-feed-card__meta{ color: var(--wb-text-tertiary); font-size: 12px; line-height: 1.4; }
.wb-feed-card__text{
  color: var(--wb-text-primary); font-size: 12px; line-height: 1.6; margin-top: 10px;
}
.wb-feed-card__topic{ color: var(--wb-link); }
.wb-feed-card__act{
  background: transparent; border: 0; padding: 0;
  color: var(--wb-text-secondary); font-size: 12px; cursor: pointer;
}
.wb-feed-card__act:hover{ color: var(--wb-brand-hover); }
.wb-feed-card__act:disabled{ color: var(--wb-text-tertiary); cursor: not-allowed; }
.wb-feed-card__topic{ color: var(--wb-link); }
.wb-count{ font-family: Arial, Tahoma, "Helvetica Neue", sans-serif; }
`;

export function WbFeedCard({
  author = '张伟', time = '今天 18:42', from = '来自 微博网页版',
  text = '新版信息流改完了，卡片间距统一走 20px 栅格单元。',
  topic = '设计评审',
  repost = 128, comment = 36, like = 512,
  liked = false, loading = false, disabled = false, onAct,
}) {
  return (
    <>
      <style>{cardCss}</style>
      <article className="wb-feed-card" aria-busy={loading || undefined}>
        <header className="wb-feed-card__hd">
          <a className="wb-feed-card__author" href="/u/1234567890">{author}</a>
          <span className="wb-feed-card__meta">
            <time>{time}</time>
            <span className="wb-feed-card__from">{from}</span>
          </span>
        </header>
        <div className="wb-feed-card__bd">
          <p className="wb-feed-card__text">
            {loading ? '正在加载博文…' : text}
            <a className="wb-feed-card__topic" href="/topic/设计评审">{`#${topic}#`}</a>
          </p>
        </div>
        <footer className="wb-feed-card__ft" role="group" aria-label="博文操作">
          <button type="button" className="wb-feed-card__act" disabled={disabled || loading}
                  onClick={() => onAct && onAct('repost')}>
            转发 <span className="wb-count">{repost}</span>
          </button>
          <button type="button" className="wb-feed-card__act" disabled={disabled || loading}
                  onClick={() => onAct && onAct('comment')}>
            评论 <span className="wb-count">{comment}</span>
          </button>
          <button type="button" className="wb-feed-card__act" disabled={disabled || loading}
                  aria-pressed={liked} onClick={() => onAct && onAct('like')}>
            赞 <span className="wb-count">{like}</span>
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
  author: { type: String, default: '张伟' },
  time: { type: String, default: '今天 18:42' },
  from: { type: String, default: '来自 微博网页版' },
  text: { type: String, default: '新版信息流改完了，卡片间距统一走 20px 栅格单元。' },
  topic: { type: String, default: '设计评审' },
  repost: { type: Number, default: 128 },
  comment: { type: Number, default: 36 },
  like: { type: Number, default: 512 },
  liked: { type: Boolean, default: false },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['act'])
function onAct (type) {
  if (props.disabled || props.loading) return
  emit('act', type)
}
</script>

<template>
  <article class="wb-feed-card" :aria-busy="loading || undefined">
    <header class="wb-feed-card__hd">
      <a class="wb-feed-card__author" href="/u/1234567890">{{ author }}</a>
      <span class="wb-feed-card__meta">
        <time>{{ time }}</time>
        <span class="wb-feed-card__from">{{ from }}</span>
      </span>
    </header>
    <div class="wb-feed-card__bd">
      <p class="wb-feed-card__text">
        {{ loading ? '正在加载博文…' : text }}
        <a class="wb-feed-card__topic" href="/topic/设计评审">{{ `#${topic}#` }}</a>
      </p>
    </div>
    <footer class="wb-feed-card__ft" role="group" aria-label="博文操作">
      <button type="button" class="wb-feed-card__act" :disabled="disabled || loading"
              @click="onAct('repost')">
        转发 <span class="wb-count">{{ repost }}</span>
      </button>
      <button type="button" class="wb-feed-card__act" :disabled="disabled || loading"
              @click="onAct('comment')">
        评论 <span class="wb-count">{{ comment }}</span>
      </button>
      <button type="button" class="wb-feed-card__act" :disabled="disabled || loading"
              :aria-pressed="liked" @click="onAct('like')">
        赞 <span class="wb-count">{{ like }}</span>
      </button>
    </footer>
  </article>
</template>

<style scoped>
.wb-feed-card{
  background: var(--wb-bg-container);
  border-bottom: 1px solid var(--wb-border);
  padding: 15px 20px;
}
.wb-feed-card__author{ color: var(--wb-text-primary); font-size: 12px; font-weight: 700; }
.wb-feed-card__meta{ color: var(--wb-text-tertiary); font-size: 12px; line-height: 1.4; }
.wb-feed-card__text{
  color: var(--wb-text-primary); font-size: 12px; line-height: 1.6; margin-top: 10px;
}
.wb-feed-card__topic{ color: var(--wb-link); }
.wb-feed-card__act{
  background: transparent; border: 0; padding: 0;
  color: var(--wb-text-secondary); font-size: 12px; cursor: pointer;
}
.wb-feed-card__act:hover{ color: var(--wb-brand-hover); }
.wb-feed-card__act:disabled{ color: var(--wb-text-tertiary); cursor: not-allowed; }
.wb-feed-card__topic{ color: var(--wb-link); }
.wb-count{ font-family: Arial, Tahoma, "Helvetica Neue", sans-serif; }
</style>
```

- 卡片之间不投影，层级完全由 #F2F2F2 灰底与 #FFFFFF 容器的色差承担。
- 官方明确要求禁止漂浮层、漂浮图标等干扰型交互效果，因此卡片上不得出现浮动操作条。
- 内边距取官方栅格单元 15px（模块内）与 20px（模块间），不使用 8/12/16 这类常见 Web 间距。

### 顶部导航条 Top Navigation

官方视觉规范 B3.1 唯一给出精确高度的组件：顶部导航居中，高度 25px。

| 状态 | 表现 |
|---|---|
| default | 导航项文字 12px #636363；条高锁定 25px（官方给定） |
| selected | 当前页导航项使用品牌橙 #FF8200（官方 CSS .text-brand） |
| hover | 官方未公开，需人工复核 |

```css
.topbar{
  height:25px;line-height:25px;
  display:flex;justify-content:center;align-items:center;
  background:#FFFFFF;border-bottom:1px solid #E6E6E6;
  font-size:12px;color:#636363;
}
.topbar .item.on{color:#FF8200}
```

**HTML 结构：**

```html
<nav class="wb-topbar" aria-label="微博主导航">
  <a class="wb-topbar__item is-on" href="/home" aria-current="page">首页</a>
  <a class="wb-topbar__item" href="/explore">发现</a>
  <a class="wb-topbar__item" href="/hot">热搜</a>
  <a class="wb-topbar__item" href="/msg">消息</a>
  <form class="wb-topbar__search" role="search" aria-label="搜索微博">
    <label class="wb-sr-only" for="wb-search-input">搜索微博</label>
    <input id="wb-search-input" class="wb-topbar__input" type="search"
           placeholder="搜索微博、话题或用户">
    <button type="submit" class="wb-topbar__submit" aria-label="搜索">搜索</button>
  </form>
  <a class="wb-topbar__item" href="/profile">我的</a>
  <button type="button" class="wb-topbar__item" aria-haspopup="true"
          aria-expanded="false" aria-controls="wb-topbar-menu">
    更多
  </button>
  <ul id="wb-topbar-menu" class="wb-topbar__menu" role="menu" hidden>
    <li role="none"><a role="menuitem" href="/settings">账号设置</a></li>
    <li role="none"><a role="menuitem" href="/logout">退出登录</a></li>
  </ul>
</nav>
```

**React：**

```jsx
const topbarCss = `
.wb-topbar{
  height: 25px; line-height: 25px;
  display: flex; align-items: center; gap: 15px;
  background: var(--wb-bg-container);
  border-bottom: 1px solid var(--wb-border);
  font-size: 12px; color: var(--wb-text-secondary);
}
.wb-topbar__item{ color: var(--wb-text-secondary); text-decoration: none; }
.wb-topbar__item.is-on{ color: var(--wb-brand); }
.wb-topbar__input{
  height: 20px; padding: 0 8px;
  border: 1px solid var(--wb-border);
  border-radius: var(--wb-radius-lg);
  background: var(--wb-bg-topbar);
  color: var(--wb-text-primary); font-size: 12px;
}
.wb-topbar__submit{
  height: 20px; padding: 0 10px; border: 0;
  background: var(--wb-brand); color: var(--wb-text-anti);
  border-radius: var(--wb-radius-lg); font-size: 12px; cursor: pointer;
}
.wb-topbar__submit:disabled{ background: var(--wb-border); color: var(--wb-text-tertiary); }
`;

export function WbTopbar({
  items = ['首页', '发现', '热搜', '消息'],
  active = '首页',
  loading = false,
  disabled = false,
  onSearch,
}) {
  return (
    <>
      <style>{topbarCss}</style>
      <nav className="wb-topbar" aria-label="微博主导航" aria-busy={loading || undefined}>
        {items.map((it) => (
          <a
            key={it}
            className={'wb-topbar__item' + (it === active ? ' is-on' : '')}
            href={'/' + it}
            aria-current={it === active ? 'page' : undefined}
          >
            {it}
          </a>
        ))}
        <form
          className="wb-topbar__search"
          role="search"
          aria-label="搜索微博"
          onSubmit={(e) => { e.preventDefault(); if (!disabled && !loading) onSearch && onSearch(); }}
        >
          <label className="wb-sr-only" htmlFor="wb-search-input">搜索微博</label>
          <input id="wb-search-input" className="wb-topbar__input" type="search"
                 placeholder="搜索微博、话题或用户" disabled={disabled} />
          <button type="submit" className="wb-topbar__submit" disabled={disabled || loading}>
            {loading ? '搜索中…' : '搜索'}
          </button>
        </form>
      </nav>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  items: { type: Array, default: () => ['首页', '发现', '热搜', '消息'] },
  active: { type: String, default: '首页' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['search'])
function onSubmit () {
  if (props.disabled || props.loading) return
  emit('search')
}
</script>

<template>
  <nav class="wb-topbar" aria-label="微博主导航" :aria-busy="loading || undefined">
    <a
      v-for="it in items"
      :key="it"
      class="wb-topbar__item"
      :class="{ 'is-on': it === active }"
      :href="'/' + it"
      :aria-current="it === active ? 'page' : undefined"
    >{{ it }}</a>
    <form class="wb-topbar__search" role="search" aria-label="搜索微博" @submit.prevent="onSubmit">
      <label class="wb-sr-only" for="wb-search-input">搜索微博</label>
      <input id="wb-search-input" class="wb-topbar__input" type="search"
             placeholder="搜索微博、话题或用户" :disabled="disabled">
      <button type="submit" class="wb-topbar__submit" :disabled="disabled || loading">
        {{ loading ? '搜索中…' : '搜索' }}
      </button>
    </form>
  </nav>
</template>

<style scoped>
.wb-topbar{
  height: 25px; line-height: 25px;
  display: flex; align-items: center; gap: 15px;
  background: var(--wb-bg-container);
  border-bottom: 1px solid var(--wb-border);
  font-size: 12px; color: var(--wb-text-secondary);
}
.wb-topbar__item{ color: var(--wb-text-secondary); text-decoration: none; }
.wb-topbar__item.is-on{ color: var(--wb-brand); }
.wb-topbar__input{
  height: 20px; padding: 0 8px;
  border: 1px solid var(--wb-border);
  border-radius: var(--wb-radius-lg);
  background: var(--wb-bg-topbar);
  color: var(--wb-text-primary); font-size: 12px;
}
.wb-topbar__submit{
  height: 20px; padding: 0 10px; border: 0;
  background: var(--wb-brand); color: var(--wb-text-anti);
  border-radius: var(--wb-radius-lg); font-size: 12px; cursor: pointer;
}
.wb-topbar__submit:disabled{ background: var(--wb-border); color: var(--wb-text-tertiary); }
</style>
```

- 25px 高度是官方一手数据，不要为了「更好看」改成 44px / 48px——那会破坏微博的密度性格。
- 第三方应用应直接调用微博简版顶导，不得自行重写（官方规范 A3.2）。
- 顶导底色官方未公开，本例使用 #FFFFFF 为推荐值，需人工复核。

### 对话框与弹层 Dialog & Popover

官方交互规范 A5.3 与视觉规范 B7 给出了完整的结构与尺寸约束：对话框必须含标题、X 按钮、内容和命令；标题和内容左对齐，关闭和命令右对齐。

| 状态 | 表现 |
|---|---|
| 信息类对话框 | 内容区为文本，文本左侧必须有类型图标（删除 / 确认 / 警告使用不同图标做类型区分）——官方明文要求 |
| 任务类对话框 | 内容区为对象选择或表单填写，命令区必须含有关闭对话框的操作 |
| 模态对话框 | 强制压黑背景（官方 B7.1 单独出图），压黑色值官方未公开，需人工复核 |
| 不带命令弹层 | 自动消失，文案不是用户必须看到的；带命令弹层用于任务类行为 |

```css
.dialog{
  background:#FFFFFF;
  border:1px solid #E6E6E6;
  /* 圆角与阴影官方未公开，需人工复核 */
}
.dialog .hd{display:flex;justify-content:space-between;align-items:center;
  padding:15px 20px;font-size:14px;font-weight:700;color:#333333;text-align:left}
.dialog .bd{padding:0 20px 15px;font-size:12px;color:#636363;text-align:left}
.dialog .ft{display:flex;justify-content:flex-end;gap:10px;padding:10px 20px 15px}
.popover{position:absolute;background:#FFFFFF;border:1px solid #E6E6E6}
```

**HTML 结构：**

```html
<div class="wb-dialog" role="dialog" aria-modal="true"
     aria-labelledby="wb-dlg-title" aria-describedby="wb-dlg-desc">
  <div class="wb-dialog__hd">
    <h2 id="wb-dlg-title" class="wb-dialog__title">确认取消关注</h2>
    <button type="button" class="wb-dialog__close" aria-label="关闭对话框">关闭</button>
  </div>
  <div class="wb-dialog__bd">
    <p id="wb-dlg-desc">取消关注后，你将不再看到「张伟」的微博更新。</p>
  </div>
  <div class="wb-dialog__ft" role="group" aria-label="对话框操作">
    <button type="button" class="wb-btn">取消</button>
    <button type="button" class="wb-btn wb-btn--brand">确认取消关注</button>
  </div>
</div>
<div class="wb-popover" role="tooltip" id="wb-tip-1">
  <p class="wb-popover__text">转发到我的微博</p>
</div>
```

- 对话框高度不允许太高以至超出用户屏幕之外（官方明文要求）。
- 命令区必须含有关闭对话框的操作——不可只提供「确定」。
- 弹层必须出现在操作对象附近，而不是屏幕居中。
- 圆角与阴影 token 官方完全未公开，本例留空，需人工复核。

### 提示框 Toast / Alert

官方 2011 版规范给出两档固定宽度：370px（弹出式，醒目但有干扰）与 120px（轻型提示，几秒后自动消失）。

| 状态 | 表现 |
|---|---|
| 第一类 370px | 弹出式提示，尺寸较大；适用于需要明确操作结果、或父级操作已是弹出层时直接替换原操作层 |
| 第二类 120px | 轻型提示，操作成功/失败后浮出，几秒后自动消失；应置于需要反馈效果的操作按钮旁边 |
| success / fail 语义色 | 官方未公开成功/失败色值，需人工复核 |

```css
.toast-lg{width:370px;background:#FFFFFF;border:1px solid #E6E6E6;
  padding:15px 20px;font-size:12px;color:#333333}
.toast-sm{width:120px;background:#FFFFFF;border:1px solid #E6E6E6;
  padding:10px;text-align:center;font-size:12px;color:#333333}
```

**HTML 结构：**

```html
<div class="wb-toast wb-toast--lg" role="alert" aria-live="assertive">
  <p class="wb-toast__title">发布失败</p>
  <p class="wb-toast__desc">正文超过 2000 字，请删减后重试。</p>
  <ul class="wb-toast__list">
    <li>当前正文 2143 字</li>
    <li>超出 143 字</li>
  </ul>
  <div class="wb-toast__ft">
    <button type="button" class="wb-btn">稍后再发</button>
    <button type="button" class="wb-btn wb-btn--brand">我知道了</button>
  </div>
</div>
<div class="wb-toast wb-toast--sm" role="status" aria-live="polite">
  <p class="wb-toast__text">已收藏</p>
</div>
<div class="wb-toast wb-toast--sm" role="status" aria-live="polite" aria-busy="true">
  <p class="wb-toast__text">正在发布…</p>
</div>
```

- 370px 与 120px 是官方给定的固定宽度，不要用 300px / 200px 这类随意值。
- 120px 轻型提示的文案不是用户必须看到的，因此不得承载关键信息。
- 官方未公开 Toast 背景色与阴影，本例使用白色容器 + 描边为推荐值，需人工复核。

### 微博发布器 Publisher

官方 2011 版规范给定精确尺寸：宽度 490px，高度 215px（无图片）或 350px（含图片）。第三方应用必须直接调用官方发布器，元素不允许修改。

| 状态 | 表现 |
|---|---|
| 无图态 | 490×215px |
| 含图态 | 490×350px |
| 发布按钮禁用态 | 官方未公开，需人工复核 |

```css
.publisher{width:490px;height:215px;background:#FFFFFF;border:1px solid #E6E6E6}
.publisher.has-image{height:350px}
```

**HTML 结构：**

```html
<form class="wb-publisher" aria-label="发布微博">
  <label class="wb-sr-only" for="wb-pub-input">发布微博正文</label>
  <textarea id="wb-pub-input" class="wb-publisher__input" rows="6"
            maxlength="2000" aria-describedby="wb-pub-count"
            placeholder="分享新鲜事…">新版信息流改完了，卡片间距统一走 20px 栅格单元。#设计评审#</textarea>
  <div class="wb-publisher__toolbar" role="group" aria-label="发布工具">
    <button type="button" class="wb-publisher__tool" aria-label="添加图片">图片</button>
    <button type="button" class="wb-publisher__tool" aria-label="添加话题">话题</button>
    <button type="button" class="wb-publisher__tool" aria-label="添加表情">表情</button>
    <span id="wb-pub-count" class="wb-publisher__count" aria-live="polite">剩余 1972 字</span>
    <button type="submit" class="wb-btn wb-btn--brand">发布</button>
  </div>
</form>
<form class="wb-publisher has-image" aria-label="发布带图微博">
  <label class="wb-sr-only" for="wb-pub-input-2">发布微博正文</label>
  <textarea id="wb-pub-input-2" class="wb-publisher__input" rows="4"
            placeholder="分享新鲜事…"></textarea>
  <ul class="wb-publisher__thumbs" aria-label="已添加 3 张图片">
    <li class="wb-publisher__thumb"><img src="/img/1.jpg" alt="设计稿首页截图"></li>
    <li class="wb-publisher__thumb"><img src="/img/2.jpg" alt="设计稿列表页截图"></li>
    <li class="wb-publisher__thumb"><img src="/img/3.jpg" alt="设计稿深色模式截图"></li>
  </ul>
  <div class="wb-publisher__toolbar">
    <button type="submit" class="wb-btn wb-btn--brand">发布</button>
  </div>
</form>
```

- 第三方产品中需要分享微博的地方必须调用微博发布器，该发布器中的元素不允许修改（官方规范 A5.2）。
- 490×215 / 490×350 是官方一手尺寸数据。
- 好友选择器同理固定为 425×435px。

### 应用图标 App Icon

官方 2011 版规范给出两档图标尺寸，并明确禁止装饰性效果。

| 状态 | 表现 |
|---|---|
| 80×80 | 用于应用详情页面；微博会在提供的图标上加统一边框形成最终图标 |
| 16×16 | 用于应用浮动层预览；必须重新设计，不能由大尺寸图标缩小获得（官方明文要求） |
| 效果约束 | 无需添加任何装饰性效果，如高光、圆角等（官方明文要求） |

```css
.app-icon{width:80px;height:80px;/* 无圆角、无高光、无渐变：官方明文禁止装饰性效果 */}
.app-icon-sm{width:16px;height:16px}
```

**HTML 结构：**

```html
<ul class="wb-app-icons" aria-label="应用图标">
  <li class="wb-app-icon">
    <img class="wb-app-icon__img" src="/app/80.png" width="80" height="80"
         alt="天气小助手应用图标">
    <span class="wb-app-icon__name">天气小助手</span>
  </li>
  <li class="wb-app-icon">
    <img class="wb-app-icon__img" src="/app/80b.png" width="80" height="80"
         alt="记账本应用图标">
    <span class="wb-app-icon__name">记账本</span>
  </li>
  <li class="wb-app-icon wb-app-icon--sm">
    <img class="wb-app-icon__img" src="/app/16.png" width="16" height="16"
         alt="天气小助手页卡图标">
  </li>
  <li class="wb-app-icon wb-app-icon--sm">
    <img class="wb-app-icon__img" src="/app/16b.png" width="16" height="16"
         alt="记账本页卡图标">
  </li>
</ul>
```

- 图标设计中请避免使用任何与新浪相关的图案（官方明文要求）。
- 16×16 必须重新绘制，禁止直接缩放 80×80。
- 个人主页页卡 icon 高度限定 20px，含投影应在 22×22px 以内（官方 B6.1）。

### 宿主环境规范

微博的宿主环境分两层：**微博开放平台应用**（官方 2011 版《平台应用设计规范》与 2014 版《应用设计规范》两份文档给出画布、栅格、版式与图标尺寸）与**微博 Web**（官方登录页生产 CSS 给出可直接引用的类名体系与色值）。下面区分「官方可核实」与「官方未公开、需人工复核」两类数值。

#### 微博开放平台应用（官方 2011 / 2014 版规范）

以下数值全部来自官方两份设计规范明文，可直接引用；规范本身只覆盖桌面 Web 端。

| 项 | 值 | 说明 |
|---|---|---|
| 应用画布 | `宽 760px × 高 600px—2000px` | 第三方应用画布宽度 760px、高度 600px—2000px（2011 版平台应用规范） |
| 应用内版块栅格 | `版块横向距离 25px / 版块之间 10px` | 2011 版应用内栅格：每个版块的横向距离 25px，版块之间的横向距离 10px |
| 栅格单元三色 | `绿 10px / 红 15px / 紫 20px` | 官方视觉规范用三种单元块定义所有间距：绿色 = 10px、红色 = 15px、紫色 = 20px；单元块填充色值官方未公开，**需人工复核** |
| 模数单位 | `30px` | 在栅格基础上做整体变化，例如 720/260 这样的两栏 |
| 顶部导航高度 | `25px` | 官方 B3.1 明文给定；顶导文字行高锁死为 25px |
| 两栏版式 | `560-20-380` | 主内容 560px、中缝 20px、侧栏 380px（官方 B6.2） |
| 通栏版式 | `940px` | 官方 B6.2 给定；窄于 980px 时应转为流式宽度 |
| 三栏版式 | `左导航 / 中主内容 / 右推荐帮助` | 次要内容一律放右栏（官方 B6.2） |
| 应用图标 | `80×80px 与 16×16px` | 官方给定两档图标尺寸；官方明文禁止高光、圆角、水晶、发光等装饰性效果 |
| 页卡 icon | `高度 20px，含投影 ≤ 22×22px` | 个人主页页卡 icon 限定高度 20px，高度含投影应在 22×22px 以内——这是官方全文唯一提及投影的地方 |
| 发布器 | `490×215px / 带图 490×350px` | 官方给定两档发布器尺寸（见「微博发布器」组件） |
| 提示框 | `370px（宽）/ 120px（宽）` | 官方给定大、小两档提示框宽度（见「提示框 Toast / Alert」组件） |
| Logo 延展 | `≤ 20%` | 官方 Logo 规范要求延展不超过原标识的 20%；官方同时要求「轻薄化、平面化，避免过重的渐变质感、水晶和发光」 |
| 漂浮层 | `官方禁止` | 官方禁止事项第 5 条明文禁止漂浮层、漂浮图标等干扰型交互效果 |
| 强制五段式框架 | `顶导 / 页头 / 内容 / 底导 / 页尾` | 官方交互规范 A3.1 要求第三方产品严格包含五部分；顶导与页尾直接调用微博接口 |

```css
/* 开放平台应用宿主：760px 画布 + 25px 顶导 + 560-20-380 两栏 */
.wb-app{
  width: 760px;                       /* 官方画布宽度 */
  min-height: 600px;                  /* 官方画布高度下限，上限 2000px */
  margin: 0 auto;
  background: var(--wb-bg-page);      /* #F2F2F2 */
}
.wb-app__topbar{ height: 25px; line-height: 25px; }
.wb-app__main{ display: flex; gap: 20px; }   /* 中缝 20px */
.wb-app__col-main{ width: 560px; }
.wb-app__col-side{ width: 380px; }
.wb-app__block{ padding: 0 25px; }           /* 版块横向距离 25px */
.wb-app__block + .wb-app__block{ margin-top: 10px; }
```

- 应用内容区只有两种版式：内嵌个人主页收敛为 560-20-380 两栏与 940 通栏；不要自造第三种分栏。
- 间距只走 10 / 15 / 20px 三档栅格单元与 30px 模数，不要引入 8px / 12px / 16px 这类通用 Web 间距。
- 一级页面必须用标准页头，二级页面用窄版页头；官方明文「产品页面不可以只使用窄版页头」。
- 图标禁止装饰性效果，Logo 延展不超过 20%，全站不得出现漂浮层。

#### 微博 Web（官方登录页生产 CSS 类名体系）

以下类名与数值全部来自官方登录页生产样式表 `ajax-CN6SsZgn.css`（本次实抓，HTTP 200），可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| 品牌色类名 | `.bg-brand / .text-brand / .border-brand = #FF8200` | 官方 CSS 中 `.bg-brand` / `.text-brand` / `.border-brand` 均为 rgb(255 130 0) = #FF8200 |
| 品牌 hover 类名 | `.hover:bg-brandhover = #FF5900` | 官方 CSS `.hover:bg-brandhover` 与 `.active:bg-brandhover` 均为 rgb(255 89 0)；**这是官方一手值，不是推导值** |
| 主要文字类名 | `.text-main = #333333` | 正文主色，与第三方实测值一致 |
| 次要文字类名 | `.text-mainb = #636363` | 官方值；原第三方值 #666666 与官方不符，已更正 |
| 三级文字类名 | `.text-sub = #939393` | 官方值；原第三方值 #999999 与官方不符，已更正 |
| 分割线类名 | `.border-lineb = #E6E6E6 / .border-line = #F2F2F2` | 官方两档分割线；原第三方值 #D9D9D9 与官方不符，已更正 |
| 背景类名 | `.bg-line = #F2F2F2 / .bg-card = #FFFFFF / .bg-cardin = #F9F9F9` | 页面灰底 / 白色容器 / 次级容器；`.hover:bg-cardin` 同为 #F9F9F9 |
| 圆角类名 | `.rounded-sm 2px / .rounded-lg 8px / .rounded-[12px] / .rounded-[22px] / .rounded-full 9999px` | 官方 CSS 给出五档圆角；**官方未按组件区分圆角，组件级映射需人工复核** |
| 阴影类名 | `.shadow-sm / .shadow` | `.shadow-sm` = 0 1px 2px 0 rgb(0 0 0/.05)；`.shadow` = 0 1px 3px 0 rgb(0 0 0/.1), 0 1px 2px -1px rgb(0 0 0/.1)；**组件级阴影分级需人工复核** |
| 响应式断点 | `未定义` | 官方两份设计规范均只定义桌面 Web 端布局，未给出任何响应式断点；官方登录页 CSS 亦未声明 `@media` 断点 |

```css
/* 微博 Web 宿主：变量与官方登录页 CSS 类名体系一一对应 */
:root{
  --wb-brand: #FF8200;          --wb-brand-hover: #FF5900;
  --wb-text-primary: #333333;   --wb-text-secondary: #636363;
  --wb-text-tertiary: #939393;  --wb-text-anti: #FFFFFF;
  --wb-bg-page: #F2F2F2;        --wb-bg-container: #FFFFFF;
  --wb-bg-topbar: #F9F9F9;      --wb-bg-hover-fill: #F9F9F9;
  --wb-border: #E6E6E6;         --wb-border-hairline: #F2F2F2;
  --wb-link: #0C73C2;           /* 第三方来源，需人工复核 */
  --wb-radius-sm: 2px;          --wb-radius-lg: 8px;
}
.wb-page{ background: var(--wb-bg-page); }        /* 官方 .bg-line #F2F2F2 */
.wb-card{ background: var(--wb-bg-container); }   /* 官方 .bg-card #FFFFFF */
.wb-cardin{ background: var(--wb-bg-topbar); }    /* 官方 .bg-cardin #F9F9F9 */
.wb-text-main{ color: var(--wb-text-primary); }   /* 官方 .text-main #333333 */
.wb-text-mainb{ color: var(--wb-text-secondary); }/* 官方 .text-mainb #636363 */
.wb-text-sub{ color: var(--wb-text-tertiary); }   /* 官方 .text-sub #939393 */
.wb-border-lineb{ border-color: var(--wb-border); }/* 官方 .border-lineb #E6E6E6 */
.wb-bg-brand{ background: var(--wb-brand); }      /* 官方 .bg-brand #FF8200 */
.wb-rounded-sm{ border-radius: var(--wb-radius-sm); }   /* 2px */
.wb-rounded-lg{ border-radius: var(--wb-radius-lg); }   /* 8px */
```

- 官方类名体系可以直接复用：`.bg-brand` / `.text-brand` / `.text-mainb` / `.text-sub` / `.border-lineb` / `.bg-cardin` / `.rounded-sm` / `.rounded-lg` / `.shadow-sm` 都有官方一手色值。
- hover 用官方 `#FF5900`，不要自己按品牌橙推导暗一档——官方 CSS 已给出 `.hover:bg-brandhover`。
- 官方**无 `@media`**：不要假设存在内置断点，窄屏适配由外层容器自行收敛。
- 圆角与阴影官方只给了档位、没有给组件映射，组件级取值**需人工复核**。

## 5. Layout Principles

微博的布局是一套 30px 模数栅格：官方视觉规范用绿 10px、红 15px、紫 20px 三种单元块定义所有间距，再以 30px 为模数单位做整体变化（例如 720/260 这样的两栏）。内容区官方给出四种版式：三栏版（左导航 / 中主内容 / 右推荐帮助）、两栏版-左窄右宽、两栏版-左宽右窄、通栏版。内嵌微博个人主页的应用内容区则收敛为两种：560-20-380 的两栏与 940 的通栏。

框架是强制五段式：官方交互规范 A3.1 要求第三方产品严格包含「微博顶导、页头、内容、底导、微博页尾」五部分，其中顶导和页尾直接调用微博接口，页头、内容、底导由开发者按框架原则自行设计。页头有两档：标准页头用于一级页面，窄版页头用于二级页面——官方明文规定「产品页面不可以只使用窄版页头，产品的一级页面也不可以使用窄版页头」。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| grid-10 | `10px` | 栅格绿色单元块：版块之间的横向距离、紧凑元素间距 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| grid-15 | `15px` | 栅格红色单元块：模块内部内边距、卡片内元素间距 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| grid-20 | `20px` | 栅格紫色单元块：模块之间的间距、卡片左右内边距 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| module-30 | `30px` | 模数单位：在栅格基础上做整体变化（如 720/260 两栏） | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| block-pad-25 | `25px` | 应用内每个版块的横向距离（2011 版平台应用规范栅格） | [来源](https://open.weibo.com/wiki/%E5%B9%B3%E5%8F%B0%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| block-gap-10 | `10px` | 应用内版块之间的横向距离（2011 版平台应用规范栅格） | [来源](https://open.weibo.com/wiki/%E5%B9%B3%E5%8F%B0%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| topbar-h | `25px` | 顶部导航条高度（官方 B3.1） | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| app-w | `760px` | 第三方应用画布宽度；高度 600px—2000px（2011 版规范） | [来源](https://open.weibo.com/wiki/%E5%B9%B3%E5%8F%B0%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |

### 栅格与容器

- 两栏版固定为 560-20-380：主内容 560px、中缝 20px、侧栏 380px（官方 B6.2）。
- 通栏版固定为 940px（官方 B6.2）。
- 三栏版结构为左导航 / 中主内容 / 右推荐与帮助，次要内容一律放右栏。
- 若上述分栏不满足需求，以 30px 为模数单位变化，例如 720/260。
- 第三方应用画布宽度 760px、高度 600px—2000px（2011 版规范）。
- 2011 版应用内栅格：版块横向距离 25px、版块之间横向距离 10px。
- 一级页面必须用标准页头，二级页面用窄版页头；禁止全站只用窄版页头。

### 留白哲学

- 纵向留白压缩到极限：顶导 25px，模块间距最大 20px，把屏幕高度全部让给信息流。
- 横向留白由栅格单元决定（10/15/20px），不使用 8px 栅格或 4px 基线这类通用 Web 习惯。
- 白卡与灰底之间不留阴影，靠 #F2F2F2 与 #FFFFFF 的色差本身就是「留白」。
- 模块之间的呼吸感来自 20px 紫色单元块，而不是放大字号或加宽行高。
- 官方明确禁止漂浮层与漂浮图标——留白必须靠栅格实现，不能靠浮动元素制造。

## 6. Depth & Elevation

微博几乎不使用投影来建立层级。官方《应用设计规范》全文没有给出任何阴影 token，卡片与卡片的区分由三种手段完成：灰底 #F2F2F2 与白容器 #FFFFFF 的色差、1px #E6E6E6 分割线、以及 10/15/20px 栅格间距。官方在 Logo 规范 B8.4 中更是直接写明「建议的设计风格为：轻薄化、平面化。应避免使用过重的渐变质感、水晶和发光」。

唯一被官方提及的投影出现在个人主页页卡 icon：「Icon 限定高度 20px，高度含投影应在 22×22px 以内」。这条数据反过来说明投影被严格限制在图标级元素，投影带来的额外尺寸开销不得超过 2px。模态对话框的「强制压黑背景」是官方给出的第二种深度手段——用遮罩而非投影表达层级，压黑色值官方未公开。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Level 0 页面底 | `background:#F2F2F2` | 全站最底层灰底，承载所有白卡（官方 CSS .bg-line / .bg-card / .border-lineb） | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| Level 1 容器 | `background:#FFFFFF; border-bottom:1px solid #E6E6E6` | 博文卡片、右侧模块、发布器、对话框——不投影 | [来源](https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css) |
| Level 2 弹层 | `background:#FFFFFF; border:1px solid #E6E6E6` | 操作对象附近的弹层、提示框（370px / 120px 两档） | [来源](https://open.weibo.com/wiki/%E5%B9%B3%E5%8F%B0%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| Level 3 模态 | `强制压黑背景遮罩（色值官方未公开，需人工复核）` | 模态对话框，官方 B7.1 单独出图定义 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |
| 图标投影（唯一例外） | `含投影总尺寸不得超过 22×22px（icon 本体 20px）` | 个人主页页卡 icon，仅此一处允许投影 | [来源](https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83) |

### 深色模式实现

微博的深色主题**在官方登录页生产 CSS 中有完整的一手 token**（`.dark:*` 前缀类名），不是推导：页面灰底 `.dark:bg-linedark` = #222222、容器 `.dark:bg-carddark` = #191919、次级容器 `.dark:bg-cardindark` = #131313，文字 `.dark:text-maindark` = #BFBFBF / `.dark:text-mainbdark` = #999999 / `.dark:text-subdark` = #797979，分割线 `.dark:border-linedark` = #222222 / `.dark:border-linebdark` = #151515，品牌色 `.dark:bg-branddark` = #EA8011、hover `.dark:hover:bg-brandhoverdark` = #E54F00。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`）

```css
/* 1. 浅色默认（官方登录页 CSS 一手值） */
:root, :root[data-theme='light']{
  --wb-brand: #FF8200;            /* 官方 .bg-brand */
  --wb-brand-hover: #FF5900;      /* 官方 .hover:bg-brandhover */
  --wb-text-primary: #333333;     /* 官方 .text-main */
  --wb-text-secondary: #636363;   /* 官方 .text-mainb */
  --wb-text-tertiary: #939393;    /* 官方 .text-sub */
  --wb-text-anti: #FFFFFF;
  --wb-bg-page: #F2F2F2;          /* 官方 .bg-line */
  --wb-bg-container: #FFFFFF;     /* 官方 .bg-card */
  --wb-bg-topbar: #F9F9F9;        /* 官方 .bg-cardin */
  --wb-border: #E6E6E6;           /* 官方 .border-lineb */
  --wb-border-hairline: #F2F2F2;  /* 官方 .border-line */
  --wb-bg-hover-fill: #F9F9F9;    /* 官方 .hover:bg-cardin */
  --wb-link: #0C73C2;             /* 第三方来源，需人工复核 */
  --wb-radius-sm: 2px;  --wb-radius-lg: 8px;  --wb-radius-12: 12px;
}

/* 2. 跟随系统深色（官方 .dark:* 一手值） */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --wb-brand: #EA8011;          /* 官方 .dark:bg-branddark */
    --wb-brand-hover: #E54F00;    /* 官方 .dark:hover:bg-brandhoverdark */
    --wb-text-primary: #BFBFBF;   /* 官方 .dark:text-maindark */
    --wb-text-secondary: #999999; /* 官方 .dark:text-mainbdark */
    --wb-text-tertiary: #797979;  /* 官方 .dark:text-subdark */
    --wb-text-anti: #FFFFFF;
    --wb-bg-page: #222222;        /* 官方 .dark:bg-linedark */
    --wb-bg-container: #191919;   /* 官方 .dark:bg-carddark */
    --wb-bg-topbar: #131313;      /* 官方 .dark:bg-cardindark */
    --wb-border: #151515;         /* 官方 .dark:border-linebdark */
    --wb-border-hairline: #222222;/* 官方 .dark:border-linedark */
    --wb-bg-hover-fill: #131313;  /* 同 .dark:bg-cardindark */
    --wb-link: #0C73C2;           /* 第三方来源，需人工复核 */
    --wb-radius-sm: 2px;  --wb-radius-lg: 8px;  --wb-radius-12: 12px;
  }
}

/* 3. 手动覆盖（优先级高于系统） */
:root[data-theme='dark']{
  --wb-brand: #EA8011;            --wb-brand-hover: #E54F00;
  --wb-text-primary: #BFBFBF;     --wb-text-secondary: #999999;
  --wb-text-tertiary: #797979;    --wb-text-anti: #FFFFFF;
  --wb-bg-page: #222222;          --wb-bg-container: #191919;
  --wb-bg-topbar: #131313;        --wb-border: #151515;
  --wb-border-hairline: #222222;  --wb-bg-hover-fill: #131313;
  --wb-link: #0C73C2;             /* 第三方来源，需人工复核 */
  --wb-radius-sm: 2px;  --wb-radius-lg: 8px;  --wb-radius-12: 12px;
}

/* 4. 组件只引用变量 */
body{ background: var(--wb-bg-page); color: var(--wb-text-primary); }
.wb-feed-card{ background: var(--wb-bg-container); border-bottom: 1px solid var(--wb-border); }
.wb-topbar{ background: var(--wb-bg-container); border-bottom: 1px solid var(--wb-border); }
.wb-follow-btn{ background: var(--wb-brand); color: var(--wb-text-anti); }
.wb-follow-btn:hover{ background: var(--wb-brand-hover); }
```

- 深色不是纯黑：页面底 `#222222` / 容器 `#191919` / 次级容器 `#131313`，三级依次变暗——注意方向与多数设计系统相反，次级容器比页面底更暗。
- 文字三级在深色下整体提亮但不超过 #BFBFBF：`#BFBFBF` / `#999999` / `#797979`；正文不用纯白，避免在 #191919 上产生眩光。
- 品牌橙换档：`#FF8200` → `#EA8011`，hover `#FF5900` → `#E54F00`——不要在深色下沿用浅色品牌橙。
- 分割线在深色下分成两档：`#151515`（`.dark:border-linebdark`，主要分割线）与 `#222222`（`.dark:border-linedark`，最轻一档）。
- 组件 CSS 一律引用 `var(--wb-*)`，不出现字面 hex——切换主题不需要第二份样式表。
- 结构、栅格间距（10 / 15 / 20px）、字号（12px / 14px）、圆角五档在两版完全一致；深色只改色值。

## 7. Do's and Don'ts

### Do

- ✅ 把品牌橙 #FF8200 严格限制在「可按下的主操作」上：搜索提交、登录胶囊、当前选中导航、加关注按钮。
- ✅ 用 #F2F2F2 灰底 + #FFFFFF 白卡 + 1px #E6E6E6 分割线三层结构建立层级，不要加重阴影。
- ✅ 间距一律取官方栅格单元 10px / 15px / 20px，模块整体变化以 30px 为模数。
- ✅ 正文与链接统一 12px，标题统一 14px 加粗——这是官方 2011 版规范给定值。
- ✅ 顶部导航条高度锁定 25px，不要为了视觉舒适改成 44px / 48px。
- ✅ 两栏布局用 560-20-380，通栏用 940，都是官方一手数据。
- ✅ 对话框必须包含标题、X 按钮、内容和命令四部分，标题与内容左对齐、关闭与命令右对齐。
- ✅ 信息类对话框的文本左侧必须放类型图标，删除 / 确认 / 警告使用不同图标做区分。
- ✅ 提示框只用官方两档宽度：370px（弹出式）与 120px（轻型自动消失）。
- ✅ 16×16 的小图标必须重新设计，不能由 80×80 大图标缩小获得。
- ✅ 应用内字体样式控制在三种以内，色彩控制在三种以内（官方明文要求）。
- ✅ 图标保持平面化：不加高光、不加圆角、不加渐变、不加水晶与发光效果。

### Don't

- ❌ 不要给博文卡片加重投影——官方生产 CSS 中最重的阴影只有 .shadow（0 1px 3px 0 rgb(0 0 0/.1)），重投影会破坏微博的平面化性格。
- ❌ 不要把橙色铺成大色块背景或用于装饰性渐变；它是路标，不是主题色。
- ❌ 不要出现漂浮层、漂浮图标等干扰型交互效果（官方禁止事项第 5 条）。
- ❌ 不要让页面颜色超过三种，避免界面颜色杂乱而使主题不明确（官方明文要求）。
- ❌ 不要在一级页面使用窄版页头，也不要全站只使用窄版页头（官方明文要求）。
- ❌ 不要让对话框高度超出用户屏幕（官方明文要求）。
- ❌ 不要在命令区只放「确定」——必须包含关闭对话框的操作。
- ❌ 不要用 8px / 12px / 16px 这类通用 Web 间距替代官方 10 / 15 / 20px 栅格单元。
- ❌ 不要给图标添加高光、圆角、水晶、发光等装饰性效果（官方明文要求）。
- ❌ 不要在图标中使用任何与新浪相关的图案（官方明文要求）。
- ❌ 不要自定义第三方应用内的按钮皮肤——必须使用新浪微博统一按钮样式。
- ❌ 不要引入自动播放声音、自动弹出窗口、自动加关注等未经用户同意的自动功能（官方禁止事项）。

### 正反例对比

下面 5 条取自第 7 章 Don't 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### hover 用官方 #FF5900，不用推导值

`.bg-brand` = #FF8200，`.hover:bg-brandhover` = #FF5900，均为官方登录页 CSS 一手值。

**✅ 正确：**

```css
.wb-btn--brand{
  background: var(--wb-brand);        /* 官方 .bg-brand #FF8200 */
  color: var(--wb-text-anti);
}
.wb-btn--brand:hover{
  background: var(--wb-brand-hover);  /* 官方 .hover:bg-brandhover #FF5900 */
}
.wb-btn--brand:active{
  background: var(--wb-brand-hover);  /* 官方 .active:bg-brandhover #FF5900 */
}
```

**❌ 错误：**

```css
.wb-btn--brand{ background: #FF8200; }
.wb-btn--brand:hover{ background: #E67300; }  /* 自行推导的暗一档 */
.wb-btn--brand:active{ background: #F07A00; } /* 自行推导的亮一档 */
```

**为什么：** 微博的 hover 与 active 在官方 CSS 里**指向同一个 token**（`bg-brandhover` = #FF5900），状态之间只有一档。自行按 HSL 推导会造出官方并不存在的第二、第三档，让全站按钮的按压反馈失去统一。

#### 文字灰阶用官方 #636363 / #939393

`.text-mainb` = #636363，`.text-sub` = #939393；第三方流传的 #666666 / #999999 已被官方值取代。

**✅ 正确：**

```css
.wb-feed-card__text{ color: var(--wb-text-primary); }    /* 官方 .text-main #333333 */
.wb-feed-card__meta{ color: var(--wb-text-tertiary); }  /* 官方 .text-sub #939393 */
.wb-topbar{ color: var(--wb-text-secondary); }          /* 官方 .text-mainb #636363 */
.wb-feed-card__from{ color: var(--wb-text-tertiary); }
```

**❌ 错误：**

```css
.wb-feed-card__text{ color: #333333; }
.wb-feed-card__meta{ color: #999999; }
.wb-topbar{ color: #666666; }
.wb-feed-card__from{ color: #AAAAAA; }
```

**为什么：** 官方登录页 CSS 把次要文字定为 #636363、三级定为 #939393，与第三方的 #666666 / #999999 有肉眼可辨的差异。微博只有三级文字灰阶，主次完全靠这三级颜色拉开；引入第四档会让信息流的层级节奏失效。

#### 分割线 #E6E6E6 与填充 #F9F9F9 都是官方值

`.border-lineb` = #E6E6E6、`.border-line` = #F2F2F2、`.bg-cardin` / `.hover:bg-cardin` = #F9F9F9。

**✅ 正确：**

```css
.wb-feed-card{
  background: var(--wb-bg-container);            /* 官方 .bg-card #FFFFFF */
  border-bottom: 1px solid var(--wb-border);     /* 官方 .border-lineb #E6E6E6 */
}
.wb-feed-card:hover{
  background: var(--wb-bg-hover-fill);           /* 官方 .hover:bg-cardin #F9F9F9 */
}
```

**❌ 错误：**

```css
.wb-feed-card{
  background: #FFFFFF;
  border-bottom: 1px solid #D9D9D9;  /* 第三方值，已被官方更正 */
}
.wb-feed-card:hover{
  background: #F7F7F7;              /* 推导值，已被官方更正 */
}
```

**为什么：** 官方把分割线定为 #E6E6E6（不是 #D9D9D9）、hover 填充定为 #F9F9F9（不是 #F7F7F7）。这两处是微博「白卡 + 极轻分割」性格的关键：#E6E6E6 足够轻、#F9F9F9 足够接近白，换成更重的值会让密集信息流显得脏。

#### 圆角只走官方五档，组件不做自造值

官方 CSS 给出 2 / 8 / 12 / 22 / 9999px 五档（`.rounded-sm` / `.rounded-lg` / `.rounded-[12px]` / `.rounded-[22px]` / `.rounded-full`）。

**✅ 正确：**

```css
.wb-btn{ border-radius: var(--wb-radius-sm); }        /* 官方 .rounded-sm 2px */
.wb-topbar__input{ border-radius: var(--wb-radius-lg); } /* 官方 .rounded-lg 8px */
.wb-dialog{ border-radius: var(--wb-radius-12); }       /* 官方 .rounded-[12px] 12px */
.wb-app-icon{ border-radius: 0; }                        /* 官方禁止图标圆角 */
```

**❌ 错误：**

```css
.wb-btn{ border-radius: 4px; }
.wb-topbar__input{ border-radius: 6px; }
.wb-dialog{ border-radius: 10px; }
.wb-app-icon{ border-radius: 16px; }
```

**为什么：** 官方 CSS 只暴露五档圆角，且没有按组件区分。4px / 6px / 10px 这类「看起来差不多」的值不在官方档位内，会让全站圆角失去统一；给图标加圆角更是直接违反官方「避免使用过重的渐变质感、水晶和发光」的平面化要求。

#### 卡片不投影，层级靠灰底 + 分割线 + 栅格间距

官方全文唯一提及投影处是页卡 icon「高度含投影应在 22×22px 以内」；官方 CSS 最重的阴影只有 `.shadow`（0 1px 3px 0 rgb(0 0 0/.1)）。

**✅ 正确：**

```css
.wb-page{ background: var(--wb-bg-page); }          /* 官方 .bg-line #F2F2F2 */
.wb-feed-card{
  background: var(--wb-bg-container);           /* 官方 .bg-card #FFFFFF */
  border-bottom: 1px solid var(--wb-border);    /* 官方 .border-lineb #E6E6E6 */
  box-shadow: none;
  padding: 15px 20px;                            /* 官方 15px / 20px 栅格单元 */
}
```

**❌ 错误：**

```css
.wb-page{ background: #FFFFFF; }
.wb-feed-card{
  background: #FFFFFF;
  border-bottom: 0;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0,0,0,.12);
  margin-bottom: 16px;
}
```

**为什么：** 微博的层级完全由「灰底 #F2F2F2 与白卡 #FFFFFF 的色差 + 1px #E6E6E6 分割线 + 10/15/20px 栅格间距」三件事完成。加重投影等于凭空引入第二套分层机制，与官方「轻薄化、平面化」的定调冲突；把栅格换成 16px 也脱离了官方单元。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开（官方） | 需人工复核 | 需人工复核 | 微博官方两份设计规范（2011 / 2014）均只定义桌面 Web 端布局，未给出任何响应式断点；来源 https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83 |
| Desktop 通栏 | ≥ 980px | 940px 通栏版（官方给定宽度） | 官方 B6.2 给定；本行为按官方宽度推出的最小可用视口 |
| Desktop 两栏 | ≥ 960px | 560-20-380 两栏版（官方给定） | 官方 B6.2 给定；侧栏 380px 在窄于 960px 时应折叠 |
| Tablet（推导） | 600px ~ 960px | 侧栏折叠，仅保留 560px 主内容列并居中 | 推导值，非官方，需人工复核 |
| Mobile（推导） | < 600px | 单列流式，顶导收缩为图标导航，模块间距由 20px 降至 15px | 推导值，非官方，需人工复核 |

### 触控目标

- 桌面端官方顶导高度仅 25px，触屏端必须放大触控热区到至少 40px（推荐值，官方未公开移动端规范）。
- 转发 / 评论 / 点赞三个操作图标的触控热区不小于 44×44px，热区可以大于图标本体。
- 加关注按钮在触屏端高度不低于 36px，文字仍为 12px 加粗。
- 弹层必须出现在操作对象附近（官方要求），触屏端同样不得改为屏幕居中。
- 官方明确禁止漂浮图标，因此触屏端不得用悬浮 FAB 承载二级操作。

### 折叠策略

- 两栏 560-20-380 在窄于 960px 时折叠右侧 380px 侧栏，主内容列保持 560px 并居中。
- 通栏 940px 在窄于 980px 时转为流式宽度，左右各保留 20px 安全边距。
- 三栏版优先折叠右侧「推荐 / 帮助」栏，其次折叠左侧导航为抽屉。
- 窄版页头（官方用于二级页面）在窄屏下作为默认页头形态，一级页面仍保留标准页头。

### 移动端字号

官方只给出桌面端 12px 正文 / 14px 标题两级。移动端建议在 375px 宽度下把正文提到 14px、标题提到 16px，以满足最小可读字号；这是推荐值，非官方，需人工复核。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary: #FF8200;   /* 品牌橙 / 主操作（官方 CSS .bg-brand） */
--primary-press: #FF5900;   /* 主按钮 hover / 按下态（官方 .hover\:bg-brandhover） */
--primary-tint: #FFF3E6;   /* 主色浅底 / 选中背景（推导值） */
--on-primary: #FFFFFF;   /* 主色上的文字 */
--link: #0C73C2;   /* 链接与话题标签蓝 */
--wordmark: #231916;   /* 新浪字标暖黑 */
--bg-page: #F2F2F2;   /* 页面灰底 */
--bg-container: #FFFFFF;   /* 白色卡片容器 */
--text-1: #333333;   /* 正文主色（官方 .text-main） */
--text-2: #636363;   /* 次要文字（官方 .text-mainb） */
--text-3: #939393;   /* 三级文字 / 占位符（官方 .text-sub） */
--line: #E6E6E6;   /* 分割线 / 描边（官方 .border-lineb） */
--fill: #F9F9F9;   /* 次级填充（官方 .bg-cardin） */
--fill-hover: #F9F9F9;   /* hover 填充（官方 .hover\:bg-cardin） */
--elev-1: 0 1px 2px 0 rgb(0 0 0 / 0.05);   /* 轻投影（官方 .shadow-sm） */
```

### 速查字阶

- body / 12px / 400 / 1.6 —— 博文正文、评论、链接（官方建议）
- title / 14px / 700 / 1.5 —— 模块标题、昵称、对话框标题（官方建议加粗）
- nav / 12px / 400 / 25px —— 顶导文字，行高锁 25px
- caption / 12px / 400 / 1.4 —— 时间戳、来源、计数
- h3 / 16px / 700 / 1.4 —— 个人主页昵称（推荐值）
- h2 / 18px / 700 / 1.4 —— 话题页主标题（推荐值）
- h1 / 22px / 700 / 1.3 —— 登录页大标题（推荐值）
- display / 28px / 700 / 1.2 —— 热搜榜大数字（推荐值）

### 组件一行式

```css
/* 页面底 */
background:#F2F2F2;color:#333333;font-size:12px;line-height:1.6
/* 博文卡片 */
background:#FFFFFF;border-bottom:1px solid #E6E6E6;padding:15px 20px
/* 加关注按钮 */
height:28px;padding:0 12px;background:#FF8200;color:#FFFFFF;border:1px solid #FF8200;font-size:12px;font-weight:700
/* 已关注按钮 */
height:28px;padding:0 12px;background:#FFFFFF;color:#939393;border:1px solid #E6E6E6;font-size:12px;font-weight:700
/* 顶部导航条 */
height:25px;line-height:25px;background:#FFFFFF;border-bottom:1px solid #E6E6E6;font-size:12px;color:#636363
/* 选中导航项 */
color:#FF8200
/* 话题标签 */
color:#0C73C2;font-size:12px
/* 次要文字 */
color:#636363;font-size:12px;line-height:1.4
/* 370px 提示框 */
width:370px;background:#FFFFFF;border:1px solid #E6E6E6;padding:15px 20px;font-size:12px
/* 120px 轻提示 */
width:120px;background:#FFFFFF;border:1px solid #E6E6E6;padding:10px;text-align:center;font-size:12px
/* 发布器 */
width:490px;height:215px;background:#FFFFFF;border:1px solid #E6E6E6
```

### 可直接复制的 Prompt

1. 做一个微博风格的信息流页面：页面底色 #F2F2F2，每条博文是白色卡片 #FFFFFF，卡片之间用 1px #E6E6E6 分割线而不是阴影分隔，卡片内边距 15px 20px。正文 12px #333333 行高 1.6，昵称 14px 加粗 #333333，时间戳与来源 12px #939393，话题标签用 #0C73C2。顶部导航条高度必须正好 25px，导航文字 12px #636363，当前选中项用 #FF8200。全页不得出现任何 box-shadow。
2. 实现微博的加关注按钮：默认态橙底 #FF8200 白字 12px 加粗，高度 28px，左右内边距 12px，文案为「+ 关注」；已关注态切换为白底 #FFFFFF、#939393 文字、1px #E6E6E6 描边，文案为「已关注」。按钮文案必须描述动作本身，禁止使用「确定」。橙色的使用范围仅限此按钮，不得扩展到卡片背景或装饰图形。
3. 搭建微博的两栏布局：主内容列 560px、中缝 20px、右侧栏 380px，总宽 940px 通栏或 560-20-380 两栏，这是官方栅格。间距一律取 10px / 15px / 20px 三个栅格单元，模块整体变化以 30px 为模数，不要用 8px / 12px / 16px 这类通用间距。右侧栏放推荐与帮助等次要内容，模块之间用 20px 紫色单元块隔开。
4. 做一个微博对话框：白色容器 #FFFFFF 加 1px #E6E6E6 描边，不加阴影。结构必须包含标题、X 按钮、内容和命令四部分，标题与内容左对齐、关闭与命令右对齐。标题 14px 加粗 #333333，内容 12px #636363。信息类对话框的文本左侧必须放类型图标，删除、确认、警告用三个不同图标区分。命令区必须同时提供关闭操作，不能只有「确定」一个按钮。
5. 做微博风格的提示框：只有两档宽度，370px 用于需要明确操作结果的弹出式提示，120px 用于几秒后自动消失的轻型提示（放在触发按钮旁边）。两者都是白底 #FFFFFF 加 1px #E6E6E6 描边，文字 12px #333333。120px 轻提示不得承载关键信息，因为官方明确「此提示文案不是用户必须看到的」。全页颜色控制在三种以内，图标不加高光、圆角和渐变。

### 需人工复核项

- 品牌橙 #FF8200 —— 已核实：官方一手来源。微博官方登录页 https://passport.weibo.com/ （HTTP 200）引用官方生产样式表 https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css （HTTP 200，实抓 28338 bytes），其中 .bg-brand / .text-brand / .border-brand 均为 rgb(255 130 0) = #FF8200，另有一处 .bg-\[rgba\(255\,130\,0\,1\)\] 直接写出 #ff8200；登录页 JS 包 https://h5.sinaimg.cn/m/login/assets/pages/login/login-LnJ2gZQP.js （HTTP 200）中地图标记 SVG fill 亦为 #FF8200。原第三方来源（Greasy Fork 实测脚本）结论与官方一致，无需更正。
- 主色 hover / 按下态 #FF5900 —— 已核实：官方 CSS .hover\:bg-brandhover 与 .active\:bg-brandhover = rgb(255 89 0)。原推导值 #E67300 / #F07A00 与官方不符，已更正为 #FF5900。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 深色模式品牌橙 #EA8011 与其 hover #E54F00 —— 已核实：官方 CSS .dark\:bg-branddark / .dark\:text-branddark = rgb(234 128 17)，.dark\:hover\:bg-brandhoverdark / .dark\:active\:bg-brandhoverdark = rgb(229 79 0)。原推导值 #FF8C1A 与官方不符，已更正。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 文字灰阶 —— 已核实：官方 CSS .text-main = #333333（与原第三方值一致）、.text-mainb = #636363、.text-sub = #939393。原第三方值 #666666 / #999999 与官方不符，已更正为 #636363 / #939393。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 分割线 —— 已核实：官方 CSS .border-lineb = #E6E6E6、.border-line = #F2F2F2。原第三方值 #D9D9D9 与官方不符，已更正为 #E6E6E6。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 背景与表面 —— 已核实：官方 CSS .bg-line = #F2F2F2（与原第三方值一致）、.bg-card = #FFFFFF、.bg-cardin = #F9F9F9、.hover\:bg-cardin = #F9F9F9。原推导值 #F7F7F7 / #EDEDED 与官方不符，已更正为 #F9F9F9。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 深色模式中性色 —— 已核实：官方 CSS .dark\:bg-linedark = #222222、.dark\:bg-carddark = #191919、.dark\:bg-cardindark = #131313、.dark\:text-maindark = #BFBFBF、.dark\:text-mainbdark = #999999、.dark\:text-subdark = #797979、.dark\:border-linedark = #222222、.dark\:border-linebdark = #151515。原推导值 #121212 / #1C1C1E / #E8E8E8 / #A0A0A0 / #6E6E6E / #2E2E30 与官方不符，已更正。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 圆角 token —— 部分已核实：官方 CSS 给出 .rounded-sm = 2px、.rounded-lg = 8px、.rounded-\[12px\] = 12px、.rounded-\[22px\] = 22px、.rounded-full = 9999px。官方 CSS 未按组件（卡片 / 按钮 / 输入框 / 对话框 / 头像）区分，组件级圆角映射仍需人工复核。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 阴影 token —— 部分已核实：官方 CSS 给出 .shadow-sm = 0 1px 2px 0 rgb(0 0 0/.05) 与 .shadow = 0 1px 3px 0 rgb(0 0 0/.1), 0 1px 2px -1px rgb(0 0 0/.1)。官方 2014 版规范正文未给阴影章节，组件级阴影分级仍需人工复核。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 字标暖黑 #231916 —— 来自第三方设计系统整理站 oh-my-design.kr，**第三方来源，非官方，需人工复核**；本次抓取的官方登录页 CSS 未出现该色值。来源：https://oh-my-design.kr/ko/design-systems/weibo
- 链接蓝 #0C73C2 —— 来自第三方对 weibo.com 的实测脚本，**第三方来源，非官方，需人工复核**；官方登录页 CSS 中出现的蓝色为 #4A90E2（.text-\[\#4a90e2\]）与 #62B6EA，语义归属不明，未据此更正。来源：https://greasyfork.org/en/scripts/599289-x-%e5%be%ae%e5%8d%9a-%e7%9a%ae%e8%82%a4-weibo-skin/code
- 官方生产 CSS 抓取失败记录 —— https://weibo.com/ 、https://www.weibo.com/ 、https://m.weibo.cn/ 、https://s.weibo.com/ 四个站点均返回 HTTP 200，但响应体为「Sina Visitor System」访客指纹页（9.4~9.5 KB），无任何样式表或色值；https://passport.weibo.com/sso/v2/login （HTTP 200，35 bytes）返回空响应。因此官方 CSS 只能从 passport.weibo.com 登录页取得。
- 官方开源仓库 —— https://api.github.com/orgs/weibo/repos?per_page=100 与 https://api.github.com/orgs/weibo-inc/repos?per_page=100 均返回 HTTP 404，未找到微博官方 UI 组件库或 design token 仓库。
- 官方设计规范 —— https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83 （HTTP 200，实抓 43530 bytes）与 2011 版《平台应用设计规范》（HTTP 200，实抓 33423 bytes）均确认：全文只给栅格、25px 顶导、icon 尺寸、12/14px 字号等尺寸，色彩章节未公开任何 hex。
- 字重与行高 —— 官方 2011 版规范只给「正文 12 号字、标题 14 号字（加粗）」，未给行高与除 bold 外的字重；官方生产 CSS 仅给出 .text-xs=12px/.text-sm=14px/.text-s=13px/.text-xl=20px/.text-3xl=30px 与 leading 18/24/30/34/42px，组件级行高映射仍需人工复核。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 字体栈 —— 官方 2011 版建议「中文宋体、新宋体、黑体、微软雅黑；英文 Arial、Tahoma」；官方生产 CSS 的 html 规则为 Tailwind 默认 ui-sans-serif/system-ui 栈。本文档 stack 为推荐值，需人工复核。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 按钮高度 28px、输入框高度、组件内边距 —— 官方未公开任何按钮 / 输入框高度 token，本文档 28px 为推荐值，需人工复核。
- 热搜榜单强调红、认证标识色 —— 官方未公开，本次抓取的官方 CSS 中亦无对应语义类，需人工复核。
- 响应式断点 —— 官方两份规范均只定义桌面 Web 布局；官方生产 CSS 中出现的断点前缀仅为 md（Tailwind 默认 768px），本文档 Tablet 600~960px 与 Mobile <600px 为推导值，需人工复核。来源：https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- 移动端字号 —— 官方只给桌面 12px / 14px；本文档建议移动端正文 14px、标题 16px 为推荐值，需人工复核。
- 第三方实测脚本的采集时间与微博现行版本是否一致未知；官方登录页 CSS 属 passport 域，未必覆盖信息流页面的全部色值，需人工复核。

### 来源

- https://open.weibo.com/wiki/%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83
- https://open.weibo.com/wiki/%E5%B9%B3%E5%8F%B0%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83
- https://open.weibo.com/darwin/wiki/index.php?title=%E5%B9%B3%E5%8F%B0%E5%BA%94%E7%94%A8%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83&diff=6426&oldid=6341
- https://passport.weibo.com/
- https://h5.sinaimg.cn/m/login/assets/ajax-CN6SsZgn.css
- https://h5.sinaimg.cn/m/login/assets/pages/login/login-LnJ2gZQP.js
- https://greasyfork.org/en/scripts/599289-x-%e5%be%ae%e5%8d%9a-%e7%9a%ae%e8%82%a4-weibo-skin/code
- https://oh-my-design.kr/ko/design-systems/weibo
- https://www.sinaimg.cn/blog/developer/wiki/sjgf4_3.png
