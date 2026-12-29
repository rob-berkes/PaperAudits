# Peer review — Tunbenjasiri et al., *PeerJ* 2026

**Manuscript:** Clearance of Strongyloides stercoralis infection using ivermectin improves kidney function and modulates untargeted urinary metabolomic profile in patients with early-stage chronic kidney disease
**Authors:** Tunbenjasiri K, Kongsintaweesuk S, Chaiyachate K, Mon AM, Pongking T, Jusakul A, Anutrakulchai S, Chaidee A, Pinlaor P, Hongsrichan N, Cha'on U, Blair D, Pinlaor S
**Identifiers:** DOI 10.7717/peerj.21832 · PMID 42968817 · PMCID PMC13724049 · arXiv —
**Reviewer:** [name] · **Date:** 2026-12-28 · **Recommended decision:** major revisions

---

*Scope note: the review is based on the complete article retrieved from the PMC efetch XML (39,418 characters): Abstract, Introduction, Methods, Results, Discussion, tables and legends. Figure images (9/9) were downloaded into the packet but were not inspected at pixel level; values below come from the text, tables and legends only. External records checked: the retrieved PubMed/PMC record at review time; no separate retraction or correction query was run. Supplement details (including post-treatment clearance testing) were not inspected.*

**Overall:** in 15 patients with CKD stages 1–3 and confirmed *Strongyloides stercoralis* infection, all cleared the parasite after physician-prescribed ivermectin and showed lower fasting blood sugar, serum/urine creatinine, microalbumin and uACR and higher eGFR at 17 months, with 91 altered urinary mass features (13 identified metabolites). The study is an exploratory before–after design with no control group, the ivermectin dose and schedule are not reported, the sample is n = 15, and the title's causal claim ("ivermectin improves kidney function") is not supported by an uncontrolled design in which the drug is only one of many changes over 17 months: **major revisions.**

## Major concerns

1. **The title and abstract claim a causal effect that the uncontrolled before–after design cannot support.** Fifteen patients were sampled at baseline (July 2023) and once at follow-up (March 2025, 17 months after ivermectin), with no control group of *S. stercoralis*-uninfected CKD patients and no untreated infected comparison. The authors state the associations are not causal, yet the title reads "Clearance … using ivermectin improves kidney function". Resolve: retitle to an association/exploratory framing (e.g. " … is associated with changes in kidney function and urinary metabolome"), remove causal verbs from the abstract and conclusion, and state explicitly that the changes may reflect CKD natural history, ageing, other treatments, diet or season rather than parasite clearance or ivermectin.

2. **The ivermectin dose, schedule, adherence and timing relative to sampling are not reported.** The text says only "physician-prescribed ivermectin administered October 2023 (dose and schedule not reported)" and parasite clearance was confirmed in all 15 (details said to be in a supplement). Without dose/regimen, the paper cannot describe ivermectin pharmacology at all, and the 17-month interval between treatment and follow-up leaves the exposure–response relationship undefined. Resolve: report the ivermectin dose (µg/kg), number of doses, interval, adherence, and the date of clearance testing relative to the follow-up sample; if unavailable, state it as a limitation in the abstract.

3. **The multivariate metabolomic result is null while the univariate result is presented as the main finding.** Global PLS-DA did not separate before from after treatment (AUC 0.64, p = 0.16 in negative mode; AUC 0.24, p = 0.97 in positive mode), yet 91 mass features (71 negative: 68 decreased, 3 increased; 20 positive: 15 decreased, 5 increased) and 13 identified metabolites (12 decreased, 1 increased) are reported from univariate selection (p < 0.05, |log2FC| > 1, VIP > 1) in the same n = 15. Resolve: report the multiple-testing-adjusted q values for the 91 features and 13 metabolites, explain why a global null model still yields 91 "altered" features (false-discovery risk), and add an independent validation cohort or at least internal cross-validation if available.

4. **Clinical-biochemistry improvements are modest and unadjusted for multiplicity/confounders.** Fasting blood sugar, serum and urine creatinine, microalbumin and uACR were lower and eGFR higher with p < 0.05 for each at 17 months; six outcomes tested separately at n = 15 have a high family-wise error risk, and changes are within the range expected for small uncontrolled longitudinal samples. Resolve: state the statistical test, correction for multiple outcomes, effect sizes with CIs and the minimal clinically important difference for eGFR/uACR; discuss regression to the mean and seasonal/environmental variation (the paper itself mentions carbendazim exposure).

5. **Partial metabolite identification and pathway claims exceed the data.** Thirteen of 91 features were identified, with candidate markers (urinary sedoheptulose-7-phosphate negatively correlated with serum creatinine; 1-O-galloyl-6-O-cinnamoylglucose negatively correlated with urine creatinine; urinary ascorbic acid increased) and enrichment for glycine/serine metabolism, tyrosine metabolism and glycolysis "partially normalised post-treatment". Resolve: report identification confidence levels (MSI/Schymanski level, MS/MS match scores), correct correlations for multiple testing, and frame the pathway enrichment as exploratory hypotheses.

## Minor / figure-specific

- **Table 1 / cohort:** give the 1,088 screened → 15 enrolled flow with reasons for exclusion, medication list (including antiparasitics/steroids/antihypertensives), comorbidities and CKD aetiology.
- **Time axis:** state the exact dates of each sampling and the interval from ivermectin to follow-up (October 2023 → March 2025 = ~17 months) in the abstract.
- **Figures:** state error bars (SD/SEM), which n each panel uses, and whether paired tests were used; give exact p values rather than asterisks.
- **Metabolomics methods:** report QC samples, pooled QC RSD, blank subtraction, normalisation (urine creatinine/osmolality), instrument parameters and software/version; state whether samples were run in one batch and in what order.
- **Clearance test:** report the method (agar plate culture, Baermann, serology, qPCR) and timing; "post-treatment clearance testing whose details are in a supplement" should be in the main text.
- **Correlations:** give r and p with CIs for the three candidate markers, and correction for the number of tests.

## Typos / editorial

| Where | Text | Should be |
|---|---|---|
| Title | "Clearance … using ivermectin improves kidney function" | change to association framing |
| — | No specific typographical errors recorded in this review pass | — |
| Throughout | "strongyloidiasis" vs "S. stercoralis infection" | standardise after first use |

## What holds up (for balance)

- The clinical question is worthwhile: strongyloidiasis is under-diagnosed in CKD, and the cohort of 15 with confirmed infection and stage 1–3 CKD is carefully phenotyped (mean age 65.27 ± 9.81 y; 7 male, 8 female; 3/9/3 across stages 1/2/3).
- Parasite clearance was confirmed in all 15 patients, so the exposure (ivermectin treatment of infection) is real even if the regimen is unreported.
- The study combines conventional renal biomarkers with untargeted LC/Q-TOF urinary metabolomics in both negative and positive electrospray modes, and reports the global multivariate result honestly (PLS-DA null).
- The candidate markers (sedoheptulose-7-phosphate, 1-O-galloyl-6-O-cinnamoylglucose, ascorbic acid) and enriched pathways are specific, hypothesis-generating leads.
- The authors explicitly state that associations are not causal; ethics, consent and data availability are declared; no retraction or correction appears on the retrieved record.

**Suggested decision:** major revisions. The uncontrolled n = 15 before–after design cannot support the title's causal "ivermectin improves kidney function" claim, and the missing dose/schedule, unadjusted univariate metabolomics against a null global model, and modest unadjusted biochemical changes must be corrected and reframed before the paper is publishable.
