# Checking a draft before submission

The procedure follows the Zhuang Liu lab's [AI paper checking](https://github.com/zlab-princeton-internal/ai-paper-checking) (MIT), [peer review](https://github.com/zlab-princeton-internal/peer-review) and [writing self-review](https://github.com/zlab-princeton-internal/paper-rating), with what we learnt by running it. Do your own full pass first: the checks are worth more when you can judge them.

Every finding carries a severity (FAIL must fix, WARN should fix, INFO), a rule, a **searchable quote** (line numbers move), and a concrete fix. Findings go to a file as they come.

## 1. The script

```bash
python3 scripts/check_paper.py main.tex --pdf main.pdf --out report.md
```

It follows `\input`, reads the `.bib`, and with PyMuPDF measures the PDF. It tests contractions, dashes, praise and filler words, uncited beliefs, paragraph and abstract length, title length, single subsections, undefined abbreviations, hyphenation variants, citation form, spacing and order, number and format of references, duplicate and missing entries, leftover notes, uncited floats, vertical table lines, caption size, widow lines, pages without floats, floats far from their first mention, and the printed size, font, weight and colour of the text in every figure PDF. It is a lint: expect false alarms, and read each one.

## 2. Reviews by fresh readers

Run these in parallel, read-only, each with the paper, the rules and one output file. A reviewer that checks five rules on one section finds more than one that checks everything.

1. Title, abstract, introduction, Figure 1: is the conflict the one the paper resolves; does every promise appear in the results?
2. Method: could you rebuild it? List every new term, and every symbol used before it is defined.
3. Results, one reviewer per two or three sections: does each conclusion follow from the numbers shown, at the stated scope?
4. Figures against `figure-rules.md`, at print size.
5. Page layout: every page as an image.
6. Appendix: the same configuration with different values in two tables, floats nobody cites, sections without text.
7. References, in batches, with web search.

Two questions found the most serious problems in our papers. Ask them explicitly:

- **Does the text agree with the records?** Give the reviewer the training logs, configs and result files, and let it compare them with sentences like "with its published schedule", "specified in advance", "trained by reconstruction alone".
- **What in our own tables speaks against our claim?** A trivial baseline in the last row, a reference that penalises the competitor, a result that holds by construction, an ordering that flips at another operating point.

Treat findings as claims to verify. Open the log or the table before changing the paper, and correct the paper even when the correction makes the result smaller.

## 3. Score against published papers

In a new session with no history, put the draft and about ten well-written papers into one folder and ask for 0 to 100 on overall, title, abstract, Figure 1, figures and tables, introduction, method description and experiment design, writing only, each paper judged on its own. The guide suggests ConvNeXt, DenseNet, Transformers without Normalization, Wanda, MAE, Deconstructing Denoising Diffusion, A Decade's Battle on Dataset Bias, Massive Activations, Eyes Wide Shut and Thinking in Space.

- Compare with papers of the same type. Read the *gap*, not the score: another session shifts the whole scale by several points.
- Use the reasons, not the number. Work on the dimension with the largest gap.
- Never let the session that scored the paper edit it, and never re-score in the same session.

## 4. A human reader

The checks above do not replace a person who has not seen the work. Two hours, one paper, page by page: what does this sentence mean, what is this claim based on, what would you take away? Ask one or two more people to read only the abstract and introduction.

## 5. Submission package

- **Page limits, template, statements.** Follow the venue. If the venue asks for a list of key claims, it is the same list as in the introduction, word for word in substance.
- **Double-blind.** No names, accounts, links, machine names or paths in the PDF text, its metadata, its links or its included figures; none in the code archive (headers, licence, `pyproject`, README, commit history, zip timestamps). Scan both with a list of identifying strings, and scan again after every change. If a public preprint exists, the submission does not link to it, and the archive does not share the public repository's name.
- **Code and weights for reviewers.** A zip within the venue's limit for the code. Weights that do not fit go to a host that hides the owner, such as a private OSF project with an *anonymised* view-only link; never a personal GitHub or Hugging Face page. Unpack the zip in an empty folder and run it as a stranger would.
- **Public source.** arXiv publishes the LaTeX: one `main.tex`, no comments, no unused files.
- **Shared project.** One `main.tex` in the root; old drafts, unused figures and rebuttals are removed, and remain in version control.
- Compare the abstract on the submission form with the PDF on the day.
