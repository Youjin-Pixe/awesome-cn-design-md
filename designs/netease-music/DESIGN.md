# 网易云音乐 DESIGN.md

> 黑胶红黑气质里，红色只留给播放键与关键强调

> 目录：`designs/netease-music/` · 分类：音乐与娱乐

## 1. Visual Theme & Atmosphere

网易云音乐的气质是「黑胶 + 红黑」。它的官方 core CSS 里同时存在两套色彩世界：一套是内容区的浅色世界——页面底 #F5F5F5、容器白 #FFFFFF、正文 #333、次要 #666、弱化 #AEAEAE、描边 #CDCDCD、分割线 #D9D9D9，全部是中性灰阶，没有任何彩色；另一套是播放器的深色世界——顶栏 #242424、播放条歌词 #E8E8E8、播放列表遮罩 #121212、选中行 rgba(0,0,0,0.3)、歌词当前句 #FFFFFF / 非当前句 #989898。红色 #C20C0C 是这两套世界唯一共享的强调色，它的出现位置极其克制：标题栏的 2px 底边线、Tab 选中态文字、导航小红点、未读消息角标、输入框错误态。

红色在网易云音乐里不是主题铺色，而是「当前正在播放 / 当前被选中 / 这里出错」的语义信号。官方 core CSS 中 #C20C0C 共出现 10 次，全部落在这三类语义上：.u-title 的 border-bottom、.u-title .tab a.z-sel 的 color、.m-nav .dot 的 6px 圆点、.m-topmsg 的未读角标、.u-txt-err 的错误文字。真正承担「主要操作」的是另一组更亮的渐变红——官网下载/打开客户端按钮统一用 linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%)，高度 30px、圆角 18px、字号 12px、字色 #FFFFFF；而歌单页的「添加」按钮则用描边红 #FF3A3A（1px 边框 + 36px 圆角胶囊）。三档红各司其职：#C20C0C 是语义强调，#FF5A4C→#FF1D12 是行动按钮，#FF3A3A 是次级描边。

形态语言偏「老派桌面 Web」：圆角极小——输入框 2px、表格与分页 2px、弹层 4px、Toast 6px，只有播放相关的按钮才放大到 18px / 24px / 36px 的胶囊与圆形（播放键 36×36px、进度条滑块 22×24px、头像 34×34px）。字号体系以 12px 为基准（body 默认 font-size:12px），向上是 14 / 15 / 16 / 18 / 20 / 24 / 30px 七级，标题用 f-fs3 18px 与 f-fs4 20px，区块大标题用 24px。信息密度高：歌曲列表用 1px #D9D9D9 表格边框 + 斑马纹（偶数行 #F7F7F7、奇数行 #ECECEC）+ 6px 10px 单元格内边距 + 18px 行高，一屏能放 15~20 行。

层级机制是「靠色差 + 1px 线 + 少量阴影」而不是靠大圆角卡片。官方 core CSS 的阴影全部是黑底投影：卡片 0 2px 20px 0 rgba(0,0,0,0.14)、弹层 0 5px 16px rgba(0,0,0,0.3)、浮层 0 3px 10px rgba(0,0,0,0.4)、下拉 0 4px 7px #555、Toast 内阴影 inset 0 0 6px rgba(0,0,0,0.4)。链接色是 #0C73C2（.s-fc7）而不是红色——这是网易云音乐一个容易被忽略的关键：可点击的歌名/歌手名用蓝色 #0C73C2，只有播放与选中用红色。播放器是全局固定在底部的一条 53px 高的黑条（.m-playbar height:53px），内含 36px 播放键、493px 进度条（9px 高）、78px 音量条、34px 封面。

**关键词：** 黑胶红黑 / 播放器优先 / 红色克制 / 小圆角 / 表格斑马纹 / 中性灰阶 / 蓝色链接 / 底部播放条

**情绪：** 克制 / 热烈 / 沉浸 / 怀旧 / 专注

**信息密度：** 高密度列表优先：歌曲表格一屏 15~20 行（单元格 6px 10px 内边距 + 18px 行高 + 38px 表头），评论区每条 15px 上下内边距 + 20px 行高；全局底部固定 53px 播放条，页面主体 .g-bd 宽 982px、底部预留 126px 给播放条。

**设计哲学：**

- 红色是语义不是主题：#C20C0C 只标记「正在播放 / 当前选中 / 出错」，不做背景铺色。
- 播放器优先：53px 黑色播放条常驻底部，页面主体必须预留 126px 底部空间。
- 两套色彩世界并存：内容区浅灰白，播放器深黑，靠红色作为唯一共享强调。
- 链接用蓝色 #0C73C2，播放与选中用红色 #C20C0C，两种语义严格分工。
- 圆角极小（2~4px）表达桌面 Web 的秩序感，只有播放控件才用胶囊与圆形。
- 层级靠 1px 线（#D9D9D9 / #CDCDCD）与黑底投影表达，不靠大圆角卡片。

**Key Characteristics:**

- 强调红 #C20C0C（官方 core CSS .s-fc6）：标题 2px 底边线、Tab 选中文字、导航 6px 小红点、未读角标、输入框错误文字。
- 行动按钮渐变 linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%)：高 30px、圆角 18px、字号 12px、字色 #FFFFFF。
- 次级描边红 #FF3A3A：1px 边框 + 36px 圆角胶囊，歌单添加按钮用。
- 页面底 #F5F5F5（pt_frame body）、容器白 #FFFFFF、正文 #333、次要 #666、弱化 #AEAEAE、描边 #CDCDCD、分割线 #D9D9D9。
- 链接蓝 #0C73C2（.s-fc7）：歌名、歌手名等可点击标题。
- 顶栏 #242424 高 70px + 子导航 #C20C0C 高 35px（底边 #A40011）；导航选中态黑底 #000 + 白字。
- 底部播放条 .m-playbar 高 53px：播放键 36×36px、进度条 493×9px、音量条 78px、封面 34×34px、歌词 #E8E8E8。
- 圆角梯度：输入框/表格/分页 2px、弹层 4px、Toast 6px、胶囊 18px / 24px / 36px、头像 50%。
- 字阶：body 12px → 14 / 15 / 16 / 18 / 20 / 24 / 30px（.f-fs0~.f-fs9、.f-fs15）。
- 阴影全为黑底投影：卡片 0 2px 20px 0 rgba(0,0,0,0.14)、弹层 0 5px 16px rgba(0,0,0,0.3)、浮层 0 3px 10px rgba(0,0,0,0.4)。
- 表格斑马纹：偶数行 #F7F7F7、奇数行 #ECECEC、表头 #F7F7F7 高 38px、外框 1px #D9D9D9。

## 2. Color Palette & Roles

全部色值取自 music.163.com 线上官方样式表，本次实际读取了两份已保存的原始文件：core_155302b52fd84a92cce304f514058e35.css（173KB，页面主体与组件）与 pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css（91KB，播放器框架与登录弹层）。提取方式为对 CSS 全文做选择器级正则扫描，逐条核对语义：#C20C0C 出现在 .s-fc6 / .u-title / .u-bread / .m-subnav / .m-nav .dot / .m-topmsg / .u-txt-err；#FF5A4C→#FF1D12 出现在 .button / .m-playlist-see-more .button / .btn-open-client；#0C73C2 出现在 .s-fc7 / .u-title .menu i；#F5F5F5 是 pt_frame 的 body 背景；#242424 是 .m-top；#E8E8E8 是 .m-playbar .words。**注意：官方未公开独立的设计系统文档，也未公开深色模式 token；本文档的深色值除播放条实测色（#242424 / #121212 / #2D2D2D / #202020 / #E8E8E8 / #989898 / #9B9B9B）外均为推导值。**

### 品牌与强调色（三档红 + 链接蓝）

网易云音乐的红色分三档且严格分工：#C20C0C 是语义强调（选中/播放/错误），#FF5A4C→#FF1D12 渐变是行动按钮，#FF3A3A 是描边次级。可点击的歌名/歌手名不用红色而用蓝色 #0C73C2。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| accent-red | `#C20C0C` | 语义强调红（.s-fc6）：标题 2px 底边线、Tab 选中文字、导航小红点、未读角标、输入框错误文字 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| btn-gradient-start | `#FF5A4C` | 行动按钮渐变起点（.button / .btn-open-client 统一用 linear-gradient 90deg） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| btn-gradient-end | `#FF1D12` | 行动按钮渐变终点 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| outline-red | `#FF3A3A` | 次级描边红：歌单「添加」按钮 1px 边框 + 36px 圆角胶囊、引导条 24px 圆角实底按钮 | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| deep-red | `#C10D0C` | 文章描述标题左侧 3px×14px 竖条装饰色 | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| subnav-border-red | `#A40011` | 红色子导航条 .m-subnav 的 1px 底边（比 #C20C0C 更暗一档） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| page-active-red | `#A2161B` | 分页选中页码的 1px 边框色（div.u-page a.js-selected border-color） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| link-blue | `#0C73C2` | 链接与可点击标题（.s-fc7）：歌名、歌手名、标题栏菜单项 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| link-blue-soft | `#507DAF` | 弱化链接蓝：折叠条文字、页脚链接 | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| link-blue-dark | `#3D74BF` | 下载弹层浅蓝按钮 #D7E4F9 上的文字色 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |

### 内容区中性色（浅色世界）

内容区是纯中性灰阶，没有任何彩色参与。body 默认 color:#333、font-size:12px，背景 #F5F5F5。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| bg-page | `#F5F5F5` | 页面灰底（pt_frame body background；core 中另有 #F7F7F7 作表格/弹层底） | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| bg-container | `#FFFFFF` | 容器白：弹层内容区、分页页码底、输入框底 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| text-primary | `#333333` | 正文主色（body 默认 color:#333、a 默认色、.s-fc1） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| text-secondary | `#666666` | 次要文字（.s-fc4、表格表头 color、弹层提示 .u-tip） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| text-tertiary | `#999999` | 三级文字（.s-fc3） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| text-quaternary | `#888888` | 四级文字（.s-fc15） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| text-disabled | `#AEAEAE` | 弱化文字（.s-fc8） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| text-disabled-alt | `#BEBEBE` | 禁用按钮文字（.u-btn2-dis、.u-btni-play-dis） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| text-muted | `#C2C2C2` | 更弱文字（.s-fc11） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| border-input | `#CDCDCD` | 输入框描边（.u-txt border 1px）与下拉描边 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| divider | `#D9D9D9` | 分割线与表格外框（.m-table border 1px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| border-strong | `#BEBEBE` | 浮层描边（.u-lstlay border 1px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |

### 播放器与深色世界（实测值）

这一组是网易云音乐「黑胶」气质的来源，全部为官方 CSS 实测值，可直接用于深色界面。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| topbar-bg | `#242424` | 顶部导航条背景（.m-top background，高 70px，底边 1px #000） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| topbar-text | `#CCCCCC` | 顶部导航默认文字（.m-nav a color:#ccc） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| topbar-text-muted | `#ADADAD` | 顶栏登录入口与用户名（.m-top-1 a.login / .m-tophead .name） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| topbar-active-bg | `#000000` | 导航选中态背景（.m-nav a.z-slt background:#000，文字 #fff） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| player-lyric | `#E8E8E8` | 播放条歌名文字（.m-playbar .words color:#e8e8e8，text-shadow:0 1px 0 #171717） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| player-lyric-muted | `#9B9B9B` | 播放条歌手名与列表项文字（.m-playbar .words .by / .col a） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| playlist-mask | `#121212` | 播放列表遮罩（.m-playbar .msk background:#121212 opacity .5） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| playlist-row-selected | `rgba(0,0,0,0.3)` | 播放列表选中行（.m-playbar .list li.z-sel） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| playlist-row-hover | `rgba(0,0,0,0.4)` | 播放列表悬停行（.m-playbar .list li:hover） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| lyric-inactive | `#989898` | 歌词非当前句（.m-playbar .listlyric p color:#989898） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| layer-titlebar | `#2D2D2D` | 弹层标题栏背景（.m-layer .zbar background:#2d2d2d，底边 1px #191919） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| dark-page | `#282828` | 深色页面底（.g-bd9 background-color:#282828） | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |

### 状态与辅助色

错误态有两套红：表单内联错误用 #E33232，输入框错误描边用 #F08B8B + 文字 #C20C0C。成功态官方 CSS 未出现绿色，标为需人工复核。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| error-inline | `#E33232` | 内联错误文字（.u-err、弹层 .retel span.err） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| error-border | `#F08B8B` | 输入框错误描边（.u-txt-err border-color） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| error-bg | `#FFEAEA` | 弹层内警示条背景（div.m-layer .alert background:#ffeaea，描边 1px #F7AFAF） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| warn-red | `#BB2128` | 警示红（.s-fc9） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| warn-red-2 | `#D33A31` | 警示红第二档（.s-fc10） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| hover-red-bg | `#FBEEEE` | 红色按钮 hover 背景（a.u-type-red:hover background:#fbeeee） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| orange-accent | `#FE672E` | 橙色强调（.s-fc13） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| info-blue-bg | `#D7E4F9` | 下载弹层浅蓝按钮背景（配文字 #3D74BF） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| toast-bg | `rgba(0,0,0,0.6)` | 顶部 Toast 背景（.m-weblogin-toast-top，圆角 15px、高 30px） | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| success-green | `需人工复核` | 成功/完成态绿色：官方两份 CSS 中未出现绿色状态色，需人工复核 | — |

### 表格与列表底色（斑马纹）

歌曲列表是网易云音乐最高频的界面，斑马纹是它的核心层级手段。

| 语义名 | 值 | 功能角色 | 来源 |
|---|---|---|---|
| table-header | `#F7F7F7` | 表头与偶数行底（.m-table th / .m-table .even td background-color:#f7f7f7） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| table-odd | `#ECECEC` | 奇数行底（.m-table .odd td background-color:#ececec） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| table-disabled-text | `#BBBBBB` | 禁用行文字（.m-table .js-dis * color:#bbb） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| hover-fill | `#EAEAEA` | 下拉项 hover 背景（.u-slt ul a:hover background:#eaeaea） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| subtle-surface | `#F8F8F8` | 次级容器底（.m-dynamic .dbox / .m-quk .iner background:#f8f8f8） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| surface-border-light | `#FCFCFC` | 次级容器内描边（box-shadow:inset 0 0 0 1px #fcfcfc） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |

### 深色模式（Dark Mode）

官方未公开独立深色模式 token 表。但播放条与顶栏的深色值是官方 CSS 实测值（#242424 / #2D2D2D / #121212 / #202020 / #282828 / #E8E8E8 / #989898 / #9B9B9B / #CCCCCC / #ADADAD），可直接作为深色界面的基础。下表前 6 行为实测值，后 6 行为按实测值推导的完整深色体系，非官方，需人工复核。

| 语义名 | 浅色 | 深色 | 来源 |
|---|---|---|---|
| 页面背景 | `#F5F5F5` | `#282828` | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| 导航栏背景 | `#FFFFFF` | `#242424` | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| 弹层标题栏 | `#F7F7F7` | `#2D2D2D` | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| 正文文字 | `#333333` | `#E8E8E8` | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| 次要文字 | `#666666` | `#9B9B9B` | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| 弱化文字 | `#AEAEAE` | `#989898` | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| 容器表面 | `#FFFFFF` | `#1F1F1F` | — |
| 分割线 | `#D9D9D9` | `#333333` | — |
| 输入框描边 | `#CDCDCD` | `#404040` | — |
| 强调红 | `#C20C0C` | `#E33232` | — |
| 链接蓝 | `#0C73C2` | `#5FA8DC` | — |
| 列表 hover | `#EAEAEA` | `rgba(0,0,0,0.4)` | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |

## 3. Typography Rules

### 字体族

```css
font-family: Arial, Helvetica, sans-serif;
```

官方 core CSS 的 body 声明为 font-family:Arial, Helvetica, sans-serif（同时 body font-size:12px、color:#333），这是一个「拉丁优先、中文回落系统默认」的栈——中文实际渲染为系统默认中文字体（Windows 上为微软雅黑/宋体，macOS 上为苹方）。官方另提供三个工具类：.f-ff1 为 simsun 宋体、.f-ff2 为 "Microsoft Yahei", Arial, Helvetica, sans-serif、.f-ff3 为 Georgia 衬线；pt_frame 中另有 NotoSansHans-Regular 用于协议确认弹层按钮。数字与时间（播放进度 .m-pbar .time、日期 .u-date .bd 94px 大字）沿用 Arial 栈，官方未设独立数字字体。

### 字阶表

| Token | 字号 | 字重 | 行高 | 使用场景 | 来源 |
|---|---|---|---|---|---|
| f-fs0 / body | 12px | 400 | 需人工复核 | 默认正文（body font-size:12px）：列表项、表格单元格、标签、按钮文字 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-fs1 | 14px | 400 | 需人工复核 | 常规正文与次级标题：.u-bread 面包屑、弹层标题 .zttl、歌词当前句、播放列表标题 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-fs15 | 15px | 400 | 需人工复核 | 提示文字与 Toast 文案（.m-weblogin-toast .text font-size:15px line-height:30px） | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| f-fs2 | 16px | 400 | 需人工复核 | 小标题：引导按钮 .m-srch .u-showoff、下载弹层按钮文字 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-fs3 | 18px | 400 | 需人工复核 | 区块标题（.u-title-3 系列） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-fs4 | 20px | 400 | 28px | 大标题（.u-title-1 h3 font-size:20px line-height:28px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| u-title h3 | 24px | 400 | 需人工复核 | 区块主标题（.u-title h3 font-size:24px font-weight:normal） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-fs9 | 30px | 400 | 需人工复核 | 展示标题（.f-fs9 font-size:30px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| u-title-3 h3 | 14px | 400 | 34px | 紧凑区块标题（.u-title-3 h3 font-size:14px line-height:34px，容器高 34px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| u-title h3 / bold | 14px | 700 | 需人工复核 | 面包屑标题（.u-bread font-size:14px font-weight:bold） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| u-date .bd | 94px | 700 | 102px | 日期页大数字（.u-date .bd font-size:94px line-height:102px color:#202020） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |

### 排版原则

- 基准字号 12px：body 默认 font-size:12px，列表、表格、标签、按钮全部落在 12px，不要把正文抬到 14px。
- 字重只有 normal 与 bold 两档（.f-fw0 / .f-fw1），官方 CSS 中未出现 500/600。
- 区块标题用 24px（.u-title h3，font-weight:normal），配 2px #C20C0C 底边线，而不是靠加粗。
- 播放条文字用 28px 行高容器（.m-playbar .words height:28px line-height:28px），歌名 #E8E8E8、歌手 #9B9B9B。
- 歌词行高 32px（.m-playbar .listlyric p height:32px），当前句 #FFFFFF + 14px，非当前句 #989898。
- 数字（进度时间、播放次数、日期）沿用 Arial 栈，官方未设独立数字字体。

## 4. Component Stylings

### 行动按钮 Primary Button（渐变红）

网易云音乐的主要操作按钮不是纯色红而是渐变红，官方 CSS 中所有「打开客户端 / 下载 / 查看更多」按钮共用同一套参数。

| 状态 | 表现 |
|---|---|
| default | background-image:linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%)；高 30px、圆角 18px、字号 12px、字色 #FFFFFF、居中；宽 120px（查看更多）或 283px（打开客户端） |
| hover | 官方 CSS 未为渐变按钮声明 hover 变色，背景保持渐变，需人工复核 |
| active | 官方 CSS 未声明 active 态，需人工复核 |
| disabled | 官方渐变按钮未声明 disabled 态；同类描边按钮禁用态文字为 #BEBEBE（.u-btn2-dis），需人工复核 |
| 次级描边变体 | 歌单「添加」按钮：1px solid #FF3A3A + 文字 #FF3A3A + 高 36px + 圆角 36px + 字号 15px（.n-nmusic .addbtn） |

```css
.btn-primary{
  width:120px;height:30px;line-height:30px;
  border:0;border-radius:18px;
  background-image:linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%);
  color:#FFFFFF;font-size:12px;text-align:center;cursor:pointer;
}
.btn-primary.is-wide{width:283px}
.btn-outline-red{
  width:122px;height:36px;line-height:36px;
  border:1px solid #FF3A3A;border-radius:36px;
  background:transparent;color:#FF3A3A;font-size:15px;text-align:center;
}
```

**HTML 结构：**

```html
<div class="m-btns" role="group" aria-label="歌单操作">
  <button type="button" class="u-btn u-btn_primary" aria-label="播放全部歌曲">
    播放全部
  </button>
  <a href="/download" class="u-btn u-btn_primary u-btn_wide" role="button">
    打开客户端
  </a>
  <button type="button" class="u-btn u-btn_outline" aria-label="添加到我的歌单">
    添加
  </button>
  <button type="button" class="u-btn u-btn_primary u-btn_disabled"
          disabled aria-disabled="true">
    歌曲已下架
  </button>
  <button type="button" class="u-btn u-btn_primary u-btn_loading"
          aria-busy="true" aria-live="polite">
    <span class="u-btn__spinner" aria-hidden="true"></span>
    <span class="u-btn__label">正在加入歌单</span>
  </button>
</div>
```

**React：**

```jsx
const css = `
.u-btn{
  height:30px; line-height:30px; padding:0 12px; border:0;
  border-radius:18px; font-size:12px; text-align:center; cursor:pointer;
  color:var(--nm-on-primary);
  background-image:linear-gradient(90deg,var(--nm-grad-start) 0%,var(--nm-grad-end) 100%);
}
.u-btn_wide{ width:283px; }
.u-btn_outline{
  height:36px; line-height:36px; border-radius:36px; font-size:15px;
  background-image:none; background:transparent;
  border:1px solid var(--nm-outline-red); color:var(--nm-outline-red);
}
.u-btn_disabled{ color:var(--nm-text-disabled); pointer-events:none; }
.u-btn_loading{ pointer-events:none; }
`;

export function NmButton({
  variant = 'primary', wide = false, loading = false, disabled = false,
  children = '播放全部', onClick, ...rest
}) {
  const cls = ['u-btn', `u-btn_${variant}`, wide && 'u-btn_wide',
    loading && 'u-btn_loading', disabled && 'u-btn_disabled'].filter(Boolean).join(' ');
  return (
    <>
      <style>{css}</style>
      <button type="button" className={cls} disabled={disabled || loading}
              aria-busy={loading || undefined} aria-disabled={disabled || undefined}
              onClick={disabled || loading ? undefined : onClick} {...rest}>
        {loading && <span className="u-btn__spinner" aria-hidden="true" />}
        <span className="u-btn__label">{children}</span>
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
  wide: { type: Boolean, default: false },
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
  <button type="button" class="u-btn"
          :class="[`u-btn_${variant}`, wide && 'u-btn_wide', loading && 'u-btn_loading', disabled && 'u-btn_disabled']"
          :disabled="disabled || loading"
          :aria-busy="loading || undefined"
          :aria-disabled="disabled || undefined"
          @click="onClick">
    <span v-if="loading" class="u-btn__spinner" aria-hidden="true"></span>
    <span class="u-btn__label"><slot>播放全部</slot></span>
  </button>
</template>

<style scoped>
.u-btn{
  height:30px; line-height:30px; padding:0 12px; border:0;
  border-radius:18px; font-size:12px; text-align:center; cursor:pointer;
  color:var(--nm-on-primary);
  background-image:linear-gradient(90deg,var(--nm-grad-start) 0%,var(--nm-grad-end) 100%);
}
.u-btn_wide{ width:283px; }
.u-btn_outline{
  height:36px; line-height:36px; border-radius:36px; font-size:15px;
  background-image:none; background:transparent;
  border:1px solid var(--nm-outline-red); color:var(--nm-outline-red);
}
.u-btn_disabled{ color:var(--nm-text-disabled); pointer-events:none; }
</style>
```

- 渐变方向固定 90deg（从左到右），起点 #FF5A4C、终点 #FF1D12，不要改成垂直渐变。
- 圆角 18px 恰好等于高度 30px 的一半以上，视觉上是胶囊；次级描边版圆角 36px 等于高度，是完美胶囊。
- 按钮字号 12px 与 body 一致，不要抬到 14px——这是网易云音乐与多数现代设计系统的关键差异。
- 官方未声明 hover / active / disabled，需人工复核。

### 区块标题 Section Title（红色 2px 底边线）

这是网易云音乐最标志性的组件：标题本身是中性色，红色只出现在标题下方的 2px 线上。

| 状态 | 表现 |
|---|---|
| 默认（大标题） | 容器 .u-title 高 40px + border-bottom:2px solid #C20C0C；h3 字号 24px、font-weight:normal、float:left |
| 紧凑标题 | .u-title-3 容器高 34px，h3 字号 14px、line-height:34px |
| 中标题 | .u-title-1 容器高 33px，h3 字号 20px、line-height:28px |
| Tab 选中 | .u-title .tab a.z-sel color:#C20C0C（选中项文字变红，未选中为 #666） |
| 无底线变体 | .u-title-2 border-bottom:none（用于不需要红线的区块） |

```css
.u-title{height:40px;border-bottom:2px solid #C20C0C}
.u-title h3{float:left;font-size:24px;font-weight:normal;color:#333333}
.u-title .tab{margin:2px 0 0 12px;font-size:12px;font-weight:normal}
.u-title .tab a{color:#666666}
.u-title .tab a.z-sel{color:#C20C0C}
.u-title .tab .line{margin:0 10px;color:#C7C7C7}
```

**HTML 结构：**

```html
<div class="u-title">
  <h3>推荐歌单</h3>
  <div class="tab" role="tablist" aria-label="推荐歌单分类">
    <a href="/discover/playlist" role="tab" aria-selected="true"
       class="z-sel">全部</a>
    <span class="line" aria-hidden="true">|</span>
    <a href="/discover/playlist/huayu" role="tab" aria-selected="false">华语</a>
    <span class="line" aria-hidden="true">|</span>
    <a href="/discover/playlist/rock" role="tab" aria-selected="false">摇滚</a>
  </div>
  <a href="/discover/playlist" class="more" aria-label="查看全部推荐歌单">查看全部</a>
</div>
<div class="u-title-1">
  <h3>最新音乐</h3>
</div>
<div class="u-title-3">
  <h3>热门评论</h3>
</div>
<div class="u-title u-title-2">
  <h3>不加红线的区块标题</h3>
</div>
```

- 红线固定 2px（不是 1px），颜色 #C20C0C，宽度随容器。
- 标题文字是 #333 不加粗——官方明确 font-weight:normal，靠字号 24px 与红线建立层级。
- Tab 分隔符用 #C7C7C7 竖线（.u-title .tab .line），不要用红色。
- 面包屑 .u-bread 是同一家族：高 27px + 2px #C20C0C 底边 + 14px bold。

### 歌曲列表 Song Table（斑马纹）

网易云音乐最高频的界面，官方 .m-table 的完整参数可直接复用。

| 状态 | 表现 |
|---|---|
| 表头 | .m-table th 高 38px、background-color:#F7F7F7、color:#666、font-weight:normal、text-align:left；.wp 内层高 18px line-height:18px padding:8px 10px |
| 偶数行 | .m-table .even td background-color:#F7F7F7 |
| 奇数行 | .m-table .odd td background-color:#ECECEC |
| 普通单元格 | td padding:6px 10px、line-height:18px、text-align:left、font-size:12px、color:#333 |
| hover | 官方未为表格行声明 hover 背景，需人工复核 |
| 禁用行 | .m-table .js-dis * color:#BBBBBB；播放图标 opacity:0.5 |
| 播放图标 | .m-table .ply 17×17px；hover 切换 sprite 位置；选中态 .ply-z-slt 切换另一 sprite 位置 |

```css
.m-table{width:100%;border:1px solid #D9D9D9;border-collapse:collapse;table-layout:fixed}
.m-table th{height:38px;background-color:#F7F7F7;color:#666666;font-weight:normal;text-align:left;vertical-align:top}
.m-table th .wp{height:18px;line-height:18px;padding:8px 10px}
.m-table td{padding:6px 10px;line-height:18px;text-align:left;font-size:12px;color:#333333}
.m-table .even td{background-color:#F7F7F7}
.m-table .odd td{background-color:#ECECEC}
.m-table .js-dis *{color:#BBBBBB}
.m-table .ply{width:17px;height:17px;margin-right:8px;cursor:pointer}
```

**HTML 结构：**

```html
<table class="m-table" role="table" aria-label="歌曲列表">
  <caption class="u-visually-hidden">我喜欢的音乐，共 128 首</caption>
  <thead>
    <tr>
      <th scope="col"><div class="wp">歌曲标题</div></th>
      <th scope="col"><div class="wp">时长</div></th>
      <th scope="col"><div class="wp">歌手</div></th>
      <th scope="col"><div class="wp">专辑</div></th>
    </tr>
  </thead>
  <tbody>
    <tr class="even">
      <td><span class="ply" role="button" aria-label="播放 起风了"></span>起风了</td>
      <td>04:28</td>
      <td><a href="/artist/1" class="s-fc7">买辣椒也用券</a></td>
      <td><a href="/album/1" class="s-fc7">起风了</a></td>
    </tr>
    <tr class="odd">
      <td><span class="ply" role="button" aria-label="播放 平凡之路"></span>平凡之路</td>
      <td>05:01</td>
      <td><a href="/artist/2" class="s-fc7">朴树</a></td>
      <td><a href="/album/2" class="s-fc7">猎户星座</a></td>
    </tr>
    <tr class="even js-dis" aria-disabled="true">
      <td><span class="ply" aria-hidden="true"></span>已下架的歌曲</td>
      <td>—</td>
      <td>未知歌手</td>
      <td>—</td>
    </tr>
  </tbody>
</table>
```

**React：**

```jsx
const css = `
.m-table{ width:100%; border:1px solid var(--nm-divider); border-collapse:collapse; table-layout:fixed; }
.m-table th{ height:38px; background:var(--nm-table-even); color:var(--nm-text-2);
  font-weight:normal; text-align:left; vertical-align:top; }
.m-table td{ padding:6px 10px; line-height:18px; font-size:12px; color:var(--nm-text-1); }
.m-table .even td{ background:var(--nm-table-even); }
.m-table .odd td{ background:var(--nm-table-odd); }
.m-table .js-dis *{ color:var(--nm-text-disabled); }
`;

export function NmSongTable({
  songs = [{ title: '起风了', duration: '04:28', artist: '买辣椒也用券', album: '起风了' }],
  loading = false, disabled = false, onPlay
}) {
  const rows = loading ? [] : songs;
  return (
    <>
      <style>{css}</style>
      <table className="m-table" aria-label="歌曲列表" aria-busy={loading || undefined}>
        <thead>
          <tr><th scope="col">歌曲标题</th><th scope="col">时长</th><th scope="col">歌手</th></tr>
        </thead>
        <tbody>
          {rows.map((s, i) => (
            <tr key={s.title} className={[i % 2 ? 'odd' : 'even', disabled && 'js-dis'].join(' ')}
                aria-disabled={disabled || undefined}>
              <td>
                <button type="button" className="ply" disabled={disabled || loading}
                        aria-label={`播放 ${s.title}`} onClick={() => onPlay?.(s)}>{s.title}</button>
              </td>
              <td>{s.duration}</td>
              <td>{s.artist}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  songs: { type: Array, default: () => [{ title: '起风了', duration: '04:28', artist: '买辣椒也用券' }] },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['play'])
function onPlay (song) {
  if (props.disabled || props.loading) return
  emit('play', song)
}
</script>

<template>
  <table class="m-table" aria-label="歌曲列表" :aria-busy="loading || undefined">
    <thead>
      <tr><th scope="col">歌曲标题</th><th scope="col">时长</th><th scope="col">歌手</th></tr>
    </thead>
    <tbody>
      <tr v-for="(s, i) in loading ? [] : songs" :key="s.title"
          :class="[i % 2 ? 'odd' : 'even', disabled && 'js-dis']"
          :aria-disabled="disabled || undefined">
        <td>
          <button type="button" class="ply" :disabled="disabled || loading"
                  :aria-label="`播放 ${s.title}`" @click="onPlay(s)">{{ s.title }}</button>
        </td>
        <td>{{ s.duration }}</td>
        <td>{{ s.artist }}</td>
      </tr>
    </tbody>
  </table>
</template>

<style scoped>
.m-table{ width:100%; border:1px solid var(--nm-divider); border-collapse:collapse; table-layout:fixed; }
.m-table th{ height:38px; background:var(--nm-table-even); color:var(--nm-text-2);
  font-weight:normal; text-align:left; vertical-align:top; }
.m-table td{ padding:6px 10px; line-height:18px; font-size:12px; color:var(--nm-text-1); }
.m-table .even td{ background:var(--nm-table-even); }
.m-table .odd td{ background:var(--nm-table-odd); }
.m-table .js-dis *{ color:var(--nm-text-disabled); }
</style>
```

- 外框 1px #D9D9D9，单元格之间不画竖线——官方表格只有外框与斑马纹。
- 斑马纹是偶数 #F7F7F7 / 奇数 #ECECEC，注意奇数行比偶数行更深，不要写成反过来。
- 表头文字 #666 且不加粗（font-weight:normal），与正文 #333 形成层级。
- 单元格内边距 6px 10px + 行高 18px，单行总高约 30px，一屏可容纳 15~20 行。

### 底部播放条 Playbar（黑胶核心）

常驻页面底部的 53px 黑条，是网易云音乐「播放器优先」气质的最直接体现。全部尺寸为官方 CSS 实测值。

| 状态 | 表现 |
|---|---|
| 容器 | .m-playbar position:absolute、top:-53px、width:100%、height:53px；.bg 高 53px 横向平铺背景图 |
| 播放键 | .m-playbar .btns .ply 36×36px（其余控制键 28×28px，margin-right:8px，margin-top:5px） |
| 封面 | .m-playbar .head 与 img 均 34×34px；.mask 遮罩 34×35px |
| 歌名 | .m-playbar .words 高 28px、line-height:28px、color:#E8E8E8、text-shadow:0 1px 0 #171717 |
| 歌手名 | .m-playbar .words .by max-width:220px、margin-left:15px、color:#9B9B9B |
| 进度条 | .m-pbar 宽 493px；.barbg / .cur / .rdy 高 9px；滑块 .btn 22×24px、top:-7px、right:-13px |
| 音量条 | .m-pbar-vol 宽 78px（同 .barbg 高 9px） |
| 时间文字 | .m-pbar .time color:#797979、text-shadow:0 1px 0 #121212；em 内部 #A1A1A1 |
| 播放列表展开 | .m-playbar .list 宽 986px、高 301px；.listhd 高 41px、.listbd 高 260px；遮罩 #121212 opacity .5；选中行 rgba(0,0,0,0.3)、hover 行 rgba(0,0,0,0.4) |
| 歌词 | .listlyric p color:#989898、line-height:32px、height:32px；当前句 .z-sel color:#FFFFFF font-size:14px |

```css
.m-playbar{position:fixed;left:0;bottom:0;width:100%;height:53px;background:#242424}
.m-playbar .btns a{display:block;float:left;width:28px;height:28px;margin-right:8px;margin-top:5px}
.m-playbar .btns .ply{width:36px;height:36px;margin-top:0}
.m-playbar .head,.m-playbar .head img{width:34px;height:34px}
.m-playbar .words{height:28px;line-height:28px;color:#E8E8E8;text-shadow:0 1px 0 #171717}
.m-playbar .words .by{max-width:220px;margin-left:15px;color:#9B9B9B}
.m-pbar,.m-pbar .barbg{width:493px}
.m-pbar .barbg,.m-pbar .cur,.m-pbar .rdy{height:9px}
.m-pbar .btn{position:absolute;top:-7px;right:-13px;width:22px;height:24px}
.m-pbar .time{color:#797979;text-shadow:0 1px 0 #121212}
```

**HTML 结构：**

```html
<div class="m-playbar" role="region" aria-label="播放器">
  <div class="btns" role="group" aria-label="播放控制">
    <button type="button" class="prev" aria-label="上一首">上一首</button>
    <button type="button" class="ply" aria-label="播放" aria-pressed="false">播放</button>
    <button type="button" class="next" aria-label="下一首">下一首</button>
  </div>
  <div class="head">
    <img src="/cover.jpg" alt="当前播放歌曲封面" width="34" height="34">
  </div>
  <div class="words">
    <a href="/song/1" class="s-fc">起风了</a>
    <span class="by"><a href="/artist/1">买辣椒也用券</a></span>
  </div>
  <div class="m-pbar" role="group" aria-label="播放进度">
    <span class="time"><em>01:12</em> / 04:28</span>
    <div class="barbg" role="slider" tabindex="0"
         aria-label="播放进度" aria-valuemin="0" aria-valuemax="268" aria-valuenow="72">
      <div class="rdy"></div>
      <div class="cur"><span class="btn"></span></div>
    </div>
  </div>
  <div class="m-pbar-vol" role="slider" tabindex="0"
       aria-label="音量" aria-valuemin="0" aria-valuemax="100" aria-valuenow="60"></div>
  <button type="button" class="list-btn" aria-label="打开播放列表"
          aria-expanded="false" aria-controls="m-playlist">播放列表</button>
  <ul id="m-playlist" class="list" aria-label="播放列表">
    <li class="z-sel"><span class="col">起风了</span><span class="col">买辣椒也用券</span></li>
    <li><span class="col">平凡之路</span><span class="col">朴树</span></li>
  </ul>
</div>
```

- 页面主体必须为播放条预留空间：官方 .g-bd 的 padding-bottom 为 126px（播放条 53px + 展开列表余量）。
- 进度条宽度 493px 是官方固定值，与 78px 音量条并列。
- 歌名文字带 text-shadow:0 1px 0 #171717，这是深色底上提升可读性的官方手法。
- 播放列表的选中/hover 用 rgba(0,0,0,0.3) / rgba(0,0,0,0.4) 叠加，而不是换实色。

### 输入框 Input

官方 .u-txt 的完整参数：2px 圆角、#CDCDCD 描边、content-box 盒模型。

| 状态 | 表现 |
|---|---|
| default | height:19px + padding:5px 6px 6px（content-box，实际占位约 32px）；border:1px solid #CDCDCD；border-radius:2px；line-height:19px；font-size:12px；color:#333 |
| focus | 官方全局声明 input:focus{outline:none}，未给 focus 描边变色，需人工复核 |
| error | .u-txt-err border-color:#F08B8B、color:#C20C0C（背景为 sprite 图） |
| disabled | 官方未声明 disabled 态，需人工复核 |
| 搜索框变体 | .m-srch .srchbg 宽 158px、高 32px、background-color:#fff、border-radius:32px；输入文字 #333 line-height:16px；占位 label #9B9B9B |

```css
.u-txt{
  height:19px;padding:5px 6px 6px;
  border:1px solid #CDCDCD;border-radius:2px;
  line-height:19px;font-size:12px;color:#333333;
  box-sizing:content-box;background:#FFFFFF;
}
.u-txt-err{border-color:#F08B8B;color:#C20C0C}
.u-txt::placeholder{color:#9B9B9B}
.m-srch{width:158px;height:32px}
.m-srch .srchbg{margin-top:19px;background-color:#FFFFFF;border-radius:32px}
.m-srch .parent input{width:95%;background:transparent;color:#333333;line-height:16px}
```

**HTML 结构：**

```html
<form class="m-srch" role="search" aria-label="站内搜索">
  <label class="u-visually-hidden" for="nm-kw">搜索歌曲、歌手、专辑</label>
  <div class="srchbg">
    <span class="parent">
      <input id="nm-kw" class="u-txt" type="search" placeholder="搜索歌曲、歌手、专辑"
             autocomplete="off" aria-describedby="nm-kw-tip">
    </span>
  </div>
  <p id="nm-kw-tip" class="u-tip" role="status" aria-live="polite">
    输入歌名或歌手名开始搜索
  </p>
</form>
<label class="u-visually-hidden" for="nm-nick">昵称</label>
<input id="nm-nick" class="u-txt u-txt-err" type="text" value="我的名字超长了"
       aria-invalid="true" aria-describedby="nm-nick-err">
<p id="nm-nick-err" class="u-txt-err" role="alert">昵称不能超过 30 个字符</p>
<input class="u-txt" type="text" value="不可编辑" disabled aria-disabled="true">
```

**React：**

```jsx
const css = `
.u-txt{
  height:19px; padding:5px 6px 6px; box-sizing:content-box;
  border:1px solid var(--nm-border-input); border-radius:2px;
  line-height:19px; font-size:12px; color:var(--nm-text-1);
  background:var(--nm-bg-container);
}
.u-txt::placeholder{ color:var(--nm-text-2); }
.u-txt-err{ border-color:var(--nm-error-border); color:var(--nm-accent-red); }
.u-txt:disabled{ color:var(--nm-text-disabled); }
`;

export function NmInput({
  value = '', placeholder = '搜索歌曲、歌手、专辑',
  error = '', loading = false, disabled = false, onChange, ...rest
}) {
  const id = 'nm-' + placeholder.length;
  return (
    <>
      <style>{css}</style>
      <label className="u-visually-hidden" htmlFor={id}>{placeholder}</label>
      <input id={id} className={error ? 'u-txt u-txt-err' : 'u-txt'} type="search"
             value={value} placeholder={placeholder}
             disabled={disabled || loading}
             aria-invalid={error ? 'true' : undefined}
             aria-busy={loading || undefined}
             aria-disabled={disabled || undefined}
             aria-describedby={error ? id + '-err' : undefined}
             onChange={(e) => onChange?.(e.target.value)} {...rest} />
      {error && <p id={id + '-err'} className="u-txt-err" role="alert">{error}</p>}
    </>
  );
}
```

**Vue 3：**

```vue
<script setup>
const props = withDefaults(defineProps({
  modelValue: { type: String, default: '' },
  placeholder: { type: String, default: '搜索歌曲、歌手、专辑' },
  error: { type: String, default: '' },
  loading: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false }
}), {})
const emit = defineEmits(['update:modelValue'])
const inputId = 'nm-input'
function onInput (e) { emit('update:modelValue', e.target.value) }
</script>

<template>
  <label class="u-visually-hidden" :for="inputId">{{ placeholder }}</label>
  <input :id="inputId" :class="error ? 'u-txt u-txt-err' : 'u-txt'" type="search"
         :value="modelValue" :placeholder="placeholder"
         :disabled="disabled || loading"
         :aria-invalid="error ? 'true' : undefined"
         :aria-busy="loading || undefined"
         :aria-disabled="disabled || undefined"
         :aria-describedby="error ? inputId + '-err' : undefined"
         @input="onInput">
  <p v-if="error" :id="inputId + '-err'" class="u-txt-err" role="alert">{{ error }}</p>
</template>

<style scoped>
.u-txt{
  height:19px; padding:5px 6px 6px; box-sizing:content-box;
  border:1px solid var(--nm-border-input); border-radius:2px;
  line-height:19px; font-size:12px; color:var(--nm-text-1);
  background:var(--nm-bg-container);
}
.u-txt::placeholder{ color:var(--nm-text-2); }
.u-txt-err{ border-color:var(--nm-error-border); color:var(--nm-accent-red); }
.u-txt:disabled{ color:var(--nm-text-disabled); }
</style>
```

- 圆角只有 2px——这是网易云音乐与圆润风格产品的最大形态差异，不要抬到 6px / 8px。
- 描边固定 #CDCDCD，错误态换成 #F08B8B（浅红）而不是直接换成品牌红。
- 顶栏搜索框是例外：圆角 32px 的胶囊、白底、158×32px，挂在 70px 高的黑顶栏上。
- 官方使用 box-sizing:content-box，输入框实际渲染高度约 32px（19+5+6+2），迁移到 border-box 时需注意。

### 弹层 Layer / Toast

弹层是深色标题栏 + 白色内容区 + 浅灰按钮区的三段结构，与播放器的深色世界呼应。

| 状态 | 表现 |
|---|---|
| 容器 | div.m-layer width:530px（另有 -w1 285px / -w2 480px / -w3 620px / -w4 750px / -w5 442px / -w6 570px 档）、border-radius:4px、box-shadow:0 5px 16px rgba(0,0,0,0.3)、border:none |
| 标题栏 | .zbar background:#2D2D2D、border-bottom:1px solid #191919、border-radius:4px 4px 0 0；.zttl 高 38px、line-height:38px、padding-left:18px、font-size:14px、font-weight:bold、color:#FFFFFF |
| 内容区 | div.zcnt background:#fff、border:1px solid rgba(135,135,135,0.6)（左右下三边）、border-radius:0 0 4px 4px |
| 按钮区 | .lybtc 高 32px、line-height:32px、padding:8px 20px、background:#F7F7F7、border-top:1px solid #C6C6C6、border-radius:0 0 4px 4px、text-align:center |
| 警示条 | .alert 270×30px、background:#FFEAEA、border:1px solid #F7AFAF、color:#666、line-height:30px、text-align:center |
| 顶部 Toast | .m-weblogin-toast-top 高 30px、min-width:70px、padding:0 15px、line-height:30px、border-radius:15px、background:rgba(0,0,0,0.6)、color:#FFFFFF |
| 居中 Toast | .m-weblogin-toast-center 宽 180px、min-height:116px、border-radius:6px；.text padding:10px 15px、line-height:30px、font-size:15px、color:#FFFFFF |

```css
.m-layer{width:530px;border-radius:4px;border:none;box-shadow:0 5px 16px rgba(0,0,0,0.3);background:#FFFFFF}
.m-layer .zbar{border-bottom:1px solid #191919;border-radius:4px 4px 0 0;background:#2D2D2D}
.m-layer .zttl{height:38px;line-height:38px;padding:0 45px 0 18px;font-weight:bold;font-size:14px;color:#FFFFFF}
.m-layer .zcnt{border:1px solid rgba(135,135,135,0.6);border-width:0 1px 1px;border-radius:0 0 4px 4px;background:#FFFFFF}
.m-layer .lybtc{height:32px;line-height:32px;padding:8px 20px;border-top:1px solid #C6C6C6;background:#F7F7F7;text-align:center}
.m-layer .alert{width:270px;height:30px;background:#FFEAEA;border:1px solid #F7AFAF;color:#666666;line-height:30px;text-align:center}
```

**HTML 结构：**

```html
<div class="m-layer" role="dialog" aria-modal="true" aria-labelledby="nm-layer-ttl">
  <div class="zbar">
    <h3 id="nm-layer-ttl" class="zttl">登录网易云音乐</h3>
    <button type="button" class="zcls" aria-label="关闭弹层">关闭</button>
  </div>
  <div class="zcnt">
    <div class="alert" role="alert">登录后可以同步歌单与播放记录</div>
    <label class="u-visually-hidden" for="nm-phone">手机号</label>
    <input id="nm-phone" class="u-txt" type="tel" placeholder="请输入手机号">
    <label class="u-visually-hidden" for="nm-pwd">密码</label>
    <input id="nm-pwd" class="u-txt" type="password" placeholder="请输入密码">
  </div>
  <div class="lybtc" role="group" aria-label="弹层操作">
    <button type="button" class="u-btn u-btn_primary">登录</button>
    <button type="button" class="u-btn u-btn_default">取消</button>
  </div>
</div>
<div class="m-weblogin-toast-top" role="status" aria-live="polite">
  <span class="text">登录成功</span>
</div>
<div class="m-weblogin-toast-center" role="status" aria-live="polite">
  <span class="text">已添加到「我喜欢的音乐」</span>
</div>
```

- 弹层标题栏是深色 #2D2D2D + 白字，与播放条/顶栏的深色世界统一——这是「红黑」气质的延伸。
- 按钮区固定 #F7F7F7 + 上边框 1px #C6C6C6，与内容区白底形成层级。
- Toast 有两种形态：顶部胶囊（rgba(0,0,0,0.6) + 15px 圆角）与居中卡片（6px 圆角 + 15px 文字）。
- 弹层宽度有 7 个官方档位（285 / 442 / 480 / 530 / 570 / 620 / 750px），不要自造宽度。

### 宿主环境规范

网易云音乐 Web 端是**官方定宽布局**：`body min-width:982px`、`.g-bd` 宽 982px、官方两份 CSS 中**没有任何 `@media` 媒体查询**——窄屏是横向滚动而不是自适应。播放器 `.m-playbar` 与弹层的全部尺寸都是官方 CSS 实测值。

#### 网易云 Web 定宽布局（官方可核实）

以下数值全部来自官方 core CSS 与 pt_frame CSS 实测，可直接引用。

| 项 | 值 | 说明 |
|---|---|---|
| body min-width | `982px` | 官方 pt_frame CSS：body min-width:982px，窄屏横向滚动，不做响应式 |
| .g-bd 宽度 | `982px` | 页面主体固定宽 982px 居中 |
| .g-bd padding-top | `75px` | 官方实测值：抵消 fixed 顶栏（顶栏 70px + 子导航 35px 的负 margin） |
| .g-bd padding-bottom | `126px` | 官方实测值：给 53px 播放条与展开列表留空间 |
| 顶栏 .m-top | `高 70px / .wrap 宽 1100px` | 官方实测值，背景 #242424，底边 1px #000000 |
| 子导航 .m-subnav | `高 35px` | 官方实测值，背景 #C20C0C，底边 1px #A40011 |
| 媒体查询 | `无（官方未声明任何 @media）` | 官方两份 CSS 均无媒体查询；App 端为独立设计体系，需人工复核 |
| 页脚 .g-ft | `高 325px` | 官方实测值，背景 #F2F2F2，上边框 1px #D3D3D3 |

```css
/* 官方定宽：body min-width:982px，无任何 @media */
body{ min-width:982px; background:var(--nm-bg-page); color:var(--nm-text-1); font-size:12px; }
.m-top{ height:70px; background:var(--nm-topbar-bg); border-bottom:1px solid var(--nm-topbar-active-bg); }
.m-top .wrap{ width:1100px; margin:0 auto; }
.m-subnav{ height:35px; background:var(--nm-accent-red); border-bottom:1px solid var(--nm-subnav-red); }
.g-bd{ width:982px; margin:0 auto; padding-top:75px; padding-bottom:126px; }
.g-ft{ height:325px; background:var(--nm-footer-bg); border-top:1px solid var(--nm-footer-border); }
```

- 不要给网易云 Web 端加 `@media` 断点——官方 CSS 里一个都没有，窄屏就是横向滚动。
- 页面主体必须留 `padding-bottom:126px`，否则内容会被 53px 播放条遮住。
- `padding-top:75px` 是官方实测值，不要改成顶栏高度的简单相加。

#### 播放器 .m-playbar 全部尺寸（官方实测）

以下尺寸全部来自官方 core CSS 的 `.m-playbar` 系列，可直接复用。

| 项 | 值 | 说明 |
|---|---|---|
| 播放条高度 | `53px` | 官方 .m-playbar height:53px，position:absolute / top:-53px |
| 播放键 | `36×36px` | 官方 .m-playbar .btns .ply |
| 其余控制键 | `28×28px` | 官方 .m-playbar .btns a，margin-right:8px、margin-top:5px |
| 封面 | `34×34px` | 官方 .m-playbar .head 与 img 均 34×34px；遮罩 .mask 34×35px |
| 进度条 | `493×9px` | 官方 .m-pbar 宽 493px；.barbg / .cur / .rdy 高 9px |
| 进度滑块 | `22×24px` | 官方 .m-pbar .btn，top:-7px、right:-13px |
| 音量条 | `78px 宽` | 官方 .m-pbar-vol 宽 78px，.barbg 高 9px |
| 歌名区高度 | `28px` | 官方 .m-playbar .words height:28px line-height:28px，color:#E8E8E8 |
| 播放列表 | `986×301px` | 官方 .m-playbar .list；.listhd 高 41px、.listbd 高 260px |
| 歌词行高 | `32px` | 官方 .listlyric p height:32px，非当前句 #989898，当前句 #FFFFFF + 14px |

```css
.m-playbar{ position:fixed; left:0; bottom:0; width:100%; height:53px; background:var(--nm-topbar-bg); }
.m-playbar .btns a{ display:block; float:left; width:28px; height:28px; margin-right:8px; margin-top:5px; }
.m-playbar .btns .ply{ width:36px; height:36px; margin-top:0; }
.m-playbar .head, .m-playbar .head img{ width:34px; height:34px; }
.m-playbar .words{ height:28px; line-height:28px; color:var(--nm-player-text); }
.m-pbar, .m-pbar .barbg{ width:493px; }
.m-pbar .barbg, .m-pbar .cur, .m-pbar .rdy{ height:9px; }
.m-pbar .btn{ position:absolute; top:-7px; right:-13px; width:22px; height:24px; }
.m-pbar-vol{ width:78px; }
.m-playbar .list{ width:986px; height:301px; }
```

- 53px 是官方固定高度，不要改；播放键 36×36 与控制键 28×28 的比例是官方视觉重心。
- 进度条宽 493px 与音量条 78px 是官方固定值，与歌名区 28px 行高一起构成播放条的横向节奏。
- 播放列表 986×301px 大于页面主体 982px，这是官方实测值，不要「修正」成 982。

#### 弹层宽度档位与间距工具类（官方实测）

弹层宽度有 7 个官方档位；间距只有 5/10/20/30/40/60px 六档工具类，**官方未声明 4px 或 8px 基准网格，需人工复核**。

| 项 | 值 | 说明 |
|---|---|---|
| 弹层默认宽度 | `530px` | 官方 div.m-layer width:530px |
| 弹层其余档位 | `285 / 442 / 480 / 570 / 620 / 750px` | 官方 -w1 ~ -w6 六个档位，不要自造宽度 |
| 间距工具类 | `5 / 10 / 20 / 30 / 40 / 60px` | 官方 .f-mgt5~.f-mgt60、.f-pdb10 / .f-pdb20、.f-sep 5px、.f-mgl10 |
| 表格单元格内边距 | `6px 10px` | 官方 .m-table td padding:6px 10px + line-height:18px |
| 评论项内边距 | `15px 0` | 官方 .m-cmmt .cmmts .itm padding:15px 0 |
| Toast 文案内边距 | `10px 15px` | 官方 .m-weblogin-toast .text；顶部 Toast 为 0 15px |
| 间距基准单位 | `需人工复核` | 官方只提供六个工具类，未声明 4px 或 8px 基准网格 |

```css
.m-layer{ width:530px; border-radius:4px; border:none; box-shadow:0 5px 16px rgba(0,0,0,.3); background:var(--nm-bg-container); }
.m-layer-w1{ width:285px; } .m-layer-w5{ width:442px; } .m-layer-w2{ width:480px; }
.m-layer-w6{ width:570px; } .m-layer-w3{ width:620px; } .m-layer-w4{ width:750px; }

.f-sep{ margin:0 5px; }
.f-mgt5{ margin-top:5px; } .f-mgt10{ margin-top:10px; } .f-mgt20{ margin-top:20px; }
.f-mgt30{ margin-top:30px; } .f-mgt40{ margin-top:40px; } .f-mgt60{ margin-top:60px; }
.f-pdb10{ padding-bottom:10px; } .f-pdb20{ padding-bottom:20px; }
```

- 弹层宽度只能从 285 / 442 / 480 / 530 / 570 / 620 / 750px 七档里选，官方未定义自动降档规则。
- 区块间距用 20 / 30 / 40 / 60px 四档，不要自造 24px / 48px。
- 官方未声明 4px 或 8px 基准网格，**间距基准单位需人工复核**。

## 5. Layout Principles

网易云音乐的布局是「定宽居中 + 底部固定播放条」。页面主体 .g-bd 固定宽 982px、居中、min-height:100%、padding-top:75px（顶栏 70px + 子导航 35px 的负 margin 抵消）、padding-bottom:126px（给 53px 播放条与展开列表留空间）。顶栏 .m-top 高 70px、背景 #242424、内部 .wrap 宽 1100px 居中；红色子导航 .m-subnav 高 35px、背景 #C20C0C、底边 1px #A40011。页脚 .g-ft 高 325px、背景 #F2F2F2、上边框 1px #D3D3D3。

信息密度由「表格 + 斑马纹 + 1px 线」承担，而不是靠卡片留白。歌曲列表单元格 6px 10px 内边距 + 18px 行高，单行约 30px，一屏 15~20 行；评论项 .m-cmmt .cmmts .itm 上下 15px 内边距 + 1px dotted #CCC 顶边 + 20px 行高；封面有 40px / 44px / 120px / 140px / 150px / 210×160px 六档官方尺寸（.u-cover-tiny / -0 / -rdi / -1 / -rdi2 / -2）。整体是「桌面 Web 的秩序感」——小圆角、细线、高密度、红色点缀。

### 间距刻度

| Token | 值 | 用途 | 来源 |
|---|---|---|---|
| f-sep | `5px` | 行内分隔符左右外边距（.f-sep margin-left/right:5px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-mgt5 / f-mgt10 | `5px / 10px` | 小间距工具类（.f-mgt5 margin-top:5px、.f-mgt10 margin-top:10px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-mgt20 / f-mgt30 | `20px / 30px` | 区块间距工具类（.f-mgt20、.f-mgt30） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-mgt40 / f-mgt60 | `40px / 60px` | 大区块间距工具类（.f-mgt40、.f-mgt60）；.m-sidead margin-bottom:40px | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| f-pdb10 / f-pdb20 | `10px / 20px` | 底部内边距工具类（.f-pdb10、.f-pdb20） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| table-cell | `6px 10px` | 歌曲列表单元格内边距（.m-table td padding:6px 10px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| toast-pad | `10px 15px` | Toast 文案内边距（.m-weblogin-toast .text padding:10px 15px）；顶部 Toast 为 0 15px | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| comment-item | `15px 0` | 评论项上下内边距（.m-cmmt .cmmts .itm padding:15px 0） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| g-bd-pad | `75px / 126px` | 页面主体上/下内边距：上 75px 抵消顶栏、下 126px 给播放条（.g-bd padding-top:75px padding-bottom:126px） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| base | `需人工复核` | 间距基准单位：官方只提供 5/10/20/30/40/60px 六个工具类，未声明 4px 或 8px 基准网格，需人工复核 | — |

### 栅格与容器

- 页面主体 .g-bd 固定宽 982px 居中，body min-width:982px（小屏横向滚动而不是自适应）。
- 顶栏 .m-top 高 70px，内部 .wrap 宽 1100px 居中；Logo 区 176×69px。
- 红色子导航 .m-subnav 高 35px，背景 #C20C0C，底边 1px #A40011。
- 页面主体上内边距 75px（抵消 fixed 顶栏），下内边距 126px（给 53px 播放条）。
- 播放条 .m-playbar 宽 100%、高 53px；内部 .wrap 宽 1030px、left:50% + margin-left:-490px 居中；展开列表宽 986px。
- 封面六档官方尺寸：40px（tiny）/ 44px / 120px / 140px / 150px / 210×160px。
- 弹层宽度七档：285 / 442 / 480 / 530 / 570 / 620 / 750px。

### 留白哲学

- 留白不是主要层级手段——层级靠斑马纹（#F7F7F7 / #ECECEC）与 1px 线（#D9D9D9 / #CDCDCD）。
- 区块间距用 20 / 30 / 40 / 60px 四档工具类，不要自造 24px / 48px。
- 单元格内边距保持 6px 10px 的高密度，不要为了「呼吸感」加到 12px 16px。
- 播放器区域不留白：53px 里塞进播放键、封面、歌名、进度条、音量、列表按钮。
- 红色出现的地方周围必须留中性色——红色是点睛，不是铺底。

## 6. Depth & Elevation

网易云音乐的深度体系是「1px 线 + 黑底投影」两条腿。官方 core CSS 中出现的阴影全部基于纯黑（rgba(0,0,0,·) 或实色 #555），没有彩色阴影：卡片 0 2px 20px 0 rgba(0,0,0,0.14)（大半径低透明度，用于歌单/专辑卡片）、弹层 0 5px 16px rgba(0,0,0,0.3)、浮层 0 3px 10px rgba(0,0,0,0.4)、轻浮层 0 2px 5px rgba(0,0,0,0.3)、下拉 0 4px 7px #555（实色阴影）、发光 0 0 8px rgba(0,0,0,0.1)、Toast 内阴影 inset 0 0 6px rgba(0,0,0,0.4)。阴影的模糊半径普遍偏大（16~20px），透明度偏低（0.14~0.4），呈现「柔和的黑色光晕」而不是现代设计系统常见的分层细阴影。

深色世界的层级靠「黑底 + 半透明黑叠加」而不是靠投影：播放列表遮罩用 #121212 + opacity .5；列表选中行用 rgba(0,0,0,0.3)；hover 行用 rgba(0,0,0,0.4)；展开列表中间分隔用 #000 + opacity .5 的 6px 竖条。文字层级靠灰阶：歌名 #E8E8E8、歌手 #9B9B9B、时间 #797979、歌词非当前句 #989898、歌词当前句 #FFFFFF。

| 层级 | 处理 | 用途 | 来源 |
|---|---|---|---|
| Level 0 页面底 | `background:#F5F5F5（pt_frame body）` | 全站页面背景，与白色容器形成色差 | [来源](https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css) |
| Level 1 表格斑马纹 | `偶数行 #F7F7F7 / 奇数行 #ECECEC / 外框 1px #D9D9D9` | 歌曲列表的层级手段，替代卡片投影 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| Level 2 轻浮层 | `box-shadow:0 2px 5px rgba(0,0,0,0.3)` | 轻量悬浮元素（官方 .layer-2） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| Level 3 卡片 | `box-shadow:0 2px 20px 0 rgba(0,0,0,0.14)` | 歌单/专辑卡片：大半径低透明度黑晕 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| Level 4 浮层 | `box-shadow:0 3px 10px rgba(0,0,0,0.4)` | 通用浮层（官方 .layer） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| Level 5 弹层 | `box-shadow:0 5px 16px rgba(0,0,0,0.3)；标题栏 #2D2D2D + 底边 1px #191919` | 模态弹层（div.m-layer） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| Level 6 下拉 | `box-shadow:0 4px 7px #555（实色阴影）+ border:1px solid #BEBEBE` | 下拉浮层（.u-lstlay） | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |
| 深色叠加 | `遮罩 #121212 opacity .5；选中行 rgba(0,0,0,0.3)；hover 行 rgba(0,0,0,0.4)` | 播放列表与展开面板的层级 | [来源](https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css) |

### 深色模式实现

官方**没有独立深色 token 表**，但播放器与顶栏的深色世界有**官方实测值**：顶栏 #242424、导航文字 #CCC、登录 #ADADAD、选中黑 #000、歌名 #E8E8E8、歌手 #9B9B9B、时间 #797979、歌词非当前句 #989898、遮罩 #121212、弹层标题栏 #2D2D2D、深色页面 #282828。下面的深色 CSS **优先使用这些官方实测值**，其余（容器表面 #1F1F1F、分割线 #333333、输入框描边 #404040、强调红 #E33232、链接蓝 #5FA8DC）为**推导值，需人工复核**。

**切换策略：** prefers-color-scheme + 手动覆盖（`:root[data-theme='light'|'dark']`）；播放器深色世界本身是官方常驻配色，不随主题切换

```css
/* 1. 浅色默认 —— 全部来自官方 CSS 实测 */
:root{
  --nm-accent-red: #C20C0C;        /* 官方 .s-fc6 等 8 处 */
  --nm-grad-start: #FF5A4C;        /* 官方行动按钮渐变起点 */
  --nm-grad-end: #FF1D12;          /* 官方行动按钮渐变终点 */
  --nm-outline-red: #FF3A3A;       /* 官方描边红 */
  --nm-subnav-red: #A40011;        /* 官方 .m-subnav 底边 */
  --nm-link-blue: #0C73C2;         /* 官方 .s-fc7 */
  --nm-bg-page: #F5F5F5;           /* 官方 pt_frame body */
  --nm-bg-container: #FFFFFF;      /* 官方容器白 */
  --nm-table-even: #F7F7F7;        /* 官方表头 / 偶数行 */
  --nm-table-odd: #ECECEC;         /* 官方奇数行 */
  --nm-text-1: #333333;            /* 官方 body */
  --nm-text-2: #666666;            /* 官方 .s-fc4 */
  --nm-text-disabled: #AEAEAE;     /* 官方 .s-fc8 */
  --nm-border-input: #CDCDCD;      /* 官方 .u-txt */
  --nm-divider: #D9D9D9;           /* 官方 .m-table */
  --nm-error-border: #F08B8B;      /* 官方 .u-txt-err */
  --nm-on-primary: #FFFFFF;
}

/* 2. 跟随系统深色 —— 带 [官方] 的是实测值，其余为推导值需人工复核 */
@media (prefers-color-scheme: dark){
  :root:not([data-theme='light']){
    --nm-bg-page: #282828;         /* [官方] .g-bd9 */
    --nm-bg-container: #1F1F1F;    /* 推导值 */
    --nm-table-even: #242424;      /* [官方] 顶栏黑复用 */
    --nm-table-odd: #121212;       /* [官方] 遮罩黑复用 */
    --nm-text-1: #E8E8E8;          /* [官方] 播放条歌名 */
    --nm-text-2: #9B9B9B;          /* [官方] 播放条歌手 */
    --nm-text-disabled: #989898;   /* [官方] 歌词非当前句 */
    --nm-border-input: #404040;    /* 推导值 */
    --nm-divider: #333333;         /* 推导值 */
    --nm-accent-red: #E33232;      /* 推导值（官方内联错误红） */
    --nm-link-blue: #5FA8DC;       /* 推导值 */
    --nm-error-border: #F08B8B;    /* [官方] */
    --nm-on-primary: #FFFFFF;
  }
}

/* 3. 手动覆盖（优先级高于系统） */
:root[data-theme='light']{
  --nm-bg-page: #F5F5F5; --nm-bg-container: #FFFFFF; --nm-text-1: #333333;
  --nm-text-2: #666666; --nm-text-disabled: #AEAEAE; --nm-divider: #D9D9D9;
  --nm-border-input: #CDCDCD; --nm-table-even: #F7F7F7; --nm-table-odd: #ECECEC;
  --nm-accent-red: #C20C0C; --nm-link-blue: #0C73C2;
}
:root[data-theme='dark']{
  --nm-bg-page: #282828; --nm-bg-container: #1F1F1F; --nm-text-1: #E8E8E8;
  --nm-text-2: #9B9B9B; --nm-text-disabled: #989898; --nm-divider: #333333;
  --nm-border-input: #404040; --nm-table-even: #242424; --nm-table-odd: #121212;
  --nm-accent-red: #E33232; --nm-link-blue: #5FA8DC;
}

/* 4. 组件只引用变量；播放器深色世界是官方常驻配色 */
body{ background:var(--nm-bg-page); color:var(--nm-text-1); }
.m-table{ border:1px solid var(--nm-divider); }
.m-table th, .m-table .even td{ background:var(--nm-table-even); }
.m-table .odd td{ background:var(--nm-table-odd); }
.m-layer{ background:var(--nm-bg-container); box-shadow:0 5px 16px rgba(0,0,0,.3); }
.m-layer .zbar{ background:#2D2D2D; }              /* [官方] */
.m-top{ background:#242424; }                      /* [官方] */
.m-playbar{ background:#242424; }                  /* [官方] */
.m-playbar .words{ color:#E8E8E8; }                /* [官方] */
.m-playbar .words .by{ color:#9B9B9B; }            /* [官方] */
.m-pbar .time{ color:#797979; }                    /* [官方] */
```

- **官方实测深色值**：顶栏 `#242424`、导航文字 `#CCC`、登录 `#ADADAD`、选中黑 `#000`、歌名 `#E8E8E8`、歌手 `#9B9B9B`、时间 `#797979`、歌词非当前句 `#989898`、遮罩 `#121212`、弹层标题栏 `#2D2D2D`、深色页面 `#282828`——这些可直接引用。
- **推导值需人工复核**：容器表面 `#1F1F1F`、分割线 `#333333`、输入框描边 `#404040`、深色强调红 `#E33232`、深色链接蓝 `#5FA8DC` 均为按官方实测值推算，非官方。
- 播放器 `.m-playbar`、顶栏 `.m-top` 与弹层标题栏 `.zbar` 的深色是**官方常驻配色**，不随主题切换——它们在浅色页面里也是黑的。
- 官方未公开独立深色 token 表，**深色完整体系为推导值，需人工复核**。
- 浅色世界的中性灰阶（#333 / #666 / #AEAEAE / #CDCDCD / #D9D9D9）与深色世界（#E8E8E8 / #9B9B9B / #989898 / #333333）是两套，不是简单反相。
- 强调红在深色下换档到 `#E33232`（官方内联错误红）以保证对比；行动按钮渐变 `#FF5A4C→#FF1D12` 两版不变。

## 7. Do's and Don'ts

### Do

- ✅ 强调红 #C20C0C 只用于「正在播放 / 当前选中 / 出错」三类语义，不做背景铺色。
- ✅ 区块标题用 24px normal 字重 + 2px #C20C0C 底边线，而不是靠加粗或色块。
- ✅ 主要行动按钮用 linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%)，高 30px、圆角 18px、字号 12px、字色 #FFFFFF。
- ✅ 歌名、歌手名等可点击标题用链接蓝 #0C73C2，不用红色。
- ✅ 歌曲列表用 1px #D9D9D9 外框 + 偶数 #F7F7F7 / 奇数 #ECECEC 斑马纹 + 6px 10px 单元格内边距。
- ✅ 输入框圆角固定 2px、描边 #CDCDCD；错误态描边换 #F08B8B、文字换 #C20C0C。
- ✅ 页面主体宽 982px 居中，下内边距 126px 给 53px 播放条留空间。
- ✅ 弹层用深色标题栏 #2D2D2D + 白字 14px bold + 白色内容区 + #F7F7F7 按钮区的三段结构。
- ✅ 阴影全部用黑底 rgba(0,0,0,·)：卡片 0 2px 20px 0 rgba(0,0,0,0.14)、弹层 0 5px 16px rgba(0,0,0,0.3)。
- ✅ 播放条文字层级：歌名 #E8E8E8、歌手 #9B9B9B、时间 #797979、歌词非当前句 #989898、当前句 #FFFFFF。
- ✅ 正文基准字号保持 12px，字重只用 normal 与 bold 两档。
- ✅ 间距用官方工具类 5 / 10 / 20 / 30 / 40 / 60px，不要自造 24px / 48px。

### Don't

- ❌ 不要把 #C20C0C 铺成大色块背景或做装饰性渐变——官方只用它做 2px 线、选中文字、6px 圆点、角标。
- ❌ 不要把歌名/歌手名的可点击标题改成红色——官方用 #0C73C2，红色只给播放与选中。
- ❌ 不要给输入框、表格、分页用 6px / 8px 圆角——官方固定 2px，只有播放控件才用 18px / 24px / 36px 胶囊。
- ❌ 不要把正文抬到 14px——官方 body 默认 font-size:12px，列表与表格全部落在 12px。
- ❌ 不要用 500 / 600 字重——官方 CSS 只有 .f-fw0 normal 与 .f-fw1 bold。
- ❌ 不要把行动按钮写成纯色红 #C20C0C——官方行动按钮是 #FF5A4C→#FF1D12 渐变。
- ❌ 不要把斑马纹的奇偶行颜色写反——官方是偶数 #F7F7F7、奇数 #ECECEC（奇数更深）。
- ❌ 不要用彩色阴影或蓝色光晕——官方所有阴影都是纯黑 rgba(0,0,0,·) 或实色 #555。
- ❌ 不要把错误态描边直接换成品牌红——官方输入框错误描边是浅红 #F08B8B，文字才是 #C20C0C。
- ❌ 不要在移动端假设自适应——官方 body min-width:982px，是定宽横向滚动。
- ❌ 不要把播放条做成非固定或随意改高度——官方固定 53px，播放键 36×36px、进度条 493×9px。
- ❌ 不要自造 22px / 26px / 34px 字号——官方字阶是 12 / 14 / 15 / 16 / 18 / 20 / 24 / 30px。

### 正反例对比

下面 5 条取自网易云音乐官方 CSS 中最容易被违反的规则，每条给出可直接粘贴的 CSS 正反例。

#### 强调红 #C20C0C 只出现在 8 个官方位置

官方 core CSS 中 #C20C0C 的全部出现位置：.s-fc6 / .u-title border-bottom / .u-bread / .m-subnav / .m-nav .dot / .m-topmsg / .u-txt-err / .n-ltlst li a.z-slt。

**✅ 正确：**

```css
.u-title{ border-bottom:2px solid #C20C0C; }
.u-bread{ border-bottom:2px solid #C20C0C; }
.m-subnav{ background-color:#C20C0C; }
.m-nav .dot{ background:#C20C0C; }
.m-topmsg{ background:#C20C0C; }
.u-txt-err{ color:#C20C0C; }
.n-ltlst li a.z-slt{ color:#C20C0C; }
.s-fc6{ color:#C20C0C; }
```

**❌ 错误：**

```css
.g-bd{ background:#C20C0C; }
.m-card{ background:#C20C0C; color:#FFFFFF; }
.m-table tr:hover{ background:#C20C0C; }
.u-btn{ background:#C20C0C; }
.u-cover{ border:4px solid #C20C0C; }
```

**为什么：** 官方把 #C20C0C 严格限制在「正在播放 / 当前选中 / 出错」三类语义上，全部落在这 8 个选择器里。铺成背景色块会破坏「红色是信号不是主题」的契约：整屏最强饱和色一旦大面积出现，就再也无法指示选中与错误了。

#### 行动按钮用官方渐变，不用纯色红

官方所有「打开客户端 / 下载 / 查看更多」按钮共用 linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%)，高 30px、圆角 18px、字号 12px。

**✅ 正确：**

```css
.u-btn{
  height:30px; line-height:30px; border:0; border-radius:18px;
  background-image:linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%);
  color:#FFFFFF; font-size:12px; text-align:center;
}
.u-btn_wide{ width:283px; }
```

**❌ 错误：**

```css
.u-btn{
  height:40px; border:0; border-radius:6px;
  background:#C20C0C; color:#FFFFFF; font-size:14px; font-weight:600;
}
.u-btn:hover{ background:#E33232; }
```

**为什么：** 官方用三档红分工：#C20C0C 是语义强调，#FF5A4C→#FF1D12 渐变是行动按钮，#FF3A3A 是描边次级。写成纯色 #C20C0C 会把「操作」与「选中/出错」压成同一语义；同时 30px 高、18px 圆角、12px 字号是官方四份按钮选择器完全一致的参数，不能抬到 40px / 14px。

#### 页面底 #F5F5F5 与 #F7F7F7 并存，不要统一

#F5F5F5 是 pt_frame 的 body 背景；#F7F7F7 是 core CSS 的表格表头 / 偶数行 / 弹层按钮区背景。

**✅ 正确：**

```css
body{ background:#F5F5F5; }                      /* pt_frame 页面底 */
.m-table th{ background-color:#F7F7F7; }       /* 表头 */
.m-table .even td{ background-color:#F7F7F7; }
.m-layer .lybtc{ background:#F7F7F7; }         /* 弹层按钮区 */
```

**❌ 错误：**

```css
body{ background:#F7F7F7; }
.m-table th{ background-color:#F5F5F5; }
.m-table .even td{ background-color:#F5F5F5; }
.m-layer .lybtc{ background:#F5F5F5; }
```

**为什么：** 两个浅灰在官方 CSS 里同时存在且各有用处：#F5F5F5 是全站页面底，#F7F7F7 是表格与弹层的次级表面。把它们统一成同一个值会让表格表头与页面底失去色差，斑马纹与弹层按钮区的层级也随之塌陷。

#### 官方无任何绿色状态色，不要自造 success

官方两份 CSS 中未出现任何绿色状态色（无 success / green 类），错误态只有两套红。

**✅ 正确：**

```css
.u-err{ color:#E33232; }                       /* 内联错误文字 */
.u-txt-err{ border-color:#F08B8B; color:#C20C0C; } /* 输入框错误 */
.m-layer .alert{ background:#FFEAEA; border:1px solid #F7AFAF; color:#666666; }
```

**❌ 错误：**

```css
.u-ok{ color:#00B578; }
.u-txt-ok{ border-color:#00B578; color:#00B578; }
.m-layer .success{ background:#E8F8F2; border:1px solid #00B578; }
```

**为什么：** 官方 CSS 里根本没有绿色状态类——成功态在网易云音乐里不靠颜色表达，而是靠文案与 Toast。自造绿色会引入一套官方不存在的语义色，让「绿色=成功」成为全站唯一的彩色状态，破坏红黑中性的色彩世界；成功态配色**需人工复核**。

#### 字体栈保持 Arial 优先，中文跟随系统

官方 body 声明为 font-family:Arial, Helvetica, sans-serif，中文实际渲染字体取决于系统默认，官方未指定中文字体族。

**✅ 正确：**

```css
body{ font-family:Arial, Helvetica, sans-serif; font-size:12px; color:#333333; }
.f-ff1{ font-family:simsun, serif; }
.f-ff2{ font-family:"Microsoft Yahei", Arial, Helvetica, sans-serif; }
.f-ff3{ font-family:Georgia, serif; }
```

**❌ 错误：**

```css
body{ font-family:"PingFang SC", "Noto Sans SC", "Inter", sans-serif; font-size:14px; }
.u-title h3{ font-family:"Inter", sans-serif; font-weight:600; }
```

**为什么：** 官方只声明拉丁优先的 Arial / Helvetica 栈，中文回落到系统默认（Windows 微软雅黑/宋体、macOS 苹方），并另提供 .f-ff1 / .f-ff2 / .f-ff3 三个工具类。擅自指定中文字体族会让中文渲染脱离官方实际表现；**中文实际渲染字体取决于系统默认，官方未指定中文字体族，需人工复核**。

## 8. Responsive Behavior

### 断点

| 名称 | 宽度 | 布局 | 备注 |
|---|---|---|---|
| 未公开（官方） | 需人工复核 | 需人工复核 | 官方两份 CSS 未声明任何 @media 断点；来源 https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css |
| Desktop（官方定宽） | ≥ 982px | 页面主体 .g-bd 固定 982px 居中，顶栏 .wrap 1100px，播放条 .wrap 1030px | 官方实测值：body min-width:982px，无媒体查询，窄屏横向滚动 |
| Mobile | < 982px | 官方 Web 端无移动端布局；客户端（App）为独立设计体系，未在本次抓取范围内 | 官方 Web 端不提供响应式，需人工复核 App 端规范 |

### 触控目标

- 官方 Web 端无触控规范；播放条控制键 28×28px、播放键 36×36px 为桌面指针尺寸。
- 列表行高约 30px（6px 10px 内边距 + 18px 行高），触屏端需人工复核是否放大。
- 分页页码 .zpgi 高 22px + padding 0 8px，触屏端需人工复核。
- 官方未公开任何触控目标最小尺寸，需人工复核。

### 折叠策略

- 官方 Web 端无折叠策略：body min-width:982px，窄屏直接横向滚动。
- 播放列表 .m-playbar .list 固定 986×301px，不随视口收缩。
- 弹层宽度有 285 / 442 / 480 / 530 / 570 / 620 / 750px 七档可选用，但官方未定义自动降档规则。
- App 端折叠策略不在本次抓取范围，需人工复核。

### 移动端字号

官方 Web 端字号不随视口变化：body 固定 12px，标题 24px，展示 30px。移动端（App）字号体系官方未在 Web CSS 中体现，需人工复核。

## 9. Agent Prompt Guide

### 速查色值表

```css
--accent-red: #C20C0C;   /* 语义强调红：选中/播放/错误（官方 .s-fc6） */
--btn-grad-start: #FF5A4C;   /* 行动按钮渐变起点 */
--btn-grad-end: #FF1D12;   /* 行动按钮渐变终点 */
--outline-red: #FF3A3A;   /* 次级描边红胶囊 */
--subnav-red: #A40011;   /* 红色子导航底边 */
--link-blue: #0C73C2;   /* 链接与可点击标题（官方 .s-fc7） */
--bg-page: #F5F5F5;   /* 页面灰底 */
--bg-container: #FFFFFF;   /* 容器白 */
--table-even: #F7F7F7;   /* 表头与偶数行底 */
--table-odd: #ECECEC;   /* 奇数行底 */
--text-1: #333333;   /* 正文主色 */
--text-2: #666666;   /* 次要文字 */
--text-3: #999999;   /* 三级文字 */
--text-disabled: #AEAEAE;   /* 弱化文字 */
--border-input: #CDCDCD;   /* 输入框描边 */
--divider: #D9D9D9;   /* 分割线与表格外框 */
--topbar-bg: #242424;   /* 顶部导航黑 */
--player-text: #E8E8E8;   /* 播放条歌名文字 */
--player-muted: #9B9B9B;   /* 播放条歌手名 */
--playlist-mask: #121212;   /* 播放列表遮罩黑 */
```

### 速查字阶

- body / 12px / 400 / 需人工复核 —— 默认正文、列表、表格、按钮（官方 body font-size:12px）
- f-fs1 / 14px / 400 / 需人工复核 —— 常规正文、弹层标题、歌词当前句
- f-fs15 / 15px / 400 / 30px —— 提示文字与 Toast 文案
- f-fs2 / 16px / 400 / 需人工复核 —— 小标题、引导按钮
- f-fs3 / 18px / 400 / 需人工复核 —— 区块标题
- f-fs4 / 20px / 400 / 28px —— 大标题（.u-title-1 h3）
- u-title h3 / 24px / 400 / 需人工复核 —— 区块主标题（配 2px #C20C0C 底线）
- f-fs9 / 30px / 400 / 需人工复核 —— 展示标题

### 组件一行式

```css
/* 区块标题 */
height:40px;border-bottom:2px solid #C20C0C
/* 区块标题文字 */
float:left;font-size:24px;font-weight:normal;color:#333333
/* 行动按钮 */
width:120px;height:30px;line-height:30px;border:0;border-radius:18px;background-image:linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%);color:#FFFFFF;font-size:12px;text-align:center
/* 描边红胶囊 */
width:122px;height:36px;line-height:36px;border:1px solid #FF3A3A;border-radius:36px;background:transparent;color:#FF3A3A;font-size:15px;text-align:center
/* 歌曲表格 */
width:100%;border:1px solid #D9D9D9;border-collapse:collapse;table-layout:fixed
/* 表格单元格 */
padding:6px 10px;line-height:18px;font-size:12px;color:#333333;text-align:left
/* 表头 */
height:38px;background-color:#F7F7F7;color:#666666;font-weight:normal;text-align:left
/* 输入框 */
height:19px;padding:5px 6px 6px;border:1px solid #CDCDCD;border-radius:2px;font-size:12px;color:#333333;box-sizing:content-box
/* 输入框错误 */
border-color:#F08B8B;color:#C20C0C
/* 链接标题 */
color:#0C73C2
/* 顶部导航 */
height:70px;background:#242424;border-bottom:1px solid #000000
/* 红色子导航 */
height:35px;background-color:#C20C0C;border-bottom:1px solid #A40011
/* 播放条 */
position:fixed;left:0;bottom:0;width:100%;height:53px;background:#242424
/* 弹层 */
width:530px;border-radius:4px;border:none;box-shadow:0 5px 16px rgba(0,0,0,0.3);background:#FFFFFF
/* 弹层标题栏 */
height:38px;line-height:38px;padding:0 45px 0 18px;background:#2D2D2D;border-bottom:1px solid #191919;font-weight:bold;font-size:14px;color:#FFFFFF
/* 卡片阴影 */
box-shadow:0 2px 20px 0 rgba(0,0,0,0.14)
```

### 可直接复制的 Prompt

1. 做一个网易云音乐风格的区块标题：容器高 40px，底部 2px solid #C20C0C 红线（不是 1px，官方固定 2px），标题文字 float:left、字号 24px、font-weight:normal、颜色 #333333。右侧 Tab 用 12px normal 字重，未选中 #666666、选中 #C20C0C，Tab 之间用 #C7C7C7 竖线分隔（margin:0 10px）。红色只出现在 2px 底线与选中 Tab 文字上，标题本身保持中性色不加粗——这是网易云音乐最标志性的层级手法，靠红线而不是靠字重建立区块感。紧凑版用 .u-title-3（容器高 34px、字号 14px、line-height:34px），中号版用 .u-title-1（容器高 33px、字号 20px、line-height:28px）。
2. 实现网易云音乐的行动按钮：高 30px、宽 120px（打开客户端版 283px）、border:0、border-radius:18px、background-image:linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%)、color:#FFFFFF、font-size:12px、text-align:center、line-height:30px。渐变方向固定 90deg 从左到右，不要改成垂直渐变，也不要把起点终点对调。次级「添加」按钮用描边版：宽 122px、高 36px、border:1px solid #FF3A3A、border-radius:36px、color:#FF3A3A、font-size:15px、background:transparent——圆角 36px 恰好等于高度，是完美胶囊。按钮字号保持 12px 与 body 一致，不要抬到 14px，这是网易云音乐与多数现代设计系统的关键差异。官方未声明 hover 与 active 变色，实现时保持渐变不变。
3. 做网易云音乐的歌曲列表表格：外框 border:1px solid #D9D9D9、border-collapse:collapse、table-layout:fixed、width:100%。表头 th 高 38px、background-color:#F7F7F7、color:#666666、font-weight:normal、text-align:left，内层 .wp 高 18px + line-height:18px + padding:8px 10px。数据单元格 td padding:6px 10px、line-height:18px、font-size:12px、color:#333333。斑马纹偶数行 #F7F7F7、奇数行 #ECECEC（注意奇数更深，不要写反），禁用行文字 #BBBBBB、播放图标 opacity:0.5。单元格之间不画竖线，层级完全靠斑马纹与 1px 外框表达。播放图标 .ply 为 17×17px，margin-right:8px，hover 与选中态切换 sprite 位置。单行总高约 30px，一屏可容纳 15 到 20 行。
4. 实现网易云音乐的底部播放条：position:fixed、left:0、bottom:0、width:100%、height:53px、background:#242424。播放键 36×36px（其余控制键 28×28px、margin-right:8px、margin-top:5px），封面 34×34px。歌名区高 28px、line-height:28px、color:#E8E8E8、text-shadow:0 1px 0 #171717；歌手名 max-width:220px、margin-left:15px、color:#9B9B9B。进度条宽 493px、高 9px，滑块 22×24px、top:-7px、right:-13px；音量条宽 78px。时间文字 color:#797979、text-shadow:0 1px 0 #121212，内部 em 用 #A1A1A1。页面主体下内边距必须留 126px（.g-bd padding-bottom:126px）给播放条与展开列表。展开列表宽 986px、高 301px，遮罩 #121212 opacity .5，选中行 rgba(0,0,0,0.3)、hover 行 rgba(0,0,0,0.4)；歌词行高 32px，非当前句 #989898，当前句 #FFFFFF 且字号 14px。
5. 做网易云音乐的弹层与输入框：弹层宽 530px（另有 285 / 442 / 480 / 570 / 620 / 750px 六档官方宽度，不要自造宽度）、border-radius:4px、border:none、box-shadow:0 5px 16px rgba(0,0,0,0.3)、background:#FFFFFF；标题栏高 38px、line-height:38px、padding:0 45px 0 18px、background:#2D2D2D、border-bottom:1px solid #191919、font-weight:bold、font-size:14px、color:#FFFFFF——深色标题栏与播放条深色世界呼应，是「红黑」气质的延伸；内容区 background:#FFFFFF + border:1px solid rgba(135,135,135,0.6) 左右下三边；按钮区高 32px、padding:8px 20px、background:#F7F7F7、border-top:1px solid #C6C6C6、text-align:center。输入框 height:19px、padding:5px 6px 6px、border:1px solid #CDCDCD、border-radius:2px、font-size:12px、color:#333333、box-sizing:content-box；错误态 border-color:#F08B8B、color:#C20C0C。圆角保持 2px，不要用 6px 或 8px。

### 需人工复核项

- 强调红 #C20C0C —— 官方 core CSS 实测，本次对已保存的原始文件做选择器级扫描确认其全部 8 个出现位置（.s-fc6 / .u-title border-bottom / .u-bread / .m-subnav / .m-nav .dot / .m-topmsg / .u-txt-err / .n-ltlst li a.z-slt）。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 行动按钮渐变 linear-gradient(90deg,#FF5A4C 0%,#FF1D12 100%) 与高 30px / 圆角 18px / 字号 12px / 字色 #FFFFFF —— 官方 CSS 明文，出现在 .button / .m-playlist-see-more .button / div.m-layer-down .btn-open-client / div.m-layer-audioQuality .btn-open-client 四处，参数完全一致。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 描边红 #FF3A3A 与 36px 圆角胶囊（122×36px、15px 字号）—— 官方 pt_frame CSS 的 .m-newsonglist .n-nmusic .addbtn 明文。来源：https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css
- 页面底 #F5F5F5 —— 官方 pt_frame CSS 的 body{background:#f5f5f5}（同时 body min-width:982px）。注意 core CSS 中另有 #F7F7F7 用于表格与弹层按钮区，两者并存。来源：https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css
- 中性灰阶 #333 / #666 / #999 / #888 / #AEAEAE / #BEBEBE / #C2C2C2 与描边 #CDCDCD / #D9D9D9 / #BEBEBE —— 官方 core CSS 的 body 默认色与 .s-fc1~.s-fc18 工具类、.u-txt / .m-table / .u-lstlay 描边。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 链接蓝 #0C73C2 —— 官方 core CSS 的 .s-fc7 与 .u-title .menu i。另有弱化链接蓝 #507DAF（pt_frame）与 #3D74BF（core 下载弹层）。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 播放器深色世界全部色值（顶栏 #242424 / 导航文字 #CCC / 登录 #ADADAD / 选中黑 #000 / 歌名 #E8E8E8 / 歌手 #9B9B9B / 时间 #797979 / 歌词非当前句 #989898 / 遮罩 #121212 / 弹层标题栏 #2D2D2D / 深色页面 #282828）—— 官方 CSS 实测值。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css 与 https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css
- 播放条全部尺寸（.m-playbar 高 53px、播放键 36×36px、控制键 28×28px、封面 34×34px、进度条 493×9px、滑块 22×24px、音量条 78px、歌名区高 28px、播放列表 986×301px）—— 官方 core CSS 实测值。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 表格斑马纹与尺寸（表头 #F7F7F7 高 38px、偶数行 #F7F7F7、奇数行 #ECECEC、单元格 padding 6px 10px + line-height 18px、外框 1px #D9D9D9、禁用行 #BBB）—— 官方 core CSS 的 .m-table 系列明文。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 输入框参数（height:19px + padding:5px 6px 6px + border:1px solid #CDCDCD + border-radius:2px + line-height:19px + box-sizing:content-box）与错误态（border-color:#F08B8B、color:#C20C0C）—— 官方 core CSS 的 .u-txt / .u-txt-err 明文。**官方未声明 focus 描边变色与 disabled 态（全局仅 input:focus{outline:none}），需人工复核。** 来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 弹层参数（宽 530px 及 285/442/480/570/620/750px 六档、圆角 4px、阴影 0 5px 16px rgba(0,0,0,0.3)、标题栏 #2D2D2D 高 38px 14px bold 白字、按钮区 #F7F7F7 高 32px padding 8px 20px、警示条 #FFEAEA + 1px #F7AFAF）—— 官方 core CSS 的 div.m-layer 系列明文。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 全部阴影值（0 2px 20px 0 rgba(0,0,0,0.14) 卡片 / 0 5px 16px rgba(0,0,0,0.3) 弹层 / 0 3px 10px rgba(0,0,0,0.4) 浮层 / 0 2px 5px rgba(0,0,0,0.3) 轻浮层 / 0 4px 7px #555 下拉 / 0 0 8px rgba(0,0,0,0.1) 发光 / inset 0 0 6px rgba(0,0,0,0.4) Toast 内阴影）—— 官方 core CSS 与 pt_frame CSS 明文。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 字阶 12 / 14 / 15 / 16 / 18 / 20 / 24 / 30px 与字重仅 normal / bold 两档 —— 官方 core CSS 的 body 声明、.f-fs0~.f-fs9 / .f-fs15 工具类、.f-fw0 / .f-fw1、.u-title h3（24px normal）、.u-title-1 h3（20px/28px）、.u-title-3 h3（14px/34px）。**行高除 .u-title-1 h3（28px）、.u-title-3 h3（34px）、Toast（30px）、歌词（32px）外，官方未系统性声明行高，需人工复核。** 来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 字体栈 Arial, Helvetica, sans-serif 与 .f-ff1 simsun / .f-ff2 Microsoft Yahei / .f-ff3 Georgia / NotoSansHans-Regular —— 官方 core CSS 与 pt_frame CSS 明文。**中文实际渲染字体取决于系统默认，官方未指定中文字体族，需人工复核。** 来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 间距工具类 5 / 10 / 20 / 30 / 40 / 60px（.f-mgt5~.f-mgt60、.f-pdb10 / .f-pdb20、.f-sep 5px、.f-mgl10）与页面主体 .g-bd（宽 982px、padding-top:75px、padding-bottom:126px）—— 官方 core CSS 明文。**官方未声明 4px 或 8px 基准网格，间距基准单位需人工复核。** 来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 成功/完成态绿色 —— 官方两份 CSS 中未出现任何绿色状态色（无 success / green 类），本文档标为「需人工复核」。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 按钮的 hover / active / disabled 态 —— 官方 CSS 中渐变按钮未声明任何交互态变色；同类描边按钮禁用态文字为 #BEBEBE（.u-btn2-dis）。**本文档 components 中渐变按钮的 hover / active / disabled 标为「官方未公开，需人工复核」。** 来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 表格行 hover 背景 —— 官方 .m-table 未声明行 hover 背景色，需人工复核。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 响应式断点 —— 官方两份 CSS 未包含任何 @media 媒体查询；body min-width:982px 为定宽布局，窄屏横向滚动。**本文档的 Mobile 断点说明为「官方 Web 端无响应式」，App 端规范需人工复核。** 来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 深色模式完整 token 体系 —— **深色模式为推导值，非官方，需人工复核**。官方未公开独立深色模式 token 表；本文档 dark 组的实测部分（#242424 / #2D2D2D / #121212 / #282828 / #E8E8E8 / #989898 / #9B9B9B / #CCCCCC / #ADADAD / rgba(0,0,0,0.3) / rgba(0,0,0,0.4)）来自播放条与顶栏 CSS 实测，推导部分（容器表面 #1F1F1F、分割线 #333333、输入框描边 #404040、强调红 #E33232、链接蓝 #5FA8DC）为按实测值推算。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- preview.light 的 fill / fill_hover / fill_active（#F2F2F2 / #EAEAEA / #DCDCDC）与 primary_hover / primary_active（#D91716 / #A40011）—— **为推导值，非官方，需人工复核**。官方 CSS 未声明红色按钮的 hover / active 变色；本文档 hover 取官方 core CSS 中出现的 #D91716、active 取官方红色子导航底边色 #A40011，fill 系列取官方 #F2F2F2 / #EAEAEA 与相邻灰阶推算。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- preview.dark 全部 17 个键 —— **深色模式为推导值，非官方，需人工复核**。仅 #242424（顶栏）、#121212（遮罩）、#E8E8E8（歌名）、#9B9B9B（歌手）、#989898（歌词）来自官方 CSS 实测，其余（#1F1F1F / #333333 / #404040 / #E33232 / #5FA8DC / rgba(255,255,255,0.04~0.12)）为推导。来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- 预览页 metrics（btn_h 30px / btn_pad 0 12px / btn_fs 12px / r_btn 18px / r_inp 2px / r_card 4px / inp_h 30px / nav_h 53px / tab_h 48px / gap 12px / card_pad 12px）—— 按钮与输入框、圆角取自官方 CSS；**nav_h 取播放条 53px 而非顶栏 70px（预览页导航条为单行结构，取播放条高度更贴近播放器优先气质），tab_h 48px 与 gap 12px / card_pad 12px / inp_h 30px 为推荐值，需人工复核。** 来源：https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css

### 来源

- https://music.163.com/
- https://s2.music.126.net/web/s/core_155302b52fd84a92cce304f514058e35.css
- https://s2.music.126.net/web/s/pt_frame_f89377a5f12b7254f05d0e3153c08b0a.css
