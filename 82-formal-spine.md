# 82 — Formal spine: the two-drive command–gain–throughput model

**Status: Phase 1 deliverable, written 2026-11-28. This document is the formal
source of truth for the rewritten manuscript. It supersedes the implicit model
in `53-pph-mechanism-paper.md` where the two conflict.**

The spine exists because a verification pass found that the old paper's
central decomposition rested on a misquote. Iwase 1997 — the paper's own
primary source — does **not** report normal glabrous thermal responses. It
reports them as markedly enhanced (290.0 ± 78.5% vs 78.3 ± 25.4%). Only the
hairy-skin (peroneal) response was normal. The old model read "thermal
responses were normal" and placed the abnormality in the command (C ≈ 3.9,
G ≈ 1.8). The source says the opposite of "thermal normality": the thermal
limb is abnormal. Under a normal thermal drive (`t = 1`), the shared final-path
gain is the larger term (G ≈ 3.7), with an additional emotional-command excess
(C ≈ 1.9). Without that assumption the source identifies only `t·g = 3.70`,
not `g` alone; a thermal-drive lesion is an equally consistent alternative.
That correction is the reason this document exists, and it is carried through
every equation below.

---

## 82.1 Definitions and units

| Symbol | Meaning | Units | Normalisation |
|---|---|---|---|
| `S_s(t)` | stress-evoked palmar sweat rate | mg·min⁻¹·palm⁻¹ (gravimetry) | measured |
| `S_t(t)` | thermally evoked palmar sweat rate | mg·min⁻¹·palm⁻¹ | measured |
| `C` | emotional (limbic) command | dimensionless | 1 = control response to the same stress |
| `T` | thermal drive | dimensionless | 1 = control response to the same heat |
| `G` | shared final-path gain (postganglionic excitability / periglandular ACh per unit drive) | dimensionless | 1 = control |
| `G_n` | neural gain | dimensionless | 1 = control |
| `G_s` | sweat gain = G_n · λ | dimensionless | 1 = control |
| `λ` | neuroeffector transfer | dimensionless | not independently measured |
| `K` | gland throughput (secretory clear-cell capacity) | dimensionless | 1 = normal capacity |
| `B` | basal total activity, not a stimulus-evoked increment | mg·min⁻¹·palm⁻¹ / bursts min⁻¹ | cancels only for increments if resting output is unchanged |
| `u_s`, `u_t` | challenge intensities | dimensionless | 1 = standard challenge |
| `f_X` | fractional block of node X | 0–1 | 0 = no block, 1 = complete |
| `φ` | fraction of shared-gain perturbation via NaV1.8; φ_E emotional, φ_T thermal; shared use requires φ_E=φ_T | 0–1 | emotional KO 0.3375; φ_T untested |
| `φ_E` | fraction of emotional output via NaV1.8 | 0–1 | chronic KO estimate 0.3375 |
| `φ_T` | fraction of thermal output via NaV1.8 | 0–1 | untested |
| `I` | NaV1.8 current relative to wild type | dimensionless | WT = 1 |
| `β` | transfer exponent from channel current to output | dimensionless | not identified; see §82.4 |
| `θ` | onset threshold | dimensionless | free |
| `τ` | sweat response time constant | min | free; trial endpoint |

The gravimetric unit is per palm because the clinical diagnostic threshold is
quoted per palm (30–40 mg/min). For modelling, all outputs are ratios to the
matched control, so the unit cancels.

---

## 82.2 The model

The old paper wrote `S = C × G × K`. That is the emotional-path special case of
a two-drive model. **Measurement layer.** The empirical ratios in §82.3 are
sympathetic nerve activity (SSNA), not sweat rate. Separate (i) stimulus-evoked
sympathetic increment `ΔN`, (ii) postganglionic/neuroeffector output, and
(iii) glandular secretion `ΔS`. The ratios inform (i); they are not sweat
amplification. The neural layer is `ΔN_s = k_n G_n C u_s`, `ΔN_t = k_n G_n T u_t`.
The sweat layer on **stimulus-evoked increments** is `ΔS_s = K G_s C u_s`,
`ΔS_t = K G_s T u_t`, `G_s = G_n · λ`. **Additive baseline `B` cancels only for
increments if resting output is unchanged; total output need not have `B`
cancel.** We work on `ΔS`, not total `S`. The numeric decomposition in §82.3
is neural-ratio under `t=1`, not measured sweat-output amplification.

```
ΔN_s = k_n · G_n · C · u_s ,   ΔN_t = k_n · G_n · T · u_t
ΔS_s = K · G_s · C · u_s ,     ΔS_t = K · G_s · T · u_t ,   G_s = G_n · λ
```

with `C`, `T`, `G`, `K` normalised to 1 in the matched control. In PPH:
`C = c > 1`, `T = t`, `G_n = g_n > 1`, `G_s = g_s = g_n·λ`, `K = 1` **assumed, not established**. `λ` is not independently measured; `G_s = g_n` requires `λ=1`.

The two drives add **before** the shared gain. This is the structural claim
that distinguishes the corrected model from the old one:

- If the gain is shared, a gain-blocking drug reduces stress and thermal
  output by the same fraction at matched operating points.
- If the gain were command-specific, a gain-blocking drug would spare thermal
  output entirely.

Iwase 1997's glabrous thermal enhancement is direct evidence that a thermal
arm must be included; it does not distinguish an elevated `t` from an elevated
`g`. The old paper's "command-selective" prediction (P15) therefore does not
follow from the data; it is a hypothesis to be tested, not a derived result.

**The gland transfer.** `K` is not a constant. At the secretory clear cell,

```
K = K_max · H(ACh),   H(x) = x^n / (1 + x^n)
```

where `H` is a Hill function with coefficient `n` and half-maximal drive at
`x = 1`. `ACh` is the periglandular acetylcholine concentration, set by the
postganglionic neuron. The gain `G` maps command to ACh; the gland maps ACh to
water. The separation matters because a drug can act on either.

**The NaV1.8 sub-model.** Let `I` be the NaV1.8 current relative to wild type
and `φ` the fraction of the emotional output that passes through the channel.
The channel-dependent part of the gain is:

```
G(I) = 1 + φ · (I^β − 1)
```

At `I = 1`, `G = 1`. At `I = 0` (knockout), `G = 1 − φ`, so the output reduction
is `φ`. At `I = 2.038` (the p.R14L knock-in current ratio), the output ratio is
`1 + φ(2.038^β − 1)`. This is the minimal model that uses all three published
anchors (WT, KO, KI) without assuming that the channel carries the whole
output.

**The drug.** A blocker leaving a fraction `r` of the current sets `I → rI`.
The output reduction in the emotional limb is:

```
reduction(f) = 1 − [1 + φ((r·2.038)^β − 1)] / [1 + φ(2.038^β − 1)]
```

for the knock-in; for a wild-type PPH gain the same expression is used with the
appropriate baseline `I`. The formula is the bridge between the mouse
pharmacology and the human trial.

---

## 82.3 The decomposition under a normal thermal drive

Iwase 1997, verbatim from the abstract (PMID 9203126):

- mental arithmetic, tibial (glabrous) SSNA: **+1003.3 ± 457.4%** in PPH vs
  **+142.2 ± 58.4%** in controls (n = 5/group);
- ambient 30 °C, tibial (glabrous) SSNA: **+290.0 ± 78.5%** vs
  **+78.3 ± 25.4%**;
- peroneal (hairy-skin) responses: no significant group difference.

The ratios of the increases:

| Contrast | Ratio | Fieller 95% CI | Log-normal 95% CI |
|---|---|---|---|
| stress (`R_s`) | **7.06** | 0.72–39.36 (printed=SEM); 3.91–12.31 (printed=SD) | 2.12–23.5 |
| thermal (`R_t`) | **3.70** | **1.52–10.92 (printed=SEM); 2.56–5.50 (printed=SD)** | **1.62–8.48** |

Baseline-normalised responses: the percentages are relative to each group's own
resting rate (36.5 vs 25.3 bursts/min). Absolute stimulus-evoked increment
ratios are therefore 10.18 (stress) and 5.34 (thermal) — the percent ratios
scaled by the resting ratio 1.44. `c` is unchanged (the factor cancels);
the absolute-scale gain under `t = 1` is 5.34.

The thermal ratio excludes 1; the stress ratio does not, because the
between-subject variance is enormous at n = 5. This is an honesty constraint,
not a detail: the stress "7×" is a point estimate with a CI that includes no
amplification. The thermal contrast is the more robust of the two.

Under the shared-gain model with a normal thermal drive (`t = 1`):

```
g = R_t = 3.70
c = R_s / R_t = 1.91
```

The point estimate says the shared gain accounts for ~68% of the total
amplification (bootstrap median; 95% CI 5.6–99.9% — the uncertainty is real).
The old decomposition (C ≈ 3.9, G ≈ 1.8) is retired for two reasons:

1. It assumed thermal normality, which the source contradicts.
2. It derived G from clonidine's **46% responder rate**, not a 46% reduction
   in sweat output. A responder rate is a proportion of patients, not a
   fractional block; using it as `f_C` in `1 − (1−f_C)G = 0.54` is a category
   error. The new decomposition uses a direct physiological contrast instead.

**What is claimed.** Under the normal-thermal-drive assumption, the best
estimate of the shared gain is ~3.7× and of the command excess ~1.9×, and the
gain is the larger term. The thermal contrast is the stronger evidence.
**What is not claimed:** a precise decomposition, or that the gain is
identified. The confidence intervals are wide, the source has n = 5, and the
thermal drive `t` is not measured independently. The sensitivity table below is
the honest range.

| Assumed thermal drive `t` | Implied `g` | Implied `c` |
|---|---|---|
| 0.6 | 6.17 | 1.14 |
| 0.8 | 4.63 | 1.52 |
| **1.0** | **3.70** | **1.91** |
| 1.2 | 3.09 | 2.29 |
| 1.5 | 2.47 | 2.86 |

The qualitative conclusion is stable across the plausible range: solving
`g = c` gives `t = 1.39`, so `g > c` holds unless the thermal drive itself is
at least 39% above normal — which no source reports. The gain is the larger
term over the entire defensible range, and the exact ratio is not claimed.

---

## 82.4 The NaV1.8 transfer exponent is not identified by the published data

The old paper computed:

```
β = log(1.496) / log(2.038) = 0.58
```

and concluded that the gland "compresses command gain roughly two-fold."
That calculation implicitly sets `φ = 1`: it assumes NaV1.8 carries **all** of
the emotional output. The knockout says it carries 33.75%. The correct
relation is:

```
1 + φ(2.038^β − 1) = 1.496
```

which gives one equation in two unknowns:

| Assumed `φ` | Implied `β` |
|---|---|
| 1.00 | 0.566 |
| 0.80 | 0.677 |
| 0.70 | 0.752 |
| 0.60 | 0.846 |
| 0.543 | 0.911 |
| 0.50 | 0.968 |
| 0.40 | 1.132 |
| **0.3375 (chronic KO)** | **1.269** |

The acute drug data break the tie. A-887826 reduced mutant sweat by
69.45 ± 5.1% (mean of 70.3 ± 5.4% in males and 68.6 ± 4.8% in females). Even
with a **complete** block of the channel, the model requires:

```
φ_acute ≥ 1 − (1 − 0.6945) × 1.496 = 0.543
```

If the drug leaves 10% of the current, the requirement rises to `φ_acute ≥
0.843`. Therefore, *within this model*, the acute channel fraction is **larger**
than the chronic knockout fraction. Developmental compensation is one
explanation; state-dependent block and incomplete specificity of the
preferential compound are others. A-887826 is preferential rather than
completely selective, so the bound is model-conditional. The paper's β = 0.58
is the `φ = 1` end of the range; the knockout end is β = 1.27. The honest bound
for the acute data is:

```
0.57 ≤ β ≤ 0.91   for   0.543 ≤ φ_acute ≤ 1   (acute-constrained; φ_chronic=0.3375→β=1.269 separately)
```

**What this changes.**
- The "two-fold compression" claim is not identified; it is the maximum
  compression consistent with the data, not a measured gland property.
- The predicted effect of a clinical NaV1.8 blocker in PPH depends strongly on
  how complete the block is, and only weakly on `φ` at partial block: a 50%
  channel block reduces output by ~32.5% across the entire `φ` range, whereas
  a 90% block reduces it by 61–73% (table below). The old "44%" figure is
  retired with the old decomposition.
- The acute-vs-chronic gap is itself a result: within the model, the acute
  channel fraction exceeds the germline knockout fraction. Developmental
  compensation, state dependence and incomplete drug specificity remain live
  explanations; the lower bound does not choose among them.

| `φ_acute` | `β` | reduction at 90% current block | reduction at 70% current block | at 50% current block |
|---|---|---|---|---|
| 0.543 | 0.911 | 61.0% | 46.3% | 32.5% |
| 0.60 | 0.846 | 62.8% | 46.8% | 32.5% |
| 0.70 | 0.752 | 65.8% | 47.6% | 32.5% |
| 0.80 | 0.677 | 68.4% | 48.3% | 32.5% |
| 1.00 | 0.566 | 72.8% | 49.4% | 32.4% |

The near-invariance at 50% block is a design gift: a partial-block trial
tests the *existence* of the channel's contribution without needing `φ`, while
a near-complete block tests the *size* of the effect and pays for it with `φ`
uncertainty. E58 should therefore dose to near-complete block and treat `φ` as
a sensitivity parameter, not a nuisance to be assumed away. The clinical block
fraction is not known; the table is a design envelope, not a prediction of
suzetrigine's exact effect.

---

## 82.5 The delivery law (a bound, not a parameter)

For a topical drug through the stratum corneum:

```
J = D · k_p · ΔC / h
```

with `D` the diffusivity, `k_p` the partition coefficient (renamed from the
conventional `K` to avoid colliding with the model's `K`), `ΔC` the surface
gradient, and `h` the barrier thickness. Measured human stratum corneum:

- palms/soles: **47 ± 24 cell layers**; trunk: **13 ± 4** (Ya-Xian 1999,
  PMID 10552214, n = 301) — a thickness prior of ~3.6×;
- glycopyrronium flux through palmar/plantar skin: **up to 40-fold lower** than
  axillary/abdominal (Caserta 2020, PMID 33196749, verbatim).

The measured 40× exceeds the thickness prior by roughly an order of magnitude;
the residual is partition/vehicle/appendageal. The deliverability constraint
rests on the measured number.

During active secretion, outward ductal flow opposes inward diffusion:

```
Pe = vL / D
```

with duct radius ~10 µm and path ~1.5 mm. At the diagnostic threshold
(0.67 mg·cm⁻²·min⁻¹, 40 mg/min per palm), `Pe ≈ 240`; `Pe` crosses 1 only at
0.0028 mg·cm⁻²·min⁻¹, **240× below the diagnostic threshold**. Medically
relevant palmar sweating is predicted to close the only low-resistance delivery channel the
palm has. At quiescence the open-duct shunt is predicted to dominate (effective permeability
~4.7 × 10⁻⁸ cm/s, 5–46× an assumed passive permeability of 10⁻⁹–10⁻⁸ cm/s for a hydrophilic cation
through palmar stratum corneum). This is the proposed two-regime law: convectively
opposed during secretion, shunt-dominated at rest.

**Iontophoresis.** A standard session (15–20 mA × 20 min; ≤0.5–1.0 mA/cm²)
passes 0.19–0.25 mmol of charge;
at transport numbers 10⁻³–0.3, Faraday accounting
gives 0.06–24 mg of a permanent cation delivered locally. **Mass comparison only, not PK equivalence with a 1–2 mg oral systemic dose; not proof of efficacy.** This is a charge bound, not a curve fit.

The law is not a free parameter. It makes two falsifiable predictions:
(a) a topical anticholinergic applied at early quiescence outperforms the same
drug applied before a flare; (b) aluminium applied before the anticholinergic
reduces delivery by plugging the shunt. Both are tested in E53.

---

## 82.6 The onset model (what the pooled data can and cannot identify)

Let the maturing output capacity be `M(t) = G(t) · K(t)`, with each factor a
logistic function of age. Onset is the first age at which `M(t) ≥ θ`:

```
t* = inf { t : G(t)K(t) ≥ θ }
```

The distribution of `t*` across individuals is induced by variation in the
maturation midpoints and the threshold. A cross-sectional cohort reports the
mean and variance of `t*`, not the individual curves. Therefore:

- the pooled onset mean identifies the **crossing time**, not the maturation
  midpoint of `G` or `K`;
- the sex offset identifies a **shift** in the crossing time, not which factor
  shifted;
- the familial offset identifies a **genotype-associated shift**, not a slope;
- the clinic–population gap is a **selection** parameter (referral age,
  severity, duration), not a biological parameter.

The observed pooled values (13 cohorts, DerSimonian–Laird):

| Stratum | k | mean onset (95% CI) | I² |
|---|---|---|---|
| population PPH | 3 | 14.35 (11.84–16.86) | 97.1% |
| + outpatient survey | 4 | 13.65 (11.89–15.40) | 95.8% |
| clinic PPH | 9 | 10.78 (9.31–12.26) | 98.8% |
| all PPH | 13 | 11.65 (10.69–12.62) | 98.8% |

Clinic − population = **−2.86 y (95% CI −5.16 to −0.57, p = 0.0145)** — the
opposite of the stated direction. Across nine clinic cohorts, onset
co-varies with presentation age: `onset ≈ −3.90 + 0.542 × age`, R² = 0.51;
mean symptom duration at presentation 15.6 ± 2.6 y. The clinic onset therefore
is consistent with a referral/duration artefact. The developmental model is retained as a
**qualitative architecture** (threshold crossing of maturing multipliers), not
as a calibrated parameter. The quantitative predictions that failed are not
rescued here.

---

## 82.7 The off-switch specification

A candidate therapy is judged against a measurable spec, not against a
narrative. The spec has five axes:

| Axis | Requirement | Measurement |
|---|---|---|
| **Depth** | stress-evoked output **≤2.0× normal** (≈72% reduction from untreated PPH) | standardized mental-stress challenge, both palms, blind reader |
| **Thermal floor** | thermally evoked output **≥0.75× normal** (surrogate palmar output floor; not proven whole-body thermoregulatory capacity) | matched thermal challenge, same session |
| **Speed** | onset ≤60 min after an oral dose; offset ≤24 h | time course, hourly |
| **Reversibility** | return to baseline within 24–48 h of stopping | n-of-1 randomised withdrawal |
| **Safety** | no clinically significant orthostatic, QTc, hepatic, or CNS signal at label exposure | autonomic panel, ECG, LFTs |

The depth and floor criteria are **absolute**, not fractional, and this is the
central correction to the earlier draft. Because the two drives start at
different distances above normal (7.06× and 3.70×), an equal *fractional*
block is not an equal clinical effect: a 50% block still leaves 3.5× normal
stress output, which is clinically hyperhidrotic. The earlier spec
("≥50% reduction in stress, ≤25% reduction in thermal") was therefore both too
weak on depth and wrongly framed on thermal sparing.

Under a static shared block, both drives fall by the same fraction, and the
admissible window is set by the two horizontal lines:

```
depth:   7.056 (1 − f) ≤ 2.00   →   f ≥ 0.717
floor:   3.704 (1 − f) ≥ 0.75   →   f ≤ 0.798
```

The window is **f = 0.717–0.798, about 8 percentage points wide**. That is a point estimate, not a confidence statement: propagating the raw group means gives `P(window) = 0.843` under the SD reading and `0.661` under the SEM reading, the 95% width interval includes zero, and the stress ratio is the more binding input (note 87). Below the window the
patient remains hyperhidrotic; above it model violates the pre-chosen thermal-output floor. A
command-specific block has a wider window (0.717–1.00) because it does not
touch the thermal limb, but thermal output then stays at 3.70× normal, which is
itself abnormal, and the cost is central. **Use-dependence, conditional.** A use-dependent block widens the window only
if conventional use-dependence holds; suzetrigine itself shows reverse
use-dependence (Section 82.9 note; see manuscript). With stress block
`f_s = ρ·f_t`, `ρ > 1`, and `f_s,f_t ≤ 1`: `f_min = (1−2/7.056)/ρ`,
`f_max = min(0.798, 1/ρ)`, `window = max(0, f_max − f_min)`. 1.5× gives
0.478–0.667 (18.9 points); 2× gives 0.358–0.500 (14.2 points). §82.8 proves
why a static gain block cannot be distinguished from a gland-throughput block,
which is why a dynamic test is needed for a gain-targeted drug.

---

## 82.8 Identifiability propositions

**Proposition 1 (observational confounding).** The two observational ratios
identify the products `c·g` and `t·g`, not `c`, `g`, and `t` separately.
*Proof.* In logs, the model is `log R_s = log c + log g` and
`log R_t = log t + log g`. The 2×3 design matrix has rank 2; the null space is
spanned by `(1, −1, 0)` and `(0, −1, 1)`. Only two independent combinations are
identified. Setting `t = 1` is an assumption, not a measurement. ∎

**Proposition 2 (drug confounding).** A drug that blocks node `X` by a known
fraction `f` identifies `X`'s contribution only if the other nodes are fixed by
an independent contrast. Otherwise the drug effect is a product of `f` and the
node's baseline value. *Proof.* The output is multiplicative; a change in one
factor is indistinguishable from a compensating change in another without a
second equation. ∎

**Proposition 3 (minimal design, conditional).** Under `t = 1` and an
independently estimated block fraction, the minimal design that identifies
`(c, g_out, φ, β)` is a 2×2×2 perturbation: stress vs thermal challenge × drug vs
placebo × carrier vs non-carrier, with a dose–response arm to estimate the block.
If `t` is not fixed, a graded thermal challenge or an independent thermal-drive
measurement is an additional required axis. Under `t=1`, known `r`, known `I_c`, **`φ_E=φ_T`**, known block in relevant neurons, **structural** rank `4`; `I_c` expression-system not human; `r` plasma/surrogate not automatically in-vivo; `φ_E≠φ_T` adds parameter.
E58 is the conditional 2×2×2 design. No observational dataset in the literature has all three axes. *Proof.* The two
observational contrasts give `c·g` and `g` under `t = 1`; the two drug contrasts
(stress and thermal, within genotype) supply the remaining two equations, and
the genotype axis separates `φ` from `g`. Without `t = 1`, the observational
system has five unknowns (`c, g, t, φ, β`) before block fraction is considered,
so four contrasts are insufficient. ∎

**Proposition 4 (onset non-identifiability).** Cross-sectional onset means
identify the crossing time distribution, not the maturation curves. *Proof.*
`t*` is a scalar functional of `G(t)K(t)`; many curve pairs produce the same
`t*` distribution. The sex and family offsets are shifts in `t*`, not in the
individual factors. ∎

**Proposition 5 (delivery bound).** The delivery law is a bound, not a fitted
parameter. It cannot be calibrated away by a free scaling factor because the
Péclet number and the Faraday charge are computed from measured geometry and
current, not estimated from the same efficacy data. ∎

**Proposition 6 (the old decomposition is not identified).** The old
`C ≈ 3.9, G ≈ 1.8` used clonidine's 46% responder rate as a fractional
reduction and assumed thermal normality. Both are invalid inputs: a responder
rate is a proportion of patients, and the thermal response is enhanced. The
old numbers are retired, not because the algebra is wrong, but because the
inputs are not the quantities the algebra requires. ∎

**Proposition 7 (gain and throughput are statically indistinguishable).**
A drug that multiplies `G` by `(1−f)` and a drug that multiplies `K` by
`(1−f)` produce identical steady-state output for every drive intensity.
*Proof.* Both appear only as the composite `g_out = K·G_s`; `K·G_s·(C u_s+T u_t)`; map `(K,G_s) → (aK,G_s/a)` leaves `g_out` and output invariant. Static dose–response cannot separate `K` from `g_s`; rank reported for `(c,g_out,φ,β)`, not `K`,`g_s`. Separation requires K-blocking drug + neural measure / dynamic perturbation. `λ` absorbed into `g_out`. ∎

**Proposition 8 (the static therapeutic window).** Under the measured point
estimates and an absolute depth target `S_s ≤ 2` and thermal floor
`S_t ≥ 0.75` (surrogate palmar output floor, not proven whole-body thermoregulation), a static shared block admits `f ∈ [0.717, 0.798]`; the window
has width 0.081. Any `f` below the interval leaves the patient hyperhidrotic;
any `f` above it violates the floor. *Proof.* Solve the two linear inequalities
in §82.7. ∎

**Corollary 8.1 (corrected).** The linear window above treats a gain block as
a multiplier on output, i.e. as acting after the gland transfer; for such an
output multiplier the width depends only on the two baseline ratios and the
two absolute criteria. If a block instead acts before the saturating Hill
transfer, fractional output changes depend on the operating point and on `n`,
and the window must be recomputed — Hill-independence does **not** hold in
that case. A
use-dependent block with stress/thermal ratio `ρ` replaces the lower bound by
`(1 − 2/7.056)/ρ`, **and upper bound by `min(0.798, 1/ρ)` because `ρ·f_t ≤ 1`;**
window `= max(0, f_max − f_min)`. NOT unbounded linear in `1/ρ`. ∎

---

## 82.9 Predictions and falsifiers (revised)

The full list is in the manuscript; the formal spine records the ones whose
status changed.

| ID | Prediction | Status after this analysis |
|---|---|---|
| P13 | Gain-layer agents spare thermoregulatory sweating | **Withdrawn as stated; replaced.** A static shared block reduces both drives by the same fraction, and because thermal output starts closer to normal, it normalises thermal *before* stress. "Sparing" is not a property of the node. It requires use-dependence (P21) or a command-specific agent. The old "≈3×" was an operating-point illustration, not a prediction. |
| P14 | NaV1.8 blockade reduces palmar stress sweating in humans | **Unchanged.** The mouse KI and drug data support it; E58 tests it. |
| P15 | The NaV1.8 effect is command-selective | **Revised and demoted.** The thermal response is also enhanced, but that contrast cannot distinguish elevated thermal drive from elevated gain. If the lesion is in `G`, a shared block reduces both drives by the same fraction; if it is in `T`, a gain block may spare thermal. **Conventional** use-dependence or a channel-subset bias is required for selectivity; suzetrigine shows reverse use-dependence, which is not selectivity. The trial's thermal arm is now a **safety** endpoint as much as a selectivity test. |
| P16 | Two-compartment dissociation (AQP5 vs NaV1.8) | **Unchanged.** The AQP5 p.A193V is K; NaV1.8 is G. |
| P17 | Familial onset contrast is genotype-dependent | **Unchanged** as a hypothesis; untested. |
| **P18** | Glabrous thermal SSNA is elevated in PPH | **Supported by Iwase 1997** (3.70×, CI 1.52–10.92 printed=SEM / 2.56–5.50 printed=SD). A well-powered study finding normal glabrous thermal SSNA would falsify the thermal-limb premise and therefore the two-drive model, whether the lesion is assigned to drive or gain. |
| **P19** | The gain-layer selectivity ratio shrinks as the stress drive approaches thermal saturation | **New, derived from the Hill model.** Testable in E53 with graded stress intensities. |
| **P20** | A rare-variant burden test in existing exomes detects SCN10A at OR ≥1.5 with >95% power **under homogeneous same-direction assumptions** | **New, computed.** MVP-comparable hypothetical exome burden power 96.0% at OR1.5; common-SNP OR3 needs r²≥.256, above the ≈0.13 feasible maximum vs a 20% tag (single-allele interpretation); NOT like-for-like; null compatible not proof. |
| **P21** | A static shared-gain block cannot achieve ≥72% stress reduction while keeping thermal output ≥75% of normal outside f = 0.717–0.798 | **New, computed.** The window is 8.1 points. Conventional use-dependence (`f_s=ρ·f_t`, `f_max=min(0.798,1/ρ)`) widens bounded: 18.9 pts at ρ=1.5, 14.2 at ρ=2; suzetrigine reverse use-dependence not evidence. Testable in E58 stress/thermal dose–response. |

---

## 82.10 What the model does not claim

1. **No individual prediction.** The model is a population/mechanism model;
   it does not predict a given patient's sweat rate.
2. **No cure.** The spec is durable control with a measured thermal cost, not
   a cure. The word "cure" does not appear in the manuscript's claims.
3. **No chronic safety.** The labeled exposure is 14 days; the FAERS null is
   short-exposure and does not establish chronic autonomic safety.
4. **No common-variant explanation.** The common-variant GWAS is null at
   SCN10A; the model explains why that is expected under a rare-variant
   architecture, not why common variants cause PPH.
5. **No precise decomposition.** The gain-vs-command split is a point estimate
   with wide intervals; the thermal contrast is the stronger evidence, and the
   direction (gain > command) is the claim, not the exact numbers.
6. **No free lunch on thermoregulation.** A shared gain that is turned down
   will reduce heat sweating unless the block is use-dependent or
   command-specific. The trial measures this; the paper does not assume it
   away.

---

## 82.11 Reproduction

- `pipeline/phase3/phase3_transfer.py` → `phase3_transfer_results.json`,
  `figures/fig_transfer_identifiability.png`
- `pipeline/phase3/phase3_decomposition.py` →
  `phase3_decomposition_results.json`, `figures/fig_decomposition.png`
- `pipeline/phase3/phase3_gwas_power.py` →
  `phase3_gwas_power_results.json`, `figures/fig_gwas_power.png`
- `pipeline/phase3/phase3_therapeutic.py` →
  `phase3_therapeutic_results.json`,
  `figures/fig_therapeutic_requirements.png`

All inputs are verbatim from PMID 9203126 (Iwase 1997), PMC13378580 (Yamauchi
2026), PMID 39024449 (Verma 2024), and the trial/label sources already logged
in files 79–80. No new data were generated.
