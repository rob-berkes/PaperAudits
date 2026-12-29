# Peer review — Planchuelo-Gómez et al., *European Journal of Neurology* 2026

**Manuscript:** Longitudinal MRI Signatures of 12-Week Fremanezumab Response in Migraine
**Authors:** Planchuelo-Gómez Á, Gallo A, Guerrero ÁL, García-Azorín D, Peñas-Martínez ML, Recio-García A, Pérez-Sánchez L, de Luis-García R, Aja-Fernández S.
**Identifiers:** DOI 10.1111/ene.70842 · PMID 43177892 · PMCID PMC13863006 · arXiv —
**Reviewer:** [name] · **Date:** 2026-12-28 · **Recommended decision:** major revisions

---

*Scope note: full main text, Tables 1–3 and legends from the packet (PMC efetch XML); Figures 1–5 inspected as local webp images. Supplementary Appendix S1, Tables S1–S5 and Figure S1 were inaccessible. ClinicalTrials.gov NCT06244823 (checked 2026-12-28): single-group open-label design, 12 primary MRI outcomes, no responder-stratified analysis. No retraction/correction query was run beyond the retrieved PMC record, which states neither.*

**Overall:** The freMRI study is an open-label, single-arm, prospective trial of fremanezumab 225 mg monthly in 77 patients (54 chronic migraine [CM], 23 high-frequency episodic migraine [HFEM]) with T1 and diffusion MRI at baseline and 12 weeks. It reports small gray-matter (GM) changes in responders (left paracentral cortex, posterior cingulate) and white-matter (WM) microstructural changes in CM+ and HFEM+ responders, with the main FDR-corrected GM findings in responders and several WM changes emerging only after MOH adjustment. The dataset is valuable, but causal and subtype-specific language ("remodeling", "distinct" WM signatures, "induces no detectable brain changes") exceeds what an uncontrolled design, separate within-group models and subgroups as small as n = 7 support. I recommend major revisions.

## Major concerns

1. **The causal and treatment-attribution claims outrun an uncontrolled, open-label, single-arm design with no direct responder-versus-nonresponder comparison.** The four response groups were modelled separately (Figs 2–5), and because WM trends were "opposite" in CM and HFEM the authors "excluded the results including the whole cohort of responders or nonresponders." No time × response interaction is reported, so "distinct" CM+/HFEM+ signatures and no change in CM− (n = 25) rest on significance in one model versus non-significance in another. The Conclusions still say "reflecting rapid central nervous system remodeling" and Clinical Implications that fremanezumab "induces no detectable brain changes when there is no clinical improvement," with no healthy, untreated or alternative-preventive comparator. Add interaction tests or reframe as descriptive within-person change, and remove "induces"/"remodeling."

2. **Differential resolution of MOH is a major unaddressed confounder.** Baseline MOH was 25/29 (86%) CM+, 23/25 (92%) CM−, 12/16 (75%) HFEM+, 4/7 (57%) HFEM−; at follow-up it was 8/29 (28%) vs 20/25 (80%) in CM (p < 0.001) and 3/16 (19%) vs 3/7 (43%) in HFEM (p = 0.32) (Table 1). MOH thus tracks response, and MOH itself affects WM structure (ref. 35). "Adjusting by MOH" does not state whether baseline or follow-up MOH was modelled; several CM+ WM findings (9 FWVF and 3 FW-AD tracts, adjusted p = 0.045/0.041) appear only in the MOH-adjusted model. Define MOH and its time point; report models with baseline, follow-up and change in MOH plus sensitivity excluding MOH remitters; otherwise change cannot be separated from MOH resolution.

3. **Multiplicity and analytic flexibility are under-reported, and exploratory uncorrected maps sit beside confirmatory results.** Four GM parameters × 84 regions and nine diffusion metrics × 48 ROIs were tested in four groups, but the FDR family and number of tests are not stated; identical adjusted p values across blocks (0.045 for nine CM+ FWVF rows; 0.041 for three FW-AD rows; 0.044 for two HFEM− GMV rows) suggest within-parameter/group adjustment. Significant GM maps also differ between the "no additional covariates" and MOH-adjusted models (Table 2), and Figs 3/5 use uncorrected p < 0.05 with |d| > 0.8. Report tests per FDR family and raw p values, separate confirmatory from exploratory findings, and label the response split post hoc.

4. **HFEM subgroups are too small for the precision claimed, and some effect sizes are implausible as reported.** HFEM− n = 7; HFEM+ n = 16 (15 for diffusion). Table 2 gives HFEM− CTh right transverse temporal cortex 0.04 [0.02, 0.06] × 10⁻² (p = 0.039, d = 3.07), right pallidum GMV −0.59 [−0.81, −0.36] (p = 0.044, d = −3.43) and hippocampus −0.53 [−0.71, −0.34] (p = 0.044, d = −2.82). Units are absent; as printed the CTh change is 0.0004, which cannot yield d = 3.07 without implausibly tiny variance. Verify units/exponents, report absolute changes with CIs, and temper or remove subtype claims resting on n = 7–16.

5. **Post hoc responder groups also differ at baseline.** CM+ versus CM− had longer migraine duration (median 34.0 vs 18.0 years; U = 546, p = 0.001) and more previous preventives (4.0 vs 3.0; U = 503, p = 0.011), but disease duration was not adjusted and sex was only compared between response groups, not modelled. Add these to the models or discuss the imbalance.

## Minor / figure-specific

- **Fig. 1 / Fig. 2:** The flowchart omits the n = 75 diffusion subset and merges drop-out (n = 5) and technical reasons (n = 4) that the text breaks down; add both. Figure 2 overlays lack color bars, effect sizes/coordinates and state which model (MOH-adjusted or not) generated them; add n and adjusted p for the HFEM panels.
- **Fig. 3:** Counts do not reconcile with the text. Boxes show CM+ CC ↑6, CTh ↓4, SA ↑9, GMV ↓12 (16 decrease and 15 increase parameter–region entries), whereas the text says "reduction of CTh and GMV (14 regions)" and "increase of CC and SA (12 regions)"; HFEM+ decreases sum to 11 (6+1+2+2) versus "nine" in the text, and HFEM− to five versus "four." Define unique regions versus parameter–region pairs and align text, legend and figure; the legend also omits the SA increase shown for HFEM−.
- **Fig. 5 / Table 3:** Give units/scaling and state whether the 14-tract counts are unique across descriptors; Table 2's HFEM− CTh exponent is inconsistent with other rows.
- **Methods:** Define MOH; state whether imaging analysts were blinded to response (the registry describes blinding of clinical data to analysts); give per-group n (DWI 75 vs GM 77); the sample size (55/group, powered for a 1.8-day headache-day difference) was not powered for imaging—state that imaging analyses are exploratory. Specify GLMM covariance, residual checks, ROI independence, and report raw plus adjusted p values.

## Typos / editorial

| Where | Text | Should be |
|---|---|---|
| Results, Exploratory Gray Matter / Fig. 3 caption | "increase of thickness and GMV" (SA increase also shown) | include surface area (SA) |
| Results, White Matter | "the longitudinal trends of the patients with CM were opposite compared to the longitudinal changes of the patients with HFEM" | "opposite to those in patients with HFEM" |
| Fig. 5 legend | "showed changes only mostly in FW‐DTI parameters" | "showed changes mostly in FW-DTI parameters" |

## What holds up (for balance)

- Prospective, registered study (NCT06244823; EudraCT 2020-004509-30) with two same-scanner 3 T scans ≥24 h after an attack, longitudinal FreeSurfer, free-water DTI, JHU ROIs and FDR correction; 77/86 (90%) completed both scans. Clinical phenotyping used diaries and the IHS ≥50% response definition.
- Models adjust for age, eTIV (GMV), MOH, prior preventives and aura; DWI exclusions and MOH-dependent WM models are transparently reported (Table 3); code is available.
- Limitations acknowledge the single-arm design, small HFEM−, absent healthy/alternative-treatment controls, unassessed depression/anxiety/sex/cycle phase and association versus causation. The FDR-corrected effects (e.g., GMV left paracentral d = −0.78, posterior cingulate d = −0.71) are more credible than the exploratory maps; the paper would be stronger if it led with these.

**Suggested decision:** major revisions. The central claims of treatment-related CNS remodeling and subtype-distinct WM signatures require formal responder × time interaction tests, transparent handling of MOH change, full multiplicity reporting and substantially tempered causal and subtype claims.
