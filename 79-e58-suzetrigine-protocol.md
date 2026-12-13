# 79 — E58: genotype-stratified suzetrigine proof-of-mechanism protocol

**Status: protocol drafted, pre-committed interpretation table locked before any enrolment.** Companion to paper §2.8 (the decisive experiment). Nothing here has been run. Every regulatory and pharmacological fact is label-verified (JOURNAVX prescribing information, NDA 219209, DailyMed accessed 2026-11-23; original approval 2025-01-30, openFDA).

---

## 79.1 The one-sentence rationale

NaV1.8 is the only node in the entire project with bidirectional human genetics (GOF → hyperhidrosis, LOF → anhidrosis), a knock-in mouse that recapitulates and reverses the phenotype (~70% reduction by a NaV1.8-preferential blocker, which also reduces wild-type sweat), and an approved, selective, reversible human blocker — and the one thing the field has never done is give that blocker to a hyperhidrosis patient and weigh the hands.

## 79.2 Design position in the project's evidence ladder

| Prior evidence | Status |
|---|---|
| SCN10A rare variants 6/32 (18.8%) hereditary families vs 82/1,304 (6.29% arithmetic; source prints 6.8%) controls, combined p = 0.0205/0.0082 | verified, single study (PMID 42467787) |
| p.R14L doubles peak current density (52 ± 7 → 106 ± 12 pA/pF); V1/2 −16 ± 2 → −25 ± 2 mV | verified |
| KI mice +48.9 ± 21.9% (M) / +50.3 ± 18.7% (F) sweat; A-887826 −70.3 ± 5.4% / −68.6 ± 4.8%; also reduces WT sweat | verified |
| AQP5 p.A193V gland modifier (Pf p = 0.0267 at 48 h, p < 0.0001 at 72 h) | verified, single family |
| Suzetrigine: selective NaV1.8 blocker vs NaV1.1–1.9; 100 mg load → 50 mg q12h; ≤14 d studied exposure; no QTc signal at 2× exposure; no sudomotor AE in 874 patients at 48-h exposure | label-verified |
| Suzetrigine sudomotor data in humans | **none anywhere — `suzetrigine AND (sweat OR hyperhidrosis OR anhidrosis)` = 0 PubMed hits (re-verified 2026-11-24); ClinicalTrials.gov v2: all 109 retrieved suzetrigine/Journavx/VX-548 studies (61 + 21 + 27) touch no sudomotor condition, and the hyperhidrosis × suzetrigine intersection returns zero studies** |
| In-silico pre-tests of the trial's premise | **PK feasibility only — executed 2026-11-24.** Free parent ~13 nM ≈ 48× the human IC50 and ~27× below the mouse IC50; species gap ~1,300×. Docking and FAERS analyses are retired from this package and are not relied on as evidence |
| Suzetrigine activity on mouse NaV1.8 | lacking — the mouse cannot bridge |

The last three rows are why E58 is a human trial and why it is cheap relative to every other decisive experiment in the project: no mouse, no tissue, no chemistry.

## 79.3 Regulatory position (correcting a shorthand in the project record)

File 07's line "IND not needed for off-label use" is the shorthand for one of two real routes, and the distinction matters for how the data can be used:

- **Route A — IND-exempt investigator trial (21 CFR 312.2(b)(1)).** Permissible if the investigation is not intended to support FDA approval of a new indication or a labeling change, does not involve a route/dose/population change that significantly increases risk, and runs under IRB oversight with informed consent. Within-label dose, within-label duration, approved adult population. Defensible for a mechanism-of-action study whose publication target is a physiology journal rather than a label.
- **Route B — investigator-initiated IND.** Required if the data are intended to support a label expansion or are deemed significant-risk by the IRB. This is the route to choose **if the sponsor wants the result to be prescribable**, and it should be assumed for any multicentre follow-up.

**Recommendation: design and register under Route B assumptions, run under Route A if the IRB determines the within-label exposure is not significant risk and the sponsor disclaims labeling intent in the protocol.** Both routes need IRB approval and informed consent; neither needs new preclinical data (the drug is approved and systemically exposed in >1,000 humans). The protocol as written keeps every exposure within the approved label specifically so that both routes remain open.

## 79.4 Design

### Stage 0 — genotyping (no drug exposure)

- Screen **n = 300** consenting adults with PPH (diagnostic criteria; palmar gravimetry > 30–40 mg/min per palm at baseline to confirm severity).
- Targeted *SCN10A* sequencing (coding exons ± splice junctions), plus the four companion genes if budget allows (*SCN9A, SCN11A, TRPV4, AQP5* — AQP5 p.A193V specifically). Variants classified as the discovery paper did: rare (MAF ≤ 0.01 in gnomAD) and predicted functional.
- Expected carriers: **unknown** — 18.8% applies to therapy-refractory *hereditary* families; 6.29% (82/1,304 arithmetic; source prints 6.8%) is the combined control carrier rate; the unselected-clinic truth is somewhere between and measuring it is itself a result. At 2–18.8%, n = 300 yields **6–56 carriers**. The design completes regardless: the carrier stratum is "all carriers found"; the non-carrier stratum is the next 30 screened non-carriers.

### Stage A — single-dose pharmacodynamic challenge (n = 60: 30 carriers if available, else all carriers + matched non-carriers; 30 non-carriers)

- 100 mg single dose (the labeled loading dose), taken fasting per label.
- Palmar gravimetry in a fixed post-dose window, with two standardised challenges in every session, order counterbalanced across participants:
  1. **Mental-stress challenge** (serial arithmetic under social evaluation, 10 min) — the C/G regime;
  2. **Thermal challenge** (whole-body or limb warming to mild hyperthermia) — the K/thermoregulatory regime.
- Primary comparison: within-participant percent change in stress-evoked gravimetry, drug session vs each participant's own baseline session (run ≥ 48 h earlier, identical protocol).
- QSART at a forearm site in both sessions (peripheral-gain co-readout, independent of the palm).

### Stage B — five-day within-label course (same participants, ≥ 1-week washout after Stage A)

- 100 mg load, then 50 mg q12h × 5 days.
- Gravimetry sessions on days 4–5 (both challenges again). Measures steady-state effect and tolerance/attenuation across the first week.
- Total drug exposure: 6 days.

### Stage C — n-of-1 double-blind randomised withdrawal (responders from A/B, n ≤ 20)

- Two 7-day double-blind periods (suzetrigine vs placebo, randomly ordered, matched capsules), 100 mg load → 50 mg q12h within each active period.
- Daily home gravimetry (validated portable balance protocol) + HDSS; endpoint = mean daily palmar weight across days 4–7 of each period.
- Maximum total active exposure across the whole study: ≤ 14 days per participant (within label).

### Genotype as the pre-specified stratification

Every stage reports carrier vs non-carrier strata. One honest caveat stated up front: **the carrier stratum is not powered for independent significance at plausible carrier fractions** (6–56 carriers found → 6–30 usable). Its pre-committed role is directional adjudication of P14/P15/P17; formal between-stratum testing is deferred to a multicentre follow-up if the main effect is positive. A negative main effect with a nominally positive carrier stratum is treated as hypothesis-generating, not as confirmation — the multiple-comparisons arithmetic is stated now so it does not have to be argued later.

## 79.5 Endpoints

| Level | Endpoint |
|---|---|
| Primary | Percent change in **mental-stress-evoked palmar gravimetry**, drug vs own baseline (Stage A) and vs matched placebo period (Stage C) |
| Key secondary | Percent change in **thermally evoked** gravimetry — the P15 selectivity ratio (stress suppression ÷ thermal suppression; model prediction ≈ 3 for a command-limb agent, ≈ 1 for a shared final-path agent) |
| Secondary | QSART amplitude; HDSS; DLQI; time-effect curve across Stage B |
| Genotype (exploratory, pre-specified) | Carrier status × response; onset age × carrier status (P17) |
| Safety | Orthostatic vitals daily in Stages B/C; QTc at baseline and end-of-course; LFTs at screening and end; AE diary; contraception counselling and grapefruit/CYP3A-inhibitor exclusions per label |

## 79.6 Statistical plan (pre-committed)

- Primary analysis: paired comparison (drug vs baseline; and within Stage C, drug period vs placebo period), two-sided α = 0.05. **n = 30 per group gives 80% power for a paired standardised effect d ≥ 0.53** (exact noncentral-t computation: d₈₀ = 0.529 at n = 30; the normal approximation gives 29.0, the exact value is what we commit to). A d of 0.53 corresponds to, e.g., a 35% mean reduction at a 66% within-participant SD — deliberately modest next to the mouse's 70%, because a mouse channelopathy is not a human disease and an approved analgesic dose is not a mouse 10 mg/kg i.p. bolus.
- The selectivity ratio (P15) is reported with bootstrap CIs within participant, then pooled.
- No interim efficacy analysis. One pre-committed safety boundary (below) is the only early-stop.
- All negative results are reported: a null main effect with the full table is a publishable result and is committed to now.

## 79.7 Pre-committed interpretation table (locked before enrolment)

| Observed outcome | Interpretation committed to in advance |
|---|---|
| Carriers respond, non-carriers do not | Genotype-stratified therapy is real; G = NaV1.8 in the subtype only; the WT-mouse WT reduction does not transport to humans |
| Carriers and non-carriers respond equally | NaV1.8 is a **wild-type transmission node** in the human sudomotor path — the mouse result transports; therapy is not genotype-restricted |
| Neither responds | The mouse pharmacology does not transport at approved exposures; NaV1.8 remains a hyperhidrosis gene but not, at these doses, a hyperhidrosis drug. The project's G term stays molecularly unidentified in humans |
| Stress-evoked suppression ≫ thermal-evoked (ratio ≈ 3) | The channel amplifies the **command limb** — P15 confirmed; the C/G-vs-K partition of the model is vindicated at the pharmacological level |
| Equal suppression of both regimes (ratio ≈ 1) | The effect is not command-selective; either the channel is a final-common-path element below the regime split or the dose is saturating — adjudicated by the QSART co-readout |
| QSART reduced, gravimetry reduced | The block is postganglionic/peripheral-gain — consistent with the paper's junctional reading |
| QSART intact, gravimetry reduced | The block is central/afferent — consistent with file 10's afferent-locus resolution |
| Stage C reversal on withdrawal | The on/off property is demonstrated in humans — the "off switch" claim becomes evidence-based |
| No reversal in Stage C despite Stage A response | Acute challenge effect only; not a maintainable therapy; report and stop |
| Symptomatic orthostatic hypotension in > 1 participant | The autonomic safety concern is real; the chronic-therapy question closes until a dedicated autonomic safety study exists |

## 79.8 Safety and exclusions (from the label, not from inference)

- Excluded: severe hepatic impairment (Child-Pugh C — "avoid use"); moderate CYP3A inhibitor co-medication (dose-reduction complexity — excluded rather than dose-adjusted); strong CYP3A inhibitors or inducers (contraindicated / avoid); grapefruit consumption (counselled); pregnancy (no human data; rat findings at ≥ 2.2× MRHD — contraception per label, and the hormonal-contraceptive interaction warning applies).
- Monitored: orthostatic BP/HR daily during any exposure period; QTc at baseline and end-of-course (label: no signal at 2× exposure — we verify at 1×); LFTs; creatine kinase (label lists increased CPK as a common AE).
- Pre-committed stopping: any participant with symptomatic orthostatic hypotension, syncope, or QTc > 500 ms (or > 60 ms increase) stops exposure permanently; ≥ 2 such events stop the stage pending review by the named independent safety monitor.
- Stated limitation, committed to now: **the study says nothing about chronic (> 14-day) exposure**, because no such data exist for any indication. A positive E58 creates the indication for a dedicated chronic-dosing autonomic safety study; it does not license one.

## 79.9 Cost decomposition (estimates, stated as estimates)

| Item | Basis | Estimate |
|---|---|---|
| Genotyping, n = 300 | targeted SCN10A (± companions) panel, commercial | ~$45–60k |
| Gravimetry + QSART sessions | ~3 sessions × ~80 participants, technician time, equipment amortised | ~$30–40k |
| Drug | within-label courses, ≤ 14 days BID + loads, pharmacy acquisition (price not quoted — to be filled from a dated local quote) | ~$5–15k |
| ECG, LFTs, safety labs | per-participant panel | ~$10–20k |
| IRB, registration, monitoring, safety monitor, statistics | institutional rates | ~$15–40k |
| **Total** | | **~$100–175k** (internal planning estimate; the manuscript asserts no cost figure) |

## 79.10 E59 — the near-zero-cost companion: onset × genotype letter

To: the Science Advances 2026 corresponding authors (verified from the paper: frank.bosmans@vub.be; mabrock@jhmi.edu).

> Subject: A one-table re-analysis request — age of onset by SCN10A status in your 32 PIH families
>
> Dear Professors Bosmans and Brock,
>
> Your study defines the first molecular subtype of primary hyperhidrosis, and it carries a developmental implication that your paper's design is uniquely positioned to test but that the published data do not yet answer: **does the familial-earlier onset contrast concentrate in SCN10A-carrier families?**
>
> Two architectures make opposite predictions. A pure liability-threshold model predicts familial cases cross *later* (added liability recruits marginal individuals near their asymptote). A gain-of-function that steepens the drive-response curve predicts carriers cross *earlier*, without dilution. The published literature spans all three outcomes — a Korean clinic cohort found familial onset 2.83 y earlier (p < 0.006; PMID 20436716), a Jordanian outpatient survey found palmar familial onset 4.6 y earlier (p < 0.001; PMID 35068527), and a Japanese clinic cohort found no difference (n = 410; PMID 19958445) — which is what a mixture of mechanisms should look like, and only a genotyped cohort can separate the mixture.
>
> The ask is one table: age of onset (mean ± SD or median/IQR) for carrier vs non-carrier probands among your 32 families, with family-history status as a second stratification if available. No new enrolment, no new experiments, and we would co-credit the discovery cohort in any publication. If the contrast is negative in carriers and present in non-carriers, the threshold architecture survives and the slope mechanism dies; if it concentrates in carriers, your channelopathy gains a developmental signature that no other hyperhidrosis mechanism has.
>
> We are equally glad to contribute the complementary side: our group has compiled a verified onset dataset across published cohorts (PMIDs and verbatim quotes logged) and a documented adjudication record, which we would share in full.

(Pre-commitment: whatever the reply, the answer is published either way — including a null.)

---

## 79.11 What E58 does not claim

1. It is not a chronic-therapy trial. Fourteen days is the studied ceiling for any indication.
2. It is not a registration trial. Route A/B (§79.3) determines what the data can support.
3. A null result does not falsify the NaV1.8 genetics — it bounds the pharmacology. The channel can be the disease gene and still not be the drug target at analgesic exposures; those are different claims and the protocol keeps them separate.
4. The carrier-fraction estimate in unselected PPH is unknown. That number is itself a primary output of Stage 0, whatever the drug result turns out to be.
5. Every number in this protocol is either label-verified, computed here (the power arithmetic, §79.6), or explicitly marked as an estimate (§79.9). Nothing is invented.
