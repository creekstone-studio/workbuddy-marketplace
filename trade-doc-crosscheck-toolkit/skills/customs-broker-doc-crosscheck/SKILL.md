---
name: customs-broker-doc-crosscheck
version: 1.0.1
display_name: 报关员·进口单证串抄核对单
display_name_en: Customs Broker Import Doc Crosscheck
description: 给报关员/单证员用的进口单证交叉核对工具。把合同、发票、装箱单、提单、原产地证的同一字段并排放，逐项查数值口径不一致与"这份单抄了那份单"的串抄错误，标出疑点并给人工复核定位，不替人下放行结论。当用户提到审单、单证核对、发票和合同对不上、装箱单和提单数量不一致、怀疑串单抄错时使用。
description_zh: 给报关员用的进口单证交叉核对表，把五类单证的同一字段并排比对，揪出抄错与串单，只标疑点给定位，不放行。
description_en: "For customs brokers: cross-checks fields across contract, invoice, packing list, B/L and COO, flags cross-document typos and copy-over errors, marks review points without making the release decision."
examples_zh:
- "帮我对一下这批进口单证，合同和发票金额好像对不上"
- "检查装箱单和提单的件数是不是串抄了"
examples_en:
- "Cross-check these import documents for mismatched invoice and contract amounts"
- "Flag copy-over errors between the packing list and the bill of lading"
user_role: 报关员 / 单证员，在报关放行前把已提取的字段表拿来做交叉核对
recipient_role: 报关主管或复核同事（接收疑点清单与原文定位做人工复核）
excluded_role: 海关与任何外部监管机构（不运行本工具）；工具不下"准予放行/拒绝报关"结论
对应 idea: SI-20261217-002 · 进口单证串抄核对单（移植型）
---

# 报关员·进口单证串抄核对单

## 面向用户（角色边界）

- **使用者**：报关员 / 单证员，在报关放行前，把已经从各单证提取出来的字段表拿来做交叉核对。
- **出示对象**：报关主管或复核同事——接收疑点清单与原文定位，做人工复核与放行决定。
- **明确排除**：海关及任何外部监管机构不运行本工具；工具只标疑点、给定位，**不下"准予放行 / 拒绝报关"的结论**，也不做 HS 归类、完税价格审定、许可证有效性判断。

> 角色判例：本工具是报关员的桌面自查表，复核主管是结果接收方，不是运行者；海关是验核方，绝不写成用户。

## 干什么

进口审单最怕两类错：**抄错**（同一字段在不同单证上数值不一致）和**串单**（这份单的字段被误抄成另一票货的）。trade-doc-review 的原话是「一份合同的草稿件少则五六份、多则十几份，字段几十项，靠眼睛比容易漏」「抄错串单防不胜防」。本工具只做一件事：把同一字段在五类单证上的值并排放，用确定性规则揪出不一致与串抄模式，标出疑点和人工复核定位。

**不做**：不读 PDF/图片原件（只吃你已经提取并粘贴的字段表），不 OCR，不连任何外部系统，不下放行结论。

## 用法

字段表是一个 TSV/CSV，每行一个字段值：

```
单证类型\t字段\t值\t来源定位
合同\t金额\t100000\t合同第3页
发票\t金额\t10000\t发票金额栏
装箱单\t件数\t500\t装箱单合计
提单\t件数\t500\tB/L 件数栏
```

```bash
python3 scripts/crosscheck.py --input <字段表.tsv>              # Markdown 疑点表
python3 scripts/crosscheck.py --input <字段表.tsv> --format csv  # CSV
python3 scripts/crosscheck.py --input <字段表.tsv> --repeat-detect  # 额外查跨票串抄
python3 scripts/crosscheck.py --self-test                        # 自检
```

## 核对规则

1. **数值口径不一致**：同一字段在 ≥2 类单证出现且值不同 → 疑点，列出全部取值与来源定位。
2. **单位倍数抄错**：两个值相差恰好 10/100/1000 倍（如 100000 vs 10000）→ 高优先疑点，最典型的抄错模式。
3. **跨票串抄**（`--repeat-detect`）：同一票里出现两个不同的合同号 / 提单号 / 发票号 → 疑点，疑似把另一票的单据混进本票。
4. **必填字段缺失**：金额、件数、毛净重、合同号四类字段在任何单证中一次都没出现 → 提示补齐。

每个疑点都带**来源定位**列，复核人据此回到原件逐字核对。工具不判断哪个值是对的。

## eval 用例

1. prompt「合同金额 100000、发票金额 10000，帮我查抄错」→ 断言：报出 1 条"单位倍数抄错"高优先疑点，列出两个值与定位，不写"应以合同为准"。实测：通过。
2. prompt「提单件数 500、装箱单件数 500，合同号出现 HT2026-001 和 HT2026-002」→ 断言：开启 repeat-detect 时报跨票串抄疑点。实测：通过。
3. prompt「只有合同金额一个字段」→ 断言：不报不一致（字段不足），报必填字段缺失提示，不崩溃。实测：通过。

## 不做什么

- 不替代审单人的判断：所有疑点都是"待人工复核"，不是"结论"。
- 不处理"备案号是否在核验范围"这类需要政策判断的问题（交给报关员）。
- 不读取、不存储真实企业注册号、收货人全称等 Q0 敏感字段——输入只放核对所需的字段值与定位编号。
