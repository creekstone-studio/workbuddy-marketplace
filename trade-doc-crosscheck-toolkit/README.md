# 进口单证交叉核对工具集 · Import Document Crosscheck Toolkit · trade-doc-crosscheck-toolkit

A desktop self-check for customs brokers and document clerks. Compares the **already-extracted field table** across the contract, invoice, packing list, bill of lading and certificate of origin; deterministic rules surface typos and copy-over errors with source locations for a supervisor's manual review.

给报关员 / 单证员用的桌面自查工具。把合同、发票、装箱单、提单、原产地证里**已经提取出来的字段表**并排比对，用确定性规则找出抄错与串单，输出带原文定位的疑点清单，交主管人工复核。

## Skills · 包含技能

| Skill 技能 | Version 版本 | What it does 用途 |
|---|---|---|
| `customs-broker-doc-crosscheck` | 1.0.2 | Same-field numeric consistency, 10/100/1000× magnitude slips, cross-document copy-overs, missing required fields · 同字段数值口径核对、10/100/1000 倍数量级抄错、跨票串抄、必填字段缺失 |

## Red lines · 红线

- Takes pasted field tables (TSV/CSV) only — **no OCR, no PDF originals**. · 只吃已粘贴的字段表（TSV/CSV），**不做 OCR、不读 PDF 原件**。
- Flags suspicion and location only — **no "release / reject" verdict**. · 只标疑点和定位，**不下「准予放行 / 拒绝报关」结论**。
- No HS classification, no customs-value assessment, no licence validity check. · 不做 HS 归类、完税价格审定、许可证有效性判断。
- Customs and regulators are not users; the report goes to the customs supervisor / reviewer. · 海关及外部监管机构不是本工具的使用者；结果接收方是报关主管 / 复核同事。

## Usage · 用法

One field value per row · 字段表每行一个字段值：

```
Document<TAB>Field<TAB>Value<TAB>Source
合同<TAB>金额<TAB>100000<TAB>合同第3页
发票<TAB>金额<TAB>10000<TAB>发票金额栏
装箱单<TAB>金额<TAB>9999<TAB>装箱单合计
```

Example · 疑点示例：倍率对 `100000 / 10000` 报「单位倍数抄错」，第三个值 `9999` 单独报「未被倍率对覆盖的取值」——三值场景不会静默丢值。

Self-test · 自检：`python3 skills/customs-broker-doc-crosscheck/scripts/crosscheck.py --self-test`（7/7 PASS）。

## Source · 来源

对应 idea `SI-20261217-002 · 进口单证串抄核对单`，按 WorkBuddy 插件规范打包，仅在本市场分发（no standalone repo · 无独立仓库）。

## License · 许可

MIT

<!-- HOOKS:START -->
## Hooks · 出厂钩子（自动生成 · `marketplace_tool.py sync` 维护，块内勿手改）

### Find by search · 搜什么找到我

| Skill 技能 | What users say 用户会搜的说法 | Install 怎么装 |
|---|---|---|
| **报关员·进口单证串抄核对单** `customs-broker-doc-crosscheck` | 审单 / 单证核对 / 发票和合同对不上 / 装箱单和提单数量不一致 / 怀疑串单抄错 | WorkBuddy 插件市场导入 `creekstone-studio/workbuddy-marketplace` |

### Real output · 真实输出（实跑摘录）

#### 报关员·进口单证串抄核对单 · `customs-broker-doc-crosscheck`

```text
## 核对结果（共 3 条疑点，均为待人工复核，非放行结论）

| 优先级 | 类型 | 字段 | 疑点 | 来源定位 |
|---|---|---|---|---|
| 高 | 单位倍数抄错 | 金额 | 100000 vs 10000（相差 10 倍，疑似数量级抄错） | 合同第3页；发票金额栏 |
| 中 | 数值口径不一致 | 金额 | 未被倍率对覆盖的取值：9999 | 装箱单合计 |
| 提示 | 必填字段缺失 | 毛重、净重、合同号 | 以下字段在任何单证中都未出现：毛重、净重、合同号 | — |

> 本表只标疑点、给定位，不判断哪个值正确，不下放行结论。
```

### More from the matrix · 同系列其他 skill（矩阵内交叉）

- **AI味判据标注器** `ai-tone-cues` — Annotate countable surface cues behind an "AI-sounding" verdict (three-part parallelism, dash density, vague attribution, promotional words, abstract-noun stacking, filler endings) with exact snippets and positions. Fl…<br>逐句标出「凭什么判有 AI 味」的可数判据（三段式、破折号密度、模糊归因、宣传词、抽象名词堆砌、空泛结尾），附原句与命中位置，输出可申诉清单。只标不改，不判是否 AI 生成。 ｜ 搜 Search: AI味检测、文章判据、审稿复核、去AI味前先看清判据
- **AI味判据标注器** `ai-tone-evidence-annotator` — Annotate countable surface cues behind an "AI-sounding" verdict (three-part parallelism, dash density, vague attribution, promotional words, abstract-noun stacking, filler endings) with exact snippets and positions; al…<br>逐句标出「凭什么判有 AI 味」的可数判据（三段式、破折号密度、模糊归因、宣传词、抽象名词堆砌、空泛结尾），附原句与命中位置，输出可申诉清单；另可复验去味效果——比对清理前后判据变化、抓换皮与误删真数据。只标不改，不判是否 AI 生成。 ｜ 搜 Search: AI味检测、文章判据、审稿复核、去AI味前先看清判据
<!-- HOOKS:END -->
