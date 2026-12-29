# Peer review — Zeinhom et al., *The Journal of Headache and Pain* 2026

**Manuscript:** The association of the PTX3 Asp48Ala variant with migraine susceptibility, migraine chronicity, and migraine-related disability; a case-control study
**Authors:** Zeinhom MG, Ahmed SR, Saadoun MM, Abass SA, Saleh SA, Shaker OG, Abouelyazed Elshafei MA, Elsayed Khalil MF, Omar Akl AZ, Georgy SS, Abbas AA, Elsawy Khalil EH, Mostafa E, Omar Youssif TY, Elsaeed Egila AA, Ahmed SI, Eissa HF, Abdeldayem SM, Ibrahim GAEWK, Refat HM, Mohamed Kamal Ebied AA, Mohamed Ibrahim AI, Hamdan Hassaneen KD, Mostafa A, Almoataz MA, Zedan TS, Abdelaziz Ghazi EA, Mushtaque A, Elsabagh DT.
**Identifiers:** DOI 10.1186/s10194-026-02540-7 · PMID 43228967 · PMCID PMC13894810 · arXiv —
**Reviewer:** [name] · **Date:** 2026-12-28 · **Recommended decision:** major revisions

---

*Scope note: This review is based on the complete main text, Tables 1–6 and the figure legends supplied in the packet (PMC efetch XML, ~47,000 characters of full text), plus the PubMed record for PMID 43228967 retrieved on 2026-12-28, which shows no retraction, correction or expression of concern. No figure images were downloaded (0/0 per fetch notes), so the plots in Figs 1–5 (forest plots, MIDAS and PTX3 distributions) were assessed from their legends and tables only, not visually. Supplementary Material 1 (detailed exclusion criteria, DNA extraction and genotyping protocol) was not accessible. The abstract of Zandifar et al. 2015 (PMID 25604633) and FDA/EMA erenumab product information were checked only for comparisons cited below. No STREGA checklist was available.*

**Overall:** In 400 ICHD-3 migraine patients (91 chronic, 51 with aura) and 200 matched controls from a single Egyptian centre, the authors report a large association of PTX3 rs3816527 with migraine (C-allele frequency 57.1% vs 36.0%; adjusted CC vs AA OR 4.88, 95% CI 2.96–8.06), with chronic migraine (recessive OR 6.76) and with ictal serum PTX3, and no association with aura. The analysis is unusually self-critical for a candidate-gene association study — all five genetic models, sensitivity models, Firth estimates and conservative limitations are reported — but the headline effect exceeds every reference-population allele frequency the authors cite and the only prior study by a wide margin, is not protected by any ancestry or genotyping-quality control, and the chronic-migraine robustness claim rests on models that fall below the events-per-variable assurance given in Methods. I recommend major revisions.

## Major concerns

1. **The reported effect is so large, and the case allele frequency so far outside every reference population cited, that population stratification or genotyping error remains the leading alternative explanation and has not been addressed.** Table 1: C allele 57.1% in cases vs 36.0% in controls (allelic OR 2.37, 95% CI 1.85–3.03); CC 34.0% vs 15.0% (CC vs AA OR 4.88, 2.96–8.06). The Discussion's own reference figures are 0.26 (African), 0.40 (European) and 0.42 (Middle Eastern gnomAD); the case frequency of 0.571 lies above all three, while controls sit at 0.36. The single prior study (Zandifar et al. 2015, 103 cases/148 controls; abstract checked) reported CC OR 1.74 (1.04–2.94), a non-significant allelic OR of 1.27 (0.88–1.85) and a male-restricted genotype effect — roughly a quarter of the allelic effect reported here, in a sample 2.4 times smaller. Controls were hospital staff and accompanying relatives with self-reported four-grandparent Egyptian origin, and no ancestry-informative markers or principal components were typed (limitation 6). What would resolve it: ancestry-informative SNPs with principal-component adjustment, reported genotyping QC (call rate, blind duplicate concordance, independent re-genotyping or Sanger confirmation of a subset of AA and CC samples), and replication in an independent Egyptian cohort; failing that, the effect sizes in the Abstract and Conclusion should be stated as unconfirmed.

2. **The "fully adjusted" and "extended" chronic-migraine models contradict the events-per-variable assurance given in Methods.** "Study size" states that 91 events "comfortably exceed the conventional requirement of 10 events per candidate variable for the reported multi-variate model", yet Table 5's parameter block gives 4 (22.8), 8 (11.4), 10 (9.1) and 12 (7.6) events per parameter for Models 1–4. Models 3 and 4 therefore have 9.1 and 7.6 EPV. Firth-penalised estimates are reported for those models, which helps but does not remove the overfitting risk of 12 covariates on 91 events, and no per-model n or missing-data statement is given. Trim the covariate set (attack duration and serum CRP are downstream of chronicity), or restate the sample-size claim and base the conclusion on the penalised estimates.

3. **"Robust across all specifications" conceals a two- to three-fold drift in the estimate that the paper does not explain.** Table 5: CC vs AA 5.99 (2.82–12.74) in Model 1 → 11.90 (4.86–29.13) in Model 2 → 13.68 (5.41–34.57) / 13.11 (4.84–35.54); recessive 6.76 → 10.01 → 10.68 → 11.73. Adjustment for BMI, smoking, HADS and duration — variables not univariately associated with genotype (Table 2: p = 0.83, 0.80, 0.15, 0.75) — doubles the OR, and the CI widens substantially. That pattern suggests confounding that Table 2's marginal comparisons do not show, or that the models are fitted to different subsets through missing covariates. Report covariate coefficients and n per model, state how missing covariates were handled, and explain the shift; if it cannot be explained, the pre-specified age-and-sex model (OR 5.99) should be the primary estimate.

4. **The circulating-PTX3 comparisons are confounded by sampling state, and the framing does not consistently say so.** Table 1: 5.8 (3.9–7.1) vs 1.3 (0.7–1.5) ng/mL (≈4.5-fold). Patients were sampled within the first 4 h of an attack before acute treatment; controls attended at baseline (Methods). Limitation 5 concedes this, but the Abstract and Conclusion still present circulating PTX3 as a migraine-associated marker with a recessive genotype pattern, and the genotype-by-status interaction (rank model p < 0.001; log-scale p = 0.013) is estimated from the same unmatched contrast. Paired interictal–ictal sampling in the same patients is needed; until then every appearance of these numbers should be labelled "attack versus rest".

5. **Two significance thresholds coexist and the aura null is underpowered while being reported as an absence of association.** Methods say Bonferroni-adjusted p < 0.01 defines significance "to avoid type 1 statistical error" but also that "p < 0.05 was considered statistically significant". Five outcomes (migraine, chronic migraine, aura, MIDAS, PTX3) are analysed with no multiplicity plan beyond the within-outcome genetic models. For aura (51/400; Table 6) no power figure is given and the recessive estimate is 1.81 (0.98–3.32), p = 0.057, compatible with a near-doubling of aura odds. State one decision rule, give the aura power calculation, and phrase the aura result as "not demonstrated" rather than as a null.

## Minor / figure-specific

- **Fig. 4 / legend:** the legend states AA and AC medians are "around 20" and the CC median is "near 50, with a wider range extending above 100", whereas the Results report medians of 25 (CC) vs 18 (AA/AC). One of these is wrong; reconcile the legend with the data (images not inspected, so I cannot tell which).
- **Fig. 4B:** legend lists only grades II–IV; state whether any grade I patients existed, and give the grade counts per genotype (the text gives grade IV only: 55.1% vs 25.3% vs 27.6%).
- **Table 4 vs Table 5 (Model 1):** both are age-and-sex-adjusted CC vs AA models but give 6.01 (2.82–12.83) and 5.99 (2.82–12.74); report the identical value or explain the difference.
- **Table 2:** migraine-duration IQR is 12–96 months in all three genotype columns; verify the quartiles were not copied across.
- **Table 1:** patients are 55.3% female (221/400), lower than the ~2:1 female predominance expected in a clinic migraine cohort; report the sex ratio by subtype or explain consecutive recruitment.
- **Methods (genotyping):** no statement that genotype calling was blind to clinical status, no call rate, positive controls or duplicate re-genotyping in the main text (relegated to the inaccessible supplement); Table 1 has the genotype counts but not a QC table.
- **Methods (assay):** ELISA CV "4–6%" without separating intra- and inter-assay, and no plate-level blank/standard data.
- **Statistics:** the over-dominant OR 0.24 is flagged as significant (**) in Table 4 although the accompanying note correctly identifies it as an arithmetic artefact; move that caveat into the table footnote so the table cannot be misread.
- **Reporting:** Acknowledgements read "Not applicable" and no funding or competing-interests statement appears in the packet.

## Typos / editorial

| Where | Text | Should be |
|---|---|---|
| Abstract; Methods | "c·143A > C" (also "c.143A > C" elsewhere) | "c.143A>C" |
| Results (genotyping) | "the C allele frequency (minor allele frequency in controls) rose from 36.0% ... to 57.1%" | C is the major allele in cases (57.1%); do not label it MAF |
| Table 1 | "Smocking, no. (percentage)" | "Smoking, no. (percentage)" |
| Table 1 | "108.0 (54.0%)" | "108 (54.0%)" |
| Table 2 | "Attack duration (hours) 4 (4,5)" | "4 (4–5)" |
| Results (sensitivity models) | recessive "6.76 (4.03–11.36), 10.68 (5.86–19.48), and 11.73 (6.09–22.60)" given for four models | Model 2 value 10.01 (5.57–18.00) omitted |
| Fig. 5 legend | "Pairwise p values in (B) Are Dunn tests" | "are Dunn tests" |
| Methods (statistics) | "less than 0.01were considered" | "0.01 were considered" |

## What holds up (for balance)

- Consecutive, accountable sampling: 450 patients screened → 400 included and 260 controls → 200, with the 50 and 60 exclusions itemised and summing correctly (Fig. 1), ICHD-3 diagnoses, age/sex/ethnicity matching at 2:1, and exclusion of medication-overuse headache and inflammatory comorbidity to protect the chronic-migraine phenotype.
- Complete genetic-model reporting: all five models with unadjusted and adjusted ORs and 95% CIs (Tables 3, 4, 6), plus Firth-penalised and AIC comparisons, and an unusually candid note that the over-dominant estimate is an artefact of the recessive pattern.
- Hardy–Weinberg equilibrium is consistent in both groups (recomputed from Table 1: controls χ² = 1.57, p ≈ 0.21; cases χ² = 1.25, p ≈ 0.26), so the genotype distributions are internally coherent.
- The MIDAS analysis is interpreted correctly as mediation: adjusting for chronic migraine removes the genotype–disability association (OR 1.24, 0.61–2.54; adjusted median difference 0.0, −1.0 to 1.0), and the small effect sizes are reported without inflation (ε² = 0.06; ρ = 0.21, 95% CI 0.11–0.30).
- PTX3 measurement was blinded to case/control status and not batched by status, and the paper's own limitations section is more forthright than is common (ictal-versus-baseline sampling, self-reported ancestry, single variant, cross-sectional chronicity).

**Suggested decision:** major revisions. The data are internally consistent and honestly reported, but the headline association (allelic OR 2.37; CC OR 4.88) exceeds every cited reference-population allele frequency and the only prior study, rests on no ancestry or genotyping-quality control, and the chronic-migraine "robustness" is a model-dependent estimate that doubles with adjustment in models with 7.6–9.1 events per parameter.
