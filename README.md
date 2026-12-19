# Creekstone Studio · WorkBuddy 插件市场

一个 WorkBuddy 插件市场仓库。仓库根目录下的 `.codebuddy-plugin/marketplace.json` 是市场索引，`ai-tone-toolkit/` 与 `trade-doc-crosscheck-toolkit/` 是市场里的插件。

## 在 WorkBuddy 中导入

1. 打开 WorkBuddy，左侧点击 **插件**
2. 点击 **+**（添加市场）
3. 在「市场源」输入：

```
creekstone-studio/workbuddy-marketplace
```

4. 确认后即可看到全部插件，按需安装；每个插件一次安装获得其下全部技能。

> 界面同时支持 `git@github.com:creekstone-studio/workbuddy-marketplace.git`、`https://github.com/creekstone-studio/workbuddy-marketplace.zip` 与本地路径。

## 包含的插件

### ai-tone-toolkit · AI 味判据工具集

把「有 AI 味」拆成可数、可反驳的判据清单。逐句标出三段式排比、破折号堆叠、模糊归因、宣传性形容词、抽象名词堆砌、空泛结尾等命中片段与字位，附作者可申诉理由。**只标证据，不判归属、不改原文、不给 AI 率。**

安装后包含两个技能：

| 技能 | 用途 |
|---|---|
| `ai-tone-cues` | 对文本逐句标注 AI 味判据，输出可申诉清单 |
| `ai-tone-evidence-annotator` | 上述能力 + 去味效果复验（比对前后、识别换皮与误删真数据） |


### trade-doc-crosscheck-toolkit · 进口单证交叉核对工具集

把合同、发票、装箱单、提单、原产地证里已提取的同一字段并排比对，用确定性规则揪出数值抄错与跨票串抄，输出带原文定位的疑点清单交人工复核。

- `customs-broker-doc-crosscheck` v1.0.1 — 同字段口径、倍率抄错、跨票串抄、必填缺失
- 红线：不做 OCR、不做 HS 归类、不下放行结论

## 结构

```
workbuddy-marketplace/
├── .codebuddy-plugin/
│   └── marketplace.json
└── ai-tone-toolkit/
    ├── .codebuddy-plugin/plugin.json
    ├── ai.workbuddy/assets/icon.svg
    └── skills/
        ├── ai-tone-cues/
        └── ai-tone-evidence-annotator/
```

新增技能：放进对应插件的 `skills/`，升该插件 `plugin.json` 的 `version`；新增插件：建目录后在根 `marketplace.json` 的 `plugins` 数组登记。用户更新插件即可全量拿到。

## 来源

技能内容来自 [ai-tone-cues](https://github.com/creekstone-studio/ai-tone-cues) 与 [ai-tone-evidence-annotator](https://github.com/creekstone-studio/ai-tone-evidence-annotator)，按 WorkBuddy 插件规范重新打包。原 skills.sh 仓库保持不变。

## License

MIT

<!-- CATALOG:START -->
## 全部技能目录（自动汇总 · 新技能经 `marketplace_tool.py sync` 自动进表）

> 在线目录（矩阵入口）：https://creekstone-studio.github.io/workbuddy-marketplace/

| 技能 | 插件 | 一句话 | 搜什么能找到它 | 状态 |
|---|---|---|---|---|
| **AI味判据标注器** `ai-tone-cues` | `ai-tone-toolkit` | 逐句标出「凭什么判有 AI 味」的可数判据（三段式、破折号密度、模糊归因、宣传词、抽象名词堆砌、空泛结尾），… | AI味检测 / 文章判据 / 审稿复核 / 去AI味前先看清判据 / 可申诉清单 / tone evidence / AI writing cues | Free · MIT |
| **AI味判据标注器** `ai-tone-evidence-annotator` | `ai-tone-toolkit` | 逐句标出「凭什么判有 AI 味」的可数判据（三段式、破折号密度、模糊归因、宣传词、抽象名词堆砌、空泛结尾），… | AI味检测 / 文章判据 / 审稿复核 / 去AI味前先看清判据 / 去AI味效果复验 / 可申诉清单 / tone evidence / AI writing cues | Free · MIT |
| **报关员·进口单证串抄核对单** `customs-broker-doc-crosscheck` | `trade-doc-crosscheck-toolkit` | 给报关员用的进口单证交叉核对表，把五类单证的同一字段并排比对，揪出抄错与串单，只标疑点给定位，不放行。 | 审单 / 单证核对 / 发票和合同对不上 / 装箱单和提单数量不一致 / 怀疑串单抄错 | Free · MIT |

> 装法：WorkBuddy → 插件 → + → 市场源 `creekstone-studio/workbuddy-marketplace`，或按上表搜索触发词。
<!-- CATALOG:END -->
