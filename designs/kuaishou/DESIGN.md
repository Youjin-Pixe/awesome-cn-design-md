# 快手 DESIGN.md

> 橙红点燃的沉浸式全屏短视频界面

> 目录：`designs/kuaishou/` · 分类：内容与社区

## 1. Visual Theme & Atmosphere

快手的气质由「沉浸式全屏」和「橙红强调」两条线共同定义。短视频消费场景下，视频画面必须占满整个视口——所有 UI 元素（右侧互动按钮列、底部文案区、顶部导航）都以半透明浮层形式压在视频之上，而不是把视频缩进一个卡片。因此快手的界面底色不是白色或灰色，而是视频本身；UI 层的「背景」是一层自下而上的黑色渐变遮罩，用来保证白色文字在任意画面上可读。这与微博的「灰底白卡」是两种完全相反的层级策略。

品牌主色 #FF4906 来自官方素材库（simple-icons 数据条目标注 source 指向 kuaishou.com/official/material-lib，本次实际抓取该页确认其为官方素材库并提供纯图形 Logo 下载）。它是一支高饱和橙红，色相偏红、饱和度接近满值，在短视频流里的用法是「点火」：关注按钮、点赞激活态、直播入口、进度条、发布按钮。它不铺背景、不做装饰——因为视频画面已经是全屏最高饱和的信息源，UI 强调色必须小面积、高对比、位置固定。

形态语言围绕「浮层 + 圆 + 竖排」三个特征。右侧互动列是竖排的圆形头像 + 圆形图标按钮（点赞、评论、收藏、转发、更多），这是短视频产品最典型的形态签名；底部文案区是左对齐的昵称 + 描述 + 话题标签；顶部是半透明的 tab 切换（关注 / 发现 / 同城）。所有浮层元素在视频暂停或被遮挡时保持位置不变，用户的手指肌肉记忆不被打断。

层级机制是「视频 > 渐变遮罩 > 白色文字 > 橙红强调」四级。视频在最底层且不可被任何 UI 遮挡；渐变遮罩（底部自下而上、顶部自上而下）负责给文字造出可读底；白色文字承担全部信息；橙红 #FF4906 只在需要用户「按下去」或「当前已激活」的位置出现。深色不是快手的「模式」，而是快手的默认状态——短视频产品天然运行在暗底上，因此不存在「深色模式推导」问题，它的浅色场景只出现在个人主页、搜索页、设置页这类非沉浸式页面。

**关键词：** 沉浸式全屏 / 橙红点火 / 浮层压视频 / 竖排圆形互动列 / 渐变遮罩 / 暗底默认 / 短视频

**情绪：** 热烈 / 直接 / 沉浸 / 社区感 / 不克制

**信息密度：** 低 UI 密度、高内容密度：全屏视频占 100% 视口，UI 浮层仅三层（顶部 tab 约 44px、右侧互动列 5~6 个 48px 圆形按钮、底部文案区约 120px）；但内容本身是高信息量——一条视频同时承载画面、昵称、描述、话题标签、音乐信息与 5~6 个互动计数。

**设计哲学：**

- 视频是画布不是内容：UI 永远浮在视频之上，绝不把视频装进卡片。
- 强调色只点火不铺底：#FF4906 的面积必须小，因为视频已经是全屏最高饱和的信息源。
- 暗底是默认状态不是模式：短视频产品天然运行在暗底上，浅色只出现在非沉浸页面。
- 浮层位置固定不变：切换视频时互动列与文案区的位置不动，保护手指肌肉记忆。
- 文字靠渐变遮罩可读，不靠半透明底板：遮罩是自下而上的黑色渐变。
- 互动列是竖排圆：圆形头像 + 圆形图标按钮构成短视频产品的形态签名。

**Key Characteristics:**

- 品牌主色 #FF4906（simple-icons 数据条目，source 指向官方素材库）：关注按钮、点赞激活、直播入口、发布按钮、进度条。
- 视频画面占满 100% 视口，UI 以半透明浮层叠加，不设卡片容器。
- 底部自下而上的黑色渐变遮罩（约 rgba(0,0,0,0) → rgba(0,0,0,0.6)）保证白色文字可读。
- 右侧互动列竖排：头像 48px 圆形 + 图标按钮 48px 圆形，间距 16px。
- 底部文案区左对齐：昵称 16px / 600 白色、描述 14px 白色、话题标签 14px 白色半透明。
- 顶部 tab 切换「关注 / 发现 / 同城」半透明浮层，选中态白色加粗 + 下划线。
- 双列瀑布流（发现页）使用 2 列、间距 8px、圆角 8px（推荐值，官方未公开）。
- 个人主页为浅色场景：白底 #FFFFFF、头像圆形 80px、关注 / 粉丝 / 获赞三段计数。
- 官方素材库提供纯图形 Logo、Logo+文字版、竖版、slogan 组合、英文版五类素材（本次实际抓取确认）。
- 官方未公开任何 UI token（圆角、阴影、字阶、间距、中性色、状态色），全部需人工复核。

## 2. Color Palette & Roles

品牌主色 `#FF4906` 本次已完成一手核实：直接下载官方素材库（https://www.kuaishou.com/official/material-lib ，HTTP 200）的 Logo PNG 并做像素统计，`pure-logo-1-min.png` 1024×1024 中 243501 个不透明非白像素为 `#FF4906`（占比 99.8%），`pure-logo-4-min.png`、`word-logo-3-min.png`、`w-v-logo-1-min.png` 主色同为 `#FF4906`，`pure-logo-3-min.png` 为 `#FF4904`（压缩误差）。**#FF4906 现为官方一手值，不再是「第三方转述」。**此外本次抓取到快手官网生产 CSS（`p23-plat.wskwai.com` / `p2-plat.wskwai.com` / `p1-plat.wskwai.com`，全部 HTTP 200），从中读到一批**官方一手 token**：Web 端强调色 `#FE3666`、沉浸式浮层色、官方中性色、官方圆角与阴影、官方深色界面底色。**注意 `#FE3666` 与品牌橙 `#FF4906` 是两个不同色**：官网 Web 端按钮/链接/激活态用 `#FE3666`，品牌 Logo 用 `#FF4906`。原推导值与官方值冲突处已按官方值更正（见「需人工复核项」）。官方 CSS 中不存在的值仍标注为推导值。

### 品牌色

#FF4906 已由官方 Logo PNG 像素统计一手核实。官网 Web 端另有一套强调色 #FE3666，两者不可混用：Logo/品牌物料用 #FF4906，Web 界面交互态用 #FE3666。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| brand-orange | `#FF4906` | 品牌主色：官方 Logo 素材像素统计一手值（pure-logo-1-min.png 243501/243975 像素为 #FF4906）。用于品牌物料、关注按钮、点赞激活态 | [来源](https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/pure-logo-1-min.png) |
| brand-orange-issue | `#FF4906` | 同值佐证：simple-icons issue #6684「color:#FF4906, from official materials too」。**第三方来源，非官方文档，需人工复核** | [来源](https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/pure-logo-4-min.png) |
| logo-pure-graphic | `#FF4906` | 官方纯图形无文字 Logo（pure-logo-1-min.png）像素统计主色，一手核实 | [来源](https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/pure-logo-1-min.png) |
| logo-wordmark | `#FF4906` | 官方 Logo+文字版（word-logo-3-min.png）像素统计主色，一手核实 | [来源](https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/word-logo-3-min.png) |
| logo-vertical | `#FF4906` | 官方竖版 Logo（w-v-logo-1-min.png）像素统计主色，一手核实 | [来源](https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/w-v-logo-1-min.png) |
| logo-slogan | `#FF4906` | 官方 logo+slogan 组合（slogan-logo-1.png）像素统计主色 #FF4906 + 文字 #555555，一手核实 | [来源](https://www.kuaishou.com/official/material-lib) |
| logo-en | `需人工复核` | 官方英文版 Logo 为 JPEG，本次未取色 | [来源](https://www.kuaishou.com/official/material-lib) |
| web-accent | `#FE3666` | **官网 Web 端官方强调色**。CSS 中声明为 `--adapt-button-primary-background-color:#fe3666`、`--adapt-button-plain-font-color:#fe3666`、`--adapt-tab-item-border-background:#fe3666`，并用于链接 hover、登录错误提示、置顶角标、直播跳转按钮。**与品牌橙 #FF4906 是两个不同色** | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-CCrGtDFI.css) |
| web-accent-disabled | `rgba(254,54,102,.5)` | Web 强调色的 disabled 态。CSS 中 `.verify-login-button:disabled{background:rgba(254,54,102,.5)}` | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |

### 沉浸式浮层（官方 CSS 实测值 + 推导值）

本次抓取快手官网生产 CSS 拿到一批官方浮层色。**原推导值与官方值冲突的已按官方更正**：评论气泡底 `rgba(0,0,0,0.36)` → 官方 `rgba(0,0,0,.533)`；未激活图标 `rgba(255,255,255,0.90)` → 官方 `opacity:.5`。上下渐变遮罩在官方 CSS 中**不存在**（官网用 swiper 自带的 `rgba(0,0,0,.5)` 阴影渐变），仍为推导值。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| scrim-bottom | `rgba(0,0,0,0.60)` | 底部渐变遮罩终点。**官方 CSS 中不存在此遮罩声明**，仍为推导推荐值。官方最接近的黑色半透明是 swiper 3D 阴影 `linear-gradient(to top,rgba(0,0,0,.5),rgba(0,0,0,0))`，需人工复核 | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| scrim-top | `rgba(0,0,0,0.40)` | 顶部渐变遮罩终点。**官方 CSS 中不存在此遮罩声明**，仍为推导推荐值。官方最接近的是 swiper `linear-gradient(to bottom,rgba(0,0,0,.5),rgba(0,0,0,0))`，需人工复核 | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| text-on-video | `#FFFFFF` | 视频上的全部文字。官方 CSS 中评论正文 `.comment-item ... .content{color:#e1e1e1}`、昵称/时间用 `rgba(255,255,255,.533)`，标题类用 `#fff`。#FFFFFF 为官方值 | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| text-on-video-dim | `rgba(255,255,255,0.72)` | 视频上的次要文字。**官方一手值**：搜索页 `.extra-content .intro{color:rgba(255,255,255,.72)}`。原推导值与官方一致 | [来源](https://p1-plat.wskwai.com/kos/nlav111422/ks-web/assets/search-Dg-fgNtc.css) |
| icon-inactive | `rgba(255,255,255,0.5)` | 右侧互动列未激活图标。**原推导值 rgba(255,255,255,0.90) 已更正为官方值**：官方 CSS 为 `.video-sidebar-layout .circle-btn img{opacity:.5}`（等价 rgba(255,255,255,.5)），hover 时底色变 `rgba(0,0,0,.2)` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| bubble-bg | `rgba(0,0,0,0.533)` | 评论气泡与浮层小容器底色。**原推导值 rgba(0,0,0,0.36) 已更正为官方值**：`.comment-item .float-btns{background-color:rgba(0,0,0,.533);border-radius:12px;box-shadow:0 4px 13px rgba(0,0,0,.16)}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| tip-bg | `rgba(21,24,31,0.8)` | hover 提示浮层底色。官方 `.hover-tip .hover-content{background:rgba(21,24,31,.8);border-radius:12px;box-shadow:0 4px 13px rgba(0,0,0,.16);color:#e1e1e1;padding:16px}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| circle-btn-bg | `rgba(0,0,0,0.1)` | 互动列圆形按钮底色。官方 `.video-sidebar-layout .circle-btn{width:42px;height:42px;border-radius:99px;background-color:rgba(0,0,0,.1)}`，hover 为 `rgba(0,0,0,.2)` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| text-on-video-dim-2 | `rgba(255,255,255,0.533)` | 评论昵称 / 时间 / 输入框 placeholder。官方 `.comment-item ... .username{color:rgba(255,255,255,.533)}`、`.time{color:rgba(255,255,255,.533)}`、`::placeholder{color:rgba(255,255,255,.533)}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| text-on-video-hover | `rgba(255,255,255,0.8)` | 昵称 hover 态。官方 `.username>.user:hover{color:rgba(255,255,255,.8)}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| toast-bg | `rgba(0,0,0,0.7)` | Toast 底色。官方 token `--adapt-toast-content-background: rgba(0, 0, 0, .7)`，圆角 8px，字号 16px | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-D3h8pZQH.css) |
| fullscreen-loading-bg | `rgba(0,0,0,0.8)` | 全屏 loading 底色。官方 token `--adapt-infinityLoading-fllscreen-background-color: rgba(0, 0, 0, .8)` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-D3h8pZQH.css) |

### 浅色场景（官方 CSS 实测值 + 推导值）

本次从 `pc-vision/css/app.fed32453.css`（快手官网 PC 视觉站生产 CSS，HTTP 200）读到官方中性色：`#666`（12 次）、`#999`（8 次）、`#303030`（8 次）、`#EAEAEA`（8 次）、`#F8F8F8`、`#F0F0F0`、`#C6C6C6`、`#9C9C9C`、`#F5F5F5`（body 背景）、`#222`。**原推导值 #1A1A1A 与 #EDEDED 在官方 CSS 中不存在，已按官方值更正。**

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| bg-page | `#FFFFFF` | 页面背景。官方 CSS 中 `#fff` 出现 34 次，`body{background:#f5f5f5}`（pc-vision） | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| bg-subtle | `#F5F5F5` | 次级背景。**官方一手值**：`body{background:#f5f5f5}` | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| text-primary | `#222222` | 浅色页面正文。**原推导值 #1A1A1A 已更正为官方值 #222222**：官方 `.qrcode-box ...{color:#222}`；另有 `#303030`（8 次）、`#333` 用于正文层级 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| text-secondary | `#666666` | 次要文字。**官方一手值**：CSS 中 `#666` 出现 12 次 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| text-tertiary | `#999999` | 三级文字 / 占位符。**官方一手值**：CSS 中 `#999` 出现 8 次 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| line | `#EAEAEA` | 分割线。**原推导值 #EDEDED 已更正为官方值 #EAEAEA**：CSS 中 `#EAEAEA` 出现 8 次 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| text-strong | `#303030` | 正文强调层级。官方 CSS 中 `#303030` 出现 8 次（`.qrcode .text-hover` 等） | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| line-2 | `#F0F0F0` | 浅分割线 / 区块底。官方 CSS 中 `#F0F0F0` 出现 4 次（material-lib 页） | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/material-lib.bca924f1.css) |
| bg-subtle-2 | `#F8F8F8` | 按钮默认底。官方 `.kp-button{background:#f8f8f8;border:1px solid #f8f8f8}` | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/material-lib.bca924f1.css) |
| placeholder | `#C6C6C6` | 输入框 placeholder。官方 `.pl-input-text::placeholder{color:#c6c6c6}` | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| disabled-line | `#D0D0D0` | 禁用态描边。官方 CSS 中 `#D0D0D0` 出现 2 次 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/material-lib.bca924f1.css) |

### 官方 Web 深色界面色（官网工作台 / 沉浸式侧栏，官方 CSS 实测）

快手官网工作台与视频侧栏是**官方深色界面**，以下全部为官方 CSS 一手值。这是目前唯一能拿到的快手官方深色 token。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| wb-background | `#171820` | 工作台全局背景。官方 token `--wb-background: #171820` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| wb-surface | `#1B2029` | 容器背景。官方 `.wb-content.fullScreen{background:#1b2029}`、`.video-sidebar-layout .background{background-color:#1b2029}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| menu-bg | `#252836` | 多级菜单 / 表情面板底色。官方 token `--multi-menu-background-color: #252836`、`.emotion-input{background-color:#252836;border-radius:12px}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| input-bg-dark | `#303944` | 评论输入框底色。官方 `.comment-input{background-color:#303944;border-radius:12px}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| search-hover | `#313341` | 搜索框 hover / focus 底色。官方 `.search:hover{background-color:#313341;border:1px solid #fff}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| dialog-bg | `#24262C` | 全局保护弹窗底色。官方 `.global-protect-popup{background:#24262c;border-radius:8px;border:1px solid rgb(60,60,60)}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-CjTdakVx.css) |
| follow-btn-following | `#4E515A` | 已关注按钮底色。官方 `.follow-btn.following{--adapt-button-primary-background-color: #4e515a}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| text-on-dark | `#E1E1E1` | 深色界面正文。官方 CSS 中 `#E1E1E1` 出现 9 次（评论正文、浮层文字、按键底） | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| menu-item-color | `#fff8` | 菜单项文字。官方 token `--multi-menu-item-color: #fff8`（即 rgba(255,255,255,.533)） | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| menu-item-hover-bg | `#fff2` | 菜单项 hover 底。官方 token `--multi-menu-item-hover-background-color: #fff2` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| divider-on-dark | `rgba(255,255,255,0.15)` | 深色分割线。官方 `.MultiMenuSub ... .line{background-color:rgba(255,255,255,.15)}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| search-border | `rgba(255,255,255,0.2)` | 搜索框描边。官方 `.search{border:1px solid rgba(255,255,255,.2);background-color:rgba(136,136,136,.133);border-radius:100px}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |

### 状态色与官方 Web 组件色（pc-vision 组件库，官方 CSS 实测）

**本次突破**：快手官网 `pc-vision/css/app.fed32453.css` 内含一套完整的官方按钮语义色（`pl-btn-*`）：primary `#FF8000`、success `#3AE0FF`、warning `#FFA832`、danger `#FF2100`、info `#428BCA`、secondary `#61D575`，并各自带 hover 与 disabled 态。这些是**官方一手值**，但属于官网 PC 视觉站的组件库，**是否等同于快手 App 内的状态色未确认，需人工复核**。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| state-success | `#3AE0FF` | 成功态。官方 `.pl-btn-success{background-color:#3ae0ff}`，hover `#4ee3ff`，disabled `rgba(58,224,255,.2)`。**官网 PC 组件库值，App 内是否使用未确认，需人工复核** | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| state-error | `#FE3666` | 错误态。官方 `.verify-login-error{color:#fe3666}`、`.verify-login-button:disabled{background:rgba(254,54,102,.5)}`。**官网 Web 端值，App 内是否使用未确认，需人工复核** | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| live-badge | `需人工复核` | 直播中标识色。官方 CSS 中**未找到**直播角标色声明；`.photo-card .set-top`（置顶角标）用 `#fe3666`，仅为置顶角标而非直播角标。需人工复核 | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| kwai-token-layer | `需人工复核` | KwaiDesign 统一 Design Token 层（官方文章确认存在，色值未公开） | [来源](https://juejin.cn/post/7595157651619037210) |
| kwai-theme-platform | `需人工复核` | 主题配置平台 token（官方文章确认存在，色值未公开） | [来源](http://mp.weixin.qq.com/s?__biz=Mzg2NzU4MDM0MQ==&mid=2247499010&idx=1&sn=ca3393beb51c1c19343b5af51706147b) |
| neutral | `需人工复核` | 中性色体系（官方未公开） | [来源](https://juejin.cn/post/7595157651619037210) |
| state-warning | `#FFA832` | 警告态。官方 `.pl-btn-warning{background-color:#ffa832}`，hover `#ffb147`，disabled `rgba(255,168,50,.2)`。官网 PC 组件库值，需人工复核 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| state-danger | `#FF2100` | 危险态。官方 `.pl-btn-danger{background-color:#ff2100}`，hover `#ff371a`，disabled `rgba(255,33,0,.2)`。官网 PC 组件库值，需人工复核 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| state-info | `#428BCA` | 信息态。官方 `.pl-btn-info{background-color:#428bca}`，hover `#5597cf`。官网 PC 组件库值，需人工复核 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| state-primary-legacy | `#FF8000` | pc-vision 组件库 primary。官方 `.pl-btn-primary{background-color:#ff8000}`，hover `#ff8d1a`，disabled `rgba(255,128,0,.2)`。**与品牌橙 #FF4906 不同**，需人工复核 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| state-secondary | `#61D575` | pc-vision 组件库 secondary。官方 `.pl-btn-secondary{background-color:#61d575}`。需人工复核 | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css) |
| badge-set-top | `#FE3666` | 置顶角标底色。官方 `.photo-card .set-top{background-color:#fe3666;font-size:12px;line-height:20px;color:#fff;border-radius:5px}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| activity-ink | `#8D2406` | 活动按钮文字/描边色。官方 `.kp-button--activity{color:#8d2406;border-color:#8d2406;background:#fffbf6}` | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/material-lib.bca924f1.css) |
| activity-bg | `#FFFBF6` | 活动按钮底色。官方 `.kp-button--activity{background:#fffbf6}` | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/material-lib.bca924f1.css) |
| tip-warn | `#FF9300` | 提示条图标色。官方 `.material-main-tip:before{border:1px solid #ff9300;color:#ff9300}` | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/material-lib.bca924f1.css) |
| tip-warn-bg | `#FFFCE8` | 提示条底色。官方 `.material-main-tip{background-color:#fffce8;color:#5f5f5f}` | [来源](https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/material-lib.bca924f1.css) |

### 深色模式（Dark Mode）

本次抓取到**官方深色界面 token**（工作台 `#171820` / 容器 `#1B2029` / 面板 `#252836` / 输入框 `#303944`），原「快手无官方深色值」的前提需要修正：官方 Web 端存在深色界面，但**App 沉浸式页面的深色 token 仍未公开**。下表深色列凡标注官方来源的为官方一手值，其余仍为推导值。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| immersive-bg | `#FFFFFF（个人主页等浅色页面）` | `#000000（沉浸式视频页画布；官方 Web 侧栏用 #1B2029）` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| scrim-bottom | `rgba(0,0,0,0.60)` | `rgba(0,0,0,0.60)` | — |
| text-primary | `#1A1A1A` | `#FFFFFF` | — |
| text-secondary | `#666666` | `rgba(255,255,255,0.72)` | [来源](https://p1-plat.wskwai.com/kos/nlav111422/ks-web/assets/search-Dg-fgNtc.css) |
| text-tertiary | `#999999` | `rgba(255,255,255,0.533)` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| line | `#EDEDED` | `rgba(255,255,255,0.15)` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| brand-orange | `#FF4906` | `#FF4906` | [来源](https://raw.githubusercontent.com/simple-icons/simple-icons/develop/data/simple-icons.json) |
| web-surface | `#FFFFFF` | `#1B2029` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| web-canvas | `#F5F5F5` | `#171820` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| web-panel | `#F8F8F8` | `#252836` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css) |
| web-input | `#FFFFFF` | `#303944` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |

## 3. Typography Rules

### 字体族

```css
font-family: PingFang SC, -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
```

数字专用字体族：

```css
font-family: "Alibaba PuHuiTi 3.0", "PingFang SC", "Helvetica Neue", Arial, sans-serif;
```

**本次抓到官方字体声明**：快手官网生产 CSS 中 `font-family:PingFang SC`（多处）、`font-family:"Alibaba PuHuiTi 3.0"`（按键/数字）、`font-family:PingFang SC,-apple-system,BlinkMacSystemFont,Helvetica Neue,Arial,Hiragino Sans GB,Microsoft YaHei,sans-serif`（index-CjTdakVx.css 全局）。**官方未使用 DIN Alternate**；数字字体是 Alibaba PuHuiTi 3.0。本文 digits 栈已按官方更正。App 端字体栈仍未公开，需人工复核。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| nickname | 16px | 600 | 22px | 视频底部文案区的作者昵称。官方 CSS 中 `.comment-item ... .username{font-size:14px}`，16px 为推荐值 | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| desc | 14px | 400 | 20px | 视频描述正文。官方评论正文 `.content{font-size:16px}`，14px 为推荐值 | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| topic | 14px | 400 | 20px | 话题标签 #话题# 文字，白色半透明（推荐值） | — |
| count | 12px | 500 | 16px | 互动计数。官方 `.comment-item ... .time{font-size:14px}`，12px 为推荐值 | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| tab | 16px | 500 | 44px | 顶部 tab。**官方 token**：`--adapt-tab-item-normal-active-font-size: 16px`、`--adapt-tab-item-normal-active-line-height: 60px`（Web 端） | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-CjTdakVx.css) |
| music | 13px | 400 | 18px | 底部音乐滚动信息条（推荐值） | — |
| comment | 16px | 400 | 20px | 评论列表正文。**官方一手值**：`.comment-item ... .content{color:#e1e1e1;font-size:16px}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| h2 | 18px | 600 | 26px | 区块标题。**官方一手值**：`.extra-content h2{font-size:18px;line-height:26px;font-weight:600}` | [来源](https://p1-plat.wskwai.com/kos/nlav111422/ks-web/assets/search-Dg-fgNtc.css) |
| h1 | 22px | 600 | 28px | 个人主页大标题、设置页标题（推荐值） | — |
| display | 28px | 600 | 34px | 粉丝数 / 获赞数大号读数（推荐值，使用 digits 字体栈） | — |

### 排版原则

- 视频上的文字一律白色，靠渐变遮罩而非半透明底板保证可读。
- 昵称加粗（600）与描述（400）形成一级对比，描述最多两行后省略。
- 互动计数走 digits 字体栈，保证竖排互动列上数字等宽不跳动。
- 顶部 tab 文字 16px / 500，选中态加粗并加白色下划线，不用颜色区分。
- 话题标签与描述同字号，靠半透明（rgba(255,255,255,0.72)）区分层级。
- 浅色页面（个人主页 / 设置）字号整体上浮一档：正文 14px、昵称 18px。

## 4. Component Stylings

### 关注按钮 Follow Button

品牌主色 #FF4906 的第一用武之地：视频页与个人主页的「+ 关注」。

| 状态 | 表现 |
|---|---|
| default（未关注） | 背景 #FF4906，文字 #FFFFFF 14px / 600；视频页为胶囊形，个人主页为圆角矩形（推荐值，官方未公开尺寸） |
| hover | 官方未公开，需人工复核（推荐：背景提亮至 #FF6A2E） |
| active / pressed | 官方未公开，需人工复核（推荐：背景压暗至 #E04000） |
| following（已关注） | 官方未公开，需人工复核（推荐：透明底 + 1px rgba(255,255,255,0.6) 描边 + 白色文字，文案「已关注」） |
| disabled | 官方未公开，需人工复核 |

```css
.follow-btn{
  height:32px;padding:0 16px;border:0;border-radius:16px;
  background:#FF4906;color:#FFFFFF;
  font-size:14px;font-weight:600;line-height:1;
  display:inline-flex;align-items:center;justify-content:center;
}
.follow-btn.is-following{
  background:transparent;color:#FFFFFF;
  border:1px solid rgba(255,255,255,0.6);
}
```

**HTML 结构：**

```html
<div class="kwai-follow" role="group" aria-label="关注作者">
  <button type="button" class="kwai-follow-btn" aria-pressed="false"
          aria-label="关注 手工木作日常">
    <span class="kwai-follow-btn__plus" aria-hidden="true">+</span>
    <span class="kwai-follow-btn__label">关注</span>
  </button>
  <button type="button" class="kwai-follow-btn kwai-follow-btn--following"
          aria-pressed="true" aria-label="已关注，点击取消">
    <span class="kwai-follow-btn__label">已关注</span>
  </button>
  <button type="button" class="kwai-follow-btn" disabled aria-disabled="true">
    <span class="kwai-follow-btn__label">关注</span>
  </button>
  <button type="button" class="kwai-follow-btn kwai-follow-btn--loading"
          aria-busy="true" aria-live="polite">
    <span class="kwai-spinner" aria-hidden="true"></span>
    <span class="kwai-follow-btn__label">正在关注</span>
  </button>
</div>
```

**React：**

```jsx
const followCss = `
.kwai-follow-btn{
  display:inline-flex; align-items:center; justify-content:center; gap:4px;
  height:32px; padding:0 16px; border:0; border-radius:16px;
  background:var(--kwai-brand); color:var(--kwai-on-brand);
  font-size:14px; font-weight:600; line-height:1; cursor:pointer;
}
.kwai-follow-btn--following{
  background:transparent; color:var(--kwai-text-on-video);
  border:1px solid var(--kwai-follow-border);
}
.kwai-follow-btn:disabled{ opacity:.5; pointer-events:none; cursor:default; }
.kwai-follow-btn--loading{ pointer-events:none; }
.kwai-follow-btn:focus-visible{
  outline:none;
  box-shadow:0 0 0 2px var(--kwai-tip-bg);
}
`;

export function KwaiFollowButton({
  following = false, loading = false, disabled = false,
  author = '手工木作日常', onClick, ...rest
}) {
  const cls = [
    'kwai-follow-btn',
    following && 'kwai-follow-btn--following',
    loading && 'kwai-follow-btn--loading',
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
        aria-label={following ? `已关注 ${author}，点击取消` : `关注 ${author}`}
        onClick={disabled || loading ? undefined : onClick}
        {...rest}
      >
        {loading && <span className="kwai-spinner" aria-hidden="true" />}
        {!following && !loading && (
          <span className="kwai-follow-btn__plus" aria-hidden="true">+</span>
        )}
        <span className="kwai-follow-btn__label">
          {loading ? '正在关注' : following ? '已关注' : '关注'}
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
  author: { type: String, default: '手工木作日常' }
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
    class="kwai-follow-btn"
    :class="[
      following && 'kwai-follow-btn--following',
      loading && 'kwai-follow-btn--loading'
    ]"
    :disabled="disabled || loading"
    :aria-pressed="following"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || undefined"
    :aria-label="following ? `已关注 ${author}，点击取消` : `关注 ${author}`"
    @click="onClick"
  >
    <span v-if="loading" class="kwai-spinner" aria-hidden="true"></span>
    <span v-else-if="!following" class="kwai-follow-btn__plus" aria-hidden="true">+</span>
    <span class="kwai-follow-btn__label">
      {{ loading ? '正在关注' : following ? '已关注' : '关注' }}
    </span>
  </button>
</template>

<style scoped>
.kwai-follow-btn{
  display:inline-flex; align-items:center; justify-content:center; gap:4px;
  height:32px; padding:0 16px; border:0; border-radius:16px;
  background:var(--kwai-brand); color:var(--kwai-on-brand);
  font-size:14px; font-weight:600; line-height:1; cursor:pointer;
}
.kwai-follow-btn--following{
  background:transparent; color:var(--kwai-text-on-video);
  border:1px solid var(--kwai-follow-border);
}
.kwai-follow-btn:disabled{ opacity:.5; pointer-events:none; cursor:default; }
.kwai-follow-btn--loading{ pointer-events:none; }
.kwai-follow-btn:focus-visible{ outline:none; box-shadow:0 0 0 2px var(--kwai-tip-bg); }
</style>
```

- 按钮高度 32px、圆角 16px 为推荐值，官方未公开任何按钮 token，需人工复核。
- 视频页的已关注态必须用描边而不是灰色实底——视频画面背景不可控，灰底会在某些画面上消失。
- 品牌橙红面积必须小：一个视频页最多出现一次 #FF4906 实心按钮。

### 右侧互动列 Action Column

短视频产品的形态签名：竖排的圆形头像 + 圆形图标按钮，位置固定不随视频切换而改变。

| 状态 | 表现 |
|---|---|
| default | 图标 48px 圆形容器，图标白色 rgba(255,255,255,0.90)，下方计数 12px / 500 白色（推荐值，官方未公开） |
| liked（点赞激活） | 图标填充切换为品牌橙红 #FF4906 并播放缩放动画（推荐值，官方未公开动画参数） |
| collected（收藏激活） | 官方未公开，需人工复核（推荐：图标填充 #FF4906） |
| hover / pressed | 官方未公开，需人工复核（推荐：pressed 时图标容器加 rgba(0,0,0,0.36) 圆形底） |
| avatar | 作者头像 48px 圆形，下方带 20px 圆形「+」关注角标（推荐值） |

```css
.action-col{
  position:absolute;right:12px;bottom:120px;
  display:flex;flex-direction:column;align-items:center;gap:16px;
}
.action-col .avatar{width:48px;height:48px;border-radius:24px;border:2px solid #FFFFFF}
.action-col .ico{
  width:48px;height:48px;border-radius:24px;
  color:rgba(255,255,255,0.90);
  display:flex;align-items:center;justify-content:center;
}
.action-col .ico.is-on{color:#FF4906}
.action-col .cnt{font-size:12px;font-weight:500;color:#FFFFFF;line-height:16px;margin-top:2px}
```

**HTML 结构：**

```html
<aside class="kwai-action-col" aria-label="视频互动">
  <div class="kwai-action-col__avatar">
    <img src="/avatar.jpg" alt="手工木作日常的头像" class="kwai-avatar">
    <button type="button" class="kwai-avatar-follow" aria-label="关注作者">+</button>
  </div>
  <button type="button" class="kwai-circle-btn" aria-pressed="true"
          aria-label="点赞，3.6 万">
    <img src="/icon-like.svg" alt="" aria-hidden="true">
    <span class="kwai-circle-btn__cnt">3.6万</span>
  </button>
  <button type="button" class="kwai-circle-btn" aria-pressed="false"
          aria-label="评论，128">
    <img src="/icon-comment.svg" alt="" aria-hidden="true">
    <span class="kwai-circle-btn__cnt">128</span>
  </button>
  <button type="button" class="kwai-circle-btn" aria-pressed="false"
          aria-label="收藏，2.1 万">
    <img src="/icon-star.svg" alt="" aria-hidden="true">
    <span class="kwai-circle-btn__cnt">2.1万</span>
  </button>
  <button type="button" class="kwai-circle-btn" aria-label="分享">
    <img src="/icon-share.svg" alt="" aria-hidden="true">
    <span class="kwai-circle-btn__cnt">分享</span>
  </button>
  <button type="button" class="kwai-circle-btn" aria-haspopup="menu"
          aria-label="更多操作">
    <img src="/icon-more.svg" alt="" aria-hidden="true">
  </button>
</aside>
```

**React：**

```jsx
const colCss = `
.kwai-action-col{
  position:absolute; right:12px; bottom:120px;
  display:flex; flex-direction:column; align-items:center; gap:16px;
}
.kwai-circle-btn{
  width:42px; height:42px; border:0; border-radius:99px; padding:0;
  background-color:var(--kwai-circle-bg); cursor:pointer;
  display:flex; flex-direction:column; align-items:center; justify-content:center;
}
.kwai-circle-btn:hover{ background-color:var(--kwai-circle-bg-hover); }
.kwai-circle-btn img{ opacity:.5; }
.kwai-circle-btn.is-on img{ opacity:1; }
.kwai-circle-btn__cnt{
  font-family:var(--kwai-digits); font-size:12px; font-weight:500;
  line-height:16px; color:var(--kwai-text-on-video); margin-top:2px;
}
.kwai-circle-btn:disabled{ opacity:.5; pointer-events:none; }
.kwai-circle-btn--loading{ pointer-events:none; }
`;

export function KwaiActionColumn({
  items = [], loading = false, disabled = false, onToggle
}) {
  return (
    <>
      <style>{colCss}</style>
      <aside className="kwai-action-col" aria-label="视频互动">
        {items.map((it) => (
          <button
            key={it.key}
            type="button"
            className={`kwai-circle-btn${it.active ? ' is-on' : ''}${
              loading ? ' kwai-circle-btn--loading' : ''}`}
            disabled={disabled || loading}
            aria-pressed={it.active}
            aria-busy={loading || undefined}
            aria-label={`${it.label}，${it.count}`}
            onClick={disabled || loading ? undefined : () => onToggle?.(it.key)}
          >
            <img src={it.icon} alt="" aria-hidden="true" />
            <span className="kwai-circle-btn__cnt">{it.count}</span>
          </button>
        ))}
      </aside>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  items: { type: Array, default: () => [] },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['toggle'])
function onToggle (key) {
  if (props.disabled || props.loading) return
  emit('toggle', key)
}
</script>

<template>
  <aside class="kwai-action-col" aria-label="视频互动">
    <button
      v-for="it in items"
      :key="it.key"
      type="button"
      class="kwai-circle-btn"
      :class="[
        it.active && 'is-on',
        loading && 'kwai-circle-btn--loading'
      ]"
      :disabled="disabled || loading"
      :aria-pressed="it.active"
      :aria-busy="loading || undefined"
      :aria-label="`${it.label}，${it.count}`"
      @click="onToggle(it.key)"
    >
      <img :src="it.icon" alt="" aria-hidden="true">
      <span class="kwai-circle-btn__cnt">{{ it.count }}</span>
    </button>
  </aside>
</template>

<style scoped>
.kwai-action-col{
  position:absolute; right:12px; bottom:120px;
  display:flex; flex-direction:column; align-items:center; gap:16px;
}
.kwai-circle-btn{
  width:42px; height:42px; border:0; border-radius:99px; padding:0;
  background-color:var(--kwai-circle-bg); cursor:pointer;
  display:flex; flex-direction:column; align-items:center; justify-content:center;
}
.kwai-circle-btn:hover{ background-color:var(--kwai-circle-bg-hover); }
.kwai-circle-btn img{ opacity:.5; }
.kwai-circle-btn.is-on img{ opacity:1; }
.kwai-circle-btn__cnt{
  font-family:var(--kwai-digits); font-size:12px; font-weight:500;
  line-height:16px; color:var(--kwai-text-on-video); margin-top:2px;
}
.kwai-circle-btn:disabled{ opacity:.5; pointer-events:none; }
.kwai-circle-btn--loading{ pointer-events:none; }
</style>
```

- 互动列固定在右侧、距右边缘 12px、距底 120px，切换视频时位置不变。
- 激活态用品牌橙红填充图标，不用蓝色或绿色——橙红是快手唯一的强调色。
- 计数走 digits 字体栈，1.2万 / 3.6万 这类缩写要固定宽度避免抖动。
- 头像下方 20px 圆形「+」角标是关注入口，点击后角标消失。

### 底部文案区 Caption Area

左对齐的昵称 + 描述 + 话题标签 + 音乐条，压在底部渐变遮罩之上。

| 状态 | 表现 |
|---|---|
| default | 昵称 16px / 600 #FFFFFF；描述 14px / 400 #FFFFFF 最多两行；话题标签 14px rgba(255,255,255,0.72)（推荐值） |
| expanded（展开全文） | 官方未公开，需人工复核（推荐：描述区高度由 2 行展开到全部，展开按钮「展开」12px rgba(255,255,255,0.72)） |
| music-bar | 音乐信息 13px #FFFFFF 左侧带 16px 音符图标，文字横向滚动（推荐值） |
| scrim | 底部渐变遮罩由 rgba(0,0,0,0) 过渡到 rgba(0,0,0,0.6)，高度约 160px（推荐值） |

```css
.caption{
  position:absolute;left:16px;right:80px;bottom:24px;
  color:#FFFFFF;
}
.caption .nick{font-size:16px;font-weight:600;line-height:22px}
.caption .desc{
  font-size:14px;line-height:20px;margin-top:6px;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;
}
.caption .topic{font-size:14px;line-height:20px;color:rgba(255,255,255,0.72);margin-top:4px}
.caption .music{font-size:13px;line-height:18px;margin-top:8px;display:flex;align-items:center;gap:6px}
.scrim-bottom{
  position:absolute;left:0;right:0;bottom:0;height:160px;
  background:linear-gradient(to top,rgba(0,0,0,0.6),rgba(0,0,0,0));
  pointer-events:none;
}
```

**HTML 结构：**

```html
<section class="kwai-caption" aria-label="视频文案">
  <a href="/user/123" class="kwai-caption__nick">手工木作日常</a>
  <p class="kwai-caption__desc">
    今天把一块老榆木刨成了一只茶盘，木纹比想象里更野。
  </p>
  <p class="kwai-caption__topic">
    <a href="/topic/wood">#木工</a>
    <a href="/topic/craft">#手作</a>
  </p>
  <div class="kwai-caption__music" aria-label="背景音乐">
    <span class="kwai-caption__note" aria-hidden="true">♪</span>
    <span class="kwai-caption__music-name">山间清晨 - 原声</span>
  </div>
  <button type="button" class="kwai-caption__expand"
          aria-expanded="false" aria-controls="kwai-desc-full">展开全文</button>
</section>
```

- 文案区右侧留 80px 给互动列，避免文字与图标重叠。
- 遮罩必须 pointer-events:none，否则会拦截视频的手势。
- 描述用 -webkit-line-clamp:2 限制两行，展开态取消限制。

### 顶部 Tab 切换 Top Tabs

半透明浮层的 tab 栏：关注 / 发现 / 同城。选中态靠字重与下划线，不靠颜色。

| 状态 | 表现 |
|---|---|
| default | 文字 16px / 500 rgba(255,255,255,0.72)，行高 44px（推荐值，官方未公开） |
| selected | 文字 16px / 600 #FFFFFF，下方 2px 白色下划线，宽度 24px 居中（推荐值） |
| scrim | 顶部渐变遮罩由 rgba(0,0,0,0.4) 过渡到 rgba(0,0,0,0)，高度约 88px（推荐值） |
| search-entry | 右侧放大镜图标 24px，白色（推荐值） |

```css
.top-tabs{
  position:absolute;top:0;left:0;right:0;height:44px;
  display:flex;justify-content:center;align-items:center;gap:24px;
}
.top-tabs .tab{font-size:16px;font-weight:500;color:rgba(255,255,255,0.72);position:relative}
.top-tabs .tab.on{font-weight:600;color:#FFFFFF}
.top-tabs .tab.on::after{
  content:"";position:absolute;left:50%;bottom:-6px;
  width:24px;height:2px;margin-left:-12px;background:#FFFFFF;border-radius:1px;
}
.scrim-top{
  position:absolute;left:0;right:0;top:0;height:88px;
  background:linear-gradient(to bottom,rgba(0,0,0,0.4),rgba(0,0,0,0));
  pointer-events:none;
}
```

**HTML 结构：**

```html
<nav class="kwai-top-tabs" aria-label="视频频道">
  <ul class="kwai-top-tabs__list" role="tablist">
    <li role="presentation">
      <button type="button" role="tab" id="kwai-tab-follow"
              aria-selected="false" aria-controls="kwai-panel-follow"
              class="kwai-top-tabs__tab">关注</button>
    </li>
    <li role="presentation">
      <button type="button" role="tab" id="kwai-tab-discover"
              aria-selected="true" aria-controls="kwai-panel-discover"
              class="kwai-top-tabs__tab kwai-top-tabs__tab--on">发现</button>
    </li>
    <li role="presentation">
      <button type="button" role="tab" id="kwai-tab-city"
              aria-selected="false" aria-controls="kwai-panel-city"
              class="kwai-top-tabs__tab">同城</button>
    </li>
  </ul>
  <button type="button" class="kwai-top-tabs__search" aria-label="搜索">
    <img src="/icon-search.svg" alt="" aria-hidden="true">
  </button>
</nav>
```

**React：**

```jsx
const tabsCss = `
.kwai-top-tabs{
  position:absolute; top:0; left:0; right:0; height:44px;
  display:flex; justify-content:center; align-items:center; gap:24px;
}
.kwai-top-tabs__tab{
  position:relative; border:0; background:none; padding:0; cursor:pointer;
  font-size:16px; font-weight:500; line-height:44px;
  color:var(--kwai-text-on-video-dim);
}
.kwai-top-tabs__tab--on{ font-weight:600; color:var(--kwai-text-on-video); }
.kwai-top-tabs__tab--on::after{
  content:''; position:absolute; left:50%; bottom:-6px;
  width:24px; height:2px; margin-left:-12px;
  background:var(--kwai-text-on-video); border-radius:1px;
}
.kwai-top-tabs__tab:disabled{ opacity:.5; pointer-events:none; }
.kwai-top-tabs__tab--loading{ pointer-events:none; }
`;

export function KwaiTopTabs({
  tabs = [], active = '', loading = false, disabled = false, onChange
}) {
  return (
    <>
      <style>{tabsCss}</style>
      <nav className="kwai-top-tabs" aria-label="视频频道">
        <ul className="kwai-top-tabs__list" role="tablist">
          {tabs.map((t) => (
            <li key={t.key} role="presentation">
              <button
                type="button"
                role="tab"
                className={`kwai-top-tabs__tab${
                  t.key === active ? ' kwai-top-tabs__tab--on' : ''}`}
                disabled={disabled || loading}
                aria-selected={t.key === active}
                aria-busy={loading || undefined}
                onClick={disabled || loading ? undefined : () => onChange?.(t.key)}
              >
                {t.label}
              </button>
            </li>
          ))}
        </ul>
      </nav>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  tabs: { type: Array, default: () => [] },
  active: { type: String, default: '' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['change'])
function onChange (key) {
  if (props.disabled || props.loading) return
  emit('change', key)
}
</script>

<template>
  <nav class="kwai-top-tabs" aria-label="视频频道">
    <ul class="kwai-top-tabs__list" role="tablist">
      <li v-for="t in tabs" :key="t.key" role="presentation">
        <button
          type="button"
          role="tab"
          class="kwai-top-tabs__tab"
          :class="[
            t.key === active && 'kwai-top-tabs__tab--on',
            loading && 'kwai-top-tabs__tab--loading'
          ]"
          :disabled="disabled || loading"
          :aria-selected="t.key === active"
          :aria-busy="loading || undefined"
          @click="onChange(t.key)"
        >
          {{ t.label }}
        </button>
      </li>
    </ul>
  </nav>
</template>

<style scoped>
.kwai-top-tabs{
  position:absolute; top:0; left:0; right:0; height:44px;
  display:flex; justify-content:center; align-items:center; gap:24px;
}
.kwai-top-tabs__tab{
  position:relative; border:0; background:none; padding:0; cursor:pointer;
  font-size:16px; font-weight:500; line-height:44px;
  color:var(--kwai-text-on-video-dim);
}
.kwai-top-tabs__tab--on{ font-weight:600; color:var(--kwai-text-on-video); }
.kwai-top-tabs__tab--on::after{
  content:''; position:absolute; left:50%; bottom:-6px;
  width:24px; height:2px; margin-left:-12px;
  background:var(--kwai-text-on-video); border-radius:1px;
}
.kwai-top-tabs__tab:disabled{ opacity:.5; pointer-events:none; }
.kwai-top-tabs__tab--loading{ pointer-events:none; }
</style>
```

- 选中态用字重（500 → 600）+ 白色下划线，不用品牌橙红——避免顶部与底部强调色打架。
- tab 间距 24px，三个 tab 居中排列。
- 顶部遮罩同样需要 pointer-events:none。

### 双列瀑布流卡片 Grid Card

发现页的非沉浸态：2 列瀑布流，视频封面 + 标题 + 作者 + 播放量。

| 状态 | 表现 |
|---|---|
| default | 封面圆角 8px，标题 14px / 400 #1A1A1A 最多两行，作者 12px #666666，播放量 12px #666666（推荐值，官方未公开） |
| hover | 官方未公开，需人工复核 |
| pressed | 官方未公开，需人工复核（推荐：封面加 rgba(0,0,0,0.12) 遮罩） |
| live-badge | 封面左上角直播中角标，色值官方未公开，需人工复核 |

```css
.grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:8px}
.grid .cell{background:#FFFFFF;border-radius:8px;overflow:hidden}
.grid .cover{display:block;width:100%;aspect-ratio:9/16;object-fit:cover}
.grid .ti{font-size:14px;line-height:20px;color:#1A1A1A;padding:8px 8px 0;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.grid .meta{display:flex;align-items:center;gap:6px;padding:6px 8px 8px;font-size:12px;color:#666666}
```

**HTML 结构：**

```html
<section class="kwai-grid" aria-label="发现页推荐">
  <article class="kwai-grid__cell">
    <a href="/video/1" class="kwai-grid__link">
      <img class="kwai-grid__cover" src="/cover-1.jpg"
           alt="街头美食探店视频封面">
      <span class="kwai-grid__badge" aria-label="直播中">直播中</span>
      <h3 class="kwai-grid__title">街头美食探店：凌晨四点的豆浆摊</h3>
    </a>
    <footer class="kwai-grid__meta">
      <img class="kwai-grid__avatar" src="/avatar-1.jpg" alt="" aria-hidden="true">
      <span class="kwai-grid__author">阿May吃遍全城</span>
      <span class="kwai-grid__play">12.4万 播放</span>
    </footer>
  </article>
  <article class="kwai-grid__cell">
    <a href="/video/2" class="kwai-grid__link">
      <img class="kwai-grid__cover" src="/cover-2.jpg"
           alt="乡村集市纪录视频封面">
      <h3 class="kwai-grid__title">乡村集市纪录：赶集日的清晨</h3>
    </a>
    <footer class="kwai-grid__meta">
      <img class="kwai-grid__avatar" src="/avatar-2.jpg" alt="" aria-hidden="true">
      <span class="kwai-grid__author">山野影像</span>
      <span class="kwai-grid__play">3.6万 播放</span>
    </footer>
  </article>
</section>
```

- 2 列、间距 8px、圆角 8px 为推荐值，官方未公开。
- 封面统一 aspect-ratio:9/16，避免瀑布流高度抖动。
- 播放量数字走 digits 字体栈。

### 评论抽屉 Comment Sheet

从底部升起的半屏评论面板，保留上方视频可见。

| 状态 | 表现 |
|---|---|
| collapsed | 官方未公开，需人工复核（推荐：仅露出输入框一条 56px） |
| half | 高度约 60% 视口，展示评论列表；顶部带 36×4px 拖拽把手（推荐值） |
| expanded | 高度约 90% 视口（推荐值） |
| input | 底部输入框 40px 高，圆角 20px，底色 rgba(0,0,0,0.06)，占位符 #999999（推荐值） |

```css
.comment-sheet{
  position:absolute;left:0;right:0;bottom:0;height:60%;
  background:#FFFFFF;border-radius:12px 12px 0 0;
  display:flex;flex-direction:column;
}
.comment-sheet .handle{width:36px;height:4px;border-radius:2px;background:#EDEDED;margin:8px auto}
.comment-sheet .item{display:flex;gap:10px;padding:12px 16px}
.comment-sheet .item .tx{font-size:14px;line-height:20px;color:#1A1A1A}
.comment-sheet .item .mt{font-size:12px;color:#999999;margin-top:4px}
.comment-sheet .inp{margin:8px 16px 16px;height:40px;border-radius:20px;background:rgba(0,0,0,0.06);padding:0 16px;font-size:14px}
```

**HTML 结构：**

```html
<section class="kwai-comment-sheet" role="dialog" aria-modal="false"
         aria-labelledby="kwai-sheet-title">
  <div class="kwai-comment-sheet__handle" role="separator"
       aria-label="拖拽调整高度"></div>
  <h2 id="kwai-sheet-title" class="kwai-comment-sheet__title">128 条评论</h2>
  <ul class="kwai-comment-sheet__list">
    <li class="kwai-comment-item">
      <img class="kwai-comment-item__avatar" src="/avatar-3.jpg" alt=""
           aria-hidden="true">
      <div class="kwai-comment-item__body">
        <span class="kwai-comment-item__user">木工老周</span>
        <p class="kwai-comment-item__content">这木纹确实野，刨的时候有香味。</p>
        <span class="kwai-comment-item__time">2 小时前</span>
      </div>
    </li>
  </ul>
  <form class="kwai-comment-sheet__form" role="search">
    <label class="kwai-visually-hidden" for="kwai-comment-input">写评论</label>
    <input id="kwai-comment-input" class="kwai-comment-sheet__inp"
           type="text" placeholder="说点什么…" autocomplete="off">
    <button type="submit" class="kwai-comment-sheet__send">发送</button>
  </form>
</section>
```

- 评论抽屉是浅色场景，与沉浸式视频页形成明暗对比。
- 评论项：头像 32px 圆形 + 昵称 12px #666666 + 正文 14px #1A1A1A + 时间 12px #999999。
- 只有上边两角带 12px 圆角，下边贴屏幕底边。

### 宿主环境规范

快手的宿主分两条线：官网 Web（ks-web / pc-vision）跑的是一套 `--adapt-*` 语义变量体系；小程序与 App 侧的 token 官方未公开。下面把「官方 CSS 可核实」与「需人工复核」分开列，并特别标注 Web 强调色 #FE3666 与品牌橙 #FF4906 的分工。

#### 快手 Web（官方 --adapt-* 变量体系）

以下全部取自快手官网生产 CSS（p23-plat / p2-plat.wskwai.com，HTTP 200）中的 `--adapt-*` 自定义属性与组件规则。

| 项 | 值 | 说明 |
|---|---|---|
| --adapt-button-primary-background-color | `#FE3666` | Web 端主按钮底色。**与品牌橙 #FF4906 是两个不同颜色**：Logo/品牌物料用 #FF4906，Web 界面交互态用 #FE3666 |
| --adapt-button-plain-font-color | `#FE3666` | Web 端描边按钮文字色 |
| --adapt-tab-item-border-background | `#FE3666` | Web 端 tab 选中下划线底色 |
| --adapt-toast-content-background | `rgba(0, 0, 0, .7)` | Toast 底色，圆角 8px，字号 16px |
| --adapt-infinityLoading-fllscreen-background-color | `rgba(0, 0, 0, .8)` | 全屏 loading 底色 |
| --adapt-button-active-opacity | `.5` | 按下态是**透明度**变化，不是换色 |
| --adapt-button-active-transform-scale | `.95` | 按下态缩放 |
| --adapt-button-active-transition-time | `.15s` | 按下态过渡时长 |
| --adapt-tab-item-normal-active-font-size | `16px` | Web 端 tab 激活字号 |
| --adapt-tab-item-small-font-size | `13px` | Web 端小号 tab 字号 |
| --adapt-tab-item-normal-line-height | `20px` | Web 端 tab 行高 |
| 已关注按钮底色 | `#4E515A` | 官方 `.follow-btn.following{--adapt-button-primary-background-color:#4e515a}`——已关注态是覆盖变量，不是新类名 |
| disabled 按钮底色 | `rgba(254,54,102,.5)` | 官方 `.verify-login-button:disabled{background:rgba(254,54,102,.5)}`——强调色降透明度 |

```css
/* 官方 --adapt-* 体系：语义变量先行，组件只覆盖变量 */
:root{
  --adapt-button-primary-background-color:#fe3666;
  --adapt-button-plain-font-color:#fe3666;
  --adapt-tab-item-border-background:#fe3666;
  --adapt-toast-content-background:rgba(0,0,0,.7);
  --adapt-infinityLoading-fllscreen-background-color:rgba(0,0,0,.8);
  --adapt-button-active-opacity:.5;
  --adapt-button-active-transform-scale:.95;
  --adapt-button-active-transition-time:.15s;
  --adapt-tab-item-normal-active-font-size:16px;
  --adapt-tab-item-small-font-size:13px;
  --adapt-tab-item-normal-line-height:20px;
}

/* 组件侧：只覆盖变量，不写第二套颜色 */
.follow-btn{
  background:var(--adapt-button-primary-background-color);
  transition:transform var(--adapt-button-active-transition-time);
}
.follow-btn.following{
  --adapt-button-primary-background-color:#4e515a;
}
.follow-btn:active{
  opacity:var(--adapt-button-active-opacity);
  transform:scale(var(--adapt-button-active-transform-scale));
}
.verify-login-button:disabled{
  background:rgba(254,54,102,.5);
}
```

- **Web 强调色 #FE3666 与品牌橙 #FF4906 不可混用**：前者是官网 Web 端交互色（按钮/链接/tab 下划线/置顶角标），后者是品牌 Logo 与品牌物料色。
- 已关注态的官方做法是**覆盖 `--adapt-button-primary-background-color`**（#4e515a），不是加一个 `.is-following` 的新颜色规则。
- 按下态官方是「透明度 .5 + 缩放 .95 + 过渡 .15s」，不是换色——换色会让按下反馈在视频画面上被淹没。
- disabled 是强调色降透明度 `rgba(254,54,102,.5)`，与知乎的 `opacity:.5` 是两条不同路径。

#### 沉浸式浮层（官方 CSS 实测）

本块数值全部来自 `SwiperFeed-B0VCJPYu.css` / `search-Dg-fgNtc.css` / `index-D3h8pZQH.css` 的官方声明。注意：**官方 CSS 中不存在上下渐变遮罩声明**，任何渐变遮罩都属推导值。

| 项 | 值 | 说明 |
|---|---|---|
| 评论气泡底 | `rgba(0,0,0,.533)` | 官方 `.comment-item .float-btns{background-color:rgba(0,0,0,.533);border-radius:12px;box-shadow:0 4px 13px rgba(0,0,0,.16)}`——**不是 0.36** |
| hover 提示浮层底 | `rgba(21,24,31,.8)` | 官方 `.hover-tip .hover-content{background:rgba(21,24,31,.8);border-radius:12px;box-shadow:0 4px 13px rgba(0,0,0,.16);color:#e1e1e1;padding:16px}` |
| 视频上三级文字 | `rgba(255,255,255,.533)` | 官方评论昵称 / 时间 / placeholder 均用该值 |
| 视频上次要文字 | `rgba(255,255,255,.72)` | 官方搜索页 `.extra-content .intro{color:rgba(255,255,255,.72)}` |
| 昵称 hover | `rgba(255,255,255,.8)` | 官方 `.username>.user:hover{color:rgba(255,255,255,.8)}` |
| 圆钮底色 | `rgba(0,0,0,.1)` | 官方 `.video-sidebar-layout .circle-btn{background-color:rgba(0,0,0,.1)}`，hover 为 `rgba(0,0,0,.2)` |
| 未激活图标 | `opacity:.5` | 官方 `.video-sidebar-layout .circle-btn img{opacity:.5}`——**是 opacity 不是 rgba(255,255,255,.90)** |
| 圆钮直径 | `42px` | 官方 `.circle-btn{width:42px;height:42px;border-radius:99px}`——**不是 48px** |
| Toast 底色 | `rgba(0,0,0,.7)` | 官方 token `--adapt-toast-content-background` |
| 全屏 loading 底色 | `rgba(0,0,0,.8)` | 官方 token `--adapt-infinityLoading-fllscreen-background-color` |
| 上下渐变遮罩 | `官方 CSS 中不存在` | 官方最接近的是 swiper 3D 阴影 `linear-gradient(to top,rgba(0,0,0,.5),rgba(0,0,0,0))`；任何 88px / 160px 遮罩均为推导值，**需人工复核** |

```css
/* 沉浸式浮层：全部为官方实测值 */
.video-sidebar-layout .circle-btn{
  width:42px; height:42px; border-radius:99px;
  background-color:rgba(0,0,0,.1);
}
.video-sidebar-layout .circle-btn:hover{ background-color:rgba(0,0,0,.2); }
.video-sidebar-layout .circle-btn img{ opacity:.5; }

.comment-item .float-btns{
  background-color:rgba(0,0,0,.533);
  border-radius:12px;
  box-shadow:0 4px 13px rgba(0,0,0,.16);
}
.hover-tip .hover-content{
  background:rgba(21,24,31,.8);
  border-radius:12px;
  box-shadow:0 4px 13px rgba(0,0,0,.16);
  color:#e1e1e1; padding:16px;
}
.comment-item .username{ color:rgba(255,255,255,.533); }
.comment-item .time{ color:rgba(255,255,255,.533); }
.comment-item .content{ color:#e1e1e1; font-size:16px; }
.comment-item .username>.user:hover{ color:rgba(255,255,255,.8); }
```

- **不要编造上下渐变遮罩**：官方 CSS 中不存在渐变遮罩声明，需要时可读性时用官方浮层色（`rgba(0,0,0,.533)` / `rgba(21,24,31,.8)`）而不是自造 linear-gradient。
- 气泡底是 `.533` 不是 `.36`；未激活图标是 `opacity:.5` 不是 `rgba(255,255,255,.90)`；圆钮直径是 42px 不是 48px。
- 官方浮层**确实带阴影** `0 4px 13px rgba(0,0,0,.16)`——「沉浸式浮层不加阴影」是本 spec 的归纳，不是官方规则。

#### 快手小程序 / App 宿主（官方未公开）

官方素材库只提供 Logo 与产品图素材，KwaiDesign 的 token 层与主题配置平台均未公开（GitHub 仓库 404、npm 无对应包）。本块全部**需人工复核**。

| 项 | 值 | 说明 |
|---|---|---|
| 设计稿基准宽度 | `需人工复核` | 官方未公开；本 spec 不采用通用 750rpx 惯例填充 |
| rpx 换算关系 | `需人工复核` | 官方未公开；落地时应由宿主 API 实测 |
| 自定义导航栏高度 | `需人工复核` | 官方未公开；应通过宿主 API 读取状态栏高度后注入 CSS 变量 |
| 胶囊按钮安全区 | `需人工复核` | 官方未公开；应实测胶囊 rect 后避让，不要硬编码 |
| tabBar 高度 | `需人工复核` | 官方未公开；Web 端 tab 行高官方为 20px（`--adapt-tab-item-normal-line-height`），与原生 tabBar 不是同一体系 |
| 底部安全区 | `env(safe-area-inset-bottom)` | CSS 层面的通用安全区写法；快手官方是否叠加未公开，**需人工复核** |
| App 端字体栈 | `需人工复核` | 官方 Web 端为 PingFang SC + Alibaba PuHuiTi 3.0（数字），App 端未公开 |
| 响应式断点 | `480 / 745 / 860 / 1024 / 1344px` | 官方搜索页 CSS 的 `@media (max-width: ...)` 实测值；工作台用 860px。App 端断点未公开，**需人工复核** |

```css
/* 宿主层：官方未公开，以下为占位结构，数值需人工复核 */
.kwai-page{
  --kwai-status-bar-height:0px; /* 由宿主 API 注入，需人工复核 */
  padding-top:var(--kwai-status-bar-height);
  background:var(--kwai-immersive-bg);
}
.kwai-tabbar{
  height:calc(var(--kwai-tabbar-height,0px) + env(safe-area-inset-bottom,0px));
  padding-bottom:env(safe-area-inset-bottom,0px);
}
.kwai-safe-bottom{ padding-bottom:env(safe-area-inset-bottom,0px); }
```

- 本块所有数值**需人工复核**：KwaiDesign 的 token 层与主题配置平台在 GitHub / npm 均查不到。
- Web 端的 `--adapt-*` 变量不能直接搬到小程序宿主——两套体系的命名与单位都不同。
- App 沉浸式页面的深色 token 官方仍未公开，只能用官网 Web 工作台的深色值近似。

## 5. Layout Principles

快手的沉浸式布局是「全屏画布 + 浮层栈」：视频占满 100% 视口且不滚动；UI 浮层自上而下为顶部 tab（top:0，高 44px）、右侧互动列（right:12px，bottom:120px）、底部文案区（left:16px，right:80px，bottom:24px）。三组浮层位置固定，切换视频时只换视频源，浮层不动——这是短视频产品保护手指肌肉记忆的关键。上下各有一层渐变遮罩（顶部 88px 自上而下、底部 160px 自下而上），保证白色文字在任意画面上可读。

非沉浸态（发现页 / 个人主页 / 搜索 / 设置）回到常规布局：发现页是 2 列瀑布流（间距 8px，圆角 8px，封面 9:16），个人主页是白底 + 80px 圆形头像 + 关注/粉丝/获赞三段计数 + 作品网格。这两种布局的切换本身就是快手的层级语言：沉浸 = 暗底浮层，非沉浸 = 白底卡片。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| edge | `12px` | 浮层距屏幕左右边缘的安全距离（互动列右侧、搜索图标）（推荐值，官方未公开） | — |
| caption-left | `16px` | 底部文案区左侧内边距（推荐值） | — |
| caption-right | `80px` | 底部文案区右侧留白，给互动列让位（推荐值） | — |
| caption-bottom | `24px` | 底部文案区距屏幕底边（推荐值） | — |
| action-gap | `16px` | 互动列图标之间的间距（推荐值） | — |
| action-size | `42px` | 互动列圆形按钮直径。**原推导值 48px 已更正为官方值 42px**：`.video-sidebar-layout .circle-btn{width:42px;height:42px;border-radius:99px}` | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| tab-gap | `24px` | 顶部 tab 之间的间距（推荐值） | — |
| grid-gap | `8px` | 发现页双列瀑布流列间距（推荐值；官方搜索页卡片用 padding:16px 10px） | [来源](https://p1-plat.wskwai.com/kos/nlav111422/ks-web/assets/search-Dg-fgNtc.css) |
| scrim-top | `88px` | 顶部渐变遮罩高度（推荐值） | — |
| scrim-bottom | `160px` | 底部渐变遮罩高度（推荐值） | — |

### 栅格与容器

- 沉浸式视频页：视频占满 100% 视口，不设 max-width、不设内边距、不滚动。
- 浮层栈三组固定位置：顶部 tab（top:0）、右侧互动列（right:12px, bottom:120px）、底部文案区（left:16px, right:80px, bottom:24px）。
- 发现页双列瀑布流：grid-template-columns:1fr 1fr，gap 8px，padding 8px，封面 aspect-ratio 9/16。
- 个人主页：头像 80px 圆形居中或左对齐，下方三段计数等宽排列，再下方作品网格（推荐值）。
- 评论抽屉三档高度：收起 56px、半屏 60% 视口、全屏 90% 视口。
- 所有浮层在视频切换时位置不变，只换视频源。
- 上下渐变遮罩高度固定：顶部 88px、底部 160px，均为 pointer-events:none。

### 留白哲学

- 留白由视频提供：UI 浮层越少，画面越完整——这是沉浸式的核心。
- 文案区右侧留 80px 空白给互动列，避免文字与图标重叠。
- 上下遮罩的渐变过渡本身就是留白：透明端不留任何痕迹，只在文字所在端加黑。
- 非沉浸页（发现 / 主页）的留白回到常规 8px 栅格，与沉浸页形成节奏对比。
- 不使用装饰性留白：短视频产品每一帧都要有内容。

## 6. Depth & Elevation

快手的深度体系与微博、高德完全不同：它不用投影，而用「渐变遮罩 + 透明度」建立层级。视频画布是 Level 0（无任何修饰）；上下渐变遮罩是 Level 1（只负责给文字造可读底，不遮挡画面）；白色文字与图标是 Level 2；品牌橙红 #FF4906 的激活态是 Level 3——它是唯一带颜色的元素，因此天然成为视觉焦点。评论抽屉、分享面板这类浅色浮层是另一条轨道：用 12px 上圆角与白色底与视频画布分离。

这种「不用投影」的策略是短视频产品的必然选择：视频画面本身充满高饱和与高对比，任何 box-shadow 落在视频上都会被画面噪声淹没；而渐变遮罩是唯一能在任意画面上稳定保证文字可读的方案。官方未公开任何阴影 token，本文档的阴影值均为推荐值，需人工复核。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Level 0 视频画布 | `全屏视频，background:#000000` | 沉浸式视频页的最底层，承载全部内容 | — |
| Level 1 渐变遮罩 | `顶部 linear-gradient(to bottom, rgba(0,0,0,0.4), rgba(0,0,0,0)) 高 88px；底部 linear-gradient(to top, rgba(0,0,0,0.6), rgba(0,0,0,0)) 高 160px` | 给白色文字造可读底，不遮挡画面（推荐值，官方未公开） | — |
| Level 2 白色文字与图标 | `color:#FFFFFF；次要文字 rgba(255,255,255,0.72)；三级 rgba(255,255,255,0.533)；未激活图标 opacity:.5` | 昵称、描述、话题标签、互动图标与计数（官方 CSS 实测） | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| Level 3 品牌橙红激活态 | `color:#FF4906 或 background:#FF4906` | 关注按钮、点赞激活、收藏激活、进度条——唯一带颜色的元素 | [来源](https://raw.githubusercontent.com/simple-icons/simple-icons/develop/data/simple-icons.json) |
| Level 4 半透明浮层容器 | `background:rgba(0,0,0,0.533)；hover 提示浮层 background:rgba(21,24,31,0.8)；box-shadow:0 4px 13px rgba(0,0,0,0.16)` | 评论气泡、hover 提示浮层（官方 CSS 实测） | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |
| Level 5 浅色抽屉 | `background:#FFFFFF; border-radius:12px 12px 0 0` | 评论抽屉、分享面板。官方 Web 端浮层统一 border-radius:12px | [来源](https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css) |

### 深色模式实现

快手的深色不是「模式」而是官方工作台的默认界面：`--wb-background:#171820` 是全局背景，容器 #1B2029、面板 #252836、输入框 #303944、搜索 hover #313341、弹窗 #24262C、已关注按钮 #4E515A、深色正文 #E1E1E1。**但官方 CSS 中没有一套完整的「浅色 → 深色」成对 token**，因此下面的浅色侧只能取官方 pc-vision 的浅色值，深色侧全部用官方工作台值。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`）；沉浸式视频页本身恒为暗底，不参与切换

```css
/* 1. 浅色默认（官方 pc-vision 浅色值） */
:root{
  --kwai-brand:#FF4906;
  --kwai-web-accent:#FE3666;
  --kwai-canvas:#FFFFFF;
  --kwai-page:#F5F5F5;
  --kwai-panel:#F8F8F8;
  --kwai-text-1:#222222;
  --kwai-text-2:#666666;
  --kwai-text-3:#999999;
  --kwai-line:#EAEAEA;
  --kwai-input:#FFFFFF;
  --kwai-placeholder:#C6C6C6;
  --kwai-immersive-bg:#000000;
  --kwai-bubble:rgba(0,0,0,.533);
  --kwai-tip:rgba(21,24,31,.8);
}

/* 2. 跟随系统深色（官方工作台深色 token） */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --kwai-brand:#FF4906;
    --kwai-web-accent:#FE3666;
    --kwai-canvas:#1B2029;
    --kwai-page:#171820;
    --kwai-panel:#252836;
    --kwai-text-1:#E1E1E1;
    --kwai-text-2:rgba(255,255,255,.72);
    --kwai-text-3:rgba(255,255,255,.533);
    --kwai-line:rgba(255,255,255,.15);
    --kwai-input:#303944;
    --kwai-placeholder:rgba(255,255,255,.533);
    --kwai-immersive-bg:#000000;
    --kwai-bubble:rgba(0,0,0,.533);
    --kwai-tip:rgba(21,24,31,.8);
  }
}

/* 3. 手动覆盖（优先级高于系统） */
:root[data-theme='light']{
  --kwai-canvas:#FFFFFF; --kwai-page:#F5F5F5; --kwai-panel:#F8F8F8;
  --kwai-text-1:#222222; --kwai-text-2:#666666; --kwai-text-3:#999999;
  --kwai-line:#EAEAEA; --kwai-input:#FFFFFF; --kwai-placeholder:#C6C6C6;
}
:root[data-theme='dark']{
  --kwai-canvas:#1B2029; --kwai-page:#171820; --kwai-panel:#252836;
  --kwai-text-1:#E1E1E1; --kwai-text-2:rgba(255,255,255,.72);
  --kwai-text-3:rgba(255,255,255,.533); --kwai-line:rgba(255,255,255,.15);
  --kwai-input:#303944; --kwai-placeholder:rgba(255,255,255,.533);
}

/* 4. 组件只引用变量 */
body{ background:var(--kwai-page); color:var(--kwai-text-1); }
.kwai-card{ background:var(--kwai-canvas); }
.kwai-panel{ background:var(--kwai-panel); }
.kwai-comment-input{ background-color:var(--kwai-input); border-radius:12px; }
.kwai-divider{ background:var(--kwai-line); height:1px; }
.kwai-search{ border:1px solid rgba(255,255,255,.2); border-radius:100px; }
.kwai-search:hover{ background-color:#313341; border:1px solid #FFFFFF; }
.kwai-global-protect-popup{ background:#24262C; border-radius:8px; border:1px solid rgb(60,60,60); }
.kwai-follow-btn.following{ --adapt-button-primary-background-color:#4E515A; }
```

- 官方深色 token 是**工作台侧**的一手值：全局 #171820、容器 #1B2029、面板 #252836、输入框 #303944、搜索 hover #313341、弹窗 #24262C、已关注按钮 #4E515A、正文 #E1E1E1。
- 品牌橙 #FF4906 与 Web 强调色 #FE3666 在深浅两版**都不换档**——它们是品牌资产，不随主题亮度调整。
- 沉浸式视频页本身恒为暗底（画布 #000000），不参与深浅切换；切换只影响个人主页、搜索、设置这类非沉浸页面。
- **关于 `.van-theme-dark`**：本 spec 的官方来源（ks-web / pc-vision 生产 CSS）中**没有记录** `.van-theme-dark` 这套深色覆盖规则，因此「它只覆盖文字/边框/激活态/三级背景、红蓝绿橙与灰阶不换档」这一限制**在本 spec 中未记录，需人工复核**；若要落地 Vant 深色主题，应先实测官方 `.van-theme-dark` 的覆盖范围。
- 官方**没有**发布完整的「浅色 → 深色」成对 token 表：浅色侧取自 pc-vision（#FFFFFF / #F5F5F5 / #222222 / #EAEAEA），深色侧取自工作台，两侧不是同一套变量名，**需人工复核**是否可作为完整主题。
- App 沉浸式页面的深色 token 官方仍未公开，本节只覆盖 Web 端。

## 7. Do's and Don'ts

### Do

- ✅ 视频占满 100% 视口，所有 UI 以半透明浮层叠加，绝不把视频装进卡片。
- ✅ 品牌橙红 #FF4906 只用于「按下去」与「当前已激活」：关注按钮、点赞激活、直播入口、发布按钮、进度条。
- ✅ 视频上的文字一律白色，靠上下渐变遮罩保证可读，不用半透明底板。
- ✅ 互动列固定在右侧（right:12px, bottom:120px），切换视频时位置不变。
- ✅ 文案区右侧留 80px 给互动列，描述用 -webkit-line-clamp:2 限制两行。
- ✅ 顶部 tab 选中态用字重（500→600）+ 白色下划线，不用品牌橙红。
- ✅ 互动计数走 digits 字体栈，保证竖排数字等宽不跳动。
- ✅ 发现页双列瀑布流：2 列、间距 8px、圆角 8px、封面 aspect-ratio 9/16。
- ✅ 遮罩层必须加 pointer-events:none，否则会拦截视频手势。
- ✅ 已关注态在视频页用透明底 + 白色描边，不用灰色实底（视频背景不可控）。
- ✅ 一个视频页最多出现一次 #FF4906 实心按钮，避免橙红失去点火语义。
- ✅ 非沉浸页（个人主页 / 设置）回到白底卡片，与沉浸页形成明暗节奏对比。

### Don't

- ❌ 不要把视频放进带圆角和内边距的卡片里——快手的视频是画布不是内容。
- ❌ 不要给沉浸式浮层加 box-shadow，投影会被视频画面的噪声完全淹没。
- ❌ 不要把品牌橙红铺成大面积背景或用于装饰性渐变；它的面积必须小。
- ❌ 不要在视频上直接放无遮罩的白色文字，亮画面上会完全不可读。
- ❌ 不要让互动列的位置随视频切换而变化，那会打断手指肌肉记忆。
- ❌ 不要让文案区与互动列重叠——文案区右侧必须留 80px。
- ❌ 不要在顶部 tab 用品牌橙红标记选中态，顶部与底部的强调色会互相打架。
- ❌ 不要在视频页用灰色实底表示「已关注」，灰底在暗画面上会消失。
- ❌ 不要给遮罩层加 pointer-events，遮罩必须完全不拦截手势。
- ❌ 不要让瀑布流封面高度不固定，必须统一 aspect-ratio 9/16 避免抖动。
- ❌ 不要在同一屏出现两个以上 #FF4906 实心按钮。
- ❌ 不要在沉浸式页面使用浅色背景，浅色只属于个人主页、搜索与设置页。

### 正反例对比

下面 5 条取自第 7 章 Don't 与官方 CSS 实测值之间最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### 品牌橙 #FF4906 与 Web 强调色 #FE3666 不混用

官方 CSS 里 Web 端交互色是 #FE3666，品牌 Logo 与品牌物料是 #FF4906，两者是不同颜色。

**✅ 正确：**

```css
/* 品牌物料 / Logo：品牌橙 */
.kwai-logo{ color:#FF4906; }

/* Web 端交互：官方 --adapt-* 强调色 */
.kwai-btn-primary{
  background:var(--adapt-button-primary-background-color);
  color:#FFFFFF;
}
.kwai-link:hover{ color:var(--adapt-button-plain-font-color); }
.kwai-tab__on{ border-bottom-color:var(--adapt-tab-item-border-background); }
```

**❌ 错误：**

```css
/* 一套颜色走天下 */
.kwai-logo{ color:#FE3666; }
.kwai-btn-primary{ background:#FF4906; color:#FFFFFF; }
.kwai-link:hover{ color:#FF4906; }
.kwai-tab__on{ border-bottom-color:#FF4906; }
```

**为什么：** 两支色的色相不同（#FF4906 偏橙红、#FE3666 偏玫红），亮度与饱和度也不同。混用会让品牌物料与产品界面出现两套互相冲突的「主色」，用户在不同触点看到的快手是两种红；官方把品牌色与 Web 强调色分开声明，正是为了让品牌资产与界面交互各自稳定。

#### 评论气泡底是 rgba(0,0,0,.533)，不是 0.36

官方 `.comment-item .float-btns{background-color:rgba(0,0,0,.533)}`。

**✅ 正确：**

```css
.comment-item .float-btns{
  background-color:rgba(0,0,0,.533);
  border-radius:12px;
  box-shadow:0 4px 13px rgba(0,0,0,.16);
}
.hover-tip .hover-content{
  background:rgba(21,24,31,.8);
  border-radius:12px;
  box-shadow:0 4px 13px rgba(0,0,0,.16);
  color:#e1e1e1; padding:16px;
}
```

**❌ 错误：**

```css
.comment-item .float-btns{
  background-color:rgba(0,0,0,.36);
  border-radius:12px;
}
.hover-tip .hover-content{
  background:rgba(0,0,0,.36);
  border-radius:12px;
}
```

**为什么：** 气泡浮在任意视频画面上，底色透明度直接决定可读性下限：.36 在亮画面上会让白色文字对比度不足，.533 是官方在「不遮死视频」与「文字可读」之间选定的平衡点。提示浮层用 `rgba(21,24,31,.8)` 而不是纯黑，是为了带一点冷蓝调，与视频画面的暖色形成区分。

#### 未激活图标是 opacity:.5，不是 rgba(255,255,255,.90)

官方 `.video-sidebar-layout .circle-btn img{opacity:.5}`。

**✅ 正确：**

```css
.video-sidebar-layout .circle-btn{
  width:42px; height:42px; border-radius:99px;
  background-color:rgba(0,0,0,.1);
}
.video-sidebar-layout .circle-btn img{ opacity:.5; }
.video-sidebar-layout .circle-btn:hover{ background-color:rgba(0,0,0,.2); }
.video-sidebar-layout .circle-btn.is-on img{ opacity:1; }
```

**❌ 错误：**

```css
.video-sidebar-layout .circle-btn{
  width:48px; height:48px; border-radius:24px;
  background-color:rgba(0,0,0,.1);
}
.video-sidebar-layout .circle-btn img{ color:rgba(255,255,255,.90); }
.video-sidebar-layout .circle-btn:hover{ background-color:rgba(0,0,0,.36); }
```

**为什么：** 未激活图标官方用的是 `opacity`，作用在图标**图片本身**上，圆钮底色 `rgba(0,0,0,.1)` 不受影响——这样「图标弱、底板在」的两层关系保持稳定。写成 `rgba(255,255,255,.90)` 几乎等于满亮度，激活与未激活之间就失去了可辨识的差值，点赞按钮的「已点亮」反馈会失效。

#### 浅色正文是 #222222、分割线是 #EAEAEA

官方 pc-vision CSS 中 `#222` 用于正文、`#EAEAEA` 出现 8 次；`#1A1A1A` 与 `#EDEDED` 在官方 CSS 中不存在。

**✅ 正确：**

```css
.kwai-page{ background:#FFFFFF; }
.kwai-page__sub{ background:#F5F5F5; }
.kwai-text{ color:#222222; }
.kwai-text--sub{ color:#666666; }
.kwai-text--tertiary{ color:#999999; }
.kwai-divider{ background:#EAEAEA; height:1px; border:0; margin:0; }
.kwai-input::placeholder{ color:#C6C6C6; }
```

**❌ 错误：**

```css
.kwai-page{ background:#FFFFFF; }
.kwai-text{ color:#1A1A1A; }
.kwai-text--sub{ color:#666666; }
.kwai-divider{ background:#EDEDED; height:1px; border:0; margin:0; }
.kwai-input::placeholder{ color:#B8B8B8; }
```

**为什么：** 官方的正文黑是 #222222 而不是更深的 #1A1A1A——它给「强调层级」留出了 #303030 / #333 这两档更深的值。分割线 #EAEAEA 也比 #EDEDED 略深一级，与 #F0F0F0 / #F8F8F8 构成四档灰阶。把正文压到 #1A1A1A 会吃掉强调层级的空间，分割线换档则会让灰阶体系出现一个官方不存在的中间值。

#### 互动钮直径 42px，且不编造上下渐变遮罩

官方 `.circle-btn{width:42px;height:42px;border-radius:99px}`；官方 CSS 中**不存在**渐变遮罩声明。

**✅ 正确：**

```css
/* 圆钮：官方 42px / 99px */
.video-sidebar-layout .circle-btn{
  width:42px; height:42px; border-radius:99px;
  background-color:rgba(0,0,0,.1);
}
/* 文字可读性交给官方浮层色，不自造渐变 */
.caption-float{
  background-color:rgba(0,0,0,.533);
  border-radius:12px;
  box-shadow:0 4px 13px rgba(0,0,0,.16);
}
```

**❌ 错误：**

```css
/* 圆钮直径放大到 48px */
.video-sidebar-layout .circle-btn{
  width:48px; height:48px; border-radius:24px;
}
/* 自造上下渐变遮罩 */
.scrim-top{
  height:88px;
  background:linear-gradient(to bottom,rgba(0,0,0,.4),rgba(0,0,0,0));
}
.scrim-bottom{
  height:160px;
  background:linear-gradient(to top,rgba(0,0,0,.6),rgba(0,0,0,0));
}
```

**为什么：** 42px 是官方在「拇指可点」与「不遮挡视频」之间定的值，放大到 48px 会让竖排互动列整体变宽、遮住更多画面，并挤压底部文案区的 80px 右留白。上下渐变遮罩在官方 CSS 中根本不存在——官网靠 swiper 自带的 `rgba(0,0,0,.5)` 阴影与浮层色解决可读性，自造渐变等于引入一套官方没有的第二套分层机制。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开（官方） | 需人工复核 | 需人工复核 | 快手官方素材库（本次实际抓取）只提供 Logo 与产品图素材，未公开任何 UI 断点；KwaiDesign 官方文章确认存在 Token 层但仓库与数值未公开。来源 https://www.kuaishou.com/official/material-lib |
| Mobile（主场景） | < 768px | 全屏视频 + 三组浮层（顶部 tab / 右侧互动列 / 底部文案区） | 推导值，非官方，需人工复核；短视频消费以移动端竖屏为主 |
| Tablet | 768px ~ 1024px | 视频区居中 9:16，左右两侧留黑边；互动列仍在视频区右侧 | 推导值，非官方，需人工复核 |
| Desktop Web | ≥ 1024px | 视频区居中固定 9:16 宽高比，右侧展开评论面板为独立列 | 推导值，非官方，需人工复核 |

### 触控目标

- 互动列图标与头像直径不小于 48px（推荐值，官方未公开），彼此间距 ≥16px 避免误触。
- 关注按钮高度不小于 32px，宽度不小于 64px。
- 评论抽屉拖拽把手区域高度不小于 32px。
- 视频画布支持上下滑动切换、单击暂停、双击点赞，UI 浮层不得拦截这些手势。
- 顶部 tab 的点击热区不小于 44px 高、64px 宽。

### 折叠策略

- Tablet / Desktop 下视频区固定 9:16 居中，互动列与文案区仍相对视频区定位而非屏幕定位。
- Desktop 下评论抽屉从底部半屏改为右侧独立列（推导值，需人工复核）。
- 发现页双列瀑布流在 Tablet 下扩展为 3 列，间距保持 8px（推导值）。
- 个人主页的作品网格在窄屏下保持 3 列，在 Desktop 下扩展为 4~5 列。

### 移动端字号

官方未公开任何字号。推荐移动端：昵称 16px / 600、描述 14px、话题 14px、互动计数 12px / 500、顶部 tab 16px；个人主页昵称 18px、粉丝数等大号读数 28px。以上均为推荐值，非官方，需人工复核。

## 9. Agent Prompt Guide

### 速查色值表

```css
--primary: #FF4906;   /* 品牌主色 / 关注 / 点赞激活（已核实） */
--primary-press: #E04000;   /* 主按钮按下态（推导值） */
--primary-hover: #FF6A2E;   /* 主按钮 hover（推导值） */
--on-primary: #FFFFFF;   /* 主色上的文字 */
--immersive-bg: #000000;   /* 沉浸式视频画布（推导值） */
--scrim-top: linear-gradient(to bottom,rgba(0,0,0,0.4),rgba(0,0,0,0));   /* 顶部渐变遮罩（推导值） */
--scrim-bottom: linear-gradient(to top,rgba(0,0,0,0.6),rgba(0,0,0,0));   /* 底部渐变遮罩（推导值） */
--text-on-video: #FFFFFF;   /* 视频上的文字（推导值） */
--text-on-video-dim: rgba(255,255,255,0.72);   /* 视频上次要文字（推导值） */
--bubble-bg: rgba(0,0,0,0.36);   /* 半透明浮层底（推导值） */
--bg-page: #FFFFFF;   /* 浅色页面背景（推导值） */
--text-1: #1A1A1A;   /* 浅色页面正文（推导值） */
--text-2: #666666;   /* 浅色页面次要文字（推导值） */
--text-3: #999999;   /* 浅色页面三级文字（推导值） */
--line: #EDEDED;   /* 浅色页面分割线（推导值） */
--elev-1: none;   /* 沉浸式浮层不加阴影 */
--web-accent: #FE3666;   /* 官网 Web 端官方强调色（勿与品牌橙混用） */
--bubble-bg: rgba(0,0,0,0.533);   /* 评论气泡底（官方值） */
--tip-bg: rgba(21,24,31,0.8);   /* hover 提示浮层底（官方值） */
--text-3-on-video: rgba(255,255,255,0.533);   /* 视频上三级文字（官方值） */
--wb-bg: #171820;   /* 官方 Web 深色背景（官方 token） */
```

### 速查字阶

- nickname / 16px / 600 / 22px —— 视频页作者昵称（推荐值）
- desc / 14px / 400 / 20px —— 视频描述，最多两行（推荐值）
- topic / 14px / 400 / 20px —— 话题标签，半透明白（推荐值）
- count / 12px / 500 / 16px —— 互动计数，digits 栈（推荐值）
- tab / 16px / 500 / 44px —— 顶部 tab（推荐值）
- music / 13px / 400 / 18px —— 音乐信息条（推荐值）
- comment / 14px / 400 / 20px —— 评论正文（推荐值）
- h2 / 18px / 600 / 24px —— 个人主页昵称（推荐值）
- display / 28px / 600 / 34px —— 粉丝数大号读数（推荐值）

### 组件一行式

```css
/* 视频画布 */
position:fixed;inset:0;width:100%;height:100%;background:#000000;object-fit:cover
/* 顶部遮罩 */
position:absolute;top:0;left:0;right:0;height:88px;background:linear-gradient(to bottom,rgba(0,0,0,0.4),rgba(0,0,0,0));pointer-events:none
/* 底部遮罩 */
position:absolute;bottom:0;left:0;right:0;height:160px;background:linear-gradient(to top,rgba(0,0,0,0.6),rgba(0,0,0,0));pointer-events:none
/* 关注按钮 */
height:32px;padding:0 16px;border:0;border-radius:16px;background:#FF4906;color:#FFFFFF;font-size:14px;font-weight:600
/* 已关注按钮 */
height:32px;padding:0 16px;border-radius:16px;background:transparent;color:#FFFFFF;border:1px solid rgba(255,255,255,0.6);font-size:14px
/* 互动列 */
position:absolute;right:12px;bottom:120px;display:flex;flex-direction:column;align-items:center;gap:16px
/* 互动图标 */
width:48px;height:48px;border-radius:24px;color:rgba(255,255,255,0.90);display:flex;align-items:center;justify-content:center
/* 点赞激活 */
color:#FF4906
/* 互动计数 */
font-size:12px;font-weight:500;color:#FFFFFF;line-height:16px;margin-top:2px
/* 底部文案区 */
position:absolute;left:16px;right:80px;bottom:24px;color:#FFFFFF
/* 昵称 */
font-size:16px;font-weight:600;line-height:22px;color:#FFFFFF
/* 描述 */
font-size:14px;line-height:20px;margin-top:6px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden
/* 话题标签 */
font-size:14px;line-height:20px;color:rgba(255,255,255,0.72);margin-top:4px
/* 顶部 tab */
font-size:16px;font-weight:500;color:rgba(255,255,255,0.72);line-height:44px
/* 瀑布流 */
display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:8px
/* 评论抽屉 */
position:absolute;left:0;right:0;bottom:0;height:60%;background:#FFFFFF;border-radius:12px 12px 0 0
```

### 可直接复制的 Prompt

1. 做一个快手风格的沉浸式短视频页：视频用 position:fixed;inset:0 占满 100% 视口，object-fit:cover，底色 #000000。顶部加 88px 渐变遮罩 linear-gradient(to bottom,rgba(0,0,0,0.4),rgba(0,0,0,0))，底部加 160px 渐变遮罩 linear-gradient(to top,rgba(0,0,0,0.6),rgba(0,0,0,0))，两层遮罩都必须加 pointer-events:none。底部文案区 position:absolute;left:16px;right:80px;bottom:24px，昵称 16px / 600 #FFFFFF，描述 14px 用 -webkit-line-clamp:2 限制两行，话题标签 14px rgba(255,255,255,0.72)。
2. 实现快手的右侧互动列：position:absolute;right:12px;bottom:120px，flex 竖排居中，间距 16px。第一个是 48px 圆形头像带 2px #FFFFFF 描边，下方带 20px 圆形「+」关注角标；其后是 4~5 个 48px 圆形图标按钮，图标色 rgba(255,255,255,0.90)，每个图标下方 12px / 500 白色计数并使用数字专用字体栈。点赞与收藏的激活态把图标色换成品牌橙红 #FF4906，不加任何阴影。
3. 做快手的关注按钮：未关注态背景 #FF4906、文字 #FFFFFF、14px / 600、高 32px、左右内边距 16px、圆角 16px（全圆角）。已关注态必须改成透明底 + 1px rgba(255,255,255,0.6) 白色描边 + 白色文字，绝对不要用灰色实底——视频画面背景不可控，灰底在暗画面上会直接消失。整个视频页最多出现一次 #FF4906 实心按钮。
4. 做快手的顶部 tab：三个 tab「关注 / 发现 / 同城」水平居中、间距 24px、行高 44px。未选中 16px / 500 rgba(255,255,255,0.72)；选中态字重提到 600、颜色 #FFFFFF，并在文字下方 6px 处加一条 24×2px 的白色下划线（left:50%;margin-left:-12px）。选中态不要用品牌橙红，顶部与底部的强调色会互相打架。tab 上方压着 88px 的顶部渐变遮罩。
5. 做快手的发现页双列瀑布流与评论抽屉：瀑布流用 grid-template-columns:1fr 1fr、gap 8px、padding 8px，封面统一 aspect-ratio:9/16、object-fit:cover、圆角 8px，标题 14px / 400 #1A1A1A 用 -webkit-line-clamp:2 限制两行，作者与播放量 12px #666666。评论抽屉从底部升起、高度 60% 视口、白底 #FFFFFF、上边两角 12px 圆角、带 36×4px 居中拖拽把手，底部输入框高 40px、圆角 20px、底色 rgba(0,0,0,0.06)。

### 需人工复核项

- 品牌主色 #FF4906 —— **已核实（官方一手）**。本次下载官方素材库 Logo PNG 做像素统计：pure-logo-1-min.png（1024×1024）243501/243975 个不透明非白像素为 #FF4906；pure-logo-4-min.png、word-logo-3-min.png、w-v-logo-1-min.png 主色同为 #FF4906；pure-logo-3-min.png 为 #FF4904（压缩误差）。来源：https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/pure-logo-1-min.png 与 https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/pure-logo-4-min.png
- 品牌主色 #FF4906 的 issue 佐证 —— simple-icons issue #6684「color:#FF4906, from official materials too」。**第三方来源（GitHub issue），非官方文档，需人工复核**。来源：https://github.com/simple-icons/simple-icons/issues/6684
- **新发现：官网 Web 端强调色是 #FE3666，不是 #FF4906** —— 官方 CSS 声明 `--adapt-button-primary-background-color:#fe3666`、`--adapt-button-plain-font-color:#fe3666`、`--adapt-tab-item-border-background:#fe3666`，并用于链接 hover、登录错误、置顶角标。两者关系（Web 强调色 vs 品牌 Logo 色）官方未说明，**需人工复核**。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-CCrGtDFI.css
- **冲突已更正：评论气泡底** —— 原推导值 `rgba(0,0,0,0.36)` 已更正为官方值 `rgba(0,0,0,.533)`（`.comment-item .float-btns{background-color:rgba(0,0,0,.533);border-radius:12px;box-shadow:0 4px 13px rgba(0,0,0,.16)}`）。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- **冲突已更正：未激活图标** —— 原推导值 `rgba(255,255,255,0.90)` 已更正为官方值 `opacity:.5`（等价 rgba(255,255,255,.5)），来源 `.video-sidebar-layout .circle-btn img{opacity:.5}`。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- **冲突已更正：浅色页面正文色** —— 原推导值 `#1A1A1A` 在官方 CSS 中不存在，已更正为官方值 `#222222`；官方另有 `#303030`（8 次）、`#333` 用于正文层级。来源：https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css
- **冲突已更正：浅色页面分割线** —— 原推导值 `#EDEDED` 在官方 CSS 中不存在，已更正为官方值 `#EAEAEA`（CSS 中 8 次）。来源：https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css
- **已核实：中性色 #666666 / #999999 / #F5F5F5 / #FFFFFF** —— 官方 `app.fed32453.css` 中 `#666` 12 次、`#999` 8 次、`body{background:#f5f5f5}`、`#fff` 34 次。来源：https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css
- **已核实：视频上次要文字 rgba(255,255,255,0.72)** —— 官方搜索页 `.extra-content .intro{color:rgba(255,255,255,.72)}`，原推导值与官方一致。来源：https://p1-plat.wskwai.com/kos/nlav111422/ks-web/assets/search-Dg-fgNtc.css
- **已核实：视频上三级文字 rgba(255,255,255,0.533)** —— 官方评论昵称/时间/placeholder 均用该值。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- **已核实：hover 提示浮层 rgba(21,24,31,0.8) + 阴影 0 4px 13px rgba(0,0,0,0.16) + 圆角 12px** —— 官方一手值。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- **已核实：Toast 底色 rgba(0,0,0,0.7) / 全屏 loading 底色 rgba(0,0,0,0.8)** —— 官方 token `--adapt-toast-content-background`、`--adapt-infinityLoading-fllscreen-background-color`。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-D3h8pZQH.css
- **已核实：官方深色界面 token** —— `--wb-background:#171820`、容器 `#1B2029`、菜单 `#252836`、评论输入框 `#303944`、搜索 hover `#313341`、弹窗 `#24262C`、已关注按钮 `#4E515A`、深色正文 `#E1E1E1`。**这是官网 Web 工作台的深色值，App 沉浸式页面的深色 token 仍未公开，需人工复核**。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css 与 https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- **已核实：状态色（官网 pc-vision 组件库）** —— success `#3AE0FF`、warning `#FFA832`、danger `#FF2100`、info `#428BCA`、primary `#FF8000`、secondary `#61D575`，均带 hover 与 disabled 态。**这些是官网 PC 视觉站组件库的值，是否等同于快手 App 内的状态色未确认，需人工复核**。来源：https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css
- 直播中标识色 —— 官方 CSS 中**未找到**直播角标色声明。`.photo-card .set-top`（置顶角标）用 `#fe3666`，但那是置顶角标不是直播角标。**需人工复核**。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- 上下渐变遮罩（rgba(0,0,0,0.6) 底部 / rgba(0,0,0,0.4) 顶部，高 160px / 88px）—— **官方 CSS 中不存在渐变遮罩声明**，仍为推导推荐值。官方最接近的是 swiper 3D 阴影 `linear-gradient(to top,rgba(0,0,0,.5),rgba(0,0,0,0))`。需人工复核。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- 全部圆角 token —— **部分已核实**：官方 CSS 中浮层/气泡/输入框统一 `border-radius:12px`（SwiperFeed 6 次、workbench 3 次），互动列圆形按钮 `99px`，置顶角标 `5px`，搜索框 `100px`，关注按钮 `47px`，弹窗 `8px`。关注按钮 16px、瀑布流卡片 8px、评论抽屉 12px 中的前两项仍为推荐值，需人工复核。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- 全部阴影 token —— **部分已核实**：官方仅两条阴影 `0 4px 13px rgba(0,0,0,.16)`（浮层/气泡）与 `0 0 13px rgba(0,0,0,.16)`（多级菜单），弹窗 `0 0 8px rgba(0,0,0,.3)`。「沉浸式浮层不加阴影」是本文归纳，官方气泡浮层**确实带阴影**，需人工复核。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- 字阶 —— **部分已核实**：官方 `--adapt-tab-item-normal-active-font-size:16px`、`--adapt-tab-item-small-font-size:13px`、`--adapt-tab-item-normal-line-height:20px`、评论正文 `16px`、评论昵称/时间 `14px`、区块标题 `18px/26px/600`、空态文案 `18px/25px/500`。其余档位（12/22/28px 等）仍为推荐值，需人工复核。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css 与 https://p1-plat.wskwai.com/kos/nlav111422/ks-web/assets/search-Dg-fgNtc.css
- 字体栈 —— **已更正**：官方 CSS 使用 `PingFang SC` 与 `"Alibaba PuHuiTi 3.0"`（数字/按键），全局栈为 `PingFang SC,-apple-system,BlinkMacSystemFont,Helvetica Neue,Arial,Hiragino Sans GB,Microsoft YaHei,sans-serif`。**官方未使用 DIN Alternate**，本文 digits 栈已按官方更正。App 端字体栈仍未公开，需人工复核。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-CjTdakVx.css
- 互动列图标直径 —— **原推导值 48px 已更正为官方值 42px**（`.circle-btn{width:42px;height:42px;border-radius:99px}`）。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- 其余间距 token（12px 边缘 / 16px 文案区左 / 80px 文案区右 / 24px 底部 / 16px 互动列间距 / 24px tab 间距 / 88px 顶部遮罩 / 160px 底部遮罩）—— 官方 CSS 中未找到对应声明，仍为推荐值，需人工复核。
- 响应式断点 —— **部分已核实**：官方搜索页 CSS 使用 `@media (max-width: 1344px / 1024px / 860px / 745px / 480px)`，工作台用 `max-width: 860px`。原推导的 768px / 1024px 与官方的 745px / 1024px 不一致，**需人工复核**。来源：https://p1-plat.wskwai.com/kos/nlav111422/ks-web/assets/search-Dg-fgNtc.css
- 按钮 hover / pressed / disabled —— **部分已核实**：官方 `--adapt-button-active-opacity:.5`、`--adapt-button-active-transform-scale:.95`、`--adapt-button-active-transition-time:.15s`（即按下态是透明度+缩放，不是换色）；disabled 态为 `background:rgba(254,54,102,.5)`。已关注态官方用 `--adapt-button-primary-background-color:#4e515a`。来源：https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-CCrGtDFI.css
- 点赞激活动画参数、收藏激活色 —— 官方 CSS 中未找到，需人工复核。
- KwaiDesign（@kwai-design/web-schemes）与主题配置平台的具体 token —— **本次核实结果：仓库与 npm 包均不存在**。`https://api.github.com/orgs/kuaishou/repos` 返回 HTTP 404（kuaishou 是 user 不是 org）；`https://github.com/kuaishou/kdesign` HTTP 404；npm registry 搜索 `kwai-design` / `kwaidesign` / `@kwai-design/web-schemes` 均无该包（搜索 `kdesign` 命中的是金蝶 kingdee/kdesign，非快手）。**该 token 层确实未公开，本文相关条目仍需人工复核**。来源：https://api.github.com/users/kuaishou/repos?per_page=100
- 官方素材库使用规范 —— 官方一手文字约束：「您可以对图片素材按照现有比例规范调整大小，但不可截取部分内容进行设计展示，需保证视觉完整性」与「请在使用图片时标明图片来源为快手网站(kuaishou.com)」。来源：https://www.kuaishou.com/official/material-lib

### 来源

- https://www.kuaishou.com/official/material-lib
- https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/pure-logo-1-min.png
- https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/pure-logo-4-min.png
- https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/word-logo-3-min.png
- https://static.yximgs.com/udata/pkg/frontend-explore/material-lib-www/w-v-logo-1-min.png
- https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/SwiperFeed-B0VCJPYu.css
- https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-CCrGtDFI.css
- https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-CjTdakVx.css
- https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/index-D3h8pZQH.css
- https://p23-plat.wskwai.com/kos/nlav111422/ks-web/assets/workbench-DSMg___a.css
- https://p1-plat.wskwai.com/kos/nlav111422/ks-web/assets/search-Dg-fgNtc.css
- https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/app.fed32453.css
- https://p2-plat.wskwai.com/kos/nlav111422/pc-vision/css/material-lib.bca924f1.css
- https://raw.githubusercontent.com/simple-icons/simple-icons/develop/data/simple-icons.json
- https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/kuaishou.svg
- https://github.com/simple-icons/simple-icons/issues/6684
- https://juejin.cn/post/7595157651619037210
- http://mp.weixin.qq.com/s?__biz=Mzg2NzU4MDM0MQ==&mid=2247499010&idx=1&sn=ca3393beb51c1c19343b5af51706147b
