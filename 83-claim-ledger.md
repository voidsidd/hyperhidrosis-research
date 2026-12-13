# 83 — Claim ledger for the rewritten manuscript

**Status: updated 2026-12-12 (Round 47). No sentence of the manuscript may
assert a claim that is not in this ledger. If a claim is not here, it does not
go in the paper.**

The ledger replaces the gate score as the decision rule. The gate score
rewarded novelty and excitement; this document records what is actually known,
how well, and from where. A claim marked **S** is not allowed to be written in
the language of **E**. A claim marked **C** must name its script and its
inputs. A claim marked **W** is retained only in the retraction register; it
does not appear in the manuscript.

## Status codes

| Code | Meaning |
|---|---|
| **E** | Established in the cited literature: ≥2 independent sources, or one primary dataset with internal replication, and no credible contradicting source |
| **S** | Single study. Reported as one study, with its n, and never as consensus |
| **C** | Computed in this project from E/S inputs by a named script; reproducible |
| **H** | Hypothesis. Not tested. Written as a hypothesis |
| **F** | Pre-registered prediction that failed. Reported as a failure |
| **W** | Withdrawn or retracted. Appears only in the retraction register or as an explicit correction |

---

## A. Clinical burden and current treatment

| ID | Claim as it will appear | Status | Number / evidence | Source | Section |
|---|---|---|---|---|---|
| A1 | PPH affects roughly 2–4% of adolescents in the surveyed populations | S (two surveys, heterogeneous) | 2.08% (n ≈ 70,000) and 4.36% (n = 33,000) | Lai 2015 PMID 25381140; Li 2007 PMID 18167205 | Intro |
| A3 | Positive family history is reported in 18–25% of cases | S (two values) | 25.4% and 17.9% | same two | Intro |
| A4 | Compensatory sweating after sympathectomy is common, and T2-sparing lowers its odds | E | OR 0.38 (95% CI 0.21–0.67), 11 studies, 3,090 patients | PMID 42351253 | Intro |
| A5 | The best-controlled topical achieves a 28.5-point responder gain over placebo and leaves ~47% of patients unresponsive | S (pivotal phase III) | 52.8% vs 24.3%, difference 28.5 (17.7–39.3), n = 144/140, 4 weeks | PMID 36990320 | Intro |
| A6 | No approved therapy targets the mechanism rather than the gland | C (label/literature search) | no mechanism-targeted label among agents reviewed | files 53, 79 | Intro |
| A7 | Topical anticholinergics are effective in primary axillary hyperhidrosis | S (meta-analysis) | 8 RCTs, n = 1,921; HDSS ≥2-point RR 2.40 (2.01–2.86); gravimetric ≥50% RR 1.43 (1.21–1.70) | Kim 2026 PMID 41989535 | Intro, §2.5 |

## B. The sympathetic record and the two-drive model

| ID | Claim | Status | Number | Source | Section |
|---|---|---|---|---|---|
| B1 | Resting glabrous SSNA is elevated in PPH | S | 36.5 ± 1.5 vs 25.3 ± 4.2 bursts/min (1.44×) | Iwase 1997 PMID 9203126 | §2 |
| B2 | The mental-stress SSNA response is ~7× the control response | S | +1003.3 ± 457.4% vs +142.2 ± 58.4% (7.06×) | Iwase | §2 |
| B3 | The glabrous thermal SSNA response is ~3.7× the control response | S | +290.0 ± 78.5% vs +78.3 ± 25.4% (3.70×) | Iwase | §2 |
| B4 | Hairy-skin (peroneal) responses do not differ significantly | S | no significant group difference | Iwase | §2 |
| B5 | The stress ratio is too imprecise to exclude no amplification | C | Fieller 95% CI 0.72–39.36; log-normal 2.12–23.5 | phase3_decomposition.py | §2 |
| B6 | The thermal ratio excludes 1 under both readings of the printed ± | C | Fieller printed=SEM 1.52–10.92 / printed=SD 2.56–5.50; log-normal 1.62–8.48 | phase3_decomposition.py | §2 |
| B7 | The source itself concludes that both mental and thermal responses are excessive | S | verbatim conclusion | Iwase | §2 |
| B8 | Under a normal thermal drive, the shared gain is 3.70× and the command excess 1.91× | C (assumption t = 1) | g = 3.704, c = 1.905 | phase3_decomposition.py | §2 |
| B9 | The gain accounts for about two-thirds of the amplification, with wide uncertainty | C | bootstrap median 0.676, 95% CI 0.056–0.999 | same | §2 |
| B10 | Gain > command unless the thermal drive is ≥39% above normal | C | g = c at t = 1.394 | same | §2 |
| B11 | A gain fitted to the thermal contrast predicts a 3.70-fold resting elevation, but the observed resting elevation is 1.44-fold; the mismatch is not decisive because the resting signal is mixed-fiber and at a different operating point | C | 3.70 predicted vs 1.44 observed | same | §2 |
| B15 | The thermal contrast challenges a command-only explanation but cannot distinguish elevated thermal drive from elevated shared gain | C | R_t = t·g = 3.70 identifies only the product | file 82 Prop. 1 | §2, Discussion |
| B16 | Absolute-increment ratios (percent ratios × resting ratio 1.44) are 10.18 mental / 5.34 thermal; c unchanged 1.91; absolute-scale g = 5.34 under t = 1 | C | 10.18; 5.34 | phase3_decomposition.py | §2.1, §2.2 |
| B17 | Independent palmar single-unit, electrodermal, thermoregulatory-sweat and exercise-sweat studies point in the same direction as the thermal SSNA contrast | S (four single studies, different outcomes) | Macefield 2008 n = 8 units; Schestatsky 2011 18/20; Shih 1979 pre/post; Kato 2021 20/20 | PMIDs 18989617, 20639380, 758384, 33230876 | §2.1, note 86 |
| B18 | The quantitative thermal SSNA ratio remains one study of five patients, recorded from the tibial nerve supplying the sole | S | 3.70×; n = 5/5 | Iwase 1997 PMID 9203126 | §2.1, Limitations |
| B19 | The thermal evidence map screened 965 unique records and included 9 primary studies plus 1 review for framing | C | 965 unique; 12 assessed; 9 included | thermal_review_search.py; note 86 | §5.1 |
| B20 | Propagating the raw group means gives P(window) = 0.843 (SD) / 0.661 (SEM); the 95% width interval includes zero; the stress ratio is the more binding input | C | 0.843; 0.661; width 95% all 0–0.316 / 0–0.808; R_s fixed 0.964/0.789 vs R_t fixed 0.889/0.698 | window_psa.py; note 87 | §2.6, note 87 |
| B21 | At a depth target of 1.5× normal and floor 0.75×, P(window) falls to 0.562 (SD) / 0.522 (SEM) | C | 0.562; 0.522 | window_psa.py; note 87 | §2.6, note 87 |
| B22 | JZS Bayes factors are 46.6 (SD) / 2.33 (SEM) for thermal and 11.2 / 1.23 for mental; direction supported, magnitude not. Read as model comparisons, M3 over M1 is the thermal BF and M3 over M2 is the mental BF | C | BF10 as stated; BF01 reciprocals; r = 1 sensitivity 60.3/2.42 and 13.5/1.17 | model_evidence.py; note 87 | §2.2, §2.7, §5.3, note 87 |
| B12 | The old decomposition C ≈ 3.9, G ≈ 1.8 | W | see R3 | file 15 | retired |
| B13 | "Thermal responses were normal" | W | see R1 | old file 53 line 105 | retired |
| B14 | The old decomposition used clonidine's 46% responder rate as a fractional reduction | W | see R4 | file 15 | retired |

## C. NaV1.8 genetics and mouse pharmacology

| ID | Claim | Status | Number | Source | Section |
|---|---|---|---|---|---|
| C1 | Rare SCN10A coding variants are enriched in hereditary PIH | S | 6/32 (18.8%) vs 82/1,304 (6.29% arithmetic; source prints 6.8%); Fisher two-sided p = 0.0155; expected 2.1 carriers | Yamauchi 2026 PMC13378580; recomputed | §2.3 |
| C2 | p.R14L is a gain-of-function substitution | S | 52 ± 7 → 106 ± 12 pA/pF; V½ −16 ± 2 → −25 ± 2 mV | same | §2.3 |
| C3 | The knock-in mouse sweats ~50% more under stress | S | +48.9 ± 21.9% (M), +50.3 ± 18.7% (F) | same | §2.3 |
| C4 | NaV1.8 knockout reduces stress sweating by about one-third | S | −33.5% (M), −34.0% (F) | same | §2.3 |
| C5 | Acute NaV1.8 block reduces mutant stress sweating by ~69% and abolishes the WT–mutant difference | S | −70.3 ± 5.4% (M), −68.6 ± 4.8% (F); exact WT % not in main text | same | §2.3 |
| C6 | The C1288W mouse is hypohidrotic | S | −36.7 ± 8.5% (M), −35.0 ± 10.6% (F) | same | §2.3 |
| C7 | The mouse assay is stress-evoked, not pilocarpine-evoked | S | restraint assay, corticosterone-confirmed; pilocarpine only a responsiveness control | same | §2.3 |
| C8 | The chronic channel fraction is 0.3375 and implies β = 1.27 | C | φ = 0.3375 → β = 1.269 | phase3_transfer.py | §2.3 |
| C9 | Within the multiplicative model, the acute channel fraction is ≥0.543, and ≥0.843 if the drug leaves 10% of current; incomplete drug specificity remains an alternative | C (model-conditional) | φ_min = 0.543 (complete block), 0.843 (90% block); measurement-error 95% 0.41–0.67 | phase3_transfer.py; beta_uncertainty.py | §2.3 |
| C10 | The transfer exponent is bounded, not identified | C | 0.57 ≤ β ≤ 0.91 for 0.543 ≤ φ ≤ 1 (acute-constrained; β=1.269 at φ_chronic separately); propagated 95%: β(φ=1) 0.29–1.05, β(φ=0.543) 0.49–1.65, β(φ_chronic) 0.71–2.27, overlapping | phase3_transfer.py; beta_uncertainty.py | §2.3 |
| C11 | The compression exponent β = 0.58 and "two-fold compression" | W | see R2 | old file 53 | retired |
| C12 | A 50% channel block reduces output by ~32.5% almost independently of φ; a 90% block by 61–73% | C | table in §82.4 | check_effect_table.py | §2.3 |
| C13 | AQP5 p.A193V is a de novo gland-level modifier in one pedigree | S (single case) | Pf p = 0.0267 at 48 h, p < 0.0001 at 72 h; AlphaMissense 0.808 | Yamauchi 2026 | §2.3 |
| C14 | NaV1.8 acts in postganglionic neurons and AQP5 in secretory epithelium | S (interpretation) | distinct compartments | same | §2.3 |

## D. Suzetrigine: exposure, pharmacovigilance, structure

| ID | Claim | Status | Number | Source | Section |
|---|---|---|---|---|---|
| D1 | Suzetrigine blocks human NaV1.8 with a use-dependent IC50 of 0.27 nM | S | 0.27 nM | Vaelli 2024 PMID 39322410 | §2.3 |
| D2 | The mouse DRG IC50 is 0.35 ± 0.17 µM | S | 350 nM | Ali 2025 PMID 41233910 | §2.3 |
| D3 | The species IC50 gap is ~1,300× and is assay-confounded | C | 1,296× | phase3_pk.py | §2.3 |
| D4 | Free parent exposure at Cmax is ~48× the human IC50 and ~27× below the mouse IC50 | C | 13.1 nM; 48.5×; 26.7× below | phase3_pk.py | §2.3 |
| D5 | Total active equivalents are ~175× the human IC50 and ~7× below the mouse IC50 | C | 47.4 nM | phase3_pk.py | §2.3 |
| D6 | No published study or registered trial links suzetrigine to sweating | C (search, dated) | PubMed 0 hits; 0/109 trials | file 79 | §2.3 |
| D15 | "C1288W occludes the drug pocket" | W | see R5 | see R5 | retired |
| D16 | Suzetrigine is the leading off-switch candidate | H (judgment) | — | file 79 | §2.3, §2.6 |
| D17 | Suzetrigine shows reverse use-dependence (inhibition relieved by repetitive depolarizations); IC50 does not establish preferential high-frequency blocking; proposed stress-selective ρ>1 is undemonstrated; A-887826 shares it | S (verbatim) | reverse use-dependence; ~40 ms relief; rebinding; weak fully-activated binding | Vaelli 2024 PMID 39322410; verify_suzetrigine_state.py | §2.6 |

## E. Delivery constraint

| ID | Claim | Status | Number | Source | Section |
|---|---|---|---|---|---|
| E1 | Palmar/plantar stratum corneum is ~3.6× thicker than trunk | S | 47 ± 24 vs 13 ± 4 layers, n = 301 | Ya-Xian 1999 PMID 10552214 | §2.5 |
| E2 | Measured glycopyrronium flux through palm/sole is up to 40× lower | S | up to 40-fold | Caserta 2020 PMID 33196749 | §2.5 |
| E3 | At the diagnostic sweat rate the ductal Péclet number is ~240 | C | Pe ≈ 240 at 0.67 mg cm⁻² min⁻¹ (D=6e-6); joint 5–95% 26–926 | pe_sensitivity.py | §2.5 |
| E4 | Ductal convection blocks inward diffusion down to 240× below the diagnostic threshold | C | Pe = 1 at 0.0028 mg cm⁻² min⁻¹ (5–95% 0.0007–0.021) | pe_sensitivity.py | §2.5 |
| E5 | A standard iontophoresis session passes 0.06–24 mg of a permanent cation | C | 0.19–0.25 mmol charge (15–20 mA, 20 min); transport number 10⁻³–0.3; earlier upper bound 18 mg used 0.19 mmol only | Faraday arithmetic; §2.5 | §2.5 |
| E6 | Topical drug works better at quiescence than before a flare | H | untested | E53 | §2.5, §2.8 |
| E7 | Aluminium plugging reduces subsequent anticholinergic delivery | H | untested | E53 | §2.5 |

## F. Genetics and statistical power

| ID | Claim | Status | Number | Source | Section |
|---|---|---|---|---|---|
| F1 | The MVP common-variant scan is null at SCN10A | S | n = 622,870; 3,836 cases (924 AFR / 2,571 EUR / 341 AMR) | Verma 2024 PMID 39024449; GWAS Catalog GCST90480479 | §2.4 |
| F2 | The UK Biobank scan is null for ion-channel candidates | S | 21 sentinels | file 12 | §2.4 |
| F3 | A hypothetical exome burden test at an MVP-comparable case count has 96% power under homogeneous same-direction effects at OR 1.5 and 3.8% at OR 1.25; the observed variant set does not guarantee same direction (p.C1288W is loss-of-function and reduced sweating) | C | 0.960; 0.038 | phase3_gwas_power.py | §2.4 |
| F4 | A common-SNP test needs r² ≥ 0.256 for 80% power at OR 3 | C | 0.256 | same | §2.4 |
| F5 | NOT like-for-like vs burden; no OR-preserving perfect-tag claim | C | phase3 `common_snp_perfect_tag`; audit_gwas_power | §2.4 |
| F6 | The reported SCN10A alleles are independent rare variants, so no single common SNP tags them | S + C | six variants, distinct positions | Yamauchi 2026 | §2.4 |
| F7 | The common-variant null is therefore uninformative about the rare-variant architecture | C | — | same | §2.4 |
| F8 | Glutamate-pathway convergence between scans is not enriched | C (negative) | 2 observed vs 1.12 expected, p = 0.31 | file 07 | §2.4, Limitations |
| F9 | Maximum feasible r² vs a 20% tag is ≈0.13 (single-allele interpretation of 6.29% carriers) and ≈0.02 per allele among six; the 0.256 threshold is unattainable | C | 0.132; 0.021 | phase3_gwas_power.py; audit_gwas_power.py | §2.4 |
| F10 | Burden power at OR 1.5 is 38.0% at q = 3%, 11.4% at q = 2%, 0.8% at q = 1% | C | 0.380; 0.114; 0.008 | gwas_power_sensitivity.py | §2.4, Limitations |
| F11 | The MVP phenotype is all-site EHR hyperhidrosis (PheCode 705.8) in adult veterans, not palmar-specific; the exome-burden calculation is not a test of that cohort | S | n = 622,870; 3,836 cases | Verma 2024 PMID 39024449; GCST90480479 | §2.4 |

## H. The off-switch specification

| ID | Claim | Status | Number | Source | Section |
|---|---|---|---|---|---|
| H1 | A static shared block has an 8.1-point admissible window | C | f = 0.717–0.798 | phase3_therapeutic.py | §2.6 |
| H2 | A 50% baseline reduction leaves 3.53× normal stress output and is not a therapeutic target | C | 3.53× | same | §2.6 |
| H3 | A command block has a 28.3-point window but leaves thermal output at 3.70× normal and carries central cost | C + H | 0.717–1.00; 3.70× | same | §2.6 |
| H4 | Conventional use-dependence (f_s=ρ·f_t, f_max=min(0.798,1/ρ)) widens the window to 18.9 points at 1.5× and 14.2 at 2×; mechanism undemonstrated | C | 0.478–0.667; 0.358–0.500 | same | §2.6 |
| H5 | A static experiment cannot distinguish a gain block from a throughput block | C (proof) | (K,G) → (λK,G/λ) invariance | file 82 Prop. 7 | §2.6 |
| H6 | The command node is the only statically selective target | C | thermal unchanged | same | §2.6 |
| H7 | Suzetrigine's exposure is far above IC50, so the top of the dose range may overshoot the thermal floor | H | ≥48× IC50 free parent | phase3_pk.py | §2.6 |
| H8 | The 0.75× thermal floor is a chosen surrogate for palmar sweat output, not a measured whole-body thermoregulatory capacity | H (choice) | F = 0.75; relationship unvalidated | §2.6; note 86 | §2.6, Limitations |

## I. The decisive experiment

| ID | Claim | Status | Number | Source | Section |
|---|---|---|---|---|---|
| I1 | Under t=1, measured r, I_c, `φ_E=φ_T`, structural rank 4 for (c,g_out,φ,β); `I_c` expression-system not human; r relevant-neuron not plasma/surrogate; `φ_E≠φ_T` adds parameter; structural ≠ biological; no t=1 needs graded thermal | C (conditional design proof) | `K=1` not required output-level; `λ` absorbed; `K` blocking for K vs g_s | file 82 Prop.3 | §2.8 |
| I2 | E58 is that design and its primary endpoint is stress-evoked palmar gravimetry | H (protocol) | depth ≈72% reduction; thermal floor | file 79 | §2.8 |
| I3 | E58 is unfunded, and the manuscript asserts no cost figure | fact | — | file 79 | §2.8 |
| I4 | No wet-lab validation of the model has been performed | fact | — | project record | Limitations |
| I5 | E59 (independent tissue replication) is drafted and unsent | fact | — | file 79 | §2.8 |
| I6 | E58 practical power: n=30 needs d=0.529; 10% missing 0.560; 20% 0.597; carrier interaction d80 1.29 at 6 carriers, 0.74 at 30; binary oxybutynin endpoint ~45/group | C | see e58_power_results.json | e58_power.py | §2.8 |
| I7 | The genotype arm adds 0.15 nats of expected information with 6 carriers (0.87 at 12, 1.93 at 30) but halves the posterior SDs of φ and β (0.26→0.12, 0.34→0.16 at 6 carriers); carrier count, not design, is binding | C (Laplace approximation, assumed priors) | EIG 5.43 observational / 9.06 lean / 9.20 full at 6 carriers | design_eig.py; note 87 | §2.8, note 87 |

---

## Retraction register

Every entry here was previously asserted in this project and is now withdrawn.
The reason is recorded so the error cannot recur silently.

| # | Retracted claim | Where it was made | Why it is wrong | Replacement |
|---|---|---|---|---|
| R1 | "Glabrous thermal responses were normal in PPH" | file 53 §2.1, line 105 | Iwase 1997 reports +290.0 ± 78.5% vs +78.3 ± 25.4%, and concludes that both mental and thermal responses are excessive. Only the peroneal (hairy-skin) response was normal | B3, B7 |
| R2 | "The gland compresses command gain roughly two-fold; β = 0.58" | file 53, file 15 | β = 0.58 assumes NaV1.8 carries 100% of output. The knockout says 33.75%, which implies β = 1.27. The exponent is not identified | C8–C11 |
| R3 | "C ≈ 3.9, G ≈ 1.8" | file 15 | Derived from clonidine's 46% *responder rate* treated as a fractional reduction, and from the false premise of thermal normality | B8, B14 |
| R4 | "A clinical NaV1.8 blocker should reduce the emotional component by ~44%" | file 15, file 53 | Inherited from R3 and the β = 0.58 error; the honest envelope is 32.5% at 50% block and 61–73% at 90% block | C12 |
| R5 | "C1288W occludes the suzetrigine/A-803467 pocket" | early docking/FAERS record (retired) | A ligand+lipid bundling artefact; C1288 is 12.1 Å from the drug and 3.7 Å from a fenestration lipid. No occlusion | D15 |
| R6 | "Wuepringer 1974" | early draft | Citation could not be verified and does not exist; removed | — |

## Counts

Counted directly from the tables by `pipeline/phase3/count_ledger.py`:

| Status | n |
|---|---|
| E | 1 |
| S | 28 |
| C | 39 |
| H | 6 |
| F (pure falsification) | 0 |
| fact / estimate | 3 |
| W (in claim tables) | 5 |
| mixed (S+C, C+H) | 2 |
| **Total** | **84** |

Rows with a computed component (C or mixed): 41. Retraction-register entries: 6 (the five W rows plus the earlier fabricated citation R6).

The distribution is the honest state of the field: exactly one claim
(compensatory sweating after sympathectomy) clears the "established" bar. The
rest are single studies, computations, or hypotheses. A paper that presented
this literature as consensus would be misrepresenting it.

## What the ledger forbids

1. **No "thermal sparing" language for a static gain block.** The static model
   normalises thermal before stress. Sparing requires use-dependence or a
   command-specific agent, and both are hypotheses until measured.
2. **No single number for the C/G split.** The paper may say "the gain is the
   larger term"; it may not say "C = 1.9, G = 3.7" without the interval and the
   t = 1 assumption in the same sentence.
3. **No "44%" and no "two-fold compression."** Both are retracted.
4. **No consensus framing for Iwase.** n = 5 per group, one laboratory, plantar
   skin, SSNA rather than sweat output. Every use carries "single study".
5. **No claim that the common-variant GWAS is evidence against SCN10A.** The
   burden calculation shows the opposite: the scan would have limited power under stated assumptions; not proof.
6. **No cure language.** The deliverable is durable control with a measured
   thermal cost, and the decisive experiment is unrun.
