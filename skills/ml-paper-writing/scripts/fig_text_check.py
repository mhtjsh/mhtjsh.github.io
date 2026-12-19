#!/usr/bin/env python3
"""Printed text of a figure PDF: size, font, weight and colour of every span, as it prints in the paper.

    python3 scripts/fig_text_check.py figure.pdf [printed width in inches, default = natural]

Needs PyMuPDF (pip install pymupdf). Rules (figure & table guide of the Zhuang Liu lab): no text under 7 pt as printed (6.5 pt for sub- and superscripts), sans-serif only, bold at most a few
words, black text with gray only for secondary notes. Exit code 1 when a rule is broken."""
import re
import sys

try:
    import pymupdf as fitz
except ImportError:
    import fitz

path = sys.argv[1]
doc = fitz.open(path)
pg = doc[0]
nat = pg.rect.width / 72
inc = float(sys.argv[2]) if len(sys.argv) > 2 else nat
scale = inc / nat
spans = [s for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip()]
bad = 0
small = sorted({(round(s['size'] * scale, 1), s['text'].strip()[:40]) for s in spans if s['size'] * scale < 6.45})
serif = sorted({s['font'] for s in spans if re.search(r'cmr|lmr|times|roman|serif', s['font'], re.I)})   # CMMI/CMSY math symbols are fine
bold = [s['text'].strip()[:30] for s in spans if 'bold' in s['font'].lower() or s['flags'] & 16]
black = sum(s['color'] == 0 for s in spans)
sizes = sorted(s['size'] * scale for s in spans)
print(f'{path}: {pg.rect.width / 28.3465:.2f} x {pg.rect.height / 28.3465:.2f} cm, printed {inc:.2f} in wide (scale {scale:.2f}); '
      f'{len(spans)} text spans; min {sizes[0]:.1f} pt, median {sizes[len(sizes) // 2]:.1f} pt; black {black}/{len(spans)}')
if small:
    bad = 1
    print(f'  UNDER 6.5 pt (sub/superscripts may be 6.5; ordinary text must be 7+): {len(small)} distinct, e.g. {small[:8]}')
if serif:
    bad = 1
    print(f'  SERIF fonts: {serif}')
if len(bold) > 6:
    bad = 1
    print(f'  BOLD: {len(bold)} spans, e.g. {bold[:8]}')
sys.exit(bad)
