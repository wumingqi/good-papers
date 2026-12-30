#!/usr/bin/env python3
"""Reusable HTML template for ICLR 2027 Chinese translations.
Follows 翻译规则.md: centered 760px article, left TOC, paper-style tables,
lightbox for high-res figures, inline SVG text selectable with unique ID prefixes.
"""
import sys, json, html, os

def build(meta, toc, body):
    e = html.escape
    toc_html = '\n'.join(
        f'<li class="{t.get("cls","")}"><a href="#{e(t["id"])}">{e(t["label"])}</a></li>'
        for t in toc
    )
    links = ''.join(
        f'<a href="{e(v)}" target="_blank" rel="noopener">{e(k)} ↗</a>'
        for k, v in meta.get('links', {}).items()
    )
    authors = ''.join(f'<span class="author"><b>{e(a)}</b></span>' for a in meta.get('authors', []))
    note = f'<div class="translator-note">{meta["note"]}</div>' if meta.get('note') else ''
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(meta['title'])} — {e(meta['original_title'])}（中文译文）</title>
<meta name="description" content="ICLR 2027 满分论文《{e(meta['original_title'])}》全文中文译文，保持原文结构、公式、表格与配图。">
<link rel="stylesheet" href="../assets/style.css?v=2026123027">
</head>
<body class="iclr2027-paper">
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="../index.html"><span class="brand-mark">好</span><span>好论文 · Good Papers</span></a>
    <nav class="nav">
      <a href="../index.html">首页</a>
      <a href="index.html" class="active">ICLR 2027 满分</a>
      <a href="{e(meta['source'])}" target="_blank" rel="noopener">原文</a>
      <button class="icon-btn" id="theme-toggle" title="切换深浅色" aria-label="切换深浅色">◐</button>
    </nav>
  </div>
</header>

<div class="container article-layout" id="top">
  <aside class="toc">
    <div class="toc-title">目录</div>
    <ul>
      {toc_html}
    </ul>
  </aside>

  <article class="paper-article">
    <header class="paper-header">
      <div class="paper-breadcrumb"><a href="../index.html">好论文</a> / <a href="index.html">ICLR 2027 满分论文</a> / #{e(meta['id'])}</div>
      <h1>{e(meta['title'])}</h1>
      <p class="orig-title">{e(meta['original_title'])}</p>
      <div class="authors">{authors}</div>
      <p class="venue">{e(meta.get('venue','Under review as a conference paper at ICLR 2027'))} · 评分：{e(meta.get('scores','全 4 分'))} · 投稿编号 #{e(meta['id'])}</p>
      <div class="paper-links">{links}</div>
    </header>
    {note}
    {body}
    <div class="article-footer">
      <span><a href="index.html">← 返回 ICLR 2027 满分论文目录</a></span>
      <span>译文依据原始 PDF 全文翻译 · 配图取自原 PDF</span>
    </div>
  </article>
</div>

<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="图片放大查看" aria-hidden="true">
  <button class="lb-close" id="lb-close" aria-label="关闭">×</button>
  <div class="lb-stage" id="lb-stage"><img id="lb-img" alt=""></div>
  <div class="lb-bar">
    <span id="lb-caption"></span>
    <span class="lb-tools">
      <button id="lb-out" aria-label="缩小">−</button>
      <span id="lb-zoom">100%</span>
      <button id="lb-in" aria-label="放大">+</button>
      <button id="lb-open" aria-label="在新标签页打开原图" title="在新标签页打开原图">↗</button>
    </span>
  </div>
</div>

<footer class="site-footer">
  <div class="container footer-inner">
    <span>好论文 · Good Papers — ICLR 2027 满分论文中文译本</span>
    <span><a href="https://github.com/wumingqi/good-papers" target="_blank" rel="noopener">GitHub 仓库 ↗</a></span>
  </div>
</footer>

<script>
(function () {{
  var lb = document.getElementById('lightbox'), lbImg = document.getElementById('lb-img');
  var lbCap = document.getElementById('lb-caption'), lbZoom = document.getElementById('lb-zoom');
  var lbOpen = document.getElementById('lb-open'), scale = 1;
  function setScale(s) {{ scale = Math.min(3, Math.max(0.5, Math.round(s * 100) / 100)); lbImg.style.setProperty('--lb-scale', scale); lbZoom.textContent = Math.round(scale * 100) + '%'; }}
  function closeLb() {{ lb.classList.remove('open'); lb.setAttribute('aria-hidden','true'); document.body.style.overflow=''; }}
  document.querySelectorAll('.zoom-link').forEach(function (a) {{
    a.addEventListener('click', function (e) {{
      if (e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button!==0) return;
      e.preventDefault();
      var src = a.getAttribute('href');
      lbImg.src = src; lbImg.alt = (a.querySelector('img')||{{}}).alt || '';
      lbCap.textContent = a.getAttribute('data-caption') || '';
      lbOpen.onclick = function () {{ window.open(src, '_blank', 'noopener'); }};
      setScale(1); document.getElementById('lb-stage').scrollTop = 0;
      lb.classList.add('open'); lb.setAttribute('aria-hidden','false'); document.body.style.overflow='hidden';
    }});
  }});
  document.getElementById('lb-close').addEventListener('click', closeLb);
  document.getElementById('lb-in').addEventListener('click', function(){{setScale(scale+0.25);}});
  document.getElementById('lb-out').addEventListener('click', function(){{setScale(scale-0.25);}});
  lb.addEventListener('click', function(e){{ if(e.target===lb || e.target.id==='lb-stage') closeLb(); }});
  document.addEventListener('keydown', function(e){{
    if(!lb.classList.contains('open')) return;
    if(e.key==='Escape') closeLb();
    if(e.key==='+'||e.key==='=') setScale(scale+0.25);
    if(e.key==='-') setScale(scale-0.25);
  }});
  var btn = document.getElementById('theme-toggle'), saved = localStorage.getItem('gp-theme');
  if (saved) document.documentElement.setAttribute('data-theme', saved);
  btn.addEventListener('click', function () {{
    var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next); localStorage.setItem('gp-theme', next);
  }});
  var links = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
  var targets = links.map(function (a) {{ return document.querySelector(a.getAttribute('href')); }});
  function update() {{
    var idx = -1;
    for (var i = 0; i < targets.length; i++) if (targets[i] && targets[i].getBoundingClientRect().top <= 140) idx = i;
    links.forEach(function (a, j) {{ a.classList.toggle('active', j === idx); }});
  }}
  window.addEventListener('scroll', update, {{ passive: true }}); update();
}})();
</script>
</body>
</html>
'''

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    content = open(sys.argv[2], encoding='utf-8').read()
    out = sys.argv[3]
    svg_dir = spec.get('svg_dir') or os.path.join(os.path.dirname(out), 'assets/iclr2027', spec['id'])
    # inline SVGs with unique prefixes so clipPath IDs never collide
    import re
    counter = [0]
    def repl(m):
        counter[0] += 1
        idx = counter[0]
        path = m.group(1)
        full = os.path.join(os.path.dirname(out), path)
        s = open(full, encoding='utf-8').read()
        prefix = 'p' + str(spec['id']) + '-s' + str(idx) + '-'
        s = re.sub(r'\bid="([^"]+)"', lambda x: 'id="' + prefix + x.group(1) + '"', s)
        s = re.sub(r'url\(#([^)]+)\)', lambda x: 'url(#' + prefix + x.group(1) + ')', s)
        s = re.sub(r'(xlink:href|href)="#([^"]+)"', lambda x: x.group(1) + '="#' + prefix + x.group(2) + '"', s)
        s = s.replace('<svg ', '<svg class="svg-inline" role="img" ', 1)
        return s
    content = re.sub(r'\{\{SVG:([^}]+)\}\}', repl, content)
    open(out, 'w', encoding='utf-8').write(build(spec['meta'], spec['toc'], content))
    print('wrote', out, 'inline svgs:', counter[0], 'bytes:', os.path.getsize(out))
