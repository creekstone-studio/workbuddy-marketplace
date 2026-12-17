# 进口单证交叉核对工具集 · Trade Doc Crosscheck Toolkit

给报关员 / 单证员用的桌面自查工具。把合同、发票、装箱单、提单、原产地证里**已经提取出来的字段表**并排比对，用确定性规则找出抄错与串单，输出带原文定位的疑点清单，交主管人工复核。

## 包含技能

| 技能 | 版本 | 用途 |
|---|---|---|
| `customs-broker-doc-crosscheck` | 1.0.1 | 同字段数值口径核对、10/100/1000 倍数量级抄错、跨票串抄、必填字段缺失 |

## 红线

- 只吃已粘贴的字段表（TSV/CSV），**不做 OCR、不读 PDF 原件**。
- 只标疑点和定位，**不下「准予放行 / 拒绝报关」结论**。
- 不做 HS 归类、完税价格审定、许可证有效性判断。
- 海关及外部监管机构不是本工具的使用者；结果接收方是报关主管 / 复核同事。

## 用法

字段表每行一个字段值：

```
单证类型<TAB>字段<TAB>值<TAB>来源定位
合同<TAB>金额<TAB>100000<TAB>合同第3页
发票<TAB>金额<TAB>10000<TAB>发票金额栏
装箱单<TAB>金额<TAB>9999<TAB>装箱单合计
```

疑点示例：倍率对 `100000 / 10000` 报「单位倍数抄错」，第三个值 `9999` 单独报「未被倍率对覆盖的取值」——三值场景不会静默丢值。

自检：`python3 skills/customs-broker-doc-crosscheck/scripts/crosscheck.py --self-test`（7/7 PASS）。

## 来源

技能来自 [creekstone-studio/customs-broker-doc-crosscheck](https://github.com/creekstone-studio/customs-broker-doc-crosscheck)，对应 idea `SI-20261217-002 · 进口单证串抄核对单`，按 WorkBuddy 插件规范打包。

## 许可

MIT
