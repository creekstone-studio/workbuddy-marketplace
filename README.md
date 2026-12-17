# Creekstone Studio · WorkBuddy 插件市场

一个 WorkBuddy 插件市场仓库。仓库根目录下的 `.codebuddy-plugin/marketplace.json` 是市场索引，`ai-tone-toolkit/` 是市场里的插件。

## 在 WorkBuddy 中导入

1. 打开 WorkBuddy，左侧点击 **插件**
2. 点击 **+**（添加市场）
3. 在「市场源」输入：

```
creekstone-studio/workbuddy-marketplace
```

4. 确认后即可看到 `AI 味判据工具集`，安装一次即获得全部技能。

> 界面同时支持 `git@github.com:creekstone-studio/workbuddy-marketplace.git`、`https://github.com/creekstone-studio/workbuddy-marketplace.zip` 与本地路径。

## 包含的插件

### ai-tone-toolkit · AI 味判据工具集

把「有 AI 味」拆成可数、可反驳的判据清单。逐句标出三段式排比、破折号堆叠、模糊归因、宣传性形容词、抽象名词堆砌、空泛结尾等命中片段与字位，附作者可申诉理由。**只标证据，不判归属、不改原文、不给 AI 率。**

安装后包含两个技能：

| 技能 | 用途 |
|---|---|
| `ai-tone-cues` | 对文本逐句标注 AI 味判据，输出可申诉清单 |
| `ai-tone-evidence-annotator` | 上述能力 + 去味效果复验（比对前后、识别换皮与误删真数据） |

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

新增技能：放进 `ai-tone-toolkit/skills/`，升 `plugin.json` 的 `version`，用户更新插件即可全量拿到。

## 来源

技能内容来自 [ai-tone-cues](https://github.com/creekstone-studio/ai-tone-cues) 与 [ai-tone-evidence-annotator](https://github.com/creekstone-studio/ai-tone-evidence-annotator)，按 WorkBuddy 插件规范重新打包。原 skills.sh 仓库保持不变。

## License

MIT
