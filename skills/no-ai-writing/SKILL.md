---
name: no-ai-writing
description: Write and edit prose so it does not read as AI-generated, and so scientific papers follow ML-paper best practice. Use whenever drafting, rewriting, reviewing or de-slopping text meant for people - papers, abstracts, introductions, reports, READMEs, docs, emails, blog posts, explanations, analogies - or when the user says "no AI writing", "sound human", "remove AI tone", "de-slop", "humanize", or asks for a paper/abstract/intro. Combines Wikipedia's "Signs of AI writing" field guide, Neel Nanda's "Highly Opinionated Advice on How to Write ML Papers", the language rules of the Zhuang Liu lab writing guide, and patterns that readers flagged in real drafts.
---

# no-ai-writing

Two jobs in one skill:

1. **Avoid the tells.** Do not produce the patterns that mark text as LLM output (catalog in `references/ai-patterns.md`).
2. **Write the paper properly.** For scientific / ML writing, follow the narrative-and-evidence method in `references/ml-paper-guide.md`.

Sources: Wikipedia "Wikipedia:Signs of AI writing" (+ its /Style subpage); Neel Nanda, "Highly Opinionated Advice on How to Write ML Papers" (AI Alignment Forum, 12 May 2025); Zhuang Liu, [writing guide](https://github.com/zlab-princeton-internal/writing-guide) (Princeton); and drafts of ours that a reader sent back. For papers, use this with the `ml-paper-writing` skill, which covers structure, figures and checking.

## The one idea underneath everything

LLMs regress to the mean. They replace specific, unusual, checkable facts with generic, positive, important-sounding statements that could apply to any topic. **The cure is specificity, not synonym-swapping.** A sentence passes when it contains something only this subject, this experiment, or this author could have said: a number, a name, a mechanism, a date, a limitation.

Corollary from the Wikipedia guide: the surface signs are symptoms. Deleting "pivotal" while leaving the empty claim behind just makes the text harder to detect, not better. Fix the underlying problem (no evidence, no specifics, unsupported significance), then the tells go away.

## Workflow

1. **Before drafting**, know the claim. For scientific text write down: the 1-3 concrete claims, the evidence for each, why a reader should care, and the limitations. If you cannot, ask the user or say what is missing. Do not fill the gap with fluent filler.
2. **Draft plainly.** Default to short, concrete sentences with the real subject and a plain verb. Use `is`, `are`, `has`.
3. **Scan.** Run `python3 scripts/scan.py <file>` from this skill's folder (or pipe text on stdin; add `--paper` for LaTeX and papers: it strips commands and also checks contractions, dashes, self-praise, uncited beliefs and document talk). It flags vocabulary, constructions and formatting from the catalog and prints a density score. It is a lint, not a verdict: a hit is a prompt to ask "what is the specific thing I mean here?"
4. **Rewrite flagged spots** by recovering the missing fact, or cutting the sentence if there is none. Re-scan.
5. **Verify facts and citations.** Every reference must be real, with a DOI/URL/page that resolves to that exact work and supports the claim. Never invent citations, numbers, quotes or sources.
6. **Report honestly.** Tell the user what you changed and anything you could not substantiate. Do not claim text is "undetectable" - detectors and humans are both unreliable, and that is not the goal. Clear, specific, honest writing is.

## Hard rules (always apply)

**Content**
- No significance padding: never say a thing "highlights/underscores/reflects/marks a pivotal/crucial/key moment/role/turning point", "is a testament to", "plays a vital role", "shapes the broader landscape". State the actual consequence or cut it.
- No superficial "-ing" tails that bolt analysis onto a fact ("..., highlighting its importance", "..., ensuring a robust foundation", "..., contributing to the field").
- No vague attribution ("experts argue", "observers note", "studies show", "some critics say"). Name the source and what it said, or drop the claim. Do not inflate one source into "several".
- No vague association ("connected with", "associated with", "in connection to") where you can state the real relationship ("was CEO of").
- No inflated notability: do not list that something was "covered by major outlets" without saying what the coverage said.
- No "Challenges and future prospects" formula ("Despite its X, it faces challenges... Looking ahead, it remains poised to..."). If there are real limitations, state each one concretely.
- No unsupported disclaimers filling gaps ("specific details are scarce", "not widely documented", "based on available information"). If you do not know, say what you checked and what you did not find, once, plainly.
- No "should be treated as X rather than Y" corrective framing, and no "should not be confused with" asides unless confusion is real and documented.
- No made-up certainty, and no made-up hedging either. Calibrate each claim to its evidence (see ML guide: existence proof / systematic / hedged / narrow / guarantee).

**Language**
- Avoid the overused vocabulary: delve, tapestry, testament, pivotal, crucial, vital, vibrant, intricate/intricacies, interplay, landscape (abstract), meticulous, robust, showcase, underscore, highlight (verb), foster, garner, bolster, enhance, enduring, align with, leverage, multifaceted, "deep dive", "valuable insights", "Additionally,". See the full era-by-era list in the catalog. Grok-style fake-science words (causal, empirical, correlate) count too when they are decoration.
- Prefer the plain verb: `is`, `are`, `has`, `uses`, `wrote`, `moved`, `tried`, `died` over `serves as`, `stands as`, `boasts`, `features`, `utilizes`, `authored`, `relocated`, `attempted`, `passed away`.
- Keep legitimate qualifiers and definite statements where the evidence supports them (very, perhaps, tends to, the first, the only). Stripping them all is its own tell.
- Do not default to "not just X, but Y" / "It's not X, it's Y" / "no X, no Y, just Z" / "Y rather than X" parallelisms, nor "not only... but also...".
- No reflexive triplets ("fast, reliable, and scalable"; three parallel phrases per sentence). Use the number of items there actually are.
- Vary sentence length naturally. Not everything 8-20 words, not everything the same cadence. Do not swap to commas and periods only just to avoid dashes either.
- Em dashes: use sparingly and with normal typography (no spaced dashes for punch). Do not use them as a general-purpose comma.
- Do not rotate synonyms to avoid repeating a word (elegant variation). Repeat the precise term; in science, a changed term implies a changed concept.
- No sign-off summaries: "In summary", "In conclusion", "Overall" paragraphs that restate what was just said. (Nanda: conclusions are often useless; the intro already did it.)

**Formatting**
- Sentence case headings, not Title Case. No emoji in headings or bullets. Straight quotes/apostrophes unless the target style requires otherwise.
- Prose by default. Do not turn paragraphs into bold-lead-in bullet lists ("**Key point:** ..."). Use lists only for genuinely parallel items.
- Boldface rarely. Never bold every instance of a term, never "key takeaways" bolding.
- No Markdown (`**`, `#`, backticks, `---`) in plain-text, wiki, LaTeX or journal targets. No leaked tool artifacts (`contentReference[oaicite:..]`, `utm_source=chatgpt.com`, `INSERT_..._HERE`, `[citation needed]` placeholders).
- No rigid outline: do not add "Conclusion", "Challenges", "Future outlook", "Awards and recognition" sections by reflex.
- No chatbot talk inside deliverables: "I hope this helps", "Certainly!", "Let me know if...", "Would you like...", "As an AI language model", "as of my last knowledge update", knowledge-cutoff disclaimers.
- No procedural self-congratulation in summaries/commit messages/changelogs ("ensured compliance with best practices, improved clarity and flow while preserving ..."). Say what changed.

**Analogies and explanations**
- An analogy must carry a specific, checkable mapping (this part corresponds to that part, and here is where it breaks). Cut decorative ones ("like a symphony", "a tapestry of", "the beating heart of").
- Do not open with grand framing ("In today's rapidly evolving landscape of...", "Throughout history..."). Start with the subject.
- Do not announce importance ("It's important to note that", "It is worth noting"). Just state the thing.
- Do not set up and knock down a straw misconception to sound insightful.
- No promotional / travel-brochure register ("nestled in the heart of", "rich cultural heritage", "groundbreaking", "renowned", "diverse array", "commitment to"). Describe, with facts.
- No "maintains an active social media presence", "cited in major media" style filler.

**Report voice** (the tells readers noticed in our own technical drafts; pairs in `references/examples.md`)
- No talk about the document: "This section presents", "The appendix holds what is needed to read, check and reproduce", "it appears only in the appendix". Say the thing, or let a contents list do the work.
- No aphorism at the end of a paragraph: "X counts what a code spends, not what it carries." If it explains something, give the reason in plain words; if it only sounds good, delete it.
- No announced virtues: "One protocol covers every family, so the comparison is fair." Say what was done; the reader decides whether it is fair.
- No stacked "so": "so the code is ordered", "so all steps are written at once", "so one model can be read at every size" in one paragraph. Keep the one that needs a reason.
- No "are and are not" symmetry ("was or was not trained", "what it does and does not show") where one side is enough.
- Do not repeat the same three numbers in the abstract, the introduction, the section, the caption and the conclusion. After the introduction, point to the table.
- No log wording in finished work: "finished", "at the time of writing", "judged pass", "final checkpoint (u 57k)", status columns, file labels. The reader sees a result, not a run.
- Short declarative sentences in a row, each the same length and each starting with "The", read as generated even when every word is plain. Join two, or ask a question.

## Scientific and ML paper writing, in brief

Full detail in `references/ml-paper-guide.md`. Essentials:

- A paper is a **narrative**: 1-3 specific, novel, cohesive claims (What?), rigorous evidence (Why believe it?), and motivation/impact (So what?). Compress first, then expand: abstract -> bullet outline -> intro -> full draft, with a feedback pass at every stage.
- **Inform, do not persuade.** No overclaiming, no hiding limitations, no hype. Match claim strength to evidence.
- **Precision, not obfuscation.** Plain language; jargon only where it is the precise term. Define key terms; readers have less context than you think (illusion of transparency).
- Abstract (cold-start reader): true context sentence -> the gap/need -> the contribution -> clarifying detail -> evidence with a concrete metric -> why it matters and the standard of evidence. One idea per sentence.
- Intro (extended abstract): context -> technical background (cite liberally) -> main claim -> evidence summary -> impact -> bulleted contributions. Be explicit about what is novel vs prior work.
- Evidence: distinguish hypotheses, red-team your own result, ablate, use strong baselines, flag cherry-picking and post-hoc analysis, prefer one decisive experiment to many mediocre ones, use diverse lines of evidence, stricter thresholds than p<.05 for surprising findings, share code.
- Figures and captions are first-class: each figure has one takeaway; a reader should understand it from figure + caption alone; no red/green as the only distinction.
- Limitations are mandatory and specific. Related work is short and mostly handled in the intro. Appendices hold the full detail.
- Language rules of the Zhuang Liu lab guide: cut any word you can; no contractions; at most a couple of dashes in a whole paper; no praise words for your own work (novel, critical, powerful); simple present; a mix of long and short sentences; a belief called common needs a citation.
- Paragraphs of 5 to 8 printed lines, abstract at most 15 to 17.
- Time budget: spend comparable effort on abstract, intro, figures, and everything else.

## Calibration (so you do not over-correct)

From the Wikipedia guide's own caveats:
- Individual signs are weak. One "crucial" is not evidence of anything; density and co-occurrence are. Do not mangle good sentences to dodge a single word.
- These are **not** reliable indicators of AI: perfect grammar, formal/"fancy" prose, mixed casual and formal register, bland prose, a transition word on its own, unsourced content, correct markup.
- Human writing really does contain simple `is/has` phrases, plain verbs, superlatives where warranted, qualifiers and intensifiers, and mildly wordy constructions ("in order to", "as a result of"). Writing with these is a good sign.
- Patterns drift by model generation (e.g. "delve" faded after 2024; later models lean on "challenge", "foster", "leverage", "practical", "steady", very short even sentences, and corrective "rather than" framing). Treat the lists as a snapshot and trust the underlying principle (generic, positive, vague, formulaic) over any word list.
- Do not use this skill to accuse other people of using AI. It is for improving text you are writing or editing.

## Files

- `references/ai-patterns.md` - full catalog of patterns from Wikipedia, grouped by content / language / style / markup / citations / communication / historical, with the era-by-era vocabulary lists and fixes.
- `references/ml-paper-guide.md` - structured notes on Neel Nanda's ML paper advice, plus a paper checklist and an abstract template.
- `references/examples.md` - before / after pairs, most from technical writing.
- `scripts/scan.py` - regex linter for the patterns above; `--paper` for LaTeX sources.
