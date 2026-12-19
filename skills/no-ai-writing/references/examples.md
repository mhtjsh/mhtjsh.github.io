# Before and after

Each pair keeps the facts. The note says what was wrong.

## Talk about the document

> **Before.** The appendix holds what is needed to read, check and reproduce the paper: method details (Section A), notation, architecture and training (Sections B to E), how each model is measured (Sections F and G), additional results and every number behind the figures (Sections H to N), and practical notes (Section O).
>
> **After.** (A contents list.)

A sentence that lists sections is a contents list that cannot be scanned.

> **Before.** This section presents our experimental results. We first describe the setup and then report our findings.
>
> **After.** Does the model still work when the prompt is hidden? We retrain it without one.

## The closing aphorism

> **Before.** One estimator serves every model, so the comparison does not depend on how each one was or was not trained. Capacity counts what a code spends, not what it carries.
>
> **After.** The estimator is fitted after training, so it does not matter whether a model was trained to be small.

The "after" gives the reason once. The line about spending and carrying sounds like insight and explains nothing the reader can use.

> **Before.** Latency is not a number; it is a promise to the user.
>
> **After.** The service answers 99% of requests within 120 ms.

## Announced importance

> **Before.** These results highlight the crucial role of segment boundaries, underscoring the importance of linguistically informed design.
>
> **After.** Moving the boundaries from fixed chunks to sentences raises accuracy from 61% to 78%.

## Numbers as wallpaper

> **Before.** Our method reaches 78.2, 64.1 and 55.0, compared with 61.3, 63.8 and 49.7 for the baseline, and 70.4, 63.9 and 52.2 for the ablated model, demonstrating consistent improvements across all settings.
>
> **After.** The gain is large on the first task (61% to 78%) and within noise on the second. Table 2 has every number.

## Log wording in finished work

> **Before.** Table 9: every run, seed, state at the time of writing. *(A column reads "finished" in all 40 rows.)*
>
> **After.** Table 9: training length of every model. *(The column is gone.)*

> **Before.** llada_s1 (confidence, tau 0.1), judged pass
>
> **After.** masked diffusion, second seed

## Hedging without information

> **Before.** It is worth noting that results may vary depending on various factors.
>
> **After.** With another seed the score changes by up to 4 points.

## A caveat that takes the claim back

> **Before.** Our codes are the smallest of all measured, although some trained variants can be smaller in certain settings, and the comparison has limitations discussed in Section 9.
>
> **After.** Our codes are smaller than every published model we tested. A variant trained with a size penalty is smaller still on two of the three tasks.

Say both facts plainly, in the order the reader needs them.

## Plain explanation

> **Before.** At its core, the approach leverages a powerful two-stage paradigm that seamlessly bridges high-level planning and low-level realisation.
>
> **After.** The model first writes a short plan and then fills in the words.
