# Cover letter to the Editor — review of Chen et al., *arXiv* (2026)

*Draft — fill in the bracketed placeholders (reviewer name, affiliation, manuscript number, date) and adjust to the journal's conventions before sending.*

**To:** the Editorial Board, *[Journal]* ([Publisher])
**Re:** Manuscript [<journal>-<year>-XXXX] — "VaxCC: Mapping the Evolution of Vaccine Discourse at Internet Scale" (Chen S, Yang Z, Campos I, Huang Y, Yang J, Vasudevan L, Dhingra B; arXiv:2612.23568; DOI: 10.48550/arXiv.2612.23568)
**From:** [Reviewer name], [Affiliation] · [Date]

Dear Editor,

Thank you for the opportunity to review the above manuscript. I recommend **major revisions**.

VaxCC is a substantial and well-engineered resource: 20B Common Crawl pages streamed at a fixed 9K WARC files per release, 3.9M retained pages in 148 languages, 50.6K LLM-titled topic clusters, and an explorer that links each title to dated records and original URLs. The reported validation is candid and internally consistent (five classifiers under a matched prompt, Table 3; a two-annotator audit whose 74.4% stance accuracy and 74.0 macro-F1 I reproduced from the Fig. 9a confusion matrix, 134/180 and 73.9), and the Limitations section is honest about what crawl data cannot show.

However, several conclusions exceed the strength of the evidence:

1. The corpus is a concern-filtered subset — Sec. 2.2 retains pages assigned "one or more of the 19 categories" of the VaxConcerns taxonomy — yet the paper repeatedly calls it "global vaccine discourse". If concern expression is the inclusion rule (the text never states it, and the funnel from >20B pages to 3.9M is never reported), the stance shares and growth ratios are conditional on expressing a concern. The object needs an explicit definition and either a tempered label or a non-concern arm.
2. All temporal claims rest on a label-quality estimate taken once, on 200 English passages from the Stureborg et al. (2024) dataset — family-level micro-F1 72.5, category-level 52.1, precision 73.4 — with no year-stratified or multilingual holdout, even though the headline finding is change over 2018–2026 (3.6× during vs 2.17× after, Table 2; Fig. 5). Per-period validation and a sensitivity analysis are needed.
3. There is not a single confidence interval or test in the paper, despite a ~10% sample of Common Crawl and domain-level clustering of pages; "differ significantly across languages" (Sec. 4) is asserted without a test. Table 2 also needs clarification: the 2021–23 column sums to 462, exactly the "All concerns" row, while 2024–26 sums to 276 against 277, which is hard to reconcile with multi-label assignment; and the printed ratios cannot be reproduced from the printed per-million rates (e.g., Individual Rights 63/11 = 5.7 and 33/11 = 3.0 against 5.9 and 3.16).
4. How clusters are formed and tracked over time is underspecified (global fit or per-release? how is cluster identity maintained?), yet this is what "evolution of topics" depends on; the 39 earlier H3N2 clusters plus a "new" one, and the check that the Dec 2025 cluster "can emerge from the December 2025 data alone", point to two different designs. The "emergent narrative" claim also rests on two known-positive case studies with no denominator of clusters that appeared and were spurious.
5. No code, prompts, hyper-parameters or data-availability statement appears in the paper, and the arXiv record (checked 2026-12-29) links none; the demo URL did not respond at review time. For a paper whose contribution is the system, a repository and a data statement are essential.

Detailed comments, figure-specific flags, and a list of editorial corrections are provided in the attached review. I believe the study would be significantly improved by the additional analyses and reporting outlined above (no new data collection should be required), and I would be willing to review a revised version.

Yours sincerely,
[Reviewer name]
[Affiliation]
