# PaperAudits run summary — medicine: vaccines — last 90 days (2026-09-30 to 2026-12-29)

| Run metadata | |
|---|---|
| Area | medicine: vaccines |
| Window | last 90 days (cutoff 2026-09-30; selector window 2026-09-30 to 2026-12-29) |
| Sources | europepmc, arxiv, openalex |
| Max papers | 10 |
| Run id | medicine-vaccines-20261229 |
| Kanban | root card `t_0c53860d` — harvest `t_0d8a5dfc` · screening `t_e244bc4c` · review `t_705850d8` · publish `t_86741f03` |
| Generated | 2026-12-29 |
| Selected / reviewed | 10 / 10 |
| Funnel | 150 raw records → 149 unique after dedupe → 74 dropped by screening (44 off-topic, 19 missing abstract, 11 non-research type, 0 outside window) → 75 survived → 10 selected (65 screened-in reserve) |
| Decisions | 10 major revisions (problematic) · 0 minor revisions · 0 accept · 0 reject |
| Published | 10 peer reviews + 10 editor cover letters (`peer_review_<ID>_…md`, `cover_letter_to_editor_<ID>.md`) |

*Scope note: all ten selected papers were reviewed on retrieved full text — six from PMC efetch XML, three from arXiv PDFs (preprints, labelled as such), and one (Ajay Castro et al.) from the Frontiers open-access PDF because no PMID/PMCID was assigned at review time. Figures were inspected where retrieved: 7/7 (Li et al., RSV), 6/6 (Hwang et al.), 5/5 (Darbouret-Hervier et al.), and 0/0 for three PMC articles whose CDN images did not resolve (Angelillo et al., Richard et al. — the latter's four figures were separately retrieved from the PMC CDN for the review — and Patrick et al., which has no figures), so figure comments in those papers rest on captions, tables and printed text; the Ajay Castro PDF figures were inspected at page level. Gated supplements were not retrieved (e.g. Angelillo questionnaire/Table S1, Darbouret-Hervier Supplementary Tables 1–4, Hwang Image1.tif, Ajay Castro Supplementary Figures 1–4). External records checked for each paper on 2026-12-29 included PubMed/Crossref/publisher records for retraction, correction or expression of concern (none found), trial registrations (NCT06118151, NCT04464707 as cited), WHO/NIBSC reference-standard catalogues, and the cited literature. The three arXiv papers (2612.23568, 2612.06774, 2612.12088) are preprints and not peer-reviewed. Search notes: Europe PMC (2,711 hits → 50 fetched → 30 usable → 6 selected), arXiv (53 → 50 → 18 usable → 3 selected) and OpenAlex (8,003 → 50 → 43 usable → 1 selected) supplied 150 raw records.*

## Overview

- **Vaccine-hesitancy measurement and education: two behavioural studies whose headline numbers do not survive their own tables.** Angelillo et al.'s survey of 522 secondary-school students in Naples and Caserta reports "49.1% highly hesitant" using a cut-point of ≥25 on a 10–50 Vaccine Hesitancy Scale (an average item score of 2.5/5, below the neutral midpoint and 5 points below the scale's midpoint of 30), codes 32–45% "do not remember" uptake answers as unvaccinated, includes 10-year-olds ineligible for two of the three vaccines, and prints a hesitancy model whose row labels reverse the direction of the four associations the Abstract highlights. Richard and Xiang's single-group pre–post study of 112 microbiology undergraduates attributes hesitancy reduction to a 3-h lesson on dozens of uncorrected tests, calls a power artefact ("more impact on healthcare majors") a finding, and asserts a reasoning-level gain with no test and percentages that do not show it. Both are useful descriptive contributions — and both need major revisions before their claims can be cited.
- **mRNA vaccine immunology: the platform works; the mechanistic claims are a tier below the data.** Li et al. show lung viral load 24.5-fold (IL-15) and 7.8-fold (IL-21) lower than vaccine alone after live RSV challenge, yet the adjuvanted arms receive twice the mRNA/lipid dose with no LNP/irrelevant-mRNA control in any functional experiment, the humoral readout (day-28 binding IgG) did not differ, pathology tables give one value per group, and the "durable" titre is at the assay ceiling. Hwang et al. report a genuine HPV16 L1 mRNA vaccine that protects mice against pseudovirus challenge, but their advertised "immune correlate of protection" is a median titre from one dilution of GARDASIL 9 defined and "validated" on the same animals, contradicted by their own protected low-dose group, and calibrated against the anti-HPV18 International Standard rather than the anti-HPV16 standard. Darbouret-Hervier et al.'s Phase 1 H3 mRNA influenza analysis (163 recipients) supports Th1-biased CD4+ immunogenicity and a dose trend, but the Figure 5 baseline analyses run on 142 CD4+ and 26 CD8+ participants instead of the 163 and 152 analysed elsewhere, the "less than proportional boosting" log–log slope is attenuated by measurement error, and two headline GMFR percentages cannot be reconciled with the figures. Ajay Castro et al.'s GAS SpyCEP–RhaPS bioconjugate shows adjuvant- and prime–boost-dependence convincingly, but the title's "differential modulation" is contradicted by their own pooled analysis, several significant panels are computed on pooled sera, no bacterial killing is measured, and the "dual adjuvantation" conclusion is confounded by a simultaneous dose halving.
- **Pharmacovigilance by narrative review: the bibliography is the evidence, and it does not match the text.** Patrick et al.'s AEFI narrative review covers the WHO framework in ~18,000 characters and 36 references; at least 16 of the 36 citations do not support the sentence they are attached to, a near-identical earlier review by three of the four authors is cited without journal, year, volume, DOI or co-authors and is not disclosed, "mechanisms" is a five-sentence paragraph with two incorrect statements, and "surveillance" omits Brighton case definitions, the WHO causality algorithm's outcomes, observed-vs-expected analysis and VAERS/EudraVigilance-style systems.
- **Internet-scale discourse and statistical methodology: strong engineering and derivations, missing denominators and validation.** Chen et al.'s VaxCC streams 9K WARC files per month of Common Crawl into 3.9M retained pages and 50.6K clusters, with an honest two-annotator audit (74.4% stance accuracy reproduced from the Fig. 9a confusion matrix), but the corpus is concern-filtered while described as "global vaccine discourse", the classifier is validated once in one period and language, there are no confidence intervals anywhere, and no code, prompt or parameter statement exists. Zhao and Cheung decompose Rotasiil rotavirus vaccine efficacy into an Andersen–Gill composite effect and a conditional-frailty primary effect with exact arithmetic and public code, but the headline secondary effect (−0.034 AUC) is a difference between two estimands whose bias is never simulated, the event dependence it invokes rests on only 36 of 575 episodes being recurrences, and the cohort differs from the published trial. Li et al.'s parametric bootstrap holds the nominal 0.025 level in a broad simulation (0.020–0.029 across 15 non-degenerate null scenarios), but its only real-data analysis is run on constructed "interim" counts although the BNT162b2 interim analysis is public, the algorithm is a single end-of-study test rather than an interim-monitoring rule, the claimed power advantage is contradicted by the paper's own size-adjusted analysis, and no code or seeds exist.
- **Batch verdict: 10/10 major revisions (problematic), 0 accepted, 0 rejected.** The shared failure mode across the batch is inferential over-reach from a thin evidence base — a cut-point below a scale midpoint, a threshold validated on the same animals that defined it, a slope attenuated by measurement error, a citation list that does not support its claims, or a headline estimand never evaluated. The batch also shows vaccine research's healthy range: public code in one preprint (Zhao and Cheung), a large prospective Phase 1 dataset, and several candid limitations sections are real strengths to preserve through revision.

## Papers

### 1. Angelillo et al., *Human Vaccines & Immunotherapeutics* 2026;22(1):2765986

**Title:** Secondary school students' hesitancy on recommended vaccinations in Italy
**Identifiers:** DOI 10.1080/21645515.2026.2765986 · PMID 43159228 · PMCID PMC13873077 · sources: europepmc
**Links:** [doi](https://doi.org/10.1080/21645515.2026.2765986) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43159228/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13873077/)
**Evidence basis:** full text (PMC efetch XML, 0/0 figure images; Fig 1 flow diagram read from XML text; supplement not accessible) · screening rank 1 · decision major revisions [problematic]

**Overall.** A cross-sectional classroom survey of 522 secondary-school students in the provinces of Naples and Caserta describing knowledge, attitudes and self-reported uptake of HPV, dTpa and MenACWY vaccines, with six regression models. The descriptive report is useful and transparent (item-level Table 3; limitations candidly stated), but the headline "49.1% highly hesitant" prevalence depends on a cut-point below the scale's own midpoint, the uptake figures treat "do not remember" as unvaccinated, and the printed hesitancy model reverses the direction of the four core associations.

**Principal concerns.**
1. The "highly hesitant" cut-point (VHS total ≥25 on a 10–50 scale; scale midpoint 30) is below the neutral midpoint and attributed to an adult aVHS modification study (ref 17).
2. Table 2's hesitancy model prints labels that invert the direction of the four headline associations (β = −2.56 for "not knowing", −1.97 for "not willing", −1.26 for "no family/school information"); Model 3's "being less hesitant" OR 0.94 contradicts the stated coding.
3. "Do not remember" (31.6–44.7%) is coded with "no"; age-ineligible students (10-year-olds) are included; the resulting percentages are benchmarked against US/UK estimates and national targets.
4. The Abstract-level association for a chronic condition rests on ~21 exposed students (OR 3.95, 95% CI 1.33–11.72) retained through forward stepwise selection.
5. Three of six prespecified models (4–6) are "data not shown" with no estimates, CIs, sets or n (379–438).
6. Two-stage sampling (4/12 schools consented) is analysed as independent individuals; the flow diagram double-counts 41 + 55 non-participants (1000 − 478 = 522, not 618).

**What holds up.** Ethics/consent and the two-stage sampling attempt are properly described; the questionnaire was piloted and Table 3 gives every item with denominators; reported descriptive arithmetic (e.g. 242/493 = 49.1%, 227/497 = 45.7%) checks out; the authors disclose the cross-sectional design, single-region scope, adult VHS origin and multiple-testing inflation.

**Decision:** major revisions. [problematic]

### 2. Li et al., *Frontiers in Microbiology* 2026;17:1978150

**Title:** IL-15 and IL-21 as mRNA-encoded cytokine adjuvants enhance immunogenicity and efficacy of RSV mRNA vaccine in mice
**Identifiers:** DOI 10.3389/fmicb.2026.1978150 · PMID 43213996 · PMCID PMC13881833 · sources: europepmc
**Links:** [doi](https://doi.org/10.3389/fmicb.2026.1978150) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43213996/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13881833/)
**Evidence basis:** full text (PMC efetch XML, 7/7 figures downloaded and inspected; supplementary Data Sheet 1 read as text/tables) · screening rank 2 · decision major revisions [problematic]

**Overall.** A sensible question — whether mRNA-encoded IL-15 or IL-21 can adjuvant an RSV pre-F mRNA vaccine — carried through a live-virus challenge with matched prime–boost schedule and dose. The in vivo data show enhancement (lung viral load 24.5-fold lower with IL-15 and 7.8-fold with IL-21 than vaccine alone; higher IFN-γ ELISpot with IL-15; higher neutralising titres with IL-21), but the headline claims of distinct immune skewing, a transcriptomic mechanism, durable persistence and a clean safety profile rest on n = 3–6 borderline comparisons, an uncontrolled in vitro surrogate, single-value pathology tables, a ceiling-limited titre assay, and a missing LNP/irrelevant-mRNA control in every functional experiment.

**Principal concerns.**
1. Adjuvanted arms receive 2 μg total mRNA (RSV pre-F + cytokine) and double lipid vs 1 μg for vaccine alone, and no scramble/Fluc-LNP control appears in any functional experiment.
2. "Distinct IL-15-cellular / IL-21-humoral skewing" rests on small borderline effects; day-28 binding IgG (Fig 2b) and IgG1/IgG2a (Fig 2d) did not differ among vaccinated groups.
3. The transcriptomic "mechanism" is an in vitro naive-splenocyte RNA-seq surrogate (B16F10-treated supernatants, n = 4 wells) with no cytokine or LNP comparator and untested pathway claims.
4. Pathology and body-weight claims rest on one score per group (Supplementary Tables 4–5; Fig 3c single field); one body-weight statement contradicts the figure.
5. Durability is a ceiling effect: all groups at ~10^6 across days 35–120 on a 2–8 log axis.
6. "No obvious safety concerns" overstates: AST was significantly elevated vs vehicle in both adjuvanted arms at 24 h (Fig 6c, ~100 and ~115 U/L vs ~70 U/L) without a stated reference range.
7. One dose, one ratio and mismatched cytokine formats limit the head-to-head comparison.

**What holds up.** Genuine in vivo design (prime–boost days 0/14, intranasal RSV-A2 challenge day 28, vehicle and naive controls); a fair head-to-head within one LNP platform; solid product characterisation (DLS, encapsulation, 28-day stability, 4PL EC50s, pre-F conformation); individual data points with SD plotted in most panels and antibody/kit catalogue numbers given; limitations candidly acknowledged.

**Decision:** major revisions. [problematic]

### 3. Richard et al., *Journal of Microbiology & Biology Education* 2026;27(3):e0026926

**Title:** A vaccination literacy and communication intervention has effects on vaccine hesitancy and attitudes in undergraduate microbiology students
**Identifiers:** DOI 10.1128/jmbe.00269-26 · PMID 43136526 · PMCID PMC13898423 · sources: europepmc
**Links:** [doi](https://doi.org/10.1128/jmbe.00269-26) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43136526/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13898423/)
**Evidence basis:** full text (PMC efetch XML; four figures retrieved from the PMC CDN for the review and inspected; supplement not downloadable — item list read from the journal's indexed text of Appendix 1) · screening rank 3 · decision major revisions [problematic]

**Overall.** A clearly described classroom study in a relevant population: 112 of 301 students in a 200-level microbiology course completed the same instrument before and after a 3-h vaccine-literacy lesson, with a ranked motivations item and an open-ended reasoning question. The descriptive material (motivation rankings; VHDM mapping of "required" vs "optional" reasons) is careful and useful, but the headline claims — reduced hesitancy, larger effect in healthcare majors, increased reasoning complexity — rest on a single-group pre–post design analysed with dozens of uncorrected tests, a subgroup comparison that is a power artefact, and, for reasoning levels, no test at all.

**Principal concerns.**
1. The title/Abstract/Results make causal claims a single-group pre–post design cannot support (no comparison group, blinding or counterbalancing; interval and setting not stated).
2. "More impact on healthcare majors" counts 4/13 significant items in n = 69 vs 2/13 in n = 43, while the paper's own effect sizes contradict the claim.
3. No multiplicity control across 39 Wilcoxon tests, 13 Mann–Whitney tests and 36 rank tests at α = 0.05; headline item-level findings do not survive correction.
4. The reasoning-level result has no statistic or P value, and Fig 4 percentages do not show the claimed "moderate increase".
5. The instrument is described as a 13-item VHS while the supplement attributes 10 items to the VHS; two of the four "hesitancy" items the intervention moved measure the lesson's own content.
6. Coding reliability and coder blinding are not reported for the reasoning and VHDM codes (no κ or agreement estimate).
7. Reported values contradict the figures they cite, and one opinion-change denominator moves between 14% and 15%.

**What holds up.** The intervention is reproducible in concrete detail; Table 1 shows the 112 respondents closely match the 301-person course population; reported effect sizes (r = Z/√N) are arithmetically consistent; the Fig 2 motivation ranking is a clean descriptive finding with n for all panels; the 16 opposite-direction switchers are reported transparently; limitations (single course, self-report, low baseline hesitancy) are stated.

**Decision:** major revisions. [problematic]

### 4. Ajay Castro et al., *Frontiers in Immunology* 2026

**Title:** Adjuvant selection differentially modulates immune responses to a dual-hit SpyCEP-rhamnose polysaccharide bioconjugate vaccine against Group A Streptococcus
**Identifiers:** DOI 10.3389/fimmu.2026.1944401 · no PMID/PMCID assigned at review time · sources: openalex
**Links:** [doi](https://doi.org/10.3389/fimmu.2026.1944401) · [pdf](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1944401/pdf)
**Evidence basis:** full text (19-page Frontiers PDF; all five figures inspected at page level; Supplementary Figures 1–4 legends only) · screening rank 4 · decision major revisions [problematic]

**Overall.** A clearly written immunogenicity study of a recombinant SpyCEP–RhaPS bioconjugate that convincingly shows adjuvants and a prime–boost schedule are required for antibody responses, comparing Alum with MPLA-based Turbo adjuvant across two mouse strains, two routes and a rabbit arm. The humoral core is sound, but the title's "differentially modulates" is contradicted by the authors' own pooled analysis, "dual adjuvantation" is confounded by a simultaneous dose halving, the neutralising/opsonophagocytic language outruns the assays, and several significant panels are computed on pooled sera.

**Principal concerns.**
1. Title/abstract claim differential adjuvant effects that the data do not support: Fig 3C shows higher IL-17A with Turbo than Alum while Fig 4D states the opposite, and the authors report "no reproducible adjuvant-specific cellular signature".
2. Several significant panels are computed on pooled sera (Fig 1D, 4C, 5B–D, 5F; n = 3 technical points for one pool) rather than biological replicates.
3. Text and figures disagree in Fig 1D (text says no significant improvement while the panel carries annotations), and Fig 4C is mislabelled.
4. The "dual adjuvantation" conclusion is confounded: Fig 4 halves both antigen (10 vs 20 μg) and adjuvant doses with no full-dose combination arm.
5. "Effectively neutralising" antibodies are not demonstrated (≈60% cleavage inhibition; conjugate not better than naked SpyCEP at the only dilution tested).
6. No bacterial killing is measured; opsonophagocytic attribution to RhaPS rests on a THP-1 pHrodo acidification surrogate.
7. The CD-1 I.M. experiment lacks controls its own Methods promise.
8. Sample sizes and the power statement are inconsistent, with no exact P values.

**What holds up.** Recombinant production, purification and conjugation are described reproducibly; adjuvant dependence of IgG is robust in C57BL/6J; individual-animal data with mean ± SEM are plotted in most panels; the design spans inbred/outbred mice, two routes and a rabbit arm; unflattering results (Turbo not superior; opposing IL-17A outcomes) are reported; IL-8 cleavage and THP-1 phagocytosis are appropriate first-pass readouts.

**Decision:** major revisions. [problematic]

### 5. Darbouret-Hervier et al., *Frontiers in Immunology* 2026;17:1946116

**Title:** Hemagglutinin-specific T cell responses to a monovalent H3 mRNA influenza vaccination and their association with pre-existing immunity
**Identifiers:** DOI 10.3389/fimmu.2026.1946116 · PMID 43247368 · PMCID PMC13912359 · sources: europepmc
**Links:** [doi](https://doi.org/10.3389/fimmu.2026.1946116) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/43247368/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13912359/)
**Evidence basis:** full text (PMC efetch XML, 5/5 figures downloaded and inspected; supplementary tables not available) · screening rank 5 · decision major revisions [problematic]

**Overall.** A large, carefully conducted Phase 1 immunogenicity analysis reporting that a monovalent H3 HA mRNA vaccine elicits Th1-biased CD4+ responses with a dose-related increase, modest heterogeneous CD8+ responses, and a sub-proportional baseline–Day 9 relationship. The CD4+ immunogenicity and dose-trend conclusions are supported and the authors are unusually candid about baseline coupling; two central problems remain: the Figure 5 baseline analyses use a smaller, unexplained participant set, and the "less than proportional" inference rests on a log–log slope attenuated toward zero by measurement error.

**Principal concerns.**
1. Fig 5 baseline analyses run on 142 CD4+ (35+35, 36+36) and 26 CD8+ participants rather than the 163 and 152 analysed in Figs 1 and 4, with no stated analysis set.
2. The "less than proportional boosting" conclusion depends on a slope (β = 0.338, 95% CI 0.190–0.487) biased downward by measurement error in an unreplicated baseline.
3. Two Abstract/Results claims cannot be reconciled with the figures: "maximum geometric mean fold rise (GMFR) of 79%… and 51%" and the "32% / 28% / 17%" readouts against Fig 2's log-scale GMFR points.
4. Participant flow does not reconcile with the trial record (200 mRNA + 60 RIV4 = 260 assigned vs 163 mRNA + 50 RIV4 = 213 analysed), and exclusions exist only in an unretrieved supplement.
5. Many inference statements rest on unadjusted nominal P values across 12 dose × age cells; two claims outrun their tests.

**What holds up.** 163 mRNA recipients across five doses and two age cohorts with an active RIV4 benchmark; two parallel CD4+ readouts correlating at ρ = 0.96/0.97; unusually complete ICS methods (blinded analysis, PWM controls, run-level reference donor, FMO, ≥50,000 CD3+ events); honest treatment of baseline coupling (D9 primary); formal one-sided JT dose-trend tests with permutation and BH correction; candid limitations and full funding/conflict disclosure.

**Decision:** major revisions. [problematic]

### 6. Patrick et al., *Infection and Drug Resistance* 2026;19:642114

**Title:** Adverse Events Following Immunization: Mechanisms, Clinical Manifestations, Surveillance, and Public Health Management-A Narrative Review
**Identifiers:** DOI 10.2147/IDR.S642114 · PMID 42841057 · PMCID PMC13640981 · sources: europepmc
**Links:** [doi](https://doi.org/10.2147/idr.s642114) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/42841057/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13640981/)
**Evidence basis:** full text (PMC efetch, complete 36-item reference list and Table 1; article contains no figures) · screening rank 6 · decision major revisions [problematic]

**Overall.** A readable, sensibly organised overview of the WHO AEFI framework whose stated scope (mechanisms, clinical manifestations, surveillance, public health management) is much larger than what ~18,000 characters of text and 36 references deliver. The binding problem is sourcing: a large share of citation–sentence pairs do not match, so the narrative's factual statements are largely unattributed in any verifiable sense, and a near-identical earlier review by three of the four authors is cited in an unusable form and not disclosed.

**Principal concerns.**
1. Citation–claim mismatches are pervasive: on the cited works' own titles and abstracts, at least 16 of 36 references do not support their sentences (e.g. "preventing millions of deaths annually.1").
2. A near-identical earlier review by three of the four authors (J New Medical Innovations and Research 2026;7(1), DOI 10.31579/2767-7370/175) is cited as ref 6 with no journal, year, volume, DOI or co-authors, and the overlap is not disclosed.
3. "Biological and Immunological Mechanisms" is a five-sentence paragraph containing two incorrect statements (IgE anaphylaxis to gelatin/… etc.).
4. "Surveillance, detection, and causality assessment" omits Brighton Collaboration case definitions, the WHO algorithm's outcome categories, observed-vs-expected analysis and disproportionality methods, VAERS/EudraVigilance.
5. "Public health management" is four sentences with no epinephrine dose/route, observation period, anaphylaxis protocol or compensation/no-fault scheme.
6. The Methods' stated sourcing priority (systematic reviews, meta-analyses, guidelines) is not reflected: of 36 references about five are reviews/meta-analyses.
7. Promised non-COVID evidence is largely absent.

**What holds up.** The WHO five-category causal classification is set out correctly and temporal association separated from causality; the single statistic is correctly sourced (43% = 92/215, Blau et al., MMWR 2023, ref 28); several citations are correctly matched (ref 16, 17, 20); the tone is balanced on myocarditis/TTS/GBS/anaphylaxis; the knowledge-gaps section names legitimate priorities; the heavy use of African and LMIC pharmacovigilance literature is a genuine addition.

**Decision:** major revisions. [problematic]

### 7. Hwang et al., *Frontiers in Immunology* 2026;17:1925901

**Title:** A novel HPV mRNA vaccine candidate: immunogenicity and definition of immune correlates of protection
**Identifiers:** DOI 10.3389/fimmu.2026.1925901 · PMID 42984677 · PMCID PMC13731206 · sources: europepmc
**Links:** [doi](https://doi.org/10.3389/fimmu.2026.1925901) · [pubmed](https://pubmed.ncbi.nlm.nih.gov/42984677/) · [pmc](https://pmc.ncbi.nlm.nih.gov/articles/PMC13731206/)
**Evidence basis:** full text (PMC efetch XML, 6/6 figures downloaded and inspected; supplementary Image1.tif could not be downloaded) · screening rank 7 · decision major revisions [problematic]

**Overall.** An LNP-formulated HPV16 L1 mRNA vaccine that protects BALB/c mice against HPV16 pseudovirus challenge, proposing a "protection threshold" derived from serially diluted GARDASIL 9 as an immune correlate of protection (CoP). The immunogenicity and challenge data are genuine and promising, but the central CoP claim is unsupported: the threshold is a median titre from one dilution of a human vaccine in a few mice, defined and "validated" on the same animals, contradicted by the authors' own protected low-dose group, and calibrated against the wrong HPV type's international standard.

**Principal concerns.**
1. The CoP is a candidate threshold defined retrospectively from the same three-experiment dataset used to declare it valid, with no animal-level pairing, and contradicted by the fully protected 1 μg group.
2. The stated reference standard (NIBSC 10/140) is the anti-HPV18 International Standard, not the anti-HPV16 standard (05/134).
3. Quoted CoP values are not reproducible across figures (Fig 2F prints "CoP: 638.3 IU/mL" against plotted points spanning ~40–900), and the Reference group is n = 6 in Fig 3G vs n = 7 in Fig 5E.
4. Protection is asserted from imaged subsets (3 or "2 or 3 of 5" mice) with no unchallenged mock group in Fig 3 or Fig 5 and no statistical test.
5. Several T-cell claims are contradicted by the plots (CD4 TNF-α 0.66% vs 0.42% described as "markedly higher" with no significance annotation).
6. The conclusion that cellular immunity compensates for sub-threshold antibody is untested (no depletion, adoptive transfer or correlation analysis).

**What holds up.** Coherent mRNA production and LNP QC (dsRNA removal, ~56 kDa L1, 91 nm, 91% encapsulation); an established PsV challenge model with protection at 1, 5 and 10 μg; dose-dependent neutralising titres with agreeing PBNA/VLP-ELISA readouts; a clear IgG2a-dominant subclass profile consistent with mRNA-LNP Th1 bias; full funding/COI/protocol declarations and candid limitations; non-parametric tests with individual data points.

**Decision:** major revisions. [problematic]

### 8. Chen et al., *arXiv* 2026 (arXiv:2612.23568)

**Title:** VaxCC: Mapping the Evolution of Vaccine Discourse at Internet Scale
**Identifiers:** arXiv:2612.23568 (cs.CL/cs.CY, v1, 15 Dec 2026) · DOI 10.48550/arXiv.2612.23568 · preprint (not peer-reviewed)
**Links:** [arxiv_abs](https://arxiv.org/abs/2612.23568) · [pdf](https://arxiv.org/pdf/2612.23568) · [html](https://arxiv.org/html/2612.23568)
**Evidence basis:** full text (arXiv PDF, 12 pages + Appendices A–C; Figs 1–2, 4–6, 9 and Tables 1–4 inspected at page level) · screening rank 8 · decision major revisions [problematic]

**Overall.** A large, carefully documented engineering effort — 20B Common Crawl pages streamed at 9K WARC files/month, 3.9M retained pages in 148 languages, 50.6K LLM-titled topic clusters — with honest, internally consistent validation (five-model comparison under matched prompts; two-annotator audit with stance accuracy 74.4% and macro-F1 74.0 reproduced from the Fig 9a confusion matrix). But the most newsworthy claims — a quantified evolution of "global vaccine discourse", 3.6× and 2.17× concern-family growth, "detect emerging narratives" — rest on a corpus whose inclusion rule is never stated, a classifier validated once in one period and language, no uncertainty estimates anywhere, and no reported funnel from 20B pages to 50.6K clusters.

**Principal concerns.**
1. The corpus is a concern-filtered subset (pages must carry ≥1 of 19 VaxConcerns categories) yet described throughout as "global vaccine discourse".
2. Temporal claims rest on one period/one-language label-quality estimate (micro-F1 72.5 family level, 52.1 at 19 categories on 200 expert-annotated pages).
3. No uncertainty estimates, and "significant" is used without tests (e.g. "stances distribution differ significantly across languages").
4. How topics are computed over time is never specified, and the two case studies imply different designs; no funnel from 20B pages to 50.6K clusters.
5. The "emerging narrative" claim has no denominator; both case studies are known-positive demonstrations.
6. No code, prompt, parameter or data-availability statement, for a paper whose contribution is the system; the demo URL did not respond at review time.
7. "Global" and "internet scale" outrun what a ~10% Common Crawl sample can establish, and language-to-country inference is unsupported.

**What holds up.** Real scale with disciplined fixed 9K-WARC/month sampling and per-million-page rates; a published expert-validated taxonomy passed verbatim in the prompt; matched-prompt benchmarking across five models; per-annotator audit breakdowns and a raw confusion matrix reconciling with pooled figures; concrete, honest error analysis; case studies anchored to dated, checkable events; candid limitations and ethics section.

**Decision:** major revisions. [problematic]

### 9. Zhao and Cheung, *arXiv* 2026 (arXiv:2612.06774)

**Title:** Decomposing time-varying rotavirus vaccine efficacy to quantify the impact of naturally acquired immunity: a re-analysis of the Rotasiil trial in Niger
**Identifiers:** arXiv:2612.06774 (stat.AP, v1, 4 Dec 2026) · DOI 10.48550/arXiv.2612.06774 · preprint (not peer-reviewed)
**Links:** [arxiv_abs](https://arxiv.org/abs/2612.06774) · [pdf](https://arxiv.org/pdf/2612.06774) · [html](https://arxiv.org/html/2612.06774)
**Evidence basis:** full text (arXiv PDF, 34 pages incl. Supplementary Materials 1–2; Tables 1–3 and Figs 1–2 inspected) · screening rank 9 · decision major revisions [problematic]

**Overall.** Decomposes time-varying rotavirus vaccine efficacy from all 575 any-severity gastroenteritis episodes of the Rotasiil trial into an Andersen–Gill composite effect and a conditional-frailty primary effect, interpreting their difference as reduced naturally acquired immunity (AUC 0.150 vs 0.184; secondary −0.034, 95% CI −0.057 to −0.015). The arithmetic is internally consistent, the framework is clearly derived, and the code is public and reproduces the numbers; however, the headline secondary effect is a difference between two model estimands whose bias is never evaluated, the event dependence it invokes is not estimated in these data (36 of 575 episodes are recurrences), and the cohort and censoring are undocumented and differ from the published trial.

**Principal concerns.**
1. The headline secondary effect is never validated — the simulation reports bias only for the primary effect, not for the difference.
2. The event dependence on which the decomposition rests is asserted, not estimated: 505 of 539 affected children had one episode; only 34 had ≥2 (36 of 575 episodes, 6.3%) feeding the j ≥ 2 stratum.
3. The analysis cohort (3,505 children) and censoring rules are undocumented and differ from the published per-protocol population (3,508), despite identical case counts.
4. Perfect age–time collinearity (doses at ~6, 10, 14 weeks, follow-up from 28 days post-dose 3) means waning immunity cannot be distinguished from age; the Abstract omits the endpoint.

**What holds up.** A clear, correctly laid-out decomposition with exact additivity on the AUC scale; internally consistent arithmetic (VE(t) recomputed at 1, 6, 12 and 20 months; episodes-averted 51.0 vs 55.7 reproduced from archived month-level output); transparent switch from sparse severe endpoints to any-severity episodes; public code; an unusually candid supplement comparing R and Stata implementations; candid limitations.

**Decision:** major revisions. [problematic]

### 10. Li et al., *arXiv* 2026 (arXiv:2612.12088)

**Title:** A Parametric Bootstrap Sequential Test for Vaccine Efficacy Under Heteroscedastic Null Transformations
**Identifiers:** arXiv:2612.12088 (stat.ME, v1, 7 Dec 2026) · preprint (not peer-reviewed) — no DOI, PMID or PMCID
**Links:** [arxiv_abs](https://arxiv.org/abs/2612.12088) · [pdf](https://arxiv.org/pdf/2612.12088) · [html](https://arxiv.org/html/2612.12088)
**Evidence basis:** full text (arXiv PDF, 36 pages incl. Appendices A–I; rendered pages 1–25 inspected as images, Appendices B–I read from extracted text/tables) · screening rank 10 · decision major revisions [problematic]

**Overall.** Proposes a parametric-bootstrap calibration for the pathwise studentized test of Xu et al. (2026) and shows in a broad simulation that the Bernoulli bootstrap holds the nominal 0.025 level where the permutation calibration inflates at stringent efficacy thresholds. The asymptotics are stated correctly and the paper candidly calls its contribution incremental; however, its only real-data analysis does not support the abstract's calibration claim, the "interim" data used there are constructed even though the trial's actual interim analysis is public, the procedure cannot be operated as an interim-monitoring rule despite the sequential framing, and no simulation result is reproducible (no code, no seeds, inconsistent numbers for identical scenarios).

**Principal concerns.**
1. The abstract attributes to the Pfizer–BioNTech re-analysis a calibration result that Section 6 contradicts, and the re-analysis is run on constructed interim counts although the BNT162b2 interim analysis is public.
2. As specified, Algorithm 1 is a single end-of-study test (full-data p̂c used throughout), not an interim-monitoring rule, so the "sequential test" framing overstates it.
3. The claimed "genuine power advantage" at rare events and stringent thresholds is contradicted by the paper's own size-adjusted analysis (Table A8).
4. The central calibration-vs-statistic interpretation is never tested against the obvious comparator, a bootstrap-calibrated score test (Appendix C shows near-identical power across SPT, Wald and score at common size).
5. Simulation results cannot be reproduced: no code or seeds, and identical designs yield different numbers in different tables.

**What holds up.** The boundary-null transformation and variance-ratio algebra are correct (Table 1 entries re-derived); the simulation is broad (27 core scenarios, 5,000 replications, Monte Carlo SEs stated) with boundary and resample-count checks; the central empirical result is solid (parametric bootstrap holds 0.020–0.029 across 15 non-degenerate nulls); asymptotic results (Theorems 3(ii), 5; det Σ formula) are printed and proved carefully.

**Decision:** major revisions. [problematic]

## Run provenance

**Area spec (root card `t_0c53860d`):** `Areas: medicine: vaccines` · `Days: 90` · `Sources: europepmc,arxiv,openalex` · `Max papers: 10`.

**Exact queries.**

- **Europe PMC** (`TITLE_ABS` OR-group ANDed with the 90-day `FIRST_PDATE` window, `HAS_FT:y`, source classes MED/PMC/PPR):
  `(TITLE_ABS:"vaccine" OR TITLE_ABS:"vaccination" OR TITLE_ABS:"immunisation" OR TITLE_ABS:"immunization" OR TITLE_ABS:"immunogenicity" OR TITLE_ABS:"vaccine efficacy" OR TITLE_ABS:"vaccine safety" OR TITLE_ABS:"mRNA vaccine" OR TITLE_ABS:"vaccine hesitancy") AND FIRST_PDATE:[2026-09-30 TO 2026-12-29] AND HAS_FT:y AND (SRC:MED OR SRC:PMC OR SRC:PPR)`
- **arXiv:** `(ti:vaccine OR ti:vaccines OR ti:vaccination OR ti:immunization OR ti:immunisation OR ti:immunogenicity OR ti:"vaccine hesitancy" OR ti:"vaccine efficacy" OR ti:"vaccine safety") AND submittedDate:[202609300000 TO 202612292359]` (title-field query; a looser `all:`-field query was discarded because it returned mostly incidental "image/model immunization" and "jailbreak vaccine" matches).
- **OpenAlex:** `filter=title_and_abstract.search:vaccine,from_publication_date:2026-09-30,to_publication_date:2026-12-29,is_oa:true; sort=publication_date:desc`. (Free-text `search=` with OR terms was discarded because it OR-matched unrelated "immunity" hits.)

**Per-source counts.**

| Source | Total hits (API) | Records fetched | After quality/topic filter | Selected |
|---|---:|---:|---:|---:|
| europepmc | 2,711 | 50 | 30 | 6 |
| arxiv | 53 | 50 | 18 | 3 |
| openalex | 8,003 | 50 | 43 | 1 |
| **Total** | | **150** | **91 unique** | **10** |

All three sources contributed at least one selected paper; no source returned zero usable hits.

**Screening funnel and exclusions.** 150 raw harvest records → 149 unique after dedupe (1 duplicate pair merged: two OpenAlex copies of a Mogadishu vaccine-distribution stochastic-programming paper with differing DOIs, 10.5281/zenodo.25714518 and 10.83842/ajai_artificial_intelligen_74.66333; dropped as off-topic) → **74 dropped**: 44 off-topic (incidental vaccine mention, metaphor or non-biomedical subject — mostly arXiv "image/model immunization" and "jailbreak vaccine" papers and immunology-adjacent biology), 19 missing/too-short abstract (<100 chars), 11 non-research publication type (case report, dataset, dissertation, study guide, commentary, discussion, editorial), 0 outside the 90-day window → 75 survived → **10 selected** (screening relevance + recency ranked; all in-window, abstracted, genuine research/review articles and full-text fetchable). **65 survivors held in reserve**, including two high-relevance OpenAlex-only records without a fetchable full-text URL (eClinMed non-specific-effects meta-analysis 10.1016/j.eclinm.2026.104449; DANFLU-2 10.1016/j.lanepe.2026.101972). Full per-record exclusion log in `~/AI/paper-audit-pipeline/runs/medicine-vaccines-20261229/screening.json`.

**Artifacts.** Pipeline run dir `~/AI/paper-audit-pipeline/runs/medicine-vaccines-20261229/` (run.json, candidates.json, harvest_raw.json, harvest_notes.md, screening.json, screening_report.md, screened_candidates.json, report.md, 10 × papers/<slug>/{packet,review,cover_letter,meta}.*); wiki run page `~/wiki/queries/paper-audit-2026-12-29-medicine-vaccines.md` plus 10 `raw/papers/<slug>.md` notes.
