# Writing rules

Rule ids in brackets are those of the Zhuang Liu lab writing guide. Rules marked *revision* come from revising real papers.

## Sentences and paragraphs

- One point per paragraph, 5 to 8 printed lines, never more than 9; merge paragraphs under 3 lines. A reader should be able to say each paragraph in one sentence. [S.2]
- Cut every word that carries nothing: "X is a method that does Y" is "X does Y". [L.1]
- Mix short and long sentences. Start a new sentence instead of adding another "which", "that", "and" or "-ing" clause. [L.3]
- Simple present within a section. [L.4]
- No praise for your own work: novel, critical, powerful, significant without a test. [L.5]
- No contractions. Almost no dashes as punctuation: use a comma, a colon, brackets, or two sentences. [L.7, L.8]
- "It is commonly believed" needs a citation or goes. [L.9]
- Bold only where it helps the eye find something. Capitals only where grammar asks for them. [L.6]
- The claim of a paragraph comes first. Conditions follow it, one at a time.

## Words

- As few new terms as possible; ideally one for the method. [G.1]
- One name per thing, in the text, the tables and the figures. If a table says "AR, same footing" and the text says "the autoregressive version of our decoder", the reader sees two systems. *revision*
- One meaning per word. "Slot" cannot be both a row of the output and a part of a code. *revision*
- Spell out an abbreviation at its first use, or cite the work that owns it. [T.1]
- A word in the title or a section title must be defined in the text. *revision*

## Numbers

- One decimal for percentages. Two only when the difference needs it. [N.1]
- Say what the number is a share of. "Unchanged in 83% of pairs" and "83% of the other sentences unchanged" are different claims, and mixing them is a factual error. *revision*
- If two quantities share a unit, name both and say what each compares. *revision*
- State a number once in the main text and once in a table. Sections that repeat the same list of numbers read as padding. *revision*
- "At the same size" needs the sizes printed. *revision*
- Numbers come from macros or generated tables, so that text, table and figure cannot disagree.

## Structure

- Section titles of 1 to 4 words, specific to the content; a question works well. The summary sentence goes at the start of the text. No subsubsections, no section with a single subsection. [S.5, S.8, S.11]
- Related work before the conclusion. [S.1]
- Failure cases and limitations are shown, each with its evidence. [S.10]

## Citations

- `\citet` when the authors are part of the sentence, `\citep` otherwise; several citations in time order; a space before each. [C.1, C.6]
- 60 or more references, each relevant to the sentence that cites it. No duplicates. [C.1, C.8, C.9]
- Short venue names, no page or volume fields, the published version instead of the preprint. [C.4]
- Every entry is checked on the web: existence, all authors in order, year, venue. Do not trust a generated entry. [C.11]
- Citing a paper for a claim means you know it makes that claim.

## Captions

- The first sentence, in bold, says what the figure shows. Then how to read it, then the settings. Important floats get full captions. [FIG]
- Every claim in a caption title must hold for every panel. "Ours rewrites only that sentence" above a panel where it happens 14% of the time is wrong. *revision*
- Figure captions below. Table captions where the venue wants them (above for ICLR and TMLR).

## Tables

- A table is for the reader, not a dump of the run log. *revision*
  - No column that says the same thing in every row: a `status` column reading "finished" 66 times, a `dataset` column repeated for 20 rows. Everything in a paper is finished; a task name is a group heading.
  - No internal labels (`llada_s1`, `base_ff`, `lead1`), no tool settings, no update counts of events only you care about.
  - Two seeds go into one row, in two columns or as "30.7 / 30.6".
  - One precision per column. 1935.58 next to 37.3 is noise.
  - If a caption has to explain four kinds of brackets, the table has too many.
- No vertical lines; three horizontal rules; numbers right-aligned; text size close to the body. Never shrink a table with `\resizebox` until it fits: drop columns. [FIG]

## The appendix

- `\section*{\Large Appendix}` and a contents list. [AP.2, AP.7]
- No paragraph that walks through the sections ("The appendix holds what is needed to read, check and reproduce the paper: method details (Section A), ..."). The contents list does that. *revision*
- Every section has text, and that text says something the table does not. [SUB.5]
- No near-empty pages: let floats float, avoid `[H]`. [AP.3, AP.4]
- The same configuration has the same number in every table. If two tables measure it differently, say so in both captions. *revision*

## Before and after

> **Before.** One estimator serves every family, so the comparison does not depend on how each model was or was not trained. Capacity counts what a code spends, not what it carries; it appears only in the appendix.
>
> **After.** The tables are fitted after training, so it does not matter whether a model was trained to be small.

The first version announces a virtue, adds an aphorism, and ends on a note about the document. The second gives the reason.

> **Before.** This section presents our results. As shown in Table 3, our method achieves 41.2, 38.7 and 52.9, significantly outperforming the baseline, which achieves 36.0, 37.9 and 47.1, highlighting the importance of sentence-level codes.
>
> **After.** Sentence-level codes help on all three tasks, by 5.2, 0.8 and 5.8 points (Table 3). The second gain is within the spread of two seeds.

> **Before.** Each control was specified before any result was known.
>
> **After.** The result of control A was known when we specified B and C; for those we wrote down what each outcome would mean before reading it.

Check sentences about *how the work was done* against the log. They are easy to write from memory and easy to get wrong.
