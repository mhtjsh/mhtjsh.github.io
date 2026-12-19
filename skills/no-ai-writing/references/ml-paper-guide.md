# How to write ML (and empirical science) papers

Source: Neel Nanda, "Highly Opinionated Advice on How to Write ML Papers", AI Alignment Forum, 12 May 2025 (https://www.alignmentforum.org/posts/eJGptPbbFPZGLpjsp/highly-opinionated-advice-on-how-to-write-ml-papers). Condensed and reorganised; the author flags it as personal, mech-interp-flavoured and optimised for truth-seeking over conference acceptance. Adapt to the field's norms.

---

## 1. Essence

A paper is a **narrative**: a short, rigorous, evidence-based technical story with a takeaway the reader cares about.

- **What?** One to three specific, novel, concrete claims that fit one cohesive theme. A contribution to the body of knowledge.
- **Why believe it?** Rigorous empirical evidence that convincingly supports the claims, without obvious glaring flaws.
- **So what?** Motivation: the problem, how it fits the bigger picture, why the takeaway matters.

The north star: the reader understands and remembers the narrative and believes the evidence supports it. Readers rarely retain more than a few sentences, so choose them deliberately; whatever you do not prioritise will be dropped arbitrarily.

Principles:
- **Inform, not persuade.** Avoid overclaiming and ignoring limitations. Integrity may get less hype but earns respect from the researchers who matter.
- **Precision, not obfuscation.** Jargon only where it is the precise term. Simple language wherever possible. Verbosity and fanciness actively hurt.
- **Illusion of transparency.** You have months of context; the reader has none. Define terms, state the obvious, pre-empt misreadings.
- Spend comparable time on: abstract, intro, figures, and everything else. They have about the same readers x reading time.

---

## 2. Crafting the narrative

Compress the project into claims. Examples of claims:
- "Method X is the best approach on task Y (according to metric Z)."
- "A substantial part of the model's behaviour in scenario A is explained by simple explanation B."
- "Technique C can fail in scenario D if conditions E and F hold."

Calibrate claim strength to evidence:
- **Existence proof:** "at least one example where X happens."
- **Systematic:** "X generally happens across a wide range of contexts."
- **Hedged:** "compelling / suggestive / tentative evidence that X."
- **Narrow:** "X is best for situations V and W if your goal is Y."
- **Guarantee:** "X is always true" (rare; the author has never seen a convincing one in deep learning).
Stronger claims are more interesting but need higher standards of evidence. Resist overclaiming for clicks.

Questions to find the narrative: Which result would be most exciting to show someone? What do others find most interesting? Why should anyone care? What was hard that few have done?

Cover: the context of the insight, the problem, why it matters, what you showed, why to believe it, what the insight is.

**When to start writing:** write down what you have learned; review it (ideally with someone else); ask how comfortable you would be defending that you provide meaningful positive evidence; think why others care. If possible choose projects whose narrative is obvious (method X beats SOTA Y in domain Z on metric W).

**Before writing: verify the evidence is true.** Many published papers are basically false or misleading. Check critical experiments, re-implement via an alternate path, verify every experiment worth mentioning (at least ~75%).

### Novelty
- Real novelty = "should I update my probabilities on propositions I care about after this paper?" Rigorous replications of shaky results, negative results, and failed replications of popular papers can be novel in this sense (though many reviewers disagree).
- Papers are hard to read for novelty. Be extremely clear in intro and related work about what is and is not new; cite the most relevant prior work and say how yours differs.
- Same paper can look arrogant or modest depending on how claims are framed.
- If prior work has a flaw: say so professionally, explain what and why it matters and how you fix it, without criticising the authors or their motives.
- Do not claim credit for others' parts (author's example: building on a prior nonlinear-probe Othello result, claim only the linear-probe contribution).
- LLMs can do a quick first literature review; reading the literature yourself is better.

---

## 3. Rigorous supporting evidence

Priority for claims: communicate intuition to everyone. Priority for experiments: justify in full technical detail to an engaged, skeptical reader.

**Red-team your narrative.** Assume you made a mistake; find it. Assume there is a hole between evidence and grand claim; find it. Get others, especially experienced researchers, to attack it. Discuss limitations extensively; when you spot an issue, design experiments to test it. The bolder the claim, the more this matters. (Readers hold a strong prior that bold claims are false and leave if holes go unchecked.)

What good evidence looks like:
- **Distinguishes hypotheses.** Results should vary a lot depending on which hypothesis is true (Bayesian evidence).
- **Trustworthy.** How surprised would you be if it were a bug/noise/misunderstanding? Investigate the shakiest parts. Know noise, sample size, standard deviation; are results distinguishable from noise?
- **Statistical rigour.** Do not treat p<.05 as sufficient. In stats-heavy fields, findings at .01<p<.05 usually fail to replicate; one cited study found 74% replication for p<=.005 vs 28% for .005<p<.05. In exploratory work be skeptical of anything above p<.001.
- **Ablations.** Remove one component at a time; do not report only "standard" and "all changes".
- **Unknown unknowns.** Think hard about alternative explanations, ask others, then accept you may have missed something.
- **No cherry-picking.** Say how examples were selected; give randomly selected examples for context. Exception: an existence-proof claim needs only one trustworthy example.
- **Track pre- vs post-hoc analysis.** Pre-specified predictions confirmed are stronger than post-hoc interpretation. Even correct-seeming predictions can be right for the wrong reasons.
- **Quality over quantity.** One compelling, hard-to-deny experiment beats many mediocre ones; put the strongest in the main text, the rest in the appendix.
- **Diverse lines of evidence** that are qualitatively different (knowing result 1 does not let you predict result 2) are more robust than many similar experiments. Even weak qualitative evidence can support a quantitative study.
- **Distil experiments.** At the end, re-run the most decisive experiment with what you now know; scale up (more models, bigger samples, more datasets, fuller sweeps).
- **Strong baselines.** Do not show "decent results"; show you beat plausible, standard alternatives. Make baselines as strong as possible (tuning, prompting, scaffolding). Resist investing less effort in "boring" baselines than in your shiny method.
- **Guiding question:** "Should this update a reader's beliefs about my claims?" not "Does this look like a stereotypical rigorous paper?" If reading examples by hand is strong evidence, report it and justify it.
- **Reproducibility.** Give enough detail to replicate. Share code: runs on a fresh machine, README with links to weights/datasets (e.g. Hugging Face), a notebook for the key components.

---

## 4. Structure and purpose of each part

| Part | Purpose |
|---|---|
| **Abstract** | Cold-start reader: what the paper is about, the narrative, the impact, whether to read on. Many stop here. High polish. |
| **Introduction** | Extended abstract: claims, motivation, context in literature, key evidence. Self-contained; repetition is fine for complex ideas. Sets the structure for the rest. |
| **Main content** | Precise technical detail: background, methods, experiments, results, meaning. Tightly planned to support the claims, not comprehensive. Every section must have a clear answer to "what is damaged if I remove this?" |
| **Figures** | Key medium for results and ideas. Self-explanatory with caption. |
| **Related work** | Mini literature review. Brief; key context goes in the intro. Often penultimate, upfront only if the paper is tightly tied to prior work. |
| **Discussion / limitations** | Honest limitations (essential), implications, future work. Conclusions are optional and often redundant with the intro. |
| **Appendices** | Everything else, lower polish. Full technical detail lives here; most readers never open it. |

### Abstract template (cold-start)
1. Sentence 1: uncontroversially true statement locating the sub-field ("Thinking models have recently become state-of-the-art across many reasoning tasks.")
2. Sentence 2: the need/problem/unknown ("The transition to reasoning models raises novel challenges for interpretability.")
3. Sentence 3: the crucial contribution and why it is exciting (accept losing nuance).
4. Optional sentence 4: clarify the claim; define necessary jargon.
5. Next sentences: one idea each, key evidence or additional claims; fold in a concrete metric or result.
6. Final 1-2 sentences: why it matters, implications, and the standard of evidence: preliminary step towards...; shows X should be used in practice; shows practitioners should take care with Y; establishes best practices for Z; provides compelling evidence that...
Use simple language; one sentence per idea.

### Introduction template
- P1 **Context:** topic, motivating question, why it matters; optionally one sentence on how you answer it. Cite liberally to show this is a real field and people care.
- P2 **Technical background:** what is known; established techniques you rest on; why prior work is inadequate. Cite liberally.
- P3 **Key contribution:** exact main claim with nuance; mark what is novel vs prior work.
- P3.5 **Your case:** the most critical evidence the claim is true.
- Optional: repeat for claims 2 and 3.
- P4 **Impact:** the takeaway; who should act differently; practical use, basic science, or correcting misconceptions.
- End with **bulleted contributions**: concise claims, with brief reference to evidence, so a reader can decide if they are impressed.
- Citations are for the reader's understanding (at least one per step of an important argument), not performative coverage.

### Main body default
Background (define terms and crucial techniques; if defining something new, put it in a clearly separate section; glossary in an appendix if tight) -> Methods (what you did and why it is relevant) -> Results (exactly how methods were applied and what came out). For several different kinds of evidence, give each its own section tied back to the theme, rather than a single methods-then-results split (readers forget the method by the time they see results). Plan the opening and closing sentence of each paragraph first: what does it show, and how does it fit?

### Figures
- Ask: what is the one takeaway? How should the reader interpret it? What should they look at?
- Choose the visualisation to emphasise that takeaway; annotate; highlight the key line (dark vs light/low-opacity others).
- Axis titles, legible tick labels, clear legend, a caption that says what it is, how to read it, and where to look in the text.
- Pack information with marker size/shape/colour where sensible.
- Heatmaps: positive-from-zero data -> white at zero to dark at max (e.g. "Blues"); signed data with meaningful zero -> zero is white (e.g. "RdBu").
- Avoid red/green as the only carrier of meaning (about 4% of people are red-green colourblind).
- Combine key graphs into a strong Figure 1, or make an explanatory diagram: it should catch the eye as the first image of a thread about the paper.
- Reader should understand the figure from figure + caption alone.

---

## 5. Process: compress, then iteratively expand

1. **Compress**: describe it aloud to someone (ask what they found most interesting, have them repeat it back); plan a talk; give notes to an LLM to summarise. Output: 1-3 claims, brief motivation, 1-3 key experiments per claim.
2. **Critique** the compressed version: do experiments support the claims? how could the evidence be flawed or misread? could the evidence be true and the claim false? Write down misconceptions, limitations, ways to over-update.
3. **Bullet narrative** -> **bullet intro outline** (claims, novel vs prior, why they matter, why true) -> **bullet full-paper outline** (tight and minimal; cut anything for which "what goes wrong if I cut this" has no answer).
4. **Results and draft figures**: do they convincingly support the narrative? what needs more exposition vs speed-through?
5. **First draft** in prose with full technical detail. If blocked, an LLM first draft from your outline can unblock you, but do not paste it in. Its flaws can help you find what you want to say.
6. **Edit repeatedly**: tighten the narrative, cut fluff, polish figures, get feedback each pass.
Get feedback at every stage; commenting on a bullet outline is far easier for a mentor than on 8 dense pages.
Switch from understanding mode to writing roughly a month before a deadline.

---

## 6. Common pitfalls

- **Obsessing over publishability.** Peer review is noisy (NeurIPS 2021 consistency experiment). Do the best science, then package for the venue at the end; undo anything that made the work worse before posting to arXiv.
- **Unnecessary complexity and verbosity.** Prestige-signalling prose makes readers ignore the paper or assume it is wrong. Be precise, then as simple as possible.
- **Treating writing as an afterthought.** Writing multiplies impact; start early and iterate.
- **Dropping tacit knowledge.** What was hard, how experiments "caught fire" and the fix, fuzzy big-picture intuition, long-held misunderstandings, common misreadings of your results, replication tips (hyperparameters, fiddly details), future directions. Put them in Appendix A or an accompanying blog post.
- **Maximal hype.** The researchers you most want to impress see through it; acknowledging limitations up front raises their opinion.

---

## 7. Paper checklist (use before declaring a draft done)

- [ ] I can state the 1-3 claims in one sentence each, and each states its confidence level honestly.
- [ ] Each claim has a stated motivation and a "so what".
- [ ] Each claim has 1-3 key experiments; at least one is decisive and has been red-teamed.
- [ ] Baselines are strong and tuned as hard as my method.
- [ ] Ablations isolate each component.
- [ ] Cherry-picking is disclosed; post-hoc analysis is labelled.
- [ ] Statistical threshold fits the exploration level; noise and sample size reported.
- [ ] Critical results re-implemented or checked by an alternate route.
- [ ] Novel vs prior work is explicit in intro; closest prior work cited and compared.
- [ ] Abstract works for a cold-start reader and includes a concrete result.
- [ ] Intro is a self-contained summary ending in bulleted contributions.
- [ ] Terms and techniques defined; nothing relies on tacit context.
- [ ] Every figure has one takeaway, readable labels, and a self-sufficient caption; colour-blind safe.
- [ ] Limitations are concrete and honest; future work names real experiments.
- [ ] Every section can answer "what breaks if I cut this?"
- [ ] Code and details sufficient to replicate; README and artifacts linked.
- [ ] Citations verified: real, resolving, supporting the exact claim.
- [ ] Language pass: no tells from `ai-patterns.md`; plain words; no fluff; no overclaiming.
