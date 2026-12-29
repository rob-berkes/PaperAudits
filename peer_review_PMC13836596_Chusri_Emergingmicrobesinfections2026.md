# Peer review — Chusri et al., *Emerging Microbes & Infections* 2026

**Manuscript:** Efficacy of early ivermectin administration in acute chikungunya virus infection: a multicenter, open-label, randomized controlled trial
**Authors:** Chusri S, Surasombatpattana S, Siripaitoon P, Kositpantawong N, Kanchanasuwan S, Intapiboon P, Chittrakarn S, Sangkakul N, Tongsengkee N, Khaimook T, et al. (20 authors)
**Identifiers:** DOI 10.1080/22221751.2026.2765975 · PMID 43038110 · PMCID PMC13836596 · arXiv —
**Reviewer:** [name] · **Date:** 2026-12-28 · **Recommended decision:** major revisions

---

*Scope note: the review is based on the complete article retrieved from the PMC efetch XML (62,309 characters): Abstract, Introduction, Methods, Results, Discussion and tables/legends as reproduced in the text. Figure images were not downloaded and were not inspected at pixel or plot level; only the figure legends and numbered tables present in the text were used. External records checked: the retrieved PubMed/PMC record at review time; no separate retraction or correction query was run beyond the retrieved record. Trial registration NCT06259383 is cited by the paper as retrospective (February 2024). No supplementary files were available in the packet.*

**Overall:** the trial reports that oral ivermectin 400 µg/kg/day for 3 days, added to standard care in adults with acute RT-PCR-confirmed chikungunya virus (CHIKV) infection, shortened time to joint-pain clearance and reduced persistent joint pain at 1 month, with faster viral and CRP clearance and no ECG signal. A randomised clinical efficacy signal for a host-directed, non-antiparasitic indication in this window is important, but the paper prints two mutually incompatible sets of primary-outcome numbers, falsely claims 100% retention despite seven participants lost to follow-up, and interprets an open-label, retrospectively registered, partly post-hoc analysis as a clean efficacy result. These must be corrected before the effect size can be interpreted: **major revisions.**

## Major concerns

1. **The primary-outcome numbers contradict each other within the article.** The Abstract and Table 2 report median time to joint-pain clearance of 3.5 days (IQR 2–6) with ivermectin versus 12.0 days (IQR 8–35.3) with standard care (adjusted HR 3.65, 95% CI 2.28–5.84; p < 0.0001), and persistent joint pain at 1 month in 6.6% (4/60) versus 30.0% (18/60) (adjusted OR 0.08, 95% CI 0.03–0.21; p < 0.0001). The Results text and Discussion instead print 4.0 days (IQR 2.0–7.0) versus 15.0 days (IQR 11.0–22.0) for pain clearance, and 11 (18.3%) versus 42 (70.0%) with persistent pain at day 30. Both sets cannot describe the same analysis; the effect size, CIs and conclusion depend on which is correct. Resolve by auditing the dataset, stating which numbers are the primary analysis, and correcting every table, abstract and text location that carries the other set.

2. **The Discussion's retention claim is false and the analysis is not intention-to-treat.** The Discussion states a "100% participant retention rate at 1 month without attrition bias", but 127 adults were randomised and 7 were lost to follow-up before 1 month, leaving 120 (60/60) analysed as complete cases. Intention-to-treat analysis is claimed but not delivered. Resolve: report CONSORT flow for the 127 randomised, present the primary analysis as randomised (ITT, with a pre-specified missing-data strategy) alongside the complete-case analysis, and delete the 100% retention statement.

3. **The open-label design without placebo is not adequately accounted for in a patient-reported primary endpoint.** Clinicians and patients were unblinded (only laboratory staff and biostatisticians were blinded). Time to joint-pain clearance and persistent joint pain at day 30 are patient-reported outcomes, and controls had substantially longer NSAID exposure (12.4 vs 3.8 days), an unbalanced co-intervention that could itself explain shorter pain duration. Resolve: report a blinded/adjudicated pain endpoint if available, adjust or discuss the NSAID imbalance quantitatively, and state the expectation/reporting bias limit in the conclusions.

4. **The trial was registered retrospectively and includes a post-hoc mediation analysis.** Registration (NCT06259383) occurred in February 2024, after enrolment closed (January 2018 – December 2022). The mediation analysis attributing 62.1% of the clinical effect to viral AUC is reported without a pre-specified analysis plan. Resolve: make the registration-status and post-hoc nature explicit wherever the mediation result is quoted, label the mediation as exploratory, and withdraw any causal mediation language.

5. **The power calculation and sample size do not match the observed control event rate.** Enrolment targeted 120 (60 per arm), powered on an assumed 70% prevalence of persistent pain at day 30 in controls; Table 2 reports 30.0%. A trial sized for a 70% event rate and observed at 30% is over-powered for the primary endpoint but the assumed rate must be reconciled with the chosen target; report the actual powered effect, the achieved sample and any protocol amendment. Also note that 70% of participants came from one tertiary centre, randomisation was not stratified by centre, and a single circulating ECSA Indian Ocean lineage limits generalisability.

## Minor / figure-specific

- **Tables:** reconcile every cell in Table 2 with the Results text (cell counts, medians, IQRs, percentages, adjusted effect estimates); state the analysis population (n = 60/60) in the footnote and give absolute numbers alongside percentages.
- **Table 2 / Abstract:** report the unadjusted as well as adjusted HR/OR for the co-primary outcomes; give the number of events, not only percentages.
- **Secondary outcomes:** fever clearance 2.0 vs 5.0 days (aHR 2.84, 1.76–4.58) and viral clearance 4.0 vs 8.5 days (aHR 3.12, 1.94–5.02), mean 7-day viral AUC 14.2 (SD 3.1) vs 32.4 (SD 5.6): state the imputation/lower-limit handling for viral load and why these are secondary.
- **Safety:** report the number at risk for the ECG (pre-dose and 2 h post-dose on day 1) and the QTc values; rash 50.0% vs 46.7% (p = 0.86) and transient creatinine elevation 5.0% vs 15.0% (p = 0.13) need exact numerator/denominator in the table.
- **Methods:** state the randomisation method (sequence generation, allocation concealment), who enrolled/assigned, and the exact weight-band dosing table for 18–30 mg/day.
- **Virology:** state the sequencing method and coverage for the 120 isolates and deposit accessions; the single-lineage observation should be framed as a limitation for generalisability.
- **Mediation analysis:** state the mediator and outcome models, confounders adjusted and the sensitivity analysis for unmeasured mediator–outcome confounding; 62.1% is a point estimate without an interval as reported.

## Typos / editorial

| Where | Text | Should be |
|---|---|---|
| Abstract vs Results | 3.5 vs 4.0 days; 6.6% vs 18.3% / 30.0% vs 70.0% | reconcile duplicated primary-outcome values |
| Discussion | "100% participant retention rate at 1 month without attrition bias" | delete or correct to 120/127 (94.5%) with CONSORT flow |
| Methods/Results | "intention-to-treat" | align with complete-case analysis or report ITT |
| Discussion | post-hoc mediation "62.1%" | label exploratory, add interval |
| Throughout | "multicenter" / "multicentre" | standardise spelling |

## What holds up (for balance)

- The clinical question is important and the design is a multicentre randomised trial with a pre-specified primary endpoint set, laboratory and biostatistician blinding, and weight-banded dosing.
- Safety monitoring is a genuine strength: 12-lead ECG pre-dose and 2 h post-dose on day 1, no arrhythmia or QTc prolongation, rash balanced (50.0% vs 46.7%, p = 0.86), and no serious adverse events reported.
- Virology is unusually complete for a clinical trial (RT-PCR viral load daily days 1–7 and day 14, CRP days 1/3/7, sequencing of 120 isolates).
- The mechanistic rationale (host importin α/β inhibition blocking CHIKV nsP2 nuclear translocation in a narrow early-treatment window) is plausible and the contrast with the null dengue trial is well framed.
- Ethics, funding, conflicts and registration identifiers are declared; no retraction or correction appears on the retrieved record.

**Suggested decision:** major revisions. The trial suggests a clinical benefit of early high-dose ivermectin in acute chikungunya, but the contradictory primary-outcome values, false retention claim, unblinded patient-reported endpoint with imbalanced NSAID co-intervention, and post-hoc/retrospectively registered analyses must be corrected and reconciled before the effect size or conclusion can be accepted.
