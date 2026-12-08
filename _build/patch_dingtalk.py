# -*- coding: utf-8 -*-
"""为 dingtalk.json 追加深度扩展字段：html / frameworks / host_env / contrast_examples / dark_implementation。
只新增字段，不改原有字段。"""
import json
import pathlib

SPEC = pathlib.Path(r"D:\WorkBuddy\spaces\2026_11_20_18-55-34\awesome-cn-design-md\_build\specs\dingtalk.json")

HTML = {}

HTML["主按钮 Primary Button"] = """<div class="dtd-btn-group" role="group" aria-label="审批操作">
  <button type="button" class="dtd-btn dtd-btn-secondary" aria-label="暂存草稿">
    <span class="dtd-btn-label">暂存草稿</span>
  </button>
  <button type="button" class="dtd-btn dtd-btn-primary" aria-label="提交审批">
    <span class="dtd-btn-icon" aria-hidden="true">
      <i class="dtd-icon dtd-icon-Check_L_outlined"></i>
    </span>
    <span class="dtd-btn-label">提交审批</span>
  </button>
</div>

<!-- 加载态：aria-busy 告知读屏器，避免把「提交中」读成「提交」 -->
<button type="button" class="dtd-btn dtd-btn-primary is-loading"
        aria-busy="true" aria-disabled="true" aria-label="正在提交审批">
  <span class="dtd-btn-spinner" aria-hidden="true"></span>
  <span class="dtd-btn-label">正在提交…</span>
</button>

<!-- 禁用态：官方 .dtd-btn[disabled] 用 --common_overlay_area_color 背景 -->
<button type="button" class="dtd-btn dtd-btn-primary" disabled aria-disabled="true">
  <span class="dtd-btn-label">提交审批</span>
</button>"""

HTML["会话列表项 Chat List Item"] = """<ul class="dtm-list" role="listbox" aria-label="会话列表">
  <li class="dtm-list-item dtm-list-thumb-brief is-pinned"
      role="option" aria-selected="true" tabindex="0">
    <img class="dtm-list-item-img" src="avatar-01.png"
         width="40" height="40" alt="张伟的头像">
    <div class="dtm-list-item-main">
      <div class="dtm-list-item-title">
        <span class="dtm-list-item-name">张伟</span>
        <span class="dtm-list-item-tag" aria-label="已置顶">置顶</span>
      </div>
      <p class="dtm-list-item-brief">周三下午三点的评审改到四楼会议室</p>
    </div>
    <time class="dtm-list-item-time" datetime="2026-11-20T14:32">14:32</time>
  </li>

  <li class="dtm-list-item dtm-list-thumb" role="option" aria-selected="false" tabindex="-1">
    <img class="dtm-list-item-img" src="avatar-02.png"
         width="28" height="28" alt="李娜的头像">
    <div class="dtm-list-item-main">
      <div class="dtm-list-item-title">
        <span class="dtm-list-item-name">李娜</span>
      </div>
      <p class="dtm-list-item-brief">文件已经发到群里了</p>
    </div>
    <span class="dtm-list-item-badge" aria-label="3 条未读">3</span>
  </li>
</ul>"""

HTML["消息气泡 Message Bubble"] = """<section class="dtm-chat" aria-label="与张伟的会话">
  <ol class="dtm-chat-list" role="log" aria-live="polite" aria-relevant="additions">
    <li class="dtm-chat-row is-other">
      <img class="dtm-chat-avatar" src="avatar-01.png"
           width="32" height="32" alt="张伟的头像">
      <div class="dtm-chat-bubble is-other">
        <p class="dtm-chat-text">审批单我已经看过了，金额那栏需要补一下发票号。</p>
        <time class="dtm-chat-time" datetime="2026-11-20T14:30">14:30</time>
      </div>
    </li>

    <li class="dtm-chat-row is-self">
      <div class="dtm-chat-bubble is-self" role="status">
        <p class="dtm-chat-text">好的，我现在补进去。</p>
        <span class="dtm-chat-state" aria-label="已读">已读</span>
      </div>
    </li>

    <li class="dtm-chat-row is-announce">
      <div class="dtm-chat-bubble is-announce" role="note" aria-label="群公告">
        <p class="dtm-chat-text">本周五下午全员安全培训，请提前十分钟入场。</p>
      </div>
    </li>
  </ol>
</section>"""

HTML["卡片容器 Card"] = """<!-- 官方 JSON 卡片规范第一条：除非内容需要，不要给最外层卡片设背景 -->
<section class="dtd-card is-flat" aria-labelledby="card-title-01">
  <header class="dtd-card-header">
    <h2 id="card-title-01" class="dtd-card-title">报销进度</h2>
    <span class="dtd-card-extra">更新于 14:32</span>
  </header>

  <div class="dtd-card-body">
    <dl class="dtd-card-facts">
      <div class="dtd-card-fact">
        <dt class="dtd-card-fact-key">申请人</dt>
        <dd class="dtd-card-fact-val">张伟</dd>
      </div>
      <div class="dtd-card-fact">
        <dt class="dtd-card-fact-key">金额</dt>
        <dd class="dtd-card-fact-val">¥ 1,280.00</dd>
      </div>
    </dl>
  </div>

  <footer class="dtd-card-footer">
    <button type="button" class="dtd-btn dtd-btn-secondary">查看详情</button>
    <button type="button" class="dtd-btn dtd-btn-primary">催办</button>
  </footer>
</section>"""

HTML["输入框 Input"] = """<div class="dtd-field">
  <label class="dtd-field-label" for="invoice-no">发票号</label>
  <input
    id="invoice-no"
    class="dtd-input"
    type="text"
    name="invoiceNo"
    autocomplete="off"
    placeholder="请输入 8 位发票号"
    aria-describedby="invoice-no-help"
    aria-invalid="false"
    aria-required="true"
  >
  <p id="invoice-no-help" class="dtd-field-help">发票号可在报销单附件第一页找到。</p>
</div>

<div class="dtd-field is-error">
  <label class="dtd-field-label" for="invoice-no-err">发票号</label>
  <input
    id="invoice-no-err"
    class="dtd-input is-error"
    type="text"
    value="1234"
    aria-invalid="true"
    aria-describedby="invoice-no-err-msg"
  >
  <p id="invoice-no-err-msg" class="dtd-field-error" role="alert">
    发票号应为 8 位数字，当前为 4 位。
  </p>
</div>"""

HTML["Tab 标签页 Tab"] = """<nav class="dtm-tabs" aria-label="工作台导航">
  <div class="dtm-tabs-inner" role="tablist" aria-orientation="horizontal">
    <button type="button" class="dtm-tab is-active"
            role="tab" id="tab-msg" aria-selected="true" aria-controls="panel-msg">
      <span class="dtm-tab-ico" aria-hidden="true"></span>
      <span class="dtm-tab-label">消息</span>
    </button>
    <button type="button" class="dtm-tab"
            role="tab" id="tab-doc" aria-selected="false" aria-controls="panel-doc" tabindex="-1">
      <span class="dtm-tab-ico" aria-hidden="true"></span>
      <span class="dtm-tab-label">文档</span>
    </button>
    <button type="button" class="dtm-tab"
            role="tab" id="tab-work" aria-selected="false" aria-controls="panel-work" tabindex="-1"
            disabled aria-disabled="true">
      <span class="dtm-tab-ico" aria-hidden="true"></span>
      <span class="dtm-tab-label">工作台</span>
    </button>
  </div>
</nav>

<section id="panel-msg" class="dtm-tab-panel" role="tabpanel" aria-labelledby="tab-msg">
  <p class="dtm-tab-panel-text">你有 3 条未读消息。</p>
</section>"""


FW = {}

FW["主按钮 Primary Button"] = [
    {
        "name": "React",
        "lang": "jsx",
        "code": """// DtdButton —— 钉钉桌面端按钮，样式全部走 dingtalk-x 主题 token
export default function DtdButton({
  label = '提交审批',
  variant = 'primary',      // primary | secondary
  size = 'm',               // sm | m | lg
  disabled = false,
  loading = false,
  onClick,
  ...rest
}) {
  const cls = ['dtd-btn', `dtd-btn-${variant}`, `dtd-btn-${size}`];
  if (loading) cls.push('is-loading');

  return (
    <button
      type="button"
      className={cls.join(' ')}
      disabled={disabled || loading}
      aria-busy={loading || undefined}
      aria-disabled={disabled || loading || undefined}
      onClick={loading ? undefined : onClick}
      {...rest}
    >
      {loading && <span className="dtd-btn-spinner" aria-hidden="true" />}
      <span className="dtd-btn-label">{loading ? '正在提交…' : label}</span>
    </button>
  );
}

/* styles.css —— 不写死 hex，端上由 index.css / pc.css 注入 */
.dtd-btn{
  padding:7px 16px;
  font-size:var(--common_action_text_style__font-size,14px);
  line-height:var(--common_action_text_style__line-height,20px);
  border-radius:var(--common_border_radius_l);
  border:1px solid transparent;
  display:inline-flex;align-items:center;justify-content:center;cursor:pointer;
}
.dtd-btn-primary{background:var(--theme_primary1_color);color:var(--common_fg_color,#FFFFFF)}
.dtd-btn-primary:hover{background:var(--theme_primary_hover_color)}
.dtd-btn-primary:active{background:var(--theme_primary_press_color)}
.dtd-btn[disabled]{color:var(--common_level4_base_color);
  background:var(--common_overlay_area_color);cursor:not-allowed}
.dtd-btn-spinner{width:14px;height:14px;margin-right:6px;border-radius:50%;
  border:2px solid currentColor;border-top-color:transparent}""",
    },
    {
        "name": "Vue 3",
        "lang": "vue",
        "code": """<!-- DtdButton.vue —— 钉钉桌面端按钮 -->
<script setup>
const props = withDefaults(defineProps({
  label: { type: String, default: '提交审批' },
  variant: { type: String, default: 'primary' },   // primary | secondary
  size: { type: String, default: 'm' },            // sm | m | lg
  disabled: { type: Boolean, default: false },
  loading: { type: Boolean, default: false }
}), {})

const emit = defineEmits(['click'])

function onClick (ev) {
  if (props.disabled || props.loading) return
  emit('click', ev)
}
</script>

<template>
  <button
    type="button"
    :class="['dtd-btn', `dtd-btn-${variant}`, `dtd-btn-${size}`, { 'is-loading': loading }]"
    :disabled="disabled || loading"
    :aria-busy="loading || undefined"
    :aria-disabled="disabled || loading || undefined"
    @click="onClick"
  >
    <span v-if="loading" class="dtd-btn-spinner" aria-hidden="true"></span>
    <span class="dtd-btn-label">{{ loading ? '正在提交…' : label }}</span>
  </button>
</template>

<style scoped>
.dtd-btn{
  padding:7px 16px;
  font-size:var(--common_action_text_style__font-size,14px);
  line-height:var(--common_action_text_style__line-height,20px);
  border-radius:var(--common_border_radius_l);
  border:1px solid transparent;
  display:inline-flex;align-items:center;justify-content:center;cursor:pointer;
}
.dtd-btn-primary{background:var(--theme_primary1_color);color:var(--common_fg_color,#FFFFFF)}
.dtd-btn-primary:hover{background:var(--theme_primary_hover_color)}
.dtd-btn-primary:active{background:var(--theme_primary_press_color)}
.dtd-btn[disabled]{color:var(--common_level4_base_color);
  background:var(--common_overlay_area_color);cursor:not-allowed}
</style>""",
    },
]

FW["输入框 Input"] = [
    {
        "name": "React",
        "lang": "jsx",
        "code": """// DtdInput —— 钉钉桌面端输入框，官方 .dtd-input 高度 32px / 圆角 8px
export default function DtdInput({
  id = 'invoice-no',
  label = '发票号',
  value = '',
  placeholder = '请输入 8 位发票号',
  help = '发票号可在报销单附件第一页找到。',
  error = '',
  disabled = false,
  loading = false,
  onChange,
  ...rest
}) {
  const helpId = `${id}-help`;
  const errId = `${id}-err`;
  const describedBy = error ? `${errId} ${helpId}` : helpId;

  return (
    <div className={['dtd-field', error ? 'is-error' : ''].join(' ')}>
      <label className="dtd-field-label" htmlFor={id}>{label}</label>
      <input
        id={id}
        className={['dtd-input', error ? 'is-error' : ''].join(' ')}
        value={value}
        placeholder={placeholder}
        disabled={disabled || loading}
        aria-invalid={Boolean(error)}
        aria-required="true"
        aria-busy={loading || undefined}
        aria-describedby={describedBy}
        onChange={onChange}
        {...rest}
      />
      {error && <p id={errId} className="dtd-field-error" role="alert">{error}</p>}
      <p id={helpId} className="dtd-field-help">{help}</p>
    </div>
  );
}

/* styles.css —— error 态官方只改描边，不改背景 */
.dtd-input{
  width:100%;height:32px;padding:4px 11px;
  border-radius:var(--common_border_radius_l);
  border:1px solid var(--common_line_hard_color);
  background:var(--common_bg_z1_color);
  color:var(--common_level1_base_color);
  font-size:var(--common_body_text_style__font-size,14px);
}
.dtd-input:focus{border-color:var(--theme_primary_hover_color);outline:0}
.dtd-input.is-error{border-color:var(--common_red1_color)}
.dtd-input.is-error:focus{border-color:var(--common_red1_hover_color)}""",
    },
    {
        "name": "Vue 3",
        "lang": "vue",
        "code": """<!-- DtdInput.vue —— 钉钉桌面端输入框 -->
<script setup>
import { computed } from 'vue'

const props = withDefaults(defineProps({
  id: { type: String, default: 'invoice-no' },
  label: { type: String, default: '发票号' },
  modelValue: { type: String, default: '' },
  placeholder: { type: String, default: '请输入 8 位发票号' },
  help: { type: String, default: '发票号可在报销单附件第一页找到。' },
  error: { type: String, default: '' },
  disabled: { type: Boolean, default: false },
  loading: { type: Boolean, default: false }
}), {})

const emit = defineEmits(['update:modelValue'])
const helpId = computed(() => `${props.id}-help`)
const errId = computed(() => `${props.id}-err`)
const describedBy = computed(() =>
  props.error ? `${errId.value} ${helpId.value}` : helpId.value)
</script>

<template>
  <div :class="['dtd-field', { 'is-error': error }]">
    <label class="dtd-field-label" :for="id">{{ label }}</label>
    <input
      :id="id"
      :class="['dtd-input', { 'is-error': error }]"
      :value="modelValue"
      :placeholder="placeholder"
      :disabled="disabled || loading"
      :aria-invalid="Boolean(error)"
      aria-required="true"
      :aria-busy="loading || undefined"
      :aria-describedby="describedBy"
      @input="emit('update:modelValue', $event.target.value)"
    >
    <p v-if="error" :id="errId" class="dtd-field-error" role="alert">{{ error }}</p>
    <p :id="helpId" class="dtd-field-help">{{ help }}</p>
  </div>
</template>

<style scoped>
.dtd-input{
  width:100%;height:32px;padding:4px 11px;
  border-radius:var(--common_border_radius_l);
  border:1px solid var(--common_line_hard_color);
  background:var(--common_bg_z1_color);
  color:var(--common_level1_base_color);
}
.dtd-input:focus{border-color:var(--theme_primary_hover_color);outline:0}
.dtd-input.is-error{border-color:var(--common_red1_color)}
</style>""",
    },
]

FW["卡片容器 Card"] = [
    {
        "name": "React",
        "lang": "jsx",
        "code": """// DtdCard —— 钉钉卡片：默认不设背景，靠投影与内容分区
export default function DtdCard({
  title = '报销进度',
  extra = '更新于 14:32',
  elevation = 's',           // flat | s | m | l
  disabled = false,
  loading = false,
  children,
  actions
}) {
  const cls = ['dtd-card', `is-${elevation}`];
  if (loading) cls.push('is-loading');
  if (disabled) cls.push('is-disabled');

  return (
    <section className={cls.join(' ')} aria-busy={loading || undefined}>
      <header className="dtd-card-header">
        <h2 className="dtd-card-title">{title}</h2>
        <span className="dtd-card-extra">{extra}</span>
      </header>
      <div className="dtd-card-body" aria-hidden={loading || undefined}>
        {loading ? <p className="dtd-card-skeleton">正在生成卡片内容…</p> : children}
      </div>
      {actions && <footer className="dtd-card-footer">{actions}</footer>}
    </section>
  );
}

/* styles.css —— 三档投影官方值，X 偏移恒为 0px */
.dtd-card{border-radius:var(--common_border_radius_xl);
  border:1px solid var(--common_line_light_color);padding:16px}
.dtd-card.is-flat{background:transparent;border-color:transparent}
.dtd-card.is-s{background:var(--common_bg_z1_color);
  box-shadow:var(--common_box_shadow_s)}
.dtd-card.is-m{background:var(--common_bg_z1_color);
  box-shadow:var(--common_box_shadow_m)}
.dtd-card.is-l{background:var(--common_bg_z1_color);
  box-shadow:var(--common_box_shadow_l)}
.dtd-card.is-disabled{color:var(--common_level4_base_color);pointer-events:none}""",
    },
    {
        "name": "Vue 3",
        "lang": "vue",
        "code": """<!-- DtdCard.vue —— 钉钉卡片 -->
<script setup>
withDefaults(defineProps({
  title: { type: String, default: '报销进度' },
  extra: { type: String, default: '更新于 14:32' },
  elevation: { type: String, default: 's' },   // flat | s | m | l
  disabled: { type: Boolean, default: false },
  loading: { type: Boolean, default: false }
}), {})
</script>

<template>
  <section
    :class="['dtd-card', `is-${elevation}`, { 'is-loading': loading, 'is-disabled': disabled }]"
    :aria-busy="loading || undefined"
  >
    <header class="dtd-card-header">
      <h2 class="dtd-card-title">{{ title }}</h2>
      <span class="dtd-card-extra">{{ extra }}</span>
    </header>

    <div class="dtd-card-body" :aria-hidden="loading || undefined">
      <p v-if="loading" class="dtd-card-skeleton">正在生成卡片内容…</p>
      <slot v-else />
    </div>

    <footer v-if="$slots.actions" class="dtd-card-footer">
      <slot name="actions" />
    </footer>
  </section>
</template>

<style scoped>
.dtd-card{border-radius:var(--common_border_radius_xl);
  border:1px solid var(--common_line_light_color);padding:16px}
.dtd-card.is-flat{background:transparent;border-color:transparent}
.dtd-card.is-s{background:var(--common_bg_z1_color);box-shadow:var(--common_box_shadow_s)}
.dtd-card.is-m{background:var(--common_bg_z1_color);box-shadow:var(--common_box_shadow_m)}
.dtd-card.is-l{background:var(--common_bg_z1_color);box-shadow:var(--common_box_shadow_l)}
.dtd-card.is-disabled{color:var(--common_level4_base_color);pointer-events:none}
</style>""",
    },
]


HOST_ENV = {
    "intro": "钉钉的宿主有两条线：移动端走钉钉小程序与 dtm- 组件体系，桌面端走 WebView 与 dtd- 组件体系。两者的主题文件不同（index.css / pc.css），且钉钉不用 @media 断点区分平台，而是用 :root[data-dingtalk-platform=\"pc\"] 属性选择器做 token 覆盖。下表所有数值均取自官方 dingtalk-design-mobile@3.0.2、dingtalk-design-desktop@3.0.0 与 dingtalk-x 主题文件；官方未公开的项标注「需人工复核」。",
    "blocks": [
        {
            "title": "钉钉小程序（dingtalk-design-mobile）",
            "note": "移动端组件类名以 dtm- 开头，与桌面端 dtd- 完全独立，不能跨端混用。以下数值取自官方 npm 包 dingtalk-design-mobile@3.0.2 的样式表。",
            "rows": [
                {"key": "--dtm-button-padding-middle", "value": "6px 16px", "desc": "移动端按钮 middle 档内边距（官方明文；small 4px 12px / large 10px 24px）"},
                {"key": "--dtm-button-line-height-middle", "value": "22px", "desc": "移动端按钮 middle 档行高（官方明文；small 20px / large 24px）"},
                {"key": "--dtm-button-border-radius", "value": "1000px", "desc": "移动端按钮默认全圆角（官方明文）——与桌面端 8px 差异极大"},
                {"key": ".dtm-list-item min-height", "value": "48px / 56px", "desc": "基础档 48px、带 thumb 档 56px（官方明文，同一文件两处）"},
                {"key": "--list-item-font-size", "value": "17px", "desc": "移动端列表项字号（官方明文；desktop 档为 14px）"},
                {"key": "--list-item-line-height", "value": "24px", "desc": "移动端列表项行高（官方明文；desktop 档为 20px）"},
                {"key": ".dtm-list-thumb img", "value": "28×28px", "desc": "基础 thumb 头像（官方明文）"},
                {"key": ".dtm-list-thumb-brief img", "value": "40×40px", "desc": "brief thumb 头像（官方明文）"},
                {"key": "--list-border-radius", "value": "20px", "desc": "列表容器圆角取 --common_border_radius_3xl（官方明文；desktop 档为 16px）"}
            ],
            "css": "/* 钉钉小程序端：全圆角按钮 + 17px 列表字号 */\n.dtm-button{\n  padding:var(--dtm-button-padding-middle);\n  line-height:var(--dtm-button-line-height-middle);\n  border-radius:var(--dtm-button-border-radius);   /* 1000px 全圆角 */\n}\n.dtm-list-item{\n  min-height:48px;\n  padding:var(--list-item-padding);                 /* 16px 16px 16px 0 */\n  font-size:var(--list-item-font-size);             /* 17px */\n  line-height:var(--list-item-line-height);         /* 24px */\n}\n.dtm-list-thumb-brief .dtm-list-item{min-height:56px;padding-left:16px}",
            "bullets": [
                "移动端按钮默认是全圆角 1000px，桌面端是 8px——跨端复用同一套样式会直接破坏品牌气质。",
                "移动端列表字号 17px、桌面端 14px，这是官方 --list-item-*-desktop 变量控制的跨端差异，不是推荐值。",
                "小程序端不要引用 dtd- 开头的类名，反之亦然。"
            ]
        },
        {
            "title": "桌面端 WebView（dingtalk-design-desktop）",
            "note": "桌面端组件类名以 dtd- 开头。以下数值取自官方 npm 包 dingtalk-design-desktop@3.0.0 的 es/button/style/index.css 与 es/input/style/index.css。",
            "rows": [
                {"key": ".dtd-btn padding", "value": "7px 16px", "desc": "官方硬编码 --padding-y 7px / --padding-x 16px，撑出约 34px 高度"},
                {"key": ".dtd-btn line-height", "value": "20px", "desc": "官方 --line-height:20px（lg 档 24px、sm 档由 4px 12px padding 撑出约 28px）"},
                {"key": ".dtd-btn[disabled] background", "value": "var(--common_overlay_area_color)", "desc": "官方明文；index.css 值为 rgba(132,139,153,0.1)"},
                {"key": ".dtd-input height", "value": "32px", "desc": "官方硬编码默认高度（lg 36px / sm 28px）"},
                {"key": ".dtd-input padding", "value": "4px 11px", "desc": "官方硬编码"},
                {"key": ".dtd-input border", "value": "1px solid var(--common_line_hard_color)", "desc": "官方明文；index.css 回退值 rgba(126,134,142,0.24)"},
                {"key": ".dtd-input border-radius", "value": "8px", "desc": "官方硬编码，等于 --common_border_radius_l"},
                {"key": ".dtd-input focus border-color", "value": "var(--theme_primary_hover_color)", "desc": "官方明文（回退值 #0075eb），不要写死主题主色"},
                {"key": ".dtd-input error border-color", "value": "var(--common_red1_color)", "desc": "官方明文（回退值 #ff5219）；error 只改描边，官方不改背景"}
            ],
            "css": "/* 桌面端 WebView：8px 圆角 + 32px 输入框 */\n.dtd-btn{\n  padding:var(--padding-y,7px) var(--padding-x,16px);\n  font-size:var(--font-size,14px);\n  line-height:var(--line-height,20px);\n  border-radius:var(--common_border_radius_l);        /* 8px */\n}\n.dtd-input{\n  height:32px;padding:4px 11px;border-radius:8px;\n  border:1px solid var(--common_line_hard_color, rgba(126,134,142,0.24));\n  font-size:14px;line-height:1.5715;\n}",
            "bullets": [
                "桌面端按钮高度不是固定值，由 padding 7px + line-height 20px 撑出约 34px；lg 约 40px、sm 约 28px。",
                "输入框 error 态官方只改描边，不改背景——不要自造 error 背景色。",
                "focus 用 --theme_primary_hover_color 而非 --theme_primary1_color，跨端主题才不会错。"
            ]
        },
        {
            "title": "分端主题：index.css（移动 / Web）与 pc.css（PC）",
            "note": "这是钉钉宿主最特殊的一点：同一套 token 名在两个主题文件里取值不同。官方 CDN 上共三份同源文件——index.css（默认 / 移动 Web）、pc.css（PC 端）、build/dingtalk-x/native/1646656944964/index.css（原生端）。PC 端相对 index.css 有 96 个 token 不同。",
            "rows": [
                {"key": "--theme_primary1_color", "value": "#005FFF / #007FFF", "desc": "index.css 为 #005FFF，pc.css 为 rgba(0,127,255,1) 即 #007FFF（官方一手）"},
                {"key": "--common_bg_color", "value": "#F2F2F6 / #EBEBEB", "desc": "index.css 为 #F2F2F6，pc.css 为 #EBEBEB（官方一手）"},
                {"key": "--common_level1_base_color", "value": "#181C1F / rgba(23,26,29,1)", "desc": "index.css 为 #181C1F，pc.css 为 rgba(23,26,29,1)（官方一手）"},
                {"key": "--common_level4_base_color", "value": "0.2 / 0.24", "desc": "index.css 透明度 0.2，pc.css 为 0.24（官方一手）"},
                {"key": "--common_line_hard_color", "value": "rgba(24,28,31,0.2) / rgba(126,134,142,0.24)", "desc": "index.css 与 pc.css 取值不同（官方一手）"},
                {"key": "--theme_danger1_color", "value": "#F2510C / rgba(255,82,25,1)", "desc": "index.css 为 #F2510C，pc.css 为 #FF5219（官方一手）"},
                {"key": "深色 --theme_primary1_color", "value": "#578DE8 / rgba(0,127,255,1)", "desc": "index.css 深色块为 #578DE8，pc.css 深色块为 #007FFF（官方一手）"},
                {"key": "深色 --common_bg_z1_color", "value": "#18191A / rgba(28,29,31,1)", "desc": "index.css 深色块为 #18191A，pc.css 为 #1C1D1F（官方一手）"},
                {"key": "字体族", "value": "需人工复核", "desc": "dingtalk-x 主题文件不含字体族 token；官网内联 CSS 只有 PingFang SC 三个声明，Windows 端回落栈官方未公开"}
            ],
            "css": "/* 官方用属性选择器而非媒体查询区分平台 */\n:root{\n  --theme_primary1_color:rgba(0,95,255,1);      /* index.css 移动 / Web */\n  --common_bg_color:#F2F2F6;\n}\n:root[data-dingtalk-platform=\"pc\"]{\n  --theme_primary1_color:rgba(0,127,255,1);     /* pc.css PC 端 */\n  --common_bg_color:#EBEBEB;\n}\n/* 主题色与深色由官方 entry.js 写入 data-dingtalk-theme */\n:root[data-dingtalk-theme=\"dark\"]{\n  --theme_primary1_color:rgba(87,141,232,1);    /* #578DE8 */\n  --common_bg_color:#111112;\n}",
            "bullets": [
                "entry.js 通过 dingtalk.platform.getCurrentTheme() 读客户端主题并写入 data-dingtalk-theme，同时按 UA 写入 data-dingtalk-platform——宿主主题不是网页自己决定的。",
                "任何写死的 hex 都会在 PC 端失配：#005FFF 在 pc.css 下不是主题主色。",
                "引用色值时必须注明取自哪个端的主题文件。"
            ]
        },
        {
            "title": "安全区与平台属性（safe-area / 平台标识）",
            "note": "钉钉小程序与 WebView 宿主会注入安全区内边距，底部 Tab 与吸底操作栏必须避开刘海与手势条。官方 dingtalk-x 主题文件与两个官方组件库均未声明安全区 token，以下写法为按宿主注入的 CSS 变量取值，具体数值需人工复核。",
            "rows": [
                {"key": "安全区 token", "value": "需人工复核", "desc": "官方 dingtalk-x 主题文件与两个官方组件库均未声明 env(safe-area-inset-*) 的 token 名与取值"},
                {"key": "底部安全区取值", "value": "env(safe-area-inset-bottom)", "desc": "写法为宿主标准环境变量；实际像素值由客户端注入，官方未公开，需人工复核"},
                {"key": "平台标识属性", "value": "data-dingtalk-platform", "desc": "官方 entry.js 按 UA 写入，取值包含 pc；移动 / Web 无该属性"},
                {"key": "主题标识属性", "value": "data-dingtalk-theme", "desc": "官方 entry.js 写入，取值包含 dark / white"},
                {"key": "视口单位", "value": "需人工复核", "desc": "钉钉小程序是否提供 rpx 或 vw 换算机制，官方文档本次未取得，需人工复核"}
            ],
            "css": "/* 吸底操作栏避开刘海与手势条（数值由宿主注入，需人工复核） */\n.dtm-bottom-bar{\n  padding-bottom:calc(12px + env(safe-area-inset-bottom, 0px));\n  padding-left:env(safe-area-inset-left, 0px);\n  padding-right:env(safe-area-inset-right, 0px);\n}\n/* 顶部导航栏避开状态栏 */\n.dtm-navbar{\n  padding-top:env(safe-area-inset-top, 0px);\n}",
            "bullets": [
                "env() 的第二个参数必须给 0px 回落，避免宿主未注入时整条声明失效。",
                "安全区数值随机型与客户端版本变化，禁止硬编码具体像素。",
                "官方安全区规范需人工复核——本次抓取范围内未见公开 token。"
            ]
        }
    ]
}


CONTRAST = {
    "intro": "以下四组正反例全部取自本 spec 的 Don't 清单，覆盖钉钉最容易踩的四个坑：两个蓝混用、文字灰阶写成实色、给最外层卡片设背景、把自己气泡做成主题蓝。每条 good / bad 都是可直接粘贴的真实 CSS。",
    "items": [
        {
            "title": "主题蓝：先确定场景，再选蓝",
            "note": "官方文件里同时存在 #007FFF（品牌标准蓝 / PC 端主题主色）与 #005FFF（移动与 Web 端主题主色），两者不是新旧版本关系。",
            "good": ".btn-primary{\n  background:var(--theme_primary1_color);\n  color:#FFFFFF;\n}\n.btn-primary:hover{background:var(--theme_primary_hover_color)}\n.btn-primary:active{background:var(--theme_primary_press_color)}",
            "bad": ".btn-primary{\n  background:#007FFF;              /* 移动端用品牌蓝 */\n  color:#FFFFFF;\n}\n.btn-primary:hover{background:#005FFF}  /* hover 换另一个蓝 */",
            "why": "钉钉的蓝由端决定：index.css（移动 / Web）的 --theme_primary1_color 是 #005FFF，pc.css 是 #007FFF。用 token 而非 hex，端上主题与深色块会自动切换；写死 hex 则会在 PC 端与深色模式同时失配，hover 还会在两个蓝之间跳变。"
        },
        {
            "title": "文字灰阶用透明度，不用实色灰",
            "note": "官方中性色全部是 #181C1F 的透明度：一级 #181C1F、二级 rgba(24,28,31,0.6)、三级 rgba(24,28,31,0.4)、禁用 rgba(24,28,31,0.2)。",
            "good": ".title{color:#181C1F}\n.sub{color:rgba(24,28,31,0.6)}\n.hint{color:rgba(24,28,31,0.4)}\n.disabled{color:rgba(24,28,31,0.2)}",
            "bad": ".title{color:#333333}\n.sub{color:#666666}\n.hint{color:#999999}\n.disabled{color:#CCCCCC}",
            "why": "实色灰只在纯白底上等价。叠在半透明容器、图片或深色主题上时，实色灰会与底色冲突；透明度方案在任何底色上都能保持同样的对比关系，切换深色时也只需把基色从 #181C1F 换成 #FFFFFF，比例完全复用。"
        },
        {
            "title": "最外层卡片不设背景",
            "note": "官方 JSON 卡片规范第一条设计原则：「除非内容需要，不要给最外层卡片设背景」。",
            "good": ".card{\n  border-radius:var(--common_border_radius_xl);\n  border:1px solid var(--common_line_light_color);\n  box-shadow:var(--common_box_shadow_s);\n}\n.card-region{\n  background:var(--common_bg_color);\n  border-radius:var(--common_border_radius_l);\n  padding:12px;\n}",
            "bad": ".card{\n  background:#FFFFFF;              /* 最外层被强设白底 */\n  border-radius:12px;\n  box-shadow:0px 8px 24px rgba(0,0,0,0.16);\n}",
            "why": "钉钉卡片嵌在客户端会话流与工作台里，最外层白底会与宿主背景打架，在深色模式下还会形成刺眼的纯白块。官方要求靠宿主背景 + 投影建立层级，把需要强调的区域用 .card-region 单独填色。"
        },
        {
            "title": "自己的消息气泡用浅蓝，不用主题蓝",
            "note": "官方自己气泡是 #C9E7FF（按压 #BFDDF5），对方气泡是 rgba(255,255,255,1)（按压 #E7E9EE）。",
            "good": ".bubble.is-self{background:#C9E7FF;color:#181C1F}\n.bubble.is-self:active{background:#BFDDF5}\n.bubble.is-other{background:rgba(255,255,255,1)}\n.bubble.is-other:active{background:#E7E9EE}",
            "bad": ".bubble.is-self{background:#005FFF;color:#FFFFFF}\n.bubble.is-self:active{background:#0052DB}",
            "why": "气泡是高频大块面。整屏主题蓝会让会话区变成色块墙，且白字压在 #005FFF 上长时间阅读易疲劳；官方用 #C9E7FF 浅蓝保持「自己发的」这一语义，同时让文字仍是 #181C1F，与全站一级文字一致。"
        }
    ]
}


DARK_IMPL = {
    "intro": "钉钉是本仓库中唯一公开完整深色主题 token 的品牌：官方 dingtalk-x 主题文件里有完整的 :root[data-dingtalk-theme=\"dark\"] 块。下面 CSS 里的深色值全部是官方一手值，非推导。唯一例外是投影两档的深色透明度——官方未在 dark 块声明深色专用 box-shadow，本例沿用官方深色遮罩 rgba(10,10,9,0.4) 推导，需人工复核。",
    "strategy": "三层：① 浅色写在 :root；② @media (prefers-color-scheme: dark) 提供系统级跟随；③ :root[data-theme=\"dark\"] 与 :root[data-theme=\"light\"] 做手动覆盖，并优先于媒体查询。钉钉宿主自身由 entry.js 写入 data-dingtalk-theme，业务方只需把 data-theme 桥接到该属性即可。",
    "css": """/* 1) 浅色 —— 官方 dingtalk-x/index.css :root 默认块 */
:root{
  --dt-level1:#181C1F;
  --dt-level2:rgba(24,28,31,0.6);
  --dt-level3:rgba(24,28,31,0.4);
  --dt-level4:rgba(24,28,31,0.2);
  --dt-bg:#F2F2F6;
  --dt-surface:#FFFFFF;
  --dt-dialog:#FAFAFA;
  --dt-elevated:#FFFFFF;
  --dt-tooltip:#4D4D4D;
  --dt-primary:#005FFF;
  --dt-primary-hover:#1F70FF;
  --dt-primary-press:#0052DB;
  --dt-primary-bg:#E6EFFF;
  --dt-line-light:rgba(24,28,31,0.102);
  --dt-line-hard:rgba(24,28,31,0.2);
  --dt-success:#00BB55;
  --dt-warning:#FD9100;
  --dt-danger:#F2510C;
  --dt-bubble-self:#C9E7FF;
  --dt-shadow-s:0px 1px 4px rgba(0,0,0,0.16);
  --dt-shadow-m:0px 8px 24px rgba(0,0,0,0.16);
}

/* 2) 系统级深色 —— 官方 :root[data-dingtalk-theme="dark"] 块一手值 */
@media (prefers-color-scheme: dark){
  :root{
    --dt-level1:#FFFFFF;
    --dt-level2:rgba(255,255,255,0.502);
    --dt-level3:rgba(255,255,255,0.4);
    --dt-level4:rgba(255,255,255,0.2);
    --dt-bg:#111112;
    --dt-surface:#18191A;
    --dt-dialog:#2C2D2E;
    --dt-elevated:#353638;
    --dt-tooltip:#3A3A3A;
    --dt-primary:#578DE8;
    --dt-primary-hover:#2E74EB;
    --dt-primary-press:#7BA5ED;
    --dt-primary-bg:#011840;
    --dt-line-light:rgba(255,255,255,0.0588);
    --dt-line-hard:rgba(255,255,255,0.0902);
    --dt-success:#22C869;
    --dt-warning:#E39D3E;
    --dt-danger:#EA671F;
    --dt-bubble-self:rgba(23,50,84,1);
    --dt-shadow-s:0px 1px 4px rgba(0,0,0,0.4);
    --dt-shadow-m:0px 12px 32px rgba(0,0,0,0.48);
  }
}

/* 3) 手动覆盖 —— 声明顺序在媒体查询之后，优先级更高 */
:root[data-theme="dark"]{
  --dt-level1:#FFFFFF;
  --dt-level2:rgba(255,255,255,0.502);
  --dt-level3:rgba(255,255,255,0.4);
  --dt-level4:rgba(255,255,255,0.2);
  --dt-bg:#111112;
  --dt-surface:#18191A;
  --dt-dialog:#2C2D2E;
  --dt-elevated:#353638;
  --dt-tooltip:#3A3A3A;
  --dt-primary:#578DE8;
  --dt-primary-hover:#2E74EB;
  --dt-primary-press:#7BA5ED;
  --dt-primary-bg:#011840;
  --dt-line-light:rgba(255,255,255,0.0588);
  --dt-line-hard:rgba(255,255,255,0.0902);
  --dt-success:#22C869;
  --dt-warning:#E39D3E;
  --dt-danger:#EA671F;
  --dt-bubble-self:rgba(23,50,84,1);
  --dt-shadow-s:0px 1px 4px rgba(0,0,0,0.4);
  --dt-shadow-m:0px 12px 32px rgba(0,0,0,0.48);
}
:root[data-theme="light"]{color-scheme:light}""",
    "bullets": [
        "深色值全部为官方一手值：取自 dingtalk-x/index.css 的 :root[data-dingtalk-theme=\"dark\"] 块，不是推导。",
        "官方深色块共 23 组配对，本例覆盖页面 / 容器 / 对话框 / 悬浮 / Tooltip / 三级文字 / 分割线 / 主色三档 / 主题背景 / 三个功能色 / 自己气泡。",
        "注意深色下主色是 #578DE8 而不是 #005FFF——直接复用浅色主色会让按钮在深底上刺眼。",
        "深色下分割线只有 5.88% / 9.02% 两档，比浅色的 10.2% / 20% 更弱，这是官方刻意压低的。",
        "深色投影 --dt-shadow-s / --dt-shadow-m 的透明度（0.4 / 0.48）为按官方深色遮罩 --color-overlay-page-mask rgba(10,10,9,0.4) 推导，官方未在 dark 块声明深色 box-shadow，需人工复核。",
        "PC 端深色块另有 98 个 token 与 index.css 不同（例如 --theme_primary1_color 为 #007FFF），PC 端深色需单独核对 pc.css，需人工复核。",
        "钉钉宿主由 entry.js 写入 data-dingtalk-theme；网页端建议用 data-theme 并在启动脚本里桥接，避免两套属性互相打架。"
    ]
}


def main():
    s = json.loads(SPEC.read_text(encoding="utf-8"))
    hit = 0
    for comp in s["components"]:
        t = comp["title"]
        if t in HTML:
            comp["html"] = HTML[t]
            hit += 1
        if t in FW:
            comp["frameworks"] = FW[t]
    s["host_env"] = HOST_ENV
    s["contrast_examples"] = CONTRAST
    s["dark_implementation"] = DARK_IMPL
    SPEC.write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")
    print("dingtalk: html=%d frameworks=%d blocks=%d contrast=%d dark_css_lines=%d" % (
        hit,
        sum(1 for c in s["components"] if c.get("frameworks")),
        len(HOST_ENV["blocks"]),
        len(CONTRAST["items"]),
        len(DARK_IMPL["css"].splitlines()),
    ))


if __name__ == "__main__":
    main()
