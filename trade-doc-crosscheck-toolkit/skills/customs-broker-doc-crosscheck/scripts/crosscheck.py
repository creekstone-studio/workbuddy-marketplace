#!/usr/bin/env python3
"""进口单证串抄核对单 - 确定性字段交叉比对，不下放行结论。"""
import sys
import csv
import io
import argparse
import re
from collections import defaultdict

# 必填字段：任何单证里一次都没出现就提示补齐
REQUIRED = ('金额', '件数', '毛重', '净重', '合同号')
# 倍率抄错：两个值相差 10/100/1000 倍
MULTIPLIERS = (10, 100, 1000)
# 跨票串抄要看的字段
ID_FIELDS = ('合同号', '提单号', '发票号')


def parse_rows(text):
    """解析 TSV/CSV：单证类型, 字段, 值, 来源定位。"""
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = re.split(r'\t|,', line, maxsplit=3)
        parts = [p.strip() for p in parts]
        if len(parts) < 3:
            continue
        while len(parts) < 4:
            parts.append('')
        rows.append({'doc': parts[0], 'field': parts[1], 'value': parts[2], 'loc': parts[3]})
    return rows


def to_number(v):
    """把值转成可比较的数；纯数字或带千分位/货币符号。"""
    s = re.sub(r'[¥$￥,\s]', '', str(v))
    m = re.fullmatch(r'([+-]?\d+(?:\.\d+)?)', s)
    if not m:
        return None
    return float(m.group(1))


def is_close_ratio(a, b):
    if a == 0 or b == 0:
        return False, None
    hi, lo = max(abs(a), abs(b)), min(abs(a), abs(b))
    for mul in MULTIPLIERS:
        if abs(hi / lo - mul) < 1e-6:
            return True, mul
    return False, None


def crosscheck(rows, repeat_detect=False):
    """返回疑点列表。每条：{level, kind, field, detail, locs}。"""
    issues = []
    by_field = defaultdict(list)
    for r in rows:
        by_field[r['field']].append(r)

    # 规则 1 + 2：同字段多值不一致 + 倍率抄错
    for field, entries in by_field.items():
        distinct = {}
        for e in entries:
            distinct.setdefault(e['value'], []).append(e)
        if len(distinct) < 2:
            continue
        nums = {v: to_number(v) for v in distinct}
        # 倍率抄错优先：任意两值恰好 10/100/1000 倍
        values = list(distinct)
        ratio_values = set()  # 被某个倍率对覆盖的值——这些值已在高优先疑点里出现过
        for i in range(len(values)):
            for j in range(i + 1, len(values)):
                a, b = nums[values[i]], nums[values[j]]
                if a is None or b is None:
                    continue
                ok, mul = is_close_ratio(a, b)
                if ok:
                    ratio_values.add(values[i])
                    ratio_values.add(values[j])
                    issues.append({
                        'level': '高',
                        'kind': '单位倍数抄错',
                        'field': field,
                        'detail': '%s vs %s（相差 %d 倍，疑似数量级抄错）' % (values[i], values[j], mul),
                        'locs': [e['loc'] or e['doc'] for v in (values[i], values[j]) for e in distinct[v]],
                    })
        # 其余不一致：绝不能因为存在倍率对就把其他取值静默丢掉。
        # 未被任何倍率对覆盖的值仍要报，哪怕只剩一个（如 100000/10000/9999 里的 9999）。
        leftover = [v for v in values if v not in ratio_values]
        if leftover and (ratio_values or len(leftover) >= 2):
            label = '未被倍率对覆盖的取值' if ratio_values else '同一字段出现多个取值'
            issues.append({
                'level': '中',
                'kind': '数值口径不一致',
                'field': field,
                'detail': label + '：' + ' / '.join(leftover),
                'locs': [e['loc'] or e['doc'] for v in leftover for e in distinct[v]],
            })

    # 规则 3：跨票串抄
    if repeat_detect:
        for f in ID_FIELDS:
            vals = {r['value'] for r in by_field.get(f, []) if r['value']}
            if len(vals) >= 2:
                issues.append({
                    'level': '高',
                    'kind': '跨票串抄',
                    'field': f,
                    'detail': '同一票出现多个%s：%s（疑似混入另一票单据）' % (f, ' / '.join(sorted(vals))),
                    'locs': [r['loc'] or r['doc'] for r in by_field.get(f, [])],
                })

    # 规则 4：必填字段缺失
    present = {r['field'] for r in rows}
    missing = [f for f in REQUIRED if f not in present]
    if missing:
        issues.append({
            'level': '提示',
            'kind': '必填字段缺失',
            'field': '、'.join(missing),
            'detail': '以下字段在任何单证中都未出现：' + '、'.join(missing),
            'locs': [],
        })
    return issues


def render_md(issues):
    if not issues:
        return '## 核对结果\n\n未发现不一致、抄错或串抄疑点。仍须人工复核原件。\n'
    out = ['## 核对结果（共 %d 条疑点，均为待人工复核，非放行结论）' % len(issues), '']
    out.append('| 优先级 | 类型 | 字段 | 疑点 | 来源定位 |')
    out.append('|---|---|---|---|---|')
    for x in issues:
        loc = '；'.join(x['locs']) if x['locs'] else '—'
        out.append('| %s | %s | %s | %s | %s |' % (x['level'], x['kind'], x['field'], x['detail'], loc))
    out.append('')
    out.append('> 本表只标疑点、给定位，不判断哪个值正确，不下放行结论。')
    return '\n'.join(out)


def render_csv(issues):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(['优先级', '类型', '字段', '疑点', '来源定位'])
    for x in issues:
        w.writerow([x['level'], x['kind'], x['field'], x['detail'], '；'.join(x['locs'])])
    return buf.getvalue()


def self_test():
    cases = []
    # 1 倍率抄错
    r1 = crosscheck(parse_rows('合同\t金额\t100000\t合同第3页\n发票\t金额\t10000\t发票金额栏'))
    cases.append(('倍率抄错', any(x['kind'] == '单位倍数抄错' and x['level'] == '高' for x in r1)))
    # 2 跨票串抄
    r2 = crosscheck(parse_rows(
        '合同\t合同号\tHT2026-001\t合同封面\n合同\t合同号\tHT2026-002\t合同第2页\n'
        '提单\t件数\t500\tB/L\n装箱单\t件数\t500\t装箱单'), repeat_detect=True)
    cases.append(('跨票串抄', any(x['kind'] == '跨票串抄' for x in r2)))
    # 3 单字段不误报不一致 + 报缺失
    r3 = crosscheck(parse_rows('合同\t金额\t100000\t合同第3页'))
    cases.append(('单字段不误报', not any(x['kind'] in ('数值口径不一致', '单位倍数抄错') for x in r3)))
    cases.append(('缺失提示', any(x['kind'] == '必填字段缺失' for x in r3)))
    # 4 完全一致不报
    r4 = crosscheck(parse_rows('合同\t件数\t500\t合同\n提单\t件数\t500\tB/L'))
    cases.append(('一致不报', not any(x['kind'] == '数值口径不一致' for x in r4)))
    # 5 回归 P1：倍率对被识别后，第三个值不能被静默丢弃（100000/10000/9999 的 9999 必须报）
    r5 = crosscheck(parse_rows(
        '合同\t金额\t100000\t合同\n发票\t金额\t10000\t发票\n装箱单\t金额\t9999\t装箱单'))
    mismatch = [x for x in r5 if x['kind'] == '数值口径不一致']
    cases.append(('三值不漏报', any('9999' in x['detail'] for x in mismatch)))
    cases.append(('倍率对仍报', any(x['kind'] == '单位倍数抄错' for x in r5)))
    ok = all(p for _, p in cases)
    for name, passed in cases:
        print(('PASS' if passed else 'FAIL') + ' ' + name)
    print('self-test: %d/%d' % (sum(p for _, p in cases), len(cases)))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', help='字段表 TSV/CSV')
    ap.add_argument('--format', choices=['md', 'csv'], default='md')
    ap.add_argument('--repeat-detect', action='store_true', help='额外查跨票串抄')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.input:
        ap.error('需要 --input 或 --self-test')
    try:
        text = open(a.input, encoding='utf-8').read()
    except Exception as e:
        print('读取失败: %s' % e, file=sys.stderr)
        return 2
    issues = crosscheck(parse_rows(text), repeat_detect=a.repeat_detect)
    print(render_csv(issues) if a.format == 'csv' else render_md(issues))
    return 0


if __name__ == '__main__':
    sys.exit(main())
