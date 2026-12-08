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

- 图标设计中请避免使用任何与新浪相关的图案（官方明文要求）。
- 16×16 必须重新绘制，禁止直接缩放 80×80。
- 个人主页页卡 icon 高度限定 20px，含投影应在 22×22px 以内（官方 B6.1）。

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
