---
name: ml-paper-writing
description: Write, restructure, review or edit a machine-learning paper, its figures, tables, appendix and bibliography, and check it before submission. Use for drafting or revising any paper, abstract, introduction, caption, results table or appendix, for making or fixing paper figures and diagrams, and for a pre-submission check (rule checker script, section reviews, reference verification, scoring against published papers). Combines Neel Nanda's advice on ML papers, the Zhuang Liu lab writing, figure, checking, peer-review and rating guides, and lessons from real revisions.
---

# Writing an ML paper

Read the part you need:

| You are about to | Read |
|---|---|
| decide the story, outline, draft | sections 1 to 3 below |
| write or edit sentences, captions, tables, the appendix | `references/writing-rules.md`, and the `no-ai-writing` skill |
| make or fix a figure | `references/figure-rules.md` (with good and bad pictures in `assets/`) |
| check a draft, or prepare a submission | `references/checking.md`, `scripts/check_paper.py` |
| work on a project that has `references/project-notes.md` | that file too; its rules win over this one |

## 1. What a paper is

A short, evidence-based story with one to three concrete claims and a reason to care. Readers keep a few sentences, so choose them.

- Write the claims down first, each with the experiment that would convince a sceptic and the result that would prove it wrong.
- Match the strength of each claim to its evidence: one example, a pattern on these tasks, or a general result. Put the condition inside the claim ("on derivations", "at the same size"), not three pages later.
- Open on a conflict the paper resolves. If the introduction opens on speed and the method is slower than the baseline, the story is wrong even when every sentence is true.
- Say in two or three sentences what is new, and what is taken from others.
- Put the awkward fact where the reader needs it. If a table shows that a trivial baseline wins on some axis, the main text says so and says why the comparison still matters. Reviewers find it anyway.
- Whatever decides if a claim holds stays in the main text. The appendix holds what a reader needs to check or repeat the work.

## 2. Order of work

1. Claims, evidence, alternative explanations, limitations: one line each.
2. Figure and table list. Each has one takeaway; the titles in order should tell the story.
3. Outline with the first sentence of every paragraph.
4. Full draft. Numbers come from generated macros or tables, never typed by hand.
5. Edit: story, then paragraphs, then sentences (`no-ai-writing`), then layout.
6. Check (`references/checking.md`), fix, and check again in a fresh session.

Spend about equal time on the abstract, the introduction, the figures, and everything else.

## 3. The parts

**Title.** Says what was found or made. Every word in it is used and shown in the paper.

**Abstract.** At most 15 to 17 single-column lines, about 200 words: the field's problem, what makes it hard, what you did, one main result with one or two numbers, what it does not solve. Say what each named baseline is.

**Introduction.** Context and conflict; why existing work does not settle it; your idea on one concrete example; what you tested it on; findings. No hyper-parameters or data versions. A finding in a bullet list is two or three lines with one or two numbers; its full conditions go to the section it points to.

**Method.** A reader should be able to rebuild it: shapes, losses, what is trained and what is frozen, the rule that cuts or produces the data. One notation, one meaning per word. Put one worked example next to the definitions.

**Experiments.** Most of them support the core claims. One section per claim: the question, the result, what it means and where it stops. Say which comparisons were planned and which came after seeing data, and how the training of each baseline differs from its own paper.

**Related work.** Before the conclusion, two to four paragraphs by topic. For the closest papers, say what is the same and what differs.

**Conclusion and discussion.** Adds something the abstract does not have: what the result changes, where it stops, what you would try next and what you tried that did not work.

**Appendix.** Starts with `\section*{\Large Appendix}` and a contents list, not with a sentence that lists sections. Every section has text, every float is cited, and the writing standard is that of the main text.

## 4. Before you call it done

- Run `python3 scripts/check_paper.py main.tex --pdf main.pdf --out report.md` (the PDF part needs PyMuPDF). Every FAIL is fixed or explained.
- Read the PDF page by page at 100% zoom, the appendix and its tables included.
- Compare every claim in the abstract, introduction and captions with the table behind it, and every sentence about how the work was done with the project's own records.
- Verify every reference on the web: it exists, the authors and year are right, and the published version is cited.
- Ask a reader who has not seen the paper what it shows. If the answer is not your claim, the paper is not clear yet.

## Sources

Neel Nanda, [Highly Opinionated Advice on How to Write ML Papers](https://www.alignmentforum.org/posts/eJGptPbbFPZGLpjsp/highly-opinionated-advice-on-how-to-write-ml-papers) (2025). Zhuang Liu's group at Princeton: [writing guide](https://github.com/zlab-princeton-internal/writing-guide), [figure and table guide](https://github.com/zlab-princeton-internal/figure-guide), [AI paper checking](https://github.com/zlab-princeton-internal/ai-paper-checking) (MIT), [peer review](https://github.com/zlab-princeton-internal/peer-review), [writing self-review](https://github.com/zlab-princeton-internal/paper-rating). The rules here are restated in our own words; read the originals for the full text and their example figures.
