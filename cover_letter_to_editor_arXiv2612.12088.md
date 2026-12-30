# Cover letter to the Editor — review of Li et al., *[Journal]* (2026)

*Draft — fill in the bracketed placeholders (journal, reviewer name, affiliation, manuscript number, date) and adjust to the journal's conventions before sending.*

**To:** the Editorial Board, *[Journal]* ([Publisher])
**Re:** Manuscript [<journal>-<year>-XXXX] — "A Parametric Bootstrap Sequential Test for Vaccine Efficacy Under Heteroscedastic Null Transformations" (L. Li, L.-H. Xu, T. Friede, Y. Dong; arXiv:2612.12088)
**From:** [Reviewer name], [Affiliation] · [Date]

Dear Editor,

Thank you for the opportunity to review the above manuscript. I recommend **major revisions**.

The paper proposes a parametric-bootstrap calibration for the pathwise studentized sequential test of Xu et al. (2026) under a boundary vaccine-efficacy null, motivated by the heteroscedasticity created by the boundary-null transformation. The simulation is broad (27 core scenarios, 5,000 replications), the proposed test is well calibrated in the reported null scenarios (0.020–0.029 across the 15 non-degenerate cells), and the permutation test's inflation at stringent thresholds is real and well documented (0.049 at VE0 = 0.7, 0.068 at VE0 = 0.8, 0.183 at VE0 = 0.8 with n0 = 50). The asymptotic results are correct as printed.

However, several claims exceed the evidence:

1. The abstract states that the Pfizer–BioNTech "re-analysis" shows the bootstrap "matches the nominal level where the permutation, Wald, and score tests miscalibrate". Section 6 and Table 5 report that all four methods reject decisively at both thresholds (p < 0.0001) and that "the resampled and asymptotic calibrations agree"; the application cannot support the calibration claim made for it.
2. The "re-analysis" is run on a constructed two-look split because the paper states the trial's interim counts "are not publicly available". They are: the FDA VRBPAC briefing document reports the prespecified interim analysis at 94 cases with 4 vs 90 cases in 16,061 vs 16,218 participants (VE 95.5%). A genuine two-look re-analysis using the published interim analysis is possible and should replace the constructed one.
3. As specified in Algorithm 1 (p̂c from all K stages; "the pathwise calibration evaluates the whole trajectory at the end of the trial"), the procedure cannot be operated at an interim analysis; the sequential-monitoring framing and the recommendation for trials with pre-specified interim looks need qualification, or a sequential version with operating characteristics under stopping.
4. The Discussion claims a "genuine power advantage … rare events (pc ≤ 0.05), and stringent thresholds (VE0 ≥ 0.7)", but the paper's own size-adjusted Table A8 shows the SPT statistic never above the score statistic and below it in five of seven rows (0.068 vs 0.070 at rare events; 0.170 vs 0.176 at VE0 = 0.7); the only clear gain is over Wald at n0 = 50 (0.243 vs 0.152).
5. No code or seeds are provided, and identical simulation designs give different numbers in different tables (SPT-Boot power 0.758 / 0.757 / 0.747 for the δ = 0.30 baseline in Tables 4, 3 and A7; E2 0.122/0.154 in Table 3 vs 0.115/0.139 in Table A7), so the reported figures cannot be reproduced from the paper.

I believe the study would be significantly improved by correcting the trial-based claims, reframing (or extending) the sequential procedure, tempering the power statements, and depositing the simulation code, and I would be willing to review a revised version.

Yours sincerely,
[Reviewer name]
[Affiliation]
