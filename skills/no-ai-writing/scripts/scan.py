#!/usr/bin/env python3
"""Lint prose for patterns associated with LLM-generated text.

Usage:
    scan.py FILE [FILE ...]
    cat draft.txt | scan.py
    scan.py --paper main.tex        LaTeX commands, math, comments and citations blanked; adds the paper rules

Patterns come from Wikipedia's "Signs of AI writing" guide. A hit is a prompt
to ask "what is the specific thing I mean here?", not proof of anything.
Exit code is always 0 unless --strict is given and hits exist.
"""
import re
import sys
from collections import Counter

# (category, label, regex, note)
P = []


def add(cat, label, rx, note=""):
    P.append((cat, label, re.compile(rx, re.I | re.M), note))


# --- significance / legacy / puffery
add("significance", "significance phrase",
    r"\b(stands? as|serves? as|is a testament|a testament to|is a reminder|plays? an? (?:crucial|pivotal|vital|key|significant) role|"
    r"(?:crucial|pivotal|vital|key) (?:role|moment)|key turning point|indelible mark|deeply rooted|focal point|"
    r"evolving landscape|(?:rapidly )?changing landscape|setting the stage for|paves? the way|opens? (?:new )?(?:avenues|doors)|"
    r"(?:underscores?|highlights?|reflects?) (?:its|the|their) (?:importance|significance|broader)|broader (?:context|implications|landscape))\b",
    "state the concrete consequence or cut")
add("significance", "legacy/enduring", r"\b(enduring|lasting) (?:legacy|impact|influence)\b|\bsymboli[sz]ing its\b")
add("significance", "shaped discussions", r"\b(?:has|have) shaped (?:conversations|discussions|debate)\b")
add("significance", "notability padding",
    r"\b(independent coverage|(?:local|regional|national) media outlets|trade publications|(?:cited|featured|profiled) in)\b",
    "say what the source said")
add("significance", "online presence", r"\b(?:maintains?|has) (?:an? )?(?:active|strong) (?:social media|digital|online) presence\b")
add("significance", "challenges formula",
    r"\bdespite (?:its|these|the) [^.]{0,80}(?:faces?|challenges)\b|\bfuture (?:outlook|prospects)\b|\bchallenges and (?:legacy|future)\b",
    "list the specific limitations instead")
add("significance", "'X and Y recognition' heading", r"^#*\s*awards and recognition\s*$", "")

# --- vague attribution / association
add("vague", "vague attribution",
    r"\b(industry reports|observers (?:have )?(?:noted|cited)|experts (?:argue|say|agree)|some critics|studies (?:have )?(?:shown|show|suggest)|"
    r"(?:recent )?(?:research|work) suggests|it is (?:well )?known that|researchers agree|widely (?:interpreted|regarded|believed))\b",
    "name the source and what it said")
add("vague", "vague association", r"\b(?:in connection (?:with|to)|connected (?:with|to)|in association with|associated with)\b",
    "state the actual relationship (or correlation + effect size)")
add("vague", "source-availability hedge",
    r"\b(?:specific details are (?:limited|scarce)|not widely (?:available|documented|disclosed)|(?:in|from) the (?:provided|available) (?:sources|search results)|"
    r"based on (?:the )?available information|does not (?:by itself )?establish)\b",
    "say once what you checked and did not find")
add("vague", "corrective framing",
    r"\bshould be (?:treated|presented|read|understood|interpreted) as [^.]{0,60}rather than\b|\bshould not be confused with\b")
add("vague", "'important to note'", r"\b(?:it(?:'s| is) (?:important|worth) (?:to )?(?:note|noting|mention)|it should be noted)\b", "just state it")

# --- vocabulary
VOCAB = ("delve[sd]?|delving|tapestry|testament|pivotal|crucial|vital|vibrant|intricate|intricacies|interplay|meticulous(?:ly)?|robust|"
         "showcas(?:e|es|ed|ing)|underscor(?:e|es|ed|ing)|highlight(?:s|ed|ing)|fostering|foster(?:s|ed)?|garner(?:s|ed)?|bolster(?:s|ed|ing)?|"
         "enhanc(?:e|es|ed|ing)|enduring|multifaceted|leverag(?:e|es|ed|ing)|deep dive|valuable insights?|emphasi[sz]ing|"
         "nestled|groundbreaking|renowned|diverse array|rich (?:cultural )?(?:heritage|tapestry)|commitment to|"
         "dependable|prioriti[sz]e[sd]?|quietly|universally")
add("vocab", "AI vocabulary", r"\b(?:" + VOCAB + r")\b", "use the plain word")
add("vocab", "landscape (abstract)", r"\b(?:the|a|an|this|that|evolving|changing|modern|current) (?:\w+ )?landscape\b")
add("vocab", "sentence-initial Additionally", r"(?:^|[.!?]\s+)Additionally,", "")
add("vocab", "boasts", r"\bboasts?\b", "use 'has'")
add("vocab", "stiff verb", r"\b(?:utili[sz]e[sd]?|utili[sz]ing|authored|relocated|attempted|passed away|commenced)\b", "use/wrote/moved/tried/died")
add("vocab", "grok-style science words", r"\b(?:causal|empirical|correlat(?:e|es|ed|ion))\b", "only keep when literally accurate")

# --- constructions
add("construct", "copula avoidance", r"\b(?:serves as|stands as|functions as|operates as|marks the|represents a|refers to)\b", "is / are / has")
add("construct", "not only..but", r"\bnot only\b[^.]{0,120}\bbut (?:also )?", "state the positive claim")
add("construct", "not just X, but Y", r"\b(?:it(?:'s| is)|this is|that(?:'s| is)) not (?:just|merely|simply|only) [^.]{0,80}[,;:—-]\s*(?:it(?:'s| is)|but)\b")
add("construct", "it's not X, it's Y", r"\b(?:it|this|that|which)(?:'s| is| isn't| is not)\b[^.]{0,40}\bnot\b[^.]{0,60}[,;—-]\s*(?:it|this|that)(?:'s| is)\b")
add("construct", "no X no Y just Z", r"\bno [a-z ]{2,25}, no [a-z ]{2,25},? (?:just|only)\b")
add("construct", "rather than (contrast)", r"\b[^.]{3,60}, rather than [^.]{3,60}\.", "check this is a real contrast")
add("construct", "-ing tail", r",\s+(?:highlighting|underscoring|emphasi[sz]ing|ensuring|reflecting|symboli[sz]ing|contributing to|cultivating|fostering|encompassing|enhancing|showcasing|demonstrating the)\b[^.]{0,100}\.",
    "end the sentence at the fact")
add("construct", "triplet", r"\b[\w-]+, [\w-]+,? and [\w-]+\b(?=[.;])", "only if there really are three")
add("construct", "closing summary", r"(?:^|[.!?]\s+|\n\s*)(?:in summary|in conclusion|overall|to summari[sz]e),", "delete restatement")
add("construct", "grand opener", r"\b(?:in today's (?:\w+ ){0,3}(?:world|landscape|era)|throughout history|in the (?:ever-)?(?:rapidly )?evolving (?:world|field|landscape))\b")
add("construct", "tapestry-style analogy", r"\b(?:like a (?:symphony|tapestry|dance)|the beating heart of|a (?:rich )?tapestry of|a symphony of)\b", "use an analogy with a checkable mapping")

# --- chatbot leaks
add("leak", "chatbot phrase",
    r"\b(?:i hope this helps|certainly!|of course!|you(?:'|’)re absolutely right|let me know if|would you like me to|is there anything else|here(?:'s| is) a (?:revised|rewritten|concise)|as an ai language model|as a large language model|"
    r"as of my last (?:knowledge|training) (?:update|cutoff)|up to my last training|i(?:'m| am) sorry, but)\b")
add("leak", "placeholder", r"INSERT_[A-Z_]+|\[(?:insert|your|name|date)[^\]]*\]|\b20\d\d-xx-xx\b|\bxx-xx\b")
add("leak", "tracking/artifact", r"utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com|contentReference\[oaicite:\d+\]|:contentReference")
add("leak", "compliance self-praise",
    r"\b(?:ensur(?:ed|ing) (?:that )?[^.]{0,40}(?:adheres?|complian)|while preserving|in compliance with|encyclopedic tone|neutral tone|improved (?:clarity|flow)|clarity and flow)\b")

# --- formatting
add("format", "markdown bold", r"\*\*[^*\n]{2,80}\*\*", "use sparingly; none in plain-text/LaTeX targets")
add("format", "inline-header list", r"^\s*(?:[-*•]|\d+\.)\s+\*\*[^*]+?:?\*\*\s*:?\s*\S", "prefer prose")
add("format", "emoji", r"[\U0001F300-\U0001FAFF☀-➿]", "")
add("format", "curly quotes", r"[“”‘’]", "use straight quotes if the target does")
add("format", "title-case heading", r"^#{1,6}\s+(?-i:(?:[A-Z][a-z]+\s+){2,}[A-Z][a-z]+)\s*$", "sentence case")
add("format", "spaced em dash", r"\s—\s|\s–\s", "")
add("format", "markdown fence/divider", r"^```|^\s*-{3,}\s*$")

# --- report voice (patterns readers flagged in technical drafts)
add("voice", "talk about the document",
    r"\b(?:this (?:section|paper|appendix|document|report) (?:presents|describes|provides|gives an overview|outlines|discusses)|the appendix (?:holds|contains|provides)|"
    r"the (?:rest|remainder) of (?:this|the) (?:paper|document|report) is (?:organi[sz]ed|structured)|appears only in the appendix|as mentioned (?:above|earlier|previously)|in what follows)\b",
    "say the thing; a contents list does the rest")
add("voice", "aphorism: counts what X, not what Y", r"\b(?:counts|measures|shows|describes|records|is about) what [^.,;]{3,50}, not (?:what|how|the)\b", "give the reason in plain words or cut")
add("voice", "one X serves every Y", r"\bone (?:\w+ ){1,2}(?:serves|covers|fits|handles|rules) (?:every|all|each)\b", "say what was done")
add("voice", "is and is not", r"\b(?:was or was not|were or were not|is and is not|does and does not|can and cannot)\b", "one side is usually enough")
add("voice", "log wording", r"\b(?:at the time of writing|judged pass|still running|where finished|sample file|state: ?(?:done|finished))\b", "a reader sees a result, not a run")

# --- only with --paper (Zhuang Liu lab writing guide, rules L.5 to L.9)
PAPER = [(c, l, re.compile(rx, re.I | re.M), n) for c, l, rx, n in (
    ("paper", "contraction", r"\b\w+n't\b|\b(?:it|that|there|let|what|here)'s\b|\b(?:we|they|you)'(?:re|ve|ll)\b", "write it out"),
    ("paper", "dash as punctuation", r"(?<!-)---(?!-)|(?<=[a-z\)]) ?-- ?(?=[a-z\(])|(?<=\w) - (?=\w)", "comma, colon, brackets or two sentences"),
    ("paper", "praise for own work", r"\b(?:novel|groundbreaking|remarkabl[ey]|impressive(?:ly)?|unprecedented|powerful|elegant(?:ly)?|superior|state-of-the-art)\b", "say what it does"),
    ("paper", "belief without a source", r"\b(?:commonly|widely|generally) (?:believed|assumed|accepted|held|known)\b|\bconventional wisdom\b", "cite it or drop it"),
)]
DASH = re.compile("—")


def delatex(t):
    """Blank LaTeX comments, math, citations, references and command names; line numbers stay valid."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    for rx in (r"(?<!\\)%.*", r"\\(?:cite\w*|[cC]?ref|eqref|label|input|includegraphics|url|bibliography\w*)\*?(?:\[[^\]]*\])*\{[^}]*\}", r"\$[^$]*\$",
               r"\\begin\{(equation|align|tabular)\*?\}.*?\\end\{\1\*?\}", r"\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])?", r"\\[A-Za-z]+\*?"):
        t = re.sub(rx, blank, t, flags=re.S if "tabular" in rx else 0)
    return t


def words(t):
    return len(re.findall(r"\b\w+\b", t))


def scan(text, name, paper=False):
    if paper:
        text = delatex(text)
    lines = text.splitlines()
    hits = []
    for cat, label, rx, note in P + (PAPER if paper else []):
        for m in rx.finditer(text):
            ln = text.count("\n", 0, m.start()) + 1
            snippet = lines[ln - 1].strip()
            if len(snippet) > 110:
                s = max(0, m.start() - text.rfind("\n", 0, m.start()) - 1 - 40)
                snippet = "..." + lines[ln - 1][s:s + 100].strip() + "..."
            hits.append((ln, cat, label, m.group(0)[:60].replace("\n", " "), note, snippet))
    hits.sort()
    w = max(words(text), 1)
    dashes = len(DASH.findall(text))
    print(f"== {name}: {w} words, {len(hits)} hits")
    for ln, cat, label, g, note, snip in hits:
        tail = f"  -> {note}" if note else ""
        print(f"  L{ln:<4} [{cat}/{label}] {g!r}{tail}")
    c = Counter(h[1] for h in hits)
    dens = 1000 * len(hits) / w
    print(f"  by category: {dict(c)}")
    print(f"  hits per 1000 words: {dens:.1f}   em dashes per 1000 words: {1000*dashes/w:.1f}")
    verdict = "low" if dens < 8 else "moderate" if dens < 20 else "high"
    print(f"  tell density: {verdict} (a lint, not a verdict; fix the missing specifics, not just the words)")
    return len(hits)


def main(argv):
    strict, paper = "--strict" in argv, "--paper" in argv
    files = [a for a in argv if not a.startswith("--")]
    total = 0
    if files:
        for f in files:
            with open(f, encoding="utf-8", errors="replace") as fh:
                total += scan(fh.read(), f, paper)
    else:
        total += scan(sys.stdin.read(), "<stdin>", paper)
    return 1 if strict and total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
