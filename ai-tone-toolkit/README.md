# AI 味判据工具集 · AI Tone Evidence Toolkit · ai-tone-toolkit

Turn "this draft sounds AI-ish" into a countable, appealable list of cues: flags tri-part parallelism, dash stacking, vague attribution, promotional adjectives, abstract-noun stacking and filler endings with exact positions, plus a rebuttal note the author can use. **Flags evidence only — never labels authorship, never rewrites, never gives an AI score.**

把「这本稿子有 AI 味」拆成可数、可反驳的判据清单：逐句标出三段式排比、破折号堆叠、模糊归因、宣传性形容词、抽象名词堆砌、空泛结尾等命中片段与字位，附作者可申诉理由。**只标证据，不判归属、不改原文、不给 AI 率。**

## Skills · 包含技能

| Skill 技能 | Version 版本 | What it does 用途 |
|---|---|---|
| `ai-tone-cues` | 1.0.1 | Base annotator: sentence-by-sentence cues + appealable list · 基础标注：逐句给可数判据 + 可申诉清单 |
| `ai-tone-evidence-annotator` | 1.2.0 | Above plus a de-AI verification mode (compare before/after, catch cosmetic rephrasing and lost real data; `--lang en` output) · 上述能力 + 去味效果复验（比对清理前后、抓换皮与误删真数据；支持英文 `--lang en`） |

## Who it is for · 给谁用

Reviewers who need checkable evidence, authors who want to appeal a flag line by line, editors who want to see the cues before rewriting — all three want the same thing: to see the evidence, not accept a verdict.

审稿人要复核「凭什么判有 AI 味」、投稿作者要逐条申诉、编辑在去 AI 味前先看清判据——三者要的都是同一件事：看见证据，而不是接受判决。

## Red lines · 红线

- Flag cues and positions only — **never judge whether text is AI-generated, never give an AI score**. · 只标判据与位置，**不判是否 AI 生成、不给 AI 率**。
- **Never rewrite the text**; whether to edit is the author's call. · **不改原文**，改不改由作者决定。
- A cue hit is a discussion point, not a verdict; the verification mode compares sets, not sentence alignment. · 判据命中只是可讨论证据，不是结论；复验只做集合级比对，不做逐句对齐。

## Install · 安装

WorkBuddy 插件市场：插件 → + → 市场源填 `creekstone-studio/workbuddy-marketplace`，一次拿到全部技能。

Standalone skills.sh repos (same content · 独立仓库，同样内容，供 `npx skills add`):

```bash
npx skills add creekstone-studio/ai-tone-cues
npx skills add creekstone-studio/ai-tone-evidence-annotator
```

## Source · 来源

技能内容来自 [creekstone-studio/ai-tone-cues](https://github.com/creekstone-studio/ai-tone-cues) 与 [creekstone-studio/ai-tone-evidence-annotator](https://github.com/creekstone-studio/ai-tone-evidence-annotator)，按 WorkBuddy 插件规范重新打包。

## License · 许可

MIT

<!-- HOOKS:START -->
## Hooks · 出厂钩子（自动生成 · `marketplace_tool.py sync` 维护，块内勿手改）

### Find by search · 搜什么找到我

| Skill 技能 | What users say 用户会搜的说法 | Install 怎么装 |
|---|---|---|
| **AI味判据标注器** `ai-tone-cues` | AI味检测 / 文章判据 / 审稿复核 / 去AI味前先看清判据 / 可申诉清单 / tone evidence / AI writing cues | WorkBuddy 插件市场导入 `creekstone-studio/workbuddy-marketplace` |
| **AI味判据标注器** `ai-tone-evidence-annotator` | AI味检测 / 文章判据 / 审稿复核 / 去AI味前先看清判据 / 去AI味效果复验 / 可申诉清单 / tone evidence / AI writing cues | WorkBuddy 插件市场导入 `creekstone-studio/workbuddy-marketplace` |

### Real output · 真实输出（实跑摘录）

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

### More from the matrix · 同系列其他 skill（矩阵内交叉）

- **报关员·进口单证串抄核对单** `customs-broker-doc-crosscheck` — For customs brokers: cross-checks fields across contract, invoice, packing list, B/L and COO, flags cross-document typos and copy-over errors, marks review points without making the release decision.<br>给报关员用的进口单证交叉核对表，把五类单证的同一字段并排比对，揪出抄错与串单，只标疑点给定位，不放行。 ｜ 搜 Search: 审单、单证核对、发票和合同对不上、装箱单和提单数量不一致
<!-- HOOKS:END -->
