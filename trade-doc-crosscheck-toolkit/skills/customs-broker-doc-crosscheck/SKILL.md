---
name: customs-broker-doc-crosscheck
version: 1.0.2
display_name: 报关员·进口单证串抄核对单
display_name_en: Customs Broker Import Doc Crosscheck
description: Cross-check import documents for customs brokers: line up the same field across contract, invoice, packing list, bill of lading and certificate of origin, flag numeric mismatches and "this document copied that one" copy-over errors, mark review points with source locations, and never issue a release verdict. 给报关员/单证员用的进口单证交叉核对工具。把合同、发票、装箱单、提单、原产地证的同一字段并排放，逐项查数值口径不一致与"这份单抄了那份单"的串抄错误，标出疑点并给人工复核定位，不替人下放行结论。当用户提到审单、单证核对、发票和合同对不上、装箱单和提单数量不一致、怀疑串单抄错时使用。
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

# 报关员·进口单证串抄核对单 · Customs Broker Import Doc Crosscheck

## 面向用户（角色边界）· Who it is for (role boundary)

- **使用者 · User**：报关员 / 单证员，在报关放行前，把已经从各单证提取出来的字段表拿来做交叉核对。
  Customs brokers / document clerks, before release, cross-checking the field table already extracted from each document.
- **出示对象 · Audience**：报关主管或复核同事——接收疑点清单与原文定位，做人工复核与放行决定。
  The customs supervisor or review colleague who receives the flag list and source locations to verify and decide on release.
- **明确排除 · Excluded**：海关及任何外部监管机构不运行本工具；工具只标疑点、给定位，**不下"准予放行 / 拒绝报关"的结论**，也不做 HS 归类、完税价格审定、许可证有效性判断。
  Customs and any external regulator do not run this tool; it flags suspicion and location only, **never issues a "release / reject" verdict**, and does no HS classification, customs-value assessment or licence validity check.

> 角色判例：本工具是报关员的桌面自查表，复核主管是结果接收方，不是运行者；海关是验核方，绝不写成用户。
> Role precedent: a desktop self-check for the broker; the supervisor receives the result and does not run it; customs is the verifier, never written as a user.

## 干什么 · What it does

进口审单最怕两类错：**抄错**（同一字段在不同单证上数值不一致）和**串单**（这份单的字段被误抄成另一票货的）。trade-doc-review 的原话是「一份合同的草稿件少则五六份、多则十几份，字段几十项，靠眼睛比容易漏」「抄错串单防不胜防」。本工具只做一件事：把同一字段在五类单证上的值并排放，用确定性规则揪出不一致与串抄模式，标出疑点和人工复核定位。

Two kinds of errors hurt most in import document review: **typos** (the same field has different values across documents) and **copy-overs** (a field from another shipment was pasted into this one). trade-doc-review put it plainly: "a single contract can carry five to a dozen accompanying documents and dozens of fields — eyeballing misses things", "copy-over errors are everywhere". This tool does one thing: line up values of the same field across the five documents, apply deterministic rules to catch mismatches and copy-over patterns, and mark each hit with a source location for human review.

**不做 · Not done**：不读 PDF/图片原件（只吃你已经提取并粘贴的字段表），不 OCR，不连任何外部系统，不下放行结论。
No reading PDFs or images (it takes only the field table you extracted and pasted), no OCR, no external systems, no release verdict.

## 用法 · Usage

字段表是一个 TSV/CSV，每行一个字段值：
The field table is a TSV/CSV with one field value per row:

```
单证类型\t字段\t值\t来源定位
合同\t金额\t100000\t合同第3页
发票\t金额\t10000\t发票金额栏
装箱单\t件数\t500\t装箱单合计
提单\t件数\t500\tB/L 件数栏
```

```bash
python3 scripts/crosscheck.py --input <字段表.tsv>              # Markdown 疑点表 / markdown flag table
python3 scripts/crosscheck.py --input <字段表.tsv> --format csv  # CSV
python3 scripts/crosscheck.py --input <字段表.tsv> --repeat-detect  # 额外查跨票串抄 / also detect cross-shipment copy-overs
python3 scripts/crosscheck.py --self-test                        # 自检 / self-test
```

## 核对规则 · Rules

1. **数值口径不一致 · Value mismatch**：同一字段在 ≥2 类单证出现且值不同 → 疑点，列出全部取值与来源定位。
   The same field appears in ≥2 document types with different values → flag, listing all values and source locations.
2. **单位倍数抄错 · Magnitude slip**：两个值相差恰好 10/100/1000 倍（如 100000 vs 10000）→ 高优先疑点，最典型的抄错模式。
   Two values differ by exactly 10/100/1000× (e.g. 100000 vs 10000) → high-priority flag; the classic copy-over pattern.
3. **跨票串抄（`--repeat-detect`）· Cross-shipment copy-over**：同一票里出现两个不同的合同号 / 提单号 / 发票号 → 疑点，疑似把另一票的单据混进本票。
   Two different contract / B/L / invoice numbers appear in the same shipment → flag; another shipment's document may have leaked in.
4. **必填字段缺失 · Missing required field**：金额、件数、毛净重、合同号四类字段在任何单证中一次都没出现 → 提示补齐。
   None of the four required field groups (amount, quantity, gross/net weight, contract number) appears in any document → prompt to fill in.

每个疑点都带**来源定位**列，复核人据此回到原件逐字核对。工具不判断哪个值是对的。
Every flag carries a **source location** column so the reviewer can check the original document word for word. The tool does not decide which value is correct.

## eval 用例 · Eval cases

1. prompt「合同金额 100000、发票金额 10000，帮我查抄错」→ 断言：报出 1 条"单位倍数抄错"高优先疑点，列出两个值与定位，不写"应以合同为准"。实测：通过。
   Prompt "contract amount 100000, invoice amount 10000 — check for copy errors" → asserts: one high-priority magnitude-slip flag listing both values and locations; never says "the contract should prevail". Result: pass.
2. prompt「提单件数 500、装箱单件数 500，合同号出现 HT2026-001 和 HT2026-002」→ 断言：开启 repeat-detect 时报跨票串抄疑点。实测：通过。
   Prompt "B/L quantity 500, packing list quantity 500, contract numbers HT2026-001 and HT2026-002" → asserts: with repeat-detect on, a cross-shipment copy-over flag is raised. Result: pass.
3. prompt「只有合同金额一个字段」→ 断言：不报不一致（字段不足），报必填字段缺失提示，不崩溃。实测：通过。
   Prompt "only the contract amount field" → asserts: no mismatch flag (too few fields), a missing-required-field note instead, no crash. Result: pass.

## 不做什么 · What it does not do

- 不替代审单人的判断：所有疑点都是"待人工复核"，不是"结论"。· Does not replace the reviewer: every flag is "for human review", not a verdict.
- 不处理"备案号是否在核验范围"这类需要政策判断的问题（交给报关员）。· Does not decide policy questions such as whether a record number is in scope (left to the broker).
- 不读取、不存储真实企业注册号、收货人全称等 Q0 敏感字段——输入只放核对所需的字段值与定位编号。· Does not read or store Q0-sensitive fields such as real company registration numbers or full consignee names — input carries only the values and location IDs needed for the check.
