# Figure and diagram rules

A reader who looks only at the figures and captions should be able to say what the paper claims. The rules follow the Zhuang Liu lab [figure and table guide](https://github.com/zlab-princeton-internal/figure-guide), which shows good examples from published papers (DyT, MoCo, Wanda). The pictures below are our own, drawn by `scripts/make_examples.py` from synthetic data.

## 1. Text is as large as the caption

![Plot text, ticks and grid](../assets/plot-text-and-ticks.png)

- Helvetica or Arial everywhere, including math and tick labels. No serif font in a figure.
- Text prints at 7 to 9 pt, close to the caption, never much smaller. Text that is too small is the most common fault in paper figures.
- Draw at the printed size (6.5 in wide for a one-column page, 3.25 in for half) and include at that size. A figure drawn at 12 in and shrunk to 6.5 in halves its text.
- Check it: `python3 scripts/fig_text_check.py figure.pdf 6.5` lists every span under the limit, serif fonts and bold text, at the printed width.
- If the larger text does not fit, remove labels. Do not shrink the text.

## 2. Plots

- Wider than tall. Faint dashed grid. Round tick values set by hand (20, 40, 60), not 29.4, 43.2, 57.1.
- Label lines directly where there is room; otherwise one legend row above the panels.
- One colour per system in the whole paper, and a second cue (marker, dash) for black-and-white print. No red against green.
- Bars are sharp rectangles that start at zero. Error bars or bands say what they are.
- Show the reference that matters: the trivial baseline, the ceiling, the chance level.

![One line carries the message](../assets/one-takeaway.png)

- Emphasise the line the sentence is about; the others go gray.

## 3. Diagrams

![Diagram look](../assets/diagram-look.png)

- Black text, thin black box borders, thin black arrows with small sharp heads. Gray is for secondary notes and never the darkest colour; a gray diagram looks like a web page.
- No bold, no capitals, no shadows. Text fills its box; arrows fill the gap between boxes.
- Tinted background blocks separate parts better than dividing lines.

![One idea per figure](../assets/one-idea.png)

- One idea per figure, and a side-by-side with the alternative when the idea is a difference. If a reader cannot redraw the method figure from memory, it has too much in it: about 25 labels is the limit for a main-text diagram.
- Keep equations, parameter counts, loss weights and phase names for the text or an appendix version. Write names out; a reader cannot decode "SB" or "SD".
- A teaser shows the idea on one real example, with the result next to it.
- Show real samples wherever the data can be shown.
- Do not use an image model for anything that carries information or text.

## 4. Tables

![Tables](../assets/tables.png)

- No vertical lines, three rules, right-aligned numbers, one precision per column, units in the header. Tint the row that matters instead of bold numbers everywhere.

## 5. On the page

- Important figures take the full width. Two small ones may share a row; a narrow figure sits beside its caption or text, not alone at the top of a page.
- A float appears within half a page of its first mention. No two pages in a row without one, apart from the references.
- Mix kinds: diagram, curves, bars, table, samples.
- Captions are one size smaller than the body (`\captionsetup{font=small}`).
- Vector PDF, cropped, fonts embedded. Keep the source next to the figure.

## 6. One look for the whole paper

Write a style file first (palette, text sizes, box and arrow styles, axis style) and let every figure load it. Give colours meaning: one colour for your method's idea, one for the alternative, the same in every figure. When several people or agents draw figures, give them the style file, the print size, the checker and the list of allowed numbers, and look at every result at print size yourself.

Plot data come from files the analysis writes. A number typed into a figure will be wrong after the next run.

## 7. Claims in pictures

- The headline of a figure must be true in every panel.
- "Same model, same size" in a figure needs the sizes to be equal by the measure the paper uses.
- If a bar is 100% by construction, write that on the bar.
- If an analogy is motivation, the caption says so, and measured numbers sit only next to the links they test.
