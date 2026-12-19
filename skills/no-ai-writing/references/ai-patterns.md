# Catalog of AI-writing patterns

Source: Wikipedia, "Wikipedia:Signs of AI writing" and its /Style subpage (WikiProject AI Cleanup field guide), read December 2026. Paraphrased and reorganised for writers. The guide is about Wikipedia text, but most patterns are about LLM prose in general; where something is Wikipedia-specific it is marked (wiki).

**Reminder:** these are observations, not rules, and individual signs are weak. Density and co-occurrence matter. Fix the underlying problem (empty claim, no evidence, no specifics), not just the surface wording.

For each pattern: *what it looks like* -> *what to do instead*.

---

## 1. Content patterns

LLMs predict the statistically likely continuation, then get tuned toward broadly palatable prose. Result: specific, unusual facts get replaced by generic, positive, important-sounding statements. "Inventor of the first train-coupling device" becomes "a revolutionary titan of industry". The subject gets simultaneously blurrier and more exaggerated.

### 1.1 Undue emphasis on significance, legacy, broader trends
Puffing up an arbitrary detail by tying it to a bigger theme.
- Watch: stands/serves as, is a testament/reminder, a crucial/pivotal/vital/significant/key role/moment, underscores/highlights its importance/significance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted, forms part of the wider, "distinction matters because...".
- Appears even for mundane subjects (etymology, population, a method's hyperparameter). Sometimes preceded by a hedge admitting the subject is minor, then talks about its importance anyway.
- Biology/ecology variant: tenuous links to the wider ecosystem, belabouring conservation status or "ongoing research and preservation efforts" that do not exist.
- Science variant: "This finding has broad implications for the field", "paves the way for future research", "opens new avenues", with no named implication.
- **Instead:** state the concrete effect with a number, a named downstream use, or cut.

### 1.2 "It has shaped discussions about..."
Placing the subject inside broader "debates" or "public discussions", often with a triple ("about identity, memory, and technology").
- Watch: has/have shaped conversations/discussions/debate about.
- **Instead:** name who said what, where.

### 1.3 Undue emphasis on notability, attribution, media coverage
Hammering on the existence and kind of sources (trade publications, regional media, "independent coverage") instead of what they say; echoing guideline wording; misattributing the model's own superficial analysis to the source. Cited sources may not exist.
- Watch: independent coverage, local/regional/national/[country] media outlets, music/business/tech outlets, trade publications, cited/featured/profiled in.
- Science variant: "widely cited", "well-received by the community", "recognised by leading researchers".
- **Instead:** report the content of the source, quote or paraphrase accurately, cite precisely.

### 1.4 Emphasis on identification by primary/tertiary sources (recent)
Stilted statements about how databases, records or profiles list or identify the subject.
- Watch: Databases/records/listings/filings/materials identify/list/describe X as..., was identified by [source] as..., is listed in, their professional profile lists.
- **Instead:** just state the fact and cite the source.

### 1.5 Emphasis on online presence
- Watch: maintains an active / a strong digital presence, social media presence.
- **Instead:** cut.

### 1.6 Superficial analysis via trailing "-ing" phrases
A present-participle phrase tacked on the end of a sentence to supply significance, often with vague attribution.
- Watch: highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., cultivating/fostering..., encompassing..., enhancing..., valuable insights, align/resonate with.
- With search-enabled models, the claim may be pinned to a named source that does not say it ("Roger Ebert highlighted the lasting influence").
- **Instead:** end the sentence at the fact. If an interpretation is needed, make it its own sentence with a source or label it as your inference.

### 1.7 Vague expression of connection or association
Instead of stating a relationship plainly, says two things are "connected with" or "associated with" each other.
- Watch: in connection with/to, connected with/to, in association with, associated with.
- "Was connected with science education at X" vs "taught science at X". "Associated with the 1982 batch" vs "joined in 1982".
- Science variant: "X is associated with Y" when the data show causation or a specific effect size; or when the paper means correlation, say correlation and give r.
- **Instead:** the specific relation (was, led, taught, funded, causes, correlates at r=...).

### 1.8 Vague attributions and overgeneralised opinions (weasel wording)
Attributing views to a vague authority, inflating the number of sources, presenting one or two sources as consensus, implying lists are non-exhaustive without basis.
- Watch: Industry reports, Observers have cited, Experts argue, Some critics argue, several sources/publications (when only a few cited), "such as" before exhaustive lists, "widely interpreted as".
- Science variant: "Studies have shown", "recent work suggests", "it is well known that", "researchers agree".
- **Instead:** cite the actual paper(s), say how many, say what they found.

### 1.9 Outline-like "Challenges / Future prospects" conclusions
Rigid formula: "Despite its [positive words], [subject] faces challenges... Despite these challenges, ... continues to thrive / remains poised for..." ending vaguely positive or speculating about initiatives.
- Watch: Despite its... faces several challenges..., Despite these challenges, Challenges and Legacy, Future Outlook.
- The sign is the rigid formula, not mentioning challenges at all.
- **Instead:** list real, specific limitations in the paper's Limitations section with their consequences. For future work, name the exact experiment you would run.

### 1.10 "Awards and recognition" / "X and Y" headings
Section headers shaped "X and Y" are common; "Awards and recognition" and "Recognition" are near-ubiquitous in LLM biographies. Related to the focus on legacy and vague "coverage".
- **Instead:** headings that name the content ("Training data", "Failure cases"). Sentence case.

### 1.11 Leads treating titles as proper nouns, and "refers to" (wiki)
First sentence defines a list or broad topic as a standalone named entity, or says "X refers to..." as if writing about a word.
- **Instead:** "X is a ..." directly.

### 1.12 Bias and regression to the mean
Output skews positive, verbose and Western-centric (training data). Check for flattering framing, generic cultural claims and filler about "diverse perspectives".

---

## 2. Language and grammar patterns

### 2.1 High density of "AI vocabulary"
These words surged after 2022 and co-occur: where there is one there are others. Studies of scientific abstracts and biomedical papers (e.g. Kobak et al., Science Advances 2025) found large excess use. A word being overused does not mean its synonyms are. Mind literal uses ("underscore" as a character).

Era lists (approximate, from the guide):
- **2023 - mid-2024 (GPT-4):** Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant.
- **Mid-2024 - mid-2025 (GPT-4o):** align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant.
- **Mid-2025 - mid-2026 (GPT-5):** emphasizing, enhance, highlighting, showcasing, plus the notability/media-coverage vocabulary of 1.3.
- **Mid-2026 on (GPT-6, flagged "unreliable source" in the guide):** challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally; more commas and periods; shorter sentences clustered around 8-20 words.
- **Grok:** also overuses faux-scientific words: causal, empirical, correlate; keeps "underscore".
- **Combined headline list:** Additionally (sentence-initial), align with, boasts (= has), bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate/intricacies, landscape (abstract noun), meticulous/meticulously, pivotal, robust, showcase, tapestry (abstract noun), testament, underscore (verb), valuable, vibrant.

**Instead:** use the plain word for the plain thing: shows, uses, improves, is important because [reason], many, complex, background.

### 2.2 Avoidance of basic copulatives
LLMs replace "is/are/has" with weightier verbs. One study found a >10% fall in "is"/"are" in academic writing in 2023; GPT-3.5 asked to "revise" abstracts used them less. (The guide notes its examples are dated and newer models may differ.)
- Watch: serves as/stands as/marks/functions as/operates as/represents [a], boasts/features/maintains/offers [a], refers to; "ventured into politics as a candidate" for "was a candidate".
- **Instead:** is, are, has.

### 2.3 Negative parallelisms
Reads as correcting a misconception nobody held.
- "Not only X but also Y"; "It is not just X, it's Y".
- "It's not X, it's Y"; "no X, no Y, just Z".
- Reversed "Y rather than X" (common in recent output).
- Can span sentences ("The issue isn't A. It's B."). Common in human listicles too; it is the frequency that signals.
- **Instead:** state Y. Only contrast with X if a reader actually believes X, and cite who.

### 2.4 Rule of three
"Adjective, adjective, adjective" or "phrase, phrase, and phrase" used to make shallow analysis look comprehensive. Stronger sign in places humans do not bother (edit summaries, short replies).
- **Instead:** list the real number of items.

### 2.5 Dash and punctuation habits
- Historical: heavy, spaced em dashes used for punch where a comma/colon/parentheses would do. Newer models may suppress dashes entirely; then output skews to commas and periods only, which is itself becoming a tell. Aim for natural, varied punctuation.

### 2.6 Elegant variation / lexical diversity (older models)
Repetition-penalised models cycle through synonyms ("the study... the investigation... the research effort"). Humans repeat the key term, especially in technical text.
- **Instead:** repeat the exact term.

### 2.7 What human writing does more than AI (syntax)
Empirically more common in human Wikipedia text than AI text. Using these is healthy:
- Simple is/has phrases ("there is a", "it has a").
- Plain words rather than stiff or euphemistic synonyms: wrote (not authored), moved (not relocated), used (not utilized), tried (not attempted), died (not passed away).
- Superlatives and definitive statements where true: one of the best, is the only, was the first.
- Qualifiers and intensifiers: very, perhaps, tends to.
- Isolated wordy constructions: as a result of, in order to, all of the, a part of, the fact that.

---

## 3. Style and formatting patterns (/Style subpage)

- **Title Case headings** (every main word capitalised). Use sentence case.
- **Overuse of boldface**, emphasising every instance of a chosen phrase in "key takeaways" fashion, inherited from READMEs, slide decks, listicles, sales pitches. Sometimes faked with asterisks.
- **Inline-header vertical lists:** a bullet or number, then a bold header, a colon, and a sentence ("**Impact:** ..."). Often used where prose would do. Bullet glyphs may be `•`, `-`, `-`, `#`, or emoji.
- **Heading errors:** a level-1 heading repeating the title; several level-1 headings; skipped heading levels; headings that contain only other headings.
- **Emoji as formatting** at the start of headings or list items.
- **Unusual use of tables** for content that is not tabular.
- **Curly quotes and apostrophes** (“ ” ’) in contexts that use straight ones.
- Fake structure: "Key takeaways", "Questions to consider" lists appended to ordinary content.

---

## 4. Markup and leakage

- Markdown in non-Markdown targets: `**bold**`, `#` headings, `---` dividers, `[text](url)` links, triple-backtick code fences (sometimes labelled "wikitext").
- Tool/citation artifacts: `contentReference[oaicite:1]`, and per-model patterns.
- URL tracking parameters: `utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`.
- Placeholders: `INSERT_SOURCE_URL_##`, `INSERT_WEBSITE_URL_HERE`, `2026-xx-xx` dates, "[Name]", "[insert ...]".
- Nonexistent categories/templates, pre-placed maintenance templates (wiki).
- Unused/undefined named references (wiki).

---

## 5. Citation patterns (critical for science)

Fabricated or unverifiable references are the most serious sign because they are a correctness problem, not a style one.
- **Broken links:** several dead external links, absent from web archives (never existed).
- **Invalid DOIs/ISBNs:** unresolvable DOI; failed ISBN checksum.
- **DOIs that resolve to an unrelated paper:** plausible author, venue, volume and DOI, but the DOI points elsewhere (the guide's Ohm's-law example: made-up IEEE Proceedings papers; one "author" had been dead 30+ years).
- **Book citations without page numbers/URLs:** real book, no page, so the claim cannot be checked; or a page given that does not contain the claim.
- **Real source, wrong claim:** the source exists but does not say what the sentence attributes to it.
- **Procedure for you:** resolve every DOI, check title/authors/venue/year match, find the passage supporting the claim, give page numbers. Delete or flag anything you cannot verify. Never invent a reference to "complete" a sentence.

---

## 6. Communication addressed to the user (leaks)

- **Collaborative/chat phrases left in the text:** "I hope this helps", "Of course!", "Certainly!", "You're absolutely right!", "Would you like...", "Is there anything else", "let me know", "here is a...", "a Wikipedia-style article", "more detailed breakdown", "[check/verify/confirm]... before publishing".
- **Hedging disclaimers about source availability (by era):**
  - 2023-24: didactic "it is important to note" disclaimers, advice to an imagined reader, jurisdiction caveats.
  - 2024-25: retrieval models that cannot find sources claim information is "not publicly available/documented", then speculate (often fabricated) about what it "likely" is.
  - Mid-2026 on: "corrective framings": (a) negative parallelism with "rather than" ("should be treated as X rather than Y"); (b) "the available information does not establish..."; (c) "should not be confused with..." (weakest signal).
  - Watch: While specific details are limited/scarce..., not widely available/documented/disclosed, in the provided/available sources / search results, based on available information, does not by itself establish.
- **Phrasal templates/placeholders** left unfilled (Mad-Libs style).
- **Knowledge-cutoff statements** ("as of my last knowledge update", "up to my last training").
- **Prompt refusals** ("as an AI language model", "I'm sorry, but...").
- **Abrupt cut-offs** at a token limit.
- **Submission statements / reviewer notes** inserted to argue the text meets policy (wiki).
- **Comment-style tells (discussions):** long sectioned replies, customer-service tone ("I have carefully reviewed", "apologies for any inconvenience", "please point out specific issues and I will resolve them"), misquoted rules or invented shortcuts, downplaying AI use, deflecting to "focus on the content".

---

## 7. Summary/edit-message patterns (also apply to commit messages, changelogs, reviewer responses)

- Canned assurance of compliance: "ensured that... adheres to", refined, enhanced, enriched, streamlined, improved, in compliance with [standards], revised, verifiability, neutrality, neutral tone, encyclopedic tone, clarity, flow.
- Procedural negatives: preserved/retained/avoided/ensured/aimed to ("improved clarity while preserving the original meaning").
- Overemphasis on citations: "added sourced/verified content", "improved attribution", "with reliable/independent/secondary sources".
- Itemising parameter/template/markup names, "inline citations", "internal links".
- References to review feedback ("addressed reviewer feedback by improving sourcing, formatting, and neutrality").
- **Instead:** "Fix off-by-one in window size; add test." Say what, briefly, with no self-certification.

---

## 8. Historical indicators (older models, still seen from cheap/old tools)

- **Promotional register (2023-25):** boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array. Faded around 2024 unless prompted; the information selection (focusing on awards) can still be promotional even when the prose is not.
- **Section summaries:** closing "In summary / In conclusion / Overall" restating the section; "Conclusion" sections.
- **Outdated access-dates** in citations.
- **Em-dash overuse** (see 2.5).

---

## 9. Differences between models and over time

- Each model/version has its own idiolect; ChatGPT and Grok focus more on broader context; Gemini and Claude (circa 2024-25 versions) tend to be more concise.
- A person's style that shifts abruptly (suddenly flawless, or tracking a given model generation) is a signal for editors; a style consistent with their pre-2022 writing is evidence of human authorship.
- LLM influence is leaking into human writing and speech, so humans increasingly sound similar; the reverse is not true.

---

## 10. Indicators that do NOT reliably mean AI

Do not "fix" these, and do not treat them as proof:
- Perfect grammar.
- Mixed casual/formal register, or both "clinical" and "emotional" language.
- Bland or robotic prose (LLM output has specific traits; blandness alone is not one).
- Fancy, academic or formal prose in general (only specific words are overused).
- A transition word on its own (Additionally, Consequently, Notably) - weak; fine in essay writing.
- Unsourced content (modern models do cite).
- Bizarre or inexplicable markup errors (usually tooling bugs, not LLMs).
- Correct markup.
- Detection tools (GPTZero, Pangram, etc.) have non-trivial error rates, and humans do roughly chance on this task unless they are heavy LLM users. Never rely solely on either.

---

## 11. Quick self-check before shipping any text

1. Could this sentence appear unchanged in a text about a different subject? If yes, make it specific or cut it.
2. Is there a claim of importance? What is the concrete evidence or consequence?
3. Who says so? Named source, or delete the attribution.
4. Did I use "-ing" tails, "not just X but Y", triples, "serves as", "highlight/underscore/foster/delve/pivotal/robust"?
5. Is the format prose-first, sentence-case, with minimal bold and no emoji?
6. Are all citations real, resolving, and supporting the exact claim?
7. Are limitations stated concretely, not as a formula?
8. Would a human domain expert say it this way out loud?
