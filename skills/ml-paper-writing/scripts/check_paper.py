#!/usr/bin/env python3
r"""Programmatic paper check: the rules of the Zhuang Liu lab writing guide and figure & table guide that a script can test.

Phase 2 of the AI paper-checking procedure (github.com/zlab-princeton-internal/ai-paper-checking): every check prints
PASS / FAIL / WARN / INFO with a SEARCHABLE locator (quoted source text), never only a line number. It is a lint: a hit is a
place to look, and judgment rules (story, overclaiming, figure clarity) still need a human or LLM pass.

    check_paper.py main.tex [--pdf main.pdf] [--out report.md] [--textwidth-in 6.5] [--min-refs 60] [--strict]

Reads main.tex and every \input / \include it reaches, the .bib files of \bibliography, and (optional) the compiled PDF
for page-level checks: paragraph lines, abstract lines, widow lines, figure placement, pages without floats, and the printed
size / font / weight / colour of text inside every included figure PDF (needs PyMuPDF: pip install pymupdf).
Rule ids refer to the guides: G.* S.* C.* L.* N.* T.* P.* AP.* SUB.* (writing guide) and FIG:* (figure guide).
"""
import argparse
import collections
import glob
import os
import re
import sys

try:
    import pymupdf as fitz  # PyMuPDF >= 1.24
except ImportError:
    try:
        import fitz
    except ImportError:
        fitz = None

ITEMS = []  # (severity, rule, locator, message)


def item(sev, rule, loc, msg):
    ITEMS.append((sev, rule, loc, msg))


def snippet(text, i, j=None, width=70):
    j = i + 1 if j is None else j
    a = max(0, i - width // 2)
    s = text[a:j + width // 2].replace('\n', ' ')
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:width + 20]


# ---------------------------------------------------------------- reading the source

def strip_comments(t):
    return re.sub(r'(?<!\\)%.*', '', t)


def expand(path, root, seen=None):
    """Return [(file, text_without_comments)] in reading order, following \\input / \\include."""
    seen = seen or set()
    out = []
    if path in seen or not os.path.exists(path):
        return out
    seen.add(path)
    t = strip_comments(open(path, encoding='utf-8', errors='replace').read())
    pos = 0
    for m in re.finditer(r'\\(?:input|include)\{([^}]+)\}', t):
        out.append((path, t[pos:m.start()]))
        n = m.group(1)
        n = n if n.endswith('.tex') else n + '.tex'
        out += expand(os.path.join(root, n), root, seen)
        pos = m.end()
    out.append((path, t[pos:]))
    return out


def load_macros(chunks):
    """\\newcommand{\\name}{value} with no arguments -> value (used to expand number macros)."""
    mac = {}
    for _, t in chunks:
        for m in re.finditer(r'\\(?:re)?newcommand\{?\\([A-Za-z]+)\}?\{((?:[^{}]|\{[^{}]*\})*)\}', t):
            mac[m.group(1)] = m.group(2)
    return mac


def plain(tex, mac):
    """Approximate the rendered text of a LaTeX fragment (citations removed: the guide counts lines without them)."""
    t = re.sub(r'\\cite[a-z]*\*?(\[[^\]]*\])*\{[^}]*\}', '', tex)
    t = re.sub(r'\\[cC]?ref\{[^}]*\}', 'Figure 10', t)
    t = re.sub(r'\\label\{[^}]*\}', '', t)
    for _ in range(3):
        t = re.sub(r'\\([A-Za-z]+)\{\}', lambda m: mac.get(m.group(1), ''), t)
        t = re.sub(r'\\([A-Za-z]+)(?![A-Za-z{])', lambda m: re.sub(r'\\[a-z]+', '', mac.get(m.group(1), '')), t)
    t = re.sub(r'\\[A-Za-z]+\*?(\[[^\]]*\])?', '', t)
    t = re.sub(r'[{}$~^_]', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    return t.strip()


# ---------------------------------------------------------------- text rules

CONTRACTIONS = re.compile(r"\b(?:\w+n't|I'm|I've|I'll|I'd|you're|you've|we're|we've|we'll|we'd|they're|they've|it's|that's|"
                          r"there's|here's|what's|let's|who's|can't|won't)\b", re.I)
SELF_PRAISE = re.compile(r'\b(novel(?:ty)?|critical(?:ly)?|crucial(?:ly)?|great(?:ly)?|remarkabl[ey]|impressive(?:ly)?|groundbreaking|'
                         r'unprecedented|revolutionary|superior|dramatic(?:ally)?|significant(?:ly)?|excellent|outstanding|'
                         r'state[- ]of[- ]the[- ]art|powerful|elegant(?:ly)?|seamless(?:ly)?)\b', re.I)
AI_WORDS = re.compile(r'\b(delve[sd]?|delving|tapestry|testament|pivotal|vital|vibrant|intricate|intricacies|interplay|meticulous(?:ly)?|'
                      r'showcas(?:e|es|ed|ing)|underscor(?:e|es|ed|ing)|highlight(?:s|ed|ing)?|foster(?:s|ed|ing)?|garner(?:s|ed)?|'
                      r'bolster(?:s|ed|ing)?|enhanc(?:e|es|ed|ing)|multifaceted|leverag(?:e|es|ed|ing)|landscape|realm|holistic|'
                      r'harness(?:es|ed|ing)?|unlock(?:s|ed|ing)?|paramount|notably|furthermore|moreover|additionally|'
                      r'utili[sz](?:e|es|ed|ing)|in order to|it is worth noting|it is important to note)\b', re.I)
UNCITED_BELIEF = re.compile(r'\b(commonly (?:assumed|believed|accepted|thought)|widely (?:believed|assumed|accepted|held|thought)|'
                            r'it is (?:well )?known|generally (?:accepted|believed|assumed)|conventional wisdom|most people)\b', re.I)
GENERIC_TITLES = {'analysis', 'applications', 'interpretability', 'results', 'experiments', 'discussion', 'ablations', 'evaluation'}
LONG_VENUES = re.compile(r'(International Conference on Learning Representations|Neural Information Processing Systems|'
                         r'International Conference on Machine Learning|Conference on Computer Vision and Pattern Recognition|'
                         r'Annual Meeting of the Association for Computational Linguistics|Empirical Methods in Natural Language|'
                         r'AAAI Conference|International Joint Conference|North American Chapter|European Conference on Computer Vision|'
                         r'International Conference on Computer Vision|Conference on Language Modeling|Findings of the Association)', re.I)


def body_of(full):
    m = re.search(r'\\begin\{document\}(.*)\\end\{document\}', full, re.S)
    return m.group(1) if m else full


def check_text(full, mac, args):
    body = body_of(full)
    # where the appendix starts (rules apply equally there, AP.1, but some checks report it separately)
    app = body.find('\\appendix')
    main = body if app < 0 else body[:app]

    # L.7 contractions (outside verbatim/url)
    hits = [(m.start(), m.group(0)) for m in CONTRACTIONS.finditer(plain_keep_pos(body))]
    for i, w in hits:
        item('FAIL', 'L.7', f'Search: "{snippet(body, i)}"', f'contraction "{w}": write it out')
    if not hits:
        item('PASS', 'L.7', '-', 'no contractions')

    # L.8 dashes used as punctuation (ranges like 5--8 are counted apart)
    dash_rx = re.compile(r'(?<![\d-])---(?!-)|(?<=[A-Za-z\)\}])\s*--\s*(?=[A-Za-z\\(])|—|–|(?<=\w) - (?=\w)')
    dashes = [m for m in dash_rx.finditer(body) if not _in_math(body, m.start())]
    ranges = re.findall(r'\d\s*--\s*\d', body)
    sev = 'FAIL' if len(dashes) > 2 else ('WARN' if dashes else 'PASS')
    item(sev, 'L.8', f'{len(dashes)} dash(es) as punctuation; {len(ranges)} numeric range(s) with --',
         'the guide allows at most a couple of dashes in the whole paper' if dashes else 'dashes OK')
    for m in dashes:
        item('WARN', 'L.8', f'Search: "{snippet(body, m.start())}"', 'dash used as punctuation: use a comma, colon, parentheses or two sentences')

    # L.5 self-praise words, L.2 AI vocabulary, L.9 uncited beliefs
    for rx, rule, msg in ((SELF_PRAISE, 'L.5', 'objectively-good word describing the work; say what it does instead'),
                          (AI_WORDS, 'L.2', 'AI-sounding or padded word; use the plain word or cut')):
        c = collections.Counter()
        for m in rx.finditer(body):
            if _in_math(body, m.start()) or _in_command_arg(body, m.start()):
                continue
            w = m.group(0).lower()
            c[w] += 1
            if c[w] <= 3:
                if rule == 'L.5' and w.startswith('significant') and re.search(r'statistic|p\s*[<=]', body[m.start() - 60:m.end() + 60]):
                    continue
                item('WARN', rule, f'Search: "{snippet(body, m.start())}"', f'"{m.group(0)}": {msg}')
        if not c:
            item('PASS', rule, '-', 'none found')
    for m in UNCITED_BELIEF.finditer(body):
        sent = _sentence(body, m.start())
        if '\\cite' not in sent:
            item('FAIL', 'L.9', f'Search: "{snippet(body, m.start())}"', 'claim about what is commonly believed with no citation in the sentence')

    # L.6 bold in running text (paragraph titles, captions' first sentence and table headers excluded)
    bold = []
    for m in re.finditer(r'\\textbf\{', body):
        before = body[max(0, m.start() - 400):m.start()]
        if re.search(r'\\caption\{[^}]*$', before) or re.search(r'\\begin\{table', before) or re.search(r'\\item\s*$', before):
            continue
        bold.append(m.start())
    if len(bold) > 10:
        item('WARN', 'L.6', f'{len(bold)} \\textbf in running text', 'bold only where necessary; first few: ' +
             ' | '.join(snippet(body, i, width=40) for i in bold[:5]))

    # L.4 tense: past-tense narration of the authors' own work (judgment: listed as INFO)
    past = list(re.finditer(r'\b[Ww]e (found|showed|observed|trained|ran|used|measured|changed|replaced|gave|tested|ran|saw|obtained|'
                            r'computed|evaluated|noticed|compared|applied|chose)\b', main))
    if past:
        item('INFO', 'L.4', f'{len(past)} sentence(s) narrate our work in the past tense',
             'keep one simple present tense per section; e.g. ' + ' | '.join(snippet(main, m.start(), width=40) for m in past[:4]))

    # SUB.9 leftover author notes
    for rx in (r'\\todoi?\{', r'\\pending\{', r'\bTODO\b', r'\bFIXME\b', r'\bVERIFY\b', r'\bXXX\b', r'\?\?\?', r'\[(?:prepare|add|check|cite)[^\]]{0,40}\]'):
        for m in re.finditer(rx, body):
            item('FAIL', 'SUB.9', f'Search: "{snippet(body, m.start())}"', 'leftover author note or placeholder')

    # T.2 i.e. / e.g. forms; T.3 italic consistency
    for rx, msg in ((r'\bi\.e(?!\.)', '"i.e" without the final period'), (r'\be\.g(?!\.)', '"e.g" without the final period'),
                    (r'\b(?:ie|eg)\.(?=\s)', 'write i.e. / e.g.'), (r'\b(?:i\.e\.|e\.g\.)(?![,~\\])\s', 'i.e. / e.g. without a following comma (US style)')):
        n = [m.start() for m in re.finditer(rx, body)]
        if n:
            item('WARN', 'T.2', f'{len(n)}x, e.g. Search: "{snippet(body, n[0])}"', msg)
    it = len(re.findall(r'\\(?:emph|textit)\{(?:e\.g\.|i\.e\.)\}', body))
    up = len(re.findall(r'(?<!\{)(?:e\.g\.|i\.e\.)', body)) - it
    if it and up:
        item('WARN', 'T.3', f'{it} italic vs {up} upright e.g./i.e.', 'pick one style')

    # T.3 hyphenation variants (same word hyphenated and not)
    words = collections.Counter(w.lower() for w in re.findall(r'[A-Za-z]+(?:-[A-Za-z]+)+', plain(body, mac)))
    flat = plain(body, mac).lower()
    for w, n in words.items():
        alt1, alt2 = w.replace('-', ' '), w.replace('-', '')
        k1, k2 = len(re.findall(r'\b' + re.escape(alt1) + r'\b', flat)), len(re.findall(r'\b' + re.escape(alt2) + r'\b', flat))
        if k1 + k2 and n:
            item('WARN', 'T.3', f'"{w}" x{n} vs "{alt1 if k1 else alt2}" x{k1 or k2}', 'inconsistent hyphenation')

    # T.4 / T.5 paragraph headings: same capitalisation and the same final punctuation
    heads = re.findall(r'\\paragraph\*?\{([^}]*)\}', body)
    if heads:
        dot = sum(h.strip().endswith(('.', '?', ':')) for h in heads)
        if 0 < dot < len(heads):
            item('WARN', 'T.5', f'{dot} of {len(heads)} \\paragraph titles end in punctuation', 'be consistent: ' +
                 ', '.join(h for h in heads if not h.strip().endswith(('.', '?', ':')))[:120])
        title = [h for h in heads if len(h.split()) > 2 and sum(w[:1].isupper() for w in h.split()[1:]) > len(h.split()[1:]) / 2]
        if title and len(title) < len(heads):
            item('WARN', 'T.4', f'{len(title)} paragraph title(s) in Title Case among sentence-case ones', '; '.join(title[:5]))

    # T.1 abbreviations: first occurrence defined, or cited
    seen = set()
    common = {'AI', 'ML', 'PDF', 'URL', 'GPU', 'CPU', 'TMLR', 'ICML', 'ICLR', 'GB', 'TB', 'ID', 'IDS', 'II', 'III', 'IV', 'OK'}
    for m in re.finditer(r'(?<![\\{A-Za-z-])([A-Z][A-Z0-9]{1,}[a-z]?[A-Z]*)(?![a-z])', body):
        a = m.group(1)
        if a in seen or a in common or _in_math(body, m.start()) or _in_command_arg(body, m.start()):
            continue
        seen.add(a)
        ctx = body[max(0, m.start() - 160):m.end() + 160]
        if re.search(r'\(\s*' + re.escape(a) + r'[,;)]', ctx) or re.search(re.escape(a) + r'\s*\(', ctx) or '\\cite' in ctx:
            continue
        item('WARN', 'T.1', f'Search: "{snippet(body, m.start())}"', f'abbreviation "{a}" not spelled out (or cited) at its first use')

    # N.1 precision in prose and in the generated number macros it uses
    for m in re.finditer(r'(?<![\d.])\d+\.\d{2,}(?!\d)', plain_keep_pos(main)):
        if not _in_math(main, m.start()):
            item('WARN', 'N.1', f'Search: "{snippet(main, m.start())}"', f'{m.group(0)}: one decimal is usually enough')
    used = set(re.findall(r'\\([A-Za-z]+)', main))
    many = [(k, v) for k, v in mac.items() if k in used and re.fullmatch(r'-?\d+\.\d{2,}\\?%?', v.strip())]
    if many:
        item('WARN', 'N.1', f'{len(many)} number macro(s) used in the main text print 2+ decimals',
             ', '.join(f'\\{k}={v}' for k, v in many[:12]))
    # N.2 numbers in math vs text
    nm = len(re.findall(r'\$\s*\d+(?:\.\d+)?\s*\$', body))
    if nm:
        item('WARN', 'N.2', f'{nm} bare number(s) in math mode, e.g. Search: "{snippet(body, re.search(r"[$]\s*[0-9]", body).start())}"',
             'write numbers either always in math or never')

    # method-name macro (P.3)
    for name in ('ours', 'method', 'methodname'):
        if name in mac:
            lit = re.sub(r'\\[a-z]+\{|\}', '', mac[name]).strip()
            if lit and len(lit) > 2:
                n = len(re.findall(r'(?<![\\A-Za-z])' + re.escape(lit) + r'(?![A-Za-z])', body))
                if n:
                    item('WARN', 'P.3', f'"{lit}" typed {n}x where \\{name} exists', 'use the macro everywhere')


def plain_keep_pos(t):
    """Blank out commands' names, math and citation keys but keep string positions (so snippets index the source)."""
    t = re.sub(r'\\cite[a-z]*\{[^}]*\}', lambda m: ' ' * len(m.group(0)), t)
    t = re.sub(r'\\(?:label|ref|cref|Cref|eqref|url|href|includegraphics|input|begin|end|usepackage)(\[[^\]]*\])?\{[^}]*\}',
               lambda m: ' ' * len(m.group(0)), t)
    t = re.sub(r'\$[^$]*\$', lambda m: ' ' * len(m.group(0)), t)
    return t


def _in_math(t, i):
    return t.count('$', 0, i) % 2 == 1


def _in_command_arg(t, i):
    left = t[max(0, i - 40):i]
    return bool(re.search(r'\\(?:label|ref|cref|Cref|cite[a-z]*|includegraphics(?:\[[^\]]*\])?|url|href|input|begin|end)\{[^}]*$', left))


def _sentence(t, i):
    a = max(t.rfind('. ', 0, i), t.rfind('\n\n', 0, i))
    b = t.find('. ', i)
    return t[a + 1:(b if b > 0 else i + 200)]


# ---------------------------------------------------------------- structure rules

def check_structure(full, mac, args, chunks):
    body = body_of(full)
    app = body.find('\\appendix')
    main = body if app < 0 else body[:app]
    secs = [(m.start(), m.group(1), m.group(2)) for m in re.finditer(r'\\(section|subsection|subsubsection)\*?\{([^}]*)\}', main)]
    tops = [s for s in secs if s[1] == 'section']
    for pos, kind, title in secs:
        words = len(re.sub(r'\\[A-Za-z]+(\{\})?', 'X', title).split())
        if kind == 'subsubsection':
            item('FAIL', 'S.5', f'Search: "{title}"', 'no subsubsections')
        elif words > 4 and title.lower() not in ('broader impact statement',):
            item('WARN', 'S.5', f'Search: "{title}"', f'{kind} title has {words} words (guide: 1-4); a summarising sentence belongs at the start of the text')
        if title.strip().lower() in GENERIC_TITLES:
            item('WARN', 'S.8', f'Search: "{title}"', 'generic one-word title: name the question or finding')
    # S.11 a section with exactly one subsection
    for k, (pos, kind, title) in enumerate(tops):
        end = tops[k + 1][0] if k + 1 < len(tops) else len(main)
        n = len(re.findall(r'\\subsection\*?\{', main[pos:end]))
        if n == 1:
            item('FAIL', 'S.11', f'Search: "{title}"', 'section with a single subsection')
    # S.1 related work position, S.9 conclusion, S.10 limitations
    names = [t.lower() for _, _, t in tops]
    rel = [i for i, n in enumerate(names) if 'related' in n]
    if rel and rel[0] <= 1:
        item('WARN', 'S.1', f'Search: "{tops[rel[0]][2]}"', 'related work right after the introduction; default is before the conclusion')
    if not any('conclusion' in n for n in names):
        item('WARN', 'S.9', '-', 'no conclusion section; a "Conclusion and discussion" that goes beyond the abstract is the guide default')
    if not any('limitation' in n for n in names) and 'limitation' not in main.lower():
        item('WARN', 'S.10', '-', 'no limitations discussion found')
    # S.3 abstract length estimate from source (the PDF check measures it exactly)
    m = re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}', body, re.S)
    if m:
        n = len(plain(m.group(1), mac))
        lines = n / args.chars_per_line
        item('FAIL' if lines > 17 else 'WARN' if lines > 15 else 'PASS', 'S.3', f'abstract ~{n} characters ~ {lines:.1f} full-width lines',
             'guide: 15-17 single-column lines at most')
    # S.2 paragraph length estimate from source
    for f, t in chunks:
        if 'appendix' in os.path.basename(f) or f.endswith('main.tex') or os.sep + 'tables' + os.sep in f \
                or os.path.basename(f) in ('numbers.tex', 'macros.tex'):
            continue
        for para in re.split(r'\n\s*\n', t):
            p = para.strip()
            if not p or p.startswith(('\\begin{figure', '\\begin{table', '\\section', '\\label', '\\begin{equation', '\\end', '\\bibliography')):
                continue
            p = re.sub(r'\\begin\{(figure|table)\*?\}.*?\\end\{\1\*?\}', '', p, flags=re.S)
            for piece in re.split(r'\\item', p):
                n = len(plain(piece, mac)) / args.chars_per_line
                if n > 9.5:
                    item('FAIL', 'S.2', f'{os.path.basename(f)} | Search: "{plain(piece, mac)[:60]}"', f'paragraph ~{n:.0f} lines (max 9; split it)')
                elif n > 8.5:
                    item('WARN', 'S.2', f'{os.path.basename(f)} | Search: "{plain(piece, mac)[:60]}"', f'paragraph ~{n:.0f} lines (5-8 typical)')
    # C.7 related work length
    if rel:
        a = tops[rel[0]][0]
        b = tops[rel[0] + 1][0] if rel[0] + 1 < len(tops) else len(main)
        paras = [p for p in re.split(r'\\paragraph\*?\{|\n\s*\n', main[a:b]) if len(plain(p, mac)) > 80]
        sev = 'WARN' if len(paras) > 4 else 'PASS'
        item(sev, 'C.7', f'related work: {len(paras)} paragraph(s), ~{sum(len(plain(p, mac)) for p in paras) / args.chars_per_line:.0f} lines',
             'guide: 2-3 solid paragraphs of 6-8 lines; 4 is likely the maximum')
    # AP.2 / AP.7 appendix
    if app >= 0:
        ap = body[app:]
        if len(plain(ap, mac)) / args.chars_per_line > 250 and not re.search(r'\\(tableofcontents|minitoc|startcontents|printcontents|pageref)|Contents', ap[:4000]):
            item('WARN', 'AP.2', 'appendix', 'long appendix without a table of contents at its start')
        if not re.search(r'\\section\*\{\s*(\\Large\s*)?Appendix\s*\}', ap[:3000]):
            item('WARN', 'AP.7', 'appendix', 'start it with \\section*{\\Large Appendix}')
    for m in re.finditer(r'supplementary material', body, re.I):
        item('WARN', 'AP.7', f'Search: "{snippet(body, m.start())}"', 'call it the appendix (the supplementary archive is fine)')
    # P.2 / P.4 / P.5 project hygiene
    root = os.path.dirname(os.path.abspath(args.main))
    prose = [f for f, _ in chunks if f.endswith('.tex') and '/tables/' not in f and os.path.basename(f) not in ('macros.tex', 'numbers.tex')]
    prose = sorted(set(prose))
    if len(prose) > 1:
        item('WARN', 'P.2', f'{len(prose)} prose .tex files', 'one main.tex lets collaborators search the whole paper: ' + ', '.join(os.path.basename(p) for p in prose[:8]))
    roots = [os.path.basename(p) for p in glob.glob(os.path.join(root, '*.tex')) if os.path.basename(p) not in ('macros.tex', 'numbers.tex')]
    if len(roots) > 1:
        item('WARN', 'P.4', f'root .tex files: {", ".join(sorted(roots))}', 'keep only main.tex in the root of the shared project')


# ---------------------------------------------------------------- citations and bibliography

def bib_entries(t):
    """Yield (type, key, body) for every entry, matching braces (entries may close on any line)."""
    for m in re.finditer(r'@(\w+)\s*\{\s*([^,\s]+)\s*,', t):
        if m.group(1).lower() in ('comment', 'string', 'preamble'):
            continue
        depth, i = 1, m.end()
        while i < len(t) and depth:
            depth += {'{': 1, '}': -1}.get(t[i], 0)
            i += 1
        yield m.group(1).lower(), m.group(2), t[m.end():i - 1]


def parse_bib(paths):
    ents = {}
    for p in paths:
        if not os.path.exists(p):
            continue
        t = open(p, encoding='utf-8', errors='replace').read()
        for typ, key, body in bib_entries(t):
            fields = {k.lower(): re.sub(r'\s+', ' ', v.strip().strip('{}"').strip())
                      for k, v in re.findall(r'(\w+)\s*=\s*(\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}|"[^"]*"|\d+)', body)}
            if key in ents:
                item('FAIL', 'C.9', f'bib key {key}', 'duplicate key')
            ents[key] = (typ, fields, p)
    return ents


def check_citations(full, args):
    body = body_of(full)
    root = os.path.dirname(os.path.abspath(args.main))
    bibs = []
    for m in re.finditer(r'\\bibliography\{([^}]+)\}', full):
        bibs += [os.path.join(root, b if b.endswith('.bib') else b + '.bib') for b in m.group(1).split(',')]
    ents = parse_bib(list(dict.fromkeys(bibs)))      # a conditional may name the same file twice
    cites = [(m.start(), m.group(1), [k.strip() for k in m.group(2).split(',')])
             for m in re.finditer(r'\\(cite[a-z]*)\*?(?:\[[^\]]*\])*\{([^}]+)\}', body)]
    keys = {k for _, _, ks in cites for k in ks}
    missing = sorted(k for k in keys if k not in ents)
    for k in missing:
        item('FAIL', 'C.11', f'\\cite{{{k}}}', 'cited key missing from the .bib')
    n = len(keys - set(missing))
    item('PASS' if n >= args.min_refs else 'WARN', 'C.8', f'{n} distinct references cited', f'guide: 60+ (90+ for mainstream topics)')
    unused = sorted(set(ents) - keys)
    if unused:
        item('INFO', 'P.5', f'{len(unused)} unused .bib entries', ', '.join(unused[:20]) + (' ...' if len(unused) > 20 else ''))
    # C.6 space before citations; C.1 citet/citep use; C.1 time order
    for pos, cmd, ks in cites:
        prev = body[max(0, pos - 2):pos]
        if re.match(r'[A-Za-z0-9.,)]$', prev[-1:]) and cmd in ('cite', 'citep', 'citet', 'citealp'):
            item('FAIL', 'C.6', f'Search: "{snippet(body, pos)}"', 'no space between the text and the citation')
        after = body[pos:pos + 200]
        after = after[after.find('}') + 1:] if '}' in after else ''
        if cmd == 'citep' and re.match(r'\s+(show|shows|showed|propose|proposes|proposed|find|finds|found|report|reports|reported|use|uses|'
                                       r'introduce|introduces|argue|argues|demonstrate|demonstrates|observe|observes|train|trains)\b', after):
            item('FAIL', 'C.1', f'Search: "{snippet(body, pos)}"', 'citation is the subject of the sentence: use \\citet')
        sent_start = re.search(r'(?:^|[.!?]\s+|\n\s*\n)$', body[max(0, pos - 3):pos])
        if cmd == 'citep' and sent_start:
            item('WARN', 'C.1', f'Search: "{snippet(body, pos)}"', 'sentence starts with a parenthetical citation: \\citet?')
        if cmd == 'citet' and re.search(r'\(\s*$', body[max(0, pos - 3):pos]):
            item('WARN', 'C.1', f'Search: "{snippet(body, pos)}"', '\\citet inside parentheses: use \\citealp or \\citep')
        years = [int(ents[k][1].get('year', '0')[:4] or 0) for k in ks if k in ents and ents[k][1].get('year', '').isdigit()]
        if len(years) > 1 and years != sorted(years):
            item('WARN', 'C.1', f'\\{cmd}{{{",".join(ks)}}}', f'multiple citations not in time order ({years})')
    # C.9 duplicate papers under two keys; C.4 / C.11 entry format
    norm = collections.defaultdict(list)
    for k, (typ, f, _) in ents.items():
        norm[re.sub(r'[^a-z0-9]', '', f.get('title', '').lower())[:60]].append(k)
        if k not in keys:
            continue
        title = f.get('title', '')
        if not title or not f.get('author') or not f.get('year'):
            item('FAIL', 'C.11', k, 'entry lacks title, author or year')
        if re.search(r'VERIFY|TODO|\?\?|and others', f.get('author', '') + title, re.I) and 'bigbench' not in k:
            item('WARN', 'C.11', k, 'author list incomplete or marked for checking')
        venue = f.get('booktitle', '') + ' ' + f.get('journal', '')
        if LONG_VENUES.search(venue):
            item('WARN', 'C.4', f'{k}: "{venue.strip()[:70]}"', 'use the short venue name (ICLR, NeurIPS, ICML, ACL, EMNLP, CVPR, ...)')
        extra = [x for x in ('pages', 'volume', 'number', 'publisher', 'address', 'editor', 'month') if x in f and typ != 'book']
        if extra:
            item('WARN', 'C.4', k, 'remove ' + ', '.join(extra))
        isarx = 'arxiv' in (venue + f.get('eprint', '') + f.get('archiveprefix', '') + f.get('url', '')).lower()
        if isarx and typ not in ('article',):
            item('WARN', 'C.4', k, f'arXiv paper as @{typ}: use @article with journal = {{arXiv preprint arXiv:XXXX.XXXXX}}')
        if typ == 'article' and re.search(r'conference|proceedings|workshop', venue, re.I):
            item('WARN', 'C.4', k, 'conference paper as @article: use @inproceedings')
        if isarx:
            item('INFO', 'C.4', k, 'arXiv entry: check for a published version (needs a web search; Phase 5)')
    for t, ks in norm.items():
        if t and len(ks) > 1:
            item('FAIL', 'C.9', ', '.join(ks), 'the same title under several keys')


# ---------------------------------------------------------------- figures and tables in the source

def check_floats_source(full, args):
    body = body_of(full)
    root = os.path.dirname(os.path.abspath(args.main))
    labels = []
    for m in re.finditer(r'\\begin\{(figure|table|wrapfigure)\*?\}(.*?)\\end\{\1\*?\}', body, re.S):
        env, t = m.group(1), m.group(2)
        lab = re.findall(r'\\label\{([^}]+)\}', t)
        labels += lab
        ci, gi = t.find('\\caption'), t.find('\\includegraphics')
        if env.startswith('figure') or env == 'wrapfigure':
            if 0 <= ci < gi:
                item('WARN', 'FIG:caption', f'figure {lab[:1]}', 'caption above the figure: captions go below')
        if not re.search(r'\\caption', t):
            item('WARN', 'FIG:caption', f'{env} {lab[:1]}', 'float without a caption')
        cap = re.search(r'\\caption\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}', t)
        if cap and len(cap.group(1)) < 120 and env.startswith('figure'):
            item('INFO', 'FIG:caption', f'{lab[:1]}: "{cap.group(1)[:60]}"', 'short caption; core figures deserve detailed captions')
    for m in re.finditer(r'\\begin\{tabular[x*]?\}(?:\{[^}]*\})?\{((?:[^{}]|\{[^{}]*\})*)\}', body):
        if '|' in m.group(1):
            item('FAIL', 'FIG:table', f'Search: "{m.group(0)[:60]}"', 'vertical lines in a table')
    for f in glob.glob(os.path.join(root, 'tables', '*.tex')):
        t = strip_comments(open(f).read())
        for m in re.finditer(r'\\begin\{tabular[x*]?\}(?:\{[^}]*\})?\{((?:[^{}]|\{[^{}]*\})*)\}', t):
            if '|' in m.group(1):
                item('FAIL', 'FIG:table', f'{os.path.basename(f)}', 'vertical lines in a table')
    refs = set()
    for m in re.finditer(r'\\(?:[cC]ref|ref|autoref|eqref)\{([^}]+)\}', body):
        refs |= {k.strip() for k in m.group(1).split(',')}
    for lab in labels:
        if lab not in refs:
            item('FAIL', 'FIG:ref', lab, 'figure/table never referenced in the text')
    if not re.search(r'\\captionsetup\{[^}]*font\s*=\s*(small|footnotesize|scriptsize)', full) and 'caption' in full:
        item('WARN', 'FIG:caption', 'preamble', 'captions not set smaller than the body (\\captionsetup{font=small} or footnotesize)')
    for m in re.finditer(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+\.(?:png|jpe?g))\}', body, re.I):
        item('WARN', 'FIG:format', m.group(1), 'raster figure: plots and diagrams should be vector PDF')


# ---------------------------------------------------------------- PDF checks

def abstract_first_page(d, b):
    """True for the blocks between the Abstract heading and the first section: the abstract has its own rule (S.3)."""
    y0 = y1 = None
    for x in d['blocks']:
        t = ' '.join(''.join(s['text'] for s in l['spans']) for l in x.get('lines', [])).strip()
        if t.startswith('Abstract'):
            y0 = x['bbox'][1]
        elif re.match(r'^(1\s+)?Introduction', t):
            y1 = x['bbox'][1]
    return y0 is not None and b['bbox'][1] >= y0 and (y1 is None or b['bbox'][1] < y1)


def check_pdf(full, args):
    if not args.pdf:
        return
    if fitz is None:
        item('INFO', 'PDF', args.pdf, 'PyMuPDF not installed: page-level checks skipped (pip install pymupdf)')
        return
    doc = fitz.open(args.pdf)
    sizes = collections.Counter()
    pages = []
    for p in doc:
        d = p.get_text('dict')
        pages.append(d)
        for b in d['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    sizes[round(s['size'], 1)] += len(s['text'].strip())
    body_size = sizes.most_common(1)[0][0]
    # where the main text ends (References heading) and the appendix starts
    ref_page = next((i for i, d in enumerate(pages) for b in d['blocks'] for l in b.get('lines', [])
                     if ''.join(s['text'] for s in l['spans']).strip() in ('References', 'Bibliography')), len(pages))
    caps = {}            # 'Figure 3' -> page
    firstref = {}
    capline = re.compile(r'^(Figure|Table)\s+(\d+|[A-Z]\.\d+)[:.]')
    for i, d in enumerate(pages):
        for b in d['blocks']:
            txt = ' '.join(''.join(s['text'] for s in l['spans']) for l in b.get('lines', []))
            m = capline.match(txt.strip())
            if m:
                caps.setdefault(f'{m.group(1)} {m.group(2)}', i + 1)
                txt = txt[m.end():]
            for r in re.finditer(r'\b(Figure|Table|Fig\.)\s+(\d+)', txt):
                k = f'{"Figure" if r.group(1).startswith("Fig") else r.group(1)} {r.group(2)}'
                firstref.setdefault(k, i + 1)
    for k, pg in sorted(caps.items(), key=lambda x: x[1]):
        if pg > ref_page:
            continue
        fr = firstref.get(k)
        num = int(re.sub(r'\D', '', k.split()[1]) or 0)
        if fr is None:
            item('FAIL', 'FIG:ref', k, 'never referenced in the text (PDF)')
        elif abs(pg - fr) > 1 and num > 2:
            item('WARN', 'FIG:layout', f'{k}: printed p. {pg}, first referenced p. {fr}', 'keep figures within half a page of their first reference')
    float_pages = set(caps.values())
    run = []
    for pg in range(1, ref_page + 1):
        if pg in float_pages:
            if len(run) >= 2:
                item('WARN', 'FIG:rhythm', f'pages {run[0]}-{run[-1]}', 'two or more consecutive pages without a figure or table')
            run = []
        else:
            run.append(pg)
    if len(run) >= 2:
        item('WARN', 'FIG:rhythm', f'pages {run[0]}-{run[-1]}', 'two or more consecutive pages without a figure or table')
    # S.2 paragraph lines, SUB.2 widow lines, S.3 abstract lines, caption size
    widths = []
    for d in pages[:ref_page]:
        for b in d['blocks']:
            for l in b.get('lines', []):
                widths.append(l['bbox'][2] - l['bbox'][0])
    full_w = sorted(widths)[int(0.9 * len(widths))] if widths else 400
    cap_size = None
    abstract_lines = None
    for i, d in enumerate(pages):
        if i >= ref_page:
            break
        for b in d['blocks']:
            ls = [l for l in b.get('lines', []) if ''.join(s['text'] for s in l['spans']).strip()]
            if not ls:
                continue
            spans = [s for l in ls for s in l['spans'] if s['text'].strip()]
            sz = collections.Counter(round(s['size'], 1) for s in spans).most_common(1)[0][0]
            txt = ' '.join(''.join(s['text'] for s in l['spans']) for l in ls)
            if capline.match(txt.strip()):
                cap_size = cap_size or sz
                continue
            if abs(sz - body_size) > 0.3:
                continue
            ys = sorted({round(l['bbox'][1]) for l in ls})
            nlines = len(ys)
            bw = max(l['bbox'][2] for l in ls) - min(l['bbox'][0] for l in ls)
            if bw < 0.6 * full_w:
                continue
            if i == 0 and abstract_first_page(d, b):
                continue
            if nlines > 9:
                item('FAIL', 'S.2', f'p. {i + 1} | Search: "{txt[:60]}"', f'{nlines} rendered lines (max 9): split')
            elif nlines == 9:
                item('WARN', 'S.2', f'p. {i + 1} | Search: "{txt[:60]}"', '9 rendered lines: close to the maximum')
            last = ''.join(s['text'] for s in ls[-1]['spans']).strip()
            if nlines >= 2 and len(last.split()) <= 3 and (ls[-1]['bbox'][2] - ls[-1]['bbox'][0]) < 0.3 * full_w and last[-1:] in '.:?!)':
                item('WARN', 'SUB.2', f'p. {i + 1} | widow line "{last}" after "{txt[-80:-len(last) - 1][-50:]}"', 'shrink the paragraph slightly')
    for i, d in enumerate(pages[:3]):
        blocks = d['blocks']
        for k, b in enumerate(blocks):
            t = ' '.join(''.join(s['text'] for s in l['spans']) for l in b.get('lines', [])).strip()
            if t == 'Abstract' or t.startswith('Abstract'):
                n = 0
                w = 0
                for b2 in blocks[k + (0 if len(t) > 10 else 1):]:
                    t2 = ' '.join(''.join(s['text'] for s in l['spans']) for l in b2.get('lines', [])).strip()
                    if re.match(r'^(1\s+)?Introduction', t2) or capline.match(t2):
                        break
                    ls = b2.get('lines', [])
                    n += len({round(l['bbox'][1]) for l in ls})
                    w = max(w, max((l['bbox'][2] - l['bbox'][0]) for l in ls) if ls else 0)
                abstract_lines = (n, n * w / full_w if full_w else n)
                break
        if abstract_lines:
            break
    if abstract_lines:
        n, eq = abstract_lines
        item('FAIL' if eq > 17 else 'WARN' if eq > 15 else 'PASS', 'S.3', f'abstract prints {n} lines (= {eq:.1f} full-width lines)',
             'guide: 15-17 single-column lines at most')
    if cap_size:
        rel = cap_size / body_size
        item('PASS' if rel <= 0.92 else 'WARN', 'FIG:caption', f'caption {cap_size}pt vs body {body_size}pt',
             'captions should be visibly smaller than the body (footnotesize or small)')
    check_figure_files(full, args, cap_size or body_size)


def check_figure_files(full, args, cap_pt):
    body = body_of(full)
    root = os.path.dirname(os.path.abspath(args.main))
    tw = args.textwidth_in
    done = set()
    for m in re.finditer(r'\\includegraphics(?:\[([^\]]*)\])?\{([^}]+)\}', body):
        opts, name = m.group(1) or '', m.group(2)
        if name in done or '...' in name:
            continue
        done.add(name)
        path = os.path.join(root, name if os.path.splitext(name)[1] else name + '.pdf')
        if not os.path.exists(path) or not path.endswith('.pdf'):
            continue
        w = re.search(r'width\s*=\s*([\d.]*)\s*\\(textwidth|linewidth|columnwidth)', opts)
        wi = re.search(r'width\s*=\s*([\d.]+)\s*(in|cm|mm|pt)', opts)
        if w:
            inc = (float(w.group(1)) if w.group(1) else 1.0) * tw
        elif wi:
            inc = float(wi.group(1)) / {'in': 1, 'cm': 2.54, 'mm': 25.4, 'pt': 72.27}[wi.group(2)]
        else:
            continue
        doc = fitz.open(path)
        pg = doc[0]
        nat = pg.rect.width / 72
        scale = inc / nat if nat else 1
        spans = [s for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['text'].strip()]
        if not spans:
            continue
        eff = sorted(s['size'] * scale for s in spans)
        small = [s for s in spans if s['size'] * scale < 0.6 * cap_pt]
        bold = [s for s in spans if 'bold' in s['font'].lower() or s['flags'] & 16]
        serif = [s for s in spans if re.search(r'times|roman|cmr\d|lmroman|nimbusrom|serif|palatino|georgia', s['font'], re.I)
                 and not re.search(r'cmmi|cmsy|cmex|math|symbol', s['font'], re.I)]

        def gray(c):
            r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
            return abs(r - g) < 12 and abs(g - b) < 12 and 50 < r < 210
        grays = [s for s in spans if gray(s['color'])]
        black = [s for s in spans if s['color'] == 0]
        base = os.path.basename(name)
        med = eff[len(eff) // 2]
        sev = 'FAIL' if eff[0] < 0.6 * cap_pt else 'WARN' if eff[0] < 0.75 * cap_pt else 'PASS'
        item(sev, 'FIG:font-size', f'{base} (printed {inc:.2f} in wide, scale {scale:.2f})',
             f'smallest text {eff[0]:.1f}pt, median {med:.1f}pt vs caption {cap_pt:.1f}pt; {len(small)} of {len(spans)} spans under '
             f'{0.6 * cap_pt:.1f}pt' + (f' e.g. "{small[0]["text"].strip()[:30]}"' if small else ''))
        if len(bold) > 0.25 * len(spans):
            item('WARN', 'FIG:bold', base, f'{len(bold)} of {len(spans)} text spans bold: no bold in diagrams except a few words')
        if serif:
            item('WARN', 'FIG:font', base, f'{len(serif)} span(s) in a serif font ({serif[0]["font"]}): use Helvetica/Arial')
        if grays and not black:
            item('WARN', 'FIG:color', base, 'gray is the darkest text colour: default text to pure black')
        elif len(grays) > 0.3 * len(spans):
            item('INFO', 'FIG:color', base, f'{len(grays)} of {len(spans)} spans gray: keep gray for secondary text only')
        imgs = pg.get_images()
        if imgs:
            item('INFO', 'FIG:format', base, f'{len(imgs)} raster image(s) embedded (fine for photos, not for plots or labels)')


# ---------------------------------------------------------------- report

def report(args):
    order = {'FAIL': 0, 'WARN': 1, 'INFO': 2, 'PASS': 3}
    c = collections.Counter(s for s, *_ in ITEMS)
    out = [f'# Paper check: {os.path.abspath(args.main)}', '',
           '**Every item must be verified by hand: this is a lint with false positives and false negatives.** '
           'Rules: Zhuang Liu lab writing guide and figure & table guide (zlab-princeton-internal).', '',
           f'Summary: FAIL {c["FAIL"]} | WARN {c["WARN"]} | INFO {c["INFO"]} | PASS {c["PASS"]}', '']
    by_rule = collections.defaultdict(list)
    for s, r, loc, msg in ITEMS:
        by_rule[r.split(':')[0] if ':' in r else r.split('.')[0]].append((s, r, loc, msg))
    for grp in sorted(by_rule, key=lambda g: min(order[s] for s, *_ in by_rule[g])):
        out.append(f'## {grp}')
        for s, r, loc, msg in sorted(by_rule[grp], key=lambda x: (order[x[0]], x[1])):
            mark = {'FAIL': '🔴', 'WARN': '🟡', 'INFO': '🔵', 'PASS': '🟢'}[s]
            out.append(f'- {mark} **{s}** `{r}` {loc} — {msg}')
        out.append('')
    text = '\n'.join(out)
    if args.out:
        open(args.out, 'w').write(text)
    print(text)
    return c['FAIL']


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('main')
    ap.add_argument('--pdf')
    ap.add_argument('--out')
    ap.add_argument('--textwidth-in', type=float, default=6.5)
    ap.add_argument('--chars-per-line', type=float, default=100, help='characters per full-width body line (10 pt Times, 6.5 in: ~100)')
    ap.add_argument('--min-refs', type=int, default=60)
    ap.add_argument('--strict', action='store_true', help='exit 1 when any FAIL remains')
    args = ap.parse_args()
    root = os.path.dirname(os.path.abspath(args.main))
    chunks = expand(os.path.abspath(args.main), root)
    full = ''.join(t for _, t in chunks)
    mac = load_macros(chunks)
    check_text(full, mac, args)
    check_structure(full, mac, args, chunks)
    check_citations(full, args)
    check_floats_source(full, args)
    check_pdf(full, args)
    fails = report(args)
    sys.exit(1 if args.strict and fails else 0)


if __name__ == '__main__':
    main()
