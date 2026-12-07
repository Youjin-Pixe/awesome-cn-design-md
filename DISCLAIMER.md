# DISCLAIMER / 免责声明

本仓库是对中文互联网产品公开设计语言的研究整理，与文中提及的任何品牌
及其所有者无关联、未获其授权或背书。

## 设计 token 的性质

文中出现的色值、字号、圆角、间距、阴影等设计 token，取自各品牌公开发布的
官方开源组件库、官方设计规范文档，或其官方网站生产环境的 CSS。

- 这些数值本身不受著作权保护，可以自由使用。
- 但它们**不构成对任何品牌视觉标识的使用许可**。

## 品牌标识

各品牌的名称、字标（wordmark）、logo、图形标识均为其各自所有者的注册商标
或未注册标识。

- 本仓库**不收录、不生成、不建议生成**这些标识。
- 需要 logo 占位时，请使用带「LOGO」字样的中性色块，由使用者自行放入已获授权的资产。
- `docs/assets/before-after.gif` 与各 `preview.html` 中的页面均为代码绘制的示意界面，
  不含任何品牌的真实截图或标识。

## 使用风险

使用本仓库的 DESIGN.md 生成的界面，其视觉相似性可能触及他人权益。使用者
自行承担由此产生的全部法律与商业风险。

## 数值准确性

- **已核实**：取自官方开源组件库的 token 文件、官方设计规范文档，或品牌官网生产环境的 CSS，
  每条都带来源 URL。
- **需人工复核**：官方未公开的数值，未经官方来源证实，可能不准确，**请勿直接用于生产**。
  各 `DESIGN.md` 第 9 章末尾列有完整的「需人工复核项」清单与来源。

本仓库的校验脚本 `scripts/check.py` 只校验结构完整性（九章齐全、三文件齐全、
无未完成标记、hex 格式合法、Collection 与目录一致），**不校验数值真伪**。

---

Design tokens are facts about publicly observable interfaces and are not
protectable; brand names, wordmarks and logos are. This repository documents
the former and deliberately omits the latter.
