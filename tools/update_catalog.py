#!/usr/bin/env python3
"""Refresh the inline ICLR_PAPERS payload in iclr2027/index.html from papers.json."""
import json, re, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(root, 'iclr2027/papers.json'), encoding='utf-8'))
payload = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
p = os.path.join(root, 'iclr2027/index.html')
s = open(p, encoding='utf-8').read()
s, n = re.subn(r'window\.ICLR_PAPERS = .*?;</script>', lambda _: 'window.ICLR_PAPERS = ' + payload + ';</script>', s, count=1, flags=re.S)
assert n == 1
open(p, 'w', encoding='utf-8').write(s)
zh = [x['投稿编号'] for x in data if x.get('中文译文')]
print('catalog refreshed; translated:', len(zh), zh)
