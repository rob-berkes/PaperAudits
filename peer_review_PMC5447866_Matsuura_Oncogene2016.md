# Peer review — Matsuura et al., *Oncogene* 2017;36(12):1698–1706

**Manuscript:** Downregulation of the proapoptotic protein MOAP-1 by the UBR5 ubiquitin ligase and its role in ovarian cancer resistance to cisplatin
**Authors:** K Matsuura, N-J Huang, K Cocce, L Zhang, S Kornbluth (Duke University Medical Center)
**Identifiers:** DOI 10.1038/onc.2016.336 · PMID 27721409 · PMCID PMC5447866
**Reviewer:** [name] · **Date:** 2026-12-27 · **Recommended decision:** Major revisions

---

*Scope note: the review is based on the full main text, pixel-level inspection of all five main figures (blots, plots, IHC), and external records — Cellosaurus (cell lines), Addgene #37188 (Flag-UBR5 plasmid), the PubMed record (no retraction/correction on record), and the published peer commentary on this paper (Eblen & Bradley, Transl Cancer Res 2017;6(Suppl 1):S18–S21). The two supplementary files (S1–S6) are gated behind a captcha/redirect wall on PMC and could not be retrieved; comments on supplementary content rest on legend references only.*

**Overall:** a well-conceived mechanistic study (UBR5 as a cell-cycle-regulated E3 for MOAP-1, coupled to cisplatin resistance), but several headline claims outrun the data. **Major revisions.**

## Major concerns

1. **The patient-tumor MOAP-1 finding is not statistically supported, yet stated as fact.** Figure 5e prints MOAP-1 *P*=0.1731 (n=11 vs 9), and the Results concede "we did not have sufficient samples to prove statistical significance" — but the Introduction states flatly "Conversely, MOAP-1 was downregulated in the resistant tumors." The independent published commentary makes the same point. Also: four proteins tested per cohort with raw *P*=0.019/0.0007/0.0138/0.173 — after Bonferroni correction (×4) only Dyrk2 survives; no normality testing, no blinding, no multivariable adjustment for stage/residual disease, an arbitrary 6-month PFI cutoff, and a single retrospective cohort (1999–2002) with no validation set. The clinical-correlation claim should be tempered and the statistics corrected.

2. **MOAP-1-dependence of the resistance phenotype is only shown in parental A2780.** The epistasis (MOAP-1 co-knockdown reversing UBR5-KD sensitization) is Figure 4b in A2780 only. In the actual resistant lines (Figure 5c: A2780CIS, Tyknu-cisR) there is no MOAP-1 arm, so "UBR5 knockdown sensitizes resistant cells via MOAP-1" is inferred, not demonstrated. UBR5 has many substrates (the paper's own Figure 2a shows PEPCK/DUBA accumulation) and ligase-independent functions (transcriptional co-activation; the commentary notes UBR5-driven Mcl-1 regulation), so the sensitization may not be MOAP-1-exclusive. Add double-knockdown/rescue in the resistant pairs.

3. **The apoptotic competence of the resistant lines is never characterized.** Total Bax levels after cisplatin are never measured in resistant vs sensitive cells; only active-Bax (6A7) after UBR5 KD in parental A2780 is shown. Published work indicates A2780/A2780CIS resistance arises *downstream* of functional p53/p73 (PMC3249122), and that restoring Bax-dependent death — e.g., via p73 upregulation — is required to kill the resistant clone (*Mol Cancer Ther* 2008;7:1410); reduced Bax has also been reported in cisplatin-resistant derivatives (PMC3348888). If the resistant background cannot mount a Bax response at all, MOAP-1-driven activation of pre-existing Bax may be insufficient. This alternative needs addressing. Relatedly: no IC50 or resistance factor is quantified for A2780CIS or Tyknu-cisR anywhere — the "resistance" of these lines is nowhere measured.

4. **"Direct" UBR5–MOAP-1 binding and the etoposide "dissociation" are weakly supported.** Figure 1c has no GST-alone control lane; the co-purified band is faint with a degradation smear below it, and the "direct interaction" claim rests on it. Figure 1a's silver-stained IP is dominated by antibody heavy/light chains, with no silver-stained input, and Flag-MOAP-1 input rises with etoposide (confounding the Co-IP comparison). Critically, etoposide/cisplatin reduce UBR5 protein — their own Figure 5a notes cisplatin "markedly decreased UBR5 protein in A2780" — so the reported "dissociation" of UBR5 from MOAP-1 after etoposide (100 µM, a high dose) may simply reflect UBR5 loss rather than regulated complex disassembly. Distinguish with MG132/CHX or UBR5 mRNA measurements, or re-interpret.

5. **EDVP/Dyrk2 "cooperation" is mechanistically incomplete.** Figure 3b tests only the full recombinant combination — no single-component omission, no kinase-dead Dyrk2, no defined phosphorylation step. There is no evidence MOAP-1 is a DYRK2 phospho-substrate (no in vitro kinase assay, no phospho-site mutant, no phospho-specific blot), yet the EDVP paradigm (katanin p60, TERT) requires substrate phosphorylation for VprBP recognition — the Discussion concedes prior substrates needed Dyrk2 phosphorylation. Also unaddressed is the localization paradox the commentary raises: UBR5 is nuclear (even on overexpression) while MOAP-1 is mitochondrial/plasma-membrane — where and when do they interact?

6. **The cell-cycle claim (Figure 2e) is under-powered.** n=2, HeLa only, double-thymidine synchronization (replication stress itself perturbs UBR5/MOAP-1 and the checkpoint). "UBR5 ... acting specifically from late S phase to G2" overstates a two-experiment observation in one line. Add UBR5 levels across the cycle, more replicates, and an orthogonal synchronization (e.g., nocodazole/mitotic shake-off).

7. **Apoptosis readout gaps.** Annexin V single stain only — no PI/7-AAD to separate early apoptosis from late/secondary necrosis (relevant at 48 h cisplatin), no caspase-3/7 activity, no isotype control or gating strategy described; "Annexin V-positive" will overcount death. No clonogenic or long-term survival assay despite the resistance framing. Figure 5c reports only threshold asterisks (*P*<0.005 / *P*<0.05) with n=4 buried in the legend — give exact P values and list all tested comparisons.

8. **Reagent provenance and validation.** A2780/A2780CIS "purchased from Sigma" with no catalog number or clone identity (an unusual source for A2780CIS); Tyknu-cisR is an uncharacterized gift (Cellosaurus CVCL_3221 = TYK-nu.CP-r; the original 1989 isolation is never cited). The Flag-UBR5 construct (Addgene #37188, pCMV-Tag2B EDD) carries a repository-annotated K503R missense of unknown functional consequence — the authors report no construct verification; confirm the Flag-UBR5 used for the reciprocal Co-IP (S1B) is intact or corroborate with a second construct. MOAP-1 epistasis uses a single siRNA with no siRNA-resistant rescue; no antibody validation (KO/overexpression) for endogenous blots. Uncropped blots (S6) cover only the two in vitro ubiquitination panels — request full membranes for every immunoblot. No STR authentication or mycoplasma testing for any line.

9. **"Attractive therapeutic target" exceeds the data.** No in vivo data, no pharmacological UBR5 inhibition (only siRNA), no resistant tumor models. (For context, in vivo xenograft data exist from the Bradley/Eblen group, but this paper provides none.) Soften or add data.

## Minor / figure-specific

- **Fig 1a** (the discovery experiment, including the MS identification): n=2.
- **Fig 1b:** the UBR5 signal in the Flag-negative input lane appears absent or markedly weaker than the Flag-positive input — unexpected for endogenous UBR5; provide the uncropped membrane or explain lane arrangement/exposure.
- **Fig 2b:** the CHX-chase quantification plot appears to lack error bars although the legend states means±s.e.m. — verify.
- **Fig 2d/3b:** no minus-E1 / minus-ubiquitin / minus-ATP reconstitution controls shown.
- **Fig 5a:** the two pairs use different regimens (A2780 pair, 24 h dose series; Tyknu pair, single 10 µM / 6 h condition), hampering cross-pair comparison; 6 h is a short window for MOAP-1 accumulation kinetics.
- **Fig 5b:** n=2 for the resistant-line knockdown validation.
- **Fig 5e:** legend references asterisks but the figure prints P values with no asterisks; add multiple-testing correction.
- **Fig 5f:** IHC is 3 fields/group, "representative," no scale bars, no magnification, no scoring, no blinding, no negative controls — supportive only.
- **Methods:** "Mini Beadbeater ... 20 s at 25 r.p.m. × 100 s" (bead beaters aren't specified in r.p.m.), and centrifugation steps given in r.p.m. without g-force/rotor radius.

## Typos / editorial

| Where | Text | Should be |
|---|---|---|
| Methods (Co-IP buffer) | "leupepcin" | leupeptin |
| Fig 5d legend | "high-grade serious ovarian cancer" | high-grade **serous** (also inconsistent with Methods "serous epithelial") |
| Ref 17 | "Garcí-Higuera" | García-Higuera |
| Results | "E2 (Ubc5Hb)" | UbcH5b (Methods/legend have it right) |
| Fig 5b legend | "Pairs of sensitive and resistant of A2780 and Tyknu cells" | grammar — drop "of" |
| Throughout | "Tyknu cisR" / "Tyknu-cisR" / "TyknuCisR" | standardize |

## What holds up (for balance)

- Two independent UBR5 siRNAs plus PEPCK/DUBA positive controls for ligase activity.
- Reconstituted ubiquitination with catalytic-dead C2768A; reciprocal Co-IP.
- Epistasis in A2780 (MOAP-1 co-KD reversing both apoptosis and active-Bax); the Figure 4b significance annotations correctly mark siCtrl vs siUBR5 and siUBR5 vs double-KD.
- Paired sensitive/resistant lines plus a patient cohort; limitations honestly acknowledged in the text.

**Suggested decision: major revisions.** The mechanistic core (UBR5 degrades MOAP-1; UBR5 KD restores cisplatin sensitivity) is plausible and partially supported, but the patient-correlation, MOAP-1-dependence-in-resistant-cells, and EDVP/phosphorylation claims need substantially more evidence or tempering, and the figure/statistical documentation needs tightening.