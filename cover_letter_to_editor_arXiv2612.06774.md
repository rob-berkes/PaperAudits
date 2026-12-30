# Cover letter to the Editor — review of Zhao et al., *arXiv* (2026)

*Draft — fill in the bracketed placeholders (reviewer name, affiliation, manuscript number, date) and adjust to the journal's conventions before sending.*

**To:** the Editorial Board, *[Journal]* ([Publisher])
**Re:** Manuscript [<journal>-<year>-XXXX] — "Decomposing time-varying rotavirus vaccine efficacy to quantify the impact of naturally acquired immunity: a re-analysis of the Rotasiil trial in Niger" (Zhao Z, Cheung YB; arXiv:2612.06774; DOI: 10.48550/arXiv.2612.06774)
**From:** [Reviewer name], [Affiliation] · [Date]

Dear Editor,

Thank you for the opportunity to review the above manuscript. I recommend **major revisions**.

The study asks a well-posed question and applies a transparent decomposition of time-varying vaccine efficacy to all 575 episodes of rotavirus gastroenteritis in the Rotasiil trial; the reported numbers are internally consistent and the analysis code is public and reproduces the main results. The central attribution, however, rests on assumptions the paper does not test:

1. **The headline quantity is unvalidated.** The secondary effect is a difference between the Andersen–Gill and conditional-frailty estimands (AUC 0.150 vs 0.184; difference −0.034, 95% CI −0.057 to −0.015), yet the simulation reports bias only for the primary effect; the true composite/secondary effect is never defined or compared, and the data-generating process lies inside the conditional-frailty model's own family.

2. **Event dependence is assumed, not estimated.** Of 575 episodes, only 36 (6.3%) are recurrences, from 34 of 539 affected children (15 vaccine, 19 placebo); no stratum-specific VE or prior-episode effect is reported, and the conditional-frailty AUC (0.184) is nearly the first-event estimate (0.189).

3. **Cohort and censoring are undocumented.** The analysis uses 3,505 children (1,778/1,727) whereas the published per-protocol population is 3,508 (1,780/1,728) with identical case counts; person-time is not reported, the 20-month window ends at 2 years of age with a partial month 20, and the trial's administrative censoring of placebo children at first receipt of study vaccine is not mentioned.

4. **The endpoint and age–time collinearity limit the interpretation.** The analysis is of any-severity gastroenteritis (composite AUC 15.0%), not the trial's severe endpoint, and because all infants were dosed at approximately 6, 10 and 14 weeks the curve cannot separate waning immunity from age; the abstract reports 15.0% and 18.4% without either qualification.

Detailed comments, figure-specific flags, and a list of editorial corrections are provided in the attached review. The study would be substantially strengthened by the additional simulations and reporting outlined above, and I would be willing to review a revised version.

Yours sincerely,
[Reviewer name]
[Affiliation]
