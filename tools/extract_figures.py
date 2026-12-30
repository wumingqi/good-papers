#!/usr/bin/env python3
"""Reusable figure extractor for ICLR translation pipeline.
Usage: python3 extract_figures.py <pdf> <out_dir> <prefix> '<json list of [name,page,x0,y0,x1,y1]>'
Produces high-DPI PNG and cleaned, ID-namespaced SVG for each figure region.
"""
import sys, os, json, re, pymupdf

TAG = re.compile(r'<g\b([^>]*)>|</g>')

def strip_hidden(s):
    out=[]; last=0; skip_to=None
    for m in TAG.finditer(s):
        if skip_to is not None:
            if m.start() < skip_to: continue
            skip_to=None
        if m.group(0).startswith('<g') and 'opacity="0"' in m.group(1):
            depth=1; j=m.end()
            while depth>0:
                nxt=TAG.search(s,j)
                if not nxt: break
                depth += 1 if nxt.group(0).startswith('<g') else -1
                j=nxt.end()
            out.append(s[last:m.start()]); last=j; skip_to=j
    out.append(s[last:])
    return ''.join(out)

def clean_svg(s, prefix):
    s=strip_hidden(s)
    # Normalize PDF math unicode glyphs and non-standard fonts to standard system fonts
    import unicodedata, html as htmlmod
    def norm_text(m):
        def repl_char(ch):
            if 0x1D400 <= ord(ch) <= 0x1D7FF:
                n = unicodedata.normalize('NFKC', ch)
                if len(n) == 1 and ord(n) < 0x1D400:
                    return n
            return ch
        body = re.sub(r'<tspan([^>]*)>(.*?)</tspan>',
                      lambda t: '<tspan' + t.group(1) + '>' +
                                htmlmod.escape(''.join(repl_char(c) for c in htmlmod.unescape(t.group(2))), quote=False) +
                                '</tspan>', m.group(0), flags=re.S)
        return body
    s = re.sub(r'<text\b[^>]*>.*?</text>', norm_text, s, flags=re.S)
    math_fonts = ('NewTXMath','Computer Modern','TeXGyreTermesX','txmiaX','txsys','Nimbus Roman','Nimbus Roman No9 L')
    def font_rep(m):
        fam = m.group(1)
        if any(f.lower() in fam.lower() for f in math_fonts):
            return 'font-family="Times New Roman, Georgia, serif"'
        if any(f.lower() in fam.lower() for f in ('Arial','Helvetica','Nimbus Sans L','Liberation Sans')):
            return 'font-family="Arial, Helvetica, sans-serif"'
        return m.group(0)
    s = re.sub(r'font-family="([^"]+)"', font_rep, s)
    s=re.sub(r'<tspan([^>]*)>([^<]*)</tspan>', lambda m:'<tspan'+m.group(1)+'>'+(m.group(2) if m.group(2).endswith(' ') else m.group(2)+' ')+'</tspan>', s)
    s=re.sub(r'\bid="([^"]+)"', lambda x:'id="'+prefix+x.group(1)+'"', s)
    s=re.sub(r'url\(#([^)]+)\)', lambda x:'url(#'+prefix+x.group(1)+')', s)
    s=re.sub(r'(xlink:href|href)="#([^"]+)"', lambda x:x.group(1)+'="#'+prefix+x.group(2)+'"', s)
    return s

def externalize_images(svg, name, out, href_prefix):
    """Replace base64 data URIs in SVG <image> with external PNG files.
    Keeps SVG vector (small, no secret-scanning false positives from base64 blobs)
    while preserving embedded raster panels.
    """
    import base64
    counter = [0]
    def rep(m):
        tag = m.group(0)
        dm = re.search(r'xlink:href="data:image/[^;]+;base64,([^"]+)"', tag, re.S)
        if not dm:
            return tag
        counter[0] += 1
        fn = f'{name}_img{counter[0]}.png'
        data = base64.b64decode(re.sub(r'\s+', '', dm.group(1)))
        with open(os.path.join(out, fn), 'wb') as f:
            f.write(data)
        return tag[:dm.start()] + 'xlink:href="' + href_prefix + fn + '"' + tag[dm.end():]
    return re.sub(r'<image\b[^>]*>', rep, svg, flags=re.S), counter[0]

def main():
    import base64
    pdf, out, prefix, regions = sys.argv[1], sys.argv[2], sys.argv[3], json.loads(sys.argv[4])
    href_prefix = sys.argv[5] if len(sys.argv) > 5 else ''
    os.makedirs(out, exist_ok=True)
    doc=pymupdf.open(pdf)
    for item in regions:
        name,pno,x0,y0,x1,y1 = item
        clip=pymupdf.Rect(x0,y0,x1,y1)
        pix=doc[pno-1].get_pixmap(matrix=pymupdf.Matrix(3.5,3.5), clip=clip, alpha=False)
        png=os.path.join(out,name+'.png'); pix.save(png)
        tmp=pymupdf.open()
        page=tmp.new_page(width=clip.width,height=clip.height)
        page.show_pdf_page(page.rect, doc, pno-1, clip=clip)
        svg=clean_svg(page.get_svg_image(text_as_path=0), prefix+name.replace('-','_')+'-')
        svg=re.sub(r'\swidth="\d+"\sheight="\d+"','',svg,count=1)
        if href_prefix:
            svg, nimg = externalize_images(svg, name, out, href_prefix)
        else:
            nimg = 0
        open(os.path.join(out,name+'.svg'),'w',encoding='utf-8').write(svg)
        print(name, 'png', pix.width, 'x', pix.height, 'svg', len(svg), 'external imgs', nimg)
        tmp.close()

if __name__=='__main__': main()
