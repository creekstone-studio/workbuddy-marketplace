# Ai Tone Toolkit

[TODO: 插件用途、包含的技能 / 连接器 / 命令行工具，以及首次使用时需要的授权。]

<!-- HOOKS:START -->
## 出厂钩子（自动生成 · `marketplace_tool.py sync` 维护，块内勿手改）

### 搜什么找到我

| 技能 | 用户会搜的说法 | 怎么装 |
|---|---|---|
| **AI味判据标注器** `ai-tone-cues` | AI味检测 / 文章判据 / 审稿复核 / 去AI味前先看清判据 / 可申诉清单 / tone evidence / AI writing cues | WorkBuddy 插件市场导入 `creekstone-studio/workbuddy-marketplace` |
| **AI味判据标注器** `ai-tone-evidence-annotator` | AI味检测 / 文章判据 / 审稿复核 / 去AI味前先看清判据 / 去AI味效果复验 / 可申诉清单 / tone evidence / AI writing cues | WorkBuddy 插件市场导入 `creekstone-studio/workbuddy-marketplace` |

### 真实输出（实跑摘录）

#### AI味判据标注器 · `ai-tone-cues`

```text
# AI 味判据 · 可申诉清单

本清单只列可数的表层判据及其命中位置，不判定文字是否由 AI 生成，也不给出「AI 率」。判据命中不等于结论——作者可逐条反驳，审稿人须自行复核。

命中汇总：宣传性形容词 2 条 / 模糊归因 1 条 / 空泛结尾 1 条，合计 4 条。

## 1. [模糊归因] A1 第 1 行 · 第 0 字

- 命中片段：`研究表明`
- 原句：研究表明，这一革命性方案赋能行业生态，实现了跨越式发展。综上所述，具有重要意义。
- 作者可申诉：补上具体研究标题与发布方即可申诉；没有主体确实应改

## 2. [宣传性形容词] A1 第 1 行 · 第 7 字

- 命中片段：`革命性`
- 原句：研究表明，这一革命性方案赋能行业生态，实现了跨越式发展。综上所述，具有重要意义。
- 作者可申诉：行业术语或真实评价不算 AI 味；请给出依据或换中性表述

## 3. [宣传性形容词] A1 第 1 行 · 第 12 字

- 命中片段：`赋能`
- 原句：研究表明，这一革命性方案赋能行业生态，实现了跨越式发展。综上所述，具有重要意义。
- 作者可申诉：行业术语或真实评价不算 AI 味；请给出依据或换中性表述

## 4. [空泛结尾] A1 第 1 行 · 第 28 字

…（节选，完整输出见该 skill 的 showcase.md）
```

#### AI味判据标注器 · `ai-tone-evidence-annotator`

```text
# AI 味判据 · 可申诉清单

本清单只列可数的表层判据及其命中位置，不判定文字是否由 AI 生成，也不给出「AI 率」。判据命中不等于结论——作者可逐条反驳，审稿人须自行复核。
This list shows only countable surface cues and their positions. It never decides authorship and gives no AI probability. A cue hit is not a verdict — the author may appeal each item, and the reviewer must verify independently.

命中汇总：宣传性形容词 2 条 / 模糊归因 1 条 / 空泛结尾 1 条，合计 4 条。

## 1. [模糊归因] A1 第 1 行 · 第 1 字

- 命中片段：`研究表明`
- 原句：研究表明，这一革命性方案赋能行业生态，实现了跨越式发展。综上所述，具有重要意义。
- 作者可申诉：补上具体研究标题与发布方即可申诉；没有主体确实应改

## 2. [宣传性形容词] A1 第 1 行 · 第 8 字

- 命中片段：`革命性`
- 原句：研究表明，这一革命性方案赋能行业生态，实现了跨越式发展。综上所述，具有重要意义。
- 作者可申诉：行业术语或真实评价不算 AI 味；请给出依据或换中性表述

## 3. [宣传性形容词] A1 第 1 行 · 第 13 字

- 命中片段：`赋能`
- 原句：研究表明，这一革命性方案赋能行业生态，实现了跨越式发展。综上所述，具有重要意义。
- 作者可申诉：行业术语或真实评价不算 AI 味；请给出依据或换中性表述

## 4. [空泛结尾] A1 第 1 行 · 第 29 字
…（节选，完整输出见该 skill 的 showcase.md）
```

### 同系列其他 skill（矩阵内交叉）

- **报关员·进口单证串抄核对单** `customs-broker-doc-crosscheck`（插件 `trade-doc-crosscheck-toolkit`）— 给报关员用的进口单证交叉核对表，把五类单证的同一字段并排比对，揪出抄错与串单，只标疑点给定位，不放行。 ｜ 搜：审单、单证核对、发票和合同对不上、装箱单和提单数量不一致
<!-- HOOKS:END -->
