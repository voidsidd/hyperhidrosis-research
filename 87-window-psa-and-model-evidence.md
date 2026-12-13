# 87 — The static window under ratio uncertainty, Bayes factors for the two contrasts, and design value of information

**Status: computational supplement, 2026-12-12. Three analyses are reported here: a probabilistic sensitivity analysis (PSA) of the static therapeutic window, Bayes factors for the thermal and mental contrasts, and an expected-information comparison of the lean 2×2 versus full 2×2×2 experiment. All three are fragility or design checks, not new evidence and not tests of the full model.**

## 87.1 Why this supplement exists

Section 2.6 of the manuscript reports a point-estimate window, `f = 0.717–0.798`, obtained by treating the two Iwase ratios as known. They are not known. Each ratio is a ratio of two group means with five subjects per group, and the paper prints `±` without saying whether it is a standard deviation or a standard error of the mean. The point estimate is therefore a design target, not a confidence statement.

Two questions follow. First, if the raw group means are propagated through the ratio and window arithmetic, how often does an admissible window exist? Second, how much evidence do the two contrasts provide for a patient–control difference, under each reading of the printed `±`? The first question is answered by `window_psa.py`; the second by `model_evidence.py`.

Neither analysis changes the model. The model is conditional on `t = 1` and on sweat-output ratios being proxied by SSNA ratios. The PSA asks what happens to the window when the inputs move; the Bayes factors ask how strong the two group contrasts are on their own.

## 87.2 Window PSA: method

The inputs are the four group means and their printed dispersions from Iwase 1997 (n = 5 per group):

| Contrast | Patients | Controls |
|---|---|---|
| Mental arithmetic | +1003.3 ± 457.4% | +142.2 ± 58.4% |
| Heating 25→30 °C | +290.0 ± 78.5% | +78.3 ± 25.4% |

For each of two readings:

- **SD reading:** the printed `±` is treated as a standard deviation; the standard error of each group mean is `±/√5`.
- **SEM reading:** the printed `±` is treated as a standard error; the standard error of the mean is `±`.

For each reading, 400,000 draws were taken from normal sampling distributions for the four group means, with means and standard errors as above and a fixed seed (20261212). Draws with a non-positive control mean were discarded because the ratio is undefined; the observed means are many standard errors above zero, so this is a negligible correction. The ratios were formed as

```
R_s = mean_patient(mental) / mean_control(mental)
R_t = mean_patient(thermal) / mean_control(thermal)
```

and the window as

```
f_min = 1 − D / R_s
f_max = 1 − F / R_t
width = max(0, min(1, f_max) − max(0, f_min))
```

with the paper's depth target `D = 2.0` and thermal floor `F = 0.75`. A window exists when `width > 0`. The reported `P(window)` is the fraction of draws with a non-empty window under this sampling model. It is a **fragility probability**, not a confidence interval and not a posterior probability that the window exists in nature.

The same draws were used to compute the probability that the gain exceeds the command under `t = 1` (`R_t > R_s/R_t`), the probability that each ratio exceeds 1, and the window probability over a grid of alternative depth and floor choices. A fixed-input analysis repeated the calculation with one ratio held at its point estimate (`R_s = 7.0556` or `R_t = 3.7037`), to identify which ratio drives the fragility.

## 87.3 Window PSA: results

### 87.3.1 Main result

| Quantity | SD reading | SEM reading |
|---|---|---|
| P(window exists) | **0.843** | **0.661** |
| P(no window) | 0.157 | 0.339 |
| Median width, all draws | 0.0811 | 0.0751 |
| Median width, given a window | 0.0989 | 0.1692 |
| 95% width interval, all draws | 0–0.316 | 0–0.808 |
| 95% width interval, given a window | 0.0063–0.329 | 0.0079–0.838 |
| Median `f_min` | 0.7162 | 0.7210 |
| Median `f_max` | 0.7975 | 0.7974 |
| P(gain > command) | 0.922 | 0.734 |
| P(thermal ratio > 1) | 1.000 | 0.995 |
| P(stress ratio > 1) | 1.000 | 0.969 |
| 95% interval for `R_s` | 3.91–12.31 | 0.72–32.18 |
| 95% interval for `R_t` | 2.57–5.50 | 1.51–10.71 |

The point-estimate window is 8.1 percentage points wide. Under the SD reading, the propagated window has a median width close to that point estimate but a 95% interval that includes zero; under the SEM reading, the width distribution is much wider and the window is absent in about one third of draws. The 95% width interval includes zero in both readings. This is the correct statement of uncertainty around the window: the point estimate is not stable enough to promise that an admissible dose exists.

The thermal ratio is the more secure of the two contrasts. It exceeds 1 in essentially every draw, including the SEM reading (0.995). The stress ratio exceeds 1 in 0.969 of SEM draws, but its 95% interval under that reading is 0.72–32.18, so the stress contrast alone does not exclude no amplification at the conventional level. The point estimate still places gain above command (P ≈ 0.92 SD, 0.73 SEM), but that is a point-estimate statement, not a secure classification.

### 87.3.2 Threshold sensitivity

The window is sensitive to the chosen depth `D` and floor `F`. At the paper's `F = 0.75`:

| Depth target `D` (× normal) | P(window), SD | P(window), SEM |
|---|---|---|
| 1.5 | 0.562 | 0.522 |
| 2.0 | 0.843 | 0.661 |
| 2.5 | 0.951 | 0.754 |
| 3.0 | 0.985 | 0.816 |

At the paper's `D = 2.0`:

| Thermal floor `F` (× normal) | P(window), SD | P(window), SEM |
|---|---|---|
| 0.50 | 0.985 | 0.816 |
| 0.60 | 0.951 | 0.754 |
| 0.75 | 0.843 | 0.661 |
| 0.85 | 0.738 | 0.602 |

Across the full 4 × 4 grid, `P(window)` ranges from 0.417 to 0.999 under the SD reading and from 0.459 to 0.905 under the SEM reading. The window is therefore not a fixed property of the model. It is a statement about a chosen pair of thresholds. A stricter depth target or a higher thermal floor can close it even when the ratios are at their point estimates.

### 87.3.3 Which ratio drives the fragility?

| Fixed input | P(window), SD | P(window), SEM |
|---|---|---|
| None (both ratios vary) | 0.843 | 0.661 |
| `R_s` fixed at 7.0556, `R_t` varies | 0.964 | 0.789 |
| `R_t` fixed at 3.7037, `R_s` varies | 0.889 | 0.698 |

Fixing the stress ratio raises the window probability more than fixing the thermal ratio, in both readings. The **stress ratio is the more consequential uncertainty for the window**, because it sets the lower bound `f_min = 1 − D/R_s`. The thermal ratio sets the upper bound and is comparatively well constrained. This is the opposite of the ordering one might expect from the point estimates alone, where the mental ratio is larger but much less precise.

The earlier Monte Carlo in `window_sensitivity.py`, which assumed ratio standard deviations of 1.5 and 0.9, gave `P(window) ≈ 0.98`. Those assumed standard deviations are much narrower than the Fieller intervals implied by the raw group means, so that result should not be used as the uncertainty statement. The direct propagation above supersedes it.

## 87.4 Bayes factors: method

The Bayes factors answer a narrow question: given the reported group means and dispersions, how much evidence do the data provide for a group difference against equality? They are two-sample JZS default-test Bayes factors with a Cauchy prior on the standardised effect (`r = 0.707`; `r = 1.0` as a sensitivity), following Rouder and colleagues [1]. The test statistic is the two-sample t statistic formed from the percent increments, with the printed `±` treated as SD or SEM exactly as in the PSA. The Bayes factor is

```
BF10 = p(data | H1) / p(data | H0)
```

where `H0` is equal group means and `H1` is a nonzero standardised effect integrated over the Cauchy prior. `BF01 = 1/BF10`. The calculation is implemented in `model_evidence.py` and checked against known JZS values at `t = 0`, `t = 2.5`, `t = 4` and `t = 6`.

This is not a test of the two-drive model, of shared gain, or of NaV1.8. It is an evidence metric for the direction of each contrast. It inherits the small sample, the unknown dispersion convention, and the assumption that the percent increments are approximately normal.

## 87.5 Bayes factors: results

| Contrast | Reading | Difference | Pooled SD | t (df = 8) | BF10 | BF01 | BF10 at r = 1 |
|---|---|---|---|---|---|---|---|
| Thermal | SD | 211.7 | 58.34 | 5.74 | **46.6** | 0.021 | 60.3 |
| Thermal | SEM | 211.7 | 130.46 | 2.57 | **2.33** | 0.429 | 2.42 |
| Mental | SD | 861.1 | 326.06 | 4.18 | **11.2** | 0.089 | 13.5 |
| Mental | SEM | 861.1 | 729.08 | 1.87 | **1.23** | 0.810 | 1.17 |

Under the SD reading, the thermal contrast is strong evidence for a difference (BF10 ≈ 47) and the mental contrast is strong-to-moderate (BF10 ≈ 11). Under the SEM reading, the thermal contrast is anecdotal-to-moderate (BF10 ≈ 2.3) and the mental contrast is barely worth mentioning (BF10 ≈ 1.2). The direction is supported under both readings for the thermal contrast; the magnitude is not. For the mental contrast, even the direction is fragile under the SEM reading.

These numbers should be read alongside the frequentist intervals, not instead of them. The frequentist thermal interval excludes 1 under both readings; the Bayes factor agrees under SD and is weaker under SEM because the prior integrates over effect sizes, including small ones. The mental interval includes 1 under SEM; the Bayes factor is correspondingly near 1. The two approaches tell the same story: the thermal contrast is the more secure of the two, but neither contrast is precise.

The sanity checks reproduce the expected JZS behaviour: `t = 0, n = 40` gives BF10 = 0.307; `t = 2.5, n = 40` gives 3.30; `t = 4, n = 10` gives 9.46; `t = 6, n = 10` gives 58.2. The monotonicity is correct.

## 87.6 What these analyses change in the manuscript

1. **The window is conditional, not guaranteed.** Section 2.6 should report `P(window)` under both readings and state that the 95% width interval includes zero. It now does.
2. **The point estimate is not a confidence statement.** The phrase "8.1 points wide" is retained only with the propagation result in the same paragraph.
3. **The stress ratio is the binding uncertainty for the window.** This is stated in Section 2.6. It is not the same as saying the stress contrast is the stronger biological signal; it is a statement about which input moves the lower bound.
4. **The thermal direction is robust; the magnitude is not.** The Bayes factors and the frequentist intervals agree. The paper's language should say "direction supported, magnitude uncertain," not "thermal response proven abnormal in magnitude."
5. **The earlier `P(window) ≈ 0.98` Monte Carlo is not the uncertainty statement.** It used narrower ratio SDs than the data imply and is superseded by the direct propagation.

## 87.7 Limitations

- **Sampling model.** The PSA treats the four group means as independent normal draws. The stress and thermal outcomes were measured in the same participants, so the two ratios are likely correlated; independent sampling is a simplification. The direction of the bias is not obvious, and the PSA is a fragility check, not a calibrated confidence procedure.
- **Printed `±` convention.** The source does not state whether `±` is SD or SEM. Both readings are reported; neither is privileged.
- **Normality.** The group means are treated as normal. With n = 5, the sampling distribution of a mean is only approximately normal, and the ratio of two such means is heavier-tailed than the normal approximation. The 400,000-draw PSA will therefore understate tail risk.
- **Thresholds.** `D = 2.0` and `F = 0.75` are author-chosen design targets, not clinical measurements. The grid shows how much the answer depends on them.
- **Measurement layer.** The PSA propagates SSNA ratios as if they were sweat-output ratios. Section 2.2 states that this is an assumption; the experiment measures sweat directly.
- **Bayes factors.** The JZS default test assumes approximately normal data and a Cauchy prior on the standardised effect. The prior is a convention, not a belief about PPH. The `r = 1.0` sensitivity is reported; it does not change the qualitative pattern.
- **No multiplicity correction.** Two contrasts are reported descriptively; no claim of genome-wide or family-wise significance is made.

## 87.8 Reproducibility

From `pipeline/phase3/`:

```powershell
python window_psa.py        # writes window_psa_results.json
python model_evidence.py    # writes model_evidence_results.json
python design_eig.py        # writes design_eig_results.json
```

All three scripts use fixed seeds or closed-form arithmetic and print their outputs. The JSON files are included in the supplementary repository. `window_psa.py` and `design_eig.py` use NumPy; `model_evidence.py` uses NumPy and SciPy.

## 87.9 Reference

1. Rouder JN, Speckman PL, Sun D, Morey RD, Iverson G. Bayesian t tests for accepting and rejecting the null hypothesis. *Psychon Bull Rev.* 2009;16(2):225–237. doi:10.3758/PBR.16.2.225. PMID 19293088.

## 87.10 Design value of information: lean 2×2 versus full 2×2×2

**Question.** The genotype arm is the expensive one because p.R14L carriers are rare. Does it add enough information to justify itself, and how does that depend on the number of carriers enrolled?

**Method.** `design_eig.py` uses the same observation model as the rank-4 result, with `t = 1`, block fraction `r` known and `I_c` known, so the parameters are `θ = (c, g_out, φ, β)`. It computes the Fisher information of each design at a reference point `(c, g, φ, β) = (1.9, 3.7, 0.5, 0.8)` with `r = 0.10` and `I_c = 2.038`, and the expected information gain (EIG) in nats under a linear-Gaussian (Laplace) approximation:

```
EIG = 0.5 · log det(I + Σ_prior^{1/2} · J' Σ_noise^{-1} J · Σ_prior^{1/2})
```

where `J` is the Jacobian of log-observables with respect to log-parameters. The priors are broad log-normal: log-SD 0.30 for `c`, 0.30 for `g_out`, 0.50 for `φ` and 0.40 for `β`; a narrow variant halves them. The observation noise is multiplicative log-normal with log-SD 0.12 per measurement. Designs compared: observational only (stress/thermal, no perturbation), the lean 2×2 (stress/thermal × drug/placebo in carriers), and the full 2×2×2 with 30 non-carriers and 6, 12, 20 or 30 carriers. One nat is 1.44 bits.

**Results.**

| Design | Rank | EIG (nats) | Posterior SD: c | g_out | φ | β |
|---|---|---|---|---|---|---|
| Observational only | 2 | 5.43 | 0.031 | 0.168 | 0.462 | 0.366 |
| Lean 2×2 | 3 | 9.06 | 0.022 | 0.053 | 0.258 | 0.336 |
| Full 2×2×2, 6 carriers | 4 | 9.20 | 0.020 | 0.015 | 0.122 | 0.164 |
| Full 2×2×2, 12 carriers | 4 | 9.92 | 0.018 | 0.014 | 0.097 | 0.130 |
| Full 2×2×2, 20 carriers | 4 | 10.50 | 0.017 | 0.014 | 0.083 | 0.112 |
| Full 2×2×2, 30 carriers | 4 | 10.99 | 0.015 | 0.013 | 0.075 | 0.101 |

The genotype increment over the lean design is 0.15 nats with 6 carriers, 0.87 with 12, 1.44 with 20 and 1.93 with 30.

**Reading.** The observational design leaves `φ` and `β` essentially at their priors, as its rank-2 structure requires. The lean design sharpens `c` and `g_out` but is rank 3: its individual `φ` and `β` summaries are prior-dominated combinations, not valid separate uncertainties. The genotype arm is the only one that makes all four parameters separately identified. Its total-information increment with the realistic p.R14L carrier count (6) is small, about 0.15 nats, but that increment is concentrated exactly where it is wanted: the posterior SDs of `φ` and `β` fall from 0.26/0.34 to 0.12/0.16. Whether that is worth the carrier-recruitment cost depends on how much the channel fraction matters for the decision (drug-target choice), not on the output-level window, which the lean design already constrains.

**Limitations.** The EIG is a local Laplace approximation at one reference point with assumed priors and noise; it is not a power calculation for a specific test, and it does not model missingness, pairing or the actual carrier-ascertainment process. It ranks designs; it does not establish that any design is feasible.
