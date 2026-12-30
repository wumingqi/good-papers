#!/usr/bin/env python3
"""Normalize PDF-exported SVG math glyphs so browsers render them reliably.
PyMuPDF emits Unicode Mathematical Alphanumeric Symbols (e.g. &#x1d459; for italic l)
with font-family="NewTXMath", which is not installed on most machines and causes
font substitution / glyph shift issues. This script:
  1) maps those symbols to plain ASCII/Greek via NFKC (font-style="italic" is already set),
  2) replaces NewTXMath with a standard serif font stack.
Usage: python3 normalize_svg_math.py <svg-file> [...]
"""
import sys, re, html, unicodedata

def convert(m):
    tag = m.group(0)
    # decode numeric entities only within <text> content
    def repl_char(ch):
        if 0x1D400 <= ord(ch) <= 0x1D7FF:
            norm = unicodedata.normalize('NFKC', ch)
            if len(norm) == 1 and ord(norm) < 0x1D400:
                return norm
        return ch
    body = re.sub(r'<tspan([^>]*)>(.*?)</tspan>',
                  lambda t: '<tspan' + t.group(1) + '>' +
                            html.escape(''.join(repl_char(c) for c in html.unescape(t.group(2))),
                                        quote=False) + '</tspan>',
                  tag, flags=re.S)
    return body

def normalize_fonts(s):
    math_fonts = ('NewTXMath', 'Computer Modern', 'TeXGyreTermesX', 'txmiaX', 'txsys',
                  'Nimbus Roman', 'Nimbus Roman No9 L', 'Latin Modern Math', 'STIX')
    sans_fonts = ('Nimbus Sans L', 'Arial', 'Helvetica', 'Liberation Sans')
    def rep(m):
        fam = m.group(1)
        if any(f.lower() in fam.lower() for f in math_fonts):
            return 'font-family="Times New Roman, Georgia, serif"'
        if any(f.lower() in fam.lower() for f in sans_fonts):
            return 'font-family="Arial, Helvetica, sans-serif"'
        return m.group(0)
    return re.sub(r'font-family="([^"]+)"', rep, s)

def main():
    for path in sys.argv[1:]:
        s = open(path, encoding='utf-8').read()
        out = re.sub(r'<text\b[^>]*>.*?</text>', convert, s)
        out = normalize_fonts(out)
        changed = out.count('Times New Roman, Georgia, serif')
        open(path, 'w', encoding='utf-8').write(out)
        print(path, 'normalized text elements:', changed)

if __name__ == '__main__':
    main()
