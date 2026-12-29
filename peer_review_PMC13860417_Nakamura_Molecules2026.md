# Peer review — Nakamura et al., *Molecules* 2026

**Manuscript:** Petasin Modulates Tetrodotoxin-Resistant Na+ Channels in Rat Dural Afferent Neurons: A Mechanistic Basis for Migraine Prophylaxis
**Authors:** Nakamura M, Jang IS.
**Identifiers:** DOI 10.3390/molecules31234434 · PMID 43176866 · PMCID PMC13860417 · arXiv —
**Reviewer:** [Reviewer name] · **Date:** 2026-12-28 · **Recommended decision:** major revisions

---

*Scope note: This review is based on the PMC efetch XML full text supplied in the packet (Abstract, Introduction, Results 2.1–2.4, Discussion 3.1–3.4, Materials and Methods 4.1–4.5, Conclusions). Figures were not downloaded and NO figure images were inspected; only captions embedded in the packet and the numeric values in the text were available, so traces, axis calibration, and concentration–response curves could not be verified. The packet truncates the end of Results 2.4 and part of Discussion 3.1; supplementary figures/tables (Figures S1–S5) were not retrieved, and references appear only as "58 listed." No retraction/correction query was run beyond the retrieved record; the packet states no retraction or correction.*

**Overall:** In whole-cell patch-clamp of DiI-labelled rat dural afferent neurons (83 juvenile male Sprague-Dawley rats; n = 8–9 neurons per key experiment), petasin concentration-dependently inhibited NaV1.8-mediated persistent current (IC50 17.7 μM; 30 μM reduced INaP to 35.9% ± 4.2% of control vs INaT to 89.5% ± 3.3%), shifted steady-state inactivation by −5.0 ± 0.3 mV, enhanced use-dependent block (P200/P1 at 10 Hz to 64.2% ± 2.5% of control), slowed recovery, raised rheobase and cut spiking, and docked to human NaV1.8 (PDB 7WE4; ΔG −8.3 kcal/mol). The electrophysiology is internally consistent and the NaV1.9-isolation controls are thoughtful, and the Limitations section is candid. However, the headline concentration is 100–300× human plasma exposure, the compound's most potent measured action is leak K+ inhibition (EC50 1.9–2.0 μM), and the structural claim rests on unvalidated homology docking; hence major revisions.

## Major concerns

1. **The prophylaxis relevance claim rests on suprapharmacological concentrations that the abstract and conclusions never mention.** Limitations (3.4) cite human plasma Cmax after oral *P. hybridus* extract as 25.5–58.1 ng/mL (0.08–0.18 μM), yet 30 μM was the primary concentration for most mechanistic experiments, the NaV1.8 INaP IC50 is 17.7 μM, NaV1.9 is 11.0 μM, and even the claimed low-concentration effect starts at 1–3 μM (>6–150× Cmax). The Abstract ("a novel structural and functional mechanism underlying the therapeutic efficacy of butterbur extracts … supporting its potential as a target-specific strategy for migraine prophylaxis") and Conclusions omit this. Move the exposure comparison into the Abstract/Conclusions, report the threshold concentration and Hill slope for each effect, and either test 0.1–0.5 μM (with longer application) or frame the study as high-concentration biophysics of a hypothesised mechanism.

2. **"Target-specific" is contradicted by the paper's own data, which show leak K+ and NaV1.9 effects at least as potent as NaV1.8.** Petasin depolarised neurons (EC50 = 1.9 μM; 2.9 ± 0.3 mV at 30 μM), induced an inward current (EC50 = 2.0 μM) with a reversal near EK, raised input resistance to 120.9% ± 6.5% of control, and inhibited NaV1.9 with IC50 11.0 μM (30 μM left 23.8% ± 6.2%). Depolarisation plus raised input resistance is pro-excitatory, so the net firing decrease is an interplay of opposing effects; attribution of reduced spiking to NaV1.8 INaP in Discussion 3.3 is not directly tested. Note the internal tension that rheobase was unchanged at 3 and 10 μM despite INaP suppression "even at low concentrations of 1–3 μM." Resolution: a NaV1.8-selective control (e.g., A-803467) in current-clamp, evidence that K+ current changes do not drive the phenotype, and revised title/abstract framing as multi-target rather than target-specific.

3. **The docking result is over-interpreted as evidence of direct binding at the local anaesthetic pocket.** ΔG −8.3 kcal/mol is a weak predicted affinity; the pose comes from a 26-Å tiled blind search selecting the single lowest-energy pose; the structure is human NaV1.8 (PDB 7WE4) while all recordings are from rat channels, with no rat/human residue comparison at the predicted pocket (F1710, S1660), no state-dependence modelling, and no docking of the more potently inhibited K+ channels for comparison. Statements such as "petasin binds strongly to the local anesthetic binding pocket of human NaV1.8 … supporting a direct interaction" exceed what one score supports. Resolution: dock the rat homology model and a K2P channel, report pose distributions, label structural statements as hypotheses, and perform mutagenesis of F1710/S1660 (as the authors themselves note is required).

4. **Statistical inference is neuron-level for nearly all claims, with animal-level replication checked for only two datasets.** Methods state n = neurons, N = animals (≥8 neurons from ≥5 rats per group), but the only animal-averaged analyses are steady-state inactivation (−5.0 ± 0.5 mV, p = 0.0002, N = 6) and rheobase (93.0 ± 8.7 to 120.0 ± 8.8 pA, p = 0.002, N = 5). Other headline results — INaP to 35.9% (n = 8, p < 0.01), P200/P1 to 0.32 ± 0.02 (n = 9), τfast 77.3 ± 7.8 to 50.8 ± 5.0 ms (n = 8), spike count to 32.8% ± 6.5% (n = 8), "5 of 8" neurons losing 1T spikes — treat clustered neurons as independent with no multiplicity control. The claim that INaP inhibition is "at least one order of magnitude more potent" than INaT is unsupported because no INaT IC50 is reported (only ~6-fold difference in inhibition at 30 μM). Resolution: report an INaT IC50 or state it was not reached, redo key analyses with animal-level nesting/mixed models, apply multiplicity control, and temper the order-of-magnitude claim.

5. **Reversibility and vehicle/time controls are missing for most mechanistic endpoints.** Only the ramp current is reported as reversible (Figure 1F); washout is not reported for INaP/INaT, gating, use-dependence, kinetics, or current-clamp measures, despite the authors' own concern about time-dependent rundown in this preparation. The 0.1% DMSO control is asserted to have no baseline effect without data, and no time-matched vehicle series is shown. Add washout and vehicle data for at least INaP, inactivation, and spiking.

## Minor / figure-specific

- **Figures 1–5:** images not inspected; captions give n and p thresholds but not exact P values — confirm every summary panel states n (neurons) and N (rats), gives exact P values, and shows individual data points.
- **Results 2.1:** n = 124 neurons (26.1 ± 2.7 pF) — state the number of rats and cells discarded for series-resistance/space-clamp criteria (only 40–70% compensation is reported); this matters because petasin raises input resistance.
- **Results 2.4 / Methods 4.2:** resting potential −57.9 ± 2.8 mV (n = 54) vs −58.8 ± 2.1 mV in the petasin subset — clarify whether these are the same population; state recording temperature (not given) and liquid-junction correction.
- **Results 2.4:** "eight of 12 neurons" showed phasic firing — report how the other four fired; ZD7288 is listed under Drugs but the HCN-channel results are not described in the main text (possibly affected by packet truncation) — report or remove.
- **Methods 4.1:** only 3–4-week-old male rats, ophthalmic TG branch only — justify age effects on NaV1.8/NaV1.9 expression and note sex/age limits on generalisation.
- **Methods 4.4 / Drugs:** docking settings and redocking validation (0.57 Å top pose; 0.76 ± 0.21 Å over four runs) are appropriate; add the petasin 3D structure source and geometry optimisation, and stock storage condition for the single lot (0000052363, purity >95%).

## Typos / editorial

| Where | Text | Should be |
|---|---|---|
| Results 2.1 | "In separate set of experiments, the effects of petasol and angelic acid …" | "In a separate set of experiments, …" |
| Results 2.3 | "Figure 5E shows the P2/P1 amplitude ratios plotted against recovery interval" | "Figure 4E shows …" (recovery protocol is Figure 4D) |
| Discussion 3.1 | "IC50 of approximately 17.8 μM" | "17.7 μM" (Results/Abstract report 17.7 μM) |
| Discussion 3.2 | "In lines with this, a recent study has shown …" | "In line with this, …" |
| Discussion 3.3 | "may also contribute to the petasin-induced decreased in action potentials" | "…decrease in action potentials" |
| Discussion 3.1 | "the potentiation of NaV1.8-mediated INaP is correlated to the increased number" | "…correlated with the increased number" |
| Section headings/body | "Nav1.8" vs "NaV1.8" | One convention throughout |

## What holds up (for balance)

- **NaV1.8 current isolation:** ≥5 min whole-cell equilibration, F−-based internal solution, VH −80 mV to inactivate and rundown NaV1.9, with a supporting control (Figure S3A); the 100-ms step and slow-ramp protocols cleanly separate transient and persistent components (INaP measured at 90–95 ms) and give concordant IC50s (17.7 and 15.1 μM).
- **Controls:** Petasol and angelic acid are inactive at 100 μM (good test of the intact ester), and parthenolide/ligustilide comparisons at 100 μM provide context.
- **Internal consistency of the gating dataset:** hyperpolarising inactivation shift (−46.9 ± 0.7 to −51.9 ± 0.4 mV, n = 9) without an activation shift, frequency-dependent use-dependent block (2, 5, 10 Hz), accelerated τfast of inactivation (77.3 ± 7.8 to 50.8 ± 5.0 ms), slowed recovery (11.4 ± 1.9 to 46.3 ± 10.0 ms), all within-cell paired designs.
- **Transparency:** ARRIVE compliance and approval KNU-2024-0075; reagent sources, purities, lot; DMSO concentration stated; docking validated by A-803467 redocking; Limitations acknowledge the concentration gap, human-vs-rat structure, and need for recombinant confirmation and mutagenesis.

**Suggested decision:** Major revisions. The electrophysiology convincingly shows concentration-dependent modulation of NaV1.8, NaV1.9, and leak K+ currents by petasin at 10–30 μM, but the "target-specific" and "mechanistic basis for migraine prophylaxis" framing outruns data obtained at 100–300× human Cmax, without a selective-channel control or experimental validation of the docking pose.
