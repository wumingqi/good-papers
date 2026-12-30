#!/usr/bin/env python3
"""Wrap inline math expressions inside <p> paragraphs with <span class="mi">.
Usage: python3 wrap_inline_math.py <html-file> [--bold]
--bold marks vectors/matrices/bold scalars (Integral DeltaNet convention) with <span class="bf">.
"""
import sys, re

FUNCS = r'(?:sigmoid|softplus|softmax|LayerNorm|Sublayer|Diag|arg\s?max|Unif|exp|min|max)'
SUB = r'<sub>(?:[^<]|<sub>[^<]*</sub>)*</sub>'
SUP = r'<sup>(?:[^<]|<sub>[^<]*</sub>)*</sup>'
TOKEN = (r'(?:' + FUNCS + r'|[A-Za-zα-ωΑ-Ωℝ0-9+\-−=≈≤≥≠∈⊙⊤∥∑∏/(),.:;\[\]{}⌈⌉⌊⌋…]|&[a-z]+;'
         r'|' + SUB + r'|' + SUP + r')')
RUN = r'(?:' + TOKEN + r'(?:\s?' + TOKEN + r')*' + r')'
ANCHOR = re.compile(r'<sub>|<sup>|[α-ωΑ-Ωℝ∈⊙⊤∥∑∏≤≥≠≈]|=')
WORD3 = re.compile(r'[A-Za-z]{3,}')
BOLDPAT = r'(?<![A-Za-z])([SQKVOPHqkvobwhzIβλγω])(?![A-Za-z])'

def wrap_paragraph(html, bold=False):
    def rep(m):
        run = m.group(0)
        if 'class="mi"' in run or 'class="bf"' in run or not ANCHOR.search(run):
            return run
        plain = re.sub(r'<[^>]+>', '', re.sub(FUNCS, '', run))
        if WORD3.search(plain):
            return run
        run2 = run.strip()
        if not run2 or not ANCHOR.search(run2):
            return run
        pre = run[:len(run) - len(run.lstrip())]
        post = run[len(run.rstrip()):]
        if bold:
            run2 = re.sub(BOLDPAT, lambda x: '<span class="bf">' + x.group(1) + '</span>', run2)
        return pre + '<span class="mi">' + run2 + '</span>' + post
    return re.sub(RUN, rep, html, flags=re.S)

def main():
    path = sys.argv[1]
    bold = '--bold' in sys.argv[2:]
    s = open(path, encoding='utf-8').read()
    n = [0]
    def p_rep(m):
        n[0] += 1
        return '<p>' + wrap_paragraph(m.group(1), bold) + '</p>'
    s = re.sub(r'<p>(.*?)</p>', p_rep, s, flags=re.S)
    open(path, 'w', encoding='utf-8').write(s)
    print(path, 'paragraphs:', n[0], 'inline math spans:', s.count('class="mi"'))

if __name__ == '__main__':
    main()
