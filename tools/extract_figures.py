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
    s=re.sub(r'font-family="[^"]*Arial[^"]*"','font-family="Arial, Helvetica, sans-serif"',s)
    s=re.sub(r'font-family="Nimbus Roman No9 L"','font-family="Georgia, serif"',s)
    s=re.sub(r'<tspan([^>]*)>([^<]*)</tspan>', lambda m:'<tspan'+m.group(1)+'>'+(m.group(2) if m.group(2).endswith(' ') else m.group(2)+' ')+'</tspan>', s)
    s=re.sub(r'\bid="([^"]+)"', lambda x:'id="'+prefix+x.group(1)+'"', s)
    s=re.sub(r'url\(#([^)]+)\)', lambda x:'url(#'+prefix+x.group(1)+')', s)
    s=re.sub(r'(xlink:href|href)="#([^"]+)"', lambda x:x.group(1)+'="#'+prefix+x.group(2)+'"', s)
    return s

def main():
    pdf, out, prefix, regions = sys.argv[1], sys.argv[2], sys.argv[3], json.loads(sys.argv[4])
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
        open(os.path.join(out,name+'.svg'),'w',encoding='utf-8').write(svg)
        print(name, 'png', pix.width, 'x', pix.height, 'svg', len(svg))
        tmp.close()

if __name__=='__main__': main()
