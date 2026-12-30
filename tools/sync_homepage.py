#!/usr/bin/env python3
"""Sync ICLR 2027 translated papers from iclr2027/papers.json into homepage papers.js."""
import json, os, re
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = open(os.path.join(root, 'tools/homepage_base.js'), encoding='utf-8').read()
data = json.load(open(os.path.join(root, 'iclr2027/papers.json'), encoding='utf-8'))

entries = []
for p in data:
    if not p.get('中文译文'):
        continue
    tags = [t.strip() for t in str(p.get('关键词','')).split('|') if t.strip()][:4]
    tags = ['ICLR 2027 满分'] + tags
    zh_path = os.path.join(root, 'iclr2027', p['中文译文'])
    abstract = ''
    if os.path.exists(zh_path):
        html = open(zh_path, encoding='utf-8').read()
        m = re.search(r'<section class="abstract-box"[^>]*>.*?<p>(.*?)</p>', html, re.S)
        if m:
            abstract = re.sub(r'<[^>]+>', '', m.group(1))
            abstract = re.sub(r'\s+', ' ', abstract).strip()
    if not abstract:
        abstract = re.sub(r'\s+', ' ', str(p.get('摘要',''))).strip()
    summary = (abstract[:180] + '…') if len(abstract) > 180 else abstract
    entries.append({
        'id': str(p['投稿编号']),
        'title': p.get('中文标题') or p['标题'],
        'originalTitle': p['标题'],
        'authors': 'Anonymous authors (ICLR 2027 双盲评审)',
        'year': 2027,
        'date': '2026-12-30',
        'venue': f"ICLR 2027 满分论文 · #{p['投稿编号']} ({p.get('评分列表','4,4,4')})",
        'tags': tags,
        'type': 'translation',
        'summary': summary,
        'link': 'iclr2027/' + p['中文译文'],
        'source': p.get('OpenReview链接',''),
        'pdf': p.get('PDF链接',''),
        'featured': False
    })
entries.sort(key=lambda x: int(x['id']))

# insert entries before closing of papers array in base
js = json.dumps(entries, ensure_ascii=False, indent=6)
insert = ',\n' + js.lstrip('[').rstrip(']')
out = base.replace('    }\n  ]\n};', '    }' + insert + '\n  ]\n};')
assert out != base, 'base insertion failed'
open(os.path.join(root, 'papers.js'), 'w', encoding='utf-8').write(out)
print('homepage papers.js synced:', len(entries), 'ICLR translations')
