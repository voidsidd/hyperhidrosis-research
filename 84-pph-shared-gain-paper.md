# Drive versus gain: an identifiability problem in primary palmar hyperhidrosis

*Siddarth D Murthy — independent researcher · msiddarthd@gmail.com · ORCID 0009-0009-5190-0774*

## Abstract

Primary palmar hyperhidrosis (PPH) is usually framed as an amplified emotional command acting on normal glands. The founding microneurography study also found an excessive glabrous thermal response (+290.0% versus +78.3%; 3.70-fold), a contrast that excludes 1.0 under either reading of the printed ±. A command-only model is therefore difficult to sustain. But the same two contrasts identify only drive×gain products: the command/gain split is not recoverable without assuming a normal thermal drive.

We formalise a two-drive shared-gain model as an identifiability problem. Four conditional results follow. First, the NaV1.8 transfer exponent is not identified: acute-block constraints give 0.57–0.91, the chronic knockout anchor gives 1.269, and propagated measurement-error intervals overlap. Second, a hypothetical exome burden test at Million Veteran Program size has 96% power at OR 1.5 only if the family-derived q = 6.29% is representative; at q = 1–3% power is 0.8–38%. Third, palmar delivery faces a measured 40-fold permeability barrier plus a proposed ductal barrier (Pe ≈ 240). Fourth, shared gain makes therapy an absolute specification. The point-estimate static window is 8.1 points wide, but propagating ratio uncertainty gives a non-empty window in 84% of draws under the SD reading and 66% under the SEM reading; the window can close.

We specify a 2×2×2 experiment with power and falsifiers. No wet-lab work was performed; every number is published, computed, or a stated choice.

## 1. Introduction

Primary palmar hyperhidrosis (PPH) is excessive sweating of the palms beyond what thermoregulation requires. Surveys from China put the prevalence between 2.08% and 4.36%, depending on the region and the definition used [3,4]. The condition usually begins in childhood or adolescence — consistent with the maturation of cholinergic sweating across puberty [22] — and a family history is reported in roughly one case in five [3,4]. It interferes with writing, handshakes, keyboards and social contact, and the impairment is large enough that patients accept surgery to escape it.

The available treatments are blunt. Topical antiperspirants and anticholinergics help some patients, but the best-controlled topical trial in palmar disease achieved a 52.8% responder rate against 24.3% for placebo, which leaves nearly half of treated patients without a 50% reduction [6]. Endoscopic thoracic sympathectomy is more effective but trades palmar sweating for compensatory sweating elsewhere, and a recent meta-analysis of 3,090 patients found that even nerve-sparing techniques leave compensatory sweating common (odds ratio 0.38 for the sparing approach, but not elimination) [5]. To our knowledge, no approved drug for PPH targets the final-path gain implicated by these data.

A prominent recent review describes PPH as a central nervous dysfunction of sweat secretion, with the glands themselves normal [29]. In that account, the brain's emotional and cortical signals to the palm are amplified, and the excess sweat is the gland obeying a louder instruction. Gland-level abnormalities have also been reported [9,14,15], so the command-centred account is not universal, but it remains a dominant framing. It draws heavily on one study. Iwase and colleagues recorded sympathetic nerve activity directly from the tibial nerve in five patients and five controls, and found that mental arithmetic produced a far larger increase in patients than in controls [1]. That result is real, and it is important. But the same study also recorded a thermal challenge; the thermal arm has received less emphasis.

Three observations frame the analysis. First, the thermal arm of the founding study is abnormal, and independent palmar sudomotor and electrodermal studies point the same way [30–33]. Second, SCN10A was not among the loci reported significant by the Million Veteran Program common-variant scan [13], but a common-variant null has limited power against a rare-variant architecture (Section 2.4). Third, palmar topicals are incomplete in some patients despite axillary successes [28], which raises a delivery question rather than a command question. Only the first observation directly challenges command-only; the other two are implications that the model must accommodate.

This paper does four things. It re-reads the founding study and shows that a strict command-only model is difficult to sustain, while a thermal-drive versus shared-gain lesion is not resolved. It writes down a two-drive model, proves what two contrasts can and cannot identify, and treats that identifiability limit as the paper's central result. It applies the result to NaV1.8 pharmacology, the common-variant null, and palmar delivery. And it converts the therapeutic question into a measurable specification with an experiment designed to separate the mechanisms. The work is computational: every empirical number is either quoted verbatim from a published source or computed by a script that ships with the paper, and the specification's thresholds are stated as choices. No new wet-lab data are presented, and the paper does not claim a treatment.

## 2. Results

### 2.1 An elevated thermal tibial SSNA response in palmoplantar hyperhidrosis, challenging a command-only explanation

Iwase and colleagues studied five patients with **palmoplantar** hyperhidrosis, not a palmar-only cohort and five matched controls [1]. They inserted fine electrodes into the tibial nerve, which supplies the sole, and into the peroneal nerve, which supplies the hairy skin of the foot. They measured sympathetic nerve activity at rest, during mental arithmetic, and after raising ambient temperature from 25 °C to 30 °C. This is a small study, measures nerve traffic not sweat, records the **tibial sole**, not palm, and does not record palmar SSNA; it is not a direct recording of the sympathetic signal supplying the palm. It is nonetheless foundational for palmoplantar disease.

At rest, tibial sympathetic activity was 36.5 ± 1.5 bursts per minute in patients and 25.3 ± 4.2 in controls, a 1.44-fold elevation. Mental arithmetic raised activity by 1,003.3 ± 457.4% in patients and by 142.2 ± 58.4% in controls. Dividing the two percent means gives a 7.06-fold larger percent response in patients. Heating raised activity by 290.0 ± 78.5% in patients and by 78.3 ± 25.4% in controls, a 3.70-fold larger percent response. These percentages are relative to each group's own resting rate (36.5 vs 25.3 bursts/min), so 7.06 and 3.70 are ratios of baseline-normalised percent responses, not absolute burst increments (Section 2.2). The peroneal (hairy-skin) responses did not differ significantly between groups. The authors' own conclusion is unambiguous: the excessive responses to "both mental and thermal stimuli" may be responsible for the profuse sweating [1]. Physiological and imaging work places psychogenic palmar sweating in limbic and cortical circuits that run in parallel to the thermoregulatory pathway [17,18], so the two arms should be modelled separately. Post-sympathectomy studies show that basal sweating recovers while the mental-stress response remains abolished for at least a year [20], and nocturnal sweating is a recognised discriminator for secondary disease [19]. These observations support a state-linked component, but not a command-only lesion.

The quantitative thermal ratio is not the only thermal evidence, even though it is the only case-control thermal SSNA ratio. Single-unit recordings from the median nerve in eight patients with palmoplantar hyperhidrosis show spontaneous firing properties similar to those of thermally driven sudomotor units in normal subjects, which the authors interpret as increased central sympathetic drive [30]. Palmar electrodermal activity is higher in PPH and its modulation by thermoalgesic stimulation is abnormal, before and after sympathectomy [31]. Direct palmar thermoregulatory sweating has been measured in PPH and fell to minimal levels after T2–T3 ganglionectomy or atropine [32]. Handgrip-exercise-induced fingertip sweat rate and acrosyringial cross-sectional area are larger in PPH than in controls [33]. These studies use different challenges and outcomes, and none measures the thermal SSNA ratio, but they make the direction of the thermal abnormality harder to dismiss as a sole-nerve artefact. The magnitude remains a single-study estimate.

The thermal result is central to testing command-only, and it has been easy to misread. What is normal in the founding study is the hairy-skin (peroneal) response; the glabrous (tibial) response is enhanced nearly four-fold. The source's own conclusion is that both mental and thermal responses were excessive [1]. Secondary citations that describe the thermal responses as normal are therefore not supported by the primary record.

Two statistical cautions. **First, what ± means.** Source prints `±` without SD/SEM. Fieller uses standard error `s`. If printed `±` is **SD**, `s = ±/√n`; if printed `±` is **SEM**, `s=±`. **Both finite.** Source says markedly enhanced + hairy not significant; no formal abstract test. Command-only exclusion rests on ~3.7-fold point estimate + source conclusion; exact CI conditional. **Thermal ratio 3.70-fold excludes 1 under both** (`1.52–10.92` / `2.56–5.50`). **Mental 7.06-fold**: `0.72–39.36` under printed=SEM; `3.91–12.31` under printed=SD. **Stress-only sensitivity; not unconditional.** Source's own conclusion + point estimate remain.

The second caution is that the mental-arithmetic response is not purely sudomotor. The source says the mental-arithmetic enhancement was attributable to both sudomotor and vasoconstrictor components; it does not imply independent quantitative separation in the abstract [1]. The 7.06-fold contrast is a ratio of total recorded tibial SSNA increments, not an isolated sudomotor ratio. Because mental arithmetic includes sudomotor and vasoconstrictor components, it cannot be interpreted as a direct estimate of sudomotor command amplification; it is not an upper bound. The source identifies a vasoconstrictor contribution to the mental-arithmetic response; a vasodilatory heating response does not itself separate multiunit SSNA components. Thermal composition requires separate verification; not proven pure sudomotor. This makes the thermal result more valuable, not less.

![Figure 1](figures/fig1_model.png)

**Figure 1. The two-drive model and the decomposition.** (A) Emotional and thermal drives converge on a shared final path before the gland. The measured ratios are 7.06-fold for the emotional contrast and 3.70-fold for the thermal contrast. (B) Under the assumption that the thermal drive is normal, the thermal contrast attributes the larger share to the shared gain. That is an assumption, not a measurement; the alternative decomposition, in which the thermal drive is elevated and the gain is smaller, fits the same two ratios.

What this section establishes is narrow but important. A model in which the gland and the final path are normal, and only the emotional command is amplified, predicts that a thermal challenge should produce a normal response. It does not. The thermal response is enhanced. Therefore the abnormality is not command-only. It may lie in the thermal drive, in the final path shared by both drives, or in both; the observational record cannot distinguish them. The NaV1.8 channelopathy supplies a concrete reason to test the shared-gain alternative, not proof that it is the only alternative.

### 2.2 A two-drive model, and what it can and cannot identify

**Measurement layer: three distinct quantities.** The Iwase data are sympathetic nerve activity (SSNA), not sweat rate. We separate (i) stimulus-evoked sympathetic increment `ΔN`, (ii) postganglionic sudomotor output and periglandular acetylcholine, and (iii) glandular secretion `ΔS`. The original ratios measure (i); they are not sweat-rate amplification. Table 1 lists the symbols and units used throughout. We therefore build two linked models.

*Neural layer.* With stimulus-evoked sympathetic increments, additive baseline cancels:
```
ΔN_s = k_n · G_n · C · u_s
ΔN_t = k_n · G_n · T · u_t
```
`G_n` is shared neural gain; `C`, `T` are command and thermal drive. The Iwase ratios identify `G_n` under `t = 1`, not `G_n` and `C` separately, and not sweat output.

Sweat layer. Secretion has its own neuroeffector transfer `λ` and gland capacity `K`. A sweat-rate model on stimulus-evoked increments is:
```
ΔS_s = K · G_s · C · u_s ,   ΔS_t = K · G_s · T · u_t ,   G_s = G_n · λ ,   g_out = K · G_s = K · g_n · λ
```
In ratios of increments, any additive baseline `B` cancels **only** if resting output is unchanged; total output need not have `B` cancel. We therefore work on `ΔS`, not total `S`. The shared-gain hypothesis at the sweat level is `G_s` shared across drives; the numeric `g_n = 3.70`, `c = 1.91` below are *neural-ratio* estimates under `t = 1`, and sweat-output amplification is a downstream prediction requiring independent sweat measurement. In PPH `C = c`, `T = t`, `G_n = g_n`, `G_s = g_s = g_n · λ`, `g_out = K·g_s = K·g_n·λ`. `K = 1` is **not required for output-level identification**; the identifiable output gain is `g_out`, `λ` is absorbed into `g_out`, `g_s = g_out` iff `K = 1`, and `g_n` is the neural-only estimate. `λ`, `K`, `g_n`, `g_s` are not separately identified without dynamic perturbation. **K=1 in the numeric model is assumed, not established.** **The available histology does not establish a generalised increase in gland number or capacity; gland-intrinsic functional abnormalities remain plausible** [9].

The critical structural choice is that the two drives add *before* the shared gain. If the gain were private to the emotional pathway, a gain-blocking drug would spare thermal sweating entirely. If the gain is shared, the same drug reduces both. The thermal data show that a thermal arm must be modelled; they do not decide whether its abnormality is in `T` or in `G`. The SCN10A channelopathy, reviewed below, supplies a molecular reason to test the shared-gain alternative against the thermal-drive alternative.

Now the identification problem, which is the heart of the paper. The two measured ratios are

```
R_s^SSNA = c · g_n = 7.06   (tibial SSNA, not sweat)
R_t^SSNA = t · g_n = 3.70   (tibial SSNA, not sweat)
R_s^sweat = c · g_out
R_t^sweat = t · g_out,   g_out = K · g_s = K · g_n · λ
```

Two equations, three unknowns. Table 2 collects the contrasts and both readings of each interval. `R_s` and `R_t` are ratios of stimulus-evoked **SSNA** increments, not sweat rates; the shared-gain symbol here is neural gain `g_n`, with sweat gain `g_s = g_n·λ`. In logarithms the design matrix has rank two, and its null space contains the directions that leave both products unchanged. The data therefore identify the products, not the factors. Setting `t = 1` is an assumption, not a measurement: it says the thermal drive itself is normal and all of the thermal abnormality is gain. Under that assumption,

```
g_n = R_t = 3.70
c = R_s / R_t = 1.91
```

so the shared *neural* gain is the larger term (sweat gain `g_s = g_n·λ` is not separately measured). A bootstrap that carries the **printed `±`** (SD vs SEM not stated) through both ratios puts the gain's share at median 68%, 95% 5.6–99.9%; **68% is log-scale `frac_g_log=log(g_n)/log(R_s)`, and the script also outputs the linear share `frac_g=g_n/(g_n+c)`; neither is the only share.** The point estimate places the gain above the command, but the uncertainty does not exclude command dominance: a direct propagation of the raw group means gives P(gain > command) ≈ 0.92 under the SD reading and ≈ 0.73 under the SEM reading (`window_psa.py`). The direction is a point-estimate statement, not a secure classification. Solving `g_n = c` gives `t = 1.39`, so the gain remains the larger term unless the thermal drive itself is at least 39% above normal. No source reports an elevated thermal drive in PPH, but none measures it either.

As a complementary summary, two-sample JZS Bayes factors (Cauchy prior, r = 0.707) are 46.6 under the SD reading and 2.33 under the SEM reading for the thermal contrast, and 11.2 and 1.23 for the mental contrast; at r = 1 they are 60.3/2.42 and 13.5/1.17 (`model_evidence.py`, supplementary note 87). They support the direction of both contrasts but do not establish the magnitude, and under the SEM reading the mental evidence is weak. They are not a test of the full model.

**Baseline-normalisation sensitivity.** The ratios above are ratios of percent increases relative to each group's own resting tibial SSNA. Absolute stimulus-evoked increments scale those percent ratios by the resting ratio 36.5/25.3 = 1.44, giving 10.18 (mental) and 5.34 (thermal); `c = 1.91` is unchanged because the factor cancels, but the absolute-scale gain under `t = 1` is 5.34, not 3.70 (`phase3_decomposition.py`). The therapeutic window in Section 2.6 uses the baseline-normalised ratios as sweat-ratio proxies; on absolute-increment scaling it becomes `f ≈ 0.80–0.86`. The proposed experiment measures absolute sweat rates and avoids this ambiguity.

There is a further check, and it is informative rather than decisive. A single gain fitted to the thermal contrast would predict a 3.70-fold resting elevation, whereas the observed resting elevation is 1.44-fold. The mismatch suggests either a tonic component regulated separately or a nonlinear transfer; it is not a clean test, because the resting signal is mixed-fiber and measured at a different operating point.

![Figure 2](figures/fig2_nav18.png)

**Figure 2. The NaV1.8 limb.** (A) The transfer exponent β is not identified by the published data: each assumed channel fraction φ implies a different exponent, from 0.57 at φ = 1 to 1.27 at the knockout fraction. (B) The predicted effect of a clinical blocker depends strongly on how complete the block is; at 50% block the reduction is nearly invariant to φ. (C) The mouse anchors: wild type, knock-in (+50%), knock-in with drug (−69%), knockout (−34%), and the C1288W hypomorphic variant (−36%).

What this section establishes is an elevated thermal tibial SSNA response in palmoplantar hyperhidrosis, and that its magnitude relative to the emotional limb cannot be recovered from observational contrasts alone. The decomposition into `g` and `c` assumes `t = 1`; the alternative decomposition into `t` and `g` is equally consistent with the data. That is not a failure of the data; it is a property of the design. A model that claims a precise C/G split from these two ratios is overfitting. The next section supplies a molecular handle on one candidate gain node, and the experiment in Section 2.8 is what separates drive from gain.

### 2.3 NaV1.8 is a candidate gain node, and its transfer exponent is not identified

The strongest molecular handle on the gain is SCN10A, the gene encoding the voltage-gated sodium channel NaV1.8. Whole-exome sequencing of hereditary PPH families found rare coding variants in 6 of 32 probands (18.8%) against 82 of 1,304 controls (6.29%; the source prints 6.8%, but 82/1,304 = 6.288%) [2]. Recomputing the two-sided Fisher test from those counts gives p = 0.0155, with 2.1 carrier cases expected by chance. The enrichment is modest and the sample is small, and the six variants are heterogeneous; the importance of the finding is that one variant (p.R14L) was taken into a knock-in mouse.

The functional data are more striking than the genetics. The p.R14L substitution raises current density from 52 ± 7 to 106 ± 12 pA/pF and shifts the half-activation voltage from −16 ± 2 to −25 ± 2 mV, a clear gain of function [2]. A knock-in mouse carrying the human variant sweats about 50% more than wild type under a mild stress challenge (+48.9 ± 21.9% in males, +50.3 ± 18.7% in females). A knockout mouse sweats about one-third less (−33.5% and −34.0%). Acute blockade with the NaV1.8-preferential compound A-887826 reduces mutant sweating by about 69% (−70.3 ± 5.4% and −68.6 ± 4.8%) and abolishes the difference between wild-type and mutant animals [2].

The assay matters for interpretation. The mouse phenotype was measured with a Minor's iodine–starch assay in restrained, non-sedated animals under mild stress, with corticosterone confirmation; pilocarpine was used only as a control to show that the glands could still respond [2]. This is a stress-evoked assay, not a pilocarpine-evoked one. It therefore supports the claim that NaV1.8 sets the gain on *neural* drive, not the claim that it sets gland capacity.

**The φ problem.** Let `φ_E` be the fraction of emotional output carried through NaV1.8 and `φ_T` the fraction of thermal output. The published knockout/knock-in data measure the **emotional** limb, so they constrain `φ_E`, not `φ_T`. The shared-gain application below uses a single `φ` for reduction of `G` in both drives; that requires `φ_E = φ_T`, which is **untested**. Keep `φ_E`, `φ_T` separate for rigor; the bounds derived here are on `φ_E`, and the shared-gain therapeutic window applies only if `φ_E = φ_T`. `G(I)` below is written with `φ = φ_E` for the emotional limb.

The transfer arithmetic is easily misread. Let `I` be NaV1.8 current relative to wild type, `φ` the fraction of emotional output through the channel, and `β` the exponent mapping current to output. **`G(I)` below is a phenomenological model, not an established biological transfer function.** Increased current density in an expression system need not translate proportionally into integrated neuronal firing or cholinergic output in vivo. The current-density ratio ~2.038 is used as an input to a power-law sweat output; that mapping is an assumption, not a measured biological law. With that stated,

```
G(I) = 1 + φ · (I^β − 1)
```

At `I = 1`, `G = 1`. At `I = 0` (knockout), `G = 1 − φ`, so the output reduction equals `φ`. At `I = 2.038` (the knock-in current ratio), the output ratio is `1 + φ(2.038^β − 1)`, which the mouse data fix at 1.496. That is one equation in two unknowns.

A common shortcut assumes `φ = 1`, which gives `β = 0.57` and a two-fold compression of command gain. The knockout says `φ` is 0.3375, not 1. With that value, the same equation gives `β = 1.27`, which is superlinear amplification, not compression. The acute drug data constrain `φ` from the other side. Even if A-887826 blocks the channel completely, matching the observed 69.45% reduction requires `φ_acute ≥ 0.543`; if the drug leaves 10% of current, it requires `φ_acute ≥ 0.843`. The acute channel fraction is therefore larger than the chronic knockout fraction, which means either developmental compensation in the knockout, a state-dependent component of block, or incomplete specificity of the preferential compound. A-887826 is preferential rather than completely selective, so the lower bound is model-conditional. The published data do not choose among these explanations.

What the data do give is a model-conditional bound. For `0.543 ≤ φ ≤ 1`, the exponent lies between 0.57 and 0.91 (**acute-block-constrained range**). **Separately, the chronic knockout anchor `φ_chronic = 0.3375` implies `β = 1.269`.** These are not one continuous estimate: acute block and chronic knockout have different `φ`, and drug specificity/developmental compensation remain. The point-estimate discordance is itself reported, not hidden. The `0.57–0.91` range should not be read as proof that `β=1.27` is impossible; it is outside the acute-block-constrained set, not independently measured. The two-fold compression reading is therefore not supported.

**Measurement error does not narrow this.** Propagating the published errors (current density 52 ± 7 → 106 ± 12 pA/pF; mouse sweat +48.9 ± 21.9% and +50.3 ± 18.7%; drug −70.3 ± 5.4% and −68.6 ± 4.8%, treated as SEM) gives `β = 0.56` (95% sensitivity 0.29–1.05) at `φ = 1`, `β = 0.91` (0.49–1.65) at `φ = 0.543`, and `β = 1.26` (0.71–2.27) at the chronic knockout anchor; the acute lower-bound channel fraction is `φ_min ≈ 0.54` (95% 0.41–0.67) (`beta_uncertainty.py`). The intervals overlap, so the acute–chronic discordance is itself not statistically resolved: it is a discrepancy between point estimates from different evidence classes, not a proven difference. The exponent remains unidentified.

The bound has a practical consequence for trial design. A drug that blocks half the channel reduces output by about 32.5% almost regardless of `φ`, because the 50% block and the exponent trade off against each other. A drug that blocks 90% reduces output by 61–73% across the acute-constrained range; the chronic-knockout anchor, which is a different evidence class, gives 52.7%. A partial block therefore tests whether the channel contributes at all without requiring knowledge of `φ`; a near-complete block tests how large the contribution is and pays for that with `φ` uncertainty. Table 3 gives the full envelope.

The gland side of the model has a separate molecular identity. In one pedigree, a de novo AQP5 p.A193V variant segregated with a phenotype that overrode a neuronal loss-of-function variant; the mutant channel increased water permeability in oocytes, significantly at 48 hours (p = 0.0267) and strongly at 72 hours (p < 0.0001) [2]. This is a single case and must be described as one. Its value is conceptual: NaV1.8 acts in the postganglionic neuron and AQP5 in the secretory cell, so the model's two compartments have distinct molecular handles. AQP5 and NKCC1 expression are also elevated in patient sweat-gland tissue [14]. A gain drug and a throughput drug are not the same thing, even though a static experiment cannot tell them apart (Section 2.6).

### 2.4 The common-variant search would have limited power under the proposed rare-variant architecture

The largest common-variant study of hyperhidrosis comes from the Million Veteran Program, with 622,870 participants and 3,836 cases [13]. SCN10A is not among its reported genome-wide significant loci. That absence has been read as evidence against a channelopathy. The strongest defensible conclusion is narrower: a common-SNP null does not rule out a rare-variant architecture. The MVP phenotype is electronic-health-record hyperhidrosis (PheCode 705.8, all sites) in adult veterans, not palmar-specific disease, which further limits what the null can say. The reason is a power calculation.

**Carrier-frequency check.** The original source prints "6.8% in combined controls (82/1,304)", but **82/1,304 = 6.29%**, not 6.8%. The source's combined p-values (0.0205/0.0082) are not reproducible from the main text because the in-house vs 1000-Genomes split of the 82 controls is not given; on the explicitly printed counts 6/32 vs 82/1,304, our two-sided Fisher p = 0.0155 and χ² p = 0.0050. We use **q = 6.29%** below and report the source's printed values separately. A Wilson 95% interval for 82/1,304 is 5.1–7.7%.

A common-variant scan tests whether a single genotyped single-nucleotide polymorphism (SNP) is associated with disease. To detect a rare causal variant, the SNP must be in strong linkage disequilibrium with it. The relevant quantity is r². For a rare variant at 6.29% carrier frequency, tagging by a common SNP at 20% frequency is weak unless r² is high. Indeed, with causal allele frequency ≈3.2% (the single-variant interpretation of 6.29% carriers), the maximum attainable r² against a 20% tag is ≈0.13 — below the 0.256 threshold used here — and lower still for each individual allele among the six reported variants (`audit_gwas_power.py`).

At an MVP-comparable case count, a hypothetical exome-based **burden** test has **96.0% power under homogeneous same-direction burden at OR=1.5, q=6.29%, appropriate exome data**, and 3.8% at OR 1.25; at the source-printed q = 6.8% it is 97.8%. The 96.0% figure is conditional on q = 6.29%, the carrier frequency in the 32 hereditary families, not a population frequency. At q = 3%, power falls to 38.0%; at q = 2%, 11.4%; at q = 1%, 0.8% (`gwas_power_sensitivity_results.json`). A common-SNP test at OR 3 needs r² ≥ 0.256 for 80% power. The two calculations are **not like-for-like**: a single causal variant at q = 6.29% with OR 1.5 has about 96% power, and a perfect tag (r² = 1) at the same allele frequency has the same power, but a common tag at 20% frequency is not OR-preserving. We therefore make **no OR-preserving perfect-tag claim**. **This is a prospective power calculation, not evidence that the rare-variant architecture exists in a large population.** `gwas_power_sensitivity.py` sweeps effect size, carrier frequency (q=0.005–0.188), multiple testing, **mixed effect directions** (e.g. 10% protective → effective OR→1.38 power ~0.55; 25% → OR→1.22 power ~0.016), log-OR variance, **ancestry** (effective-N 0.5→~0.36; 0.25→~0.03), and **exome availability**; headline 96.0% is q=0.0629 homogeneous.

**What the proposed burden test assumes.** The 96% figure assumes: a single odds ratio per variant; effects in the **same direction**; known variant frequencies; known functional classification; no extra multiple-testing penalty beyond genome-wide significance; **number of genes tested for gene-level threshold**; ancestry structure handled; and a dataset with **exome-level** rare-variant calls. It is not guaranteed by a large common-variant GWAS. If variants have heterogeneous effect sizes or opposite directions, burden power falls. **SKAT and SKAT-O** should be reported as sensitivity analyses: SKAT is better for heterogeneous directions, and SKAT-O combines burden and variance-component signals. A reproducible `skat_skato.R` template is included in the supplementary repository; SKAT/SKAT-O numbers cannot be computed here without exome data, and we do not claim them. We therefore soften "exactly what the model predicts" to "not inconsistent with the model; does not prove it." The observed set does not guarantee the same-direction assumption either: one of the six reported variants, p.C1288W, is a loss-of-function allele that reduced sweating in its carrier [2].

**MVP provenance.** The counts used here are the phenotype-level hyperhidrosis counts (`n=622,870; 3,836 cases`) reported by Verma and colleagues (PMID 39024449) [13]; they are not the overall MVP participant count. The phenotype is all-site, EHR-derived hyperhidrosis (PheCode 705.8), not palmar-specific; the cases are 924 African-ancestry, 2,571 European-ancestry and 341 Hispanic/Latin-American (GWAS Catalog GCST90480479), summing to 3,836. We do not claim that the same participants have exome calls. The carrier frequency `q` comes from the small hereditary-family sequencing study [2], not from MVP, and is not a population frequency. A burden test requires exome or whole-genome calls with quality control. The six reported SCN10A variants are independent rare alleles at different positions; no single common SNP tags all of them. The expected common-variant signal is weak or absent even when the rare-variant architecture is real. **The correct test is a burden or SKAT/SKAT-O analysis in an exome dataset of comparable size**, and at q = 6.29% burden is well powered under the stated assumptions. This has not been done at scale.

![Figure 3](figures/fig3_gwas.png)

**Figure 3. Limited common-SNP power vs hypothetical exome burden.** (A) Power of a common-SNP test at OR 3 by LD r² for tag frequencies 0.10, 0.20 and 0.40; shading marks r² above the ≈0.13 maximum feasible against a 20% tag for a single causal allele at 3.2% frequency. (B) Hypothetical exome burden power at an MVP-comparable case count under homogeneous same-direction effects (96% at OR 1.5); not evidence that MVP exomes of this size exist for this phenotype.

### 2.5 The palm has a measured permeability barrier plus a testable ductal hypothesis

If the gland is normal and the command is loud, a drug that reaches the gland should work. Topical anticholinergics are effective in the axilla (risk ratio 2.40 for a two-point HDSS improvement, 95% CI 2.01–2.86; 1.43 for a 50% gravimetric reduction, 1.21–1.70 [28]); palmar response is incomplete and variable despite demonstrated benefit in a subset (e.g. palmar oxybutynin responder rates of 52.8% vs 24.3% for placebo [6]). The explanation is anatomical, with a measured barrier plus a proposed mechanism.

The first barrier is the stratum corneum, the dead-cell layer that covers the skin. A survey of 301 skin samples found 47 ± 24 cell layers on the palm and sole, against 13 ± 4 on the trunk [7]. That is a 3.6-fold thickness difference, which is substantial but not sufficient on its own to explain a failure. The measured difference in drug flux is larger. In an in vitro diffusion study, glycopyrronium crossed palmar and plantar skin up to 40-fold more slowly than axillary or abdominal skin [8]. The thickness ratio explains part of the gap; the rest is partition coefficient, vehicle, and the appendageal route. The 40-fold measurement is the empirical anchor, and it is the number that matters for formulation.

The second barrier is the sweat itself. Using standard human eccrine-duct geometry (radius ≈10 µm, path length ≈1.5 mm), sweat exits at the skin surface; a recent anatomical study quantifies palmar epidermal thickness and duct density [23]. A molecule trying to enter the duct from outside must swim against that current. The ratio of outward convection to inward diffusion is the Péclet number, `Pe = vL/D`, where `v` is the flow velocity in the duct, `L` the duct length, and `D` the diffusion coefficient. At the diagnostic threshold (~0.67 mg cm⁻² min⁻¹, 40 mg/min/palm), with gland density ~370 cm⁻², `D ≈ 6×10⁻⁶ cm² s⁻¹`, and sweat density 1 g/mL, `Pe ≈ 240`. **A Péclet number much greater than one establishes that convection dominates axial diffusion under these assumptions; it does not prove inward drug transport through the duct is zero.** The duct is not necessarily a zero-flux route; it is an outward-advecting route that competes with other epidermal paths.

**Complete transport model needed.** The convective-obstruction hypothesis is not proven. A rigorous model needs boundary conditions, duct geometry, molecular partitioning, diffusion along duct walls, and competing pathways through surrounding epidermis. We therefore distinguish the **experimentally established** skin-permeability difference (glycopyrronium up to 40× slower palmar/plantar) from the **proposed** convective mechanism; they are not equally supported. **The two-regime ductal model is a testable hypothesis.**

**Dimensional derivation and sensitivity.** `Pe = vL/D`, `[v][L]/[D] = (cm/s·cm)/(cm²/s) = dimensionless`. We report `Pe ≈ 240` to one significant figure, not three. `pe_sensitivity.py` varies each assumption one at a time: duct radius 5–20 µm gives 60–961, gland density 100–600 cm⁻² gives 148–889, path length 0.5–2 mm gives 80–320, `D = 3–10 × 10⁻⁶ cm² s⁻¹` gives 144–480, and a threshold of 0.3–1.0 mg cm⁻² min⁻¹ gives 108–358. Joint uniform draws over those ranges give a 5–95% envelope of 26–926, and `Pe > 1` in every draw at the diagnostic threshold. The exact value is unknown, but the qualitative conclusion - convection dominates axial diffusion at diagnostic sweat rates - is robust across the whole plausible range. The crossover lies between 0.0007 and 0.021 mg cm⁻² min⁻¹ (5–95%). These remain order-of-magnitude results, not precise measurements.

The crossover, where diffusion and convection are equal, occurs at a sweat rate of about 0.0028 mg per cm² per minute, which is roughly 240 times below the diagnostic threshold. In practical terms, the proposed usable ductal shunt is greater at quiescence; at rest, the open duct is predicted to provide a route: effective permeability ~4.7 × 10⁻⁸ cm/s, 5–46× an assumed passive permeability of 10⁻⁹–10⁻⁸ cm/s. This is the proposed two-regime law. During secretion convection is predicted to reduce inward delivery; at quiescence shunt is predicted open. Not proven; part of E53.

**The law makes two hypotheses to test without a new drug, not consequences proven by measured permeability.** A topical anticholinergic at quiescence might outperform pre-flare. Duct plugging with aluminium before anticholinergic might reduce delivery if ductal shunt contributes; not proven. `P6–P7`, unrun.

Iontophoresis, which drives charged drug through the skin with an electric current, is a partial way around the barrier. A standard session passes 0.19–0.25 mmol of charge (15–20 mA for 20 minutes). At transport numbers between 10⁻³ and 0.3, Faraday's law gives 0.06–24 mg of a permanent cation delivered locally (**charge-based local-delivery bound**), not equivalent to a 1–2 mg oral systemic dose; **not a fitted curve and not proof of efficacy**; efficacy is empirical; possible delivery rationale only.

![Figure 4](figures/fig4_delivery.png)

**Figure 4. Measured permeability barrier + testable ductal hypothesis.** (A) Palmar and plantar stratum corneum is about 3.6 times thicker than trunk skin. (B) The ductal Péclet number, the ratio of outward sweat flow to inward diffusion, exceeds 1 above a sweat rate of about 0.003 mg cm⁻² min⁻¹. At the diagnostic threshold it is ~240. This is order-of-magnitude convective obstruction, a testable hypothesis, not proof of zero inward drug transport.

### 2.6 An off-switch specification, and why the static window is narrow

The therapeutic question is usually posed as "does the drug work?" That is the wrong question for a chronic, dose-titrated condition. The right question is "what must the drug do, and at what cost?" We therefore treat the specification as a design target, chosen before fitting any drug effect, not as a post hoc description of one. It applies to any therapy that targets the shared-gain node; if the thermal abnormality is entirely in the thermal drive, this window does not apply, and the thermal arm of the experiment in Section 2.8 is what distinguishes the two cases.

The specification has five axes (Table 4). Two are quantitative and set the core problem. Depth: stress-evoked output must fall to 2.0 times the normal control mean or less, which is ≈72% reduction from the untreated PPH baseline. **Thermal floor (surrogate thermal-output floor):** thermally evoked **palmar** output must stay at or above 0.75× normal; `F=0.75` is **chosen**, and **palmar sweat rate is not whole-body thermoregulatory capacity**. A 25% reduction in palmar output does not establish 25% reduction in thermoregulatory capacity; relationship must be validated physiologically. Speed, reversibility and safety are trial endpoints rather than model quantities.

The criteria are absolute, not fractional, and that is the key correction. Because the two drives start at different distances above normal (7.06 and 3.70 times), an equal *fractional* block is not an equal clinical effect. A criterion of a 50% reduction from baseline is too weak: it still leaves 3.53 times normal stress output, which is clinically hyperhidrotic. The absolute criterion is the correction.

Under a static block that multiplies the shared gain by `(1 − f)`, both drives fall by the same fraction, and the two criteria become two linear inequalities. **Crucially, the numeric window below is conditional on the measurement-layer assumption that sweat-output ratios match the SSNA ratios** (`R_s^sweat = 7.06`, `R_t^sweat = 3.70`) and on `t = 1`; because Section 2.2 does not prove that, the window is model-derived, not established. `window_sensitivity.py` quantifies relaxing it: if sweat ratios are smaller (e.g. 4×/2.5× or 3×/3×) the window can be wider (0.20 or 0.42), not merely absent; `a` and `ρ` are swept. If sweat ratios differ, recompute; E58 measures sweat directly.

```
depth:  7.056 (1 − f) ≤ 2.00   →   f ≥ 0.717
floor:  3.704 (1 − f) ≥ 0.75   →   f ≤ 0.798
```

The point-estimate window is `f = 0.717–0.798`, about 8.1 percentage points wide. Below the window the patient is still hyperhidrotic; above it the model violates its pre-chosen thermal-output floor. This is a model-derived therapeutic result, not an empirical clinical constraint, and it is uncomfortable: a drug that acts on the shared gain has very little room between "not enough" and "too much."

That 8.1-point figure is not a confidence statement. Both ratios are uncertain, and the printed ± convention is unstated. Propagating the raw group means through the ratio and window arithmetic (`window_psa.py`) gives a non-empty window in 84.3% of draws under the SD reading and 66.1% under the SEM reading; the 95% width interval includes zero in both cases. At a stricter depth target of 1.5× normal, the probability falls to 56.2% (SD) and 52.2% (SEM). The dominant uncertainty is the stress ratio, not the thermal ratio: fixing `R_s` at its point estimate raises P(window) to 96.4% (SD) and 78.9% (SEM), whereas fixing `R_t` leaves 88.9% and 69.8%. The window is therefore conditional on the point estimates and the chosen thresholds; it can close (supplementary note 87).

A command-specific block has a wider window (0.717–1.00), because it does not touch the thermal limb. But thermal output then stays at 3.70 times normal, which is itself abnormal, and the cost is central: blockade of the emotional command pathway carries sedation, orthostasis, and the other liabilities of central autonomic drugs. The wide window is bought with a different currency.

**Use-dependence is conditional.** If a blocker had conventional use-dependence (more block during stress bursts than thermal tone), let stress block `f_s = ρ·f_t`, `ρ > 1`. Then lower bound `f_min = (1 − 2/7.056)/ρ`, and **upper bound `f_max = min(1 − 0.75/3.704, 1/ρ) = min(0.798, 1/ρ)` because `f_s ≤ 1`.** `window = max(0, f_max − f_min)`. At `ρ = 1.5`, `f_max = 0.667`, thermal-block window **0.478–0.667 (18.9 points; stress block 0.72–1.00)**; at `ρ = 2`, `f_max = 0.500`, **0.358–0.500 (14.2 points)**. Use-dependence widens but is **bounded**; advantage is smaller. **`ρ` is not measured; the mechanism generating selectivity is undemonstrated; `a` (channel→gain) assumed=1 and swept.** An earlier Monte Carlo that assumed ratio SDs of 1.5 and 0.9 gave P(window) ≈ 0.98; those SDs are much narrower than the Fieller intervals imply. The direct propagation above is the appropriate uncertainty statement.

There is a catch, and it is formal. A static experiment cannot distinguish a gain block from a gland-throughput block at all. Both appear in the output only as a multiplier, and the transformation `(K, G) → (λK, G/λ)` leaves every steady-state output unchanged. A drug that halves the gain and a drug that halves the gland's capacity produce identical dose–response curves. Separating them requires a dynamic perturbation: a change in the Hill operating point, a change in stimulation frequency, or a direct measurement of periglandular acetylcholine. This is why a use-dependent claim must be tested with a dynamic dose–response experiment, not inferred from a static one.

**Suzetrigine is not evidence for proposed stress-selectivity.** Suzetrigine is a potent human NaV1.8 inhibitor (use-dependent IC50 0.27 nM) [10], but it shows reverse use-dependence: inhibition is relieved by repetitive depolarization, so its IC50 does not establish preferential block during stress bursts [10]. Species potency differs by about 1,300-fold between assays [11,12], and no human sudomotor data exist. It is a useful pharmacological probe of channel necessity, not evidence for a conventional stress-selective `ρ > 1` mechanism; that mechanism needs a direct stress-versus-thermal block measurement.

![Figure 5](figures/fig5_therapeutic.png)

**Figure 5. The therapeutic window and its uncertainty.** (A) Stress and thermal output as a function of fractional block of the shared gain. The depth target (2× normal) and the thermal floor (0.75× normal surrogate output floor, not proven whole-body thermoregulation) define a point-estimate window, not an empirical clinical constraint. (B) The window with conventional use-dependence (`f_s=ρ·f_t`, `f_max=min(0.798,1/ρ)`): **18.9 points at ρ=1.5, 14.2 at ρ=2**; bounded. (C) Probability that a non-empty window exists when the raw group means are propagated through the ratios, as a function of the depth target; the window can close, and the probability is lower under the SEM reading.

### 2.7 Competing mechanisms

The paper's identity is not "NaV1.8 causes all PPH"; it is "compare the shared-gain hypothesis against competitors and let experiments separate them." Five models:

| Model | Abnormality | Static prediction | Current status | Distinguisher |
|---|---|---|---|---|
| M1 emotional-command-only | `C = c`, `T = g = 1`, `K = 1` | stress↑, thermal normal | **rejected** by the thermal contrast (3.70×, CI excludes 1.0 under both readings); independent palmar studies support the direction | thermal contrast |
| M2 thermal-drive-only | `T = t`, `C = g = 1`, `K = 1` | thermal↑, stress normal | **conditional**: stress CI includes 1 only under the SEM reading; excluded (3.91–12.31) under SD | stress contrast |
| M3 shared gain | `G_n` shared neural; `G_s=g_nλ`, `g_out=K G_s`; `C/T` normal or altered | neural `R=c·g_n`; sweat `R=c·g_out` | **consistent, not identified** (rank-2 observational) | drug perturbation + genotype |
| M4 combined neuronal + glandular | `G` and `K` both altered | same static products | **consistent, statically indistinguishable from M3** | K-blocking drug + neural measurement |
| M5 NaV1.8-specific | carrier vs non-carrier drug response | genotype × drug interaction | **untested in humans** | E58 carrier stratum |

`model_comparison.py` shows M1 cannot fit thermal, M2 cannot fit stress, M3 fits both products but is rank-2, M4 is statically indistinguishable from M3, and M4 separates only with known blocking on both G and K. `model_selection.py` adds **AIC/BIC**, **nested likelihood-ratio testing** (M1-in-M3, M3-in-M4), a note on **Bayesian model comparison** for probabilistic formulations, and which observations discriminate; fitting existing data is not enough. Read as model comparisons, the JZS factors in Section 2.2 favour a thermal abnormality (M2 or M3) over M1 at 46.6 under the SD reading (2.33 under SEM), and a stress abnormality (M1 or M3) over M2 at 11.2 (1.23); M3 is the only entry consistent with both, and its evidence over M2 is the weaker of the two. **Unified M5** (`unified_model.py`) formalizes central→sympathetic→neuroeffector→glandular layers, allows neuronal+glandular coexistence, reduces to M1–M4, and keeps NaV1.8 as one entry point, not a universal explanation. The 2026 SCN10A study establishes a **genetically defined subset**, not a universal PPH mechanism; its own discussion recognizes neuronal and gland-intrinsic disease. **We embrace that heterogeneity**: M3 is a shared-gain hypothesis for the core, M4 is allowed, and combined neuronal+glandular mechanisms are not excluded. We do not claim one shared-gain mechanism explains the entire condition. Table 5 lists the predictions and their falsifiers; Table 6 maps the design axes to what each can and cannot identify.

### 2.8 An experiment that could separate the mechanisms

Under a normal thermal drive and with **effective in-vivo drug block `r` in relevant neurons independently estimated**, the model has four unknowns: the command excess `c`, the **composite output gain `g_out = K·g_s = K·g_n·λ`**, the channel fraction `φ`, and the transfer exponent `β`. Observational contrasts identify only two combinations. A drug trial adds a causal perturbation, and a genotype stratum separates `φ`. Table 6 lists the cells and endpoints. If `t` is not fixed at 1, a graded thermal challenge or independent thermal-drive measurement is required. `g_out`, not `K`, `g_s`, `g_n`, `λ` separately, is the identifiable output-level gain; `K=1` is not required for rank-4; `λ` is absorbed into `g_out`.

Each axis does one job. Stress versus thermal **distinguishes a stress-specific pattern from one affecting both challenge conditions** (M1 vs M3); it does **not** separate shared gain from an abnormal thermal drive without additional assumptions. Drug versus placebo turns correlation into causation and measures block. Carrier versus non-carrier **alone is not enough**: the six SCN10A cases are independent rare alleles at different positions with different effects, and `I_c = 2.038` is the **p.R14L expression-system current density**, not a value shared by every carrier. The carrier stratum should therefore be restricted to p.R14L for that input, or the variants should be functionally classified with the grouping justified; otherwise there is no common `φ`. Variant-specific `I_E`, `I_T`, `r`, `φ_E`, `φ_T` and, for M4, `K` would be required.

Feasibility in humans is narrower than the algebra. p.R14L was one of six variants, each seen in a single proband among 32 therapy-refractory hereditary families [2], so an unselected PPH clinic may yield very few p.R14L carriers; and no current human assay measures drug block `r` inside postganglionic sudomotor neurons. The rank-4 statement below is therefore conditional on inputs that are not yet measurable in humans, and the protocol's carrier stratum is directional rather than powered for independent significance (file 79).

A design calculation compares the candidate designs (`design_eig.py`; note 87). Under a Laplace approximation with stated priors, the observational contrasts leave the channel fraction and exponent at their priors; the lean 2×2 drug design (stress/thermal × drug/placebo in carriers) sharpens the command excess and the output gain but cannot identify `φ` and `β` separately. Adding the genotype arm with six p.R14L carriers raises total information by only 0.15 nats, yet it halves the posterior standard deviations of `φ` (0.26 → 0.12) and `β` (0.34 → 0.16); with twelve carriers the increment is 0.87 nats. The carrier count, not the design, is the binding constraint. The genotype arm should therefore be run only if carriers can be recruited, and should not be powered for independent significance; if they cannot, the lean 2×2 design still tests the output-level shared-gain effect, at the cost of not identifying the channel fraction.

![Figure 6](figures/fig6_design.png)

**Figure 6. The experiment and its information value.** (A) The 2×2×2 design: challenge (stress/thermal) × drug (placebo/active) × genotype (carrier/non-carrier), with the parameter each axis informs. (B) Expected information gain (nats, Laplace approximation) for the observational contrasts, the lean 2×2 design, and the full 2×2×2 design at 6, 12 and 30 carriers. The genotype arm is the only one that identifies φ and β separately, but at realistic carrier counts its total-information increment is small.

**Formal observation model.** Separate limbs:
```
ΔS_s = K·g_s·C·u_s·(1 + φ_E·(I_E^β − 1))
ΔS_t = K·g_s·T·u_t·(1 + φ_T·(I_T^β − 1))
```
`g_s = g_n·λ`, `g_out = K·g_s = K·g_n·λ`; `λ` and `K` are absorbed into `g_out`. A non-carrier has no channel factor; under drug `I → rI`; `t = 1`. The expression reduces to a single shared multiplier only when `φ_E = φ_T = φ`, `I_E = I_T = I_c` and `r` is shared; `φ_E = φ_T` is **untested**. The transformation `(K, g_s) → (aK, g_s/a)` leaves output unchanged. The observables are stress/thermal × drug/placebo × genotype. Under `t = 1`, known `r`, known `I_c` and `φ_E = φ_T`, the **structural rank is 4 for (`c`, `g_out`, `φ`, `β`)**. Without `t = 1` the rank is 4 of 5; without genotype it is 3; without known `r` there is an extra parameter; if `φ_E ≠ φ_T` there is an extra parameter and no rank-4 result. Separating `K` from `g_s` needs a K-blocking drug plus a neural measurement. In the scripts `g` means `g_out` (`e58_identifiability.py`).

**A synthetic recovery test gives parameter errors of roughly 0.03–0.34 under the stated noise; this is a design check, not evidence of practical identifiability in humans (`e58_identifiability.py`).**

**Three levels. Structural identifiability** (unique math); **practical identifiability** (precision/noise/covariance/missing/strata); **biological validity** (real compartments/assumptions). Full rank does not imply practical precision or true model. **Structural identifiability ≠ biological identifiability.** The rank-4 result is **structural**, conditional on `t=1`, known `r`, known `I_c`, `φ_E=φ_T`, `K`-scaling composite, model form. **I_c=2.038 is from expression-system current density, not measured human postganglionic sudomotor current.** **r measured in plasma or accessible surrogate is not automatically effective block in relevant human neurons.** `r` must be **validated in-vivo** in relevant neurons; `I_c` likewise. Specify whether perturbation estimates block **in relevant neurons** vs **plasma exposure** vs **accessible-surrogate channel inhibition**; not interchangeable. Biological inputs can invalidate structural result.

**Practical power.** `e58_power.py` gives exact noncentral-t numbers for the paired primary endpoint. At n = 30, 80% power requires a standardised effect of 0.529; 10% missing (n = 27) raises that to 0.560 and 20% to 0.597. The detectable effect depends on the within-subject correlation: at n = 30 it is 0.75 if ρ = 0, 0.63 at ρ = 0.3, 0.53 at ρ = 0.5 and 0.41 at ρ = 0.7. For the genotype interaction with 30 non-carriers, the minimum detectable carrier–non-carrier difference is 1.29 SD with 6 carriers, 0.98 with 12, 0.83 with 20 and 0.74 with 30; at a 0.7-SD difference power is 0.33, 0.52, 0.66 and 0.76. A binary responder endpoint matching the oxybutynin trial (52.8% vs 24.3%) needs about 45 per group, so the continuous gravimetric endpoint is the better primary. Under a log-normal simulation calibrated to the same 0.53 raw effect, the raw t-test has 0.84 power and the log-scale test 0.90, close to the normal-theory 0.80. These are practical-identifiability numbers under stated noise, not biological validation, and the full analysis plan still governs.

The primary endpoint should be stress-evoked palmar sweat rate measured by gravimetry, with a blinded reader and a standardised mental-stress challenge. The key secondary endpoint is thermal-evoked sweat rate in the same session, because the thermal arm is both the selectivity test and the safety signal. A trial that measures only the stress arm cannot distinguish a shared-gain drug from a command drug, and cannot detect the failure mode the model predicts.

Two delivery experiments should precede the main trial because they are cheaper and test an independent premise. E53a should randomise the same topical anticholinergic to quiescence or to a pre-flare application and measure sweat by gravimetry. E53b should randomise aluminium pre-treatment versus no plugging before the anticholinergic. An organotypic three-dimensional sweat-gland model [16] can screen gland-level mechanisms, but it cannot substitute for palmar skin in either experiment.

If conventional use-dependence holds (`f_s=ρ f_t`, `ρ>1`), stress should fall more; suzetrigine reverse not evidence. If command-specific, thermal unchanged. Each pattern maps to a parameter set + falsifier. **Shared-gain physiology is falsified only by physiological tests (e.g. P1), not SCN10A-null** (predictions and falsifiers in Table 5). SCN10A-burden-null challenges P2/P8. NaV1.8-no-effect tests channel only with target engagement + adequate exposure.

The experiment is not funded. The paper therefore presents the specification and the predictions, not the result. That is the honest position: the model makes a falsifiable prediction that a staged programme could test.

## 3. Discussion

Three things change if this analysis is right.

First, PPH should stop being described as a pure command disorder. The founding study reports an abnormal thermal response in the same patients, and the thermal contrast is the one that excludes 1.0 under both readings of the printed ±, whereas the mental contrast does not. A model that places the lesion exclusively in the emotional command is difficult to sustain. The correct statement is that there is an elevated thermal tibial SSNA response in palmoplantar hyperhidrosis, that the emotional command may also be abnormal, and that the split between thermal drive and final-path gain is not identified by existing data. The SCN10A channelopathy makes the shared gain a concrete hypothesis, not the only possibility.

Second, the common-variant null at SCN10A should stop being read as evidence against a channelopathy. At the observed carrier frequency, a burden test has 96% power at an odds ratio of 1.5, while a common-variant scan needs r² ≥ 0.26 at OR 3; the two calculations are not like-for-like, and a perfect tag at OR 1.5 is not OR-preserving, so no perfect-tag claim is made. **The null is compatible with a rare-variant architecture under the stated assumptions; a power calculation cannot retrospectively prove the true variant architecture.** The right response is a burden or SKAT/SKAT-O analysis in exomes, not abandonment.

Third, drugs should be judged against an absolute specification, and the thermal arm should be measured. A static shared-gain block has a point-estimate window of about eight points, and that window can close under ratio uncertainty (Section 2.6); a conventional use-dependent block can widen it, bounded (`f_max=min(0.798,1/ρ)`): 18.9 points at ρ=1.5 and 14.2 at ρ=2, maximum total width ~22.6 near ρ=1.25; `ρ` undemonstrated. The specification explains why a "50% reduction" target is too weak: it leaves the patient at 3.5 times normal output and calls that success.

The analysis is deliberately conservative. Where a claim depended on an assumption, the assumption is stated in the same paragraph; where the data could not choose between alternatives, the paper says so. That is not a weakness of the method; it is the method.

**Box. What this paper is not.** It is not a cure, a universal mechanism, or a validated target. It does not prove that the thermal drive is abnormal; it shows that the thermal response is abnormal, and that drive cannot be separated from gain without the experiment. It does not predict an individual patient's sweat rate, establish chronic safety, identify the command-gain split, or exclude the gland as a second lesion. And it is not a substitute for the experiment.

**Compatible, not uniquely explanatory.** The model is compatible with anomalies a strict command-only account cannot explain: thermal abnormality; common-variant null; incomplete palmar topical response; a conditional window that can close. It does **not** uniquely explain them. The gland remains a live second lesion: the AQP5 case shows that a gland-level variant can override a neuronal one, and the PAI-1/CHRNA1 axis implicates the secretory cell independently [15]. Gland-level biology also includes nicotinic and potassium-dependent pathways [24], PACAP-driven secretion [25], temperature-sensitive TRPV4 [26], and store-operated calcium entry through ORAI1, whose loss-of-function causes anhidrotic ectodermal dysplasia [27]. The anxiety literature supplies many risk loci [21], but it does not identify which are upstream commands and which are downstream responses. The model is a framework for separating those roles, not an exhaustive list of mechanisms.

The wider implication is methodological. Many disorders are described as "central drive" disorders on the strength of one stimulation paradigm. The same arithmetic may apply to them: two contrasts, three unknowns, and a decomposition that is only as good as the assumption used to close it. The fix is not a better narrative. It is a perturbation design with enough axes to identify the parameters, and a specification written before the data arrive.

For clinical practice, four implications follow. Trials of shared-gain drugs should measure thermal as well as stress-evoked sweating, because a stress-only trial cannot detect the failure mode the model predicts. The common-variant null at SCN10A should not be read as evidence against the channel; the informative test is an exome burden or SKAT analysis. A "50% reduction" should not be accepted as success, because it leaves the patient at 3.5 times normal output. And the timing question - quiescence versus pre-flare application of a topical - is cheap to test and currently untested.

## 4. Limitations

This is a computational paper. No new wet-lab data were generated, no patient was studied, and no drug was administered. Every quantitative claim is either quoted from a published source or computed from published inputs by a script in the repository. The claim ledger records the status of each one.

The founding study has five subjects per group, measures sympathetic nerve traffic rather than sweat, records the sole rather than the palm, and its mental-arithmetic signal includes a vasoconstrictor component. The thermal ratio is less directly confounded than the mental-arithmetic vasoconstrictor component, but it is not proven pure sudomotor, and the quantitative ratio is still a single study. Independent palmar studies support the direction but not the magnitude (Section 2.1; supplementary note 86). It challenges a command-only explanation; it does not distinguish an elevated thermal drive from an elevated final-path gain. The 7.06-fold stress ratio should never be quoted without its confidence interval (0.72–39.4 if the printed ± is SEM; 3.91–12.3 if it is SD).

The mouse data are mouse data. The knock-in recapitulates the human variant and the drug response is convincing, but the assay is stress-evoked and the exact wild-type response to A-887826 is not reported in the main text. The human IC50 and the mouse IC50 come from different preparations, so the 1,296-fold species gap is partly assay. The exposure multiples are free-plasma bounds, not periglandular concentrations.

The power calculations assume a single odds ratio and the family-derived carrier frequency q = 6.29%; at q = 1–3% the 96% figure falls to 0.8–38%. They are design calculations, not tests of the actual genetic architecture. A burden test could still be null if the variants are more heterogeneous in effect than the current data suggest.

The model adds the two drives before the shared gain. That is an assumption, not a measurement; if part of the gain is private to one pathway, the arithmetic changes and the experiment must estimate the interaction rather than assume a common multiplier.

The static window is a point estimate. Propagating the ratio uncertainty can close it (Section 2.6), and the probability depends on the depth and floor choices. The window should be read as a conditional design target, not a guarantee that an admissible dose exists.

Finally, the specification's depth and floor are clinical judgments, not measurements. A different floor (say, 0.6 instead of 0.75 times normal) would widen the window; a different depth target would shift it. The paper states the criteria so that they can be argued with, which is the point of writing them down.

## 5. Methods

### 5.1 Sources and verification

Every source was retrieved from PubMed or the publisher and checked against the primary record (full text where accessible; otherwise the PubMed abstract). Numerical values were copied verbatim into the analysis scripts; where a value was recomputed (for example, the Fisher test for SCN10A carrier enrichment), the raw counts and the test are reported. For Iwase 1997 only the abstract was available through E-utilities; the fragments quoted in Section 2.1 are from that abstract. No citation was accepted from a secondary source. The thermal evidence map (supplementary note 86) used five PubMed queries run on 2026-12-12, retrieved 965 unique records, and screened titles and abstracts against stated inclusion criteria; the search records are included in the repository.

### 5.2 Model and identifiability

The steady-state model is `ΔS = K·G_s·(C·u_s + T·u_t)` on stimulus-evoked increments in the two-drive form, with each term normalised to 1 in the matched control; the neural layer and neuroeffector `λ` are in Section 2.2. The identifiability propositions are proved in the formal spine (accompanying document) and summarised here. The decomposition assumes `t = 1`; the sensitivity to `t` is reported in Section 2.2. The model also assumes that the two drives add before the shared gain; that assumption is stated in the Limitations. The gland transfer is a Hill function `H(x) = x^n/(1 + x^n)` with half-maximal drive at `x = 1`; the linearised static window treats a gain block as a multiplier on output and therefore does not depend on `n`, but if a block instead acts before this saturating transfer, fractional output changes depend on the operating point and `n`, and the window must be recomputed (see corrected Corollary 8.1 in the formal spine). The ductal calculation uses radius 10 µm, path length 1.5 mm, gland density 370 glands cm⁻², diffusion coefficient 6 × 10⁻⁶ cm² s⁻¹, and sweat density 1 g mL⁻¹; it is an order-of-magnitude bound, with the measured 40-fold flux difference as the empirical anchor.

### 5.3 Statistics

Ratios of independent means are reported with Fieller 95% confidence intervals. Window uncertainty is described in Section 2.6, implemented in `window_psa.py`, and set out in supplementary note 87; the Bayes factors for the two contrasts are two-sample JZS default-test Bayes factors with a Cauchy prior (r = 0.707; r = 1.0 sensitivity), implemented in `model_evidence.py`. **Fieller:** `s` is standard error of mean; `A = b² − z²s_b²`, `B = −2ab`, `C = a² − z²s_a²`, roots `[−B ± √(B²−4AC)]/(2A)`, requiring `A > 0`. `±` type not stated; **two-way sensitivity**; if printed SD, `s=±/√n`; if printed SEM, `s=±`. Log-normal sensitivity. `c=R_s/R_t`; same small groups; raw covariance unknown; `c` CI conditional on explicit covariance; independent marginals used here; point `c=1.91`. The decomposition's uncertainty was propagated by a 200,000-draw bootstrap that carries the printed `±` through both ratios **as sensitivity** (treating printed `±` as SEM; if printed `±` is SD the intervals narrow by √5); under `t=1`, `g_n = R_t`, so its CI equals Fieller for `R_t`, not an independent bootstrap. **Power** uses the standard 1-df log-odds test at genome-wide significance (5 × 10⁻⁸): `p_case = p_ctrl·OR/(1−p_ctrl+p_ctrl·OR)`, `var = 1/(n_case·p_case·(1−p_case)) + 1/(n_ctrl·p_ctrl·(1−p_ctrl))`, `λ = β²/var`, `power = Φ(√λ − z)`. **Burden** is a 1-df score test; **SKAT/SKAT-O** sensitivity in `skat_skato.R`. **Multiple testing** genome-wide. **Péclet** `Pe = vL/D`.

### 5.4 Reproducibility

Core computations are in `pipeline/phase3/`, and each produces a JSON and, where applicable, a figure. The mapping is: `phase3_transfer.py` (exponent identifiability), `beta_uncertainty.py` (measurement error on the exponent), `phase3_decomposition.py` (two-drive decomposition), `phase3_gwas_power.py` and `gwas_power_sensitivity.py` (burden and common-SNP power, including q = 0.5–18.8%), `audit_gwas_power.py` (single-variant vs tag vs burden), `phase3_therapeutic.py` and `window_psa.py` (point-estimate window and its uncertainty), `make_fig5_window.py` (Figure 5), `model_evidence.py` (Bayes factors for the two contrasts), `thermal_review_search.py` and `thermal_review_candidates.py` (supplementary evidence map 86), `pe_sensitivity.py` (ductal Péclet sensitivity), `e58_power.py` (practical power of the proposed experiment), `e58_identifiability.py` (design rank and synthetic recovery), `audit_manuscript_consistency.py` (cross-section number audit), `phase3_pk.py` (exposure multiples), and `make_paper_figures.py` (figures 1–4). The claim ledger is `83-claim-ledger.md`; the formal spine is `82-formal-spine.md`. The supplementary repository contains the code, outputs and figures; its URL is https://github.com/voidsidd/hyperhidrosis-research and its archival DOI will be added at submission.

## 6. Data and code availability

All data are published values or publicly available databases. The supplementary repository (https://github.com/voidsidd/hyperhidrosis-research) contains the analysis code, the JSON outputs, the six main-text figures, the formal spine and the claim ledger.

## 7. Funding and competing interests

This work received no external funding. The author declares no competing interests. The experiment described in Section 2.8 is unfunded. Author contributions: the sole author designed the study, performed the computations, verified the sources and wrote the manuscript. Ethics approval: not applicable (no human or animal subjects and no new data; all inputs are published).

## References

1. Iwase S, Ikeda T, Kitazawa H, Hakusui S, Sugenoya J, Mano T. Altered response in cutaneous sympathetic outflow to mental and thermal stimuli in primary palmoplantar hyperhidrosis. *J Auton Nerv Syst.* 1997;64(2–3):65–73 doi:10.1016/s0165-1838(97)00014-3. PMID 9203126.
2. Yamauchi S, Vander Cruyssen J, Cervellera M, et al. A neurocutaneous NaV1.8 channelopathy underlies a genetic subtype of primary idiopathic hyperhidrosis. *Sci Adv.* 2026;12(29):eaed3221 doi:10.1126/sciadv.aed3221. PMID 42467787.
3. Lai FC, Tu YR, Li YP, et al. Nation wide epidemiological survey of primary palmar hyperhidrosis in the People's Republic of China. *Clin Auton Res.* 2015;25(2):105–108 doi:10.1007/s10286-014-0259-5. PMID 25381140.
4. Li X, Chen R, Tu YR, et al. Epidemiological survey of primary palmar hyperhidrosis in adolescents. *Chin Med J (Engl).* 2007;120(24):2215–2217. PMID 18167205.
5. Delgado LM, D'Ambrosio PD, da Nobrega Oliveira REN, et al. T2-sparing vs T2-including sympathectomy for hyperhidrosis: a meta-analysis on compensatory sweating. *J Cardiothorac Surg.* 2026;21(1) doi:10.1186/s13019-026-04464-4. PMID 42351253.
6. Fujimoto T, Terahara T, Okawa K, et al. A novel lotion formulation of 20% oxybutynin hydrochloride for the treatment of primary palmar hyperhidrosis: a randomized, placebo-controlled, double-blind, phase III study. *J Am Acad Dermatol.* 2023;89(1):62–69 doi:10.1016/j.jaad.2023.03.025. PMID 36990320.
7. Ya-Xian Z, Suetake T, Tagami H. Number of cell layers of the stratum corneum in normal skin — relationship to the anatomical location on the body, age, sex and physical parameters. *Arch Dermatol Res.* 1999;291(10):555–559 doi:10.1007/s004030050453. PMID 10552214.
8. Caserta F, Lenn J, Hofland H, et al. Variables affecting delivery of glycopyrronium tosylate through human skin in vitro. *J Drugs Dermatol.* 2020;19(11):1080–1085 doi:10.36849/JDD.2020.5062. PMID 33196749.
9. Bovell DL, MacDonald A, Meyer BA, et al. The secretory clear cell of the eccrine sweat gland as the probable source of excess sweat production in hyperhidrosis. *Exp Dermatol.* 2011;20(12):1017–1020 doi:10.1111/j.1600-0625.2011.01361.x. PMID 21995840.
10. Vaelli P, Fujita A, Jo S, et al. State-dependent inhibition of NaV1.8 sodium channels by VX-150 and VX-548. *Mol Pharmacol.* 2024;106(6):298–308 doi:10.1124/molpharm.124.000944. PMID 39322410.
11. Ali MY, Antunes FTT, Huang S, et al. Pharmacological inhibition of NaV1.8 by suzetrigine reveals potent analgesic potential without tolerance development in mice. *Mol Brain.* 2025;18(1):86 doi:10.1186/s13041-025-01253-3. PMID 41233910.
12. Stewart RG, Osorno T, Fujita A, et al. Modulation of human dorsal root ganglion neuron firing by the NaV1.8 inhibitor suzetrigine. *Proc Natl Acad Sci U S A.* 2025;122(22):e2503570122 doi:10.1073/pnas.2503570122. PMID 40424150.
13. Verma A, Huffman JE, Rodriguez A, et al. Diversity and scale: genetic architecture of 2068 traits in the VA Million Veteran Program. *Science.* 2024;385(6706):eadj1182 doi:10.1126/science.adj1182. PMID 39024449.
14. Lin J, Lin M, Du Q, et al. Involvement of aquaporin 5 and Na-K-2Cl cotransporter 1 in the pathogenesis of primary focal hyperhidrosis: evidence from the primary sweat gland cell culture. *Am J Physiol Cell Physiol.* 2024;326(1):C206–C213 doi:10.1152/ajpcell.00274.2023. PMID 38047298.
15. Zheng RJ, Lin NL, Zhang ML, et al. PAI1 regulating CHRNA1 contributes to primary focal hyperhidrosis: clinical and experimental studies. *Mol Ther Nucleic Acids.* 2025;36(2):102566 doi:10.1016/j.omtn.2025.102566. PMID 40503176.
16. Klaka P, Grüdl S, Banowski B, et al. A novel organotypic 3D sweat gland model with physiological functionality. *PLoS One.* 2017;12(8):e0182752 doi:10.1371/journal.pone.0182752. PMID 28796813.
17. Asahina M, Poudel A, Hirano S, et al. Sweating on the palm and sole: physiological and clinical relevance. *Clin Auton Res.* 2015;25(3):153–159 doi:10.1007/s10286-015-0282-1. PMID 25894655.
18. Farrell MJ, Trevaks D, Taylor NA, et al. Regional brain responses associated with thermogenic and psychogenic sweating events in humans. *J Neurophysiol.* 2015;114(5):2578–2587 doi:10.1152/jn.00601.2015. PMID 26289468.
19. Walling HW. Clinical differentiation of primary from secondary hyperhidrosis. *J Am Acad Dermatol.* 2011;64(4):690–695 doi:10.1016/j.jaad.2010.03.013. PMID 21334095.
20. Hirakawa N, Higashimoto I, Takamori A, et al. The impact of endoscopic thoracic sympathectomy on sudomotor function in patients with palmar hyperhidrosis. *Clin Auton Res.* 2021;31(2):225–230 doi:10.1007/s10286-020-00685-2. PMID 32342237.
21. Friligkou E, Løkhammer S, Cabrera-Mendoza B, et al. Gene discovery and biological insights into anxiety disorders from a large-scale multi-ancestry genome-wide association study. *Nat Genet.* 2024;56(10):2036–2045 doi:10.1038/s41588-024-01908-2. PMID 39294497.
22. Amano T, Yasuda S, Yokoyama S, et al. Biological maturation and sex differences of cholinergic sweating in prepubertal children to young adults. *Ann N Y Acad Sci.* 2025;1547(1):183–191 doi:10.1111/nyas.15331. PMID 40233267.
23. Jones E, Mughal HN, Moscalu R, et al. Quantification of palmar and digital epidermal thickness and sweat duct density. *Clin Anat.* 2025 doi:10.1002/ca.24292. PMID 40464477.
24. Fujii N, Louie JC, McNeely BD, et al. Mechanisms of nicotine-induced cutaneous vasodilation and sweating in young adults: roles for K(Ca), K(ATP), and K(V) channels, nitric oxide, and prostanoids. *Appl Physiol Nutr Metab.* 2017;42(5):470–478 doi:10.1139/apnm-2016-0615. PMID 28177721.
25. Sasaki S, Watanabe J, Ohtaki H, et al. Pituitary adenylate cyclase-activating polypeptide promotes eccrine gland sweat secretion. *Br J Dermatol.* 2017;176(2):413–422 doi:10.1111/bjd.14885. PMID 27453364.
26. Kashio M, Derouiche S, Yoshimoto RU, et al. Involvement of TRPV4 in temperature-dependent perspiration in mice. *eLife.* 2024;13 doi:10.7554/eLife.92993. PMID 38963781.
27. Lian J, Cuk M, Kahlfuss S, et al. ORAI1 mutations abolishing store-operated Ca²⁺ entry cause anhidrotic ectodermal dysplasia with immunodeficiency. *J Allergy Clin Immunol.* 2018;142(4):1297–1310.e11 doi:10.1016/j.jaci.2017.10.031. PMID 29155098.
28. Kim J, Han N, Koo H, et al. Efficacy and safety of topical anticholinergics in the treatment of primary axillary hyperhidrosis: a systematic review and meta-analysis. *Clin Drug Investig.* 2026;46(6):583–594 doi:10.1007/s40261-026-01550-2. PMID 41989535.
29. Wohlrab J, Bechara FG, Schick C, Naumann M. Hyperhidrosis: a central nervous dysfunction of sweat secretion. *Dermatol Ther (Heidelb).* 2023;13(2):453–463 doi:10.1007/s13555-022-00885-w. PMID 36627476.
30. Macefield VG, Sverrisdottir YB, Elam M, Harris J. Firing properties of sudomotor neurones in hyperhidrosis and thermal sweating. *Clin Auton Res.* 2008;18(6):325–330 doi:10.1007/s10286-008-0507-7. PMID 18989617.
31. Schestatsky P, Callejas MA, Valls-Solé J. Abnormal modulation of electrodermal activity by thermoalgesic stimuli in patients with primary palmar hyperhidrosis. *J Neurol Neurosurg Psychiatry.* 2011;82(1):92–96 doi:10.1136/jnnp.2009.203687. PMID 20639380.
32. Shih CJ, Lin MT. Thermoregulatory sweating in palmar hyperhidrosis before and after upper thoracic sympathectomy. *J Neurosurg.* 1979;50(1):88–94 doi:10.3171/jns.1979.50.1.0088. PMID 758384.
33. Kato K, Al-Sobaihi S, Al-Busani H, et al. Analysis of sweating by optical coherence tomography in patients with palmoplantar hyperhidrosis. *J Dermatol.* 2021;48(3):334–343 doi:10.1111/1346-8138.15694. PMID 33230876.

## Tables

**Table 1. Model terms and units.**

| Symbol | Meaning | Units | Normalisation |
|---|---|---|---|
| S_s | stress-evoked palmar sweat rate | mg min⁻¹ palm⁻¹ | measured |
| S_t | thermally evoked palmar sweat rate | mg min⁻¹ palm⁻¹ | measured |
| C | emotional command | dimensionless | 1 = control response to the same stress |
| T | thermal drive | dimensionless | 1 = control response to the same heat |
| G | shared final-path gain | dimensionless | 1 = control; anatomical level not proven postganglionic |
| G_n | shared neural gain | dimensionless | 1 = control |
| G_s | sweat-level shared gain = G_n·λ | dimensionless | not separately identified |
| g_n | numeric neural gain | dimensionless | 3.70 under t=1 |
| g_s | numeric sweat-level gain | dimensionless | g_n·λ |
| g_out | output-level identifiable `K·G_s=K·g_n·λ` | dimensionless | `K=1` not required output-level; K-blocking for K vs g_s |
| λ | neuroeffector transfer | dimensionless | absorbed in g_out |
| K | gland throughput capacity | dimensionless | `K=1` numeric assumption; not established; output-level `g_out=K·g_s` |
| B | basal total activity, not a stimulus-evoked increment | mg min⁻¹ palm⁻¹ / bursts min⁻¹ | cancels only for increments if resting output is unchanged |
| u_s, u_t | challenge intensities | dimensionless | 1 = standard challenge |
| f_X | fractional block of node X | 0–1 | 0 = none, 1 = complete |
| φ | fraction of shared-gain perturbation via NaV1.8; φ_E emotional, φ_T thermal; shared use requires φ_E=φ_T | 0–1 | emotional knockout 0.3375; φ_T untested |
| β | transfer exponent, current to output | dimensionless | not identified |
| ρ | stress/thermal block ratio | dimensionless | 1 = static block |

**Table 2.** `±` SD/SEM not stated; two-way. `s=±/√n` if printed SD; `s=±` if printed SEM. `g_n=R_t`, `t=1`. `c` point 1.91; **conditional sensitivity interval under independence, not recovered ordinary CI**.

| Contrast | Patients | Controls | Ratio | 95% CI | Interval |
|---|---|---|---|---|---|
| Resting tibial SSNA | 36.5 ± 1.5 bursts/min | 25.3 ± 4.2 | 1.44 | — | — |
| Mental arithmetic | +1003.3 ± 457.4% | +142.2 ± 58.4% | 7.06 | **0.72–39.36 (printed=SEM); 3.91–12.31 (printed=SD)** | Fieller |
| Heating to 30 °C | +290.0 ± 78.5% | +78.3 ± 25.4% | 3.70 | **1.52–10.92 (printed=SEM); 2.56–5.50 (printed=SD)** | Fieller |
| Derived: shared gain g_n (t = 1) | — | — | 3.70 | **1.52–10.92 (printed=SEM); 2.56–5.50 (printed=SD)** | g_n = R_t under t=1 |
| Derived: command c (t = 1) | — | — | 1.91 | 0.003–12.3 | bootstrap sensitivity |

**The derived command estimate is poorly constrained: `c` has bootstrap sensitivity 95% ~0.003–12.3, so the command/gain decomposition is weak.**

**Table 3. NaV1.8 anchors, the implied exponent, and the predicted effect of block.**

| φ (channel fraction) | β (implied) | 90% current block | 70% current block | 50% current block |
|---|---|---|---|---|
| 0.3375 (chronic knockout) | 1.269 | 52.7% | 43.6% | 32.6% |
| 0.543 (acute lower bound) | 0.911 | 61.0% | 46.3% | 32.5% |
| 0.60 | 0.846 | 62.8% | 46.8% | 32.5% |
| 0.70 | 0.752 | 65.8% | 47.6% | 32.5% |
| 0.80 | 0.677 | 68.4% | 48.3% | 32.5% |
| 1.00 | 0.566 | 72.8% | 49.4% | 32.4% |

**Table 4. Off-switch specification (illustrative author-chosen targets).**

| Axis | Requirement | Measurement |
|---|---|---|
| Depth | stress-evoked output ≤2.0× normal (≈72% reduction from baseline) | standardised mental stress, both palms, blind reader |
| Thermal floor | thermally evoked output ≥0.75× normal | matched thermal challenge, same session |
| Speed | onset ≤60 min after oral dose; offset ≤24 h | hourly time course |
| Reversibility | return to baseline within 24–48 h of stopping | n-of-1 randomised withdrawal |
| Safety | no clinically significant orthostatic, QTc, hepatic or CNS signal at label exposure | autonomic panel, ECG, LFTs |

**Table 5. Predictions and falsifiers.**

| ID | Prediction | Falsifier |
|---|---|---|
| P1 | Glabrous thermal tibial SSNA (sole; not palm; not proven pure sudomotor) is elevated in **palmoplantar hyperhidrosis**; palmar-only PPH replication required | well-powered palmar-only/palmoplantar studies normal thermal |
| P2 | A rare-variant burden test in existing exomes detects SCN10A at OR ≥1.5 **under tested variant definitions/effect assumptions** | a powered burden test is null; **would challenge population-level rare-variant architecture, NOT shared-gain physiology** |
| P3 | A NaV1.8 blocker reduces stress-evoked palmar sweating in carriers | no reduction at therapeutic exposure; **only tests channel hypothesis if target engagement + adequate exposure are demonstrated** |
| P4 | A static shared-gain block cannot meet depth and floor outside f = 0.717–0.798 | **model-derived specification, not empirical falsifier; wider observed window challenges inputs/applicability, not arithmetic** |
| P5 | A conventional use-dependent blocker widens the window in proportion to its stress/thermal block ratio, bounded by f_max = min(0.798, 1/ρ) | mechanism undemonstrated; suzetrigine reverse use-dependence not evidence; selectivity does not track conventional use-dependence |
| P6 | Topical anticholinergic delivery is better at quiescence than before a flare | no difference in a controlled comparison |
| P7 | Duct plugging reduces subsequent anticholinergic delivery | no difference with and without plugging; **tests ductal-transport hypothesis, separate from measured 40× permeability** |
| P8 | Carriers and non-carriers differ in drug response at matched dose | no genotype-by-treatment interaction |

**Falsifier scope.** **Shared-gain physiology** (M3) is tested by **P1** only; an SCN10A null or a missed static window does not falsify it. **SCN10A genetic subtype**: P2/P8. **NaV1.8 channel necessity**: P3, only with target engagement and adequate exposure. **Ductal transport**: P7 (the measured 40× permeability is separate). **Therapeutic specification**: P4/P5.

**Table 6. The 2×2×2 experiment and the job of each axis.**

| Axis | Cells | Primary readout | What it identifies | What it cannot identify alone |
|---|---|---|---|---|
| Challenge | mental stress vs thermal | stress- and thermal-evoked palmar gravimetry | separates a stress-specific pattern from one affecting both | drive vs gain without the drug arm |
| Drug | placebo vs active (within-subject) | percent change from own baseline | causal block of the shared gain; effect size | channel fraction `φ` without genotype |
| Genotype | carrier vs non-carrier (p.R14L or functionally classified) | carrier × treatment interaction | `φ_E`; channel contribution | `φ_T` unless the thermal arm is included |
| Dose (secondary) | low vs high exposure | exposure–response | whether the effect is titratable; `ρ` if stress and thermal are compared | chronic safety |

**Primary endpoint:** stress-evoked palmar sweat rate by gravimetry, blinded reader, standardised mental-stress challenge. **Key secondary:** thermal-evoked palmar sweat rate in the same session. **Structural rank:** 4 for `(c, g_out, φ, β)` only under `t = 1`, known `r`, known `I_c`, and `φ_E = φ_T`; the genotype arm does not by itself identify `φ_T`.

