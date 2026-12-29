# PaperAudits run summary — pharmacology: ivermectin — last 90 days (2026-09-29 to 2026-12-28)

| Run metadata | |
|---|---|
| Area | pharmacology: ivermectin |
| Window | last 90 days (cutoff 2026-09-29; selector window 2026-09-30 to 2026-12-29) |
| Sources | europepmc, arxiv, openalex |
| Max papers | 10 |
| Run id | pharmacology-ivermectin-20261228 |
| Generated | 2026-12-28 |
| Selected / reviewed | 10 / 10 |
| Funnel | 60 raw records → 57 unique after dedupe → 10 selected (47 dropped by screening) |

*Scope note: eight of the ten selected papers were reviewed on retrieved full text — five from PMC efetch XML, one from the bioRxiv HTML full text, one from the ScienceDirect open-access HTML, and one from an open-access PDF; two (Ghorbaninezhad et al.; Atzori et al.) were reviewed from abstract and metadata only because the full text was paywalled or blocked. Figure images were not inspected at pixel level; figure legends, tables and reported numbers in the text were used. No formal retraction/correction search was run beyond the retrieved records. Search notes: Europe PMC and OpenAlex supplied all 25 + 25 candidate records; arXiv returned 0 records inside the 90-day window (its window was relaxed to the most recent 10 hits, all pre-window, and none were selected).*

## Overview

- **Clinical efficacy is real but unevenly evidenced.** The strongest positive signal in the window is the multicentre open-label randomised trial in acute chikungunya (Chusri et al.): oral ivermectin 400 µg/kg/day for 3 days shortened joint-pain clearance (Abstract/Table 2: median 3.5 vs 12.0 days; adjusted HR 3.65, 95% CI 2.28–5.84) and reduced persistent joint pain at 1 month from 30.0% to 6.6% (adjusted OR 0.08, 0.03–0.21), with no serious adverse events and no ECG signal. The Results text and Discussion, however, print different primary numbers (4.0 vs 15.0 days; 18.3% vs 70.0%), so the effect size is not yet stable. The Italian scabies consensus (Atzori et al., abstract only) unanimously makes ivermectin first-line therapy, and the uncontrolled n = 15 CKD study (Tunbenjasiri et al.) reports improved renal biomarkers after *Strongyloides* clearance.
- **Anticancer repurposing is contradicted by the best-powered negative data.** The NCI Developmental Therapeutics Program screen (Alcoser et al., bioRxiv preprint) found no tumour-growth inhibition across 60 NCI-60 cell lines (median GI50 > 3 µM), 32 patient-derived colorectal organoids and five mouse tumour models at 7.5 mg/kg with PK-verified exposures (troughs ≥ ~0.5 µM, about 10× the clinical Cmax); combinations with fenbendazole or mebendazole were inactive at clinically relevant concentrations. The IJMS review (Codini et al.) independently computes that 5 µM ivermectin ≈ 4,380 ng/mL is ~94–143× the human peak plasma level (~30.6–46.6 ng/mL after 12 mg), with ~93% protein binding. The two agree: essentially all in vitro anticancer activity sits two to three orders of magnitude above clinically achievable exposure.
- **Toxicity at supra-therapeutic exposure is multisite and convergent.** Moreira et al. show that 1–100 µM ivermectin impairs isolated rat brain and liver mitochondria at several sites — ADP-stimulated (state III) respiration, electron transfer (complex I→III and II→III; complex II), membrane fluidity, lipid peroxidation and ATP synthesis — with most effects significant from 5–100 µM, far above the 0.03–0.06 µM therapeutic Cmax. The Cureus case (Blackmer et al.) links prolonged encephalopathy to two months of self-administered 10 mg/day ivermectin alongside 10 potential CYP3A4 inhibitors, with P-glycoprotein efflux failure as a proposed co-factor. Together these define a dose- and interaction-dependent toxicity envelope, not a wider therapeutic window.
- **Mechanistically the field is moving beyond neuromuscular GluCl.** Liu et al. show that the *Ascaris suum* intestine releases GluCl-expressing extracellular vesicles, that ivermectin inhibits EV secretion with an IC50 of 64 nM and remodels immune/digestive cargo (including the efflux transporter MDR-1). Ain et al. synthesise the endectocide story in which parent drug plus active human metabolites M1/M3/M6 kill *Anopheles*; yet the malaria field shows entomological efficacy without consistent epidemiological benefit — BOHEMIA Kenya reported 26% lower infection incidence (IRR 0.74), while BOHEMIA Mozambique, MATAMAL and RIMDAMAL II were null, and a 2026 meta-analysis of 10 trials found consistent mosquito mortality but no uniform reduction in human malaria prevalence.
- **Immunomodulation is plausible but poorly characterised.** Ghorbaninezhad et al. (abstract only) report that ivermectin shifts human monocyte-derived dendritic cells toward higher CD86 with lower CD11c and HLA-DR and a mixed cytokine-transcript signature (IL-12, IL-10 and TNF-α up; arginase 1, TGF-β and IDO down), leaving the net effect on T-cell activation unresolved. The chikungunya trial's faster CRP decline and its post-hoc mediation analysis (62.1% of the clinical effect mediated by viral AUC, 37.9% direct) point to a possible host-directed component, but both remain hypothesis-generating.
- **Open questions and evidence gaps.** (i) Reconcile the chikungunya RCT numbers and pre-specify the analysis; (ii) test whether the nanomolar intestinal-EV effect (IC50 64 nM) occurs in vivo and alters host immunity; (iii) define free-drug exposure targets for each proposed repurposed indication given ~93% protein binding; (iv) establish repeat-dose and weight-band safety (scabies in obesity, chronic self-medication); (v) resolve the net immune direction (pro- vs anti-inflammatory) in functional T-cell assays; (vi) strengthen the evidence base, which in this window includes a preprint, an expert consensus, two narrative reviews and two abstract-only records.

## Papers

### 1. Chusri et al., *Emerging microbes & infections* 2026

**Title:** Efficacy of early ivermectin administration in acute chikungunya virus infection: a multicenter, open-label, randomized controlled trial
**Identifiers:** DOI 10.1080/22221751.2026.2765975 · PMID 43038110 · PMCID PMC13836596 · sources: europepmc
**Links:** [doi](https://doi.org/10.1080/22221751.2026.2765975) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43038110/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13836596/)
**Evidence basis:** full text (PMC efetch XML, 62,309 chars) · rank 1 of 10 (relevance 9.68)

**Research question.** In adults with acute RT-PCR-confirmed chikungunya (CHIKV) presenting within 72 h of symptom onset, does oral ivermectin added to standard care accelerate acute joint-pain resolution and reduce persistent joint pain at 1 month?

**Methods.** Multicentre (four hospitals, southern Thailand), open-label, non-placebo-controlled 1:1 randomised trial; enrolment January 2018 – December 2022; retrospectively registered (NCT06259383, February 2024). 127 adults randomised (63 ivermectin, 64 control); ivermectin 400 µg/kg/day orally × 3 days (weight-banded 18–30 mg/day) plus standard care versus standard care alone; 7 lost to follow-up → 120 (60/60) analysed as complete cases. Co-primary outcomes: time to joint-pain clearance (Kaplan–Meier; Cox model adjusted for age, sex, onset-to-enrolment, joint-pain count, VAS, baseline viral load) and persistent joint pain at day 30 (adjusted logistic regression). Laboratory staff and biostatisticians were blinded; clinicians and patients were not.

**Key findings.** Abstract and Table 2: median joint-pain clearance 3.5 days (IQR 2–6) versus 12.0 days (IQR 8–35.3), adjusted HR 3.65 (95% CI 2.28–5.84; p < 0.0001); persistent joint pain at 1 month 6.6% (4/60) versus 30.0% (18/60), adjusted OR 0.08 (0.03–0.21; p < 0.0001). Fever clearance 2.0 vs 5.0 days (aHR 2.84); viral clearance 4.0 vs 8.5 days (aHR 3.12); mean 7-day viral AUC 14.2 (SD 3.1) vs 32.4 (SD 5.6); faster CRP decline. No serious adverse events; rash 50.0% vs 46.7% (p = 0.86); no arrhythmia or QTc prolongation on ECG; transient creatinine elevation 5.0% vs 15.0% (p = 0.13). All 120 isolates belonged to the ECSA Indian Ocean lineage.

**Limitations.** The Results text and Discussion give different primary numbers from the Abstract/Table 2 (4.0 days [IQR 2.0–7.0] vs 15.0 days [IQR 11.0–22.0]; 11 [18.3%] vs 42 [70.0%] with persistent pain at day 30), an internal inconsistency that must be resolved. The Discussion claims "100% participant retention at 1 month without attrition bias" despite 7 participants lost to follow-up and a complete-case analysis (ITT claimed but not delivered). Open-label design and patient-reported primary endpoint; retrospective registration; post-hoc mediation analysis (62.1% mediated) without a pre-specified plan; controls had longer NSAID exposure (12.4 vs 3.8 days); 70% of participants from one centre, randomisation not stratified by centre, single circulating lineage; enrolment target 120 powered on an assumed 70% control prevalence that Table 2 (30%) does not reproduce.

**Relevance to ivermectin pharmacology.** The strongest clinical efficacy signal in the window for a non-antiparasitic indication, and the only randomised trial of high-dose ivermectin (400 µg/kg/day × 3 days, roughly 2–3× the single anthelmintic dose) with ECG safety monitoring. The proposed mechanism — host importin α/β inhibition blocking CHIKV nsP2 nuclear translocation — is host-directed and plausible in a narrow early-treatment window. It contrasts with the null clinical endpoints of the earlier dengue trial (Suputtamongkol et al., *Clin Infect Dis* 2021) and with the unattainable micromolar exposures of the anticancer literature, but the numerical inconsistencies must be reconciled first.

### 2. Liu et al., *PLoS neglected tropical diseases* 2026

**Title:** Ivermectin inhibits intestinal extracellular vesicle release and alters immune-related protein cargo in Ascaris suum
**Identifiers:** DOI 10.1371/journal.pntd.0014894 · PMID 43071692 · PMCID PMC13843905 · sources: europepmc
**Links:** [doi](https://doi.org/10.1371/journal.pntd.0014894) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43071692/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13843905/)
**Evidence basis:** full text (PMC efetch XML, 77,721 chars; 9/9 figures downloaded, legends read) · rank 2 of 10 (relevance 9.10)

**Research question.** Does the intestine of the parasitic nematode *Ascaris suum* release extracellular vesicles (EVs), does ivermectin inhibit that release, and does ivermectin alter the immune- and digestion-related protein cargo of those EVs?

**Methods.** Ex vivo dissected adult female *A. suum* intestines divided into anterior/middle/posterior regions, incubated 4 h at 37 °C in *Ascaris* perienteric fluid + 0.01% DMSO ± ivermectin; EV quantification and sizing (N = 14 worms), TEM, dose–response from 100 pM to 10 µM (N = 6), size-subset analysis by two-way ANOVA; LC–MS/MS proteomics of EVs from 5 ivermectin-treated vs 5 DMSO-treated worms (candidates at unadjusted p < 0.05 and |log2FC| > 1, with enrichment tests); GluCl subunit RT-PCR (Asu-glc-2, -3, -4, avr-14) and isoform mapping on paired intestine/body wall from five worms.

**Key findings.** The intestine releases EVs (7.60 × 10¹¹ ± 5.16 × 10¹⁰ particles/mL whole intestine; highest per mg in the anterior region; 50–400 nm, modal 168–187 nm; cup-shaped on TEM). 1 µM ivermectin reduced EV concentration in all three regions; the dose–response gave an IC50 of 64 nM, with ~27% of release ivermectin-insensitive. Inhibition was size-selective (greatest in 101–150 nm, 67–69%; least in 201–250 nm, 46–57%). Proteomics found 1,574 proteins, 100 (6.4%) immune-related and 140 (8.9%) digestive; 38 proteins were differentially abundant (15 up, 23 down), including 11 immune-related (6 up, 5 down; OR 6.6, p = 1.1 × 10⁻⁵) — phospholipase A2, transthyretin-like proteins, small heat-shock antigen OV25-2 and NF-κB p105 down, MDR-1 down; digestive proteins also enriched (OR 3.33, p = 0.0047). All four GluCl subunit transcripts were detected in the intestine.

**Limitations.** Ex vivo incubations rather than intact parasites or host infection; no host-cell functional assay of EV uptake or immune modulation; candidate differential proteins selected at unadjusted p < 0.05 with n = 5 vs 5; the GluCl→EV link is inferential (no antagonist, knockdown or calcium imaging) and GluCl evidence is transcript-level only; phenotypic experiments used 1–10 µM though the IC50 is 64 nM; *A. suum* models human *A. lumbricoides*.

**Relevance to ivermectin pharmacology.** Extends ivermectin's mode of action beyond neuromuscular GluCl activation to the nematode intestinal secretory interface: a nanomolar IC50 (64 nM) for EV release sits near clinically relevant free concentrations, and the cargo shifts include putative immunomodulators and the P-glycoprotein/ABC transporter MDR-1, a candidate marker of macrocyclic-lactone resistance. The work links anthelmintic pharmacodynamics to host–parasite communication and suggests intestinal EV signatures as candidate markers of drug exposure or susceptibility.

### 3. Moreira et al., *Toxicology in vitro* 2026

**Title:** Ivermectin impairs brain and liver mitochondrial bioenergetics through multisite disruption of electron transport, membrane fluidity and integrity, and ATP synthesis
**Identifiers:** DOI 10.1016/j.tiv.2026.106322 · PMID 43078402 · PMCID — · sources: europepmc (Toxicology in Vitro 2027;119:106322, Epub 2026-11-24)
**Links:** [doi](https://doi.org/10.1016/j.tiv.2026.106322) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43078402/)
**Evidence basis:** full text (ScienceDirect open-access HTML, CC BY 4.0, 116,960 chars; tables read) · rank 3 of 10 (relevance 8.61)

**Research question.** Does ivermectin directly impair mitochondrial bioenergetics in isolated rat liver and brain mitochondria, and at which sites of the electron-transport chain, membrane and ATP-synthesis machinery does it act?

**Methods.** Mitochondria isolated from liver and brain of male Wistar rats (200–280 g); ivermectin 1–100 µM (DMSO ≤ 0.5%); N = 5 independent mitochondrial preparations per experiment (N = 3 for pyrene fluidity and HPLC nucleotides); one-way ANOVA with Student–Newman–Keuls post hoc (p ≤ 0.05). Assays: polarographic oxygen uptake with glutamate or succinate ± ADP (states III/IV, RCR, ADP/O); enzyme activities in disrupted mitochondria; membrane potential (safranin O); swelling (energised, valinomycin de-energised, Ca²⁺-induced permeability transition); pyrene membrane fluidity; ROS; TBARS lipid peroxidation; ATP/ADP/AMP by HPLC.

**Key findings.** State III respiration was inhibited concentration-dependently; at 100 µM, succinate-driven state III fell by 82% (liver) and 67% (brain), glutamate-driven by 49% and 34%; glutamate state IV was stimulated (+228% liver, +73% brain); RCR fell to 1.00 from 25 µM onward. ΔΨ declined from 1 µM (~80% reduction at 50 µM). At 100 µM: NADH oxidase −51%, succinate oxidase −52%, succinate dehydrogenase −59%, NADH–cytochrome c reductase −52%, succinate–cytochrome c reductase −54%; no direct effect on complex I, III or IV. F1F0-ATPase was +56% in intact mitochondria at 100 µM but inhibited in disrupted and uncoupled mitochondria; ATP and ADP consumption fell at 100 µM with AMP rising. Membrane fluidity decreased from 5 µM; lipid peroxidation rose from 5 µM (+45% at 100 µM); ROS were not significantly changed; Ca²⁺-induced swelling fell from 10 µM; valinomycin swelling rate fell from 5 µM.

**Limitations.** Concentrations (1–100 µM) are far above human therapeutic Cmax (0.03–0.06 µM after 150–200 µg/kg), as the authors acknowledge; effects are mostly significant only at 10–100 µM. Isolated organelles without cells or organisms; no intracellular exposure measurement, binding assay or rescue experiment, so the primary lesion (membrane rigidification vs lipid peroxidation vs direct enzyme effects) remains unresolved. Several conclusions are indirect (adenine nucleotide translocase inferred), N = 3 for two assays, male rats only, and enzymology was performed in liver mitochondria only.

**Relevance to ivermectin pharmacology.** Provides a multisite, concentration-dependent mechanism for ivermectin neurotoxicity and hepatotoxicity at supra-therapeutic exposure — relevant to overdose, prolonged off-label self-administration, CYP3A4-inhibitor polypharmacy and P-glycoprotein deficiency. It also mechanistically underpins the anticancer "mitochondrial dysfunction" hypothesis while showing why that hypothesis is unlikely to translate: the required concentrations are two to three orders of magnitude above clinically achievable plasma exposure.

### 4. Alcoser et al., *bioRxiv* 2026

**Title:** Lack of Tumor Growth Inhibition by Ivermectin in Preclinical Human Cancer Models
**Identifiers:** DOI 10.64898/2026.12.15.773906 · Europe PMC PPR1395949 · preprint posted 2026-12-16 · sources: europepmc, openalex
**Links:** [doi](https://doi.org/10.64898/2026.12.15.773906) · [europepmc](https://europepmc.org/article/PPR/PPR1395949)
**Evidence basis:** full text (bioRxiv HTML full-text page, 130,332 chars; supplementary tables not read) · rank 4 of 10 (relevance 8.56)

**Research question.** Does ivermectin inhibit the growth of human and mouse tumour cells and tumours at clinically achievable exposures, alone or combined with the antiparasitic benzimidazoles fenbendazole and mebendazole?

**Methods.** In vitro: NCI-60 HTS384 panel (60 cell lines, 9 histologies, 72 h, 0.01–100 µM, 8 technical replicates, STR/mycoplasma tested); 32 patient-derived colorectal organoids (NCI PDMR, 168 h, 10-point series, n = 4); combination matrices with fenbendazole and mebendazole. In vivo: MTD in non-tumoured NSG mice (5, 7.5, 10 mg/kg QD5, oral and IP), then 7.5 mg/kg QD5 × ≥2 cycles in syngeneic 4T1, B16-F10 and Lewis Lung-DCTD and xenograft MOLT4 and MDA-MB-231 models, with doxorubicin, paclitaxel or cyclophosphamide positive controls (n = 8 per group; vehicle n = 16). LC–MS/MS pharmacokinetics after single 10 mg/kg and repeat 7.5 mg/kg dosing (n = 3 per time point).

**Key findings.** In the NCI-60 panel the median GI50 was > 3 µM (roughly 60-fold above the 0.05 µM clinical Cmax) and no viability effect appeared at clinically achievable concentrations in the 32 organoids (serum binding shifted potency). MTD was 7.5 mg/kg in NSG mice (10 mg/kg caused distress). At 7.5 mg/kg ivermectin did not inhibit tumour growth in any of the five models by either route; chemotherapy positive controls were active in four of five models (optimal %T/C 12.9, 25.6, 1.2 for cyclophosphamide; 32.7 for doxorubicin). Exposures exceeded the clinical threshold: single 10 mg/kg gave Cmax 1.5 µM (oral) and 3.1 µM (IP) at 4 h; repeat 7.5 mg/kg maintained troughs ≥ ~0.5 µM (~10× clinical Cmax). Ivermectin, fenbendazole and mebendazole were inactive alone and combined across the clinically relevant 4 × 4 matrix (0.003–0.1 µM ivermectin; 0.01–0.3 µM benzimidazole).

**Limitations.** Preprint, not yet peer reviewed; supplementary tables not examined. The 4T1 subline was refractory to doxorubicin and paclitaxel as well as ivermectin (positive-control failure); the 7.5 mg/kg NSG MTD is lower than doses reported elsewhere (30–40 mg/kg in BALB/c), so the maximum tested exposure may not capture all regimens in the positive literature; fixed concentration ranges and endpoints; no formal metastasis study (B16-F10 lung metastasis could not be evaluated because baseline metastasis was too low). The authors discuss but do not experimentally resolve discordance with published studies.

**Relevance to ivermectin pharmacology.** The most extensively powered pharmacological test of ivermectin's anticancer repurposing in the window: across 60 cell lines, 32 patient-derived organoids and five mouse tumour models with PK-verified exposures exceeding clinical Cmax, there was no antitumour activity at clinically achievable concentrations, and in vitro activity required ~60× the clinical Cmax. It supports the exposure-gap critique in the Codini review and the mitochondrial-toxicity study.

### 5. Ghorbaninezhad et al., *Immunopharmacology and immunotoxicology* 2026

**Title:** Ivermectin and dendritic cell function: insights into inflammatory and anti-inflammatory dynamics
**Identifiers:** DOI 10.1080/08923973.2026.2764738 · PMID 43063182 · PMCID — · sources: europepmc (published online 2026-11-20)
**Links:** [doi](https://doi.org/10.1080/08923973.2026.2764738) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43063182/)
**Evidence basis:** abstract and metadata only (PubMed record and publisher landing page; full text paywalled at Taylor & Francis) · rank 5 of 10 (relevance 8.45)

**Research question.** Do direct effects of ivermectin on human monocyte-derived dendritic cells (moDCs) alter their surface phenotype and the expression of inflammatory and regulatory genes, as a possible immunomodulatory mechanism relevant to cancer immunotherapy?

**Methods.** As reported in the abstract: moDCs generated from human peripheral blood monocytes, treated with "a nontoxic concentration" of ivermectin and stimulated with lipopolysaccharide; surface markers by flow cytometry; transcript levels by quantitative real-time PCR. The ivermectin concentration, donor number, replicates and statistics are not available in the abstract.

**Key findings.** Compared with control DCs, ivermectin-treated DCs showed higher surface CD86 and lower surface CD11c and HLA-DR; transcripts for IL-12, IL-10 and TNF-α increased while arginase 1, TGF-β and IDO decreased. The authors conclude that ivermectin altered both inflammatory and regulatory features of moDCs and state that the net effect on T-cell activation remains unresolved (higher CD86 with lower HLA-DR and higher IL-10), calling for functional T-cell assays in vitro and in vivo.

**Limitations.** Abstract-only evidence: the "nontoxic" ivermectin concentration, its clinical achievability, donor count, statistical treatment and LPS dose are unknown here; single in vitro LPS-stimulated moDC model; marker and transcript changes without protein-level or functional confirmation; the transcriptional signature is mixed (IL-12/TNF-α and IL-10 up, HLA-DR down), so directionality is uncertain; paywalled, no PMC copy.

**Relevance to ivermectin pharmacology.** Adds to the evidence that ivermectin is not merely an anthelmintic: it shifts antigen-presenting cell phenotype and cytokine transcription at a "nontoxic" concentration, a plausible link to the immunomodulatory effects invoked for antiviral (e.g. CRP clearance in the chikungunya trial) and anticancer hypotheses. Given the abstract-only basis, mixed direction and unknown exposure, it is hypothesis-generating rather than probative.

### 6. Codini et al., *International journal of molecular sciences* 2026

**Title:** Ivermectin and Pharmacological Ascorbate in Cancer: Mechanistic Insights, Translational Challenges, and the Rationale for Future Combination Studies
**Identifiers:** DOI 10.3390/ijms272210298 · PMID 43091922 · PMCID PMC13802382 · sources: europepmc
**Links:** [doi](https://doi.org/10.3390/ijms272210298) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43091922/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13802382/)
**Evidence basis:** full text (PMC efetch XML, 77,272 chars; text and tables read) · rank 6 of 10 (relevance 8.23)

**Research question.** What is the mechanistic and preclinical rationale, and what are the pharmacological limits, for combining ivermectin with pharmacological (high-dose intravenous) ascorbate in cancer?

**Methods.** Narrative review; literature searched in PubMed/MEDLINE, Scopus and Web of Science up to October 2026 plus reference-list screening; no formal screening, risk-of-bias assessment or quantitative synthesis (stated explicitly); evidence organised by compound, setting and single-agent versus combination use, with comparative tables.

**Key findings.** Both agents affect ROS generation, mitochondrial function, autophagy, apoptosis and cancer-relevant signalling (PI3K/AKT/mTOR, WNT/β-catenin, PAK1, YAP/TAZ) through different mechanisms; pharmacological ascorbate acts via intravenous millimolar H2O2 generation and as a dioxygenase (TET) cofactor. No preclinical or clinical cancer study directly testing the ivermectin + ascorbate combination was identified; the rationale is built from separate evidence and described as unproven. Pharmacokinetic bottleneck: 5 µM ivermectin ≈ 4.38 µg/mL (4,380 ng/mL), ~94–143× the mean human peak plasma concentration of 30.6–46.6 ng/mL after 12 mg (molecular weight ~875 g/mol), with ~93% plasma-protein binding (free fraction ~7%). Preclinical anticancer activity varies by model and is largely in vitro; ascorbate has clinical combination trials (pancreatic cancer, glioblastoma) that do not involve ivermectin.

**Limitations.** Narrative review without protocol, systematic screening or risk-of-bias appraisal; selection may be biased and no quantitative effect estimate is possible; the combination rationale is speculative by the authors' own statement; most cited ivermectin data use concentrations well above clinical exposure; reliance on heterogeneous preclinical models; AI-assisted figure generation disclosed.

**Relevance to ivermectin pharmacology.** Supplies the quantitative exposure argument central to ivermectin repurposing: micromolar in vitro concentrations are 100-fold or more above clinically achievable plasma levels, and free drug is further limited by ~93% protein binding. It defines the PK/PD, biomarker and safety work required before any cancer combination study and aligns with the null NCI screen and the mitochondrial-toxicity study in this run.

### 7. Tunbenjasiri et al., *PeerJ* 2026

**Title:** Clearance of Strongyloides stercoralis infection using ivermectin improves kidney function and modulates untargeted urinary metabolomic profile in patients with early-stage chronic kidney disease
**Identifiers:** DOI 10.7717/peerj.21832 · PMID 42968817 · PMCID PMC13724049 · sources: europepmc
**Links:** [doi](https://doi.org/10.7717/peerj.21832) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/42968817/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13724049/)
**Evidence basis:** full text (PMC efetch XML, 39,418 chars; 9/9 figures downloaded, legends read) · rank 7 of 10 (relevance 7.84)

**Research question.** In patients with early-stage chronic kidney disease (CKD stages 1–3) and confirmed *Strongyloides stercoralis* infection, does antiparasitic treatment with ivermectin alter kidney function and the untargeted urinary metabolomic profile?

**Methods.** Exploratory before–after longitudinal study: 1,088 individuals screened, 15 patients with CKD stages 1–3 and confirmed strongyloidiasis enrolled (mean age 65.27 ± 9.81 y; 7 male, 8 female; 3 stage 1, 9 stage 2, 3 stage 3). Baseline July 2023; physician-prescribed ivermectin October 2023 (dose/schedule not reported); follow-up March 2025 (17 months after treatment). Serum/urine biochemistry paired with untargeted LC/Q-TOF MS urinary metabolomics in negative and positive modes (PCA/PLS-DA; univariate selection p < 0.05, |log2FC| > 1, VIP > 1; metabolite identification; pathway enrichment); parasite clearance confirmed in all 15.

**Key findings.** At 17 months after ivermectin all 15 patients had cleared the parasite, and fasting blood sugar, serum and urine creatinine, microalbumin and uACR were lower while eGFR was higher (p < 0.05 each). Global multivariate urine profiles did not separate before from after treatment (PLS-DA AUC 0.64, p = 0.16 negative mode; AUC 0.24, p = 0.97 positive mode). Univariate analysis identified 91 altered mass features (71 negative: 68 down, 3 up; 20 positive: 15 down, 5 up); 13 metabolites were identified (12 down, 1 up). Urinary sedoheptulose-7-phosphate correlated negatively with serum creatinine; 1-O-galloyl-6-O-cinnamoylglucose correlated negatively with urine creatinine; urinary ascorbic acid increased. Enriched pathways included glycine/serine metabolism, tyrosine metabolism and glycolysis, partially normalising after treatment.

**Limitations.** No control group of *S. stercoralis*-uninfected CKD patients; n = 15; two time points 17 months apart; unmeasured confounders (ageing, other treatments, diet, environmental exposures such as carbendazim) cannot be excluded — the authors state the associations are not causal. Ivermectin dose, regimen, adherence and timing are not reported; untargeted metabolomics with partial identification; no validation cohort; metabolomic differences may reflect CKD progression or seasonal variation rather than parasite clearance.

**Relevance to ivermectin pharmacology.** Clinical evidence that ivermectin treatment of strongyloidiasis in a vulnerable CKD population is followed by improved renal biomarkers and partial normalisation of oxidative-stress- and amino-acid-related urinary metabolites. The effect is mediated by parasite eradication rather than a direct renal action, and the design cannot distinguish those; it supports screening and treating strongyloidiasis in CKD and offers metabolite hypotheses for treatment response.

### 8. Ain et al., *Health & Medical Sciences* 2026

**Title:** Ivermectin for Malaria Vector Control: Mechanisms and Clinical Evidence
**Identifiers:** DOI 10.47134/phms.v4i1.810 · PMCID — · PMID — · sources: openalex (Health & Medical Sciences 2026;4(1):19–31, published 2026-11-18)
**Links:** [doi](https://doi.org/10.47134/phms.v4i1.810)
**Evidence basis:** full text (open-access PDF, 40,153 chars; 13 page images rendered, tables read) · rank 8 of 10 (relevance 7.54)

**Research question.** What is the mechanistic and clinical evidence for ivermectin as a complementary malaria vector-control (endectocide) tool, and what explains the inconsistency between entomological efficacy and epidemiological outcomes?

**Methods.** Structured narrative review: PubMed/MEDLINE search on 29 October 2026 for ivermectin, malaria, *Anopheles*, *Plasmodium*, GluCl, ivermectin metabolites, sporogony, mosquitocidal activity, MDA and vector control; focus on 2016–2026 with earlier foundational studies retained. No formal risk-of-bias assessment (stated); narrative appraisal of randomisation, blinding, cluster numbers, coverage, adherence, outcome definitions and co-interventions; trials tabulated (IVERMAL, RIMDAMAL, MASSIV, MATAMAL, BOHEMIA Kenya and Mozambique, RIMDAMAL II) alongside a 2026 systematic review and meta-analysis (10 randomised trials, ~63,000 participants).

**Key findings.** Ivermectin targets invertebrate GluCl channels in *Anopheles*; splicing generates sensitive and insensitive isoforms, a plausible route to reduced susceptibility. Human metabolites M1, M3 and M6 also kill mosquitoes (equal LC50/LC90 to parent in *An. dirus*/*An. minimus* blood-feeding assays), so mosquitocidal exposure reflects parent plus metabolites; sublethal effects include reduced sporogony and fecundity, while rodent liver-stage activity required 10 mg/kg (far above human doses). Field trials are heterogeneous: IVERMAL (Kenya, n = 141, 300 or 600 µg/kg/day × 3 days + dihydroartemisinin–piperaquine) showed high mosquito mortality up to 28 days, with 300 µg/kg/day the best efficacy/tolerability balance; RIMDAMAL (Burkina Faso, 150 µg/kg repeated low-dose MDA) reported lower cumulative malaria incidence in children ≤ 5 y (2.00 vs 2.49 episodes/child); MASSIV (The Gambia) reduced prevalence without a vector-parity effect; MATAMAL (Guinea-Bissau) showed no additional effect; BOHEMIA Kenya (84 clusters, 28,932 participants, 400 µg/kg monthly) reported 26% lower infection incidence in children 5–15 y (IRR 0.74); BOHEMIA Mozambique was null with severe operational disruption; RIMDAMAL II was null when added to seasonal malaria chemoprevention. The 2026 meta-analysis concluded ivermectin consistently increases mosquito mortality but does not uniformly reduce human malaria prevalence.

**Limitations.** Narrative, non-systematic review without protocol or quantitative synthesis; a lower-tier journal with no new data; trial heterogeneity interpreted narratively; resistance monitoring, durability and cost-effectiveness remain open; Figure 1 is disclosed as AI-assisted illustration; the Indonesian policy section extrapolates beyond the African trial evidence.

**Relevance to ivermectin pharmacology.** A useful synthesis of ivermectin's endectocide pharmacology: the mosquito-lethal effect is driven by parent drug plus active human metabolites, requires sustained exposure (300–400 µg/kg regimens), and is dose-, coverage- and context-dependent. The trial record demonstrates the exposure–response gap between entomological activity and population-level malaria outcomes, a theme recurring across the other indications in this run.

### 9. Blackmer et al., *Cureus* 2026

**Title:** Severe Encephalopathy Associated With Ivermectin Use and Extensive CYP3A4 Inhibition in a Patient Undergoing Self-Directed Treatment for Malignancy
**Identifiers:** DOI 10.7759/cureus.118859 · PMID 43115114 · PMCID PMC13816634 · sources: europepmc
**Links:** [doi](https://doi.org/10.7759/cureus.118859) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43115114/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13816634/)
**Evidence basis:** full text (PMC efetch XML, 28,125 chars; 2/2 figures downloaded, legends read) · rank 9 of 10 (relevance 7.41)

**Research question.** What caused severe, prolonged encephalopathy in a 49-year-old man self-treating colorectal cancer with ivermectin and multiple non-prescribed supplements and medications?

**Methods.** Single case report with clinical course, medication reconciliation (21 non-prescribed agents, 10 with reported CYP3A4-inhibitory potential) and narrative review of ivermectin neurotoxicity and CYP3A4/P-glycoprotein pharmacology; adverse-drug-reaction causality assessed as "possible"; no serum ivermectin concentration, CYP3A4 activity or ABCB1/P-glycoprotein testing.

**Key findings.** The patient took oral ivermectin 10 mg/day (5 mL of a 2 mg/mL solution; 131 µg/kg/day at 76.3 kg) for approximately two months — daily dosing far longer than the standard 150–200 µg/kg 1–3-day anthelmintic course — alongside 21 non-prescribed agents including cimetidine, resveratrol, *Silybum marianum*, artemisia, berberine, metformin, quercetin and *Trametes versicolor* (reported CYP3A4 inhibitors). He presented with altered mental status and seizure-like activity, required intubation, and remained encephalopathic for weeks through a month-long admission before inpatient rehabilitation; brain MRI, CSF analysis and EEG were unrevealing, while *E. coli* bacteraemia and ventilator-associated pneumonia complicated the course. Chronic daily ivermectin plus multiple CYP3A4 inhibitors (reduced hepatic clearance) and possible P-glycoprotein/ABCB1 impairment at the blood–brain barrier is proposed as the pharmacokinetic explanation. Ivermectin is primarily CYP3A4-metabolised (minor CYP3A5, CYP2C9) with a reported ~18 h elimination half-life.

**Limitations.** No serum ivermectin concentration could be obtained; CYP3A4 activity, P-glycoprotein function and ABCB1 genotype were not measured — the pharmacokinetic mechanism is hypothetical, as the authors state. Multiple confounders: CNS-active medications given during admission (lorazepam, levetiracetam, quetiapine, haloperidol, clonazepam, valproic acid), *E. coli* bacteraemia, ventilator-associated pneumonia and limited toxicology screening. Single case, retrospective attribution; the 2 mg/mL preparation appears to be a veterinary-type formulation (not verified in the text).

**Relevance to ivermectin pharmacology.** A clinically important real-world signal on ivermectin pharmacokinetics: CYP3A4-mediated metabolism, P-glycoprotein-restricted CNS entry, and the risk of sustained neurotoxicity with chronic off-label dosing during CYP3A4-inhibitor polypharmacy — directly relevant to the mitochondrial neurotoxicity mechanism and to the self-medication context around unproven anticancer use.

### 10. Atzori et al., *Italian journal of dermatology and venereology* 2026

**Title:** Scabies: permethrin resistance and role of ivermectin. Results of an Italian consensus
**Identifiers:** DOI 10.23736/S2784-8671.26.08568-3 · PMID — · PMCID — · sources: openalex (published online 2026-10-01)
**Links:** [doi](https://doi.org/10.23736/S2784-8671.26.08568-3)
**Evidence basis:** abstract and metadata only (publisher landing page and OpenAlex; the open-access PDF download was blocked by bot protection) · rank 10 of 10 (relevance 7.41)

**Research question.** Given emerging permethrin resistance in scabies in Italy and Europe, what should be the first-line pharmacological therapy for scabies, and what is the role of ivermectin?

**Methods.** As reported in the abstract: a panel of nine Italian dermatologists with expertise in scabies was convened to address 23 therapy questions; only agreement/disagreement responses were accepted (expert consensus; no grading scheme or evidence synthesis is described in the abstract).

**Key findings.** A unanimous conclusion emerged that permethrin should no longer be considered first-line therapy for scabies in Italy. Benzyl benzoate was considered a reasonable alternative by two-thirds of experts, though concentration and optimal formulation remain unclear. Full agreement was reached on ivermectin as first-line therapy: "Ivermectin should be considered as the therapy of choice in patients with scabies."

**Limitations.** Abstract-only evidence: the consensus process, the 23 questions, agreement levels for individual items and any dosing regimens (oral vs topical, repeat dosing, weight bands) could not be verified; the PDF download was blocked. Expert opinion from nine specialists in one country without systematic review, formal evidence grading or reported conflict-of-interest assessment in the abstract; practical dosing questions (benzyl benzoate formulation, ivermectin in obesity or repeat-dose schedules) remain unresolved.

**Relevance to ivermectin pharmacology.** Positions ivermectin as first-line scabicidal therapy in a setting of widespread permethrin resistance, reflecting its established role in ectoparasitic disease. The abstract provides no pharmacokinetic or dosing detail, so the pharmacology-relevant open questions — exposure in obesity, repeat-dose requirements, safety in mass use — remain for other evidence; it is an expert-consensus statement rather than primary pharmacological evidence.
