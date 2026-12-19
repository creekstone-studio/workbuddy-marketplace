# Creekstone Studio · WorkBuddy Plugin Marketplace · WorkBuddy 插件市场

Bilingual (English / 中文) · local-first, evidence-only skills — evidence, not verdicts.

一个 WorkBuddy 插件市场仓库。仓库根目录的 `.codebuddy-plugin/marketplace.json` 是市场索引，`ai-tone-toolkit/` 与 `trade-doc-crosscheck-toolkit/` 是市场里的插件。

## Install in WorkBuddy · 在 WorkBuddy 中导入

1. Open WorkBuddy → **Plugins** in the left sidebar · 打开 WorkBuddy，左侧点击 **插件**
2. Click **+** (Add marketplace) · 点击 **+**（添加市场）
3. Enter the marketplace source · 在「市场源」输入：

```
creekstone-studio/workbuddy-marketplace
```

4. Confirm and install the plugins you need — one install pulls in every skill under that plugin.
   确认后即可看到全部插件，按需安装；每个插件一次安装获得其下全部技能。

> Also accepts `git@github.com:creekstone-studio/workbuddy-marketplace.git`, `https://github.com/creekstone-studio/workbuddy-marketplace.zip`, or a local path.
> 界面同时支持上述 git / zip 形式与本地路径。

Online catalog · 在线目录（矩阵入口）：https://creekstone-studio.github.io/workbuddy-marketplace/

## Plugins · 包含的插件

### ai-tone-toolkit · AI 味判据工具集 · AI Tone Evidence Toolkit

Turns "this reads AI-ish" into a countable, appealable list of cues: flags tri-part parallelism, dash stacking, vague attribution, promotional adjectives, abstract-noun stacking and filler endings with exact positions, plus a rebuttal note for every hit. **Flags evidence only — never labels authorship, never rewrites, never gives an AI score.**

把「有 AI 味」拆成可数、可反驳的判据清单。逐句标出三段式排比、破折号堆叠、模糊归因、宣传性形容词、抽象名词堆砌、空泛结尾等命中片段与字位，附作者可申诉理由。**只标证据，不判归属、不改原文、不给 AI 率。**

Two skills included · 安装后包含两个技能：

| Skill 技能 | What it does 用途 |
|---|---|
| `ai-tone-cues` | Flag AI-tone cues sentence by sentence and output an appealable list · 对文本逐句标注 AI 味判据，输出可申诉清单 |
| `ai-tone-evidence-annotator` | Everything above plus a before/after de-AI check (catches cosmetic rephrasing and lost real data) · 上述能力 + 去味效果复验（比对前后、识别换皮与误删真数据） |

### trade-doc-crosscheck-toolkit · 进口单证交叉核对工具集 · Import Document Crosscheck Toolkit

Cross-checks fields already extracted from the contract, invoice, packing list, bill of lading and certificate of origin. Deterministic rules flag transposed digits and copy-over errors between documents, with source locations for human review.

把合同、发票、装箱单、提单、原产地证里已提取的同一字段并排比对，用确定性规则揪出数值抄错与跨票串抄，输出带原文定位的疑点清单交人工复核。

- `customs-broker-doc-crosscheck` v1.0.2 — same-field consistency, 10/100/1000× magnitude slips, cross-document copy-overs, missing required fields · 同字段口径、倍率抄错、跨票串抄、必填缺失
- Red lines · 红线：no OCR, no HS classification, no release verdict · 不做 OCR、不做 HS 归类、不下放行结论

## Layout · 结构

```
workbuddy-marketplace/
├── .codebuddy-plugin/marketplace.json     market index · 市场根索引
├── catalog.json                            skill index consumed by the online catalog · 矩阵索引
├── docs/index.html                         online catalog page (GitHub Pages) · 矩阵入口页
├── ai-tone-toolkit/
│   ├── .codebuddy-plugin/plugin.json
│   ├── ai.workbuddy/assets/icon.svg
│   └── skills/
│       ├── ai-tone-cues/
│       └── ai-tone-evidence-annotator/
└── trade-doc-crosscheck-toolkit/
    ├── .codebuddy-plugin/plugin.json
    └── skills/customs-broker-doc-crosscheck/
```

Adding a skill: drop it into the plugin's `skills/` folder and bump that plugin's `version` in `plugin.json`; adding a plugin: create the folder and register it in the root `marketplace.json` `plugins` array. Then run `marketplace_tool.py sync` (catalog + README blocks) and `site` (catalog page). Users get everything on plugin update.

新增技能：放进对应插件的 `skills/`，升该插件 `plugin.json` 的 `version`；新增插件：建目录后在根 `marketplace.json` 的 `plugins` 数组登记。再跑 `marketplace_tool.py sync` 重写目录块与各插件钩子、`site` 重生成 `docs/index.html`。用户更新插件即可全量拿到。

## Source · 来源

Skill content comes from [ai-tone-cues](https://github.com/creekstone-studio/ai-tone-cues) and [ai-tone-evidence-annotator](https://github.com/creekstone-studio/ai-tone-evidence-annotator), repackaged to the WorkBuddy plugin layout; the original skills.sh repos stay as they are. `customs-broker-doc-crosscheck` is distributed from this marketplace only.

技能内容来自 [ai-tone-cues](https://github.com/creekstone-studio/ai-tone-cues) 与 [ai-tone-evidence-annotator](https://github.com/creekstone-studio/ai-tone-evidence-annotator)，按 WorkBuddy 插件规范重新打包；原 skills.sh 仓库保持不变。`customs-broker-doc-crosscheck` 仅在本市场分发。

## License

MIT

<!-- CATALOG:START -->
## All skills · 全部技能目录（自动汇总 · 新技能经 `marketplace_tool.py sync` 自动进表）

> Online catalog · 在线目录（矩阵入口）：https://creekstone-studio.github.io/workbuddy-marketplace/

| Skill 技能 | Plugin 插件 | What it does 一句话 | Find it 搜什么能找到它 | Status 状态 |
|---|---|---|---|---|
| **AI味判据标注器** `ai-tone-cues` | `ai-tone-toolkit` | Annotate countable surface cues behind an "AI-sounding" verdict (three-part parall…<br>逐句标出「凭什么判有 AI 味」的可数判据（三段式、破折号密度、模糊归因、宣传词、抽象名词堆砌、空泛结尾），附原句与命中位置… | AI味检测 / 文章判据 / 审稿复核 / 去AI味前先看清判据 / 可申诉清单 / tone evidence / AI writing cues | Free · MIT |
| **AI味判据标注器** `ai-tone-evidence-annotator` | `ai-tone-toolkit` | Annotate countable surface cues behind an "AI-sounding" verdict (three-part parall…<br>逐句标出「凭什么判有 AI 味」的可数判据（三段式、破折号密度、模糊归因、宣传词、抽象名词堆砌、空泛结尾），附原句与命中位置… | AI味检测 / 文章判据 / 审稿复核 / 去AI味前先看清判据 / 去AI味效果复验 / 可申诉清单 / tone evidence / AI writing cues | Free · MIT |
| **报关员·进口单证串抄核对单** `customs-broker-doc-crosscheck` | `trade-doc-crosscheck-toolkit` | For customs brokers: cross-checks fields across contract, invoice, packing list, B…<br>给报关员用的进口单证交叉核对表，把五类单证的同一字段并排比对，揪出抄错与串单，只标疑点给定位，不放行。 | 审单 / 单证核对 / 发票和合同对不上 / 装箱单和提单数量不一致 / 怀疑串单抄错 | Free · MIT |

> 装法 Install：WorkBuddy → 插件 Plugins → + → 市场源 Marketplace source `creekstone-studio/workbuddy-marketplace`，或按上表搜索触发词（or search the trigger words above）。
<!-- CATALOG:END -->
